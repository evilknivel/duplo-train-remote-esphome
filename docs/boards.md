# Supported ESP32 boards

The remote needs a chip with **Bluetooth LE** (connection to the train). **Wi-Fi** is only needed for Home Assistant.
Every ESP32 variant with Bluetooth LE **and Wi-Fi** works with ESPHome's `ble_client`. There is one ESPHome config per chip family
in [`esphome/`](../esphome). All of them have the same functions, entities and names (so the
[Home Assistant package](home-assistant.md) works with every variant); only chip, pins and the throttle calibration differ.

| Chip | Config | Typical boards | Wi-Fi / Home Assistant | Throttle resistor Rv | Status |
|---|---|---|---|---|---|
| ESP32-C6 | [`duplo-remote.yaml`](../esphome/duplo-remote.yaml) | Seeed XIAO ESP32C6 | ✅ | none | ✅ built and in use |
| ESP32-C6 | [`duplo-remote-devkitc6.yaml`](../esphome/duplo-remote-devkitc6.yaml) | ESP32-C6-DevKitC-1 and clones (2× USB-C) | ✅ | none | compiles (RAM 41 %, flash 79 %), not tested on hardware |
| ESP32 (classic) | [`duplo-remote-esp32.yaml`](../esphome/duplo-remote-esp32.yaml) | NodeMCU-32S, ESP32 DevKit V1 (30/38 pins), WROOM-32 boards | ✅ | **3.9 kΩ** | compiles (RAM 55 %, flash 62 %), not tested on hardware |
| ESP32-C3 | [`duplo-remote-esp32c3.yaml`](../esphome/duplo-remote-esp32c3.yaml) | C3 Super Mini, ESP32-C3-DevKitM-1, XIAO ESP32C3 | ✅ | **3.9 kΩ** | compiles (RAM 43 %, flash 67 %), not tested on hardware |
| ESP32-S3 | [`duplo-remote-esp32s3.yaml`](../esphome/duplo-remote-esp32s3.yaml) | ESP32-S3-DevKitC-1 and clones, XIAO ESP32S3 | ✅ | **1 kΩ** | compiles (RAM 40 %, flash 61 %), not tested on hardware |
| ESP32-C5 | [`duplo-remote-esp32c5.yaml`](../esphome/duplo-remote-esp32c5.yaml) | ESP32-C5-DevKitC-1 (dual-band Wi-Fi 6) | ✅ | 1 kΩ (precaution) | experimental: compiles (flash 81 %), pins not checked on a real board |
| ESP32-C61 | [`duplo-remote-esp32c61.yaml`](../esphome/duplo-remote-esp32c61.yaml) | ESP32-C61-DevKitC-1 | ✅ | 1 kΩ (precaution) | experimental: compiles (RAM 63 %, flash 79 %), pins not checked on a real board |
| ESP32-C2 | [`duplo-remote-esp32c2.yaml`](../esphome/duplo-remote-esp32c2.yaml) | ESP8684-DevKitM-1 – **4 MB flash only** (firmware ~1.2 MB does not fit a 2 MB module) | ✅ (very little RAM) | **3.9 kΩ** | not recommended: compiles, but static RAM 72 % (~54 KB left for Wi-Fi + BLE at run time) |

**Not supported:** ESP32-S2 and ESP8266 (no Bluetooth), ESP32-P4 (no radio at all), ESP32-H2 / -H4 (Bluetooth
but no Wi-Fi – the train would work, but without Home Assistant half of the functions are missing).

**Recommendation:** the ESP32-C6 (XIAO or DevKitC-1) – newest chip, ADC up to ~3.3 V (no resistor), plenty of RAM.
A classic ESP32 or an ESP32-C3 is fine as well, e.g. if you already have one; just add the throttle resistor.

**Housing:** only the XIAO ESP32-C6 (`stl/body/body.stl`) and the ESP32-C6-DevKitC-1 (`stl/body/body_devkitc6.stl`)
have a printed holder. The body has plenty of free space at the back right (approx. 35 × 55 mm floor area, ~19 mm
height under the button holder) – other boards up to that size fit there with double-sided foam tape or hot glue;
the USB cable then has to be led through a hole you drill yourself.

