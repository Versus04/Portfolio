"""Bevelled voxel blocks with soft shading baked into their colours.

Positions use the website's axes: x right, y up, z towards the viewer.
"""
import math, random
import bpy
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

SOLID, WINDOW, LIME, BULB, WATER, CYAN, SCREEN = range(7)
MATERIALS = ['solid', 'glow_window', 'glow_lime', 'glow_bulb', 'water', 'glow_cyan', 'glow_screen']
rng = random.Random(4)


def rgb(h):
    c = [((h >> s) & 255) / 255 for s in (16, 8, 0)]
    return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in c)


def to_blender(v):
    return Vector((v.x, -v.z, v.y))


class Part:
    def __init__(self):
        self.verts, self.faces, self.loops, self.mats, self.groups = [], [], [], [], []

    def _face(self, pts, normals, centres, color, mat, group):
        n = (pts[1] - pts[0]).cross(pts[2] - pts[0])
        if n.dot(sum(normals, Vector())) < 0:
            pts, normals, centres = pts[::-1], normals[::-1], centres[::-1]
        i = len(self.verts)
        self.verts += pts
        self.faces.append(tuple(range(i, i + len(pts))))
        self.mats.append(mat)
        self.groups.append(group)
        for p, m, c in zip(pts, normals, centres):
            d = c - p
            self.loops.append((p + d * min(1, .05 / max(d.length, 1e-6)), m, color))

    def box(self, color, x, y, z, w, h, d, bevel=.035, mat=SOLID, cell=.5, jitter=.05, rot=None, group=None):
        H = [w / 2, h / 2, d / 2]
        b = min(bevel, min(H) * .45)
        o, R = Vector((x, y, z)), rot or Matrix.Identity(3)
        k = 1 + rng.uniform(-jitter, jitter)
        col = tuple(min(1, c * k) for c in rgb(color))
        put = lambda p: o + R @ Vector(p)
        axis = lambda a, s: R @ Vector([s if i == a else 0 for i in range(3)])
        mid = lambda a, s: put([s * H[a] if i == a else 0 for i in range(3)])
        for a in range(3):
            u, v = (a + 1) % 3, (a + 2) % 3
            hu, hv = H[u] - b, H[v] - b
            nu, nv = max(1, round(2 * hu / cell)), max(1, round(2 * hv / cell))
            for s in (-1, 1):
                for i in range(nu):
                    for j in range(nv):
                        pts, cs = [], None
                        for di, dj in ((0, 0), (1, 0), (1, 1), (0, 1)):
                            p = [0, 0, 0]
                            p[a] = s * H[a]
                            p[u] = -hu + 2 * hu * (i + di) / nu
                            p[v] = -hv + 2 * hv * (j + dj) / nv
                            pts.append(put(p))
                        c = sum(pts, Vector()) / 4
                        self._face(pts, [axis(a, s)] * 4, [c] * 4, col, mat, group)
        for a, e in ((0, 1), (1, 2), (0, 2)):
            c = 3 - a - e
            for sa in (-1, 1):
                for se in (-1, 1):
                    pts, ns, cs = [], [], []
                    for first, sc in ((1, -1), (1, 1), (0, 1), (0, -1)):
                        p = [0, 0, 0]
                        p[a] = sa * (H[a] - (0 if first else b))
                        p[e] = se * (H[e] - (b if first else 0))
                        p[c] = sc * (H[c] - b)
                        pts.append(put(p))
                        ns.append(axis(a, sa) if first else axis(e, se))
                        cs.append(mid(a, sa) if first else mid(e, se))
                    self._face(pts, ns, cs, col, mat, group)
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    S = (sx, sy, sz)
                    pts = [put([S[i] * (H[i] - (0 if i == a else b)) for i in range(3)]) for a in range(3)]
                    self._face(pts, [axis(a, S[a]) for a in range(3)], [mid(a, S[a]) for a in range(3)], col, mat, group)

    def drum(self, color, x, y, z, r, h, n=28, rot=None, bevel=.05, mat=SOLID, jitter=.03, group=None):
        """A round block standing on its flat side."""
        o, R = Vector((x, y, z)), rot or Matrix.Identity(3)
        k = 1 + rng.uniform(-jitter, jitter)
        col = tuple(min(1, c * k) for c in rgb(color))
        b, up = min(bevel, h * .4), R @ Vector((0, 1, 0))
        out = [R @ Vector((math.cos(i / n * math.tau), 0, math.sin(i / n * math.tau))) for i in range(n)]
        put = lambda i, rad, v: o + out[i % n] * rad + up * v
        rings = max(1, round(r / .5))
        rows = max(1, round(h / .5))
        for i in range(n):
            a, e = out[i], out[(i + 1) % n]
            for q in range(rows):
                y0, y1 = (-h / 2 + b + (h - 2 * b) * (q + d) / rows for d in (0, 1))
                pts = [put(i, r, y0), put(i + 1, r, y0), put(i + 1, r, y1), put(i, r, y1)]
                self._face(pts, [a, e, e, a], [sum(pts, Vector()) / 4] * 4, col, mat, group)
            for s in (-1, 1):
                pts = [put(i, r, s * (h / 2 - b)), put(i + 1, r, s * (h / 2 - b)), put(i + 1, r - b, s * h / 2), put(i, r - b, s * h / 2)]
                self._face(pts, [a, e, up * s, up * s], [put(i, r, 0), put(i + 1, r, 0), o + up * s * h / 2, o + up * s * h / 2], col, mat, group)
                for q in range(rings):
                    r0, r1 = (r - b) * q / rings, (r - b) * (q + 1) / rings
                    pts = [put(i, r1, s * h / 2), put(i + 1, r1, s * h / 2)] + ([put(i + 1, r0, s * h / 2), put(i, r0, s * h / 2)] if q else [o + up * s * h / 2])
                    self._face(pts, [up * s] * len(pts), [sum(pts, Vector()) / len(pts)] * len(pts), col, mat, group)

    def build(self, name, rays=40, reach=1.8, dark=(.30, .24, .42), extra=None, cull=True, fixed=True):
        """Bake how much open sky each corner sees, drop hidden faces, make the mesh.
        fixed: the site never turns this part, so faces pointing down or to the back can go too."""
        vs = list(self.verts)
        fs = [f for f, g in zip(self.faces, self.groups) if g != 'eyes']  # eyes blink, so they cast no baked shade
        if extra:
            n = len(vs)
            vs += extra.verts
            fs += [tuple(i + n for i in f) for f in extra.faces]
        tree = BVHTree.FromPolygons(vs, fs)
        dirs = []
        for i in range(rays):
            r, t = math.sqrt((i + .5) / rays), i * 2.399963
            dirs.append((r * math.cos(t), r * math.sin(t), math.sqrt(1 - r * r)))
        seen = {}

        def sky(p, n):
            key = (round(p.x, 3), round(p.y, 3), round(p.z, 3), round(n.x, 2), round(n.y, 2), round(n.z, 2))
            if key not in seen:
                t = n.orthogonal().normalized()
                q = n.cross(t)
                o, total = p + n * .012, 0
                for a, b, c in dirs:
                    dist = tree.ray_cast(o, t * a + q * b + n * c, reach)[3]
                    total += 1 if dist is None else (dist / reach) ** .8 * .8
                seen[key] = total / rays
            return seen[key]

        verts, faces, cols, norms, mats, groups, li = [], [], [], [], [], [], 0
        for f, mat, group in zip(self.faces, self.mats, self.groups):
            corners = self.loops[li:li + len(f)]
            li += len(f)
            facing = sum((n for _, n, _ in corners), Vector()).normalized()
            if fixed and (facing.y < -.6 or facing.z < -.6):
                continue
            # 'whole' pieces are flat pictures: no baked shade, and nothing cut away
            light = [1 if group == 'whole' else sky(p, n) for p, n, _ in corners]
            if cull and max(light) < .10:
                # every corner is covered; keep the face if any of its middle shows
                pts = [self.verts[v] for v in f]
                c = sum(pts, Vector()) / len(pts)
                if max(sky(q, facing) for q in [c, *(p.lerp(c, .5) for p in pts), *((pts[k - 1] + pts[k]) / 4 + c / 2 for k in range(len(pts)))]) < .10:
                    continue
            i = len(verts)
            verts += [to_blender(self.verts[v]) for v in f]
            faces.append(tuple(range(i, i + len(f))))
            mats.append(mat)
            groups.append(group)
            for (p, n, c), a in zip(corners, light):
                a = min(1, a * 1.12)
                norms.append(to_blender(n))
                cols += [*(c[k] * (dark[k] + (1 - dark[k]) * a) for k in range(3)), 1]
        me = bpy.data.meshes.new(name)
        me.from_pydata(verts, [], faces)
        used = sorted(set(mats))
        for m in used:
            me.materials.append(material(MATERIALS[m]))
        me.polygons.foreach_set('material_index', [used.index(m) for m in mats])
        me.polygons.foreach_set('use_smooth', [True] * len(faces))
        attr = me.color_attributes.new('Color', 'FLOAT_COLOR', 'CORNER')
        attr.data.foreach_set('color', cols)
        me.color_attributes.active_color = attr
        me.normals_split_custom_set(norms)
        me.update()
        ob = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(ob)
        for g in sorted({g for g in groups if g and g != 'whole'}):
            vg = ob.vertex_groups.new(name=g)
            vg.add([v for f, h in zip(faces, groups) if h == g for v in f], 1, 'REPLACE')
        print(name, len(faces), 'faces')
        return ob


