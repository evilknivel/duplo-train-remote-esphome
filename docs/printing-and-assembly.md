# Printing & assembly

## Parts

| File | Notes |
|---|---|
| `stl/body/body.stl` | Floor down. XIAO cradle at the back right, USB-C opening in the back wall. |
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

1. **Heat-set inserts (M3, Ø 3.9 mm holes):**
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
