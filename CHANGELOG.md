# Änderungen

## v1.4.0 · 04.12.2026

- Das HUD verwendet die Windows-Gerätekennung des Zielmonitors. Wechselnde
  Anzeigenummern ändern die Zuordnung nicht mehr.
- Verschiebt Windows das HUD beim Aufwachen auf einen anderen Monitor, kehrt es
  automatisch zum gewählten Display zurück. Dabei bleibt die Vollbildeinstellung
  gespeichert.
- Vorhandene Zuordnungen anhand der Anzeigenummer einmal im Setup prüfen und
  über „Fenster übernehmen“ auf die Gerätekennung umstellen.
- Animierte Vorschau und statisches Beispielbild mit simulierten Lüfterdrehzahlen
  und Prozessgruppen aktualisiert.

- Rotorbild zentriert und durch eine gleichmäßig runde Variante ersetzt;
  feste kreisförmige Begrenzung um die Drehachse verhindert eine eiernde Außenkante.
- Transparente Cyan-Rotoren hinter CPU/GPU mit echten RPM-Werten, sanfter
  Geschwindigkeitsanpassung und Sensor-Auswahl. Ohne Messwert keine erfundene Bewegung.
- CPU- und GPU-Rotoren separat schaltbar; Sichtbarkeit und Animationstempo einstellbar.
- Deutlich schnellere Rotorbewegung bei höheren RPM, sanfter Geschwindigkeitsverlauf
  und erweiterter Temporegler von 0,5× bis 4×.
- Fünf CPU-Prozessgruppen unter der Uhr, erste drei klar lesbar, weitere nach unten
  verblassend. Abschaltbar; dann kehrt der kompakte Uhrkasten zurück.
- Mittlerer Rahmen reicht bis unter die Welle; isolierte Prozessmessung alle zwei
  Sekunden mit geringer Zusatzlast. Gleichnamige Prozesse werden zusammengefasst.
- CPU-Welle in ihrer ursprünglichen 36-px-Darstellung hinter den unteren Prozesseinträgen;
  die ersten drei bleiben frei lesbar, ab Rang vier wird deutlich ausgeblendet.
- Originale Wellenberechnung unverändert aus GitHub v1.3.1 übernommen;
  CPU-RESPONSE-Beschriftung und Laststatus bleiben erhalten.
  Uhr etwas kleiner und Rahmen nach oben erweitert für mehr Platz.

## v1.3.1 · 14.11.2026 · Hotfix

- Mehrfachstarts und Serverneustarts verwenden das bereits vorhandene HUD-Fenster,
  auch wenn dieses gerade eine lokale Verbindungsfehlerseite zeigt.
- Prozessübergreifender Startschutz und direkte Fensterprüfung verhindern doppelte
  Dienste und Fenster bei gleichzeitigem Start.
- Während des Verbindungsaufbaus erscheint „VERBINDE“; die veraltete Aufforderung,
  zusätzlich START.cmd zu starten, wurde ersetzt.

## v1.3.0 · 14.11.2026

- Fensteroptionen im Setup: fester Bildschirm, echtes Vollbild und „Immer im Vordergrund“.
- Dauerhafte Speicherung in window-settings.json; Hauptbildschirm als Rückfall bei
  abgezogenem Display und Rückkehr nach Wiederanschluss.
- START-OHNE-KONSOLE.vbs / launch.pyw startet ohne sichtbare CMD-Konsole, mit
  Einrichtung bei Bedarf und Fehlerprotokollen. START.cmd bleibt zur Diagnose.
- HUD beenden im Setup und automatisches Beenden des Sensorservers nach dem
  Schließen des letzten eigenen HUD-Fensters. Erneuter Start verwendet die laufende Instanz.

## v1.2.3 · 10.11.2026

- Temperaturwerte von 13 auf 22 px, Netzwerkwerte von 12 auf 22 px vergrößert.
- Netzwerkbezeichnung über dem Messwert; Upload-/Download-Historie weiterhin außen.
- Downlink-Pfeil, Beschriftung und Zahlen rechtsbündig direkt neben der Verlaufsskala.
- Größere, kontrastreichere Ringbeschriftungen, VRAM-Anzeige, Verlaufsskalen,
  Zeitachsen und Setup-Texte für kleine HDMI-Displays.
- Uhrkasten von 330 × 229 auf 280 × 192 px verkleinert, Uhrzeit von 58 auf 44 px.
- Aktualisierte statische Vorschau und 24-Sekunden-GIF mit dem neuen Layout.

