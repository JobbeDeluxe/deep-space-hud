"""Small, read-only Windows process sampler; inaccessible processes are skipped."""
import ctypes
from ctypes import wintypes as W
import ntpath

import psutil


def filetime_ticks(value):
    return (value.dwHighDateTime << 32) | value.dwLowDateTime


class WindowsProcessReader:
    def __init__(self):
        self.kernel = ctypes.WinDLL('kernel32', use_last_error=True)
        for name, args, result in [
            ('OpenProcess', [W.DWORD, W.BOOL, W.DWORD], W.HANDLE),
            ('CloseHandle', [W.HANDLE], W.BOOL),
            ('GetProcessTimes', [W.HANDLE] + [ctypes.POINTER(W.FILETIME)] * 4, W.BOOL),
            ('QueryFullProcessImageNameW', [W.HANDLE, W.DWORD, W.LPWSTR, ctypes.POINTER(W.DWORD)], W.BOOL),
        ]:
            function = getattr(self.kernel, name)
            function.argtypes, function.restype = args, result
        self.names = {}

    def snapshot(self):
        rows, names = [], {}
        for pid in psutil.pids():
            if pid == 0:
                continue  # Windows idle time is not process load.
            handle = self.kernel.OpenProcess(0x1000, False, pid)  # QUERY_LIMITED_INFORMATION
            if not handle:
                continue
            try:
                created, exited, kernel, user = (W.FILETIME() for _ in range(4))
                if not self.kernel.GetProcessTimes(handle, ctypes.byref(created), ctypes.byref(exited),
                                                   ctypes.byref(kernel), ctypes.byref(user)):
                    continue
                identity = (pid, filetime_ticks(created))
                name = self.names.get(identity)
                if name is None:
                    buffer = ctypes.create_unicode_buffer(32768)
                    size = W.DWORD(len(buffer))
                    if not self.kernel.QueryFullProcessImageNameW(handle, 0, buffer, ctypes.byref(size)):
                        continue
                    name = ntpath.basename(buffer.value)  # Keep/expose only the executable name.
                names[identity] = name
                rows.append((*identity, name, (filetime_ticks(kernel) + filetime_ticks(user)) / 10_000_000))
            finally:
                self.kernel.CloseHandle(handle)
        self.names = names
        return rows
