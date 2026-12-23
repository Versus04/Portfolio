"""The little traveller, with idle, wave, fly and jump clips -> models/traveller.glb
Run: blender -b --factory-startup -P blender/traveller.py"""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy
from mathutils import Vector, Euler
from voxels import *

for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)

SKIN, HAIR, HOODIE, TRIM, JEANS, SHOE, INK = 0xc68a62, 0x2a2438, 0xc8f060, 0xa9d145, 0x39406e, 0xfbf6ec, 0x23213a
p = Part()
b = lambda bone, col, *a, **k: p.box(col, *a, group=bone, **{'jitter': 0, 'cell': .15, **k})

for side, x in (('L', .17), ('R', -.17)):
    leg = 'leg.' + side
    b(leg, JEANS, x, .36, 0, .27, .36, .3)
    b(leg, 0x4c5488, x, .2, 0, .29, .07, .32, bevel=.02)
    b(leg, SHOE, x, .1, .05, .29, .15, .42, bevel=.05)
    b(leg, 0xe2705c, x, .03, .05, .31, .06, .44, bevel=.02)
    arm, s = 'arm.' + side, 1 if x > 0 else -1
    b(arm, HOODIE, s * .46, .84, 0, .21, .46, .26, bevel=.05)
    b(arm, TRIM, s * .46, .62, 0, .23, .08, .28, bevel=.02)
    b(arm, SKIN, s * .46, .52, 0, .17, .15, .19, bevel=.05)
b('body', HOODIE, 0, .83, 0, .72, .62, .46, bevel=.07)
b('body', TRIM, 0, .55, 0, .74, .1, .48, bevel=.03)
b('body', TRIM, 0, .7, .24, .42, .2, .05, bevel=.03)          # pocket
b('body', TRIM, 0, 1.1, -.2, .6, .2, .24, bevel=.07)          # hood
for x in (-.09, .09):
    b('body', 0xffffff, x, .97, .24, .035, .17, .03, bevel=.008)
b('body', 0xe2705c, 0, .86, -.34, .52, .5, .24, bevel=.07)    # backpack
b('body', 0xf08a72, 0, .76, -.48, .36, .22, .08, bevel=.03)
for x in (-.24, .24):
    b('body', 0xb9503f, x, .92, .225, .09, .38, .04, bevel=.015)
b('head', SKIN, 0, 1.49, 0, .78, .66, .7, bevel=.09)
for s in (-1, 1):
    b('head', SKIN, s * .41, 1.45, 0, .1, .17, .17, bevel=.04)
    b('eyes', INK, s * .17, 1.47, .355, .11, .17, .03, bevel=.012)
    b('eyes', 0xffffff, s * .17 + .022, 1.515, .372, .04, .05, .015, bevel=.004)
    b('head', HAIR, s * .17, 1.63, .355, .16, .04, .03, bevel=.01)
    b('head', 0xe08a72, s * .275, 1.34, .352, .11, .06, .015, bevel=.004)
b('head', 0x7a3b33, 0, 1.29, .352, .17, .04, .015, bevel=.004)
for s in (-1, 1):
    b('head', 0x7a3b33, s * .1, 1.325, .352, .04, .05, .015, bevel=.004)
b('head', 0xb97b55, 0, 1.4, .36, .09, .06, .05, bevel=.015)
# hair: a cap with chunky, uneven locks
b('head', HAIR, 0, 1.83, -.03, .84, .16, .76, bevel=.05)
b('head', HAIR, 0, 1.58, -.36, .82, .5, .12, bevel=.05)
for s in (-1, 1):
    b('head', HAIR, s * .4, 1.68, -.14, .1, .26, .42, bevel=.03)
for i, (x, h) in enumerate(((-.32, .2), (-.16, .13), (.0, .17), (.16, .11), (.32, .19))):
    b('head', 0x342d46 if i % 2 else HAIR, x, 1.84 - h / 2, .36, .17, h, .1, bevel=.03)
for x, z, h in ((-.22, .12, .14), (.02, .16, .2), (.24, .06, .13), (-.1, -.16, .16), (.16, -.2, .12)):
    b('head', 0x342d46, x, 1.9 + h / 2, z, .27, h, .27, bevel=.05)
# headphones
b('head', INK, 0, 2.0, -.03, .5, .07, .13, bevel=.02)
for s in (-1, 1):
    b('head', INK, s * .47, 1.7, -.03, .07, .56, .13, bevel=.02)
    b('head', 0x4fb3ad, s * .49, 1.47, -.02, .13, .32, .32, bevel=.05)

mesh = p.build('traveller', rays=48, reach=.8, cull=False, fixed=False)

rig_data = bpy.data.armatures.new('rig')
rig = bpy.data.objects.new('traveller_rig', rig_data)
bpy.context.scene.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
bones = {'root': ((0, 0, 0), None), 'body': ((0, .5, 0), 'root'), 'head': ((0, 1.17, 0), 'body'), 'eyes': ((0, 1.47, .35), 'head'),
         'arm.L': ((.42, 1.04, 0), 'body'), 'arm.R': ((-.42, 1.04, 0), 'body'), 'leg.L': ((.17, .5, 0), 'root'), 'leg.R': ((-.17, .5, 0), 'root')}
