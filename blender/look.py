"""Quick still of a saved .blend: blender -b file.blend -P blender/look.py -- out.png object x y z distance"""
import sys, bpy
from mathutils import Vector
out, name, x, y, z, dist = sys.argv[sys.argv.index('--') + 1:]
keep = name.split(',')
for o in bpy.data.objects:
    o.hide_render = o.name not in keep
sc = bpy.context.scene
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam'))
sc.collection.objects.link(cam); sc.camera = cam
t = Vector((float(x), -float(z), float(y)))
v = Vector((.55, -1, .5)).normalized()
cam.location = t + v * float(dist)
cam.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler()
cam.data.angle = .56
s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN'))
s.data.energy = 3; s.data.angle = .05; s.data.color = (1, .92, .8)
s.rotation_euler = Vector((8, 10, -16)).to_track_quat('-Z', 'Y').to_euler()
sc.collection.objects.link(s)
sc.world = sc.world or bpy.data.worlds.new('w')
sc.world.use_nodes = True
next(n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND').inputs[0].default_value = (.35, .5, .75, 1)
for m in bpy.data.materials:
    c = {'glow_window': (1, .6, .2, 1), 'glow_bulb': (1, .6, .2, 1), 'glow_lime': (.55, .9, .1, 1), 'glow_cyan': (.2, .7, 1, 1), 'glow_screen': (.5, .55, .65, 1)}.get(m.name)
    if c:
        b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = 1
sc.render.engine = 'CYCLES'; sc.cycles.samples = 16; sc.cycles.use_denoising = True
sc.view_settings.view_transform = 'Standard'
sc.render.resolution_x, sc.render.resolution_y = 800, 700
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
