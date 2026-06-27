# Case

3D printable case, generated from `case.py` with build123d. The script spits out
STEP files, which is the format Hackpad asks for.

## Generate the files

```
pip install build123d
python case/case.py
```

You get three files in `case/build/`:

- `top_plate.step` - the switch plate. 3x3 MX cutouts, a hole for the encoder, a
  window for the OLED, four screw holes.
- `bottom_case.step` - the tray. Walls, a floor, four screw bosses, a USB-C notch.
- `macropad_case.step` - both stacked, just so I can check the fit before printing.

## Printing

- 0.2mm layers is fine. PLA or PETG.
- The plate prints flat, cutouts up. No supports needed.
- The tray prints open-side up. No supports needed either.
- Four M2 screws hold the plate down onto the bosses. They self-tap into the 1.6mm
  holes, so don't print those holes bigger.

## Changing it

Everything is parameters at the top of `case.py`. Want thicker walls, a deeper tray,
a different screw size? Change the number, run it again. The grid stays centred on
the origin, the plate grows to fit. If you move the encoder or screen in the PCB,
move `ENC_X/ENC_Y` and `OLED_X/OLED_Y` to match.

Plate comes out around 80 x 79 mm with the current numbers.
