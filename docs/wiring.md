# Wiring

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
