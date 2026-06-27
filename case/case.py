"""
Parametric case for the 9-key macropad. Generates STEP files.

Two parts:
  - top_plate.step   : switch plate with 3x3 MX cutouts, encoder hole, OLED window
  - bottom_case.step : tray with walls, screw bosses, USB-C cutout
  - macropad_case.step : both, stacked, just to eyeball the fit

Run it:  python case/case.py
Output lands in case/build/.

Everything is in millimetres. Tweak the params block and re-run.
The key grid is centred on the origin. The plate is bigger than the grid
because the encoder sits to the right and the screen sits up top.
"""

import os
from build123d import (
    BuildPart, BuildSketch, Plane, Locations, GridLocations,
    Rectangle, RectangleRounded, Circle, Box,
    extrude, Mode, Location, Compound, export_step,
)

# ---- params --------------------------------------------------------------
PITCH = 19.05          # MX key spacing, standard
SW_OPENING = 14.0      # square hole a Cherry MX switch clips into
PLATE_T = 3.0          # top plate thickness
CORNER_R = 4.0         # rounded corners

ENC_D = 7.2            # EC11 threaded bushing hole
ENC_X = 38.05          # encoder centre, to the right of the grid
ENC_Y = 0.0

OLED_W = 25.0          # screen window
OLED_H = 9.0
OLED_X = 0.0           # above the grid
OLED_Y = 36.05

MARGIN = 6.0           # border around everything
WALL = 2.5             # bottom case wall
FLOOR = 2.0            # bottom case floor
CASE_H = 11.0          # internal height: PCB + sockets + clearance

M2_CLEAR = 2.4         # screw pass-through in the plate
M2_TAP = 1.6           # self-tapping hole in the bosses
BOSS_D = 5.0
SCREW_INSET = 5.5      # how far screws sit in from the edge

# ---- derived plate extents ----------------------------------------------
key_half = PITCH + SW_OPENING / 2          # outer reach of the key grid
x_min = -key_half - MARGIN
x_max = ENC_X + ENC_D / 2 + MARGIN
y_min = -key_half - MARGIN
y_max = OLED_Y + OLED_H / 2 + MARGIN

CX = (x_min + x_max) / 2
CY = (y_min + y_max) / 2
W = x_max - x_min
H = y_max - y_min

screw_pts = [
    (CX - W / 2 + SCREW_INSET, CY - H / 2 + SCREW_INSET),
    (CX + W / 2 - SCREW_INSET, CY - H / 2 + SCREW_INSET),
    (CX - W / 2 + SCREW_INSET, CY + H / 2 - SCREW_INSET),
    (CX + W / 2 - SCREW_INSET, CY + H / 2 - SCREW_INSET),
]


def build_top_plate():
    with BuildPart() as plate:
        with BuildSketch(Plane.XY):
            with Locations((CX, CY)):
                RectangleRounded(W, H, CORNER_R)
        extrude(amount=PLATE_T)

        # cut all the openings in one pass, full thickness
        with BuildSketch(Plane.XY):
            with GridLocations(PITCH, PITCH, 3, 3):
                Rectangle(SW_OPENING, SW_OPENING)
            with Locations((ENC_X, ENC_Y)):
                Circle(ENC_D / 2)
            with Locations((OLED_X, OLED_Y)):
                Rectangle(OLED_W, OLED_H)
            for p in screw_pts:
                with Locations(p):
                    Circle(M2_CLEAR / 2)
        extrude(amount=PLATE_T, mode=Mode.SUBTRACT)
    return plate.part


def build_bottom_case():
    with BuildPart() as case:
        # outer block
        with BuildSketch(Plane.XY):
            with Locations((CX, CY)):
                RectangleRounded(W, H, CORNER_R)
        extrude(amount=CASE_H)

        # hollow the inside, leaving floor + walls
        with BuildSketch(Plane.XY.offset(FLOOR)):
            with Locations((CX, CY)):
                RectangleRounded(W - 2 * WALL, H - 2 * WALL, max(CORNER_R - WALL, 0.5))
        extrude(amount=CASE_H, mode=Mode.SUBTRACT)

        # screw bosses
        with BuildSketch(Plane.XY):
            for p in screw_pts:
                with Locations(p):
                    Circle(BOSS_D / 2)
        extrude(amount=CASE_H)

        # tap holes down the bosses
        with BuildSketch(Plane.XY):
            for p in screw_pts:
                with Locations(p):
                    Circle(M2_TAP / 2)
        extrude(amount=CASE_H, mode=Mode.SUBTRACT)

        # USB-C cutout in the front wall (y_min side)
        with Locations((CX, y_min, FLOOR + 4.5)):
            Box(10.0, WALL * 4, 4.5, mode=Mode.SUBTRACT)
    return case.part


def main():
    out = os.path.join(os.path.dirname(__file__), "build")
    os.makedirs(out, exist_ok=True)

    top = build_top_plate()
    bottom = build_bottom_case()

    export_step(top, os.path.join(out, "top_plate.step"))
    export_step(bottom, os.path.join(out, "bottom_case.step"))

    top_up = top.moved(Location((0, 0, CASE_H + 6)))
    asm = Compound(children=[bottom, top_up])
    export_step(asm, os.path.join(out, "macropad_case.step"))

    print(f"plate size: {W:.1f} x {H:.1f} mm")
    print("wrote: top_plate.step, bottom_case.step, macropad_case.step")


if __name__ == "__main__":
    main()
