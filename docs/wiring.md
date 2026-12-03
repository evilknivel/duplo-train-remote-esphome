# Wiring

> Other ESP32 chips (classic ESP32, C3, S3, C5, C61, C2, H2): pin tables and throttle resistor in [boards.md](boards.md).

Top view of the XIAO ESP32-C6 (USB-C at the top). All buttons are wired between their pin and GND –
the internal pull-ups are used, no resistors needed.

```
                 ┌──── USB-C ────┐
  pot wiper  ── D0│●             ●│5V        (not used)
  horn       ── D1│●             ●│GND  ──── common GND (all buttons + pot)
  light      ── D2│●             ●│3V3  ──── pot outer leg (+)
  water      ── D3│●   XIAO      ●│D10       free
  stop       ── D4│●  ESP32-C6   ●│D9        free
  extra 1    ── D5│●             ●│D8        free
  extra 2    ── D6│●             ●│D7        free
                 └───────────────┘
```

| XIAO pin | GPIO | Connection |
|---|---|---|
| D0 | GPIO0 | Potentiometer wiper (middle leg) |
| D1 | GPIO1 | Button horn (yellow) |
| D2 | GPIO2 | Button light (white) |
| D3 | GPIO21 | Button water (blue) |
| D4 | GPIO22 | Button stop (red) |
| D5 | GPIO23 | Extra button 1 (Home Assistant) |
| D6 | GPIO16 | Extra button 2 (Home Assistant) |
| 3V3 | – | Potentiometer outer leg |
| GND | – | Potentiometer other outer leg + one leg of every button |

**Important**
- Connect the potentiometer to **3V3, not 5V** – the ADC input does not tolerate 5 V.
  If the lever works the wrong way round, simply swap `throttle_min` / `throttle_max` in the YAML.
- 12 × 12 mm tactile switches have 4 legs; the two legs facing each other across the switch are connected internally.
  Use the two legs on the **same side** (they both point into the same slot of the button holder),
  or two **diagonal** legs – that always works. Check with a multimeter (continuity only while pressed).
- GND can be daisy-chained: the leg opposite the GND leg is connected internally and can pass GND on to the next button.
- Power only via USB-C, the 5V pin stays unused.

## Testing before closing the box

1. Multimeter, continuity: each pin lead ↔ GND beeps **only** while the button is pressed; pin leads never beep against each other.
2. ESPHome logs: every button press shows `'Button …' >> ON`; the sensor *Throttle voltage* changes smoothly when moving the lever.

## Variant: ESP32-C6 DevKitC-1 style board

For a 2× USB-C ESP32-C6 dev board (e.g. MUSE LAB, ESP32-C6-WROOM-1-N4) use
[`esphome/duplo-remote-devkitc6.yaml`](../esphome/duplo-remote-devkitc6.yaml) and
`stl/body/body_devkitc6.stl`. Same functions; the GPIOs are the same as on the XIAO except extra button 2.

| Board label | GPIO | Connection |
|---|---|---|
| 0 | GPIO0 | Potentiometer wiper (middle leg) |
| 1 | GPIO1 | Button horn (yellow) |
| 2 | GPIO2 | Button light (white) |
| 21 | GPIO21 | Button water (blue) |
| 22 | GPIO22 | Button stop (red) |
| 23 | GPIO23 | Extra button 1 (Home Assistant) |
| 19 | GPIO19 | Extra button 2 (Home Assistant) – on the XIAO this is GPIO16, which is "TX" (CH343) here |
| 3V3 | – | Potentiometer outer leg |
| GND | – | Potentiometer other outer leg + one leg of every button (not the two GND pins at the antenna end, see assembly) |

- Do not use: 12/13 (USB D−/D+), 8 (RGB LED), 4/5/8/9/15 (strapping pins), TX/RX (CH343 USB-UART).
- Use the USB-C port labelled **ESP32C6** for power, flashing and logs – it is the one in the back wall.
- No RF-switch code: the XIAO ESP32-C6 needs GPIO3/GPIO14 to select its antenna, this board has its antenna
  directly on the module.
