#!/usr/bin/env python3
"""Draws the banner at the top of the profile, in a light and a dark edition.

    python scripts/banner.py

The README picks one with <picture media="(prefers-color-scheme: dark)">.
Standard library only.
"""

import math
import pathlib

import art
import pixelfont as font
from art import Canvas

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"

TITLE = "MORNINGSTAR"
DEK = "SMALL SOFTWARE THAT FEELS ALIVE"
CAPTION = "JAVASCRIPT + ELECTRON + NODE"
W = 220  # virtual canvas width

# Stepped, not smooth, so the motion stays on the pixel grid's terms. Visitors
# who ask their system for less motion get a still picture.
CSS = """
.star{animation:twinkle 4s steps(1) infinite}.late{animation-delay:-2s}
.steam{animation:sway 1.6s steps(1) infinite}
.caret{animation:blink 1.1s steps(1) infinite}
.z1,.z2,.z3{animation:doze 4.5s steps(1) infinite}.z2{animation-delay:.6s}.z3{animation-delay:1.2s}
@keyframes twinkle{0%,100%{opacity:1}50%{opacity:.25}}
@keyframes sway{0%,100%{transform:translateX(0)}50%{transform:translateX(4px)}}
@keyframes blink{0%{opacity:1}50%{opacity:0}}
@keyframes doze{0%{opacity:0}10%{opacity:1}65%{opacity:.5}78%{opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""".replace("\n", "")

HORIZON = 72  # desk surface: everything below is foreground shadow
BANNER_H = 88


def draw(theme):
    c = Canvas(W, BANNER_H)
    sky = theme["sky"]
    night = theme["name"] == "dark"

    # Sky, banded rather than gradient-filled: a gradient would betray the grid.
    for i, color in enumerate(sky):
        y0 = i * HORIZON // len(sky)
        y1 = (i + 1) * HORIZON // len(sky)
        c.px(0, y0, W, y1 - y0, color)

    # Stars at night, faint dawn specks by day. Fixed positions, not random:
    # the render must be deterministic or every run dirties the diff.
    specks = [(24, 5), (38, 12), (57, 4), (72, 16), (96, 7), (113, 3),
              (129, 14), (148, 6), (162, 19), (177, 4), (208, 26), (12, 22),
              (206, 44), (46, 44), (167, 48), (30, 52),
              (118, 50), (152, 41), (68, 47), (196, 54)]
    for i, (sx, sy) in enumerate(specks):
        color = theme["star"] if (night and i % 3 != 2) else theme["star_dim"]
        c.motion = ("star late" if i % 2 else "star") if night and i % 3 == 0 else ""
        if night or i % 4 == 0:
            c.px(sx, sy, 1, 1, color)
            if night and i % 5 == 0:  # a few twinkle into little plus shapes
                c.px(sx - 1, sy, 1, 1, theme["star_dim"])
                c.px(sx + 1, sy, 1, 1, theme["star_dim"])
                c.px(sx, sy - 1, 1, 1, theme["star_dim"])
                c.px(sx, sy + 1, 1, 1, theme["star_dim"])

    c.motion = ""

    # Moon by night, sun by dawn. Same circle, drawn as pixel rows.
    ocx, ocy, r = 190, 17, 9
    glow_rows = _disc_rows(r + 2)
    for dy, half in glow_rows:
        c.px(ocx - half, ocy + dy, half * 2 + 1, 1, theme["orb_glow"])
    for dy, half in _disc_rows(r):
        c.px(ocx - half, ocy + dy, half * 2 + 1, 1, theme["orb"])
    if night:  # craters
        c.px(ocx - 3, ocy - 3, 2, 2, theme["orb_shade"])
        c.px(ocx + 2, ocy + 1, 3, 2, theme["orb_shade"])
        c.px(ocx - 2, ocy + 4, 2, 1, theme["orb_shade"])
    else:
        # A low dawn sun: warm underside only. Anything more graphic than this
        # (rays, banding) stops reading as a sun and starts reading as an icon.
        for dy, half in _disc_rows(r):
            if dy >= 3:
                c.px(ocx - half, ocy + dy, half * 2 + 1, 1, theme["orb_shade"])

    # A couple of soft clouds, low and lazy.
    for cx0, cy0, cw in ((26, 44, 26), (124, 52, 30), (168, 38, 18)):
        c.px(cx0, cy0, cw, 2, theme["cloud"])
        c.px(cx0 + 3, cy0 - 1, cw - 8, 1, theme["cloud"])
        c.px(cx0 + 7, cy0 - 2, cw - 16, 1, theme["cloud"])

    # Rolling hills, far then near, meeting the horizon.
    _hill(c, 0, 60, W, theme["hill_far"], amp=4, period=61, phase=0, floor=HORIZON)
    _hill(c, 0, 65, W, theme["hill_near"], amp=3, period=43, phase=17, floor=HORIZON)

    # Title and dek, sitting in the sky.
    font.blit(c, TITLE, 12, 10, theme["title"], scale=2)
    font.blit(c, DEK, 12, 28, theme["subtitle"], scale=1)

    # Desk: everything below the horizon is foreground shadow, lit from behind
    # by the window. Sprites go in at 2x so they read as objects, not confetti.
    c.px(0, HORIZON, W, BANNER_H - HORIZON, theme["fg"])
    c.px(0, HORIZON, W, 1, theme["fg_edge"])

    pal = art.fg_palette(theme)
    for sprite, x, scale in (
        (art.PLANT, 12, 2),
        (art.MONITOR, 50, 2),
        (art.MUG, 106, 2),
        (art.CAT, 142, 2),
    ):
        sw, sh = Canvas.sprite_size(sprite, scale)
        assert x + sw <= W, f"sprite at x={x} overruns the {W}px canvas"
        c.sprite(sprite, x, HORIZON - sh, pal, scale)
    # The line being typed on the monitor.
    c.motion = "caret"
    c.px(70, HORIZON - 14, 2, 2, theme["fg"])

    # Steam rises out of the mug, so it hangs above the mug's own top edge.
    c.motion = "steam"
    _, mug_h = Canvas.sprite_size(art.MUG, 2)
    _, steam_h = Canvas.sprite_size(art.STEAM, 2)
    c.sprite(art.STEAM, 110, HORIZON - mug_h - steam_h, pal, 2)

    # The cat is asleep.
    for n, (x, y, size) in enumerate(((183, 51, 1), (189, 45, 1), (196, 37, 2)), 1):
        c.motion = f"z{n}"
        c.sprite(art.ZED, x, y, {"#": theme["title"]}, size)
    c.motion = ""

    caption_y = HORIZON + (BANNER_H - HORIZON - font.height(1)) // 2
    font.blit(c, CAPTION, 12, caption_y, theme["muted"], scale=1)

    return c.svg("Morningstar: small software that feels alive", CSS)


def _disc_rows(r):
    """Rows of a filled pixel circle: (dy, half_width) with no float artefacts."""
    rows = []
    for dy in range(-r, r + 1):
        half = int((r * r - dy * dy) ** 0.5)
        rows.append((dy, half))
    return rows


def _hill(c, x0, crest, width, color, amp, period, phase, floor):
    """A blocky sine ridge filled down to the floor."""
    for x in range(x0, x0 + width):
        y = crest + int(round(amp * math.sin((x + phase) * 2 * math.pi / period)))
        c.px(x, y, 1, floor - y, color)


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for theme in art.THEMES:
        (ASSETS / f"banner-{theme['name']}.svg").write_text(draw(theme), encoding="utf-8")
