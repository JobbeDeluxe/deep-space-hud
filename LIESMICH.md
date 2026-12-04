# DEEP SPACE — Cyan Flow

Lokales PC-Statuspanel für ein HDMI-Display mit **1024 × 600 Pixeln**, Windows 10/11.
Neu aufgebaut nach deiner TelemetryForge-Vorlage. Eigenständige Anzeige im Browser;
kein InfoPanel-Import und kein TelemetryForge erforderlich.

## Schnellstart

1. Den ZIP-Ordner vollständig entpacken, z. B. nach `Dokumente\Deep-Space-HUD`.
2. Falls noch nicht vorhanden: **Python 3.10 oder neuer, 64 Bit** von
   <https://www.python.org/downloads/windows/> installieren. Im Installer
   **Add python.exe to PATH** aktivieren.
3. **START-OHNE-KONSOLE.vbs** doppelklicken. Beim ersten Start wird eine Python-Umgebung
   im Unterordner `.venv` ein und lädt `psutil` sowie `pycaw` mit Abhängigkeiten
   von PyPI eingerichtet. Dafür wird einmalig Internet benötigt. Es bleibt kein
   CMD-Fenster offen. **START.cmd** ist weiterhin für sichtbare Diagnoseausgaben da.
4. Windows → Einstellungen → System → Anzeige: **Diese Anzeigen erweitern**,
   beim HDMI-Display **1024 × 600** einstellen. Für scharfe Schrift möglichst
   100 % Windows-Skalierung und 100 % Browser-Zoom verwenden.
5. **S → HUD-Fenster** öffnen: Bildschirm, Vollbild und **Immer im Vordergrund**
   auswählen, dann **Fenster übernehmen** drücken. Die Auswahl wird im HUD-Ordner
   in `window-settings.json` gespeichert. Vollbild und Vordergrundmodus sind
   standardmäßig eingeschaltet. **F/F11** wechseln Vollbild, **Esc** verlässt
   Vollbild bei geschlossenem Setup.

Das Panel läuft unter <http://127.0.0.1:8765>. Es passt sich proportional an
andere Auflösungen an; abweichende Seitenverhältnisse ergeben schwarze Ränder.
Zum vollständigen Beenden **S → HUD beenden** oder im HUD **Alt+F4** drücken.
Der Sensorserver endet ebenfalls. Bei einem erneuten Start während des Betriebs
wird die bestehende Instanz verwendet. Startfehler stehen in `launch.log` oder
`hud.log`; bei deaktiviertem Windows Script Host kann `launch.pyw` mit Python
gestartet werden. Für START.cmd gilt weiterhin: Konsole offen lassen,
**Strg+C** beendet den Server und das eigene HUD-Fenster.

Das HUD speichert die Gerätekennung des gewählten Bildschirms. Fehlt er
vorübergehend, nutzt das HUD den Hauptbildschirm. Sobald Windows den Zielmonitor
wieder erkennt, kehrt das HUD dorthin zurück. Nach einem Update von v1.3.1 oder
älter den gewünschten Bildschirm unter **S → HUD-Fenster** einmal auswählen und
**Fenster übernehmen** drücken.
„Immer im Vordergrund“ hält das HUD über normalen Desktop-Fenstern, ohne laufend
den Tastaturfokus umzuschalten. Exklusives Spiele-Vollbild oder Windows-
Sicherheitsbildschirme können darüber liegen.

## Erst einmal das Design ansehen

### Lesbarkeit auf kleinen Displays (v1.2.3)

Temperaturen und Netzwerkwerte verwenden 22 px große Schrift. Die Netzwerk-
Bezeichnung steht über dem Messwert; die Verlaufskurve bleibt außen daneben.
Ringbeschriftungen, Prozentwerte der kleinen Ringe, Achsen und Einstellungen
sind größer und kontrastreicher. Der Uhrkasten ist kompakter und die Uhrzeit
kleiner. Die Änderungen sind auf die native Darstellung mit 1024 × 600 Pixeln
abgestimmt; bei kleineren Fenstergrößen wird weiterhin das ganze HUD skaliert.