## v1.2.2 · 09.11.2026

- START.cmd öffnet ein separates Chrome-/Edge-HUD-Fenster mit eigenem Profil
  und Parametern gegen Hintergrunddrosselung und Fenster-Verdeckungserkennung.
  Energie-/Speichersparen und automatisches Einfrieren sind dort initial aus.
- START-BROWSER.cmd bleibt als Alternative für den normalen Standardbrowser.
  Das eigene HUD-Profil benötigt einmalig die gewünschten HUD-Einstellungen.
- Windows-CoreAudio-Abfrage aus der CPU-/Netzwerk-Messschleife ausgegliedert.
  Ein blockierendes Audiogerät hält die Verlaufssammlung nicht mehr auf.
- Fester Messtakt statt einer zusätzlichen Sekunde Pause nach jeder Abfrage.
- ConnectionAbortedError / WinError 10053 und weitere normale Verbindungsabbrüche
  werden auch beim Schreiben von HTTP-Headern und beim Abschluss abgefangen.

## v1.2.1 · 09.11.2026

- Live-Datenstrom (Server-Sent Events) mit HTTP-Rückfall und Wiederverbindung.
- CPU-/GPU-/Netzwerk-Verläufe werden serverseitig für 60 Sekunden gesammelt
  und nach pausierter Animation oder eingefrorenem Tab erneut übertragen.
- Sofortige Aktualisierung bei Fokus, Sichtbarkeit und Wiederaufnahme des Tabs.
- Kurze Verbindungsfehler leeren gültige Werte nicht sofort; echte Ausfälle
  bleiben erkennbar. Demo und Live-Daten bleiben getrennt.
- Neu aufgenommenes README-GIF mit sichtbarer Versionskennung und versioniertem
  Dateinamen, damit die geänderte Vorschau nicht dieselbe Cache-Adresse verwendet.

## v1.2.0 · 09.11.2026

- Netzwerk-Verläufe wahlweise automatisch oder mit getrennten festen Upload-/
  Download-Grenzen; Einheitenwechsel erhält die Bandbreite, Überlaufmarkierung.
- Drehrichtung für alle fünf Ringmarkierungen einstellbar: wechselnd, zufällig,
  rechtsherum, linksherum. Einstellbares Wechselintervall, Standard vier Sekunden.

- Mbit/s mit drei Nachkommastellen als Standard; kbit/s und Gbit/s sowie
  Bit-Automatik ergänzt. Byte-Einheiten und Byte-Automatik bleiben verfügbar.
- Uplink-Verlaufskurve und Messwertblock getauscht: Kurve links außen.

- Netzwerk-Einheit wählbar: feste Bit-/Byte-Einheiten oder Automatik; siehe oben.
- Downlink-Pfeil vor dem Schriftzug; eigene Upload-/Download-Verlaufskurven.
- Beschriftete Zeitachsen für echte 60-Sekunden-Fenster; CPU/GPU-Prozentskalen
  und dynamische Netzwerk-Werteskalen, Unterbrechungen als Lücken.
- README-GIF auf 24 Sekunden verlängert, mit langen orangefarbenen Lastphasen.

- Dezenter perspektivischer Sternenflug mit CPU-abhängigem Tempo und Spuren.
- Gespeicherter Schalter und Sichtbarkeitsregler im Setup; reduzierte Bewegung.
- Animierte Demo in der README, englische Kurzbeschreibung und bereinigte Dopplung.

## v1.1.0 · 09.11.2026

- Kontinuierliche Animation statt Positionssprüngen durch Laufzeit × CPU-Last.
- Freie, unabhängige CPU-/GPU-Markierungen mit sanften zufälligen Tempo- und
  Richtungswechseln; Geschwindigkeit folgt der jeweiligen Auslastung.
- Adaptive Glättung: schnelle Reaktion auf große Lastsprünge in beide Richtungen.
- Deutlich höhere und schnellere CPU-Wellen bei hoher Last.
- Warnfarben für CPU-/GPU-Temperaturen (65/75 °C) und alle Prozentwerte (70/80 %).
  Die CPU-Wellen verwenden dieselben konfigurierbaren Prozentgrenzen.
- Setup mit persistenten Grenzwerten, Glättung und Animationstempo.
- Windows-Paket und deutsche Dokumentation aktualisiert.

## v1.0.0 · 08.11.2026

- Erstveröffentlichung mit lokalem Sensorservice, HDMI-HUD und Windows-Starter.
