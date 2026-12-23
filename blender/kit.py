"""Ground, trees and other pieces the islands share."""
import math
from mathutils import Matrix
from voxels import *

pick = lambda *c: rng.choice(c)
GRASS = (0x8cc152, 0x7fb84b, 0x98cc5c, 0x86bd4f)
turn = lambda deg, axis='Y': Matrix.Rotation(math.radians(deg), 3, axis)


def noise(*k):
    v = math.sin(k[0] * 12.99 + k[1] * 78.23 + k[2] * 37.72) * 43758.5453
    return v - math.floor(v)


FLOWERS = (0xffffff, 0xffd35c, 0xff9fb8, 0xc9a7ff)
EARTH = [(0xa5714b, 0x99683f, 0xb07b55), (0x8f5f45, 0x9a6a4b, 0x84573f), (0x7b6470, 0x6f5a69, 0x866d78), (0x5f4f6b, 0x6a5876, 0x554662)]


def terrain(p, pond=False, seed=0, avoid=lambda x, z: False, grass=GRASS, tuft=(0x6fae45, 0xa4d666), flowers=FLOWERS, rocks=EARTH, cover=90, crystal=0xc8f060, glow=LIME):
    size = [1.0, .97, .9, .79, .66, .5, .36, .23, .13]
    power = [5, 5, 4.5, 4, 3.4, 3, 2.6, 2.3, 2]

    def solid(i, k, j):
        if not 0 <= k < len(size):
            return False
        x, z = (i + .5) * .5, (j + .5) * .5
        r = 4.1 * size[k] * (1 if k == 0 else 1 + .16 * (noise(i // 2 + seed, k, j // 2) - .5))
        return abs(x / r) ** power[k] + abs(z / r) ** power[k] < 1

    wet = lambda i, j: pond and 1.5 < (i + .5) * .5 and -1.75 < (j + .5) * .5 < -.0 and not (i == 3 and j == -4)
    for i in range(-8, 8):
        for j in range(-8, 8):
            if not solid(i, 0, j):
                continue
            x, z = (i + .5) * .5, (j + .5) * .5
            edge = [(a, b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if not solid(i + a, 0, j + b)]
            if wet(i, j):
                p.box(0xd9c08c, x, -.42, z, .5, .2, .5)
            else:
                p.box(pick(*grass), x, -.14, z, .5, .28, .5, bevel=.012, jitter=.035)
                p.box(pick(*rocks[0]), x, -.4, z, .5, .24, .5, bevel=.03)
                for a, b in edge:  # grass spilling over the rim
                    for s in (-.125, .125):
                        h = pick(.12, .25, .25, .4, .6)
                        p.box(pick(*grass), x + a * .27 + abs(b) * s, -.05 - h / 2, z + b * .27 + abs(a) * s,
                              .08 if a else .25, h, .08 if b else .25, bevel=.02)
    for k in range(1, len(size)):
        for i in range(-8, 8):
            for j in range(-8, 8):
                if not solid(i, k, j):
                    continue
                around = [solid(i + a, k + c, j + b) for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
                if all(around):
                    continue
                band = min(3, int((k - 1) * .55 + noise(i, k, j + seed) * .9))
                out = .06 * (noise(i, j, k) - .5)
                p.box(pick(*rocks[band]), (i + .5) * .5, -.27 - k * .5 + .01, (j + .5) * .5, .5 + out, .5, .5 + out, bevel=.045)
    # crystals under the island
    for x, y, z, s, t in ((2.75, -1.95, 2.35, .36, 25), (2.3, -2.1, 2.55, .24, -18), (-1.2, -2.75, 1.75, .32, 12), (-1.65, -2.5, 1.9, .2, -20), (.5, -3.7, .8, .28, -14), (-2.7, -1.6, 2.6, .24, 24)):
        R = turn(t, 'Z') @ turn(40)
        p.box(crystal, x, y, z, s, s * 2.4, s, bevel=.07, mat=glow, rot=R)
    # ground cover
    for n in range(cover):
        x, z = rng.uniform(-3.6, 3.6), rng.uniform(-3.6, 3.6)
        if abs(x) + abs(z) > 6.2 or avoid(x, z):
            continue
        if n % 3:
            for _ in range(3):
                h = rng.uniform(.1, .24)
                p.box(pick(*tuft), x + rng.uniform(-.1, .1), h / 2, z + rng.uniform(-.1, .1), .06, h, .06, bevel=.01, rot=turn(rng.uniform(-14, 14), 'Z'))
        else:
            p.box(0x5c9c42, x, .1, z, .05, .2, .05, bevel=.01)
            p.box(pick(*flowers), x, .24, z, .15, .1, .15, bevel=.03)
            p.box(0xffc23d, x, .3, z, .06, .05, .06, bevel=.01)


def tree(p, x, z, s=1, blossom=False, leaves=None):
    bark = (0x7a4f35, 0x855a3d)
    for i in range(5):
        p.box(pick(*bark), x + .03 * (i % 2) * s, (.18 + i * .36) * s, z, (.4 - i * .035) * s, .38 * s, (.4 - i * .035) * s, bevel=.04)
    for a, b in ((.24, 0), (-.24, .05), (0, .24)):
        p.box(bark[0], x + a * s, .1 * s, z + b * s, .24 * s, .2 * s, .2 * s)
    leaf = (0xf7a8c4, 0xffbfd4, 0xf08fb3, 0xffd3e0) if blossom else (0x4f9f58, 0x5fb05e, 0x73c068, 0x458f55)
    order = (2, 0, 1, 3) if blossom else (3, 0, 1, 2)
    if leaves:  # darkest first
        leaf, order = leaves, (0, 1, 2, 3)
    blobs = [(0, 2.35, 0, 1.0, .75), (.55, 1.95, .3, .68, .5), (-.6, 2.05, -.1, .66, .5), (.05, 2.9, -.05, .62, .5), (-.1, 1.9, .55, .55, .42)]
    c = .3
    cells = {(i, j, k) for i in range(-6, 7) for j in range(3, 13) for k in range(-6, 7)
             if any(((i * c - a) / r) ** 2 + ((j * c - b) / h) ** 2 + ((k * c - d) / r) ** 2 < 1 + .35 * (noise(i, j, k) - .5) for a, b, d, r, h in blobs)}
    for i, j, k in cells:
        if all((i + a, j + b, k + d) in cells for a, b, d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))):
            continue
        g = rng.uniform(.98, 1.22) * c * s
        tone = min(3, max(0, int((j - 5) * .5 + rng.random() * 2)))
        p.box(leaf[order[tone]], x + i * c * s, j * c * s, z + k * c * s, g, g, g, bevel=.05)


def pine(p, x, z, s=1, leaves=(0x3f7a5c, 0x4a8b68, 0x38705a), snow=0):
    p.box(0x6d4733, x, .3 * s, z, .3 * s, .6 * s, .3 * s)
    for i, w in enumerate((1.7, 1.42, 1.12, .82, .5)):
        y = (.7 + i * .5) * s
        n = max(1, round(w / .42))
        c = w / n
        for a in range(n):
            for b in range(n):
                if n > 2 and a in (0, n - 1) and b in (0, n - 1):
                    continue
                px, pz = (a + .5) * c - w / 2, (b + .5) * c - w / 2
                h = rng.uniform(.4, .5)
                p.box(pick(*leaves), x + px * s, y, z + pz * s, c * s * 1.04, h * s, c * s * 1.04, bevel=.04)
                if snow and rng.random() < snow:
                    p.box(0xf6fbff, x + px * s, y + h * s / 2 + .03, z + pz * s, c * s * .96, .1 * s, c * s * .96, bevel=.03)


def rock(p, x, z, s, colors=(0xa79fa6, 0x978f9b, 0xb5adb0)):
    p.box(pick(*colors), x, s * .28, z, s, s * .75, s * .9, bevel=.07, rot=turn(rng.uniform(0, 50)))


def lamp_post(p, x, z, h=2.0):
    p.box(0x3d3a55, x, .08, z, .34, .16, .34)
    p.box(0x3d3a55, x, h / 2, z, .11, h, .11)
    p.box(0x3d3a55, x, h, z, .34, .07, .34)
    p.box(0xffd873, x, h + .19, z, .24, .3, .24, mat=BULB)
    p.box(0x3d3a55, x, h + .38, z, .38, .09, .38)


def bulbs(p, a, b, n=5, sag=.35):
    """A string of lights between two points."""
    steps = n * 4 + 2
    for i in range(steps + 1):
        t = i / steps
        x, y, z = (a[k] + (b[k] - a[k]) * t for k in range(3))
        y -= sag * 4 * t * (1 - t)
        flat = abs(b[0] - a[0]) > abs(b[2] - a[2])
        length = math.dist(a, b) / steps + .02
        p.box(0x3d3a55, x, y, z, length if flat else .025, .025, .025 if flat else length, bevel=.004)
        if i % 4 == 3:
            p.box(0xffd873, x, y - .1, z, .11, .14, .11, mat=BULB, bevel=.03)


def planks(p, x, z, w, d, colors=(0xb07a4c, 0xa87146, 0xba8556), y=.04, size=.3):
    n = max(1, round(w / size))
    for i in range(n):
        p.box(pick(*colors), x - w / 2 + (i + .5) * w / n, y, z, w / n, .1, d + rng.uniform(-.06, .06), bevel=.02)


def pixels(p, rows, colors, x, y, z, size, depth=.06, **k):
    """A picture from rows of characters; a space is empty."""
    w, h = len(rows[0]), len(rows)
    for j, row in enumerate(rows):
        for i, ch in enumerate(row):
            if ch != ' ':
                c = colors[ch]
                mat = SOLID
                if isinstance(c, tuple):
                    c, mat = c
                p.box(c, x + (i - (w - 1) / 2) * size, y + ((h - 1) / 2 - j) * size, z, size, size, depth, bevel=.008, mat=mat, jitter=.02, **k)