### Vorschau ohne Sensorservice

**Deep-Space-HUD.html** direkt doppelklicken. Ohne Sensorservice startet die
Datei ausdrücklich in einer **Demo mit simulierten Werten**. Dafür sind weder
Python noch Internet nötig. Diese Ansicht liest keine echten PC-Sensoren aus.

- **S** oder das Zahnrad: Einstellungen öffnen.
- **D**: Demo einschalten/ausschalten. Die Demo wird gelb gekennzeichnet.
- **F**: Vollbild ein-/ausschalten.
- Demo-CPU-Last: automatisch, 10 %, 50 % oder 95 %. Damit kannst du den
  Unterschied zwischen ruhiger und hoher Last direkt ansehen.
- Bewegung, Effektstärke, Glättung und Animationstempo lassen sich einstellen
  und werden lokal im Browser gespeichert. Die Betriebssystem-Einstellung für
  reduzierte Bewegung wird beim ersten Start berücksichtigt.
- Die kleinen CPU-/GPU-Markierungen laufen frei und unabhängig. Ihre Position
  ist kein Prozentzeiger; ihre Geschwindigkeit reagiert auf die jeweilige Last.
  Zufällige Tempo- und Richtungswechsel werden sanft überblendet.
- Große Lastsprünge reagieren schnell, kleine Schwankungen werden geglättet.
- Temperaturzahlen werden standardmäßig ab **65 °C orange**, ab **75 °C rot**.
  Prozentzahlen und Auslastungsringe werden ab **70 % orange**, ab **80 % rot**;
  das gilt auch für VRAM und Lautstärke. Die gesamte CPU-Welle folgt denselben
  Prozentgrenzen. Unterhalb der Grenzen bleiben die normalen Farben erhalten.
- Im Setup können beide Warnstufen getrennt für Temperaturen und Prozentwerte
  eingestellt werden. Die rote Grenze bleibt immer über der orangefarbenen.
  Warnfarben und Zahlen folgen den aktuellen Messwerten, unabhängig von der
  Glättung der Animation. Die Sensorabfrage erfolgt ungefähr einmal pro Sekunde.

## Hintergrundbetrieb und Zurückwechseln

**Ab v1.2.2 öffnet START.cmd ein eigenes Chrome-/Edge-HUD-Fenster.** Es startet
mit Parametern gegen Hintergrunddrosselung und einem eigenen Profil unter
`%USERPROFILE%\.deep-space-hud`. Energie-/Speichersparen und automatisches
Einfrieren sind in diesem Profil bei der Einrichtung ausgeschaltet. Das
persönliche Browserprofil wird nicht verändert. Fenster auf das HDMI-Display
ziehen und dort geöffnet lassen, während das Spiel auf dem Hauptdisplay läuft.

Die bisherigen HUD-Einstellungen gehören zum normalen Browserprofil: im neuen
Fenster einmal neu einstellen. Danach werden sie dort gespeichert, auch über
Updates hinweg. **START-BROWSER.cmd** verwendet alternativ den Standardbrowser;
ein normaler Tab kann weiterhin vom Browser pausiert werden. Ohne Chrome oder
Edge verwendet START.cmd ebenfalls den Standardbrowser und meldet dies.

Seit v1.2.1 sammelt der Python-Server die vier Verläufe selbst, unabhängig von
Browser-Timern und Animation. CPU, GPU, Upload und Download werden für die
letzten 60 Sekunden gespeichert. Ein lokaler Datenstrom aktualisiert das HUD;
die bisherige HTTP-Abfrage bleibt als Rückfallebene erhalten.

