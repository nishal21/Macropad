# Firmware (KMK)

This runs KMK, which is a keyboard firmware written in CircuitPython. No compiling.
You copy Python files onto the board and it just runs. That's the whole appeal.

## What's here

- `code.py` - the keyboard. Matrix, encoder, RGB, OLED, keymap. Edit this.
- `boot.py` - tiny startup config, names the drive. You can ignore it.

## Flashing it, start to finish

1. **Put CircuitPython on the XIAO.**
   - Grab the XIAO RP2040 build of CircuitPython from circuitpython.org.
   - Hold BOOT on the XIAO, tap RESET, let go. It mounts as a drive called `RPI-RP2`.
   - Drag the `.uf2` onto that drive. It reboots and now shows up as `CIRCUITPY`.

2. **Add the KMK library.**
   - Download KMK (github.com/KMKfw/kmk_firmware), grab the `kmk/` folder.
   - Copy that whole `kmk/` folder onto the `CIRCUITPY` drive.
   - For the OLED you also need `adafruit_display_text` and the SSD1306 deps from
     the CircuitPython library bundle. Drop them in `CIRCUITPY/lib/`.

3. **Copy this firmware.**
   - Copy `code.py` and `boot.py` to the root of `CIRCUITPY`.
   - The board restarts and starts acting like a keyboard.

4. **Test before the case goes on.**
   - Open a text editor, tap each key, confirm copy/paste/etc fire.
   - Twist the encoder, volume should move.
   - Hold the bottom-left key (FN) and tap the top row, colors should change.

## If something's wrong

- **A key types the wrong thing or nothing.** Matrix wiring. Re-check which switch
  is on which row/col. Quick software fix to try first: change `DiodeOrientation.COL2ROW`
  to `ROW2COL` in `code.py`.
- **No lights.** Check the data pin is D6 and the chain isn't broken. `num_pixels`
  must match how many LEDs you actually soldered.
- **Screen is blank.** Try address `0x3D` instead of `0x3C`. Or comment out the
  whole display block, the keyboard runs fine without it.
- **Board keeps resetting / lights flicker.** Brightness too high pulling too much
  current. Lower `val_limit`.

## The keymap, in plain terms

Base layer:
```
copy   paste  cut
undo   redo   save
FN     mute   play/pause
```
Hold FN (bottom-left) for the second layer:
```
hue+   sat+   bright+
hue-   sat-   bright-
FN     rgb on/off   next effect
```
Encoder is volume normally, brightness while FN is held.

Change any of it by editing the `keyboard.keymap` lists in `code.py`. KMK keycodes
are documented in the KMK repo under `docs/`.
