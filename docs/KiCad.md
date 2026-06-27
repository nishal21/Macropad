# KiCad



## Part 1: Place all symbols

Press **`A`** to add a symbol. Search and place each item. Spread them out so wires fit.

| What to search                    | How many | Reference names |
| --------------------------------- | -------- | --------------- |
| `MOUDLE-SEEEDUINO-XIAO`           | 1        | U1              |
| `SW_Push`                         | 9        | SW1 … SW9       |
| `D` (Device library, pick 1N4148) | 9        | D1 … D9         |
| `SK6812MINI-E`                    | 9        | LED1 … LED9     |
| `Rotary_Encoder` or `EC11`        | 1        | ENC1            |
| `Conn_01x04` (connector, 4 pins)  | 1        | J1 (OLED)       |

**Rename references:** hover a part → **`E`** (edit) → change Reference field (e.g. SW1).

Arrange keys in a 3×3 block on the page so it matches the real board:

```
SW1  SW2  SW3
SW4  SW5  SW6
SW7  SW8  SW9
```

Put U1 off to the left. Put LED1–LED9 in a row below or beside the switches.

---

## Part 2: Power symbols (3V3 and GND)

You need global power labels, not long power wires everywhere.

1. Press **`P`** (add power symbol).
2. Search **`GND`** → place several copies near switches, LEDs, encoder, OLED.
3. Press **`P`** again → search **`+3V3`** or **`3V3`** → place near LEDs and OLED.

If `+3V3` doesn't exist in your KiCad version, use **`#PWR`** custom or a **`+3.3V`** symbol from the power library.

---

## Part 3: Net labels (this replaces messy wires)

**Net labels** are text that says "these points connect" without drawing a wire across the whole page.

Press **`L`** (label tool). Type the net name. Place on a wire stub or pin.

### Row and column labels (matrix)

Create these labels and attach them to the right places:

| Label  | Goes on                                                       |
| ------ | ------------------------------------------------------------- |
| `ROW0` | XIAO pin **D0**, and cathode side of diodes for SW1, SW2, SW3 |
| `ROW1` | XIAO pin **D1**, and cathode side of D4, D5, D6               |
| `ROW2` | XIAO pin **D2**, and cathode side of D7, D8, D9               |
| `COL0` | XIAO pin **D3**, and column side of SW1, SW4, SW7             |
| `COL1` | XIAO pin **D7**, and column side of SW2, SW5, SW8             |
| `COL2` | XIAO pin **D8**, and column side of SW3, SW6, SW9             |

### One key, wired the same every time (SW1 example)

For **each** switch + diode pair:

```
COL? ----[switch pin 1]
              |
         [switch pin 2] ---- diode ANODE (no stripe)
                              |
                         diode CATHODE (stripe) ---- ROW?
```

Steps for SW1:

1. Press **`W`** (wire). Draw a short wire from SW1 pin 1.
2. Press **`L`**, type `COL0`, place on that wire.
3. Wire SW1 pin 2 to D1 anode (triangle side, not the stripe bar).
4. Wire D1 cathode (stripe) to a wire with label `ROW0`.

Repeat for all 9 keys using the table in `hardware/DESIGN.md`:

- SW1, SW4, SW7 → COL0
- SW2, SW5, SW8 → COL1
- SW3, SW6, SW9 → COL2
- SW1–SW3 → ROW0, SW4–SW6 → ROW1, SW7–SW9 → ROW2

**Diode stripe:** in KiCad the cathode is the bar. All 9 diodes point the same way (stripe toward the row).

---

## Part 4: RGB LED chain

Press **`L`** for these nets:

| Label                   | Connection                                      |
| ----------------------- | ----------------------------------------------- |
| `RGB_DATA`              | XIAO **D6** → LED1 **DIN**                      |
| (wire, no label needed) | LED1 **DOUT** → LED2 **DIN** → … → LED9 **DIN** |
| `+3V3`                  | every LED **VDD** (or VCC) pin                  |
| `GND`                   | every LED **GND** / **VSS** pin                 |

Chain order on the PCB (for firmware): LED1 under SW1, LED2 under SW2, … LED9 under SW9 (left to right, top to bottom).

On the schematic you can draw them in a line: DIN→DOUT→DIN→DOUT.

---

## Part 5: Encoder (rotate only)

| Label   | Connection                   |
| ------- | ---------------------------- |
| `ENC_A` | XIAO **D9** → encoder A pin  |
| `ENC_B` | XIAO **D10** → encoder B pin |
| `GND`   | encoder common / C pin       |

Do **not** wire the encoder push switch (no free pin). Leave those pins unconnected or mark **No connect** (see ERC below).

---