Beim Wechsel zu einem anderen Fenster oder Tab läuft die Messung weiter.
Wenn der Browser einen Tab vollständig einfriert, werden die gemessenen Punkte
beim Zurückwechseln nachgeladen. Ein kurzes Verbindungsproblem löscht nicht
sofort die aktuellen Werte; ein länger anhaltender Ausfall wird weiterhin
als offline angezeigt. Sensorlücken werden nicht durch erfundene Werte ersetzt.
**Der Sensorserver muss währenddessen laufen; beim Start ohne Konsole läuft er im Hintergrund.**

Die Messung verwendet ab v1.2.2 einen festen Sekundentakt. Die potenziell
blockierende Windows-Audioabfrage läuft separat; ihr Ausfall lässt CPU, RAM und
Netzwerk weiterlaufen. Alte Lautstärkewerte werden nach acht Sekunden verworfen.
Abgebrochene HTTP-Verbindungen (auch Windows-Fehler 10053/10054) sind erwartete
Verbindungsabbrüche und erzeugen keinen Traceback mehr.

Beim Update das alte HUD über **HUD beenden** oder die Konsole mit **Strg+C**
beenden, Dateien ersetzen und **START-OHNE-KONSOLE.vbs** starten. Eigene
`config.json` und `window-settings.json` behalten. Ein bloßes Neuladen des alten Browser-Tabs aktiviert
den neuen Fenstermodus nicht. Windows-Standby, ein gestoppter Sensorserver oder
echte Sensorausfälle können weiterhin Messlücken verursachen.

## Netzwerk-Einheiten und Verlaufsskalen

Unter **S → Netzwerk-Einheit** stehen **kbit/s, Mbit/s, Gbit/s** und
**KB/s, MB/s, GB/s** sowie **Automatisch · Bit/s** und **Automatisch · Byte/s**
zur Wahl. Standard sind **Mbit/s mit drei Nachkommastellen**.
Es sind dezimale Einheiten: **1 MB/s = 8 Mbit/s**. Dargestellt wird der tatsächlich
gemessene Datenverkehr, nicht die maximale Bandbreite des Internetanschlusses.
Beim Update auf v1.2.0 wird die Netzwerkeinheit einmalig auf Mbit/s gesetzt;
danach werden eigene Auswahlen wieder beibehalten.
Die Wahl bleibt im Browser gespeichert und gilt für beide Zahlen und Kurven.
Sehr kleine positive Werte unter 0,001 der gewählten Einheit erscheinen als
„<0.001“, fehlende Messwerte als „—“.

CPU, GPU, Upload und Download zeigen jeweils die letzten **60 Sekunden**.
Die Zeitachse markiert **−60s**, **−30s** und **jetzt**. CPU/GPU verwenden
die feste Höhenskala **0 %, 50 %, 100 %**. Netzwerk-Kurven tragen ihre Einheit
und passen im Automatikmodus die beschriftete Höhenskala an den größten
sichtbaren Messwert an. Unter **Netzwerk-Verlaufsskala → Fest** kannst du eigene
Upload- und Download-Maximalwerte in der ausgewählten Einheit festlegen.
Die Beispiele 100 / 1000 Mbit/s sind keine automatisch erkannten Leitungswerte.
Im festen Modus bleibt der obere Rand konstant; Werte darüber werden begrenzt
und mit **↑** markiert. Ein Wechsel der Einheit rechnet die Grenzwerte um,
ohne die gespeicherte Bandbreite zu ändern.
Nach einer Unterbrechung werden Datenlücken nicht überbrückt. Ein Wechsel
zwischen Demo und Live leert die Verläufe, damit keine Demodaten darin bleiben.

## Drehrichtung der Ringmarkierungen

