"""Canvas, palettes and sprites for the profile art.

Everything is authored on a small virtual pixel grid and multiplied up by
SCALE on the way out, so the result is true pixel art: chunky, aligned, and
crisp at any zoom (shape-rendering="crispEdges" stops the browser smoothing it).
"""

from itertools import groupby

SCALE = 4

# --- palettes ---------------------------------------------------------------
# Two editions of the same scene. The geometry never changes between them;
# only the colours do, which is what keeps the dark edition honest rather than
# an afterthought.

NIGHT = {
    "name": "dark",
    "sky": ["#191634", "#221d44", "#2b2554", "#3a2f68", "#4d3b7a", "#6b4f8a"],
    "orb": "#ffe9b0",
    "orb_shade": "#f0cf86",
    "orb_glow": "#3a2f68",
    "star": "#fff6d8",
    "star_dim": "#a99ad6",
    "cloud": "#3f3572",
    "hill_far": "#332b5e",
    "hill_near": "#231e45",
    "fg": "#100e24",
    "fg_edge": "#1d1938",
    "screen": "#7fd6c4",
    "accent": "#ffb3c7",
    "title": "#ffe9b0",
    "subtitle": "#b8a9e8",
    "muted": "#7d6fb0",
}

DAWN = {
    "name": "light",
    "sky": ["#fdeacf", "#ffdcbb", "#ffcdaf", "#ffbcaa", "#ffaba6", "#ff9fa8"],
    "orb": "#fff3d2",
    "orb_shade": "#ffd89a",
    "orb_glow": "#ffd8b4",
    "star": "#fff8e8",
    "star_dim": "#ffd0b4",
    "cloud": "#fff6ec",
    "hill_far": "#b9d0b4",
    "hill_near": "#8fb39a",
    "fg": "#5b4457",
    "fg_edge": "#7a5f74",
    "screen": "#9fe0cd",
    "accent": "#ff7f9c",
    "title": "#4a3547",
    "subtitle": "#8a6b80",
    "muted": "#a98a9c",
}

THEMES = (DAWN, NIGHT)

class Canvas:
    """A virtual pixel grid that serialises to SVG rects."""

    def __init__(self, w, h, scale=SCALE):
        self.w = w
        self.h = h
        self.scale = scale
        self.ops = []  # (x, y, w, h, color, css class) in virtual pixels
        self.motion = ""  # class given to whatever is drawn next

    def px(self, x, y, w=1, h=1, color="#000"):
        if w <= 0 or h <= 0:
            return
        self.ops.append((x, y, w, h, color, self.motion))

    def sprite(self, art, x, y, palette, scale=1):
        """Blit ASCII pixel art. '.' is transparent; any other char keys palette."""
        for ry, row in enumerate(art):
            run_char, run_len = None, 0
            for rx in range(len(row) + 1):
                ch = row[rx] if rx < len(row) else None
                if ch == run_char and ch is not None:
                    run_len += 1
                    continue
                if run_char is not None and run_char != "." and run_len:
                    color = palette.get(run_char)
                    if color:
                        self.px(x + (rx - run_len) * scale, y + ry * scale,
                                run_len * scale, scale, color)
                run_char, run_len = ch, 1

    @staticmethod
    def sprite_size(art, scale=1):
        return max(len(r) for r in art) * scale, len(art) * scale

    def svg(self, title="", css=""):
        s = self.scale
        body = "".join(
            f'<g class="{motion}">{rects}</g>' if motion else rects
            for motion, rects in (
                (motion, "".join(
                    f'<rect x="{x * s}" y="{y * s}" width="{w * s}" height="{h * s}" fill="{c}"/>'
                    for x, y, w, h, c, _ in ops))
                for motion, ops in groupby(self.ops, key=lambda op: op[5]))
        )
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w * s}" '
            f'height="{self.h * s}" viewBox="0 0 {self.w * s} {self.h * s}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{title}">'
            f"<title>{title}</title><style>{css}</style>{body}</svg>\n"
        )


# --- sprites ----------------------------------------------------------------
# '#' silhouette, 'a' screen glow, 'b' warm accent, '.' transparent.
# The desk is backlit by the window, so the foreground reads as shadow. That is
# both the cosiest way to light the scene and by far the easiest to draw well.

MONITOR = [
    "##########################",
    "#aaaaaaaaaaaaaaaaaaaaaaaa#",
    "#a##a###aaaaaaaaaaaaaaaaa#",
    "#aaaaaaaaaaaaaaaaaaaaaaaa#",
    "#aa##a####a###aaaaaaaaaaa#",
    "#aaaaaaaaaaaaaaaaaaaaaaaa#",
    "#aa##a##aaaaaaaaaaaaaaaaa#",
    "#aaaaaaaaaaaaaaaaaaaaaaaa#",
    "#a##a####a##a###aaaaaaaaa#",
    "#aaaaaaaaaaaaaaaaaaaaaaaa#",
    "#a####a##aaaaaaaaaaaaaaaa#",
    "#aaaaaaaaaaaaaaaaaaaaaaaa#",
    "##########################",
    "...........####...........",
    "...........####...........",
    "........##########........",
    "........##########........",
]

MUG = [
    ".########...",
    ".#aaaaaa#...",
    ".#aaaaaa#...",
    ".#aaaaaa###.",
    ".#aaaaaa#.#.",
    ".#aaaaaa#.#.",
    ".#aaaaaa###.",
    ".#aaaaaa#...",
    ".########...",
]

STEAM = [
    "..b...b.",
    ".b...b..",
    ".b...b..",
    "..b.b...",
    "...b....",
]

PLANT = [
    "....#.......#...",
    "...##.#...#.##..",
    "..#.#.##.##.#.#.",
    "..#..#.###.#..#.",
    "...#..#.#.#..#..",
    "....#..###..#...",
    ".....#..#..#....",
    ".......###......",
    "........#.......",
    "........#.......",
    "........#.......",
    ".....######.....",
    ".....#aaaa#.....",
    ".....#aaaa#.....",
    "......#aa#......",
    "......####......",
]

# A sleeping cat loaf, head at the left, rump and tail curling right.
# 'b' picks the closed eye out of the silhouette — without it the whole shape
# reads as a rock.
CAT = [
    "................................",
    "...##.......##..................",
    "..####.....####.................",
    "..######...######...............",
    "..################..............",
    "..################..............",
    "..##bb##############............",
    "..####################..........",
    "..########################......",
    "..###########################...",
    "..#############################.",
    "..#############################.",
    "...###########################..",
    "....#########################...",
]
ZED = [
    "####",
    "..#.",
    ".#..",
    "####",
]


def fg_palette(theme):
    return {"#": theme["fg"], "a": theme["screen"], "b": theme["accent"]}
