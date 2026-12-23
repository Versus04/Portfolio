"""Home island and a cloud -> models/cottage.glb
Run: blender -b --factory-startup -P blender/island.py"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy
from kit import *

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)

def busy(x, z):
    return (-2.6 < x < 1.3 and -2.6 < z < .8) or (x > 1.2 and -2 < z < .3) or (1.2 < x < 3.4 and .5 < z < 2.6) or (-.1 < x < 1.4 and 1.9 < z < 3.3)


def cottage(p):
    X, Z, W, D = -.7, -.9, 3.2, 2.6
    front, right = Z + D / 2, X + W / 2
    plaster, beam = 0xf6e7ca, 0x74482f
    # stone footing
    for i in range(8):
        for z in (front, Z - D / 2):
            p.box(pick(0xa79fa6, 0x978f9b, 0xb5adb0), X - W / 2 + .2 + i * .4, .14, z, .4, .3, .24, bevel=.05)
    for i in range(6):
        p.box(pick(0xa79fa6, 0x978f9b, 0xb5adb0), right, .14, Z - D / 2 + .25 + i * .43, .24, .3, .42, bevel=.05)
    p.box(plaster, X, 1.12, Z, W, 1.95, D, cell=.25, jitter=0)
    # timber frame
    for x in (X - W / 2, right):
        for z in (Z - D / 2, front):
            p.box(beam, x, 1.15, z, .2, 2.0, .2)
    for y in (.36, 2.06):
        p.box(beam, X, y, front + .02, W, .14, .14)
        p.box(beam, right + .02, y, Z, .14, .14, D)
    for x in (-.62,):
        p.box(beam, x, 1.2, front + .02, .13, 1.7, .12)
    for z in (Z - .75, Z + .75):
        p.box(beam, right + .02, 1.2, z, .12, 1.7, .13)
    # door
    dx = -1.35
    p.box(0x5a3626, dx, .92, front + .04, .92, 1.5, .14)
    for i in range(3):
        p.box(pick(0x3f8f8a, 0x3a857f), dx - .25 + i * .25, .88, front + .12, .24, 1.32, .08, bevel=.02)
    p.box(0xffd873, dx, 1.3, front + .17, .3, .22, .04, mat=WINDOW, bevel=.02)
    p.box(0xffc94d, dx + .27, .85, front + .19, .08, .08, .08)
    p.box(0xb5adb0, dx, .1, front + .32, 1.1, .2, .45, bevel=.05)
    # porch roof
    for r in range(2):
        for i in range(4):
            p.box(pick(0xe2705c, 0xd6614f, 0xea7f68), dx - .48 + i * .32, 1.86 - r * .13, front + .2 + r * .24, .32, .12, .32, bevel=.03)
    for s in (-.52, .52):
        p.box(beam, dx + s, 1.62, front + .2, .09, .3, .3, rot=turn(0))

    def window(cx, cy, cz, side):
        def b(col, a, y, out, w, h, d, **k):
            if side:
                p.box(col, cz + out, cy + y, cx + a, d, h, w, **k)
            else:
                p.box(col, cx + a, cy + y, cz + out, w, h, d, **k)
        b(0xffd873, 0, 0, .03, .78, .74, .06, mat=WINDOW, bevel=.01)
        for a in (-.42, 0, .42):
            b(0xfff6e2, a, 0, .07, .09 if a else .05, .84, .09, bevel=.02)
        for y in (-.4, 0, .4):
            b(0xfff6e2, 0, y, .07, .92, .09 if y else .05, .09, bevel=.02)
        for a in (-.64, .64):
            b(0x3f8f8a, a, 0, .07, .28, .86, .07, bevel=.02)
        b(0x8a5a3c, 0, -.56, .2, 1.0, .2, .28)
        for i in range(6):
            a = -.4 + i * .16
            b(0x5ca04a, a, -.42, .2 + rng.uniform(-.05, .05), .16, .14, .18, bevel=.03)
            b(pick(0xff7d9c, 0xffd35c, 0xffffff, 0xff9d5c), a, -.31, .2 + rng.uniform(-.06, .08), .12, .12, .12, bevel=.03)

    window(.12, 1.3, front, False)
    window(Z, 1.3, right, True)
    # tiled gable roof, ridge running left to right
    rows, half, step = 8, D / 2 + .38, .235
    dz = half / rows
    x0, tiles = X - W / 2 - .4, 11
    tw = (W + .8) / tiles
    for r in range(rows):
        y, off = 2.12 + r * step, half - (r + .5) * dz
        depth = 2 * min(D / 2 - .02, half - (r + 1) * dz)
        if depth > .1:
            p.box(plaster, X, y + .02, Z, W - .02, step + .02, depth, cell=.3, jitter=0, bevel=.005)
        for sgn in (1, -1):
            for t in range(tiles):
                trim = t in (0, tiles - 1)
                col = 0x9e4038 if trim else pick(0xdc6550, 0xcf5848, 0xe57560, 0xd35f4e, 0xc9503f)
                p.box(col, x0 + (t + .5) * tw, y + rng.uniform(-.015, .015) + (.03 if trim else 0), Z + sgn * off, tw, .2, dz + .16, bevel=.045)
    for t in range(tiles):
        p.box(0x9e4038, x0 + (t + .5) * tw, 2.12 + rows * step + .02, Z, tw, .2, .36, bevel=.05)
    # attic window on the gable
    p.box(0xfff6e2, right + .03, 2.95, Z, .1, .56, .56, bevel=.04)
    p.box(0xffd873, right + .07, 2.95, Z, .08, .4, .4, mat=WINDOW, bevel=.02)
    p.box(0xfff6e2, right + .1, 2.95, Z, .08, .4, .05, bevel=.01)
    p.box(0xfff6e2, right + .1, 2.95, Z, .08, .05, .4, bevel=.01)
    # chimney
    for r in range(9):
        for a, b in ((-.16, -.16), (.16, -.16), (-.16, .16), (.16, .16)):
            p.box(pick(0xa79fa6, 0x8f8794, 0xb5adb0, 0xa0909a), -1.75 + a, 2.7 + r * .2, -1.45 + b, .33, .21, .33, bevel=.04)
    p.box(0x7d7483, -1.75, 4.5, -1.45, .82, .16, .82, bevel=.05)
    # ivy up the corner by the side wall
    for n in range(46):
        y = rng.random() ** 1.3 * 1.9
        z = front - .05 - abs(rng.gauss(0, .16 + (1.9 - y) * .1))
        p.box(pick(0x4f9a4d, 0x62ad56, 0x3f8748), right + .09, .15 + y, z, .12, .17, .17, bevel=.03)
    # lantern beside the door
    p.box(0x3d3a55, -.62, 1.72, front + .2, .07, .07, .32)
    p.box(0x3d3a55, -.62, 1.62, front + .33, .22, .06, .22)
    p.box(0xffd873, -.62, 1.46, front + .33, .16, .25, .16, mat=BULB)
    p.box(0x3d3a55, -.62, 1.31, front + .33, .22, .05, .22)
    # barrel and logs
    p.box(0x9a683f, -2.75, .36, -.2, .56, .72, .56, bevel=.09)
    for y in (.16, .54):
        p.box(0x4a4661, -2.75, y, -.2, .6, .07, .6, bevel=.03)


def props(p):
    # stepping stones from the door to where the traveller stands
    for x, z, s in ((-1.3, 1.15, .62), (-1.0, 1.7, .5), (-.5, 2.1, .6), (.05, 2.5, .5), (.65, 2.65, .85), (1.05, 3.35, .5)):
        p.box(pick(0xc9c0c2, 0xb8aeb4, 0xd4cbc9), x, .03, z, s, .1, s * .85, bevel=.04, rot=turn(rng.uniform(-14, 14)))
    # desk with a computer
    X, Z = 2.3, 1.35
    for i in range(3):
        p.box(pick(0xb07a4c, 0xa87146, 0xba8556), X, .82, Z - .28 + i * .28, 1.7, .1, .28, bevel=.02)
    for a in (-.72, .72):
        for b in (-.3, .3):
            p.box(0x7a4f35, X + a, .4, Z + b, .12, .8, .12)
    p.box(0x8d5d3c, X + .5, .6, Z, .5, .34, .7)
    p.box(0xffc94d, X + .5, .6, Z + .37, .16, .05, .05)
    p.box(0x3d3a55, X - .1, .9, Z - .18, .5, .06, .3)
    p.box(0x3d3a55, X - .1, 1.05, Z - .22, .12, .3, .1)
    p.box(0x2b2843, X - .1, 1.55, Z - .2, 1.2, .82, .14, bevel=.04)
    p.box(0x1d2b2a, X - .1, 1.56, Z - .12, 1.06, .68, .03, bevel=.01)
    for i, (a, w) in enumerate(((0, .5), (.12, .62), (.12, .36), (.24, .5), (0, .28))):
        p.box(0xc8f060, X - .56 + a + w / 2, 1.8 - i * .12, Z - .1, w, .055, .02, mat=LIME, bevel=.005)
    p.box(0xe8e2d6, X - .1, .9, Z + .2, .66, .05, .22, bevel=.015)
    for r in range(2):
        for i in range(6):
            p.box(0xffffff, X - .35 + i * .1, .935, Z + .15 + r * .1, .075, .03, .075, bevel=.008)
    p.box(0xe2705c, X + .5, .97, Z + .12, .16, .2, .16, bevel=.03)
    p.box(0xe2705c, X + .61, .97, Z + .12, .07, .1, .04, bevel=.01)
    p.box(0x4a2c1d, X + .5, 1.065, Z + .12, .11, .02, .11, bevel=.004)
    for y, c in ((.9, 0x6fa8dc), (.98, 0xf7d774), (1.06, 0xd59bf0)):
        p.box(c, X + .62, y, Z - .22, .34, .07, .26, bevel=.015, rot=turn(rng.uniform(-8, 8)))
    p.box(0x3f8f8a, X - .1, .44, Z + .85, .5, .12, .5, bevel=.05)
    for a in (-.17, .17):
        for b in (-.17, .17):
            p.box(0x7a4f35, X - .1 + a, .2, Z + .85 + b, .08, .4, .08)
    # fence along the back and left
    for z in (-2.9, -2.1, -1.3, -.5, .3):
        p.box(0xe9d9bc, -3.65, .38, z, .13, .76, .13)
        p.box(0xe9d9bc, -3.65, .78, z, .18, .08, .18)
    for y in (.3, .56):
        p.box(0xdcc8a4, -3.65, y, -1.3, .07, .1, 3.3)
    # rocks round the pond
    for x, z, s in ((1.45, -1.75, .4), (1.4, -.35, .36), (2.0, .12, .42), (2.65, .1, .3), (3.3, .15, .44), (3.0, -1.95, .36), (3.75, -1.8, .4), (3.75, .1, .3), (1.45, -1.1, .28), (2.2, -2.0, .3)):
        p.box(pick(0xa79fa6, 0x978f9b, 0xb5adb0), x, s * .28, z, s, s * .75, s * .9, bevel=.07, rot=turn(rng.uniform(0, 50)))
    for x, z in ((2.1, -1.2), (2.9, -.6), (2.55, -1.45)):
        p.box(0x63b35e, x, -.115, z, .34, .04, .34, bevel=.02, rot=turn(rng.uniform(0, 50)))
    p.box(0xff9fc0, 2.1, -.05, -1.2, .14, .1, .14, bevel=.03)
    for x, z in ((1.75, -1.6), (1.65, -1.45), (1.85, -1.68)):
        h = rng.uniform(.6, .9)
        p.box(0x5c9c42, x, h / 2 - .2, z, .05, h, .05, bevel=.01)
        p.box(0x7a4f35, x, h - .15, z, .1, .24, .1, bevel=.03)
    # mushrooms
    for x, z, s in ((-3.1, 2.75, 1), (-2.8, 3.0, .7), (-3.35, 3.0, .6)):
        p.box(0xfff1dc, x, .12 * s, z, .14 * s, .24 * s, .14 * s, bevel=.03)
        p.box(0xe2604f, x, .3 * s, z, .36 * s, .18 * s, .36 * s, bevel=.05)
        p.box(0xffffff, x + .05 * s, .4 * s, z + .06 * s, .08 * s, .03, .08 * s, bevel=.008)
    # string of lights from the eaves to the blossom tree and the desk post
    p.box(0x7a4f35, 3.45, 1.15, 1.0, .13, 2.3, .13)
    a, b = (1.25, 2.25, .55), (3.45, 2.3, 1.0)
    for i in range(23):
        t = i / 22
        x, z = a[0] + (b[0] - a[0]) * t, a[2] + (b[2] - a[2]) * t
        y = a[1] + (b[1] - a[1]) * t - .5 * 4 * t * (1 - t) * .7
        p.box(0x3d3a55, x, y, z, .11, .025, .025, bevel=.004)
        if i % 4 == 3:
            p.box(0xffd873, x, y - .1, z, .11, .14, .11, mat=BULB, bevel=.03)


home = Part()
terrain(home, pond=True, avoid=busy)
cottage(home)
props(home)
tree(home, -2.85, 1.75, .82)
tree(home, 2.75, -2.75, 1.12, blossom=True)

water = Part()
water.box(0x6fd0e8, 2.76, -.2, -.88, 2.5, .1, 1.76, mat=WATER, cell=.4, jitter=0, bevel=.01)
water.box(0x8fe0f2, 4.06, -1.35, -.88, .14, 2.4, 1.2, mat=WATER, cell=.4, jitter=0, bevel=.03)

puff = Part()
for x, y, z, w, h, d in ((0, 0, 0, 3.4, .9, 1.7), (-.5, .55, 0, 1.7, .8, 1.35), (.75, .4, .1, 1.3, .7, 1.2), (-1.5, .1, .15, 1.2, .7, 1.2), (1.6, .05, -.1, 1.2, .6, 1.1), (.2, -.1, .6, 1.5, .6, .9)):
    puff.box(0xffffff, x, y, z, w, h, d, bevel=.13, jitter=.01)

objects = [home.build('home'), water.build('water', extra=home, cull=False), puff.build('cloud', dark=(.72, .68, .84), fixed=False)]
export(os.path.join(HERE, '..', 'models', 'cottage.glb'), objects, export_animations=False)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'cottage.blend'))
