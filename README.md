# macropad

A 9-key macropad I'm building for Hack Club's Hackpad, shipping through Stardance.
Nine hotswap keys in a 3x3 grid, a knob, a little screen, and RGB under every key.
Runs on a Seeed XIAO RP2040.

## What it does

- 3x3 hotswap keys, MX compatible, swap switches whenever
- rotary encoder for volume (and brightness on the second layer)
- 0.91" OLED that shows the active layer
- per-key SK6812 RGB with a few animations
- two layers: everyday editing on top, RGB controls underneath

Default keymap is copy / paste / cut, undo / redo / save, and a function key plus
media controls. All of it is editable in one Python file.

## Why it's built the way it is

The XIAO only gives you 11 GPIO. Nine keys on a matrix, an encoder, an RGB line, and
an I2C screen use every single one. That's why the encoder is rotate-only with no
click, I'd rather keep the ninth key. The full reasoning is in `hardware/DESIGN.md`,
including the pin map and the matrix wiring.

## Repo layout

```
hardware/   DESIGN.md - pin map, BOM, matrix, KiCad wiring steps
firmware/   KMK firmware (code.py, boot.py) + flashing guide
case/       case.py generates the STEP files, plus a README
docs/       BUILD.md, KICAD-WALKTHROUGH.md (click-by-click), LOOKOUT.md
Macropad/   the KiCad project itself
```

## Quick start

Make the case files:
```
pip install -r requirements.txt
python case/case.py
```

Flash the firmware: see `firmware/README.md`. Short version, put CircuitPython on the
XIAO, copy the KMK library and `code.py` onto the drive, done.

## Status

- [x] feature set and pin budget decided
- [x] firmware written (keys, encoder, RGB, OLED)
- [x] case STEP files generating from script
- [] schematic redone clean in KiCad
- [ ] PCB routed and Gerbers exported
- [ ] PCB ordered, parts soldered, assembled

## Credit

Hackpad is a YSWS by Hack Club. I used AI to help with the design and firmware, then
built and assembled the hardware myself.
