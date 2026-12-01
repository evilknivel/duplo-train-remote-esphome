# CAD build scripts

The modified parts are generated from the **original STL files** with Python
([manifold3d](https://github.com/elalish/manifold) for booleans, [trimesh](https://trimesh.org) for STL I/O).
That way the changes are reproducible and documented. The original files are available from the original model page
(CC BY-NC-SA 4.0); the generated parts are published in [`stl/`](../stl) under the same licence.

## Usage

```bash
pip install -r cad/requirements.txt
# put the original files into cad/originals/ (names below)
python cad/scripts/build_all.py        # writes everything to stl/
```

Expected originals in `cad/originals/`:

| File | Used by |
|---|---|
| `RLDT - Body v1.0.stl` | `body.py` |
| `RLDT - TopPlate v1.0.stl` | `body_devkitc6.py` | Variant for an ESP32-C6 DevKitC-1 style board: takes the finished `body.stl`, removes the XIAO cradle, closes its USB-C opening, adds a holder for the dev board (front stop with lip, support ribs, snap beams at the back corners) and a USB-C opening for the native port. Needs no original file. Board dimensions are constants at the top (marked `(*)`) |
| `topplate.py` |
| `RLDT - Throttle Stick Holder v1.0.stl` | `throttle_holder.py` |
| `RLDT - Button Holder v1.0.stl` | `button_holder.py` |
| `RLDT - Button Light / Music / Stop / Water v1.0.stl` | `buttons.py` |

Each script can also be run on its own – see the usage line at the top of each file.

## What the scripts change

| Script | Changes |
|---|---|
| `body.py` | Removes the 4 standoffs of the ESP32 18650 board, closes the old USB and switch openings, adds a cradle for the XIAO ESP32-C6 (v2: rigid front stop + two horizontal snap beams that flex sideways, USB-C opening with pocket for the plug overmould), M3 insert holes Ø 4.0 × 6.8 mm for the lid screws (CNC Kitchen M3 × 5.7: hole Ø 4.0, ≥ 6.7 mm deep) |
| `topplate.py` | Rebuilds the plate 5.2 mm thick without lugs and text, 6 button holes, chamfers instead of fillets (printed top face down), counterbores for M3 socket head screws, lever-holder screws moved 3.5 mm outward, 5th button-holder screw |
| `throttle_holder.py` | M3 insert bosses (Ø 8 mm), moved 3.5 mm outward |
| `button_holder.py` | M3 insert posts (Ø 8 mm), third switch column, stiffening plate + 5th screw post (`--no-stiffening` to omit) |
| `buttons.py` | Flat top, flush 1 mm symbol inlay as separate part, shaft +3 mm, flange 1.2 mm narrower on the throttle-holder side (v1.3), two extra caps (speaker, star) |
| `brace.py` | Glue-on braces for a button holder without stiffening |

Key dimensions (clearances, insert diameter, thicknesses) are constants at the top of each script.
