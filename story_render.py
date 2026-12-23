"""blender -b --python story_render.py -- [--stills] : renders the episode frames from timing.json."""
import bpy, bmesh, json, math, random, sys, os
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "timing.json")))
FPS = 12
rnd = random.Random(7)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = "BLENDER_EEVEE"
S.render.resolution_x, S.render.resolution_y = 576, 1024
S.render.use_persistent_data = True
S.render.image_settings.file_format = "JPEG"
S.render.image_settings.quality = 88
S.view_settings.view_transform = "Standard"
if hasattr(S.eevee, "taa_render_samples"):
    S.eevee.taa_render_samples = 6

def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1]

MATS = {}
def mat(h):
    if h not in MATS:
        m = bpy.data.materials.new(h)
        m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = srgb(h)
        b.inputs["Roughness"].default_value = 0.75
        MATS[h] = m
    return MATS[h]

def obj(name, mesh, color, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, mesh)
    if color:
        mesh.materials.append(mat(color))
    S.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    return o

def box(size, color, loc=(0, 0, 0), parent=None, bevel=0.04):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    if bevel:
        bmesh.ops.bevel(bm, geom=bm.edges, offset=min(bevel, min(size) * 0.45), segments=3, affect="EDGES", profile=0.7)
    me = bpy.data.meshes.new("b")
    bm.to_mesh(me); bm.free()
    return obj("box", me, color, parent, loc)

def cone(r1, r2, depth, seg, color, loc=(0, 0, 0), parent=None, rot=0):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=depth)
    me = bpy.data.meshes.new("c")
    bm.to_mesh(me); bm.free()
    o = obj("cone", me, color, parent, loc)
    o.rotation_euler.z = rot
    return o

def ball(r, color, loc=(0, 0, 0), parent=None, sq=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r)
    bmesh.ops.scale(bm, vec=sq, verts=bm.verts)
    for f in bm.faces:
        f.smooth = True
    me = bpy.data.meshes.new("s")
    bm.to_mesh(me); bm.free()
    return obj("ball", me, color, parent, loc)

