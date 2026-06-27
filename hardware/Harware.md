# Hardware design

This is the 9-key macropad I'm building for Hackpad. Brain is a Seeed XIAO RP2040.
Nine hotswap keys in a 3x3 grid, a rotary encoder on the side, a little OLED up top,
and an RGB LED under every key.

I wrote this doc mostly for myself, so when someone asks "why'd you do it that way"
I don't have to remember from scratch. Past me forgets things.

## Parts (BOM)

Most of this comes in the Hackpad kit. Quantities are for one board.

| Ref | Part | Qty | Notes |
|-----|------|-----|-------|
| U1 | Seeed XIAO RP2040 | 1 | the microcontroller, USB-C is on this board |
| SW1-SW9 | Cherry MX compatible switch | 9 | your choice of feel, mine are tactile |
| - | Kailh MX hotswap socket | 9 | so I can swap switches without resoldering |
| D1-D9 | 1N4148 diode | 9 | one per key, gives proper rollover |
| LED1-LED9 | SK6812 MINI-E | 9 | per-key RGB, south facing |
| ENC1 | EC11 rotary encoder | 1 | volume / scroll knob |
| OLED1 | SSD1306 0.91" 128x32 | 1 | I2C, 4 pins (VCC GND SCL SDA) |
| - | MX keycaps | 9 | |
| - | encoder knob | 1 | |
| - | M2 screws + standoffs | 4 sets | hold the case together |

## Why these choices

A few things I decided on purpose, not by accident:

- **Hotswap sockets.** I want to try different switches later. Also if I cook a
  switch with the soldering iron I'm not stuck.
- **Diodes on every key.** Without them, pressing three keys in certain corners
  makes the board report keys you never touched (ghosting). One cheap diode per key fixes it.
- **3x3 matrix instead of wiring 9 keys straight to pins.** Nine direct keys would
  burn nine GPIO. The XIAO doesn't have that many to spare once you add RGB, the
  encoder, and the screen. A matrix needs only 6 pins for 9 keys.

## The GPIO budget (this is the tight part)

The XIAO RP2040 only breaks out 11 usable GPIO (D0 through D10). Here's where they all go:

| Function | Pins used | Which pads |
|----------|-----------|------------|
| Key matrix (3 rows + 3 cols) | 6 | D0 D1 D2 (rows), D3 D7 D8 (cols) |
| Rotary encoder (A + B) | 2 | D9, D10 |
| RGB data line | 1 | D6 |
| OLED I2C (SDA + SCL) | 2 | D4, D5 |
| **Total** | **11** | all of them |

That's the whole budget, gone. So the encoder's push-click does not fit.
I chose to keep all 9 keys and run the encoder as rotate-only (volume up/down).
If I ever want the click back, the trade is dropping to 8 keys, which frees the
pin the click needs. For a 9-key pad I'd rather have the ninth key than a mute button
I can do with a keystroke anyway.

## Full pin map

| XIAO pad | RP2040 GPIO | Role |
|----------|-------------|------|
| D0 | GP26 | matrix ROW 0 |
| D1 | GP27 | matrix ROW 1 |
| D2 | GP28 | matrix ROW 2 |
| D3 | GP29 | matrix COL 0 |
| D7 | GP1  | matrix COL 1 |
| D8 | GP2  | matrix COL 2 |
| D9 | GP4  | encoder A |
| D10| GP3  | encoder B |
| D6 | GP0  | RGB data (SK6812 chain in) |
| D4 | GP6  | OLED SDA |
| D5 | GP7  | OLED SCL |
| 3V3| -    | power to LEDs, OLED, encoder common |
| 5V | -    | not used (LEDs run fine off 3V3 at this count) |
| GND| -    | common ground |

## Key matrix layout

Physical 3x3 grid. Row/col assignment:

```
        COL0(D3)   COL1(D7)   COL2(D8)
ROW0(D0)  SW1        SW2        SW3
ROW1(D1)  SW4        SW5        SW6
ROW2(D2)  SW7        SW8        SW9
```