for name, (pos, parent) in bones.items():
    e = rig_data.edit_bones.new(name)
    e.head = to_blender(Vector(pos))
    e.tail = e.head + Vector((0, 0, .2))   # straight up: bone x = right, y = up, z = towards the back in Blender
    e.roll = 0
    if parent:
        e.parent = rig_data.edit_bones[parent]
bpy.ops.object.mode_set(mode='POSE')
mesh.parent = rig
mesh.modifiers.new('rig', 'ARMATURE').object = rig

FPS = 30
bpy.context.scene.render.fps = FPS
rig.animation_data_create()


def clip(name, seconds, pose, step=2):
    """pose(t) with t from 0 to 1 -> {bone: dict(rot=(x, y, z) in degrees, loc=(x, y, z), scale=(x, y, z))}, website axes"""
    act = bpy.data.actions.new(name)
    rig.animation_data.action = act
    last = round(seconds * FPS)
    for f in sorted({*range(0, last, step), last}):
        now = pose(f / last)
        for pb in rig.pose.bones:
            k = now.get(pb.name, {})
            rest = pb.bone.matrix_local.to_3x3()
            x, y, z = (math.radians(a) for a in k.get('rot', (0, 0, 0)))
            pb.rotation_mode = 'QUATERNION'
            r = Euler((x, -z, y), 'XYZ').to_matrix()
            pb.rotation_quaternion = (rest.inverted() @ r @ rest).to_quaternion()
            pb.location = rest.inverted() @ to_blender(Vector(k.get('loc', (0, 0, 0))))
            sc = k.get('scale', (1, 1, 1))
            pb.scale = sc
            for path in ('rotation_quaternion', 'location', 'scale'):
                pb.keyframe_insert(path, frame=f)
    rig.animation_data.action = None
    track = rig.animation_data.nla_tracks.new()
    track.name = name
    track.strips.new(name, 0, act)


wave = lambda t, n=1, off=0: math.sin((t * n + off) * 2 * math.pi)
ease = lambda t: t * t * (3 - 2 * t)
hold = lambda t, a=.15: ease(min(1, t / a, (1 - t) / a))
blink = lambda t, *at: .1 if any(abs(t - a) < .018 for a in at) else 1


def idle(t):
    br = wave(t, 2)
    return {'body': dict(loc=(0, .012 * br, 0), scale=(1, 1 + .012 * br, 1)),
            'head': dict(rot=(2 * wave(t, 2, -.1), 14 * wave(t), 4 * wave(t, 1, .2))),
            'eyes': dict(scale=(1, blink(t, .2, .62, .68), 1)),
            'arm.L': dict(rot=(4 * wave(t, 1), 0, 7 + 2 * br)), 'arm.R': dict(rot=(-4 * wave(t, 1), 0, -7 - 2 * br))}


def hello(t):
    h = hold(t)
    return {'body': dict(rot=(0, 0, 4 * h), loc=(0, .02 * abs(wave(t, 2)) * h, 0)), 'head': dict(rot=(0, 0, 8 * h)),
            'eyes': dict(scale=(1, blink(t, .5), 1)),
            'arm.L': dict(rot=(0, 0, 7 + h * (140 + 20 * wave(t, 4)))), 'arm.R': dict(rot=(0, 0, -7))}


def fly(t):
    f = wave(t, 2)
    return {'root': dict(rot=(16, 0, 0)), 'head': dict(rot=(-12, 0, 3 * wave(t))),
            'arm.L': dict(rot=(20, 0, 78 + 14 * f)), 'arm.R': dict(rot=(20, 0, -78 - 14 * f)),
            'leg.L': dict(rot=(28 + 16 * f, 0, 0)), 'leg.R': dict(rot=(28 - 16 * f, 0, 0))}


def jump(t):
    h = hold(t, .3)
    sq = .16 * (max(0, 1 - t / .12) if t < .12 else max(0, 1 - (1 - t) / .12) if t > .88 else 0)
    return {'root': dict(scale=(1 + sq, 1 - sq, 1 + sq)), 'eyes': dict(scale=(1.1, 1 + .15 * h, 1)),
            'arm.L': dict(rot=(0, 0, 7 + 150 * h)), 'arm.R': dict(rot=(0, 0, -7 - 150 * h)),
            'leg.L': dict(rot=(-34 * h, 0, 8 * h)), 'leg.R': dict(rot=(-34 * h, 0, -8 * h))}


for args in (('idle', 5, idle), ('wave', 2.4, hello), ('fly', 1.2, fly), ('jump', .7, jump, 1)):
    clip(*args)
bpy.ops.object.mode_set(mode='OBJECT')
export(os.path.join(HERE, '..', 'models', 'traveller.glb'), [rig, mesh], export_animations=True, export_animation_mode='NLA_TRACKS')
for t in rig.animation_data.nla_tracks:
    t.mute = t.name != 'wave'
bpy.context.scene.frame_set(36)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'traveller.blend'))