def empty(loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new("root", None)
    S.collection.objects.link(o)
    o.parent = parent
    o.location = loc
    return o

# ---------- people and chickens ----------
class Person:
    def __init__(self, shirt, pants, hair, skin="FFD2A6", style="short", h=1.0):
        self.root = empty()
        self.h = h
        r = self.root
        self.legs = []
        for x in (-0.23, 0.23):
            hip = empty((x, 0, 0.92), r)
            box((0.4, 0.42, 0.9), pants, (0, 0, -0.46), hip)
            box((0.42, 0.52, 0.2), "33333A", (0, -0.04, -0.84), hip)
            self.legs.append(hip)
        self.body = empty((0, 0, 0.92), r)
        box((0.9, 0.5, 0.98), shirt, (0, 0, 0.5), self.body, 0.08)
        self.arms = []
        for x in (-0.62, 0.62):
            sh = empty((x, 0, 0.9), self.body)
            box((0.3, 0.36, 0.62), shirt, (0, 0, -0.25), sh, 0.08)
            box((0.28, 0.33, 0.34), skin, (0, 0, -0.72), sh, 0.08)
            self.arms.append(sh)
        self.head = empty((0, 0, 1.38), self.body)
        hd = self.head
        box((0.74, 0.68, 0.7), skin, (0, 0, 0), hd, 0.2)
        box((0.8, 0.74, 0.24), hair, (0, 0.02, 0.33), hd, 0.1)
        box((0.8, 0.22, 0.6), hair, (0, 0.29, 0.06), hd, 0.1)
        if style == "long":
            for x in (-0.41, 0.41):
                box((0.14, 0.5, 0.86), hair, (x, 0.08, -0.12), hd, 0.06)
            box((0.82, 0.2, 0.9), hair, (0, 0.34, -0.14), hd, 0.08)
        if style == "cap":
            box((0.66, 0.4, 0.08), hair, (0, -0.44, 0.3), hd)
        if style == "bun":
            ball(0.22, hair, (0, 0.2, 0.58), hd)
        self.eyes = [ball(0.06, "1B1B22", (x, -0.345, 0.02), hd, (1, 0.5, 1.35)) for x in (-0.16, 0.16)]
        self.brows = [box((0.19, 0.03, 0.045), "2A1B12", (x, -0.355, 0.17), hd, 0) for x in (-0.16, 0.16)]
        m = self.mouth = {}
        m["smile"] = empty(parent=hd)
        for i in range(-3, 4):
            box((0.052, 0.03, 0.05), "7A2430", (i * 0.045, -0.35, -0.19 + 0.0065 * i * i), m["smile"], 0)
        m["frown"] = empty(parent=hd)
        for i in range(-3, 4):
            box((0.052, 0.03, 0.05), "7A2430", (i * 0.045, -0.35, -0.14 - 0.0065 * i * i), m["frown"], 0)
        m["flat"] = empty(parent=hd)
        box((0.24, 0.03, 0.045), "7A2430", (0, -0.35, -0.17), m["flat"], 0)
        m["open"] = empty(parent=hd)
        ball(0.11, "5A1520", (0, -0.32, -0.19), m["open"], (1, 0.5, 1.1))

    def set(self, pos, t, face="smile", rot=0, talk=False, arm=(0, 0), walk=0.0, look=0.0, brow=0.0):
        self.root.location = pos
        self.root.rotation_euler = (0, 0, rot)
        self.root.scale = (self.h,) * 3
        swing = math.sin(t * 9) * 0.6 * walk
        self.legs[0].rotation_euler.x, self.legs[1].rotation_euler.x = swing, -swing
        for i, sh in enumerate(self.arms):
            side = -1 if i == 0 else 1
            sh.rotation_euler = (swing * (1 if i else -1), -side * arm[i], 0)
        self.body.location.z = 0.92 + 0.012 * math.sin(t * 5)
        self.head.rotation_euler = (0.04 * math.sin(t * 3), 0.05 * math.sin(t * 2.3), look)
        if talk:
            face = "open" if int(t * 9) % 2 else "flat"
        for k, o in self.mouth.items():
            show(o, k == face)
        big = 1.55 if face == "open" and not talk else 1.0
        for e in self.eyes:
            e.scale = (big,) * 3
        for i, b in enumerate(self.brows):
            b.rotation_euler.y = (1 if i == 0 else -1) * brow

class Chicken:
    def __init__(self):
        r = self.root = empty()
        box((0.52, 0.66, 0.46), "FFF8EC", (0, 0, 0.45), r, 0.18)
        box((0.34, 0.2, 0.34), "FFF8EC", (0, 0.36, 0.6), r, 0.08)
        for x in (-0.29, 0.29):
            box((0.1, 0.42, 0.26), "EFE4D2", (x, 0.04, 0.45), r, 0.05)
        h = self.head = empty((0, -0.3, 0.78), r)
        box((0.34, 0.32, 0.36), "FFF8EC", (0, 0, 0), h, 0.1)
        for i, z in enumerate((0.22, 0.26, 0.21)):
            box((0.08, 0.09, 0.13), "E8342C", (0, -0.09 + i * 0.09, z), h, 0.03)
        box((0.16, 0.18, 0.09), "FFA51F", (0, -0.23, -0.02), h, 0.02)
        box((0.07, 0.07, 0.13), "E8342C", (0, -0.18, -0.13), h, 0.03)
        for x in (-0.09, 0.09):
            ball(0.04, "101015", (x, -0.165, 0.07), h)
        for x in (-0.13, 0.13):
            box((0.06, 0.06, 0.24), "FFA51F", (x, 0, 0.12), r, 0.01)
            box((0.13, 0.2, 0.05), "FFA51F", (x, -0.05, 0.025), r, 0.01)

    def set(self, pos, t, age=9.0, s=1.0, rot=0.0, phase=0.0, peck=True):
        if age < 0:
            return show(self.root, False)
        show(self.root, True)
        k = min(age / 0.28, 1.0)
        pop = 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2      # overshoot
        hop = abs(math.sin(t * 6 + phase)) * 0.07 * s + max(0, 0.9 * (1 - age / 0.35)) * s
        self.root.location = (pos[0], pos[1], pos[2] + hop)
        self.root.scale = (s * max(pop, 0.01),) * 3
        self.root.rotation_euler.z = rot
        self.head.rotation_euler.x = max(0, math.sin(t * 7 + phase * 2)) * 0.5 if peck else 0

def show(o, on):
    o.hide_render = not on
    o.hide_viewport = not on
    for c in o.children:
        show(c, on)

# ---------- places ----------
def tree(x, y, s=1.0):
    cone(0.22 * s, 0.18 * s, 1.4 * s, 8, "7A5230", (x, y, 0.7 * s))
    for dx, dy, dz, r in [(0, 0, 2.0, 0.85), (-0.5, 0.1, 1.6, 0.55), (0.55, -0.1, 1.65, 0.6)]:
        ball(r * s, "3FAE4C", (x + dx * s, y + dy * s, dz * s))

def house(x, y, wall, roof):
    box((3.4, 2.6, 2.8), wall, (x, y, 1.4), bevel=0.06)
    cone(2.75, 0.02, 1.6, 4, roof, (x, y, 3.55), rot=math.pi / 4)
    box((0.7, 0.1, 1.35), "7B4A2B", (x, y - 1.32, 0.68))
    ball(0.06, "F2C94C", (x + 0.2, y - 1.4, 0.7))
    for dx, z in [(-1.1, 0.9), (1.1, 0.9), (-1.1, 2.2), (0, 2.2), (1.1, 2.2)]:
        box((0.66, 0.08, 0.66), "FFFFFF", (x + dx, y - 1.31, z))
        box((0.54, 0.1, 0.54), "8ECBFF", (x + dx, y - 1.33, z))
        box((0.04, 0.12, 0.54), "FFFFFF", (x + dx, y - 1.34, z), bevel=0)

def clouds(cx):
    for x, y, z in [(-9, 22, 13), (3, 26, 17), (10, 20, 11), (-3, 30, 22)]:
        for dx, dz, r in [(0, 0, 1.5), (-1.6, -0.3, 1.0), (1.6, -0.2, 1.15)]:
            ball(r, "FFFFFF", (cx + x + dx, y, z + dz), sq=(1, 0.6, 0.8))

# street (x = 0)
box((60, 60, 0.2), "6CC551", (0, 0, -0.12), bevel=0)
box((60, 5, 0.1), "5B5F6A", (0, -1.2, 0), bevel=0)
box((60, 1.6, 0.14), "C9CCD3", (0, 2.1, 0), bevel=0)
for i in range(-14, 15):
    box((1.0, 0.16, 0.02), "FFD84A", (i * 2.1, -1.2, 0.06), bevel=0)
for x, w, rf in [(-8.4, "F6D27A", "C0473A"), (-4.2, "F29C9C", "5A4A8A"), (0, "A8D8F0", "C0473A"), (4.2, "C8E6A0", "8A5A3A"), (8.4, "E7B6F2", "3A6A8A")]:
    house(x, 6.2, w, rf)
for x in (-10.5, -6.3, -2.1, 2.1, 6.3, 10.5):
    tree(x, 4.4, 0.95)
for x in (-6, 6):
    cone(0.08, 0.08, 3.2, 8, "3B3F4A", (x, 2.6, 1.6))
    box((0.5, 0.3, 0.2), "FFF1B0", (x, 2.5, 3.25))
clouds(0)
# mayor's stage (x = -60)
box((40, 40, 0.2), "BFC3CC", (-60, 0, -0.12), bevel=0)
box((9, 3, 0.6), "B9824F", (-60, 2, 0.3))
box((1.4, 0.8, 1.35), "7B4A2B", (-60, 1.0, 1.25), bevel=0.08)
box((1.0, 0.05, 0.3), "F2C94C", (-60, 0.57, 1.4))
cone(0.05, 0.05, 0.5, 8, "222222", (-60, 0.9, 2.1))
ball(0.12, "222222", (-60, 0.9, 2.4))
for i in range(-11, 12):
    cone(0.22, 0.001, 0.45, 3, ["E8342C", "FFD84A", "2F7DE1"][i % 3], (-60 + i * 0.42, 3.6, 4.35 - 0.3 * math.cos(i / 11 * math.pi / 2))).rotation_euler.x = math.pi
for x, w, rf in [(-65, "F6D27A", "C0473A"), (-60, "A8D8F0", "5A4A8A"), (-55, "F29C9C", "8A5A3A")]:
    house(x, 8, w, rf)
clouds(-60)
# kitchen (x = 60)
box((12, 12, 0.2), "D9A86C", (60, 0, -0.12), bevel=0)
box((12, 0.3, 8), "FFE2B8", (60, 3.2, 4), bevel=0)
for x in (54.3, 65.7):
    box((0.3, 12, 8), "F5CFA0", (x, 0, 4), bevel=0)
box((2.2, 0.1, 1.8), "FFFFFF", (62, 3.0, 3.6))
box((2.0, 0.12, 1.6), "8ECBFF", (62, 2.98, 3.6))
box((3.2, 0.9, 1.1), "5F9EA0", (57.6, 2.4, 0.55))
box((3.3, 1.0, 0.12), "EDEDED", (57.6, 2.4, 1.16))
box((2.3, 1.2, 0.14), "A86B3C", (60, -0.4, 1.02))
for x in (-0.95, 0.95):
    for y in (-0.45, 0.45):
        box((0.12, 0.12, 0.95), "8A5530", (60 + x, -0.4 + y, 0.48))
cone(0.3, 0.34, 0.34, 20, "D63E3E", (60.55, -0.55, 1.26))
cone(0.27, 0.27, 0.03, 20, "F59E2E", (60.55, -0.55, 1.44))
# park (x = 120)
box((50, 50, 0.2), "6CC551", (120, 0, -0.12), bevel=0)
box((3, 40, 0.1), "E5CFA0", (120, 6, 0), bevel=0)
for x, y, s in [(-6, 5, 1.3), (-3.2, 8, 1.1), (4, 6, 1.4), (7, 10, 1.2), (-9, 11, 1.5), (2.4, 11, 1.0), (-4.5, 3, 0.8), (5.5, 2.5, 0.9)]:
    tree(120 + x, y, s)
for i in range(80):
    x, y = 120 + rnd.uniform(-7, 7), rnd.uniform(-3, 8)
    if abs(x - 120) > 1.7:
        ball(0.09, rnd.choice(["FF5F8F", "FFD84A", "FFFFFF", "B06CFF"]), (x, y, 0.1))
box((2.4, 0.6, 0.14), "A86B3C", (117, 2.6, 0.6))
box((2.4, 0.12, 0.6), "A86B3C", (117, 2.9, 1.05))
clouds(120)

# ---------- cast ----------
milo = Person("2F7DE1", "2B3A55", "6B3F1F", style="cap", h=0.95)
mom = Person("E85D75", "4A4A6A", "3A2416", style="bun")
gran = Person("9B7EDE", "6A5A8A", "D8D8DE", style="bun", h=0.9)
mayor = Person("26262E", "26262E", "BBBBC4", h=1.08)
crush = Person("FF9F1C", "3B5BA5", "E0552D", style="long", h=0.95)
box((0.1, 0.05, 0.46), "D63E3E", (0, -0.27, 0.62), mayor.body)
cone(0.3, 0.3, 0.55, 20, "17171C", (0, 0, 0.72), mayor.head)
crowd = [Person(rnd.choice(["E8342C", "2FAF6A", "F2C94C", "17A2B8"]), "3A3F4B", rnd.choice(["3A2416", "C9963B", "181818"]), h=0.85) for _ in range(5)]
flock = [Chicken() for _ in range(70)]
giants = [Chicken(), Chicken()]
CAST = [p.root for p in [milo, mom, gran, mayor, crush] + crowd] + [c.root for c in flock + giants]
SPOTS = [(rnd.uniform(-1, 1), rnd.uniform(0, 1), rnd.uniform(-0.6, 0.6), rnd.uniform(0, 6)) for _ in flock]

cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
S.collection.objects.link(cam)
S.camera = cam
cam.data.sensor_fit = "VERTICAL"
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
S.collection.objects.link(sun)
sun.rotation_euler = (math.radians(42), math.radians(18), 0)
sun.data.angle = math.radians(4)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "SUN"))
S.collection.objects.link(fill)
fill.rotation_euler = (math.radians(78), math.radians(-25), 0)
fill.data.energy = 0.9
fill.data.use_shadow = False
world = S.world = bpy.data.worlds.new("w")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]

