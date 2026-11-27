# Home Assistant integration

After flashing, Home Assistant discovers the remote automatically (Settings → Devices & services → ESPHome).

## Entities (device "Duplo Remote")

| Entity | Purpose |
|---|---|
| `binary_sensor.duplo_remote_train_connected` | Train connected via Bluetooth |
| `select.duplo_remote_light` | Train light colour – also reports changes made with the button on the remote |
| `number.duplo_remote_speed` | Speed −100 … 100 % |
| `sensor.duplo_remote_train_speed` | Current speed (from lever or Home Assistant) |
| `button.duplo_remote_horn` / `_steam` / `_water_refill` / `_departure` / `_stop` | Sounds / stop |
| `binary_sensor.duplo_remote_button_*` | Physical buttons |
| `binary_sensor.duplo_remote_extra_button_1` / `_2` | Extra buttons for your own automations |
| `switch.duplo_remote_bluetooth_connection` | Enable/disable the Bluetooth connection (e.g. bedtime) |
| `sensor.duplo_remote_throttle_voltage` | Diagnostic, for calibrating the lever |

If the device is assigned to an area, Home Assistant may add the area to new entity ids
(e.g. `sensor.living_room_duplo_remote_train_speed`) – check the ids in the device page.

## Package

[`homeassistant/duplo_remote_package.yaml`](../homeassistant/duplo_remote_package.yaml) contains:

- **Announcement on connect** – "Duplo train control ready"
- **Extra button 1** – random station announcement ("Next stop: playroom …")
- **Extra button 2** – random praise ("Well done, train driver!")
- **Light follows train colour** – a colour light (e.g. TV backlight) takes the train colour at full brightness.
  Before the first change the light state is saved; it is restored when the train colour is set to *Off*,
  the train disconnects, or the remote is unplugged (after 30 s unreachable).

Replace the placeholders `media_player.your_speaker`, `light.your_light` (and the TTS engine if you don't use
Home Assistant Cloud) before loading it. Texts and the announcement volume can be changed in the file.

**Notes**
- Announcements use `media_player.play_media` with `announce: true` and a fixed `extra: volume`
  (Sonos: running music/TV is ducked and resumed).
- Gradient or dynamic lights (e.g. Philips Hue gradient strips / dynamic scenes) cannot be restored from a
  snapshot. Create a scene for the normal look in the Hue app and enable the commented block in the automation.
- If another automation turns the same light on with a plain `light.turn_on`, the light may come back in the last
  train colour – activate your normal scene there instead.