class At:
    """Draw into a part from another spot, turned and scaled."""
    def __init__(self, part, x=0, y=0, z=0, deg=0, s=1):
        self.part, self.o, self.s = part, Vector((x, y, z)), s
        self.R = Matrix.Rotation(math.radians(deg), 3, 'Y')

    def _go(self, draw, color, x, y, z, dims, rot, k):
        at = self.o + self.R @ (Vector((x, y, z)) * self.s)
        k = {'bevel': .035, **k}
        k['bevel'] *= self.s
        draw(color, *at, *(d * self.s for d in dims), rot=self.R @ (rot or Matrix.Identity(3)), **k)

    def box(self, color, x, y, z, w, h, d, rot=None, **k):
        self._go(self.part.box, color, x, y, z, (w, h, d), rot, k)

    def drum(self, color, x, y, z, r, h, rot=None, **k):
        self._go(self.part.drum, color, x, y, z, (r, h), rot, k)


def material(name):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    bsdf.inputs['Roughness'].default_value = .85
    vc = m.node_tree.nodes.new('ShaderNodeVertexColor')
    vc.layer_name = 'Color'
    m.node_tree.links.new(vc.outputs['Color'], bsdf.inputs['Base Color'])
    return m


def export(path, objects, **kw):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objects:
        o.select_set(True)
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_yup=True,
                              export_vertex_color='MATERIAL', **kw)
