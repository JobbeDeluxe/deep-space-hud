import sys
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from server import ProcessSampler, Telemetry, parse_lhm


def sensor(sid, name, value):
    return {'SensorId': sid, 'Text': name, 'Value': value}


class FanTests(unittest.TestCase):
    def test_real_rpm_zero_missing_and_gpu_selection(self):
        tree = {'Children': [
            sensor('/lpc/board/0/fan/0', 'CPU Fan', '0 RPM'),
            sensor('/lpc/board/0/fan/1', 'Pump Fan', '2200 RPM'),
            sensor('/lpc/board/0/fan/3', 'System Fan #2', '901,5 RPM'),
            sensor('/gpu-nvidia/0/fan/1', 'GPU Fan', '1000 RPM'),
            sensor('/gpu-nvidia/1/fan/1', 'GPU Fan', '1500 RPM'),
            sensor('/gpu-nvidia/1/control/1', 'GPU Fan', '80 %'),
            sensor('/lpc/board/0/fan/4', 'System Fan #3', '-')
        ]}
        values, paths = parse_lhm(tree, gpu_index=1)
        self.assertEqual(values['cpu_fan_rpm'], 0)
        self.assertEqual(values['gpu_fan_rpm'], 1500)
        self.assertEqual(len(values['fan_sensors']), 6)
        self.assertIsNone(values['fan_sensors'][-1]['rpm'])
        values, paths = parse_lhm(tree, overrides={'cpu_fan_rpm': '/lpc/board/0/fan/3'})
        self.assertEqual(values['cpu_fan_rpm'], 901.5)
        self.assertEqual(paths['cpu_fan_rpm'], '/lpc/board/0/fan/3')
        values, _ = parse_lhm(tree, overrides={'gpu_fan_rpm': '/gpu-nvidia/1/control/1'})
        self.assertIsNone(values['gpu_fan_rpm'])
        values, _ = parse_lhm({'Children': [sensor('/lpc/board/0/fan/1', 'Pump Fan', '2200 RPM')]})
        self.assertNotIn('cpu_fan_rpm', values)  # No silent pump substitution.

    def test_fans_expire_and_snapshot_does_not_mutate_sensor_cache(self):
        telemetry = Telemetry({'disk_path': 'C:\\', 'network_interface': ''})
        telemetry.hardware = ({'cpu_fan_rpm': 900, 'fan_sensors': [{'id': '/fan/1', 'rpm': 900}]}, {}, time.time())
        result = telemetry.snapshot()
        result['fan_sensors'][0]['rpm'] = 12
        self.assertEqual(telemetry.snapshot()['fan_sensors'][0]['rpm'], 900)
        telemetry.hardware = (telemetry.hardware[0], {}, time.time() - 9)
        self.assertIsNone(telemetry.snapshot()['cpu_fan_rpm'])
        self.assertEqual(telemetry.snapshot()['fan_sensors'], [])


class ProcessTests(unittest.TestCase):
    @unittest.skipUnless(sys.platform == 'win32', 'Native Windows process reader')
    def test_native_snapshot_reads_own_process_without_exposing_paths(self):
        import os
        from process_metrics import WindowsProcessReader
        reader = WindowsProcessReader()
        rows = reader.snapshot()
        own = next(row for row in rows if row[0] == os.getpid())
        self.assertGreater(own[1], 0)
        self.assertGreaterEqual(own[3], 0)
        self.assertNotIn('\\', own[2])
        self.assertNotIn('/', own[2])
        self.assertTrue(all(row[0] != 0 for row in rows))
        self.assertEqual(reader.names[(own[0], own[1])], own[2])

    def test_normalized_groups_sorted_top_five_and_first_sample(self):
        sampler = ProcessSampler(cpu_count=4)
        baseline = [(1, 10, 'Game.exe', 10), (2, 20, 'chrome.exe', 1), (3, 30, 'Chrome.exe', 2)]
        baseline += [(i, i*10, f'Other{i}.exe', 1) for i in range(4, 10)]
        self.assertIsNone(sampler.calculate(baseline, 100))
        current = [(1, 10, 'Game.exe', 14), (2, 20, 'chrome.exe', 2), (3, 30, 'Chrome.exe', 3)]
        current += [(i, i*10, f'Other{i}.exe', 1 + i/100) for i in range(4, 10)]
        rows = sampler.calculate(current, 102)
        self.assertEqual(len(rows), 5)
        self.assertEqual(rows[0], {'name': 'Game.exe', 'cpu': 50., 'count': 1})
        self.assertEqual(rows[1], {'name': 'chrome.exe', 'cpu': 25., 'count': 2})
        self.assertEqual(rows[2]['name'], 'Other9.exe')

    def test_pid_reuse_exits_and_counter_reset_do_not_invent_load(self):
        sampler = ProcessSampler(4)
        sampler.calculate([(1, 10, 'Old.exe', 10), (2, 20, 'Exits.exe', 100), (3, 30, 'Reset.exe', 10)], 100)
        self.assertEqual(sampler.calculate([(1, 11, 'New.exe', 90), (3, 30, 'Reset.exe', 1)], 102), [])
        self.assertNotIn((2, 20), sampler.previous)
        rows = sampler.calculate([(1, 11, 'New.exe', 94)], 104)
        self.assertEqual(rows[0]['cpu'], 50.)

    def test_process_cache_expires_and_returns_independent_rows(self):
        telemetry = Telemetry({'disk_path': 'C:\\', 'network_interface': ''})
        telemetry.processes = ([{'name': 'App.exe', 'cpu': 20}], time.monotonic())
        telemetry.snapshot()['top_processes'][0]['cpu'] = 99
        self.assertEqual(telemetry.snapshot()['top_processes'][0]['cpu'], 20)
        telemetry.processes = (telemetry.processes[0], time.monotonic() - 9)
        self.assertIsNone(telemetry.snapshot()['top_processes'])

    def test_blocked_process_enumeration_does_not_block_system_history(self):
        telemetry = Telemetry({'disk_path': 'C:\\', 'network_interface': ''})
        entered, release = threading.Event(), threading.Event()
        def blocked():
            entered.set()
            release.wait(8)
            return []
        with patch.object(ProcessSampler, 'sample', side_effect=blocked), patch.object(telemetry, '_audio_loop'), patch.object(telemetry, '_hardware_loop'):
            try:
                telemetry.start()
                self.assertTrue(entered.wait(2))
                time.sleep(2.3)
                result = telemetry.snapshot()
                self.assertGreaterEqual(len(result['history']), 2)
                self.assertIsNotNone(result['cpu'])
                self.assertIsNone(result['top_processes'])
            finally:
                telemetry.stop.set()
                release.set()


if __name__ == '__main__':
    unittest.main()