**Ring-Drehrichtung** im Setup gilt für CPU, GPU, RAM, SSD und Lautstärke.
**Regelmäßig wechselnd** wechselt standardmäßig ungefähr alle vier Sekunden
die Richtung; das Intervall ist zwischen 1 und 15 Sekunden einstellbar und
variiert je Ring um ±25 %, damit die Markierungen nicht synchron laufen.
**Zufällig** entscheidet bei jedem Intervall neu, ob die Richtung wechselt.
**Nur rechtsherum** und **Nur linksherum** behalten die jeweilige Richtung bei.
Alle Wechsel werden weich überblendet. CPU-/GPU-Last steuern weiter das Tempo;
**Bewegung aktiv** aus hält sämtliche Markierungen an. Die Auswahl wird gespeichert.

## Dezenter Sternenflug

Im Hintergrund ziehen Sterne perspektivisch nach außen, wie beim Flug durchs All.
Höhere CPU-Last erhöht sanft das Tempo und die Länge der Sternenspuren. Im Setup
(**S** oder Zahnrad) kann **Sternenflug im Hintergrund** ausgeschaltet und die
**Sternen-Sichtbarkeit** angepasst werden. Beide Einstellungen werden gespeichert.
**Bewegung aktiv** aus hält auch die Sterne an; die voreingestellte reduzierte
Bewegung des Betriebssystems wird beim ersten Start berücksichtigt. Der Effekt
benötigt keine externen Bilder oder Dienste und verwendet eine feste Sternenzahl.

## Was die Anzeige misst

| Anzeige | Bedeutung und Quelle |
|---|---|
| CPU | Gesamte Prozessorauslastung, `psutil`, etwa einmal pro Sekunde |
| RAM | Belegter Arbeitsspeicher in Prozent, `psutil` |
| SSD | Belegung des konfigurierten Laufwerks, standardmäßig C:; keine Aktivität und keine SSD-Gesundheit |
| VOLUME | Windows-Lautstärkeeinstellung des Standard-Ausgabegeräts, `pycaw`; bei Mute steht „STUMMGESCHALTET“ |
| CPU TEMP | LibreHardwareMonitor: bevorzugt Package/Tctl/Tdie, sonst ein verfügbarer CPU-Temperatursensor |
| GPU / GPU TEMP / VRAM | LibreHardwareMonitor; alternativ bei NVIDIA `nvidia-smi`, wenn LHM keine GPU-Werte liefert |
| UP / DOWN | Gesendete/empfangene Bytes pro Sekunde, dezimale Bit/s oder Byte/s gemäß Setup, Standard Mbit/s |
| Uhr / Datum | Lokale Zeit und Zeitzone deines Windows-PCs |

Die mittlere **CPU RESPONSE** ist eine Designanimation: höhere gemessene
CPU-Last erzeugt höhere Ausschläge und schnellere Bewegung. Ihre einzelnen
Balken sind **keine CPU-Kerne oder echten Frequenzmessungen**. Die kleinen
CPU-/GPU-Kurven zeigen dagegen den Verlauf der Messwerte über etwa 60 Sekunden.
Die Volume-Anzeige ist **kein Musik-Equalizer**.

Fehlende oder abgebrochene Sensorquellen ergeben **„—“**, niemals erfundene
Live-Werte. „LIVE / TEILWEISE“ bedeutet, dass der lokale Service läuft, aber
nicht alle Sensoren verfügbar sind. Die Einstellungen nennen fehlende Sensoren
und die zugeordneten Quellen.

## Temperaturen und GPU: LibreHardwareMonitor

CPU-Auslastung, RAM, Laufwerk, Netzwerk und Lautstärke benötigen kein LHM.
Windows stellt CPU-Temperaturen nicht über eine universelle Standard-Schnittstelle
bereit. Für Temperaturen und AMD-/Intel-GPU-Sensoren:

1. LibreHardwareMonitor aus den offiziellen Releases laden:
   <https://github.com/LibreHardwareMonitor/LibreHardwareMonitor/releases>
2. Entpacken und starten; für bestimmte Hardware braucht LHM Administratorrechte.
   Der HUD-Start selbst benötigt keine Administratorrechte.