### Diode wiring (do this consistently)

For each key: one switch terminal goes to its COLUMN line. The other switch terminal
goes to the diode's anode. The diode's cathode (the end with the painted stripe) goes
to the ROW line. So the path is COL -> switch -> diode anode -> cathode -> ROW.

That's "COL2ROW" orientation, which matches the firmware setting. If after flashing
a keypress shows up at the wrong spot or keys ghost, you don't rewire anything:
just flip `DiodeOrientation.COL2ROW` to `ROW2COL` in `code.py`. Hardware stays put.

## RGB chain

The nine SK6812 MINI-E LEDs are daisy chained. Data flows DIN -> DOUT -> next DIN.

- First LED's DIN comes from D6 (GP0).
- Each LED's DOUT feeds the next LED's DIN.
- All LEDs share 3V3 and GND.
- Order matters for animations. I'm chaining in a boustrophedon (snake) so the
  firmware index lines up with the physical grid. Index 0 is under SW1.

Snake order, following the data line:
```
SW1 -> SW2 -> SW3
                |
SW6 <- SW5 <- SW4
 |
SW7 -> SW8 -> SW9
```
LED index 0..8 = SW1, SW2, SW3, SW4, SW5, SW6, SW7, SW8, SW9 if you route it as a
plain left-to-right top-to-bottom chain instead. Pick one and keep the firmware map matching.
I'm using plain row order (0=SW1 ... 8=SW9) because it's easier to reason about.

## OLED

0.91" SSD1306, 128x32, talks I2C. Four pins: VCC to 3V3, GND to GND, SCL to D5,
SDA to D4. Default address is 0x3C. If yours is dark, it might be 0x3D, change it in firmware.

## Encoder

EC11. It has two sides:
- Two pins (A and B) plus a common for the rotation. A -> D9, B -> D10, common -> GND.
- Two pins for the push switch. Not connected, since we ran out of GPIO. Leave the
  pads empty or don't populate that part of the footprint.

## KiCad: how to wire it up (step by step)

I already have an old 3-key sketch. I'm redoing the schematic clean. Order I'm following:

1. Place U1 (XIAO), the 9 SW_Push symbols, 9 diodes (D from device library, 1N4148),
   9 SK6812MINI-E, the encoder, and the OLED (use a 4-pin Conn_01x04 if there's no
   dedicated symbol).
2. Draw the matrix. Use net labels, not a spaghetti of wires. Label the row nets
   ROW0/ROW1/ROW2 and the column nets COL0/COL1/COL2. Drop a label on the matching
   XIAO pin too. KiCad joins same-named labels automatically, much cleaner.
3. Each switch: terminal 1 to its COL label, terminal 2 to diode, diode to ROW label.
4. RGB: label the chain nets. XIAO D6 -> LED1 DIN. LED1 DOUT -> LED2 DIN. And so on.
   Tie every LED VDD to a +3V3 label and VSS/GND to GND.
5. Encoder A/B to D9/D10, common to GND.
6. OLED four pins to 3V3, GND, D5 (SCL), D4 (SDA).
7. Run the electrical rules check (ERC). Fix every warning that isn't just a
   "no footprint" note. Unconnected pins are the usual gotcha.
8. Assign footprints: MX hotswap for switches, SOD-123 (or THT) for diodes,
   the SK6812 MINI-E footprint from the care package, EC11 footprint, OLED header.
9. Update PCB from schematic, place parts, route. Keep the LED data line short
   and going LED to LED. Pour a ground fill on the back.
10. DRC, then export Gerbers for JLCPCB.

## Sanity checks before ordering the PCB

- Every switch has exactly one diode, all pointing the same way.
- LED data is a single chain, no branches.
- USB-C end of the XIAO points to the edge of the board so the cable can reach.
- Mounting holes match the case (see the case folder, M2 holes).
