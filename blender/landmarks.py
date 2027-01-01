"""One island per project or section -> models/<name>.glb
Run: blender -b --factory-startup -P blender/landmarks.py -- computer

Each island is one part plus the pieces that move by themselves. index.html places those pieces."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy
from mathutils import Matrix, Vector
from kit import *

FLAT = turn(90, 'X')  # lays a drum on its side, facing the viewer
INK, NAVY, SLATE, CREAM = 0x23213a, 0x3d3a55, 0x57537a, 0xf6ecd8
LIMEC, AMBER, CORAL, BLUE, TEAL, PINK, LILAC = 0xc8f060, 0xffb547, 0xe2705c, 0x5f9bd6, 0x3f8f8a, 0xf08fb3, 0xb48be0
WOOD, BARK = (0xb07a4c, 0xa87146, 0xba8556), 0x74482f
STONE = (0xa79fa6, 0x978f9b, 0xb5adb0)


def near(*spots):
    """Keeps flowers and grass away from (x, z, radius) spots."""
    return lambda x, z: any(math.hypot(x - a, z - b) < r for a, b, r in spots)


def path(p, points, colors=(0xc9c0c2, 0xb8aeb4, 0xd4cbc9)):
    for x, z, s in points:
        p.box(pick(*colors), x, .03, z, s, .1, s * .85, bevel=.04, rot=turn(rng.uniform(-14, 14)))


def person(p, shirt, hair, skin=0xc68a62, sitting=False):
    """A small friend. p is an At, facing its own +z."""
    if sitting:
        for s in (-.12, .12):
            p.box(0x39406e, s, .5, .2, .19, .19, .5)
            p.box(0x39406e, s, .28, .4, .18, .42, .19)
            p.box(0xfbf6ec, s, .07, .45, .2, .13, .3)
        p.box(shirt, 0, .78, 0, .54, .52, .36, bevel=.05)
        for s in (-1, 1):
            p.box(shirt, s * .33, .82, .14, .15, .18, .42, bevel=.04)
            p.box(skin, s * .33, .82, .4, .13, .14, .13, bevel=.03)
        y = 1.32
    else:
        for s in (-.12, .12):
            p.box(0x39406e, s, .2, 0, .19, .36, .2)
            p.box(0xfbf6ec, s, .06, .03, .2, .12, .3)
        p.box(shirt, 0, .62, 0, .54, .52, .36, bevel=.05)
        for s in (-1, 1):
            p.box(shirt, s * .34, .62, 0, .15, .42, .2, bevel=.04)
        y = 1.16
    p.box(skin, 0, y, 0, .56, .5, .5, bevel=.07)
    p.box(hair, 0, y + .28, -.02, .62, .16, .56, bevel=.05)
    p.box(hair, 0, y + .08, -.25, .6, .42, .1, bevel=.03)
    p.box(hair, -.12, y + .2, .25, .3, .12, .06, bevel=.02)
    for s in (-.12, .12):
        p.box(INK, s, y, .255, .075, .11, .02, bevel=.006)
        p.box(0xe08a72, s * 1.7, y - .1, .252, .08, .045, .012, bevel=.004)
    p.box(0x7a3b33, 0, y - .14, .252, .12, .03, .012, bevel=.004)


# ---------------------------------------------------------------- Tandem: an agent that tidies files and asks first
def computer():
    p = Part()
    terrain(p, seed=5, avoid=near((-.9, -.6, 2.7), (2.5, -1.4, 1.5), (-.6, 1.5, 2.0), (2.6, .4, 1)), grass=(0x6fbf8f, 0x62b384, 0x7ccb9b, 0x68b98a), tuft=(0x4c9c72, 0x93dbab), flowers=(0xffffff, 0x9fd8ff, 0xffd35c))
    X, Z = -.9, -1.0
    planks(p, X, Z + .1, 5.0, 2.5, colors=(0x8f86b0, 0x857ca6, 0x9990ba), size=.42)
    # the monitor: a chunky case you could walk around
    p.box(0xe9dfcb, X, .3, Z, 2.4, .42, 1.5, bevel=.08)
    p.box(0xd8ccb6, X, .62, Z, 1.2, .35, .9, bevel=.05)
    p.box(0xf3ead8, X, 2.4, Z, 4.4, 3.3, 1.3, bevel=.12, cell=.4)
    p.box(0xe0d5c0, X, 2.45, Z - .8, 3.4, 2.5, .6, bevel=.12)
    p.box(0xd0c4ad, X, 2.52, Z + .64, 4.0, 2.72, .1, bevel=.04)
    p.box(0x202a44, X, 2.52, Z + .68, 3.76, 2.48, .08, cell=.3, bevel=.02, jitter=0)
    f = Z + .74
    for i in range(6):
        p.box(0xc4b8a0, X - 1.7 + i * .22, .96, Z + .66, .1, .12, .04, bevel=.01)
    p.box(LIMEC, X + 1.75, .96, Z + .67, .16, .12, .06, mat=LIME)
    # its window: a list of files, each ticked, and a question at the bottom
    p.box(0xeaf2ff, X, 2.55, f, 3.4, 2.1, .05, mat=SCREEN, bevel=.02)
    p.box(0x6f8fe8, X, 3.48, f + .04, 3.4, .26, .05, bevel=.02)
    for i, c in enumerate((0xff7d6e, 0xffd35c, 0x7ed67e)):
        p.box(c, X - 1.54 + i * .2, 3.48, f + .08, .12, .12, .04, bevel=.02)
    for i, c in enumerate((CORAL, BLUE, 0xf2b93f)):
        y = 3.12 - i * .38
        p.box(c, X - 1.42, y, f + .05, .28, .28, .06, bevel=.03)
        p.box(0x7c86ad, X - .3, y + .06, f + .05, 1.6 - i * .28, .09, .04, bevel=.01)
        p.box(0xb6bfdc, X - .55, y - .09, f + .05, 1.1, .06, .04, bevel=.01)
        p.box(0x4fae5b, X + 1.32, y, f + .05, .28, .28, .06, bevel=.05)
        p.box(0xffffff, X + 1.28, y - .035, f + .1, .05, .12, .03, bevel=.008, rot=turn(45, 'Z'))
        p.box(0xffffff, X + 1.355, y + .01, f + .1, .05, .19, .03, bevel=.008, rot=turn(-40, 'Z'))
    p.box(0x4fae5b, X + .85, 1.76, f + .06, 1.15, .36, .1, bevel=.05)
    p.box(0xffffff, X + .85, 1.76, f + .13, .6, .08, .03, bevel=.01)
    p.box(0xc3cbe2, X - .55, 1.76, f + .06, 1.15, .36, .1, bevel=.05)
    p.box(0x7c86ad, X - .55, 1.76, f + .13, .5, .08, .03, bevel=.01)
    # a plant and a small duck on top
    p.box(CORAL, X - 1.5, 4.22, Z, .5, .36, .5, bevel=.06)
    for i in range(16):
        p.box(pick(0x4f9f58, 0x62b060, 0x3f8a4c), X - 1.5 + rng.uniform(-.28, .28), 4.5 + rng.uniform(0, .4), Z + rng.uniform(-.25, .25), .24, .24, .24, bevel=.05)
    p.box(0xffd23f, X + 1.3, 4.2, Z + .1, .5, .3, .4, bevel=.09)
    p.box(0xffd23f, X + 1.42, 4.48, Z + .14, .3, .3, .3, bevel=.07)
    p.box(0xff9040, X + 1.44, 4.45, Z + .33, .16, .08, .14, bevel=.02)
    p.box(INK, X + 1.34, 4.53, Z + .295, .05, .06, .02, bevel=.006)
    p.box(INK, X + 1.52, 4.53, Z + .295, .05, .06, .02, bevel=.006)
    # keyboard and mouse
    k = At(p, X - .15, 0, 1.55, 6)
    k.box(0xe9dfcb, 0, .16, 0, 3.0, .2, 1.15, bevel=.06)
    for r in range(3):
        for i in range(9):
            c = LIMEC if (r, i) == (0, 8) else CORAL if (r, i) == (2, 0) else pick(0xffffff, 0xf4eefc)
            k.box(c, -1.24 + i * .31, .32, -.32 + r * .29, .26, .16, .24, bevel=.04)
    k.box(0xffffff, .1, .32, .47, 1.5, .14, .17, bevel=.04)
    # the overflowing downloads folder, and three neat trays beside it
    d = At(p, 2.55, 0, -1.75, -12)
    d.box(0xe0a030, 0, .75, -.2, 1.7, 1.4, .14, bevel=.05)
    d.box(0xe0a030, -.5, 1.5, -.2, .65, .22, .14, bevel=.04)
    for i, c in enumerate((0xffffff, 0xcfe4ff, 0xffe1da)):
        d.box(c, -.35 + i * .33, 1.1 + (i % 2) * .22, -.03 + i * .05, .8, 1.1, .05, bevel=.015, rot=turn((8, -5, -14)[i], 'Z'))
        for j in range(3):
            d.box(0x9aa5c8, -.35 + i * .33, 1.42 + (i % 2) * .22 - j * .13, .0 + i * .05, .5, .05, .02, bevel=.004, rot=turn((8, -5, -14)[i], 'Z'))
    d.box(0xffc64d, 0, .6, .2, 1.7, 1.15, .14, bevel=.05, rot=turn(8, 'X'))
    for i, c in enumerate((CORAL, BLUE, 0xf2b93f)):
        t = At(p, 3.0, 0, -.2 + i * .66, 0)
        t.box(c, 0, .14, 0, .95, .22, .54, bevel=.04)
        for j in range(3):
            t.box(0xffffff, rng.uniform(-.03, .03), .29 + j * .06, 0, .74, .05, .4, bevel=.012)
    tree(p, -3.1, -2.75, .72, leaves=(0x2f8f83, 0x3aa394, 0x4db8a6, 0x6accb8))
    pine(p, 3.1, -3.15, .62, leaves=(0x2f8f83, 0x3aa394))
    path(p, ((.9, 2.75, .7), (1.7, 2.6, .5), (2.1, 3.2, .5)))

    h = Part()  # the helper, hovering with a clipboard
    h.box(0xf6ecd8, 0, .42, 0, .8, .62, .62, bevel=.1)
    h.box(0xf6ecd8, 0, 1.12, 0, 1.14, .78, .84, bevel=.14)
    h.box(INK, 0, 1.12, .42, .92, .52, .06, bevel=.05)
    for s in (-.2, .2):
        h.box(LIMEC, s, 1.16, .46, .15, .21, .04, mat=LIME, bevel=.03)
    h.box(LIMEC, 0, .96, .46, .2, .04, .04, mat=LIME, bevel=.01)
    for s in (-1, 1):
        h.box(TEAL, s * .62, 1.12, 0, .14, .4, .4, bevel=.05)
        h.box(0xe0d5c0, s * .5, .48, .12, .16, .2, .46, bevel=.05)
    h.box(SLATE, 0, 1.62, 0, .08, .3, .08)
    h.box(LIMEC, 0, 1.82, 0, .2, .2, .2, mat=LIME, bevel=.06)
    h.box(TEAL, 0, .06, 0, .5, .14, .4, bevel=.05)
    h.box(0x7fe3ff, 0, -.08, 0, .32, .1, .26, mat=CYAN, bevel=.03)
    h.box(0xa8764a, 0, .52, .42, .54, .62, .05, bevel=.02, rot=turn(-14, 'X'))
    h.box(0xffffff, 0, .52, .46, .44, .5, .02, bevel=.006, rot=turn(-14, 'X'))
    for i in range(3):
        h.box(0x4fae5b, -.13, .66 - i * .13, .49 - i * .032 + .035, .07, .07, .02, bevel=.006)
        h.box(0x9aa5c8, .06, .66 - i * .13, .49 - i * .032 + .035, .2, .04, .02, bevel=.006)
    return p, {'helper': h}


# ---------------------------------------------------------------- GrabPic: a camera that finds faces
def face(skin, hair, back, kind):
    c = Part()
    c.box(0xfffaf0, 0, 0, 0, 1.12, 1.36, .09, bevel=.03)
    art = {
        'a': ['bbbbbbbb', 'bbhhhhbb', 'bhhhhhhb', 'bhsssshb', 'bsesseshb'[:8], 'bssssssb', 'bbsmmsbb', 'bccccccb'],
        'b': ['bbhhhhbb', 'bhhhhhhb', 'hhsssshh', 'hhesseshh'[:8], 'hhsssshh', 'hhsmmshh', 'hbssssbh', 'bccccccb'],
        'c': ['bbbbbbbb', 'bbsssshb', 'bhsssshb', 'bsssssbb', 'bsesesbb', 'bhsssshb', 'bhhmmhhb', 'bchhhhcb'],
        'd': ['bbkkkkbb', 'bkkkkkkb', 'bhsssshb', 'bsesesbb', 'bssssssb', 'bbsmmsbb', 'bbssssbb', 'bccccccb'],
    }[kind]
    art = [(r + 'b' * 8)[:8] for r in art]
    pixels(c, art, {'b': back, 'h': hair, 's': skin, 'e': INK, 'm': 0x9c4a40, 'c': 0xfbf6ec, 'k': CORAL}, 0, .13, .055, .115, .03)
    for sx in (-1, 1):  # the match brackets
        for sy in (-1, 1):
            c.box(LIMEC, sx * .36, .13 + sy * .43, .1, .2, .05, .04, mat=LIME, bevel=.008)
            c.box(LIMEC, sx * .44, .13 + sy * .35, .1, .05, .2, .04, mat=LIME, bevel=.008)
    return c


def camera():
    p = Part()
    terrain(p, seed=11, avoid=near((-.8, 0, 2.1), (1, 2.8, .8), (2.0, 1.75, .6), (3.2, 1.1, .6), (2.2, -.35, .6), (3.4, -1.0, .6)), grass=(0xd9a441, 0xcf9638, 0xe2b250, 0xc98d3a), tuft=(0xb87a2c, 0xf0c566), flowers=(0xffffff, 0xff8d5c, 0xe2604f))
    X = -.8
    p.drum(0x8a5a3c, X, .12, 0, 2.0, .24, n=32)
    p.drum(0xa8764a, X, .28, 0, 1.8, .12, n=32)
    p.box(SLATE, X, .5, 0, 1.0, .4, 1.0, bevel=.08)
    # body: silver top, pebbled middle
    p.box(0x343150, X, 1.65, 0, 3.7, 1.9, 1.5, bevel=.16, cell=.3)
    for i in range(11):
        for j in range(5):
            x, y = X - 1.62 + i * .325, .98 + j * .33
            if math.hypot(x - X - .1, y - 1.65) > 1.12:
                p.box(pick(0x423e62, 0x3b375a), x, y, .76, .28, .28, .07, bevel=.05)
    p.box(0xd9d4e2, X, 2.72, 0, 3.74, .36, 1.54, bevel=.1)
    p.box(0xc6bfd2, X, .72, 0, 3.74, .16, 1.54, bevel=.06)
    p.box(0xe6e2ec, X + .1, 3.08, 0, 1.4, .56, 1.2, bevel=.12)
    p.box(0xfff4d8, X + .1, 3.1, .6, 1.0, .36, .08, mat=WINDOW, bevel=.04)
    p.drum(CORAL, X - 1.3, 3.0, .1, .3, .24)
    p.drum(0xaaa3b8, X - 1.3, 2.92, .1, .4, .08)
    p.drum(0xaaa3b8, X + 1.35, 3.0, 0, .4, .24, n=20)
    for i in range(10):
        a = i * math.tau / 10
        p.box(0x8f879f, X + 1.35 + .4 * math.cos(a), 3.0, .4 * math.sin(a), .07, .2, .07, bevel=.01)
    p.box(AMBER, X + 1.35, 1.0 + 1.25, .78, .46, .22, .06, bevel=.04)
    p.box(LIMEC, X - 1.5, 2.3, .8, .16, .16, .06, mat=LIME, bevel=.04)
    lx = X + .1
    for r, h, z, c in ((1.12, .5, .95, 0xc6bfd2), (1.0, .5, 1.3, 0x2b2843), (1.04, .12, 1.25, CORAL), (.9, .35, 1.62, 0x3d3a55)):
        p.drum(c, lx, 1.65, z, r, h, n=36, rot=FLAT)
    p.drum(0x15132a, lx, 1.65, 1.8, .74, .06, n=32, rot=FLAT, bevel=.01)
    p.drum(0x3aa7d8, lx, 1.65, 1.84, .56, .05, n=28, rot=FLAT, mat=CYAN, bevel=.01)
    p.drum(0x9beaff, lx, 1.65, 1.875, .34, .05, n=24, rot=FLAT, mat=CYAN, bevel=.01)
    p.box(0xffffff, lx - .24, 1.9, 1.92, .17, .17, .03, mat=SCREEN, bevel=.03)
    p.box(0xffffff, lx + .2, 1.45, 1.92, .09, .09, .03, mat=SCREEN, bevel=.02)
    # strap
    for i in range(9):
        p.box(CORAL if i % 2 else 0xf08a72, X - 1.98 - .22 * math.sin(i / 8 * math.pi), 2.5 - i * .27, -.1 + i * .05, .1, .3, .3, bevel=.03)
    # a strip of film running over the grass
    for i in range(11):
        a = i / 10
        x, z = -3.2 + a * 3.6, 2.5 + .35 * math.sin(a * 5)
        r = turn(-20 * math.cos(a * 5))
        p.box(INK, x, .06, z, .37, .08, .8, bevel=.012, rot=r)
        p.box(pick(0x8cc8f5, 0xf7d774, 0xf3a683, 0xd59bf0), x, .11, z, .28, .03, .44, bevel=.008, rot=r)
        for s in (-.31, .31):
            p.box(0xffffff, x + s * math.sin(math.radians(-20 * math.cos(a * 5))), .11, z + s, .12, .03, .08, bevel=.006, rot=r)
    p.drum(AMBER, -3.3, .36, 1.9, .3, .66, n=20)
    p.drum(INK, -3.3, .7, 1.9, .33, .08, n=20)
    # easel posts for the photos, in a curve
    for x, z in ((2.0, 1.75), (3.2, 1.1), (2.2, -.35), (3.4, -1.0)):
        p.box(0x8a5a3c, x, .2, z, .34, .4, .34, bevel=.05)
        p.box(LIMEC, x, .43, z, .2, .07, .2, mat=LIME, bevel=.02)
    tree(p, -3.0, -2.6, .95, leaves=(0xc9572f, 0xe07a35, 0xf0a040, 0xf6bd55))
    tree(p, 3.2, -3.0, .62, leaves=(0xb8433a, 0xd45f45, 0xe8804f, 0xf2a35e))
    for _ in range(26):
        a, r = rng.uniform(0, 6.28), rng.uniform(.5, 1.5)
        p.box(pick(0xe07a35, 0xf0a040, 0xc9572f), -3 + r * math.cos(a) * .7, .03, -2.2 + r * math.sin(a), .15, .03, .15, bevel=.006, rot=turn(rng.uniform(0, 90)))
    path(p, ((1.0, 2.85, .75), (1.6, 3.3, .5)), colors=(0xb98d6a, 0xa97e5e))
    cards = [face(0xc68a62, 0x2a2438, 0x8cc8f5, 'a'), face(0xf0c8a0, 0x9c4a2c, 0xf7d774, 'b'), face(0x8a5a40, 0xe8e2ee, 0xf3a683, 'c'), face(0xe0a878, 0x4a3226, 0xc9a7ff, 'd')]
    return p, {f'card{i}': c for i, c in enumerate(cards)}


# ---------------------------------------------------------------- two workshops trading: a music hut and a code hut
def hut(p, x, z, roof, door, sign):
    h = At(p, x, 0, z)
    W, D = 2.0, 1.9
    for i in range(5):
        h.box(pick(*STONE), -W / 2 + .2 + i * .4, .12, D / 2, .4, .26, .2, bevel=.05)
        h.box(pick(*STONE), W / 2, .12, -D / 2 + .19 + i * .38, .2, .26, .38, bevel=.05)
    h.box(CREAM, 0, .95, 0, W, 1.65, D, cell=.25, jitter=0)
    for a in (-W / 2, W / 2):
        for b in (-D / 2, D / 2):
            h.box(BARK, a, .95, b, .16, 1.7, .16)
    h.box(BARK, 0, 1.72, D / 2 + .01, W, .13, .13)
    h.box(BARK, W / 2 + .01, 1.72, 0, .13, .13, D)
    h.box(0x5a3626, -.42, .72, D / 2 + .02, .72, 1.2, .1)
    for i in range(3):
        h.box(pick(door, door), -.62 + i * .2, .7, D / 2 + .08, .19, 1.06, .06, bevel=.015)
    h.box(0xffc94d, -.2, .68, D / 2 + .13, .07, .07, .05, bevel=.02)
    h.box(0xffd873, .5, .98, D / 2 + .03, .6, .6, .05, mat=WINDOW, bevel=.01)
    for a, w, t in ((0, .72, .07), (0, .05, .6)):
        if w > t:
            for y in (-.32, .32):
                h.box(0xfff6e2, .5, .98 + y, D / 2 + .06, w, t, .08, bevel=.015)
            h.box(0xfff6e2, .5, .98, D / 2 + .06, w, .04, .06, bevel=.01)
        else:
            for a2 in (-.33, 0, .33):
                h.box(0xfff6e2, .5 + a2, .98, D / 2 + .06, w, t, .07, bevel=.01)
    h.box(0xffd873, W / 2 + .03, 1.0, 0, .05, .6, .6, mat=WINDOW, bevel=.01)
    for a in (-.33, 0, .33):
        h.box(0xfff6e2, W / 2 + .06, 1.0, a, .07, .68, .05, bevel=.01)
        h.box(0xfff6e2, W / 2 + .06, 1.0 + a, 0, .07, .05, .72, bevel=.01)
    # tiled gable facing the viewer
    rows, step, half = 6, .2, W / 2 + .3
    dx = half / rows
    for r in range(rows):
        y, off = 1.85 + r * step, half - (r + .5) * dx
        w = 2 * min(W / 2 - .02, half - (r + 1) * dx)
        if w > .1:
            h.box(CREAM, 0, y + .02, 0, w, step + .02, D - .02, bevel=.005, jitter=0)
        for s in (-1, 1):
            for t in range(6):
                trim = t in (0, 5)
                h.box(roof[0] if trim else pick(*roof[1:]), s * off, y + (.03 if trim else rng.uniform(-.015, .015)), -D / 2 - .24 + (t + .5) * (D + .48) / 6, dx + .15, .18, (D + .48) / 6, bevel=.04)
    for t in range(6):
        h.box(roof[0], 0, 1.85 + rows * step + .02, -D / 2 - .24 + (t + .5) * (D + .48) / 6, .34, .18, (D + .48) / 6, bevel=.045)
    h.box(BARK, 0, 2.2, D / 2 + .1, .78, .72, .1, bevel=.05)
    h.box(0xfff6e2, 0, 2.2, D / 2 + .15, .66, .6, .06, bevel=.03)
    sign(h, D / 2 + .2)


def huts():
    p = Part()
    terrain(p, seed=23, avoid=near((-2.2, -.7, 1.5), (2.2, -.7, 1.5), (0, 1.3, 1.0), (-1.5, 1.3, 1), (1.5, 1.3, 1), (0, 2.8, .8)), flowers=(0xc9a7ff, 0xb48be0, 0xffffff, 0xe0ccff), cover=120)

    def note(h, z):
        for x in (-.11, .15):
            h.box(INK, x, 2.24, z, .05, .3, .04, bevel=.01)
            h.box(INK, x - .06, 2.08, z, .15, .11, .04, bevel=.02)
        h.box(INK, .02, 2.38, z, .31, .08, .04, bevel=.01)

    def code(h, z):
        for s in (-1, 1):
            for t in (-1, 1):
                h.box(INK, s * .2, 2.2 + t * .075, z, .06, .2, .04, bevel=.01, rot=turn(s * t * 42, 'Z'))
        h.box(INK, 0, 2.2, z, .05, .36, .04, bevel=.01, rot=turn(-18, 'Z'))

    hut(p, -2.3, -.8, (0x35618f, 0x5f9bd6, 0x528ec9, 0x6da8e0), TEAL, note)
    hut(p, 2.3, -.8, (0xa4483c, 0xe58f7b, 0xdc7f6b, 0xec9d8a), 0x7a5fb0, code)
    planks(p, 0, 1.2, 5.6, .95, size=.36)
    for s in (-1, 1):
        for x in (-2.7, -.9, .9, 2.7):
            if s < 0 or abs(x) > 1:
                p.box(BARK, x, .3, 1.2 + s * .5, .12, .6, .12)
    # round stone plinth where the swap happens
    p.drum(0x978f9b, 0, .12, -.4, .95, .24, n=24)
    p.drum(0xb5adb0, 0, .3, -.4, .75, .16, n=24)
    p.drum(LIMEC, 0, .39, -.4, .5, .05, n=20, mat=LIME, bevel=.01)
    # goods outside each door
    for x, y, z, s, c in ((-3.35, .2, .75, .4, 0xba8556), (-3.4, .55, .72, .3, 0xb07a4c), (3.45, .2, .75, .4, 0xba8556)):
        p.box(c, x, y, z, s, s, s, bevel=.03)
    p.box(0x8a5a3c, 1.3, .3, .5, .1, .6, .1)
    p.box(0xe9d9bc, 1.3, .62, .52, .5, .3, .06, bevel=.02)
    p.box(0x8a5a3c, -1.05, .3, .5, .1, .6, .1)
    p.box(0xe9d9bc, -1.05, .62, .52, .5, .3, .06, bevel=.02)
    bulbs(p, (-1.25, 2.0, .3), (1.25, 2.0, .3), n=5, sag=.3)
    tree(p, -3.05, 2.75, .6, leaves=(0x8f6bc4, 0xa883d6, 0xc09ce6, 0xd6b9f2))
    tree(p, 3.1, 2.6, .55)
    tree(p, -.2, -3.0, .95, leaves=(0x8f6bc4, 0xa883d6, 0xc09ce6, 0xd6b9f2))
    path(p, ((0, 2.65, .75), (.3, 3.4, .5)))
    o = Part()  # a book and a palette circling each other
    b = At(o, 1.3, 0, 0, 90)
    b.box(BLUE, 0, 0, 0, .62, .78, .22, bevel=.03)
    b.box(0xffffff, .04, 0, 0, .6, .68, .16, bevel=.01)
    b.box(AMBER, 0, .08, .12, .34, .1, .03, bevel=.01)
    c = At(o, -1.3, 0, 0, 90)
    c.drum(0xd9a066, 0, 0, 0, .44, .12, n=20, rot=FLAT)
    for i, col in enumerate((CORAL, LIMEC, BLUE, AMBER, 0xd59bf0)):
        a = i * 1.05 + .3
        c.box(col, .25 * math.cos(a), .25 * math.sin(a), .08, .15, .15, .06, bevel=.03)
        c.box(col, .25 * math.cos(a), .25 * math.sin(a), -.08, .15, .15, .06, bevel=.03)
    return p, {'orbit': o}


# ---------------------------------------------------------------- Sleeve: a song goes in, a painting comes out
CLAY, RUST, MAROON, PETROL, BLUSH, PAPER = 0xbb7053, 0x9c5342, 0x6b332f, 0x2c6678, 0xe39d88, 0xfbf8f1


def curve(points, n):
    """n + 1 evenly spaced points on a smooth line through the given ones."""
    pts = [Vector((*q, 0)) for q in points]
    pts = [pts[0] * 2 - pts[1], *pts, pts[-1] * 2 - pts[-2]]
    fine = []
    for a, b, c, d in zip(pts, pts[1:], pts[2:], pts[3:]):
        for i in range(24):
            t = i / 24
            fine.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    fine.append(pts[-2])
    far = [0]
    for a, b in zip(fine, fine[1:]):
        far.append(far[-1] + (b - a).length)
    out, k = [], 0
    for i in range(n + 1):
        want = far[-1] * i / n
        while k < len(far) - 2 and far[k + 1] < want:
            k += 1
        out.append(fine[k].lerp(fine[k + 1], (want - far[k]) / max(1e-6, far[k + 1] - far[k])))
    return out


def strand(p, points, off, z, width, depth, color, n=20):
    """A painted line on a flat picture, off to one side of the curve. color is given how far along it is, 0 to 1."""
    line = curve(points, n)
    side = []
    for i in range(n + 1):
        t = (line[min(n, i + 1)] - line[max(0, i - 1)]).normalized()
        side.append(line[i] + Vector((-t.y, t.x, 0)) * off)
    for i, (a, b) in enumerate(zip(side, side[1:])):
        d, m = b - a, (a + b) / 2
        p.box(color((i + .5) / n), m.x, m.y, z, d.length + width * .3, width, depth, bevel=.012, jitter=.025, rot=turn(math.degrees(math.atan2(d.y, d.x)), 'Z'))


def easel():
    p = Part()
    dusk = [(0xb0705c, 0xa56552, 0xbb7c67), (0x93584f, 0x884f48, 0x9d6258), (0x74485a, 0x693f51, 0x7f5263), (0x583a55, 0x4e334c, 0x624360)]
    terrain(p, seed=71, avoid=near((-1, -1, 2.3), (2.2, 0, 1.6), (-2.6, 1.7, 1.2), (-1.4, 2.3, 1), (.4, 2.8, 1), (.4, .5, 1.1), (2.75, 3, .7)), grass=(0xe0ab9a, 0xd9a08f, 0xe7b7a6, 0xd49986), tuft=(0xb8705f, 0xf0cabb), flowers=(0xffffff, PETROL, 0xffd35c, 0xb5533f), rocks=dusk, cover=80)
    planks(p, -.8, -.75, 4.3, 2.5, colors=(0x9a6a50, 0x8f6049, 0xa67558), size=.42)

    # the easel, with one finished print on it: Sleeve's own picture of a pair, one wrapped around the other
    e = At(p, -.95, .1, -1.15, 14)
    for s in (-1, 1):
        e.box(pick(*WOOD), s * .78, 2.45, -.16, .16, 5.0, .14, bevel=.03, rot=turn(s * 8, 'Z'))
    e.box(WOOD[1], 0, 2.5, -.75, .14, 5.0, .12, bevel=.03, rot=turn(14, 'X'))
    e.box(WOOD[2], 0, 2.8, -.17, .2, 4.7, .12, bevel=.03)
    e.box(WOOD[0], 0, .42, -.1, 2.0, .13, .12, bevel=.03)
    e.box(WOOD[2], 0, .84, .1, 2.95, .14, .44, bevel=.03)
    e.box(WOOD[2], 0, 4.72, .02, .5, .24, .3, bevel=.04)
    e.box(PAPER, 0, 2.73, 0, 2.76, 3.62, .12, bevel=.02, cell=.15, jitter=0)
    X, Y = 2.34, 2.9  # the painted part, inside its white border
    at = lambda u, v: ((u - .5) * X, 4.38 - v * Y)
    e.box(0xf1ddd0, 0, 2.93, .07, X, Y, .04, bevel=.008, cell=.15, jitter=0, group='whole')
    e.box(0xd6b5a4, 0, 1.48 + .24, .085, X, .48, .04, bevel=.008, cell=.15, jitter=0, group='whole')
    e.drum(BLUSH, -.31, 3.24, .1, .84, .05, n=36, rot=FLAT, bevel=.012, jitter=0, group='whole')
    arch = [at(*q) for q in ((.215, .862), (.165, .65), (.33, .43), (.55, .335), (.75, .43), (.815, .6), (.815, .75))]
    bands = lambda k: lambda t: CLAY if t < .3 else (RUST, 0xa75c49)[k % 2] if t < .56 else MAROON if t < .76 else PETROL
    for k in range(4):
        strand(e, arch, (k - 1.5) * .078, .15 + .012 * (k % 2), .07, .07, bands(k))
    for r, last in ((.27, .86), (.38, .93)):  # rings, one for each time the main part is sung
        strand(e, [at(.2, .9)] + arch[1:5] + [at(.82, last)], r, .115, .022, .03, lambda t: 0xb98d7c, n=30)
    x, y = at(.545, .772)
    for k, (r, c) in enumerate(((.29, RUST), (.19, 0xa75c49), (.1, CLAY))):
        e.drum(c, x, y, .13 + k * .022, r, .07, n=22, rot=FLAT, bevel=.012, jitter=0)
    e.box(MAROON, x - .2, y - .16, .135, .36, .26, .08, bevel=.02)
    strand(e, [(x - .1, y + .14), (x - .14, y + .34), (x - .1, y + .52)], 0, .15, .23, .07, lambda t: CLAY, n=4)
    e.box(MAROON, 0, 1.25, .07, 1.05, .1, .03, bevel=.01, jitter=0)
    e.box(0xa08a80, 0, 1.09, .07, .56, .05, .03, bevel=.008, jitter=0)
    # a picture light over it
    e.box(NAVY, 0, 5.0, .22, .08, .08, .5, bevel=.02)
    e.box(NAVY, 0, 4.98, .5, 1.3, .13, .2, bevel=.04)
    e.box(0xffd873, 0, 4.9, .5, 1.16, .07, .13, mat=BULB, bevel=.02)
    # wet paint: a run of drips and three open pots
    for x, z, w, c in ((-1.0, .85, .3, PETROL), (-.72, 1.02, .14, PETROL), (-.55, .72, .2, CLAY), (1.2, .8, .18, BLUSH)):
        e.box(c, x, .005, z, w * 1.3, .05, w, bevel=.02, jitter=0)
    for x, z, c in ((-.5, .62, BLUSH), (.02, .5, CLAY), (.5, .66, PETROL)):
        a = At(p, x + .15, .09, z - .35)
        a.drum(0xe9e2dc, 0, .19, 0, .22, .38, n=18, bevel=.03)
        a.drum(c, 0, .385, 0, .18, .05, n=16, bevel=.01)
        a.box(c, .04, .27, .215, .1, .22, .03, bevel=.012)

    # the gramophone that plays the song
    g = At(p, 2.3, 0, .1, 4)
    for a in (-.6, .6):
        for b in (-.52, .52):
            g.box(MAROON, a, .13, b, .16, .26, .16, bevel=.03)
    g.box(0x8a4a3a, 0, .6, 0, 1.5, .74, 1.34, bevel=.06)
    g.box(0xa86450, 0, .6, .68, 1.2, .5, .05, bevel=.025)
    for i in range(7):
        g.box(MAROON, -.45 + i * .15, .6, .71, .07, .36, .03, bevel=.01)
    g.box(0xb5745d, 0, 1.0, 0, 1.64, .1, 1.48, bevel=.04)
    g.drum(NAVY, 0, 1.08, .1, .6, .08, n=28)
    g.box(LIMEC, .62, 1.08, .6, .12, .07, .12, mat=LIME, bevel=.02)
    g.box(AMBER, .92, .66, .1, .34, .07, .07, bevel=.02)  # crank
    g.box(AMBER, 1.06, .5, .1, .07, .36, .07, bevel=.02)
    g.box(CREAM, 1.13, .36, .1, .2, .11, .11, bevel=.03)
    # its horn: petals set in widening rings, open towards the viewer
    BRASS = (0xe8ae48, 0xd99a38)
    g.box(BRASS[1], .1, 1.52, -.64, .16, 1.06, .16, bevel=.04)
    axis = Vector((-.1, .55, .83)).normalized()
    right = Vector((0, 1, 0)).cross(axis).normalized()
    up = axis.cross(right)
    base = Vector((.1, 1.98, -.7))
    ring = [(0, .1), (.34, .14), (.66, .25), (.92, .45), (1.08, .74), (1.1, .9)]
    for k, ((s0, r0), (s1, r1)) in enumerate(zip(ring, ring[1:])):
        n = 14
        for i in range(n):
            a = i / n * math.tau
            out = right * math.cos(a) + up * math.sin(a)
            q0, q1 = base + axis * s0 + out * r0, base + axis * s1 + out * r1
            along = (q1 - q0).normalized()
            tangent = (up * math.cos(a) - right * math.sin(a)).normalized()
            R = Matrix((tangent, along, tangent.cross(along))).transposed()
            c = (CLAY if i % 2 else 0xcf8468) if k > 2 else BRASS[i % 2]
            g.box(BRASS[0] if k == 4 else c, *((q0 + q1) / 2), math.tau * (r0 + r1) / 2 / n * 1.2, (q1 - q0).length + .05, .07, rot=R, bevel=.02, jitter=.03)
    # tone arm, from the horn's foot to the record
    g.box(BRASS[0], .34, 1.36, -.3, .07, .07, .76, bevel=.02, rot=turn(-22))
    g.box(BRASS[1], .24, 1.27, .08, .13, .16, .16, bevel=.03)

    # a crate of records in painted sleeves
    c = At(p, -2.65, 0, 1.65, 22)
    c.box(0x8a5a3c, 0, .1, 0, 1.5, .1, 1.0, bevel=.03)
    for y in (.2, .46):
        for z in (-.5, .5):
            c.box(pick(*WOOD), 0, y, z, 1.56, .2, .08, bevel=.025)
        for s in (-.76, .76):
            c.box(pick(*WOOD), s, y, 0, .08, .2, 1.0, bevel=.025)
    for i, (back, ink) in enumerate(((PETROL, BLUSH), (0xf0d9a8, MAROON), (CLAY, PAPER), (PAPER, PETROL))):
        d = At(c.part, *(c.o + c.R @ Vector((-.06 + i * .04, .72, -.33 + i * .2))), 22)
        R = turn(-9, 'X')
        d.box(back, 0, 0, 0, 1.14, 1.14, .07, bevel=.015, rot=R)
    front = lambda x, y, z: turn(-9, 'X') @ Vector((x, y, z))
    for r, col, z in ((.36, BLUSH, .05), (.25, PAPER, .065), (.15, PETROL, .08)):  # the front one: rings
        d.drum(col, *front(0, .1, z), r, .04, n=24, rot=turn(-9, 'X') @ FLAT, bevel=.01, jitter=0)
    # one more leaning on the crate, its record half out
    w = At(p, -1.55, 0, 2.0, 30)
    R = turn(-20, 'X')
    lean = lambda x, y, z: R @ Vector((x, y, z)) + Vector((0, .5, 0))
    w.drum(INK, *lean(.36, .02, -.01), .46, .04, n=28, rot=R @ FLAT, bevel=.01)
    w.drum(CLAY, *lean(.36, .02, .0), .15, .05, n=16, rot=R @ FLAT, bevel=.01)
    w.box(0xf3dfcf, *lean(0, 0, 0), 1.02, 1.02, .09, rot=R, bevel=.015, jitter=0)
    for k, (h, col) in enumerate(((.62, PETROL), (.44, CLAY), (.28, MAROON))):  # a small arch
        for s in (-1, 1):
            w.box(col, *lean(s * h / 2, -.1, .06), .08, .4, .04, rot=R, bevel=.012)
        for i in range(7):
            a = (i + .5) / 7 * math.pi
            w.box(col, *lean(math.cos(a) * h / 2, .1 + math.sin(a) * h / 2, .06), .08, h / 2 * math.pi / 7 + .03, .04, rot=R @ turn(math.degrees(a), 'Z'), bevel=.012)

    # the words, on a music stand, with the chosen line marked
    m = At(p, 2.75, 0, 2.95, 14)
    for a in (0, 120, 240):
        m.box(NAVY, .2 * math.sin(math.radians(a)), .07, .2 * math.cos(math.radians(a)), .07, .07, .46, bevel=.02, rot=turn(a))
    m.box(NAVY, 0, .6, 0, .07, 1.1, .07, bevel=.02)
    R = turn(-24, 'X')
    page = lambda x, y, z: R @ Vector((x, y, z)) + Vector((0, 1.32, 0))
    m.box(NAVY, *page(0, 0, -.05), 1.0, .84, .06, rot=R, bevel=.02)
    m.box(NAVY, *page(0, -.42, .04), 1.0, .07, .18, rot=R, bevel=.02)
    m.box(PAPER, *page(0, .05, 0), .8, .86, .04, rot=R, bevel=.012, jitter=0)
    for i, l in enumerate((.5, .6, .42, .58, .5)):
        if i == 2:
            m.box(LIMEC, *page(-.02, .33 - i * .15, .022), .66, .12, .02, rot=R, bevel=.005)
        m.box(MAROON if i == 2 else 0xb9a59b, *page(-.31 + l / 2, .33 - i * .15, .034), l, .045, .02, rot=R, bevel=.005)

    tree(p, 2.75, -2.85, 1.0, leaves=(0x24596b, 0x2f7083, 0x418a99, 0x62a7b0))
    tree(p, -3.35, -.55, .55, leaves=(0x24596b, 0x2f7083, 0x418a99, 0x62a7b0))
    path(p, ((.35, 3.15, .75), (1.05, 3.6, .45), (.2, 2.3, .5)), colors=(0xf0dccf, 0xe6cdbf, 0xf6e7dc))

    r = Part()  # the record, always turning
    r.drum(INK, 0, 0, 0, .56, .05, n=32, bevel=.012)
    r.drum(0x3a3658, 0, .012, 0, .47, .04, n=32, bevel=.008)
    r.drum(INK, 0, .016, 0, .4, .04, n=32, bevel=.008)
    r.drum(CLAY, 0, .024, 0, .19, .04, n=20, bevel=.008)
    r.box(PAPER, .09, .046, 0, .1, .012, .16, bevel=.003)
    r.drum(AMBER, 0, .06, 0, .03, .06, n=8, bevel=.01)
    for s in (0, 180):  # light catching the grooves
        q = At(r, deg=s + 35)
        q.box(0x8a84ad, 0, .038, .33, .05, .012, .24, bevel=.003)
    out = {'record': r}
    for i, c in enumerate((CLAY, PETROL, AMBER)):  # notes leaving the horn, each a colour of paint
        n = Part()
        for x in ((-.2, .2) if i % 2 else (0,)):
            n.box(c, x - .07, -.25, 0, .27, .2, .16, bevel=.05, rot=turn(18, 'Z'))
            n.box(c, x + .03, .05, 0, .07, .62, .09, bevel=.02)
        if i % 2:
            n.box(c, .03, .36, 0, .47, .13, .1, bevel=.03)
        else:
            n.box(c, .13, .27, 0, .25, .12, .09, bevel=.03, rot=turn(-35, 'Z'))
        out[f'note{i}'] = n
    b = Part()  # the brush, tip at the origin, finishing the last band
    R = Matrix.Rotation(math.radians(-62), 3, 'Z') @ Matrix.Rotation(math.radians(18), 3, 'X')
    for color, y, w, h in ((PETROL, .1, .13, .22), (0x397a8c, .24, .19, .2), (0xe9e2dc, .43, .2, .22), (MAROON, .78, .12, .52), (MAROON, 1.22, .09, .42), (AMBER, 1.46, .1, .1)):
        b.box(color, *(R @ Vector((0, y, 0))), w, h, w, rot=R, bevel=.03)
    out['brush'] = b
    return p, out


# ---------------------------------------------------------------- Doze: a house whose windows are the apps, and most of them sleep
def pane(h, x, y, state, w=1.12, t=1.26):
    """A window on the front of h, centred on x, y. Its blind, if that moves, is a piece of its own."""
    raw = state == 'boards'
    trim = 0xd9c9a4 if state == 'shut' else CREAM
    box = lambda c, a, b, z, *size, **k: h.box(c, x + a, y + b, z, *size, **k)
    if state in ('shut', 'boards'):
        box(0x2a4a63 if raw else 0x86a99c, 0, 0, .05, w, t, .08, bevel=.01, jitter=0)
    else:
        box(0xffc869, 0, 0, .05, w, t, .08, mat=WINDOW, bevel=.01, jitter=0)
    if state == 'shut':
        for i in range(9):
            box(0x9dbcae, 0, t / 2 - .07 - i * t / 9, .1, w, t / 9 * .84, .05, bevel=.012, rot=turn(14, 'X'), jitter=.02)
    dark = 0x6b3f1c
    if state == 'plant':
        box(dark, .22, -t / 2 + .16, .11, .3, .3, .05, bevel=.02)
        for a, b, r in ((-.02, .44, 0), (.14, .42, -32), (.3, .42, 32), (.06, .56, -12), (.24, .58, 14)):
            box(0x3f6b3c, a + .1, -t / 2 + b, .12, .1, .36, .05, bevel=.02, rot=turn(-r, 'Z'))
        for i in range(3):
            box(0xe9dcb4, 0, t / 2 - .07 - i * .13, .13, w, .11, .05, bevel=.012, rot=turn(14, 'X'))
    if state == 'home':  # somebody is using this one
        box(dark, -.14, -.36, .11, .56, .5, .05, bevel=.06)
        box(dark, -.14, .06, .11, .36, .38, .06, bevel=.07)
        box(dark, -.3, .2, .11, .2, .2, .05, bevel=.06)
        box(dark, .22, -.3, .115, .2, .18, .05, bevel=.02)
    for s in (-1, 1):
        box(trim, s * (w / 2 + .06), 0, .13, .13, t + .1, .24, bevel=.025)
    box(trim, 0, t / 2 + .1, .15, w + .4, .17, .32, bevel=.035)
    box(trim, 0, -t / 2 - .08, .2, w + .44, .15, .44, bevel=.035)
    for a in (-.42, .42):
        box(trim, a, -t / 2 - .2, .12, .13, .14, .2, bevel=.025)
    box(trim, 0, 0, .2, .07, t, .05, bevel=.012)
    box(trim, 0, 0, .2, w, .07, .05, bevel=.012)
    if raw:
        for a, c in ((24, 0xb07a4c), (-21, 0xc08a58)):
            box(c, 0, .02, .3 + (a < 0) * .07, w + .5, .25, .08, bevel=.02, rot=turn(a, 'Z'))
            for s in (-1, 1):
                q = turn(a, 'Z') @ Vector((s * (w / 2 + .12), 0, 0))
                box(INK, q.x, .02 + q.y, .35 + (a < 0) * .07, .07, .07, .03, bevel=.01)


def house():
    p = Part()
    loam = [(0x8d6a5c, 0x815f53, 0x997567), (0x6f5560, 0x644c58, 0x7b606b), (0x57496a, 0x4d405f, 0x625475), (0x443a5e, 0x3b3253, 0x4d4369)]
    LAVENDER = (0xa98be0, 0x9476d4, 0xbda4ec)
    terrain(p, seed=47, avoid=near((-1.6, -.9, 2.1), (1.2, -.9, 2.1), (2.2, -.6, 1.6), (.2, 1.6, 1.1), (.3, 2.9, 1.1), (-2.5, 2.3, 1.5), (3.4, 2.5, .8)),
            grass=(0xb5c07a, 0xaab66f, 0xc0ca88, 0xa2af68), tuft=(0x8fa257, 0xd2da9d), flowers=(0xffffff, 0xffd35c, *LAVENDER), rocks=loam, cover=130)

    q = At(p, -.15, 0, -1.25, 0, .86)
    X, Z, W, D, H = 0, 0, 5.9, 2.6, 3.95
    TEALS = (0x2c6b64, 0x28635d, 0x30736b)
    q.box(0x8b859a, X, .12, Z, W + .2, .26, D + .2, bevel=.05)
    rows = 15
    h = (H - .25) / rows
    for i in range(rows):  # boards, each leaning a little over the one below
        q.box(TEALS[i % 3], X, .25 + (i + .5) * h, Z, W, h * 1.04, D, bevel=.03, jitter=.03)
        q.box(0x1f504b, X, .25 + (i + 1) * h, Z + D / 2 + .005, W, .03, .03, bevel=.008, jitter=0)
    for s in (-1, 1):
        q.box(CREAM, X + s * (W / 2 - .03), H / 2 + .12, Z + D / 2 - .03, .2, H - .25, .2, bevel=.03)
    q.box(CREAM, X + W / 2 - .03, H / 2 + .12, Z - D / 2 + .1, .2, H - .25, .2, bevel=.03)

    f = At(q, X, 0, Z + D / 2)  # the front
    pane(f, -1.82, 2.95, 'plant')
    pane(f, 0, 2.95, 'blind')
    pane(f, 1.82, 2.95, 'blind')
    pane(f, -1.82, 1.18, 'boards')
    pane(f, 1.82, 1.18, 'home')
    side = At(q, X + W / 2, 0, Z, 90)
    pane(side, 0, 2.95, 'shut')
    pane(side, 0, 1.18, 'shut')
    # the door, with a light over it
    f.box(CREAM, 0, .98, .06, 1.2, 1.8, .16, bevel=.03)
    f.box(0xe08a4a, 0, .95, .13, .92, 1.62, .1, bevel=.03)
    for y in (.62, 1.28):
        for a in (-.2, .2):
            f.box(0xc87438, a, y, .185, .28, .48, .04, bevel=.015)
    f.box(AMBER, .34, .92, .22, .09, .09, .08, bevel=.02)
    f.box(CREAM, 0, 1.98, .2, 1.5, .16, .5, bevel=.04)
    f.box(NAVY, 0, 1.84, .3, .2, .08, .2, bevel=.02)
    f.box(0xffd873, 0, 1.74, .3, .15, .14, .15, mat=BULB, bevel=.04)
    for i, (w, d) in enumerate(((1.7, .85), (1.35, .5))):
        f.box(STONE[i], 0, .09 + i * .13, d / 2 + .05, w, .16, d, bevel=.04)

    # the server's memory runs along the cornice: what the system uses, what apps use, what is free
    q.box(CREAM, X, H + .17, Z + .03, W + .34, .44, D + .34, bevel=.05, jitter=0)
    n = 15
    for i in range(n):
        c = 0x3f736c if i < 4 else 0xf0a526 if i < 7 else 0xcfc09a
        f.box(c, (i - (n - 1) / 2) * .36, H + .17, .2, .27, .2, .06, bevel=.02, jitter=.02)

    # roof: rows of round shingles up to the ridge, and a gable at each end
    y0, run, rise = H + .47, D / 2 + .22, 1.4
    slope = math.atan2(rise, run)
    tilt = turn(math.degrees(slope), 'X')
    length = math.hypot(run, rise)
    SLATES = (0x46617a, 0x3f5970, 0x4e6b85, 0x3a5269)
    for i in range(6):
        t = (i + .5) / 6
        q.box(0x33485e, X, y0 + rise * t - .05, Z + run * (1 - t), W + .5, .1, length / 6 + .06, bevel=.02, rot=tilt)
        m = 16
        for k in range(m + 1):
            x = X + (k - m / 2 + (i % 2) * .5) * (W + .44) / m
            if abs(x - X) > (W + .5) / 2:
                continue
            at = Vector((x, y0 + rise * t + .03, Z + run * (1 - t) + .02))
            q.box(pick(*SLATES), *at, .365, .07, length / 6 + .03, bevel=.025, rot=tilt)
            low = at + tilt @ Vector((0, .012, length / 12 + .03))
            q.box(pick(*SLATES), *low, .24, .07, .14, bevel=.03, rot=tilt)
    top = y0 + rise
    q.box(0x2e4256, X, top + .04, Z, W + .56, .2, .34, bevel=.05)
    for i in range(6):  # gable on the right, which is in view
        t = (i + .5) / 6
        q.box(TEALS[i % 3], X + W / 2 - .2, y0 + rise * t - .1, Z, .4, rise / 6 + .01, max(.2, 2 * (run - .02) * (1 - t) - .12), bevel=.02, jitter=.03)
    g = At(q, X + W / 2 + .01, 0, Z, 90)
    g.drum(CREAM, 0, y0 + .52, .02, .34, .08, n=20, rot=FLAT, bevel=.02)
    g.drum(0xffc869, 0, y0 + .52, .05, .24, .08, n=20, rot=FLAT, bevel=.02, mat=WINDOW)
    g.box(CREAM, 0, y0 + .52, .1, .05, .5, .04, bevel=.01)
    g.box(CREAM, 0, y0 + .52, .1, .5, .05, .04, bevel=.01)

    # chimney
    cx, cz = X + 1.75, Z + .25
    for r in range(6):
        for a in (-1, 0, 1):
            off = .1 if r % 2 else 0
            q.box(pick(0xb5553f, 0xa84b38, 0xc2634a), cx + a * .26 + off - .05, top - .62 + r * .24, cz, .25, .22, .66, bevel=.025)
    q.box(0x8f3f30, cx, top + .84, cz, 1.0, .16, .86, bevel=.04)
    q.box(INK, cx, top + .93, cz, .5, .06, .4, bevel=.02)

    # the cat sleeps on the ridge
    c = At(q, X - 1.15, top + .13, Z + .02, 0, 1.25)
    FUR, STRIPE, PALE = 0xe79a4b, 0xc9742e, 0xf9dfb4
    c.box(FUR, -.05, .22, 0, 1.0, .42, .58, bevel=.17, cell=.2, jitter=0)
    c.box(FUR, -.14, .4, -.01, .72, .24, .48, bevel=.12, cell=.2, jitter=0)
    for a in (-.36, -.16, .04):
        c.box(STRIPE, a, .505, -.01, .08, .05, .36, bevel=.02)
        c.box(STRIPE, a, .33, .275, .08, .2, .05, bevel=.02)
    c.box(FUR, .5, .25, .16, .54, .44, .46, bevel=.13, cell=.2, jitter=0)
    c.box(PALE, .5, .13, .385, .26, .15, .07, bevel=.035, jitter=0)
    c.box(0xd9705c, .5, .2, .415, .07, .05, .04, bevel=.012)
    c.box(STRIPE, .5, .44, .3, .06, .07, .14, bevel=.02)
    for s in (-1, 1):
        c.box(FUR, .5 + s * .17, .5, .14, .16, .2, .11, bevel=.045, rot=turn(s * -14, 'Z'))
        c.box(0xe08a72, .5 + s * .17, .49, .19, .08, .11, .04, bevel=.02, rot=turn(s * -14, 'Z'))
        c.box(INK, .5 + s * .14, .27, .392, .13, .035, .02, bevel=.008, jitter=0)  # closed eyes
    c.box(FUR, -.5, .06, .26, .16, .16, .3, bevel=.05)  # its tail hangs over the edge
    c.box(FUR, -.5, -.2, .46, .15, .5, .14, bevel=.05, rot=turn(-38, 'X'))
    c.box(STRIPE, -.5, -.44, .66, .15, .18, .14, bevel=.05, rot=turn(-38, 'X'))

    # new versions wait beside the house
    container(p, -2.55, .05, 2.15, 0x5f9bd6, 0x3f78b0, w=1.6, d=.8, h=.74, deg=16)
    container(p, -2.42, .83, 2.1, LIMEC, 0x94b93c, w=1.6, d=.8, h=.74, deg=7)
    # a bell on a post: one visit wakes an app
    b = At(p, 3.45, 0, 2.55, -14)
    b.box(STONE[1], 0, .08, 0, .5, .16, .5, bevel=.04)
    b.box(BARK, 0, .95, 0, .15, 1.8, .15, bevel=.03)
    b.box(BARK, -.3, 1.78, 0, .78, .13, .14, bevel=.03)
    b.box(BARK, -.17, 1.56, 0, .09, .4, .09, bevel=.02, rot=turn(-45, 'Z'))
    b.drum(0xe8ae48, -.52, 1.52, 0, .1, .18, n=12, bevel=.03)
    b.drum(0xf0bd5c, -.52, 1.36, 0, .17, .2, n=16, bevel=.03)
    b.drum(0xe8ae48, -.52, 1.23, 0, .24, .08, n=16, bevel=.02)
    b.box(0xfbf6ec, -.52, .98, 0, .035, .46, .035, bevel=.01)
    b.box(LIMEC, -.52, .7, 0, .17, .17, .17, mat=LIME, bevel=.05)

    for x, z in ((-3.45, .75), (-3.1, .95), (-3.5, 1.25), (3.35, .35), (3.5, .8), (3.15, .75), (1.55, 3.4), (1.95, 3.5), (1.9, 3.1), (-1.05, 3.45), (-1.4, 3.3), (-1.7, 3.5), (3.5, -.9), (3.2, -.4), (1.15, .62), (1.5, .6), (1.85, .62), (-3.6, 3.1), (-3.3, 3.4)):  # lavender, for sleep
        for _ in range(4):
            a, d, k = rng.uniform(-.14, .14), rng.uniform(-.14, .14), rng.uniform(.34, .52)
            R = turn(rng.uniform(-12, 12), 'Z')
            p.box(0x7c9460, x + a, k / 2, z + d, .045, k, .045, bevel=.01, rot=R)
            for j in range(3):
                p.box(pick(*LAVENDER), x + a, k + j * .09, z + d, .12 - j * .02, .1, .12 - j * .02, bevel=.025)
    night = (0x3d5a86, 0x496a98, 0x587cab, 0x6d92bd)
    tree(p, 3.35, -2.3, 1.05, leaves=night)
    tree(p, -3.55, -1.2, .6, leaves=night)
    path(p, ((.1, 1.45, .6), (.35, 2.1, .75), (.15, 2.75, .6), (.5, 3.35, .8)), colors=(0xe4dac2, 0xd8cdb3, 0xeee5d0))

    out = {}
    for i in (0, 1):  # two blinds, hung from the top; the page lowers them while nobody visits
        d = Part()
        t, rows = 1.26, 10
        for j in range(rows):
            d.box(0xe9dcb4, 0, -(j + .5) * t / rows, 0, 1.12, t / rows * .9, .05, bevel=.012, rot=turn(12, 'X'), jitter=.02)
        d.box(0xc9a05c, 0, -t + .03, .01, 1.12, .07, .07, bevel=.02)
        out[f'blind{i}'] = d
    for i, c in enumerate((0xfbf6ec, 0xd9ccff, 0xb9a2f0)):  # what the cat has to say
        d = Part()
        pixels(d, ['####', '  # ', ' #  ', '####'], {'#': c}, 0, 0, 0, .16, .15)
        out[f'zzz{i}'] = d
    return p, out


# ---------------------------------------------------------------- SentinelDB: a guarded tower of storage
def database():
    p = Part()
    slate = [(0x8b86a5, 0x7f7a9a, 0x9691b0), (0x77728f, 0x6c6885, 0x827d9b), (0x65617e, 0x5b5774, 0x6f6b89), (0x504c6b, 0x5a5676, 0x474362)]
    terrain(p, seed=31, avoid=near((-.6, -.8, 2.4), (2.4, .4, 1.6), (0, 2.8, 1), (2.6, -2, 1)), grass=(0x5fae8b, 0x55a381, 0x6bb997, 0x4f9b7a), tuft=(0x3f8a69, 0x86d4b0), flowers=(0xffffff, 0xc8f060, 0x9fd8ff), rocks=slate)
    X, Z = -.7, -.9
    p.drum(0x8f8a9f, X, .12, Z, 2.35, .26, n=36)
    p.drum(0xa8a3b6, X, .3, Z, 2.12, .14, n=36)
    for i in range(4):
        y = .82 + i * .98
        p.drum((0x5d588c, 0x6b66a0)[i % 2], X, y, Z, 1.8, .84, n=40, bevel=.09)
        if i < 3:
            p.drum(LIMEC, X, y + .49, Z, 1.72, .16, n=40, mat=LIME, bevel=.02)
        for a in range(-1, 5):  # drive bays round the front
            t = math.radians(18 + a * 23)
            R = turn(math.degrees(t))
            x, z = X + 1.79 * math.sin(t), Z + 1.79 * math.cos(t)
            if i in (1, 2) and a in (0, 1):
                continue  # the shield hangs here
            p.box(0x39365c, x, y, z, .52, .46, .12, bevel=.03, rot=R)
            for j in range(3):
                p.box(0x7a75a8, x + .06 * math.sin(t), y + .13 - j * .13, z + .06 * math.cos(t), .36, .05, .05, bevel=.01, rot=R)
            on = rng.random() < .75
            q = .19
            p.box(LIMEC if on else AMBER, x + .07 * math.sin(t) + q * math.cos(t), y - .13, z + .07 * math.cos(t) - q * math.sin(t), .07, .07, .05, bevel=.01, mat=LIME if on else BULB, rot=R)
    # crown: battlements and a beacon
    p.drum(0x7d78b0, X, 4.28, Z, 1.86, .18, n=40)
    for i in range(12):
        t = i * math.tau / 12
        p.box(pick(0x8b86bd, 0x7d78b0), X + 1.62 * math.sin(t), 4.55, Z + 1.62 * math.cos(t), .5, .4, .32, bevel=.05, rot=turn(math.degrees(t)))
    p.drum(0x4a4672, X, 4.5, Z, .55, .3, n=20)
    p.box(LIMEC, X, 4.95, Z, .5, .62, .5, mat=LIME, bevel=.1, rot=turn(45))
    p.box(0x4a4672, X, 5.33, Z, .62, .12, .62, bevel=.04, rot=turn(45))
    # the sentinel's shield
    s = At(p, X + 1.93 * math.sin(math.radians(29)), 2.35, Z + 1.93 * math.cos(math.radians(29)), 29)
    pixels(s, ['ggggggg', 'gllllng', 'glwwwng', 'glwwwng', 'gllwlng', 'gllwlng', ' gllng ', '  gng  ', '   g   '], {'g': 0xffcf5c, 'l': 0x4d86d8, 'n': 0x3a6cb8, 'w': 0xffffff}, 0, 0, .05, .2, .12)
    # write-ahead log: blocks queue on a belt, then settle into sorted levels
    b = At(p, 2.35, 0, 1.15, 0)
    b.box(NAVY, 0, .3, .3, 2.5, .14, .62, bevel=.04)
    for i in range(9):
        b.box(0x6a6690, -1.12 + i * .28, .39, .3, .17, .06, .54, bevel=.015)
    for x in (-1.05, 1.05):
        for z in (.08, .52):
            b.box(NAVY, x, .13, z, .12, .28, .12)
    for i, c in enumerate((CORAL, AMBER, 0x7fd6ff)):
        b.box(c, -.85 + i * .72, .62, .3, .38, .38, .38, bevel=.05)
    for lv, (n, c) in enumerate(((4, (0x6fa8dc, 0x5f9bd6)), (3, (0xd59bf0, 0xc488e4)), (2, (0xf7d774, 0xf0c95a)), (1, (0xc8f060, 0xb8e24c)))):
        for i in range(n):
            for k in range(2 if lv < 2 else 1):
                p.box(pick(*c), 2.45 + (i - (n - 1) / 2) * .5, .24 + lv * .44, -1.15 - k * .5 - (0 if lv < 2 else .25), .47, .41, .47, bevel=.05)
    # wall with a gate, and two torches
    for x in range(-7, 8):
        xx = x * .5
        if abs(xx - .1) < .9:
            continue
        for r in range(2):
            p.box(pick(0x9a94a8, 0x8b859a, 0xaaa4b6), xx, .2 + r * .34, 3.15, .49, .33, .42, bevel=.045)
        if x % 2:
            p.box(pick(0x9a94a8, 0x8b859a), xx, .85, 3.15, .36, .3, .4, bevel=.045)
    for x in (-.95, 1.05):
        for r in range(4):
            p.box(pick(0x9a94a8, 0x8b859a, 0xaaa4b6), x, .2 + r * .34, 3.15, .54, .33, .54, bevel=.05)
        p.box(NAVY, x, 1.5, 3.15, .3, .16, .3)
        p.box(0xffb547, x, 1.72, 3.15, .24, .3, .24, mat=BULB, bevel=.07)
        p.box(0xffd873, x, 1.94, 3.15, .13, .16, .13, mat=BULB, bevel=.04)
    pine(p, 3.1, -3.0, .8)
    pine(p, -3.25, 1.7, .68)
    pine(p, -3.3, -2.9, .6)
    path(p, ((.1, 2.6, .8), (.05, 1.8, .6), (-.1, 1.25, .5), (.1, 3.45, .55)))
    return p, {}


# ---------------------------------------------------------------- SplitShare: friends settling a shared bill
def table():
    p = Part()
    terrain(p, seed=43, avoid=near((0, 0, 2.7), (2.7, 2.7, .7), (-2.8, 2.6, .8)), grass=(0xa8c95a, 0x9dbf50, 0xb4d368, 0x94b74a), tuft=(0x7fa53c, 0xcbe584), flowers=(0xff9fb8, 0xffffff, 0xff7d9c, 0xffd35c), cover=130)
    # picnic blanket
    for i in range(12):
        for j in range(12):
            c = (0xffffff, 0xf4a7a0, 0xf4a7a0, 0xe2705c)[(i % 2) + (j % 2) if i % 2 != j % 2 or not i % 2 else 3]
            p.box(c, -2.2 + (i + .5) * .3667, .035, -2.2 + (j + .5) * .3667, .3667, .07, .3667, bevel=.006, jitter=.02)
    p.drum(0x8a5a3c, 0, .12, 0, .6, .2, n=20)
    p.drum(BARK, 0, .5, 0, .22, .7, n=14)
    p.drum(0xba8556, 0, .9, 0, 1.42, .16, n=36)
    p.drum(0xc9955f, 0, .99, 0, 1.3, .04, n=36, bevel=.01)
    # a pizza cut into fair shares, one slice already taken
    p.drum(0xe8e2ee, -.25, 1.03, -.15, .66, .05, n=28, bevel=.015)
    for i in range(8):
        if i == 1:
            continue
        a = (i + .5) * math.tau / 8
        for r, w in ((.16, .1), (.29, .2), (.42, .3)):
            p.box(0xffcf5c, -.25 + r * math.sin(a), 1.09, -.15 + r * math.cos(a), w, .06, .125, bevel=.01, rot=turn(math.degrees(a)))
        p.box(0xc98444, -.25 + .53 * math.sin(a), 1.1, -.15 + .53 * math.cos(a), .4, .1, .11, bevel=.03, rot=turn(math.degrees(a)))
        p.box(0xd2483c, -.25 + .36 * math.sin(a), 1.13, -.15 + .36 * math.cos(a), .11, .03, .11, bevel=.01, rot=turn(math.degrees(a)))
    # coins and the bill
    for x, z, n in ((.72, .1, 6), (.98, -.28, 3), (.6, -.5, 4), (.42, .62, 2)):
        for i in range(n):
            p.drum(0xffc94d if i % 2 else 0xffb930, x + rng.uniform(-.015, .015), 1.05 + i * .075, z + rng.uniform(-.015, .015), .17, .07, n=16, bevel=.015)
    p.box(0xffffff, -.35, 1.03, .85, .42, .02, .62, bevel=.004, rot=turn(12))
    for i in range(4):
        p.box(0x9aa5c8, -.4 + i * .02, 1.045, .66 + i * .11, .26 - (i % 2) * .08, .012, .035, bevel=.002, rot=turn(12))
    p.box(0x4fae5b, -.27, 1.045, 1.07, .28, .012, .06, bevel=.002, rot=turn(12))
    for x, z, c in ((.1, -1.0, CORAL), (-1.02, .3, BLUE), (1.12, .35, 0x7ed67e), (.05, 1.12, LILAC)):
        p.box(c, x, 1.1, z, .15, .2, .15, bevel=.03)
        p.box(0xffffff, x + .02, 1.27, z, .025, .16, .025, bevel=.005)
    for x, z, deg, shirt, hair, skin in ((-2.0, 0, 90, BLUE, 0x4a2c1d, 0xe0a878), (2.0, 0, -90, CORAL, INK, 0x8a5a40), (0, -2.0, 0, 0x9a6fd0, 0xd98a3a, 0xf0c8a0), (0, 2.0, 180, 0x4fae5b, 0x2a2438, 0xc68a62)):
        a = At(p, x, 0, z, deg)
        a.drum(0x8a5a3c, 0, .2, -.05, .36, .36, n=16)
        a.drum(0xba8556, 0, .4, -.05, .4, .08, n=16)
        person(a, shirt, hair, skin, sitting=True)
    # basket
    k = At(p, -2.75, 0, 2.55, 25)
    k.box(0xc08a4e, 0, .28, 0, .9, .5, .6, bevel=.06)
    for i in range(4):
        k.box(0xa8743c, -.33 + i * .22, .28, .3, .08, .46, .05, bevel=.015)
    k.box(0xf4a7a0, 0, .56, 0, .8, .1, .5, bevel=.03)
    k.box(0xd9a066, .15, .68, 0, .7, .17, .18, bevel=.06, rot=turn(20))
    for y, w in ((.75, .08), (.95, .08)):
        for s in (-.4, .4):
            k.box(0xa8743c, s, y, 0, .08, .24, .1)
    k.box(0xa8743c, 0, 1.08, 0, .88, .08, .1)
    # lights strung between two posts
    for x, z in ((-3.3, -1.0), (3.35, -1.4)):
        p.box(BARK, x, 1.45, z, .14, 2.9, .14)
        p.box(0xe9d9bc, x, 2.93, z, .24, .1, .24)
    bulbs(p, (-3.3, 2.75, -1.0), (3.35, 2.75, -1.4), n=9, sag=.55)
    tree(p, -2.75, -2.75, .95, blossom=True)
    tree(p, 2.9, -2.95, .75, leaves=(0xd9638f, 0xec82a8, 0xf7a8c4, 0xffc9da))
    for _ in range(30):
        p.box(pick(0xffbfd4, 0xf7a8c4), rng.uniform(-3.6, -1), .09 if rng.random() < .4 else .02, rng.uniform(-3.4, -1.4), .1, .02, .1, bevel=.004, rot=turn(rng.uniform(0, 90)))
    path(p, ((2.8, 2.7, .75), (3.3, 2.1, .45), (2.2, 3.2, .5)))
    return p, {}


# ---------------------------------------------------------------- smaller things: a market stall
def stall():
    p = Part()
    sand = [(0xd9a868, 0xcf9c5c, 0xe2b475), (0xc08a50, 0xb67f47, 0xc9955c), (0xa06f47, 0x95653f, 0xaa7a51), (0x7d5746, 0x71503f, 0x886150)]
    terrain(p, seed=57, avoid=near((-.2, -.3, 2.9), (0, 2.8, 1), (3, 1.9, 1)), grass=(0xecd08a, 0xe5c77d, 0xf2d998, 0xdfbf72), tuft=(0x7fae58, 0xa4c86c), flowers=(0xff8d5c, 0xffffff, 0xff7d9c), rocks=sand, cover=60)
    X, Z = -.2, -.35
    planks(p, X, Z, 5.4, 3.2, size=.38)
    for x in (-2.55, 2.15):
        for z, h in ((-1.6, 3.3), (.95, 2.75)):
            p.box(BARK, x, h / 2, z, .2, h, .2)
    # awning: scalloped stripes sloping to the front
    for i in range(10):
        c = CORAL if i % 2 else 0xfff6e2
        x = -2.65 + (i + .5) * .51
        for r in range(6):
            p.box(c, x, 3.42 - r * .125, -1.7 + r * .56, .51, .13, .6, bevel=.03, jitter=.02)
        p.box(c, x, 2.58, 1.42, .49, .34, .1, bevel=.05, jitter=.02)
        p.box(c, x, 2.38, 1.42, .3, .14, .09, bevel=.04, jitter=.02)
    # counter
    p.box(0x9a683f, X, .55, .55, 4.9, 1.0, .9, bevel=.04)
    for i in range(13):
        p.box(pick(*WOOD), -2.5 + i * .383, .55, 1.03, .36, .92, .08, bevel=.02)
    p.box(0xc9955f, X, 1.1, .6, 5.2, .13, 1.15, bevel=.04)
    p.box(0xfff6e2, X, .62, 1.1, 1.9, .5, .06, bevel=.03)
    pixels(p, ['x x x x x', ' x x x x ', 'x x x x x'], {'x': CORAL}, X, .62, 1.15, .14, .03)
    # what's on offer: a crawler, a tiny database, a face reader and a short link
    s = At(p, -2.0, 1.17, .62, 20)
    s.drum(0x4a4672, 0, .26, 0, .3, .36, n=16)
    s.box(0x5d588c, 0, .3, .3, .3, .26, .24, bevel=.06)
    for a in (-.07, .07):
        s.box(LIMEC, a, .34, .43, .07, .08, .03, mat=LIME, bevel=.01)
    for a in (-1, 1):
        for z in (-.18, 0, .18):
            s.box(0x4a4672, a * .36, .32, z * 1.4, .28, .06, .06, bevel=.015, rot=turn(a * 25, 'Z'))
            s.box(0x4a4672, a * .5, .14, z * 1.6, .06, .3, .06, bevel=.015)
    for i in range(3):
        p.drum((0x6fa8dc, 0x8bbbe6)[i % 2], -.85, 1.31 + i * .26, .62, .32, .22, n=20)
        p.drum(0xfff6e2, -.85, 1.44 + i * .26, .62, .29, .05, n=20, bevel=.01)
    f = At(p, .35, 1.17, .62, 8)
    f.box(0xffd23f, 0, .42, 0, .8, .76, .34, bevel=.12)
    for a in (-.18, .18):
        f.box(INK, a, .52, .18, .1, .18, .04, bevel=.03)
    for a, y in ((-.22, .3), (-.12, .23), (0, .2), (.12, .23), (.22, .3)):
        f.box(INK, a, y, .18, .11, .07, .04, bevel=.015)
    f.box(0x8a5a3c, 0, .03, 0, .5, .08, .4)
    l = At(p, 1.55, 1.52, .66, 12)
    for sx, c in ((-.24, LILAC), (.24, 0x9a6fd0)):
        for dx, dy, w, h in ((0, .2, .56, .13), (0, -.2, .56, .13), (-.24, 0, .13, .4), (.24, 0, .13, .4)):
            l.box(c, sx + dx, dy, .06 if sx > 0 else -.02, w, h, .15, bevel=.045)
    p.box(0x8a5a3c, 1.55, 1.22, .66, .7, .1, .36)
    # price tags
    for x in (-2.0, -.85, .35, 1.55):
        p.box(0xffffff, x, 1.1, 1.2, .34, .16, .03, bevel=.01)
        p.box(LIMEC, x, 1.1, 1.22, .2, .05, .02, bevel=.005)
    # shelves behind, full of parts
    p.box(0x8a5a3c, X, 1.7, -1.55, 4.5, .1, .5)
    for i in range(9):
        c = pick(CORAL, BLUE, AMBER, LILAC, 0x7ed67e, TEAL)
        h = rng.uniform(.3, .6)
        p.box(c, -2.15 + i * .49, 1.76 + h / 2, -1.55, .36, h, .34, bevel=.05)
    bulbs(p, (-2.5, 2.42, 1.0), (2.1, 2.42, 1.0), n=6, sag=.1)
    # crates, barrel, sacks, palm-like trees
    for x, y, z, sz, c in ((3.0, .3, .3, .6, 0xba8556), (3.05, .82, .25, .44, 0xc9955f), (3.0, .26, 1.05, .52, 0xb07a4c)):
        p.box(c, x, y, z, sz, sz, sz, bevel=.03)
        for k in (-.38, .38):
            p.box(0x8a5a3c, x + k * sz, y, z + sz / 2, .07, sz, .05, bevel=.01)
    for i in range(6):
        p.box(pick(0xff8d3c, 0xffa552), 2.86 + (i % 3) * .15, .56, .94 + (i // 3) * .2, .15, .15, .15, bevel=.05)
    p.box(0xd9bd8a, -3.2, .26, .9, .5, .5, .45, bevel=.14)
    p.box(0xcfb27c, -3.25, .22, 1.45, .46, .42, .42, bevel=.13)
    for x, z, s, lean in ((-3.0, -2.9, 1.0, 1), (3.0, -2.75, .85, -1)):
        px = x
        for i in range(8):
            px = x + lean * .012 * i * i
            p.box(pick(0xa8764a, 0x9a683f), px, (.18 + i * .36) * s, z, .26 * s, .38 * s, .26 * s, bevel=.04, rot=turn(i * 12))
        top = 2.95 * s
        for a in range(7):
            t = a * math.tau / 7
            for j in range(5):
                d = .22 + j * .25
                p.box(pick(0x4f9f58, 0x5fb05e, 0x73c068), px + d * s * math.sin(t), top + (.12 + .1 * j - .075 * j * j) * s, z + d * s * math.cos(t), (.34 - j * .04) * s, .09 * s, .3 * s, bevel=.02, rot=turn(math.degrees(t)) @ turn(-10 + j * 16, 'X'))
        for a in range(3):
            p.box(0x7a4f35, px + .14 * math.sin(a * 2.1), top - .06, z + .14 * math.cos(a * 2.1), .17 * s, .17 * s, .17 * s, bevel=.05)
    path(p, ((0, 2.75, .8), (.5, 3.4, .5), (-.6, 2.1, .5)), colors=(0xc9b08a, 0xbca27a, 0xd6bf9b))
    return p, {}


# ---------------------------------------------------------------- skills: containers, stacked and shipped
def container(p, x, y, z, color, dark, w=1.9, d=.94, h=.86, deg=0):
    c = At(p, x, y, z, deg)
    c.box(color, 0, h / 2, 0, w - .06, h - .06, d - .06, bevel=.02, jitter=.02)
    for s in (0, h):
        for b in (-1, 1):
            c.box(dark, 0, s + (.05 if not s else -.05), b * (d / 2 - .04), w, .1, .1, bevel=.02)
            c.box(dark, b * (w / 2 - .04), s + (.05 if not s else -.05), 0, .1, .1, d, bevel=.02)
    for a in (-1, 1):
        for b in (-1, 1):
            c.box(dark, a * (w / 2 - .04), h / 2, b * (d / 2 - .04), .1, h, .1, bevel=.02)
    n = round((w - .2) / .17)
    for i in range(n):
        c.box(color, -(w - .24) / 2 + i * (w - .24) / (n - 1), h / 2, d / 2 - .02, .09, h - .22, .06, bevel=.02, jitter=.03)
    for b in (-.2, .2):
        c.box(color, w / 2 - .01, h / 2, b, .05, h - .22, .36, bevel=.02)
        c.box(0xe8e2ee, w / 2 + .03, h / 2, b * .35, .04, h - .26, .04, bevel=.01)


def crates():
    p = Part()
    dock = [(0x9a94a8, 0x8f899d, 0xa59fb2), (0x827c92, 0x777187, 0x8d879c), (0x6b6780, 0x605c76, 0x767189), (0x524e6c, 0x5c5876, 0x484462)]
    terrain(p, seed=67, avoid=near((-.4, -.9, 3.2), (1.6, 2.8, .8), (1.5, .9, 1.4)), grass=(0x7dbb62, 0x72b058, 0x89c66d, 0x6aa750), rocks=dock, cover=60)
    for i in range(12):
        for j in range(8):
            p.box(pick(0xb5b0c0, 0xaaa5b6, 0xc0bbca), -3.1 + i * .5, .03, -2.9 + j * .5, .49, .1, .49, bevel=.02)
    for i in range(12):
        p.box(AMBER if i % 2 else INK, -3.1 + i * .5, .05, 1.02, .5, .1, .14, bevel=.02)
    C = {'blue': (0x4d8fd6, 0x3a72b0), 'coral': (0xe2705c, 0xb5503f), 'gold': (0xf2b93f, 0xc7922a), 'lilac': (0xa97fdc, 0x835cb4), 'lime': (0xb4dc4e, 0x8db334), 'teal': (0x46a69f, 0x32807b)}
    for x, y, z, c, deg in ((-2.2, 0, -2.2, 'blue', 0), (-.2, 0, -2.2, 'teal', 0), (-2.1, 1, -2.2, 'gold', 0), (-.3, 1, -2.2, 'coral', 0), (-1.3, 2, -2.2, 'lilac', 0),
                            (-2.3, 0, -1.1, 'coral', 0), (-.3, 0, -1.1, 'lime', 0), (-2.2, 1, -1.1, 'teal', 0), (-2.1, 0, .1, 'lilac', 5)):
        container(p, x, .09 + y * .88, z, *C[c], deg=deg)
    # labels on the fronts: braces, a disk, a cloud, a graph
    pixels(p, [' xx   xx ', ' x     x ', 'x       x', ' x     x ', ' xx   xx '], {'x': 0xffffff}, -2.08, .55, .6, .08, .03)
    # the crane
    A, D = 0xffb030, 0xd98a1c
    cx, cz = 2.5, -1.9
    p.box(0x6b6780, cx, .22, cz, 1.2, .4, 1.2, bevel=.06)
    for a in (-.3, .3):
        for b in (-.3, .3):
            p.box(A, cx + a, 2.5, cz + b, .12, 4.4, .12, bevel=.02)
    for i in range(8):
        y = .7 + i * .54
        for b in (-.3, .3):
            p.box(D, cx, y, cz + b, .6, .08, .07, bevel=.015)
            p.box(D, cx + b, y, cz, .07, .08, .6, bevel=.015)
        p.box(D, cx, y + .27, cz + .3, .75, .07, .06, bevel=.015, rot=turn(42 if i % 2 else -42, 'Z'))
        p.box(D, cx + .3, y + .27, cz, .06, .07, .75, bevel=.015, rot=turn(42 if i % 2 else -42, 'X'))
    p.box(0xfff6e2, cx, 4.85, cz + .1, .85, .7, .9, bevel=.07)
    p.box(0x7fd6ff, cx, 4.9, cz + .57, .65, .4, .04, mat=CYAN, bevel=.02)
    p.box(0x7fd6ff, cx + .44, 4.9, cz + .15, .04, .4, .55, mat=CYAN, bevel=.02)
    p.box(A, cx, 5.27, cz + .1, .95, .14, 1.0, bevel=.04)
    p.box(CORAL, cx, 5.45, cz, .16, .24, .16, mat=BULB, bevel=.04)
    # its arm reaches forward over the dock
    for s in (-.2, .2):
        p.box(A, cx + s, 5.05, cz + 2.0, .1, .1, 3.4, bevel=.02)
        p.box(A, cx + s, 5.05, cz - 1.0, .1, .1, 1.4, bevel=.02)
    p.box(A, cx, 5.35, cz + 1.9, .1, .1, 3.0, bevel=.02)
    for i in range(8):
        p.box(D, cx, 5.2, cz + .7 + i * .38, .06, .06, .46, bevel=.012, rot=turn(45 if i % 2 else -45, 'X'))
        p.box(D, cx, 5.05, cz + .7 + i * .38, .4, .07, .07, bevel=.012)
    p.box(0x6b6780, cx, 4.9, cz - 1.45, .7, .7, .5, bevel=.05)
    p.box(NAVY, cx, 4.95, cz + 2.75, .5, .16, .4, bevel=.03)
    # tools on the dock
    p.box(AMBER, .9, .35, .15, .5, .4, .8, bevel=.06)
    p.box(NAVY, .9, .75, -.05, .44, .5, .4, bevel=.04)
    p.box(AMBER, .9, 1.04, -.05, .5, .08, .48, bevel=.03)
    for s in (-.14, .14):
        p.box(0x8f899d, .9 + s, .16, .8, .1, .05, .6, bevel=.012)
    p.box(NAVY, .9, .6, .57, .36, .8, .06, bevel=.015)
    for x in (.68, 1.12):
        for z in (-.12, .42):
            p.box(INK, x, .16, z, .12, .24, .26, bevel=.05)
    for x, z in ((-.6, .55), (-.15, .75), (3.2, 1.0)):
        p.box(0xff7a3c, x, .1, z, .3, .06, .3, bevel=.015)
        p.box(0xff7a3c, x, .26, z, .19, .28, .19, bevel=.04)
        p.box(0xffffff, x, .29, z, .205, .08, .205, bevel=.02)
    tree(p, -3.0, 2.7, .72)
    tree(p, 3.3, 3.0, .45, blossom=True)
    path(p, ((1.6, 2.8, .8), (1.3, 1.9, .5), (2.2, 3.3, .5)))
    h = Part()  # the container on the hook
    container(h, 0, 0, 0, *C['blue'], deg=90)
    for a in (-.35, .35):
        for b in (-.75, .75):
            h.box(NAVY, a * .5, 1.08, b * .5, .035, .035, .98, bevel=.008, rot=turn(28 if b > 0 else -28, 'X'))
    h.box(AMBER, 0, 1.36, 0, .22, .2, .22, bevel=.05)
    h.box(NAVY, 0, 2.2, 0, .04, 1.55, .04, bevel=.008)
    pixels(At(h, .47, .43, 0, 90), ['  xx   ', ' xxxxx ', 'xxxxxxx'], {'x': 0xffffff}, 0, 0, .06, .13, .04)
    return p, {'load': h}


# ---------------------------------------------------------------- contact: a letterbox in the snow
def mailbox():
    p = Part()
    ice = [(0xb9a9b8, 0xae9dae, 0xc4b5c2), (0x9482a0, 0x8a7896, 0x9f8eaa), (0x766a90, 0x6c6086, 0x81759a), (0x5a527c, 0x645c86, 0x504872)]
    terrain(p, seed=79, avoid=near((0, 0, 1.7), (.6, 2.7, .8), (2.4, .9, 1), (-2.5, 1.7, 1)), grass=(0xf2f8ff, 0xe8f1fc, 0xfafdff, 0xdfeaf8), tuft=(0xcfe0f2, 0xffffff), flowers=(0xe2604f, 0xff7d6e, 0xd9483c), rocks=ice, cover=46, crystal=0x7fe3ff, glow=CYAN)
    # the letterbox: a rounded barrel on a post
    p.drum(0x978f9b, 0, .1, 0, .95, .22, n=24)
    p.drum(0xf6fbff, 0, .23, 0, .86, .08, n=24)
    p.box(BARK, 0, .95, 0, .42, 1.5, .42, bevel=.05)
    for s in (-1, 1):
        p.box(BARK, s * .38, 1.4, 0, .5, .14, .2, rot=turn(s * 45, 'Z'))
    R, Rd = 0xd9483c, 0xa8332b
    p.box(Rd, 0, 1.74, 0, 2.0, .14, 2.5, bevel=.04)
    p.box(R, 0, 2.15, 0, 1.8, .8, 2.3, bevel=.05, cell=.3)
    p.drum(R, 0, 2.52, 0, .9, 2.3, n=36, rot=FLAT, bevel=.06)
    for z in (-.75, 0, .75):
        p.drum(Rd, 0, 2.52, z, .93, .12, n=36, rot=FLAT, bevel=.02)
    p.drum(0xf0665a, 0, 2.52, 1.17, .8, .08, n=32, rot=FLAT, bevel=.02)
    p.box(0xf0665a, 0, 2.17, 1.17, 1.58, .66, .08, bevel=.02)
    p.box(INK, 0, 2.62, 1.22, 1.05, .16, .05, bevel=.03)
    p.box(0xffd873, 0, 2.84, 1.24, 1.15, .1, .16, bevel=.03)
    # an envelope badge
    p.box(0xffffff, 0, 2.15, 1.23, .8, .52, .05, bevel=.02)
    for s in (-1, 1):
        p.box(0xc3cbe2, s * .19, 2.26, 1.265, .46, .045, .02, bevel=.005, rot=turn(s * 32, 'Z'))
    p.box(R, 0, 2.13, 1.28, .13, .13, .03, bevel=.03)
    # flag up: there is always mail
    p.box(0xffc94d, .98, 2.75, .3, .1, 1.1, .14)
    p.box(0xffc94d, .98, 3.15, .55, .1, .4, .55, bevel=.03)
    # snow resting on the roof
    for i in range(7):
        for j in range(4):
            a = math.radians((j - 1.5) * 24)
            p.box(0xf8fcff, .97 * math.sin(a), 2.52 + .97 * math.cos(a), -1.0 + i * .33, .42, .16 + rng.uniform(0, .07), .34, bevel=.06, rot=turn(-math.degrees(a), 'Z'), jitter=.01)
    # snowman with a lime scarf
    s = At(p, -2.45, 0, 1.55, 28)
    for y, r in ((.42, .98), (1.1, .74), (1.65, .56)):
        s.box(0xf8fcff, 0, y, 0, r, r * .86, r, bevel=r * .2, cell=.2, jitter=.01)
    s.box(LIMEC, 0, 1.38, 0, .66, .15, .66, bevel=.04)
    s.box(LIMEC, .18, 1.12, .39, .16, .46, .07, bevel=.02)
    for a in (-.12, .12):
        s.box(INK, a, 1.74, .285, .08, .08, .03, bevel=.02)
    s.box(0xff8d3c, 0, 1.64, .42, .09, .09, .3, bevel=.025)
    for y in (.95, 1.14):
        s.box(INK, 0, y, .38, .08, .08, .03, bevel=.02)
    s.box(INK, 0, 1.93, 0, .72, .07, .72, bevel=.02)
    s.box(INK, 0, 2.14, 0, .46, .38, .46, bevel=.03)
    s.box(CORAL, 0, 2.02, 0, .49, .1, .49, bevel=.02)
    for a in (-1, 1):
        s.box(BARK, a * .55, 1.2, 0, .5, .06, .06, bevel=.015, rot=turn(a * 28, 'Z'))
    # bench and lamp
    b = At(p, 2.55, 0, .7, -28)
    for i in range(3):
        b.box(pick(*WOOD), 0, .46, -.2 + i * .19, 1.5, .08, .17, bevel=.02)
        if i < 2:
            b.box(pick(*WOOD), 0, .74 + i * .24, -.34, 1.5, .19, .07, bevel=.02)
    for a in (-.62, .62):
        b.box(NAVY, a, .22, 0, .09, .44, .52)
        b.box(NAVY, a, .72, -.31, .09, .62, .08)
    b.box(0xf8fcff, -.4, .53, -.02, .6, .09, .5, bevel=.03)
    b.box(0xf8fcff, .1, 1.12, -.34, 1.3, .09, .16, bevel=.03)
    lamp_post(p, 3.35, 1.75, 2.1)
    p.box(0xf8fcff, 3.35, 2.56, 1.75, .3, .08, .3, bevel=.03)
    pine(p, -2.75, -2.3, 1.12, snow=.7)
    pine(p, 2.75, -2.6, .95, snow=.7)
    pine(p, -3.4, -.4, .55, snow=.7)
    path(p, ((.5, 2.65, .8), (.2, 1.85, .55), (0, 1.3, .5), (.9, 3.4, .5)))
    parcels = At(p, 1.25, 0, .55, 18)
    parcels.box(0xc9955f, 0, .27, 0, .6, .5, .5)
    parcels.box(LIMEC, 0, .27, 0, .12, .52, .52, bevel=.01)
    parcels.box(0xba8556, .05, .64, 0, .4, .26, .36)
    parcels.box(CORAL, .05, .64, 0, .1, .28, .38, bevel=.01)
    out = {}
    for i, seal in enumerate((CORAL, LIMEC, BLUE)):  # letters with little wings
        l = Part()
        l.box(0xfffaf0, 0, 0, 0, .86, .58, .09, bevel=.025)
        for s in (-1, 1):
            l.box(0xd9cfe0, s * .2, .12, .055, .5, .04, .02, bevel=.005, rot=turn(s * 33, 'Z'))
            l.box(0xffffff, s * .56, .14, -.02, .3, .14, .05, bevel=.03, rot=turn(s * 24, 'Z'))
            l.box(0xf0eaff, s * .53, .02, -.02, .22, .12, .05, bevel=.03, rot=turn(s * 10, 'Z'))
        l.box(seal, 0, -.02, .07, .16, .16, .04, bevel=.04)
        out[f'letter{i}'] = l
    return p, out


SCENES = dict(house=house, computer=computer, camera=camera, huts=huts, easel=easel, database=database, table=table, stall=stall, crates=crates, mailbox=mailbox)

if __name__ == '__main__':
    name = sys.argv[sys.argv.index('--') + 1]
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    part, moving = SCENES[name]()
    objects = [part.build('island')] + [m.build(n, rays=32, reach=.7, fixed=n not in ('orbit', 'record')) for n, m in moving.items()]
    export(os.path.join(HERE, '..', 'models', name + '.glb'), objects, export_animations=False)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, name + '.blend'))
