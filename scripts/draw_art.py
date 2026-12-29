#!/usr/bin/env python3
"""Draw the README illustrations into assets/art/. Stdlib only, Python 3.12+.

Usage: python3 scripts/draw_art.py
Edit this script, not the SVGs. The look is described in DESIGN.md.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "art"
# Each material has a base, a shade (_d) and, where light hits it, a highlight (_l).
C = dict(
    ink="#0b2a33", ink_l="#1d4a56", ink_h="#2f6573",
    orange="#ff6a2b", orange_d="#d64c14", orange_l="#ff9460",
    yellow="#ffc93c", yellow_d="#e09f1a", yellow_l="#ffe28f",
    cream="#f6f7ee", cream_d="#cfd9d0", cream_l="#ffffff", steel="#dfe9e6", steel_d="#a4bcbc",
    skin="#e8a87c", skin_d="#c98256", hair="#3a2420", hair_l="#5c3b32",
    sky1="#9ed6d1", sky2="#bce4da", sky3="#dcefd9", sky4="#fbeec4",
    far="#94cbc0", hill="#5fa79c", hill_d="#4c9389", hill2="#2f7f7c", hill2_d="#246a69",
    surf="#3d9c9d", sea="#0f6470", sea2="#0c5662", sea3="#0a4a56", sea4="#083c47",
    net="#2b8a90", aqua="#8fd3c9", foam="#d8f1ea", pants="#24505e", pants_d="#173c48",
    leaf="#4c9a6a", leaf_d="#35784f", pulse="#ffe9a8", wall="#e8efe0", wall_d="#d3dfd0",
)
# Transparent strip under the chapter drawings: GitHub strips image margins, and on a
# phone the text would otherwise touch the picture.
GAP = 28


# ------------------------------------------------------------ primitives

def path(d, c, o=1):
    return f'<path d="{d}" fill="{C[c]}"{op(o)}/>'


def op(o):
    return f' opacity="{o}"' if o != 1 else ""


def rect(x, y, w, h, c, r=0, o=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{f" rx=\"{r}\"" if r else ""} fill="{C[c]}"{op(o)}/>'


def circ(x, y, r, c, o=1):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{C[c]}"{op(o)}/>'


def ell(x, y, a, b, c, o=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{C[c]}"{op(o)}/>'


def line(d, c="ink", w=4, o=1, cap="round"):
    return f'<path d="{d}" fill="none" stroke="{C[c]}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"{op(o)}/>'


def g(body, x=0, y=0, s=1, sx=None, rot=0, cls=""):
    t = f"translate({x:g} {y:g})" + (f" rotate({rot:g})" if rot else "") + (f" scale({sx if sx is not None else s:g} {s:g})" if s != 1 or sx is not None else "")
    return f'<g{f" class=\"{cls}\"" if cls else ""} transform="{t}">{body}</g>'


def clip(name, shape, body):
    return f'<clipPath id="{name}">{shape}</clipPath><g clip-path="url(#{name})">{body}</g>'


def cable(d):
    """The orange cable, with a pulse of data running along it."""
    return (line(d, "ink", 11, .28) + line(d, "orange", 7)
            + f'<path class="pulse" d="{d}" fill="none" stroke="{C["pulse"]}" stroke-width="3.5" stroke-linecap="round" pathLength="100"/>')


# ------------------------------------------------------------ things

def fish(x, y, s=1, left=False, slow=False, rot=0, c=("cream", "steel_d")):
    body = (path("M-24 0C-32 -4 -38 -14 -46 -16C-42 -6 -42 6 -46 16C-38 14 -32 4 -24 0Z", c[1])
            + path("M-8 -11C-2 -22 8 -20 12 -11Z", c[1]) + path("M-2 10C-4 18 -12 19 -14 17L-10 8Z", c[1])
            + path("M-28 0C-14 -17 14 -18 30 -1C14 16 -14 16 -28 0Z", c[0])
            + path("M-28 0C-14 -17 14 -18 30 -1C14 -6 -10 -8 -28 0Z", c[1])
            + line("M11 -9C7 -3 7 4 11 9", c[1], 2) + circ(19, -3, 3.4, "cream") + circ(19.6, -3, 2.1, "ink"))
    return g(f'<g class="swim{" b" if slow else ""}">{body}</g>', x, y, s, sx=-s if left else s, rot=rot)


def link(x1, y1, x2, y2, w, c):
    """A rigid arm segment: base colour, shaded underside, lit top edge."""
    n = math.hypot(x2 - x1, y2 - y1)
    px, py = -(y2 - y1) / n, (x2 - x1) / n
    if py < 0:
        px, py = -px, -py
    d = lambda k: f"M{x1 + px * k:.1f} {y1 + py * k:.1f}L{x2 + px * k:.1f} {y2 + py * k:.1f}"
    return line(d(0), c, w) + line(d(w * .27), c + "_d", w * .42) + line(d(-w * .3), c + "_l", w * .12)


def joint(x, y, r):
    return circ(x, y, r, "ink") + circ(x, y, r * .62, "ink_h") + circ(x, y, r * .28, "cream")


def robot(x, y, pts, w=26, c="yellow"):
    (a, b), (p, q), (e, f) = pts
    top = y - 34
    s = rect(x - 46, y - 10, 92, 10, "ink", 2) + path(f"M{x - 32} {y - 10}L{x - 24} {y - 36}H{x + 24}L{x + 32} {y - 10}Z", "ink_l")
    s += "".join(path(f"M{x - 28 + i * 16} {y - 12}l5 -12h8l-5 12Z", "yellow") for i in range(3))
    s += link(x, top, a, b, w, c)
    s += line(f"M{x + 12} {top - 6}C{x + 34} {(top + b) / 2:.0f} {a + 40} {b + 26} {a + 8} {b - 8}", "ink", 4)
    s += link(a, b, p, q, w * .78, c) + line(f"M{p} {q}L{e} {f}", "steel_d", w * .5) + line(f"M{p - 2} {q}L{e - 2} {f}", "steel", w * .28)
    return s + joint(x, top, w * .74) + joint(a, b, w * .62) + joint(p, q, w * .46)


def gripper(x, y, w=36):
    h = w / 2
    return (rect(x - h, y - 5, w, 10, "ink", 3) + line(f"M{x - h + 3} {y}V{y + 24}l6 7", "ink", 6) + line(f"M{x + h - 3} {y}V{y + 24}l-6 7", "ink", 6)
            + rect(x - 5, y - 10, 10, 8, "ink_h", 2))


def crate(x, y, w, h, c="orange"):
    s = rect(x, y, w, h, c, 3) + rect(x, y + h * .66, w, h * .34, c + "_d", 3) + rect(x, y, w, h * .14, c + "_l", 2)
    return s + "".join(rect(x + w * k, y + h * .3, w * .16, h * .24, "ink", 2, .35) for k in (.14, .42, .7))


def head(hat=False):
    """A head in profile, looking left. Neck base at 0,0."""
    s = path("M-8 6V-14H10V8Z", "skin_d")
    s += path("M-18 -36C-19 -29 -25 -24 -25 -21C-25 -19 -20 -19 -20 -18C-21 -14 -19 -7 -11 -6C-2 -5 14 -8 17 -22C20 -42 -14 -54 -18 -36Z", "skin")
    s += path("M-10 -6C0 -5 14 -9 17 -22L10 -22C8 -14 0 -9 -10 -6Z", "skin_d")
    if hat:
        s += path("M8 -34C14 -30 16 -20 10 -10C18 -10 25 -20 23 -36Z", "hair")
        s += path("M-22 -37C-22 -62 20 -66 25 -35Z", "yellow") + path("M4 -57C16 -54 22 -46 25 -35H14C14 -44 11 -52 4 -57Z", "yellow_d")
        s += line("M-21 -36L24 -34", "yellow_l", 9) + circ(2, -61, 6, "yellow_l")
    else:
        s += path("M-19 -36C-24 -58 6 -66 20 -52C32 -42 28 -18 18 -8C15 -13 15 -19 13 -24C9 -20 5 -25 6 -31C-2 -30 -12 -32 -19 -36Z", "hair")
        s += line("M-10 -50C0 -56 12 -52 18 -42", "hair_l", 3)
    s += ell(9, -26, 4, 5.5, "skin_d") + circ(-13, -28, 1.9, "ink") + line("M-17 -34q4 -3 8 -1", "hair", 2) + line("M-17 -14q4 1 6 -1", "skin_d", 2)
    return s


def coder():
    """A person sitting at a desk, facing left. Feet at y=0."""
    s = line("M-20 -3H24M2 -4V-44", "ink", 6) + circ(-20, -2, 4, "ink_h") + circ(24, -2, 4, "ink_h")
    s += line("M2 -52L-34 -54L-28 -12", "pants_d", 19) + path("M-40 -12h22v12h-38q0 -9 16 -12Z", "ink")
    s += rect(-28, -50, 62, 11, "yellow", 5) + rect(-28, -44, 62, 5, "yellow_d", 2)
    s += line("M36 -46C42 -70 42 -92 38 -114", "yellow", 10) + line("M39 -46C45 -70 45 -92 41 -114", "yellow_d", 4)
    s += line("M6 -58L-42 -59L-45 -14", "pants", 20) + line("M2 -52L-36 -52", "pants_d", 6)
    s += path("M-56 -14h24v14h-42q0 -10 18 -14Z", "cream") + rect(-74, -3, 42, 4, "orange", 2)
    s += path("M-17 -50C-22 -84 -16 -116 2 -122C24 -126 33 -108 32 -86L30 -48Z", "orange")
    s += path("M10 -122C26 -124 33 -108 32 -86L30 -48H14C22 -72 24 -100 10 -122Z", "orange_d")
    s += path("M-9 -118C0 -128 18 -128 24 -114C12 -110 0 -110 -9 -118Z", "orange_l")
    s += g(head(), 5, -122)
    s += line("M-14 -176C-10 -194 24 -192 23 -160", "ink", 5) + rect(8, -160, 13, 23, "ink", 6) + rect(11, -156, 5, 15, "orange", 2)
    s += line("M12 -102L0 -72L-38 -78", "orange_d", 17) + line("M11 -104L-2 -75L-38 -81", "orange", 12)
    return s + line("M-42 -80L-54 -78", "skin", 9)


def biologist():
    """A person standing in waders, touching something to the left. Feet at y=0."""
    s = line("M16 -112L19 -40", "orange_d", 34, 1, "butt") + path("M2 -62H38V-6q0 6 -6 6H-14q-2 -14 16 -20Z", "yellow_d") + rect(-14, -5, 52, 5, "ink", 2)
    s += path("M-36 -120H37C37 -104 36 -96 35 -88H4L2 -60H-33Z", "orange") + path("M20 -120H37C37 -104 36 -96 35 -88H16Z", "orange_d") + line("M4 -96L1 -66", "orange_d", 4)
    s += path("M-34 -64H4V-6q0 6 -6 6H-52q-3 -16 18 -22Z", "yellow") + path("M-10 -64H4V-6q0 6 -6 6H-18Z", "yellow_d") + rect(-36, -68, 42, 9, "yellow_l", 4) + rect(-52, -5, 54, 5, "ink", 2)
    s += path("M-34 -112C-40 -156 -34 -196 -10 -204C18 -210 38 -192 38 -160L36 -112Z", "sea")
    s += path("M12 -205C30 -202 38 -186 38 -160L37 -112H20C28 -140 28 -180 12 -205Z", "sea3")
    s += path("M-35 -112C-37 -134 -36 -152 -32 -170H14C22 -156 32 -140 36 -112Z", "orange") + path("M8 -170H14C22 -156 32 -140 36 -112H20C20 -134 16 -152 8 -170Z", "orange_d")
    s += rect(-24, -156, 26, 20, "orange_d", 3) + line("M-26 -170C-20 -186 -12 -198 -2 -204M10 -170C14 -182 14 -194 10 -204", "orange", 7) + circ(-26, -169, 4, "cream") + circ(10, -169, 4, "cream")
    s += rect(-14, -214, 26, 14, "sea3", 6) + g(head(True), 0, -208, 1.18)
    s += line("M14 -186L-14 -146L-64 -164", "sea3", 23) + line("M12 -188L-16 -150L-62 -167", "sea", 16) + line("M-64 -166L-72 -169", "aqua", 18)
    return s + line("M-78 -170L-90 -176", "skin", 12) + line("M-90 -176L-100 -182", "skin", 6)


def plant(x, y, s=1):
    leaves = "".join(g(path("M0 0C-10 -14 -8 -34 0 -46C8 -34 10 -14 0 0Z", "leaf" if i % 2 else "leaf_d"), 0, -20, rot=a) for i, a in enumerate((-58, 58, -30, 30, 0)))
    return g(leaves + path("M-14 -22H14L10 0H-10Z", "orange") + path("M4 -22H14L10 0H2Z", "orange_d"), x, y, s)


def chart(x, y, w, h):
    """A screen with a trend, a limit line and small readings."""
    ys = (.62, .5, .56, .34, .46, .3, .38, .2)
    pts = [(x + w * (.08 + i * .12), y + h * v) for i, v in enumerate(ys)]
    d = "M" + "L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    return (rect(x, y, w, h, "sea4", 3) + "".join(line(f"M{x + 5} {y + h * k:.1f}H{x + w - 5}", "net", 1, .5) for k in (.2, .4, .6))
            + path(d + f"V{y + h * .74:.1f}H{pts[0][0]:.1f}Z", "net", .55) + line(d, "aqua", max(2, w * .025)) + circ(*pts[-1], max(2.5, w * .035), "yellow")
            + "".join(rect(round(x + w * k, 1), round(y + h * .82, 1), round(w * .2, 1), round(h * .08, 1), c, 1) for k, c in ((.08, "aqua"), (.36, "yellow"), (.64, "orange"))))


def cloud(x, y, s=1, o=.85):
    return g(rect(0, 0, 130, 16, "cream", 8, o) + rect(24, -13, 74, 20, "cream", 10, o) + rect(70, 10, 92, 12, "cream", 6, o), x, y, s)


def pine(x, y, s=1, c="hill2_d"):
    return g(path("M0 -34L11 -14H6L14 0H-14L-6 -14H-11Z", c), x, y, s)


def house(x, y, s=1):
    return g(rect(0, -14, 24, 14, "cream") + rect(14, -14, 10, 14, "cream_d") + path("M-3 -13L7 -24H20L27 -13Z", "orange") + rect(4, -9, 5, 5, "ink") + rect(16, -9, 4, 9, "ink"), x, y, s)


# ------------------------------------------------------------ scenes

def hero():
    b = rect(0, 0, 1200, 500, "sky1") + rect(0, 70, 1200, 430, "sky2") + rect(0, 140, 1200, 360, "sky3") + rect(0, 200, 1200, 80, "sky4")
    b += circ(600, 176, 128, "sky4", .35) + circ(600, 176, 92, "sky4", .55) + circ(600, 176, 58, "yellow")
    b += cloud(96, 66) + cloud(388, 44, .8) + cloud(706, 58, .7, .7) + cloud(240, 122, .55, .6)
    b += "".join(line(f"M{x} {y}q{7 * s:g} {-8 * s:g} {13 * s:g} 0q{6 * s:g} {-8 * s:g} {13 * s:g} 0", "ink_l", 2.6) for x, y, s in ((470, 104, 1), (512, 84, .8), (446, 78, .7), (330, 90, .8)))
    # coast, three layers
    b += path("M0 264V214C90 188 150 206 230 190S420 176 520 214S640 240 760 224S1000 190 1200 214V264Z", "far")
    b += path("M0 268V176C60 140 120 146 170 160C230 176 268 150 318 158C392 170 420 226 512 268Z", "hill")
    b += path("M0 268V206C70 188 110 214 170 206S280 200 330 226S430 256 512 268Z", "hill_d")
    b += "".join(pine(x, y, s, "hill2") for x, y, s in ((30, 172, .8), (48, 168, 1), (68, 163, .8), (186, 172, .8), (204, 174, 1), (292, 166, .8), (310, 168, 1), (340, 176, .7)))
    b += house(96, 224) + house(128, 230, .9) + house(156, 222, 1.05) + house(196, 232, .85) + house(228, 236, .95) + house(262, 240, .8)
    b += path("M690 268C740 236 800 222 870 214S1000 170 1080 176S1170 160 1200 164V268Z", "hill2") + path("M690 268C780 250 860 250 940 236S1110 216 1200 224V268Z", "hill2_d")
    # lighthouse on the point
    light = path("M424 262L430 196H446L452 262Z", "cream") + path("M440 196H446L452 262H442Z", "cream_d") + path("M428.6 212H447.6L449 228H427Z", "orange") + path("M441 212H447.6L449 228H441.6Z", "orange_d")
    light += rect(427, 190, 22, 6, "ink") + rect(431, 178, 14, 13, "yellow_l") + path("M429 178L438 168L447 178Z", "orange") + path("M388 268C406 252 474 250 498 268Z", "hill2_d")
    b += g(light, 34, -2)
    # surface of the sea, seen from above
    b += rect(0, 264, 1200, 60, "surf")
    b += "".join(rect(600 - w / 2 + o, y, w, 4, "yellow_l", 2, .9) for y, w, o in ((268, 128, 0), (276, 96, 12), (284, 110, -10), (293, 62, 8), (302, 44, -14)))
    b += "".join(rect(x, y, w, 3, "aqua", 1.5, .8) for x, y, w in ((22, 278, 44), (60, 292, 26), (520, 282, 26), (470, 274, 36), (742, 276, 34), (700, 298, 40), (12, 306, 30)))
    # the water in section, with light coming down
    b += path("M0 318C40 310 80 326 120 318S200 310 240 318S320 326 360 318S440 310 480 318S560 326 600 318S680 310 720 318S780 324 800 318V500H0Z", "sea")
    b += path("M0 372C140 356 260 388 420 370S680 384 800 366V500H0Z", "sea2") + path("M0 424C160 408 320 438 480 420S700 432 800 416V500H0Z", "sea3")
    b += "".join(path(f"M{x} 320h{w}l-{k} 180h-{w * 1.7:g}Z", "aqua", .1) for x, w, k in ((64, 40, 90), (150, 22, 80), (420, 34, 100), (560, 48, 110), (680, 26, 90)))
    b += path("M0 482C80 462 150 476 240 474S420 488 520 470S700 484 800 474V500H0Z", "sea4")
    b += path("M34 482C36 462 66 458 78 482ZM610 480C616 454 660 452 672 480ZM660 482C666 468 690 466 700 482Z", "ink")
    for x, h in ((96, 40), (108, 56), (120, 34), (560, 46), (574, 62), (588, 38), (716, 44), (728, 30)):
        b += line(f"M{x} 482C{x - 9} {482 - h * .4:g} {x + 9} {482 - h * .7:g} {x - 2} {482 - h}", "leaf_d", 5)
    # fish pen: back of the net, fish, then the collar in front
    shape = '<path d="M96 300C100 400 170 468 306 468S512 400 516 300Z"/>'
    mesh = "".join(line(f"M{x} 290L{x + 190} 480M{x + 190} 290L{x} 480", "aqua", 1.3, .38) for x in range(-80, 520, 26))
    b += clip("pen", shape, rect(80, 290, 450, 190, "net", 0, .62) + "".join(path(f"M{x} 296h{w}l-60 180h-{w}Z", "foam", .13) for x, w in ((200, 34), (330, 50), (440, 24))) + mesh)
    for x, y, s, l, slow, r in ((176, 346, .82, 0, 0, -8), (258, 356, .9, 0, 1, 4), (380, 344, .8, 0, 0, 6), (446, 372, .72, 1, 1, -6), (394, 398, .92, 1, 0, 4), (240, 408, .86, 1, 1, 0),
                                (166, 388, .62, 1, 0, 8), (336, 432, .7, 1, 1, -4), (344, 376, .56, 0, 1, 0), (208, 436, .5, 0, 0, 6)):
        b += fish(x, y, s, l, slow, r)
    b += line("M96 304C100 402 170 468 306 468S512 402 516 304", "ink_l", 4)
    b += ell(306, 300, 222, 30, "ink") + ell(306, 296, 222, 29, "ink_h") + ell(306, 297, 200, 21, "ink") + ell(306, 299, 199, 19, "surf")
    b += "".join(rect(x, y, w, 3, "foam", 1.5, .8) for x, y, w in ((190, 292, 46), (344, 306, 60), (250, 309, 30), (410, 296, 30)))
    post = [(306 + 211 * math.cos(math.radians(a)), 297 + 25 * math.sin(math.radians(a))) for a in range(0, 360, 20)]
    b += "".join(line(f"M{x:.0f} {y:.0f}v-28", "cream", 3.4) for x, y in post)
    b += f'<ellipse cx="306" cy="269" rx="211" ry="25" fill="none" stroke="{C["cream"]}" stroke-width="4"/>'
    b += circ(306, 372, 0, "ink") + rect(293, 384, 26, 44, "ink", 10) + rect(297, 388, 18, 30, "orange", 7) + rect(297, 388, 7, 30, "orange_l", 3) + rect(301, 422, 10, 8, "steel", 2)
    b += fish(566, 398, .62, True, True, 0, ("aqua", "net")) + fish(648, 430, .5, True, False, 0, ("aqua", "net")) + fish(700, 388, .42, True, True, 0, ("aqua", "net")) + fish(54, 420, .5, False, True, 0, ("aqua", "net"))
    b += "".join(circ(x, y, r, "foam", .6) for x, y, r in ((330, 366, 4), (338, 350, 3), (326, 338, 2.4), (540, 368, 3), (546, 352, 2)))
    # feed barge
    b += path("M570 292H746L730 322H588Z", "ink") + path("M570 292H746L743 299H574Z", "orange") + path("M588 322H730L728 330C690 334 620 334 590 330Z", "foam", .7)
    b += rect(584, 252, 44, 40, "cream", 3) + rect(614, 252, 14, 40, "cream_d", 2) + rect(590, 259, 18, 14, "ink", 2) + rect(580, 247, 52, 7, "ink", 2) + line("M604 247V222M604 230h12", "ink", 3)
    b += crate(690, 268, 40, 24) + crate(642, 266, 42, 26, "yellow")
    # quay
    b += path("M786 262H1200V500H786Z", "ink") + rect(776, 250, 424, 18, "steel_d") + rect(776, 250, 424, 6, "steel")
    b += "".join(line(f"M786 {y}H1200", "ink_l", 2.5, .8) for y in (312, 358, 404, 450)) + "".join(line(f"M{x} {y}v44", "ink_l", 2.5, .8) for y, xs in ((269, (870, 960, 1050, 1140)), (314, (826, 916, 1006, 1096, 1180)), (360, (870, 960, 1050, 1140)), (406, (826, 916, 1006, 1096))) for x in xs)
    for y in (300, 352):
        b += f'<circle cx="786" cy="{y}" r="17" fill="none" stroke="{C["sea4"]}" stroke-width="11"/><circle cx="786" cy="{y}" r="17" fill="none" stroke="{C["ink_h"]}" stroke-width="2"/>'
    b += path("M800 250v-12h-5v-9h26v9h-5v12Z", "ink")
    # cabin
    b += rect(958, 78, 226, 172, "wall") + rect(1120, 78, 64, 172, "wall_d") + rect(958, 234, 226, 16, "cream_d")
    b += rect(976, 104, 0, 0, "ink") + rect(1132, 98, 40, 44, "sky1", 3) + path("M1132 142V126L1146 114L1158 124L1172 116V142Z", "hill2") + line("M1152 98V142", "cream", 3) + f'<rect x="1132" y="98" width="40" height="44" rx="3" fill="none" stroke="{C["cream"]}" stroke-width="4"/>'
    b += path("M936 80L952 58H1194L1200 64V80Z", "orange") + rect(936, 74, 264, 9, "orange_d") + "".join(line(f"M{x} 60L{x - 10} 76", "orange_l", 2) for x in range(980, 1196, 28))
    b += rect(950, 82, 10, 168, "ink") + line("M1046 83V104", "ink", 3) + path("M1028 116C1030 100 1062 100 1064 116Z", "ink") + path("M1030 116H1062L1108 234H984Z", "yellow_l", .28) + ell(1046, 117, 12, 4, "yellow_l")
    b += rect(966, 184, 132, 9, "yellow_d", 2) + rect(966, 184, 132, 4, "yellow", 2) + line("M978 193V250M1086 193V250", "ink", 6)
    b += rect(996, 176, 44, 8, "ink", 2) + rect(1012, 160, 12, 18, "ink") + rect(974, 122, 84, 50, "ink", 5) + chart(979, 127, 74, 40)
    b += rect(1046, 180, 34, 5, "ink", 2) + path("M963 170h12v14h-12Z", "orange") + rect(971, 170, 4, 14, "orange_d")
    b += g(coder(), 1122, 250, .92)
    b += plant(1178, 250, .72)
    # crane arm loading the barge
    b += robot(880, 250, ((836, 118), (738, 84), (708, 150)), 28) + gripper(708, 160, 42) + crate(688, 182, 40, 28)
    b += line("M688 150C700 130 726 120 738 96", "ink", 3)
    b += cable("M306 386V302C306 238 538 236 546 316C552 408 646 446 730 412S812 346 884 346S1000 352 1000 300V193")
    return b


def work():
    b = rect(0, 0, 800, 480, "wall") + rect(0, 0, 800, 34, "wall_d") + rect(0, 300, 800, 90, "wall_d")
    for x in (450, 560, 670):
        b += rect(x, 62, 94, 92, "sky1", 4) + path(f"M{x} 154V126C{x + 24} 104 {x + 46} 116 {x + 94} 102V154Z", "hill") + path(f"M{x} 154V140C{x + 30} 130 {x + 60} 138 {x + 94} 128V154Z", "surf")
        b += f'<rect x="{x}" y="62" width="94" height="92" rx="4" fill="none" stroke="{C["cream"]}" stroke-width="7"/>' + line(f"M{x + 47} 64V152", "cream", 4)
    # pipes and lamps
    b += rect(0, 22, 800, 15, "sea") + rect(0, 22, 800, 5, "net") + "".join(rect(x, 17, 13, 25, "ink", 3) for x in (92, 380, 640))
    b += line("M196 0V48", "ink", 4) + path("M160 74C164 44 228 44 232 74Z", "ink") + path("M162 74H230L330 300H62Z", "yellow_l", .3) + ell(196, 75, 22, 5, "yellow_l")
    # floor and a tank further back
    b += rect(0, 386, 800, 94, "hill") + rect(0, 386, 800, 7, "hill_d") + path("M430 480L520 393H600L590 480ZM700 480L668 393H720L800 470V480Z", "hill_d", .45)
    b += path("M432 300V372C432 386 560 386 560 372V300Z", "hill2") + path("M530 300V381C552 379 560 376 560 372V300Z", "hill2_d") + ell(496, 300, 64, 12, "steel") + ell(496, 302, 55, 8, "surf")
    # main tank
    b += ell(222, 436, 196, 20, "ink", .25)
    tank = '<path d="M36 150V410C36 448 400 448 400 410V150Z"/>'
    w = rect(30, 150, 380, 300, "sea") + path("M30 250C120 234 220 264 410 244V450H30Z", "sea2") + path("M30 336C140 322 260 350 410 330V450H30Z", "sea3")
    w += "".join(path(f"M{x} 150h{k}l-70 300h-{k * 1.6:g}Z", "foam", .1) for x, k in ((120, 34), (210, 54), (330, 30)))
    w += "".join(circ(352 + dx, y, r, "foam", .65) for dx, y, r in ((0, 404, 4), (8, 384, 5), (-6, 362, 4), (5, 340, 6), (-4, 316, 4), (7, 294, 5), (0, 268, 6), (9, 244, 4), (-3, 222, 6))) + rect(334, 414, 38, 12, "ink", 5)
    w += path("M36 150V410C36 424 80 434 110 437V150Z", "foam", .07) + path("M356 150V433C384 428 400 420 400 410V150Z", "ink", .22)
    b += clip("tank", tank, w)
    for x, y, s, l, slow, r in ((112, 222, 1.12, 0, 0, -4), (276, 236, 1.0, 1, 1, 4), (128, 284, .8, 1, 1, 0), (268, 300, 1.2, 0, 0, 5), (98, 344, 1.05, 0, 1, 6), (222, 358, .86, 1, 0, -5), (290, 392, .9, 1, 1, 0), (154, 402, .74, 0, 0, 0)):
        b += fish(x, y, s, l, slow, r)
    b += ell(218, 152, 190, 36, "steel_d") + ell(218, 148, 190, 35, "steel") + ell(218, 151, 170, 26, "sea3") + ell(218, 154, 167, 23, "surf")
    b += "".join(rect(x, y, k, 3, "foam", 1.5, .85) for x, y, k in ((110, 148, 60), (250, 164, 70), (170, 170, 34), (300, 146, 40)))
    b += rect(24, 262, 390, 9, "steel_d", 4, .8) + rect(24, 262, 390, 3, "steel", 1, .8)
    b += path("M394 372h34v24h-34Z", "steel_d") + circ(440, 384, 15, "orange") + circ(440, 384, 8, "orange_d") + circ(440, 384, 3, "cream")
    b += rect(204, 196, 32, 60, "ink", 12) + rect(209, 201, 22, 40, "orange", 8) + rect(209, 201, 8, 40, "orange_l", 4) + rect(214, 250, 12, 10, "steel", 2)
    # bucket and hand net
    kit = line("M640 420L618 324", "yellow_d", 5) + path("M602 326C590 300 632 288 640 312C640 330 620 342 602 326Z", "aqua", .55) + line("M602 326C590 300 632 288 640 312Z", "ink", 3.5)
    kit += path("M626 392H670L664 436H632Z", "orange") + path("M652 392H670L664 436H650Z", "orange_d") + ell(648, 392, 22, 5, "ink")
    b += g(kit, -18, 0)
    # machine panel
    b += ell(520, 432, 64, 9, "ink", .25) + rect(508, 290, 24, 134, "ink_l") + rect(522, 290, 10, 134, "ink") + path("M474 432L486 418H554L566 432Z", "ink")
    b += rect(438, 134, 166, 172, "ink", 12) + rect(438, 134, 166, 164, "ink_l", 12) + rect(446, 142, 150, 148, "ink", 8) + chart(454, 150, 134, 88)
    for x, c in ((466, "orange"), (500, "yellow"), (534, "aqua")):
        b += circ(x, 264, 13, "ink_h") + circ(x, 263, 9.5, c)
    b += circ(572, 264, 14, "steel_d") + circ(572, 264, 11, "steel") + line("M572 264L578 256", "ink", 3)
    b += ell(728, 440, 58, 9, "ink", .25) + g(biologist(), 716, 440, 1.12)
    b += cable("M220 204V96C220 46 520 40 520 134")
    return b


def ai():
    b = rect(0, 0, 800, 480, "sea") + "".join(circ(x, y, 2, "net", .8) for x in range(24, 800, 32) for y in range(24, 384, 32))
    b += rect(0, 396, 800, 84, "sea4") + rect(0, 384, 800, 18, "yellow_d") + rect(0, 384, 800, 7, "yellow")
    # laptop with a conversation on it
    b += rect(38, 366, 262, 10, "ink", 4, .4) + rect(52, 186, 234, 178, "ink", 12) + rect(62, 196, 214, 154, "cream", 5) + rect(62, 196, 214, 18, "cream_d", 5) + "".join(circ(x, 205, 3.6, c) for x, c in ((74, "orange"), (86, "yellow"), (98, "leaf")))
    b += path("M30 364H308V372Q308 384 296 384H42Q30 384 30 372Z", "steel_d") + rect(30, 364, 278, 8, "steel", 3) + rect(142, 364, 54, 6, "steel_d", 3)
    b += rect(128, 226, 134, 34, "aqua", 10) + path("M246 256h14v14Z", "aqua") + line("M142 238H246M142 249H216", "sea", 5)
    b += rect(76, 272, 142, 60, "sea", 10) + path("M80 326h16L80 342Z", "sea") + line("M92 287H200M92 301H188M92 315H150", "foam", 5) + rect(158, 309, 8, 12, "orange", 1)
    # flow modules clipped on a rail
    b += rect(330, 136, 236, 16, "steel_d") + rect(330, 136, 236, 5, "steel")

    def module(x, c, icon, led):
        return (rect(x + 5, 98, 106, 104, "ink", 9, .35) + rect(x, 92, 106, 104, c, 9) + rect(x, 168, 106, 28, c + "_d", 9) + rect(x, 92, 106, 10, c + "_l" if c + "_l" in C else c, 5)
                + rect(x + 14, 112, 78, 48, "ink", 6) + icon + circ(x + 22, 182, 5, "ink") + circ(x + 22, 182, 3.4, led) + rect(x + 36, 179, 54, 6, "ink", 3, .4)
                + rect(x - 8, 134, 14, 20, "steel", 3) + rect(x + 100, 134, 14, 20, "steel", 3))
    funnel = line("M352 122H396L380 138V150L368 154V138Z", "aqua", 4)
    fx = line("M494 152C502 152 502 122 512 122M490 136H508M520 132L536 150M536 132L520 150", "yellow", 4)
    b += cable("M286 280C326 280 298 144 330 144M432 144H468M574 144H640")
    b += module(330, "yellow", funnel, "leaf") + module(468, "orange", fx, "yellow_l")
    # knife switch, held open by a hand
    b += rect(634, 76, 132, 190, "ink", 12, .35) + rect(628, 70, 132, 190, "cream", 12) + rect(628, 244, 132, 16, "cream_d", 8) + "".join(circ(x, y, 4, "steel_d") for x in (642, 746) for y in (84, 236))
    b += rect(652, 128, 40, 32, "ink", 5) + rect(658, 134, 10, 20, "yellow_d", 2) + rect(676, 134, 10, 20, "yellow_d", 2)
    b += rect(652, 206, 40, 30, "ink", 5) + rect(658, 200, 10, 22, "yellow_d", 2) + rect(676, 200, 10, 22, "yellow_d", 2)
    b += line("M672 146L730 174", "yellow_d", 12) + line("M672 143L730 171", "yellow", 6) + circ(672, 145, 8, "ink_h") + circ(672, 145, 3, "cream")
    b += line("M730 174L752 184", "ink", 17)
    b += line("M812 262L764 194", "orange_d", 46) + line("M806 254L762 190", "orange", 36) + line("M786 232L762 196", "orange_l", 6) + line("M764 212L780 196", "aqua", 13)
    b += path("M738 172C746 160 764 164 772 176L780 192L764 210C750 208 738 200 736 188Z", "skin") + line("M742 178L754 196M750 172L762 190M735 186L744 198", "skin_d", 3) + line("M744 172C736 176 734 184 738 190", "skin", 9)
    # pump on the bench
    b += cable("M672 236V268C672 292 640 284 640 306")
    b += rect(560, 370, 210, 14, "ink", 3) + rect(580, 306, 112, 62, "sea3", 10) + rect(580, 306, 112, 16, "surf", 8) + "".join(line(f"M{x} 326V362", "surf", 4) for x in range(592, 690, 12)) + rect(622, 296, 36, 14, "ink", 3)
    b += rect(690, 326, 16, 22, "steel_d") + path("M706 290H744V262H784V284H770V340A36 36 0 1 1 706 318Z", "steel_d", 0) + rect(722, 278, 30, 40, "steel_d") + rect(722, 278, 11, 40, "steel") + rect(714, 270, 46, 11, "ink", 2)
    b += circ(732, 338, 38, "steel_d") + circ(730, 336, 36, "steel") + circ(732, 338, 25, "ink") + "".join(g(path("M0 0C-5 -10 0 -20 11 -21C14 -11 9 -2 0 0Z", "aqua"), 732, 338, rot=a) for a in range(0, 360, 72)) + circ(732, 338, 5, "cream")
    b += "".join(circ(732 + 31 * math.cos(math.radians(a)), 338 + 31 * math.sin(math.radians(a)), 2.4, "ink") for a in range(30, 390, 60))
    b += plant(470, 384, 1) + path("M390 350H424V384H396Q390 384 390 378Z", "orange") + path("M412 350H424V384H410Z", "orange_d") + line("M390 356q-13 0 -13 10t13 10", "orange", 5) + ell(407, 350, 17, 4, "hair")
    b += line("M400 338q-6 -8 0 -15t0 -15M414 338q-6 -8 0 -15t0 -15", "foam", 3, .5)
    return b


def wires():
    b = rect(0, 0, 800, 480, "yellow") + rect(0, 0, 800, 300, "yellow") + "".join(circ(x, y, 2.6, "yellow_d", .7) for x in range(24, 800, 28) for y in range(24, 290, 28))
    # tools on the board, in one tone
    b += line("M48 60V128", "yellow_d", 7) + rect(38, 124, 20, 52, "yellow_d", 7) + line("M100 86V170", "yellow_d", 13) + path("M84 64a18 18 0 0 0 32 0l0 22a18 18 0 0 1 -32 0Z", "yellow_d") + circ(100, 172, 13, "yellow_d") + circ(100, 172, 6, "yellow")
    b += rect(0, 412, 800, 68, "yellow_d") + rect(0, 412, 800, 6, "orange_d", 0, .5)
    # belt
    b += "".join(rect(x, 372, 14, 74, "ink") + rect(x - 8, 442, 30, 8, "ink", 3) for x in (78, 448)) + line("M85 426H455", "ink_l", 6)
    b += rect(28, 336, 520, 44, "ink", 22) + rect(40, 334, 496, 8, "ink_h", 4) + "".join(circ(x, 360, 11, "steel_d") + circ(x, 359, 8, "steel") + circ(x, 359, 2.6, "ink") for x in range(52, 540, 59))

    def part(x, bad=False):
        c = "orange" if bad else "sea"
        hi, lo = ("orange_l", "orange_d") if bad else ("net", "sea3")
        s = rect(x, 268, 92, 66, c, 6) + rect(x + 66, 268, 26, 66, lo, 6) + rect(x, 268, 92, 9, hi, 4) + "".join(circ(x + a, y, 3, lo) for a in (11,) for y in (286, 324))
        s += circ(x + 43, 304, 20, "ink") + circ(x + 43, 304, 15, "steel") + circ(x + 43, 304, 6, "ink")
        return s + (line(f"M{x + 34} 292l8 9l-4 7l9 9", "orange_d", 3.5) if bad else "")
    b += path("M248 196H284L356 336H176Z", "cream", .6)
    b += part(52) + part(220, True) + part(402)
    b += line("M206 278v-20h20M306 258h20v20M206 322v20h20M306 342h20v-20", "cream", 5)
    # camera
    b += rect(256, 0, 20, 64, "ink_l") + rect(268, 0, 8, 64, "ink") + rect(240, 56, 52, 14, "ink", 4)
    b += rect(206, 68, 120, 82, "ink", 10) + rect(206, 68, 120, 74, "ink_l", 10) + rect(216, 78, 100, 40, "ink", 5) + "".join(line(f"M{x} 86V110", "ink_h", 4) for x in range(228, 284, 11)) + circ(302, 92, 6, "orange") + circ(302, 92, 2.6, "yellow_l")
    b += rect(238, 148, 56, 24, "ink", 4) + rect(244, 150, 10, 20, "ink_h", 2) + path("M228 172H304L312 192H220Z", "steel_d") + path("M228 172H250L244 192H220Z", "steel") + ell(266, 193, 40, 6, "cream")
    # board
    b += g(rect(6, 7, 232, 124, "ink", 10, .25) + rect(0, 0, 232, 124, "sea", 10) + rect(0, 0, 232, 6, "net", 3)
           + line("M104 34H128V20H176M104 48H140V84H160M104 62H122V104H190M60 90V108H34", "aqua", 2.5, .75)
           + rect(20, 22, 86, 72, "steel_d", 4) + rect(20, 22, 86, 66, "steel", 4) + line("M32 38H72M32 50H60", "steel_d", 4) + circ(92, 36, 4, "steel_d")
           + line("M164 18h12v18h12v-18h12v18h12v-18h8", "yellow", 4.5) + rect(158, 62, 48, 34, "ink", 4) + rect(164, 68, 16, 4, "ink_h", 1)
           + circ(134, 98, 5, "leaf") + circ(134, 98, 2.4, "yellow_l") + rect(-10, 48, 22, 28, "steel_d", 3) + rect(-10, 48, 22, 9, "steel", 3)
           + "".join(rect(18 + i * 17, 112, 9, 24, "yellow_d", 1) + rect(18 + i * 17, 112, 4, 24, "yellow_l", 1) for i in range(12)), 536, 36)
    # arm picking a good part
    b += rect(622, 432, 156, 18, "ink", 4) + robot(700, 434, ((654, 262), (530, 186), (450, 216)), 34, "cream") + gripper(450, 226, 62)
    b += cable("M326 104C400 50 444 98 526 98")
    return b


# ------------------------------------------------------------ files

CSS = (".pulse{stroke-dasharray:5 95;stroke-dashoffset:100;animation:p 5s linear infinite}@keyframes p{to{stroke-dashoffset:0}}"
       ".swim{animation:s 6s ease-in-out infinite alternate}.swim.b{animation-duration:8s}@keyframes s{to{transform:translateX(14px)}}"
       "@media (prefers-reduced-motion:reduce){.pulse,.swim{animation:none}.pulse{stroke-dasharray:0 100}}")


def doc(x, w, h, label, body, gap=0):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} 0 {w} {h + gap}" width="{w}" height="{h + gap}" role="img" aria-label="{label}">'
            f"<style>{CSS}</style>{clip('frame', f'<path d=\"M0 0H1200V{h}H0Z\"/>', body)}</svg>\n")


HERO = "A fish pen at sea, a robot arm loading a barge and a person at a screen in a cabin on the quay, joined by one orange cable"
if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    art = {
        "hero": doc(0, 1200, 500, HERO, hero()),
        "hero-mobile": doc(560, 640, 500, HERO, hero()),
        "work": doc(0, 800, 480, "A fish tank, a machine panel and a person in waders reading it, joined by a cable", work(), GAP),
        "ai": doc(0, 800, 480, "A conversation on a laptop wired through a flow to a switch that a hand keeps open, before a pump", ai(), GAP),
        "wires": doc(0, 800, 480, "A camera inspecting parts on a belt, a robot arm and a small board", wires(), GAP),
    }
    for name, svg in art.items():
        (OUT / f"{name}.svg").write_text(svg)
