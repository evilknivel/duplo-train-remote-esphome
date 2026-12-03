# Changelog

## Unreleased (printed parts not yet verified)
- **ESPHome configs for every ESP32 chip with Bluetooth LE:** classic ESP32 (NodeMCU-32S / DevKit V1), ESP32-C3,
  -S3, -C5, -C61, -C2 and -H2 (stand-alone, no Wi-Fi). Same functions and entity names; pins, pins to avoid and the
  throttle series resistor (3.9 kΩ for ESP32/C3/C2, 1 kΩ for S3/C5/C61/H2) documented in each YAML and in
  `docs/boards.md`. Generated from `duplo-remote-devkitc6.yaml` by `esphome/tools/generate_variants.py`.
- **Heat-set insert holes Ø 3.9 → Ø 4.0 mm** (body, button holder, throttle holder) to match the recommended hole of
  standard M3 × 5.7 inserts (CNC Kitchen: Ø 4.0, ≥ 6.7 mm deep, ≥ 1.6 mm wall). Checked: depth ≥ 6.9 mm, wall ≥ 1.87 mm.
- **Alternative board: ESP32-C6 DevKitC-1 style** (e.g. MUSE LAB, 2× USB-C, CH343). New body variant
  `stl/body/body_devkitc6.stl` (`cad/scripts/body_devkitc6.py`, built from `body.stl`): the XIAO cradle is replaced
  by a holder for the larger board (rigid front stop with hold-down lip, two support ribs, snap beams at the back
  corners), USB-C opening moved to the native "ESP32C6" port. Outer shape, lid screws and all mounting points are
  unchanged. Matching ESPHome config `esphome/duplo-remote-devkitc6.yaml` (no XIAO RF switch, extra button 2 on GPIO19).
  Board dimensions from the seller's drawing (54 × 28 mm) – check your board first (see `docs/wiring.md`).
- **Body:** XIAO cradle v2 – the v1 snap tab sat in line with the USB-C insertion force and broke.
  Now a rigid 4 mm front stop takes the force; two horizontal snap beams at the front corners hold the board
  down and flex sideways (in the layer plane, i.e. along the strong direction of an FDM print).
- **Button caps v1.3:** retaining flange reduced from r 16.6 to r 15.4 mm on the half facing the throttle
  holder (where ~1 mm had to be sanded off on the printed build). Every cap still fits every position.

## 0.1.0
- First published version, built and in use (cradle v1, caps v1.2, button holder without stiffening).