3. In LHM unter **Options → Remote Web Server** den Webserver aktivieren
   (**Run**, Port **8085**). Möglichst an **127.0.0.1** binden. Keine
   Router-Portfreigabe ist nötig. Menübezeichnungen können je nach Version abweichen.
4. Prüfen, ob <http://127.0.0.1:8085/data.json> im Browser Sensoren anzeigt.
5. LHM geöffnet lassen. Das Panel übernimmt verfügbare Werte automatisch.

Deine alte Vorlage verweist auf eine DLL von FanControl. Dieses neue Panel
lädt diese DLL nicht. Ein laufendes FanControl ersetzt den LHM-Webserver nicht.
Einige Hardwaremodelle stellen trotzdem nicht alle Sensoren bereit.

Bei NVIDIA kann das mit dem Treiber installierte `nvidia-smi` GPU-Last,
GPU-Temperatur und VRAM auch ohne LHM liefern. CPU-Temperatur benötigt weiterhin
LHM. Hardwareabfragen laufen separat und blockieren die Animation nicht.

## Optional anpassen

`config.json` mit einem Texteditor öffnen. Nach Änderungen den Sensorservice
mit Strg+C stoppen und START.cmd erneut starten.

- `disk_path`: beispielsweise `"D:\\"`, um D: anzuzeigen.
- `network_interface`: leer = Summe der aktiven Adapter ohne Loopback. Mit VPN
  oder virtuellen Adaptern können Daten mehrfach enthalten sein. Für genaue
  Werte einen Adapter eintragen, z. B. `"Ethernet"` oder `"WLAN"`.
  Die Namen findest du im PowerShell-Befehl `Get-NetAdapter`.
- `port`: lokaler Panel-Port, standardmäßig 8765.
- `lhm_url`: lokaler LHM-Endpunkt, standardmäßig `http://127.0.0.1:8085/data.json`.
- `gpu_index`: 0 = erste GPU, 1 = zweite. Die Reihenfolge folgt der jeweiligen
  Quelle; sie kann zwischen LHM und NVIDIA abweichen.
- `sensor_overrides`: bei Bedarf exakte `SensorId` aus LHM verwenden, z. B.:

```json
"sensor_overrides": {
  "cpu_temp": "/amdcpu/0/temperature/0",
  "gpu": "/gpu-nvidia/0/load/0"
}
```

Die Beispiel-IDs müssen zu deiner Hardware passen. Unterstützte Schlüssel:
`cpu_temp`, `gpu`, `gpu_temp`, `vram`, `cpu_fan_rpm`, `gpu_fan_rpm`. Für die
Lüfter ausschließlich `/fan/`-Sensoren in RPM zuordnen, keine `/control/`-Prozentwerte.
Bevorzugt werden numerische `RawValue`-Werte;
bei älteren LHM-Versionen ohne diese Felder bitte Celsius als Temperatureinheit
einstellen. Für nur über Datenmengen gemeldeten VRAM ohne Prozent-Sensor kann
die automatische LHM-Erkennung fehlen.

## Lüfterrotoren und CPU-Prozesse

Unter **S → Lüfter und Prozesse** lassen sich CPU- und GPU-Rotor unabhängig
einschalten. Die transparenten Rotoren reagieren auf echte RPM-Messwerte aus
LibreHardwareMonitor, mit sanftem Beschleunigen und Abbremsen. 0 RPM führt zum
Stillstand; ein fehlender Messwert zeigt „— RPM“ und keine erfundene Bewegung.
Sichtbarkeit und Animationstempo sind einstellbar. „Bewegung aktiv“ gilt auch für
die Rotoren; die Animation ist gegenüber echten Lüftern bewusst verlangsamt.

Die Sensor-Auswahl erlaubt auch einen anders angeschlossenen CPU-/Radiatorlüfter.
„Automatisch / Server-Zuordnung“ verwendet einen erkannten CPU-Fan-Anschluss
beziehungsweise den gewählten GPU-Adapter; `sensor_overrides` in `config.json`
hat Vorrang. Pumpen oder Gehäuselüfter werden nicht ungefragt als CPU-Lüfter
verwendet. Die Auswahl im Setup wird im jeweiligen Browserprofil gespeichert.