def sky(dark):
    mix = lambda a, b: [a[i] + (b[i] - a[i]) * dark for i in range(4)]
    bg.inputs["Color"].default_value = mix(srgb("7CC8FF"), srgb("2A2140"))
    bg.inputs["Strength"].default_value = 0.85
    sun.data.energy = 2.2 - 1.3 * dark
    fill.data.energy = 0.9 - 0.4 * dark
    sun.data.color = (1, 0.95 - 0.35 * dark, 0.88 - 0.4 * dark)

def look(pos, at, lens=45, shake=0.0, t=0.0):
    p = Vector(pos) + Vector((math.sin(t * 71), 0, math.cos(t * 83))) * shake
    cam.location = p
    cam.rotation_euler = (Vector(at) - p).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens * 0.78 if lens >= 50 else lens

def word(shot, w, n=0):
    hits = [a for a, b, x in shot["words"] if x.lower().strip(".,?!") == w]
    return hits[n] if hits else shot["start"]

def talking(shot, t, first=0, last=999):
    return any(a <= t <= b for a, b, _ in shot["words"][first:last])

def pile(t, t0, n, cx, cy, wide, deep, rate, z=0.0, s=1.0, start=0):
    for i in range(n):
        x, y, r, ph = SPOTS[(start + i) % 70]
        flock[start + i].set((cx + x * wide, cy + y * deep, z), t, t - t0 - i * rate, s, r, ph)