## Part 6: OLED (4-pin header J1)

| J1 pin | Net                           |
| ------ | ----------------------------- |
| 1      | `+3V3`                        |
| 2      | `GND`                         |
| 3      | label `I2C_SCL` → XIAO **D5** |
| 4      | label `I2C_SDA` → XIAO **D4** |

---

## Part 7: XIAO power

Wire XIAO **3V3** and **GND** to the same `+3V3` and `GND` power symbols you used everywhere else.

Leave **5V** unconnected (not used).

---

## Part 8: Electrical rules check (ERC)

1. Click **Inspect → Electrical Rules Checker** (ladybug icon).
2. Run ERC.
3. Fix real errors. Common ones:
   - **Pin not connected** → add wire + label, or place **`X`** no-connect on unused pins (`Q` tool, or right-click pin → No connection).
   - **Power pin not driven** → make sure `+3V3` and `GND` symbols exist and connect.
4. Warnings about missing footprints are OK until the next step.

**File → Save**.

---

## Part 9: Assign footprints

1. Click **Assign footprints** (book icon, top toolbar).
2. Match each symbol to a physical footprint:

| Symbol    | Footprint to pick                                                                 |
| --------- | --------------------------------------------------------------------------------- |
| U1 XIAO   | `footprints:XIAO-Generic-Hybrid-14P-2.54-21X17.8MM`                               |
| SW1–SW9   | `Button_Switch_Keyboard:SW_Kailh_Hotswap` or similar MX hotswap from KiCad libs   |
| D1–D9     | `Diode_SMD:D_SOD-123` (or THT if you prefer)                                      |
| LED1–LED9 | `footprints:SK6812MINI-E_fixed`                                                   |
| ENC1      | `Rotary_Encoder:RotaryEncoder_Alps_EC11E-Switch_Vertical_H20mm` (or closest EC11) |
| J1 OLED   | `Connector_PinHeader_2.54mm:PinHeader_1x04`                                       |

3. **Apply → Save Schematic**.

---

## Part 10: PCB layout

1. Back on KiCad main window → **PCB Editor**.
2. Click **Update PCB from schematic** (monkey + PCB icon). Confirm.
3. Parts appear in a pile. Arrange them:
   - **3×3 switch grid**, 19.05 mm spacing (use grid: right-click → grid settings → 1.905 mm or 0.05 inch).
   - XIAO near an edge, **USB-C toward board edge** for the cable.
   - LEDs under each switch (south-facing = light points toward switch).
   - Encoder on the right side of the grid.
   - OLED header at the top.
4. **Flip XIAO to bottom** if the Hackpad guide says so: right-click XIAO footprint → **Flip to back** (so you solder on the bottom).

### Routing

1. Press **`X`** (route track). Click a pad, route to its pair. KiCad highlights airwires.
2. Route matrix rows/cols first.
3. Route **RGB_DATA** as a short chain pad-to-pad between LEDs.
4. Switch layer **`F.Cu`** / **`B.Cu`** on the right for top/bottom copper.
5. **Ground pour:** draw a **Zone** (`Ctrl+Shift+Z` or zone tool) on `B.Cu`, net **GND**, fill.

### Board outline

1. Select layer **Edge.Cuts**.
2. Draw rectangle around your layout (~80 × 79 mm matches `case/case.py`; measure with **`Ctrl+Shift+M`**).
3. Add **4 mounting holes** (2.4 mm drill) where the case screws go (see `case/README.md`).

### Finish PCB

1. **Inspect → Design Rules Checker** → fix errors.
2. **3D viewer** (top right) to sanity-check.
3. **File → Fabrication Outputs → Gerbers** (for JLCPCB order).

---

## When you're stuck

| Problem                               | Fix                                                     |
| ------------------------------------- | ------------------------------------------------------- |
| Can't find XIAO symbol                | Care package not added; see Part 0                      |
| Label doesn't connect                 | Exact same spelling, case-sensitive (`ROW0` not `row0`) |
| Keys wrong after firmware             | Flip `DiodeOrientation` in `firmware/code.py`           |
| ERC screams about encoder switch pins | Mark them no-connect                                    |
| Airwire won't route                   | Route on other copper layer, use vias (`V` key)         |

Ask in **#hackpad** on Hack Club Slack with a screenshot. That's normal, not embarrassing.

---

## What "you did it" looks like

- Schematic: 9 switch+diode pairs, RGB chain, encoder, OLED, XIAO, ERC clean.
- PCB: parts placed in 3×3, routed, outline drawn, DRC passes.
- You can explain out loud: "Column goes through switch, diode points to row, because ghosting."

That explanation is what makes it *your* project, not an AI file dump.
