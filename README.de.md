# DUPLO-Zug-Fernbedienung – ESP32-C6 · ESPHome · Home Assistant

3D-gedruckte Fernbedienung für den LEGO® DUPLO® App-Zug (Powered-Up-Hub „Train Base“), umgebaut auf einen
**Seeed Studio XIAO ESP32-C6** mit **ESPHome** und optionaler **Home-Assistant**-Anbindung.
Ausführliche Doku (englisch): [README.md](README.md)

## Funktionen

- **Zugsteuerung (auch ohne WLAN/Home Assistant):** automatische Bluetooth-Verbindung, Fahrhebel vor/zurück mit
  Stopp-Bereich in der Mitte, Taster für Hupe, Licht (Farbwechsel), Wasser tanken und Stopp mit Bremsgeräusch.
  Stromversorgung über USB-C.
- **Home Assistant:** alle Funktionen als Entitäten, zwei Zusatztaster für eigene Automationen, Paket mit
  Sonos-Ansagen und einer Lampe (z. B. Fernseherbeleuchtung), die der Zugfarbe folgt und danach wiederhergestellt wird.
- **Hardware-Änderungen:** Halterung für den XIAO mit USB-C-Durchführung, durchgehend M3-Einschmelzmuttern und
  versenkte M3-Zylinderkopfschrauben, 5,2 mm dicke glatte Deckplatte mit 6 Knöpfen, Knopfkappen mit bündigem
  Mehrfarb-Symbol, versteifter Knopfhalter.

## Baustand

Die Fernbedienung ist gebaut und im Einsatz. Einige Teile wurden **danach** anhand der Probleme verbessert –
diese Änderungen sind **noch nicht gedruckt**:

| Teil | Status |
|---|---|
| ESPHome, Home-Assistant-Paket, Verdrahtung | ✅ getestet |
| TopPlate v2, Gashebel-Halter | ✅ gedruckt, im Einsatz |
| Body – XIAO-Halterung **v2** (starrer Anschlag vorne + seitliche Rastbalken) | ⚠️ ungedruckt. v1: Rastnase lag genau in Steckrichtung des USB-C und brach ab (XIAO bei mir eingeklebt). |
| Tasterhalter mit Versteifung (3. Spalte) | ⚠️ ungedruckt. Die gedruckte Version ohne Versteifung federt, linke Tasten haken leicht. |
| `stl/retrofit/` Streben zum Nachrüsten | ⚠️ ungedruckt |
| Tastenkappen **v1.3** (Freischnitt am Kragen) | ⚠️ ungedruckt. v1.2 gedruckt; links streifte der Kragen am Gashebel-Halter, ca. 1 mm wurde abgeschliffen. v1.3: Kragen auf der Seite zum Halter 1,2 mm schmaler. |

## Alternative: ESP32-C6-DevKitC-1-Board

Statt des XIAO geht auch ein größeres ESP32-C6-Entwicklungsboard mit 2× USB-C (z. B. MUSE LAB, ESP32-C6-WROOM-1-N4):
[`esphome/duplo-remote-devkitc6.yaml`](esphome/duplo-remote-devkitc6.yaml), Gehäuse `stl/body/body_devkitc6.stl`
(gleiche Außenmaße und Befestigungspunkte, Halterung für das Board), Pinbelegung in [docs/wiring.md](docs/wiring.md).
⚠️ Ungedruckt, Maße aus der Händler-Maßzeichnung – vorher nachmessen
([Details](docs/printing-and-assembly.md#variant-esp32-c6-devkitc-1-style-board)).

## Andere ESP32-Chips

Jeder ESP32 mit Bluetooth LE funktioniert. Für jede Chip-Familie gibt es eine fertige ESPHome-Konfiguration mit
denselben Funktionen und Entitätsnamen – nur die Pins unterscheiden sich:

| Chip | Konfiguration | Vorwiderstand Poti (3V3 → Poti) |
|---|---|---|
| ESP32 (klassisch: NodeMCU-32S, DevKit V1) | [`duplo-remote-esp32.yaml`](esphome/duplo-remote-esp32.yaml) | 3,9 kΩ |
| ESP32-C3 (Super Mini, DevKitM-1, XIAO C3) | [`duplo-remote-esp32c3.yaml`](esphome/duplo-remote-esp32c3.yaml) | 3,9 kΩ |
| ESP32-S3 (DevKitC-1, XIAO S3) | [`duplo-remote-esp32s3.yaml`](esphome/duplo-remote-esp32s3.yaml) | 1 kΩ |
| ESP32-C5 / ESP32-C61 (experimentell) | [`-esp32c5.yaml`](esphome/duplo-remote-esp32c5.yaml) / [`-esp32c61.yaml`](esphome/duplo-remote-esp32c61.yaml) | 1 kΩ |
| ESP32-C2 (nicht empfohlen, wenig RAM) | [`duplo-remote-esp32c2.yaml`](esphome/duplo-remote-esp32c2.yaml) | 3,9 kΩ |
| ESP32-H2 (**kein WLAN** – kein Home Assistant) | [`duplo-remote-esp32h2.yaml`](esphome/duplo-remote-esp32h2.yaml) | 1 kΩ |

Der Vorwiderstand ist nötig, weil diese ADCs weniger als 3,3 V messen – ohne ihn erreicht der Hebel zu früh „Vollgas“.
Pinbelegung, Widerstandswerte und Details: **[docs/boards.md](docs/boards.md)** (englisch). Jede YAML enthält ihre
Pinbelegung und die zu meidenden Pins zusätzlich als Kommentar. Eine gedruckte Halterung gibt es nur für die beiden
ESP32-C6-Boards. ESP32-S2 und ESP8266 haben kein Bluetooth und gehen nicht.

## Kurzanleitung

1. Teile aus [`stl/`](stl/) drucken ([Druck & Montage](docs/printing-and-assembly.md)).
2. XIAO verdrahten ([Anschlussplan](docs/wiring.md)) – Poti an **3V3**, nicht 5 V.
3. [`esphome/duplo-remote.yaml`](esphome/duplo-remote.yaml) flashen (erstes Mal per USB, z. B. über web.esphome.io).
4. In den ESPHome-Logs den Zug einschalten, MAC-Adresse ablesen, bei `train_mac` eintragen, neu flashen.
5. Sensor „Throttle voltage“ an beiden Hebel-Anschlägen ablesen und bei `throttle_min` / `throttle_max` eintragen.
6. Optional: [Home-Assistant-Paket](docs/home-assistant.md) einrichten.

## Lizenz

Code und Konfiguration: MIT. 3D-Modelle in `stl/`: Remix des Originalmodells von [Mav_](https://www.printables.com/@Mav__1866170) (Printables),
lizenziert unter [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.de) – Namensnennung,
nicht kommerziell, Weitergabe unter gleichen Bedingungen.
Mav_s eigene ESP32-Firmware ([mav00/LDTrainRemote](https://github.com/mav00/LDTrainRemote), GPL-3.0) wird hier nicht verwendet – diese Fernbedienung läuft mit ESPHome.

LEGO® und DUPLO® sind Marken der LEGO Gruppe. Dieses Projekt steht in keiner Verbindung zur LEGO Gruppe.