Compile results: ESPHome 2026.11.1, ESP-IDF 5.5.6, the RAM figure is static RAM use at build time.

## Pin assignment

All buttons are wired between their GPIO and GND, the internal pull-ups are used (no resistors).
The potentiometer (10 kΩ) goes to 3V3 and GND – **never 5 V** – with the wiper on the ADC pin.

| Function | XIAO C6 | C6 DevKitC-1 | ESP32 | ESP32-C3 | ESP32-S3 | ESP32-C5 | ESP32-C61 | ESP32-C2 |---|---|---|---|---|---|---|---|---|---|
| Throttle pot wiper (ADC1) | GPIO0 (D0) | GPIO0 | GPIO34 | GPIO3 | GPIO8 | GPIO6 | GPIO1 | GPIO0 |
| Horn (yellow) | GPIO1 (D1) | GPIO1 | GPIO32 | GPIO4 | GPIO4 | GPIO3 | GPIO3 | GPIO1 |
| Light (white) | GPIO2 (D2) | GPIO2 | GPIO33 | GPIO5 | GPIO5 | GPIO4 | GPIO4 | GPIO2 |
| Water (blue) | GPIO21 (D3) | GPIO21 | GPIO25 | GPIO6 | GPIO6 | GPIO5 | GPIO5 | GPIO3 |
| Stop (red) | GPIO22 (D4) | GPIO22 | GPIO26 | GPIO7 | GPIO7 | GPIO8 | GPIO6 | GPIO4 |
| Extra button 1 | GPIO23 (D5) | GPIO23 | GPIO27 | GPIO10 | GPIO15 | GPIO9 | GPIO7 | GPIO5 |
| Extra button 2 | GPIO16 (D6) | GPIO19 | GPIO13 | GPIO1 ¹ | GPIO16 ² | GPIO10 | GPIO2 | GPIO6 |

¹ XIAO ESP32C3: GPIO1 is not broken out – use GPIO21 (D6). The XIAO C3 also needs its external U.FL antenna.
² XIAO ESP32S3: GPIO15/16 are not broken out – use GPIO1 (D0) and GPIO2 (D1) for the two extra buttons.

The pins avoid strapping pins (a pressed button at power-up could otherwise change the boot mode), flash/PSRAM pins,
USB pins and on-board LEDs. Each YAML lists the pins to avoid for that chip in its header comment.

## Throttle resistor (Rv)

The ESPHome ADC uses 12 dB attenuation. How far it measures depends on the chip:

| Chip | Usable range at 12 dB | Rv between 3V3 and pot (10 kΩ) | Max. voltage at the wiper | `throttle_max` default |
|---|---|---|---|---|
| ESP32-C6 | ~0 – 3.3 V | none | 3.3 V | 3.20 |
| ESP32-S3 | ~0 – 3.1 V | 1 kΩ | ~3.0 V | 2.95 |
| ESP32 (classic) | ~0.15 – 2.45 V | 3.9 kΩ | ~2.37 V | 2.30 |
| ESP32-C3, ESP32-C2 | ~0 – 2.5 V | 3.9 kΩ | ~2.37 V | 2.30 |
| ESP32-C5, -C61 | not verified | 1 kΩ (precaution) | ~3.0 V | 2.95 |

```
3V3 ──[ Rv ]── pot outer leg
GPIO (ADC) ─── pot wiper (middle leg)
GND ────────── pot other outer leg
```

U_max = 3.3 V × R_pot / (R_pot + Rv). For a different pot value scale Rv accordingly
(3.9 kΩ ≙ 0.39 × R_pot, 1 kΩ ≙ 0.1 × R_pot, next E12 value).
Without the resistor nothing breaks – the upper part of the lever travel just reads "full" because the ADC saturates.
Always calibrate afterwards: read the diagnostic sensor *Throttle voltage* with the lever fully back and fully
forward and enter the values as `throttle_min` / `throttle_max`.

## Changing the logic

The train logic is maintained in [`duplo-remote-devkitc6.yaml`](../esphome/duplo-remote-devkitc6.yaml).
The other chip variants are generated from it (header comments, chip, pins and throttle defaults per chip are defined
in the script):

```bash
python esphome/tools/generate_variants.py
```

`duplo-remote.yaml` (XIAO ESP32-C6) is maintained separately.
