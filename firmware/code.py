"""
9-key macropad firmware (KMK / CircuitPython) for Seeed XIAO RP2040.

3x3 hotswap matrix + EC11 encoder + per-key SK6812 RGB + SSD1306 OLED.
Pin map lives in hardware/DESIGN.md. If you change wiring, change it here too.
"""

import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners import DiodeOrientation
from kmk.keys import KC
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys
from kmk.extensions.RGB import RGB, AnimationModes

keyboard = KMKKeyboard()

# --- key matrix -----------------------------------------------------------
# rows are D0/D1/D2, cols are D3/D7/D8. See DESIGN.md for the grid.
keyboard.row_pins = (board.D0, board.D1, board.D2)
keyboard.col_pins = (board.D3, board.D7, board.D8)
# If keys land in the wrong spot or ghost, swap this to ROW2COL.
keyboard.diode_orientation = DiodeOrientation.COL2ROW

# --- modules / extensions -------------------------------------------------
keyboard.modules.append(Layers())
keyboard.extensions.append(MediaKeys())

encoder = EncoderHandler()
# one encoder: (pin_a, pin_b, button_pin). No button pin, we ran out of GPIO.
encoder.pins = ((board.D9, board.D10, None),)
keyboard.modules.append(encoder)

rgb = RGB(
    pixel_pin=board.D6,
    num_pixels=9,
    val_limit=120,          # keep brightness sane so USB doesn't brown out
    val_default=60,
    hue_default=140,        # a teal-ish start
    animation_mode=AnimationModes.BREATHING,
    animation_speed=2,
)
keyboard.extensions.append(rgb)

# --- OLED (optional, comment out the block if you skip the screen) ---------
try:
    from kmk.extensions.display import Display, TextEntry
    from kmk.extensions.display.ssd1306 import SSD1306

    display = Display(
        display=SSD1306(sda=board.D4, scl=board.D5, device_address=0x3C),
        width=128,
        height=32,
        entries=[
            TextEntry(text="macropad", x=0, y=0),
            TextEntry(text="LAYER 0 base", x=0, y=12, layer=0),
            TextEntry(text="LAYER 1 fn/rgb", x=0, y=12, layer=1),
        ],
        brightness=0.6,
    )
    keyboard.extensions.append(display)
except Exception as e:  # noqa
    # No screen wired, or wrong address. Keyboard still works without it.
    print("display init skipped:", e)

# --- keymap ---------------------------------------------------------------
# Layer 0: everyday editing + media. SW7 (bottom-left) holds the fn layer.
# Layer 1: RGB controls + extras while SW7 is held.
COPY = KC.LCTL(KC.C)
PASTE = KC.LCTL(KC.V)
CUT = KC.LCTL(KC.X)
UNDO = KC.LCTL(KC.Z)
REDO = KC.LCTL(KC.LSFT(KC.Z))
SAVE = KC.LCTL(KC.S)
FN = KC.MO(1)

keyboard.keymap = [
    # base
    [
        COPY,  PASTE, CUT,
        UNDO,  REDO,  SAVE,
        FN,    KC.MUTE, KC.MPLY,
    ],
    # fn / rgb
    [
        KC.RGB_HUI, KC.RGB_SAI, KC.RGB_VAI,
        KC.RGB_HUD, KC.RGB_SAD, KC.RGB_VAD,
        KC.TRNS,    KC.RGB_TOG, KC.RGB_MODE_NEXT,
    ],
]

# encoder per layer: (counter-clockwise, clockwise)
encoder.map = [
    ((KC.VOLD, KC.VOLU),),   # layer 0: volume
    ((KC.RGB_VAD, KC.RGB_VAI),),  # layer 1: brightness
]

if __name__ == "__main__":
    keyboard.go()
