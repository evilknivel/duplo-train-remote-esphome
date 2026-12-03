# DUPLO Train Remote – ESP32-C6 · ESPHome · Home Assistant

A 3D-printed remote control for the LEGO® DUPLO® app-controlled train (Powered Up "Train Base" hub),
rebuilt around a **Seeed Studio XIAO ESP32-C6** and **ESPHome**, with optional **Home Assistant** integration.

> 🇩🇪 Deutsche Kurzfassung: [README.de.md](README.de.md)

<p align="center"><img src="images/remote.jpg" alt="Remote with six buttons and throttle lever" width="600"></p>

## Features

**Train control (works stand-alone – no Wi-Fi or Home Assistant needed)**
- Connects to the train automatically via Bluetooth LE as soon as the train is switched on
- Throttle lever (potentiometer): forward / stop zone in the centre / reverse, starting at 30 % (the train does not move below that)
- Buttons: **horn**, **light** (cycles through the train's colours), **water refill** sound, **stop** (brakes with sound; the lever has to pass the centre before the train drives again)
- Powered via USB-C (plug in = on) – no battery, no power switch

**Home Assistant (optional)**
- All functions as entities: speed slider, light colour select, sound buttons, connection status, train speed sensor
- Two **extra buttons** on the remote that trigger Home Assistant automations
- Included package ([`homeassistant/`](homeassistant/)):
  - TTS announcement on a (Sonos) speaker when the remote connects
  - Extra buttons play random train-themed announcements / praise
  - A colour light (e.g. TV backlight) follows the train colour and is restored afterwards

<p align="center"><img src="images/home-assistant-dashboard.jpg" alt="Home Assistant dashboard" width="280"></p>

**Hardware changes compared to the original model**
- XIAO ESP32-C6 cradle with USB-C pass-through instead of the ESP32 18650 board, power-switch hole closed
- M3 heat-set inserts and M3 socket head screws everywhere (instead of M2), screws sunk flush into the top plate
- TopPlate: 5.2 mm thick, smooth top (printed top face down), no lugs/text, **6 buttons** instead of 4
- Button caps with a **flat top and flush multi-colour symbol** (two parts per cap)
- Button holder with a third switch column and stiffening

## Build status

This remote was built and is in daily use. Some parts were improved **after** that build, based on what
went wrong, and those changes have **not been printed yet**. Feedback / makes welcome.

| Part | Status |
|---|---|
| ESPHome config, Home Assistant package, wiring | ✅ tested |
| Top plate v2, throttle holder | ✅ printed and in use |
| Body – XIAO cradle **v2** (rigid front stop + side snap beams) | ⚠️ not printed yet. v1 had a snap tab right in the direction of the USB-C insertion force and broke after a few plug cycles (my XIAO is hot-glued). |
| Button holder with stiffening (3rd column) | ⚠️ not printed yet. The printed version without stiffening flexes, so the left buttons stick a little. |
| `stl/retrofit/` braces for an unstiffened holder | ⚠️ not printed yet |
| Button caps **v1.3** (flange clearance cut) | ⚠️ not printed yet. v1.2 caps were printed; on the left side the flange touched the throttle holder and ~1 mm had to be sanded off its edge. v1.3: flange 1.2 mm narrower on the side facing the holder. |

## Repository layout

| Folder | Content |
|---|---|
| [`esphome/`](esphome/) | ESPHome configuration for the remote (XIAO ESP32-C6, plus one config per other ESP32 chip – see [docs/boards.md](docs/boards.md)) |
| [`homeassistant/`](homeassistant/) | Home Assistant package (helper, script, automations) |
| [`stl/`](stl/) | Ready-to-print modified parts (see licence note) |
| [`cad/`](cad/) | Python scripts that generate the modified parts from the original STL files |
| [`docs/`](docs/) | Wiring, printing & assembly, Home Assistant setup |
| [`CHANGELOG.md`](CHANGELOG.md) | What changed since the printed build |

## Bill of materials

| Qty | Part |
|---|---|
| 1 | Seeed Studio XIAO ESP32-C6 – or an ESP32-C6 DevKitC-1 style board with 2× USB-C (see below) |
| 6 | Tactile switch 12 × 12 × 7.3 mm |
| 1 | Potentiometer 10 kΩ (throttle) |
| 15 | M3 heat-set insert, short version M3 × 5.7 mm, Ø 4.6 mm (e.g. CNC Kitchen) – holes are Ø 4.0 mm, ≥ 6.9 mm deep |
| 15 | M3 × 6 (or × 8) socket head screw, DIN 912 / ISO 4762 |
| – | Wire (~15–25 cm per lead), heat shrink, USB-C cable + 5 V power supply |
| – | PLA in several colours (multi-colour printer recommended for the button caps) |

### Alternative board: ESP32-C6 DevKitC-1 style

Instead of the XIAO you can use a larger ESP32-C6 dev board with 2× USB-C (e.g. MUSE LAB, ESP32-C6-WROOM-1-N4).
It has the same chip, so the throttle (ADC up to ~3.3 V) and BLE + Wi-Fi work the same.
Use `stl/body/body_devkitc6.stl` (same outside and mounting points, holder for the dev board),
[`esphome/duplo-remote-devkitc6.yaml`](esphome/duplo-remote-devkitc6.yaml) and the pin table in
[docs/wiring.md](docs/wiring.md#variant-esp32-c6-devkitc-1-style-board). ⚠️ Not printed yet, and the holder
dimensions come from the seller's drawing – check your board first ([details](docs/printing-and-assembly.md#variant-esp32-c6-devkitc-1-style-board)).

### Other ESP32 chips

Every ESP32 with Bluetooth LE works. There is a ready-made ESPHome config for each chip family – same functions and
entity names, only the pins differ:

| Chip | Config | Throttle resistor (3V3 → pot) |
|---|---|---|
| ESP32 (classic: NodeMCU-32S, DevKit V1) | [`duplo-remote-esp32.yaml`](esphome/duplo-remote-esp32.yaml) | 3.9 kΩ |
| ESP32-C3 (Super Mini, DevKitM-1, XIAO C3) | [`duplo-remote-esp32c3.yaml`](esphome/duplo-remote-esp32c3.yaml) | 3.9 kΩ |
| ESP32-S3 (DevKitC-1, XIAO S3) | [`duplo-remote-esp32s3.yaml`](esphome/duplo-remote-esp32s3.yaml) | 1 kΩ |
| ESP32-C5 / ESP32-C61 (experimental) | [`-esp32c5.yaml`](esphome/duplo-remote-esp32c5.yaml) / [`-esp32c61.yaml`](esphome/duplo-remote-esp32c61.yaml) | 1 kΩ |
| ESP32-C2 (not recommended, little RAM) | [`duplo-remote-esp32c2.yaml`](esphome/duplo-remote-esp32c2.yaml) | 3.9 kΩ |
| ESP32-H2 (**no Wi-Fi** – no Home Assistant) | [`duplo-remote-esp32h2.yaml`](esphome/duplo-remote-esp32h2.yaml) | 1 kΩ |

The resistor is needed because these ADCs measure less than 3.3 V – without it the lever reaches "full" too early.
Pin tables, resistor values and details: **[docs/boards.md](docs/boards.md)**. Each YAML also lists its pins and
the pins to avoid in its header. Only the two ESP32-C6 boards have a printed holder in the body.
ESP32-S2 and ESP8266 have no Bluetooth and cannot be used.

## Quick start

1. **Print** the parts from [`stl/`](stl/) – see [docs/printing-and-assembly.md](docs/printing-and-assembly.md).
2. **Wire** the XIAO – see [docs/wiring.md](docs/wiring.md).
3. **Flash** [`esphome/duplo-remote.yaml`](esphome/duplo-remote.yaml) with ESPHome (first time via USB, e.g. [web.esphome.io](https://web.esphome.io)).
4. **Find the train's MAC address:** open the ESPHome logs and switch the train on – the log shows
   `>>> LEGO hub found: name 'Train Base' MAC xx:xx:xx:xx:xx:xx`. Enter it as `train_mac` and flash again (OTA).
5. **Calibrate the throttle:** read the diagnostic sensor *Throttle voltage* with the lever fully back and fully forward
   and enter the values as `throttle_min` / `throttle_max`.
6. Optional: set up the [Home Assistant package](docs/home-assistant.md).

## Credits

- Original idea and Espruino remote: [Wooden Bluetooth Remote for Lego Duplo Train](https://www.instructables.com/Wooden-Bluetooth-Remote-for-Lego-Duplo-Train/) by James Clarke
- 3D model this project is based on: [Remote compatible with LEGO Duplo Train using ESP32](https://www.printables.com/model/878210-remote-compatible-with-lego-duplo-train-using-esp3) by [Mav_](https://www.printables.com/@Mav__1866170) on Printables, licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
  – Mav_'s own ESP32 firmware (PlatformIO, GPL-3.0) is at [mav00/LDTrainRemote](https://github.com/mav00/LDTrainRemote); this project does not use that code, the remote here runs on ESPHome.
  (The model is itself an adaptation of [Remote compatible with BRICK Duplo Train on ESP32](https://makerworld.com/en/models/462749))
- BLE commands for ESPHome: [Lego Duplo train control with ESPHome](https://community.home-assistant.io/t/lego-duplo-train-control-with-esphome/637816) (Home Assistant Community)

## Licence

- Code, ESPHome and Home Assistant configuration, build scripts: [MIT](LICENSE)
- 3D models in [`stl/`](stl/): remix of the original model by [Mav_](https://www.printables.com/@Mav__1866170), licensed under
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (attribution, **non-commercial**, share alike) – see [stl/README.md](stl/README.md).

LEGO® and DUPLO® are trademarks of the LEGO Group, which does not sponsor, authorise or endorse this project.
