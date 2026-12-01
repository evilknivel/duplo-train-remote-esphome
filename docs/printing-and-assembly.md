# Printing & assembly

## Parts

| File | Notes |
|---|---|
| `stl/body/body.stl` | Floor down. XIAO cradle at the back right, USB-C opening in the back wall. |
| `stl/body/body_devkitc6.stl` | **Instead of** `body.stl` if you use an ESP32-C6 DevKitC-1 style board (see below). Floor down. |
| `stl/body/holder_test_devkitc6.stl` | Optional: the dev board holder with a piece of floor and back wall, to check the fit first. |
| `stl/topplate/topplate_print.stl` | Already oriented **top face down** for a smooth top. No supports (the counterbore floors bridge fine). |
| `stl/throttle-holder/throttle_holder.stl` | As provided. |
| `stl/button-holder/button_holder.stl` | Base down. Includes the third switch column and the 5th screw post. |
| `stl/buttons/button_<name>_base.stl` + `_symbol.stl` | Load **both files together** → "load as one object with multiple parts" → assign a second colour to the symbol. Top up. Ironing on the top layer looks great. |
| `stl/retrofit/brace_upper.stl`, `brace_lower.stl` | Only for a button holder built without stiffening (`--no-stiffening`). Glue face on the bed. |
| `stl/body/cradle_test.stl` | Optional: just the XIAO cradle cut out of the body (~20 min) to check the fit and the snaps before printing the whole body. |
| Throttle stick | Use the original file unchanged. |

`stl/topplate/topplate_assembly.stl` is the same plate in assembly orientation (for checking fits in CAD).

Button caps: `light`, `music` (horn), `stop`, `water` replace the originals; `speaker` and `star` are for the two extra buttons.
The caps are 3 mm longer than the originals to match the thicker top plate.

## Assembly

1. **Heat-set inserts (M3 × 5.7 mm, e.g. CNC Kitchen; Ø 4.0 mm holes, ≥ 6.9 mm deep, ≥ 1.87 mm wall):**
   Set the soldering iron to printing temperature + 10–20 °C.
   6 × body (lid screws), 5 × button holder, 4 × throttle holder.
2. **XIAO (cradle v2, not printed yet):** slide the USB-C connector into the opening in the back wall at an angle,
   then press the front edge down until the two side snap beams click over the board. Plugging in the cable pushes
   the board against the rigid front stop, not against the snaps. Pin headers pointing down fit (9.5 mm clearance),
   soldered wires work too. To remove: spread the two beams outward slightly and lift the front edge.
   If the cradle ever breaks: a few dots of hot glue on the rails hold the board fine.
3. **Buttons:** place the switches between the guide ridges of the button holder (legs towards the slots), bend the
   legs down through the slots and solder the wires underneath.
4. Screw the button holder (5 screws) and the throttle holder (4 screws) to the top plate from above with
   **M3 × 6 socket head screws** – the heads sit flush in the counterbores.
5. Wire everything to the XIAO ([wiring](wiring.md)), test, then close the lid with 6 × M3 × 6 (or × 8).

## Test print

To check the XIAO fit and the USB-C cable before printing the whole body, generate a cut-out of the cradle area
(e.g. in your slicer with a cutting plane, region x 53–81 mm, y 31–60 mm of `body.stl`).

## Variant: ESP32-C6 DevKitC-1 style board

`stl/body/body_devkitc6.stl` has the same outside, lid screws and mounting points as `body.stl`; only the XIAO cradle
is replaced by a holder for a 2× USB-C ESP32-C6 dev board (e.g. MUSE LAB, ESP32-C6-WROOM-1-N4).
The board lies flat at the back right, component side up, USB-C ports towards the back wall, and sits under the
button holder with ~19 mm of room above the PCB. Only the port labelled **ESP32C6** (native USB) is reachable from
outside; it is used for power, flashing and logs.

**Check your board first.** The default dimensions come from the seller's dimension drawing (54 × 28 mm overall,
including USB-C receptacles and antenna tab). Check them with calipers, adjust the constants marked `(*)` at the top of `cad/scripts/body_devkitc6.py` and rebuild
(`python cad/scripts/body_devkitc6.py stl/body/body.stl stl/body/body_devkitc6.stl stl/body/holder_test_devkitc6.stl`):

| Constant | Default | What to measure |
|---|---|---|
| `PCB_W` | 28.0 | board width across the two pin rows |
| `L_STOP` | 47.5 | front edge of the main PCB (beside the antenna tab) → front face of the USB-C receptacles |
| `ANT_W` / `ANT_L` | 18.6 / 6.5 | width of the module / how far the antenna tab sticks out in front of the PCB |
| `USB_OFF` | 7.5 | centre of the "ESP32C6" USB-C port → board centre line |
| `PCB_T` | 1.6 | PCB thickness |

Print `holder_test_devkitc6.stl` (~30 min) before the whole body.

**Mounting:** solder the wires (or down-facing pin headers, up to 9.5 mm) first. Tilt the board, push the front edge
of the PCB under the two lips of the front stop, then press the USB end down until the two snap beams click over
the board. The plug insertion force goes into the rigid front stop. Leave the two corner pins at the front edge
(GND on both rows) free – the lips sit right next to them; use the other GND pins.
