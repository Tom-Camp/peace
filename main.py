import gc
import time
from random import choice

from machine import Pin
from neopixel import NeoPixel

import secrets

PIXEL_COUNT = secrets.PIXEL_COUNT
DELAY = secrets.CYCLE_MINUTES * 60

OFF = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
XMAS_GREEN = (0, 135, 62)
XMAS_RED = (228, 10, 45)
UKR_YELLOW = (255, 221, 0)
UKR_BLUE = (0, 87, 183)
HANUKKAH_BLUE = (58, 86, 160)
HANUKKAH_YELLOW = (218, 174, 75)
SATURNALIA_GREEN = (76, 153, 0)
SATURNALIA_GOLD = (204, 204, 0)

# Strand layout: (first, last) pixel index, both inclusive, in strand order.
# The strand starts at the top of the circle and runs down the center line,
# turns west at the bottom and goes all the way around the circle, continues
# past the bottom into the SW arc (OVERLAP, doubling pixels already in SW),
# then runs up the left leg to the center and down the right leg to the SE arc.
# Adjust these after checking them on the sign.
CEN = (0, 18)  # top of circle -> bottom of circle
CEN_TOP = (0, 9)
CEN_BOT = (10, 18)
SW = (19, 33)  # 6:00 -> 9:00
NW = (34, 48)  # 9:00 -> 12:00
NE = (49, 63)  # 12:00 -> 3:00
SE = (64, 78)  # 3:00 -> 6:00
OVERLAP = (79, 86)  # 6:00 -> 7:30, on top of the start of SW; kept dark
LLEG = (87, 95)  # 7:30 -> center
RLEG = (96, 104)  # center -> 4:30

if RLEG[1] >= PIXEL_COUNT:
    raise ValueError(
        "PIXEL_COUNT %d is too small for the layout (needs %d)"
        % (PIXEL_COUNT, RLEG[1] + 1)
    )


def pixel_indexes(*segments):
    out = []
    for first, last in segments:
        out.extend(range(first, last + 1))
    return tuple(out)


TOP = pixel_indexes(CEN_TOP, NW, NE)
BOTTOM = pixel_indexes(CEN_BOT, SW, SE, LLEG, RLEG)
# Pixels that must stay off: the overlap, plus any spare pixels past the end.
DARK = pixel_indexes(OVERLAP) + tuple(range(RLEG[1] + 1, PIXEL_COUNT))

# NeoPixel sends GRB. If red shows as green, the strand is RGB: swap the
# first two values of each color above.
pixels = NeoPixel(Pin(secrets.LIGHT_PIN, Pin.OUT), PIXEL_COUNT, timing=1)


def odds(color_one, color_two):
    for p in range(PIXEL_COUNT):
        pixels[p] = color_one if p % 2 == 0 else color_two


def in_out(color_one, color_two):
    for p in TOP:
        pixels[p] = color_one
    for p in BOTTOM:
        pixels[p] = color_two


def dedupe():
    """Turn off the overlapping pixels and any spare pixels past the end."""
    for p in DARK:
        pixels[p] = OFF


def render(pattern, color_one, color_two):
    pattern(color_one, color_two)
    dedupe()
    pixels.write()


def stop():
    pixels.fill(OFF)
    pixels.write()


PATTERNS = (
    (in_out, UKR_BLUE, UKR_YELLOW),
    (odds, WHITE, RED),
    (odds, XMAS_RED, XMAS_GREEN),
    (in_out, XMAS_RED, XMAS_GREEN),
    (in_out, XMAS_GREEN, XMAS_RED),
    (in_out, HANUKKAH_BLUE, HANUKKAH_YELLOW),
    (in_out, SATURNALIA_GOLD, SATURNALIA_GREEN),
)


def main():
    last = None
    try:
        while True:
            entry = choice(PATTERNS)
            if entry is last:
                continue
            last = entry
            render(*entry)
            gc.collect()
            time.sleep(DELAY)
    except KeyboardInterrupt:
        print("Interrupted")
    finally:
        stop()


main()