**CPU-Prozesse unter der Uhr** zeigt bis zu fünf aktive Prozessgruppen, alle
zwei Sekunden neu gemessen. Gleiche ausführbare Dateinamen werden zusammengefasst.
Die ersten drei Einträge sind klar sichtbar, Platz vier und fünf verblassen.
Lange Namen werden gekürzt; per Maus erscheint der vollständige Name als Tooltip.
Die Prozentwerte beziehen sich auf die gesamte CPU-Kapazität, nicht auf einen
einzelnen Kern. Nicht zugängliche oder bereits beendete Prozesse können fehlen;
die Liste ist deshalb keine vollständige Aufteilung der gesamten CPU-Anzeige.
Es werden nur Namen, Prozentwerte und die Gruppenanzahl an das lokale HUD gesendet.
Beim Ausschalten kehrt der kleinere Uhrkasten mit der größeren Wellenansicht zurück.

## Wenn etwas nicht funktioniert

- **START.cmd meldet Python fehlt:** Python installieren und den Installer-PATH
  aktivieren. Danach Terminal und START.cmd neu öffnen.
- **Installation schlägt fehl:** Internetverbindung prüfen. `launch.log` oder
  das Terminal bei START.cmd zeigt die pip-Fehlermeldung. Dateien vollständig entpacken und einen
  beschreibbaren Ordner verwenden.
- **Port belegt:** Eine zweite Instanz schließen oder `port` in `config.json`
  ändern. Die neue URL wird im Terminal ausgegeben.
- **Nur Demo zu sehen:** Echte Werte gibt es über den HUD-Starter und die lokale
  HTTP-Adresse. Direkt geöffnete HTML-Dateien sind zunächst im Demo-Modus.
- **Keine GPU/Temperatur:** LHM-Webserver und `data.json` prüfen. Ein normaler
  HDMI-Anschluss transportiert das Bild, liefert aber keine Sensoren.
- **Keine Lautstärke:** Standard-Wiedergabegerät in Windows prüfen. Ohne
  verfügbares Audiogerät bleibt dieser Wert leer.
- **Fenster landet auf dem Hauptbildschirm:** Unter S → HUD-Fenster den HDMI-
  Bildschirm auswählen und „Fenster übernehmen“ drücken. Fehlt er in der Liste,
  Anschluss und Windows-Anzeigemodus prüfen. Dieses Paket verändert keine Windows-Anzeigeeinstellungen
  und richtet keinen Autostart ein.

## Technik und Prüfung

Die Anzeige verwendet SVG, Canvas und lokale Systemfonts, ohne CDNs oder externe
Designressourcen. Das UI ist frei skalierbar, zeichnet maximal etwa 30 Bilder/s
und fragt den lokalen Service etwa einmal pro Sekunde ab. Es verwendet einen
Browserprozess; dessen tatsächlicher Verbrauch hängt von GPU, Browser und PC ab.

Der Sensorservice bindet ausschließlich an 127.0.0.1. Er sendet keine Messwerte
an einen Cloud-Dienst. Nur die erste Paketinstallation lädt Abhängigkeiten aus
dem Internet. Es wird keine Software automatisch als Administrator gestartet.

Browser-Darstellung und Bedienung, Demo-/Live-Wechsel, Ausfallverhalten,
Lastreaktion und Sensorparser werden in der mitgelieferten `PRUEFUNG.txt`
dokumentiert. Für v1.1.0 wurden zusätzlich die Animationen, Warnfarben und
gespeicherten Einstellungen unter Windows/Chrome geprüft. Lokale Windows-
Telemetrie einschließlich Lautstärke und LibreHardwareMonitor-Temperaturen
wurde live empfangen. Eine frische Erstinstallation bleibt ungeprüft.