# ---------- the shots ----------
def frame(shot, t):
    n, u = shot["name"], t - shot["start"]
    for o in CAST:
        show(o, False)
    sky(0.0)

    def put(p, *a, **k):
        show(p.root, True)
        p.set(*a, **k)

    if n == "hook":
        c = word(shot, "chicken")
        lie = word(shot, "lie")
        put(milo, (0, 0, 0), t, "smile" if t < c else "open", arm=(0, 2.4) if lie <= t < c else (0.1, 0.1), brow=0.2 if t >= c else 0)
        flock[0].set((1.0, -0.3, 0), t, t - c, 1.25, -0.4)
        if t < lie:
            look((3.5 - u * 1.3, -11, 4.4), (0, 1, 2.0), 40)
        elif t < c:
            look((0.2, -6.0, 2.3), (0, 0, 2.0), 55 + (t - lie) * 6)
        else:
            look((0.6, -5.6, 1.9), (0.45, 0, 1.6), 37, 0.04 if t - c < 0.3 else 0, t)
    elif n == "homework":
        c = word(shot, "chicken")
        put(milo, (59.0, -0.7, 0), t, "smile", rot=0.5, talk=talking(shot, t) and word(shot, "you") <= t < c, arm=(0.1, 0.1))
        put(mom, (61.2, 0.2, 0), t, "flat" if t < c else "frown", rot=-0.45, arm=(0.7, 0.7), brow=0.25 if t >= c else 0)
        flock[0].set((60.0, -0.45, 1.09), t, t - c, 0.95)
        if t < word(shot, "you"):
            look((61.2, -5.2, 2.5), (61.2, 0, 2.1), 58)
        elif t < c:
            look((59.3, -5.0, 2.2), (59.1, -0.6, 1.9), 62)
        else:
            look((60.0, -6.6, 2.7), (60.0, -0.2, 1.6), 35 + (t - c) * 4, 0.04 if t - c < 0.25 else 0, t)
    elif n == "soup":
        two, chs = word(shot, "two"), word(shot, "chickens")
        put(gran, (60.9, 0.3, 0), t, "smile" if t < two else "flat", rot=-0.3, arm=(0.2, 0.2), brow=-0.15)
        put(milo, (59.0, -0.6, 0), t, "smile" if t < two else "open", rot=0.4, talk=t < two and talking(shot, t))
        flock[0].set((59.65, -0.45, 1.09), t, t - two, 0.85, 0.3)
        flock[1].set((60.55, -0.55, 1.4), t, t - chs, 0.8, -0.3, 2.0, peck=False)
        if t < word(shot, "soup"):
            look((59.6, -5.2, 2.2), (59.3, -0.3, 1.8), 55)
        elif t < two:
            look((60.6, -3.6, 2.2), (60.55, -0.5, 1.4), 55)
        else:
            look((60.0, -7.0, 3.0), (60.0, -0.2, 1.7), 36, 0.03 if 0 <= t - chs < 0.25 else 0, t)
    elif n == "mayor":
        now = word(shot, "now")
        put(mayor, (-60, 1.9, 0.6), t, "smile", talk=t < now, arm=(0.2, 1.9 + 0.4 * math.sin(t * 6)))
        for i, p in enumerate(crowd):
            put(p, (-63.2 + i * 1.6, -2.0 - (i % 2) * 0.5, 0), t + i, "smile" if t < now else "open", rot=math.pi, arm=(0.2, 0.2))
        pile(t, now, 26, -60, -0.9, 3.4, 1.4, 0.035, s=1.0)
        pile(t, now + 0.5, 12, -60, 1.0, 3.8, 1.8, 0.05, z=0.6, s=0.9, start=26)
        if t < word(shot, "speech") + 0.3:
            look((-60, -5.0, 2.9), (-60, 1.5, 2.6), 55)
        elif t < now:
            look((-57.5, -9.5, 4.0), (-60, 0.5, 2.0), 45)
        else:
            look((-60, -11 - (t - now) * 1.2, 5.6), (-60, 0.4, 1.4), 40)
    elif n == "milo":
        a, b = word(shot, "i'm"), word(shot, "and")
        put(milo, (0, 0, 0), t, "smile", arm=(0.1, 2.5) if t < a else (0.9, 0.9) if t >= b else (0.1, 0.1), look=0.0)
        if t < a:
            look((0.5, -6.0, 2.2), (0, 0, 1.7), 52)
        elif t < b:
            look((-1.2, -3.8, 2.4), (0, 0, 2.15), 60)
        else:
            look((0, -8.5 + (t - b) * 0.5, 3.0), (0, 0.5, 1.8), 46)
    elif n in ("crush", "loveit", "nothing", "ask2", "course"):
        milo_x, her_x = 119.0, 121.0
        walk = n == "crush" and u < 1.0
        her = (her_x + (max(0, 1.0 - u) * 2.0 if n == "crush" else 0), 0, 0)
        milo_face = {"crush": "flat", "loveit": "smile", "nothing": "smile", "ask2": "flat", "course": "smile"}[n]
        her_face = {"crush": "smile", "loveit": "smile", "nothing": "smile", "ask2": "flat", "course": "flat"}[n]
        said = n in ("loveit", "course") and talking(shot, t, 2)
        put(milo, (milo_x, 0, 0), t, milo_face, rot=0.55, talk=said,
            arm=(1.9, 1.9) if n == "nothing" and t > word(shot, "i") else (0.1, 0.1))
        put(crush, her, t, her_face, rot=-0.55, walk=1.0 if walk else 0,
            talk=n == "ask2" and talking(shot, t, 3) or n == "crush" and talking(shot, t, 6), arm=(0.1, 2.3) if n == "crush" and not walk else (0.1, 0.1),
            brow=-0.2 if n in ("ask2", "course") else 0)
        if n == "crush":
            if t < word(shot, "my"):
                look((120, -8.0, 2.8), (120, 0, 1.8), 35)
            elif t < word(shot, "asked"):
                look((119.6, -4.2, 2.3), (121, 0, 2.05), 62)
            else:
                look((120, -6.6, 2.5), (120, 0, 1.9), 40)
        elif n == "loveit":
            look((120.4, -3.6, 2.2), (119.05, 0, 2.1), 62 + u * 7)
        elif n == "nothing":
            if t < word(shot, "i"):
                look((120, -9.0 + u * 0.3, 5.0), (120, 2, 2.5), 38)
            elif t < word(shot, "i", 1):
                look((120, -6.0, 2.4), (119.3, 0, 1.9), 44)
            else:
                look((119.9, -3.4, 2.2), (119.05, 0, 2.1), 58)
        elif n == "ask2":
            if t < word(shot, "did"):
                look((119.6, -4.0, 2.3), (121, 0, 2.05), 60)
            elif t < word(shot, "before"):
                look((119.9, -3.2, 2.2), (120.95, 0, 2.1), 66)
            else:
                look((119.9, -2.9, 2.2), (120.95, 0, 2.12), 76)
        else:
            if t < word(shot, "of"):
                look((120.3, -3.8, 2.2), (119.05, 0, 2.1), 58)
            else:
                k = t - word(shot, "of")
                look((120.1, -3.0, 2.2), (119.02, 0, 2.12), 66 + k * 9)
    elif n == "dark":
        sky(min(u / 1.0, 1.0))
        put(milo, (119, 0, 0), t, "open" if u > 0.6 else "flat", rot=0.3, brow=0.3)
        put(crush, (121, 0, 0), t, "open" if u > 0.8 else "flat", rot=-0.3)
        giants[0].set((120, 13, -14 + min(u, 1.7) * 2), t, 9, 9.0, 0, peck=False)
        look((120, -11, 2.6), (120, 3, 2.0 + min(u, 1.5) * 1.3), 34)
    elif n == "giant":
        sky(1.0)
        rise = min(u / 1.1, 1.0)
        put(milo, (119, -0.5, 0), t, "open", rot=math.pi - 0.25, arm=(0.5, 0.5))
        put(crush, (121, -0.5, 0), t, "open", rot=math.pi + 0.25, arm=(0.5, 0.5))
        giants[0].set((120, 14, -12 + rise * 12), t, 9, 9.0, 0, peck=False)
        giants[0].head.rotation_euler.x = 0.35 * max(0, u - 1.0)
        look((120, -13, 2.2), (120, 8, 5.4), 30, 0.12 * (1 - rise) + (0.08 if u > 1.3 else 0), t)
    elif n == "look":
        sky(0.75)
        said, me = word(shot, "she", 2), word(shot, "she", 1)
        giants[0].set((120, 14, 0), t, 9, 9.0, 0, peck=False)
        turn = t < me
        put(milo, (119, 0, 0), t, "smile" if t < said else "frown", rot=0.55, look=0.0, brow=0.3)
        put(crush, (121, 0, 0), t, "open" if turn else "flat", rot=math.pi if turn else -0.55,
            talk=t >= word(shot, "that") and talking(shot, t), brow=-0.3, arm=(0.1, 1.7) if t >= said else (0.1, 0.1))
        if turn:
            look((121, -5.5, 2.0), (120.6, 5, 4.0), 36)
        elif t < said:
            look((119.7, -4.2, 2.3), (121, 0, 2.05), 62)
        else:
            look((119.9, -3.6 + (t - said) * 0.12, 2.2), (120.95, 0, 2.1), 64)
    elif n == "what":
        sky(0.75)
        k = word(shot, "what")
        put(milo, (119, 0, 0), t, "smile", rot=0.45, talk=t >= k and talking(shot, t), arm=(0.9, 0.9) if t >= k else (0.1, 0.1), brow=-0.1)
        look((120.2, -3.4, 2.1), (119.02, 0, 2.05), 58 + u * 6)
    elif n == "two":
        sky(0.85)
        c = word(shot, "two")
        put(milo, (119, -0.5, 0), t, "open", rot=math.pi - 0.2, arm=(2.4, 2.4) if t >= c else (0.4, 0.4))
        put(crush, (121, -0.5, 0), t, "flat", rot=math.pi + 0.2, arm=(0.8, 0.8))
        giants[0].set((114 if t >= c else 120, 16, 0), t, 9, 8.0, 0.25 if t >= c else 0, peck=False)
        if t >= c:
            giants[1].set((126, 16, max(0, 14 * (1 - (t - c) / 0.35))), t, 9, 8.0, -0.25, 2.0, peck=False)
        look((120, -15, 2.4), (120, 9, 5.0), 24, 0.25 if 0.3 <= t - c < 0.65 else 0, t)

def shot_at(t):
    for s in T["shots"]:
        if t < s["end"]:
            return s
    return T["shots"][-1]

out = os.path.join(HERE, "frames")
os.makedirs(out, exist_ok=True)
if "--stills" in sys.argv:
    times = [(s["name"], s["start"] + (s["end"] - s["start"]) * f) for s in T["shots"] for f in (0.3, 0.85)]
    S.render.resolution_percentage = 35
    for i, (name, t) in enumerate(times):
        frame(shot_at(t), t)
        S.render.filepath = os.path.join(out, f"still_{i:02d}.jpg")
        bpy.ops.render.render(write_still=True)
else:
    for i in range(10 if "--bench" in sys.argv else int(T["total"] * FPS)):
        t = i / FPS
        frame(shot_at(t), t)
        S.render.filepath = os.path.join(out, f"f{i:05d}.jpg")
        bpy.ops.render.render(write_still=True)
print("RENDER DONE")
