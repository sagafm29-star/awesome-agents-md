"""Singularity Nova - builds the whole Blender scene procedurally.

    blender -b --factory-startup -P build_scene.py -- <out.blend>

1 Blender unit = 1 Roblox stud. 30 fps, 210 frames.
Every animated object is a function  frame -> S(pos, rot, scale, colour, alpha);
the functions are baked to keyframes, and export_roblox.py reads the baked scene.
"""
import bpy, sys, math, random
import numpy as np
from mathutils import Vector, Quaternion, Matrix, Euler

OUT = sys.argv[sys.argv.index("--") + 1]
FPS, END, BOOM = 30, 210, 106
CORE = Vector((0, 0, 16))
TAU = math.tau
rnd = random.Random(7)

# palette (sRGB)
GOLD, AMBER, EMBER = (1, .72, .22), (1, .42, .06), (1, .16, .03)
WHITE, HOT = (1, 1, 1), (1, .93, .78)
CYAN, AZURE, DEEP = (.25, .95, 1), (.05, .55, 1), (.06, .16, .95)
VOID, ROCK, OBSIDIAN = (0, 0, 0), (.16, .13, .14), (.05, .27, .42)

# ------------------------------------------------------------------ easing
def cl(x): return max(0., min(1., x))
def seg(f, a, b): return cl((f - a) / (b - a))
def sm(x): return x * x * (3 - 2 * x)
def out(x, p=3): return 1 - (1 - x) ** p
def back(x, s=1.9): return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def mix(a, b, t): return a + (b - a) * t
def cmix(a, b, t): return tuple(mix(x, y, cl(t)) for x, y in zip(a, b))
def polar(r, a, z=0): return Vector((r * math.cos(a), r * math.sin(a), z))
def rz(a): return Quaternion((0, 0, 1), a)
def align(d): return Vector((0, 0, 1)).rotation_difference(Vector(d).normalized())

# ------------------------------------------------------------------ meshes
class M:
    def __init__(s): s.v, s.f = [], []
    def add(s, vs, fs):
        b = len(s.v); s.v += [tuple(v) for v in vs]; s.f += [tuple(b + i for i in f) for f in fs]
    def bar(s, p, q, w, h=.12):
        """flat stroke with a little thickness"""
        p, q = Vector(p), Vector(q); d = (q - p).normalized(); n = Vector((-d.y, d.x, 0)) * w / 2
        u = Vector((0, 0, h))
        s.add([p-n, p+n, q+n, q-n, p-n+u, p+n+u, q+n+u, q-n+u],
              [(4,7,6,5), (0,3,7,4), (3,2,6,7), (2,1,5,6), (1,0,4,5), (0,1,2,3)])
    def ring(s, r, w, n=96, h=.12):
        vs, fs = [], []
        for i in range(n):
            a = TAU * i / n
            vs += [polar(r-w/2, a), polar(r+w/2, a), polar(r+w/2, a, h), polar(r-w/2, a, h)]
            j = (i + 1) % n
            for k in range(4):
                l = (k + 1) % 4
                fs.append((i*4+k, j*4+k, j*4+l, i*4+l)[::-1])
        s.add(vs, fs)
    def spike(s, p, q, w, sides=3, belly=.3):
        """bipyramid needle"""
        p, q = Vector(p), Vector(q); R = align(q - p); m = p.lerp(q, belly)
        vs = [p, q] + [m + R @ polar(w, TAU*k/sides) for k in range(sides)]
        s.add(vs, [f for k in range(sides) for f in ((0, 2+(k+1)%sides, 2+k), (1, 2+k, 2+(k+1)%sides))])
    def tube(s, pts, ws, sides=3):
        vs, fs = [], []
        for i, p in enumerate(pts):
            d = Vector(pts[min(i+1, len(pts)-1)]) - Vector(pts[max(i-1, 0)])
            R = align(d)
            vs += [Vector(p) + R @ polar(ws[i], TAU*k/sides) for k in range(sides)]
            if i:
                for k in range(sides):
                    l = (k+1) % sides
                    fs.append(((i-1)*sides+k, (i-1)*sides+l, i*sides+l, i*sides+k))
        s.add(vs, fs)
    def ribbon(s, a, b):
        """two-sided sheet between two polylines"""
        n = len(a)
        s.add(list(a) + list(b), [(i, i+1, n+i+1, n+i) for i in range(n-1)])
        s.add(list(a) + list(b), [(i, n+i, n+i+1, i+1) for i in range(n-1)])

MESH = {}
def mesh(name, m, split=False):
    v, f = m.v, m.f
    if split:   # hard edges: every face gets its own vertices
        v2, f2 = [], []
        for face in f:
            f2.append(tuple(range(len(v2), len(v2)+len(face)))); v2 += [v[i] for i in face]
        v, f = v2, f2
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.validate(); me.update()
    MESH[name] = me

def glyph(m, r, a, size, g):
    pts = [(x, y) for x in (-.5, 0, .5) for y in (-.8, 0, .8)]
    P = lambda p: polar(r, a) + rz(a - math.pi/2) @ Vector((p[0]*size, p[1]*size, 0))
    cur = g.choice(pts)
    for _ in range(4):
        nxt = g.choice([p for p in pts if p != cur and abs(p[0]-cur[0]) + abs(p[1]-cur[1]) < 1.4])
        m.bar(P(cur), P(nxt), size*.2); cur = nxt

g = random.Random(3)
m = M(); m.ring(22, .5); m.ring(21, .14); m.ring(17.6, .22)
for i in range(18): glyph(m, 19.3, TAU*i/18, 1.25, g)
for i in range(72): m.bar(polar(22.5, TAU*i/72), polar(23.7 if i % 6 == 0 else 23, TAU*i/72), .14)
mesh("RuneOuter", m)
m = M(); m.ring(16, .3); m.ring(9.2, .2, 64)
for k in range(2):
    p = [polar(15.9, TAU*(i/3) + k*math.pi/3) for i in range(3)]
    for i in range(3): m.bar(p[i], p[(i+1) % 3], .34)
for i in range(12): m.bar(polar(9.2, TAU*i/12), polar(12 if i % 2 else 10.6, TAU*i/12), .2)
for i in range(6): 
    c = polar(13.4, TAU*i/6 + TAU/12)
    for j in range(4): m.bar(c + polar(1.1, TAU*j/4), c + polar(1.1, TAU*(j+1)/4), .2)
mesh("RuneStar", m)
m = M(); m.ring(8, .24, 64); m.ring(4.6, .16, 48)
for i in range(10): glyph(m, 6.3, TAU*i/10, .85, g)
for i in range(5): m.bar(polar(4.5, TAU*i/5), polar(4.5, TAU*(i+2)/5), .2)
mesh("RuneInner", m)
m = M(); m.ring(10, .28, 72, .28); m.ring(10.6, .1, 72, .28)
for i in range(36): m.bar(polar(9.3, TAU*i/36), polar(9.8, TAU*i/36), .12, .28)
mesh("GyroRing", m)

def swirl(name, r0, r1, n, width, seed):
    g = random.Random(seed); m = M()
    for _ in range(n):
        r = mix(r0, r1, g.random()); a0 = g.random()*TAU; span = g.uniform(.7, 2.3); w = width*g.uniform(.4, 1.3)
        z = g.uniform(-.05, .05)*r; A, B = [], []
        for i in range(17):
            t = i/16; a = a0 + span*t; rr = r*(1 - .13*t); ww = w*math.sin(math.pi*t**.6)**1.2 / 2
            A.append(polar(rr-ww, a, z)); B.append(polar(rr+ww, a, z))
        m.ribbon(A, B)
    mesh(name, m)
swirl("DiscInner", 1.25, 1.9, 26, .20, 1)     # unit = core radius
swirl("DiscMid", 1.7, 2.7, 34, .24, 2)
swirl("DiscOuter", 2.4, 3.9, 40, .22, 3)

def ico(name, sub):
    import bmesh
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1)
    me = bpy.data.meshes.new(name); b.to_mesh(me); b.free(); MESH[name] = me; return me
ico("Sphere", 4)
tmp = ico("_t", 3); del MESH["_t"]
m = M()
for e in tmp.edges: m.tube([tmp.vertices[i].co for i in e.vertices], [.0032, .0032])
mesh("Lattice", m)

m = M(); m.ring(1.04, .05, 96, .02); m.ring(1.13, .018, 96, .02); mesh("PhotonRing", m)
m = M(); g = random.Random(11)
for _ in range(34):       # bent-light halo that always faces the camera
    r = g.uniform(1.12, 1.55); a0 = g.random()*TAU; sp = g.uniform(.5, 1.6); w = g.uniform(.02, .07)
    A = [polar(r - w*math.sin(math.pi*i/12), a0+sp*i/12) for i in range(13)]
    B = [polar(r + w*math.sin(math.pi*i/12), a0+sp*i/12, .02) for i in range(13)]; m.ribbon(A, B)
mesh("LensHalo", m)
m = M()
for i in range(8):
    L = (1, .34, .62, .34)[i % 4] if i % 4 else (1.35 if i % 8 == 0 else 1.35)
    m.spike((0, 0, 0), polar(L, TAU*i/8), .022 if i % 2 == 0 else .016, 4, .06)
mesh("Star", m)

m = M(); g = random.Random(5)
for i in range(90):
    z = g.uniform(-.75, 1); a = g.random()*TAU; d = Vector((math.sqrt(1-z*z)*math.cos(a), math.sqrt(1-z*z)*math.sin(a), z))
    m.spike(d*g.uniform(.15, .4), d*g.uniform(.6, 1.15)*(1.25 if i % 6 == 0 else 1), g.uniform(.008, .024))
mesh("Burst", m)

def shock(name, seed, amp):
    g = random.Random(seed); ph = [g.random()*TAU for _ in range(4)]; I, O = [], []
    for i in range(121):
        a = TAU*i/120; n = sum(math.sin(a*k + p) for k, p in zip((5, 9, 17, 31), ph))/4
        I.append(polar(.9 - .05*n, a)); O.append(polar(1 + amp*max(0, n)*(1 if i % 2 else .35), a, .012))
    m = M(); m.ribbon(I, O); mesh(name, m)
shock("ShockA", 1, .22); shock("ShockB", 2, .10)

m = M(); g = random.Random(9)
for i in range(30):       # nova petals: curved blades flaring outwards
    a = TAU*i/30 + g.uniform(-.06, .06); H = g.uniform(.55, 1.15); w = g.uniform(.05, .11); A, B = [], []
    for k in range(9):
        t = k/8; r = 1 + .55*t**1.7*H; z = H*math.sin(t*1.45); ww = w*(1-t)**.7; tw = a + .28*t*t
        A.append(polar(r, tw-ww, z)); B.append(polar(r, tw+ww, z))
    m.ribbon(A, B)
mesh("Petals", m)

m = M()
for k in range(24):
    a, b = TAU*k/24, TAU*(k+1)/24
    m.add([polar(1, a), polar(1, b), polar(1, b, 1), polar(1, a, 1)], [(0, 1, 2, 3)])
mesh("Pillar", m)
m = M()
for s in range(2):
    A, B = [], []
    for i in range(97):
        t = i/96; a = TAU*3.5*t + s*math.pi; w = .011*math.sin(math.pi*min(1, t*1.02+.02))**.5
        A.append(polar(1, a, t-w)); B.append(polar(1, a, t+w))
    m.ribbon(A, B)
mesh("Helix", m)
m = M(); g = random.Random(21)
for i in range(44):
    p = polar(g.uniform(.55, 1.5), g.random()*TAU, g.random()*.8); m.spike(p, p + Vector((0, 0, g.uniform(.08, .28))), g.uniform(.01, .03), 3, .7)
mesh("Streaks", m)

m = M(); g = random.Random(13)
def crack(p, a, L, w, depth):
    n = max(3, int(L/2.6)); pts = [Vector(p)]; dirs = []
    for i in range(n):
        a2 = a + g.uniform(-.55, .55); pts.append(pts[-1] + polar(L/n, a2)); dirs.append(a2)
        if depth and g.random() < .55: crack(pts[-1], a2 + g.choice((-1, 1))*g.uniform(.5, .95), L*g.uniform(.22, .42), w*.6, depth-1)
    A, B = [], []
    for i, q in enumerate(pts):
        d = dirs[min(i, n-1)]; ww = w*(1 - i/n)*g.uniform(.7, 1.3); nrm = polar(1, d + math.pi/2)
        A.append(q - nrm*ww + Vector((0, 0, .01*i))); B.append(q + nrm*ww + Vector((0, 0, .01*i)))
    m.ribbon(A, B)
for i in range(13): crack(polar(2.5, TAU*i/13), TAU*i/13 + g.uniform(-.1, .1), g.uniform(20, 33), .62, 2)
mesh("Cracks", m)

for v in range(3):
    g = random.Random(40+v); n = 6 if v else 5; lv = []
    for z, r in ((0, .16), (.62 + .06*v, .21), (1, 0)):
        lv.append([polar(r*g.uniform(.85, 1.15), TAU*k/n + .2, z + (g.uniform(-.07, .07) if r and z else 0)) for k in range(n)] if r else [Vector((g.uniform(-.05, .05), 0, 1))])
    vs = lv[0] + lv[1] + lv[2]; m = M(); fs = []; e = M()
    for k in range(n):
        l = (k+1) % n; fs += [(k, l, n+l, n+k), (n+k, n+l, 2*n)]
        for i, j in ((k, n+k), (n+k, n+l), (n+k, 2*n)): e.tube([vs[i]*1.01, vs[j]*1.01], [.0085, .0085])
    m.add(vs, fs); mesh(f"Crystal{v+1}", m, True); mesh(f"CrystalEdge{v+1}", e)
for v in range(3):
    g = random.Random(60+v); import bmesh
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=1, radius=1); mm = M()
    k = Vector((g.uniform(.6, .9), g.uniform(.6, .9), g.uniform(1, 1.3)))
    mm.add([x.co*g.uniform(.65, 1.2)*k for x in b.verts], [[x.index for x in f.verts] for f in b.faces]); b.free(); mesh(f"Rock{v+1}", mm, True)
for v in range(4):
    g = random.Random(80+v); m = M(); p = Vector((0, 0, 0)); pts = [p.copy()]
    for i in range(1, 12): pts.append(Vector((g.uniform(-.07, .07), g.uniform(-.07, .07), i/11)) if i < 11 else Vector((0, 0, 1)))
    m.tube(pts, [.012*(1-.5*i/11) for i in range(12)])
    for s in (3, 5, 8):
        q = [pts[s].copy()]; d = Vector((g.uniform(-1, 1), g.uniform(-1, 1), .8)).normalized()
        for i in range(4): q.append(q[-1] + d*.055 + Vector([g.uniform(-.03, .03) for _ in range(3)]))
        m.tube(q, [.007, .006, .005, .003, .0005])
    mesh(f"Bolt{v+1}", m)
m = M(); A, B = [], []
for i in range(29):
    t = i/28; a = 2.7*t; w = .16*math.sin(math.pi*t**.75)
    A.append(polar(1-w, a, 0)); B.append(polar(1+w*.35, a, .02))
m.ribbon(A, B); mesh("Slash", m)
m = M(); m.spike((0, 0, -.5), (0, 0, .5), .09, 4, .5); mesh("Spark", m)

# ------------------------------------------------------------------ scene

for o in list(bpy.data.objects): bpy.data.objects.remove(o)
sc = bpy.context.scene; sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, END
col = {n: bpy.data.collections.new(n) for n in ("Roblox", "PreviewOnly")}
for c in col.values(): sc.collection.children.link(c)

def material(name, strength, kind):
    ma = bpy.data.materials.new(name); ma.use_nodes = True; nt = ma.node_tree; nt.nodes.clear()
    N = nt.nodes.new; L = nt.links.new
    info, o, mx, tr = N("ShaderNodeObjectInfo"), N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent")
    if kind == "emit":
        s = N("ShaderNodeEmission"); s.inputs["Strength"].default_value = strength; L(info.outputs["Color"], s.inputs["Color"])
    else:
        s = N("ShaderNodeBsdfPrincipled"); L(info.outputs["Color"], s.inputs["Base Color"])
        s.inputs["Roughness"].default_value = .12 if kind == "glossy" else .8
        if kind == "glossy": L(info.outputs["Color"], s.inputs["Emission Color"]); s.inputs["Emission Strength"].default_value = .55
    L(info.outputs["Alpha"], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(s.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0])
    return ma
MAT = {"Neon": material("Neon", 2.1, "emit"), "Void": material("Void", 0, "emit"),
       "Rock": material("Rock", 0, "rough"), "Obsidian": material("Obsidian", 0, "glossy")}

class S:
    def __init__(s, p=(0, 0, 0), q=None, k=1, c=WHITE, a=1):
        s.p, s.q, s.c, s.a = Vector(p), q or Quaternion(), c, cl(a)
        s.k = Vector((k, k, k)) if isinstance(k, (int, float)) else Vector(k)
OBJ = []
def obj(name, me, fn, mat="Neon", billboard=False, preview=False):
    base = MESH[me]; key = f"{me}|{mat}"
    if key not in MESH:
        c = base.copy(); c.name = me if mat == "Neon" else f"{me}_{mat}"; c.materials.append(MAT[mat]); MESH[key] = c
    o = bpy.data.objects.new(name, MESH[key]); o.rotation_mode = "QUATERNION"
    o["mesh"], o["material"], o["billboard"] = me, mat, billboard
    col["PreviewOnly" if preview else "Roblox"].objects.link(o); OBJ.append((o, fn, billboard)); return o

# ---------------- camera
CAM = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera")); sc.collection.objects.link(CAM); sc.camera = CAM
CAM.data.lens = 26; CAM.data.clip_end = 2000; CAM.rotation_mode = "QUATERNION"
def cam_state(f):
    a = -math.pi/2 + mix(-.30, .22, sm(f/END)); push = sm(seg(f, 30, 102)); blast = out(seg(f, BOOM, BOOM+16), 3)
    d = mix(74, 56, push); d = mix(d, 84, blast); h = mix(17, 9, push); h = mix(h, 15, blast)
    p = polar(d, a, h); tgt = Vector((0, 0, mix(mix(9, 14, push), 23, blast)))
    amp = .28*seg(f, 70, 100)*(f < 102) + 2.3*math.exp(-max(0, f-BOOM)/11)*(f >= BOOM)
    p += Vector([amp*math.sin(f*w + k) for w, k in ((2.3, 0), (2.9, 1), (3.7, 2))])
    return p, (tgt - p).to_track_quat("-Z", "Y")

# ---------------- ground runes
def charge_col(f, c0=GOLD): return cmix(c0, HOT, seg(f, 80, 100)*.7)
def rune(delay, speed, z, size=1, c=AMBER):
    def fn(f):
        i = seg(f, delay, delay+16); clp = seg(f, 94, 102)
        if i <= 0 or f >= 102: return None
        k = size*back(i)*(1 - clp**2.5) + .01
        flick = .55 + .45*math.sin(f*2.1+delay) if i < .7 else 1
        spin = speed*(f/30 + 2.2*seg(f, 45, 100)**2*2.2)
        return S((0, 0, z + 16*clp**4), rz(spin + (1-out(i))*2.5), (k, k, 1), charge_col(f, c), i*flick)
    return fn
obj("Rune_Outer", "RuneOuter", rune(1, .5, .15, 1, AMBER))
obj("Rune_Star", "RuneStar", rune(9, -.8, .3, 1, GOLD))
obj("Rune_Inner", "RuneInner", rune(17, 1.2, .45, 1, HOT))
obj("Rune_Lift", "RuneStar", lambda f: None if not 30 < f < 102 else S((0, 0, mix(.5, 4.5, sm(seg(f, 30, 60))) + 11.5*seg(f, 94, 102)**3), rz(f*.05 + 4*seg(f, 50, 100)**2), max(.01, .62*(1-seg(f, 94, 102)**2)), EMBER, .85*seg(f, 30, 40)))
for i, dl in enumerate((3, 12, 20)):   # ignition pulses
    obj(f"Ignite_{i+1}", "ShockB", lambda f, d=dl: None if not d <= f < d+16 else S((0, 0, .5), rz(d), (mix(2, 30, out(seg(f, d, d+16))),)*2 + (3,), AMBER, 1-seg(f, d+2, d+16)))

# ---------------- black hole
def core_r(f):
    if f < 34 or f >= 102: return 0
    r = 4.6*back(seg(f, 34, 62), 1.4) + .9*seg(f, 62, 94) + .12*math.sin(f*1.7)
    return max(.02, r*(1 - seg(f, 94, 102)**2))
TILT = Quaternion((1, 0, 0), math.radians(17)) @ Quaternion((0, 1, 0), math.radians(-13))
obj("Core", "Sphere", lambda f: S(CORE, None, core_r(f), VOID, 1) if core_r(f) else None, "Void")
obj("Photon_Ring", "PhotonRing", lambda f: S(CORE, None, core_r(f)*1.02, HOT, 1) if core_r(f) else None, billboard=True)
obj("Lens_Halo", "LensHalo", lambda f: S(CORE, None, core_r(f)*(1.02+.03*math.sin(f*.9)), AMBER, .8) if core_r(f) else None, billboard=True)
def disc(delay, spin, c, a=1):
    def fn(f):
        i = seg(f, delay, delay+20)
        if i <= 0 or f >= 102: return None
        r = core_r(f)*sm(i); return S(CORE, TILT @ rz(spin*(f-34)/30*(1 + 1.5*seg(f, 60, 100))), max(.01, r), charge_col(f, c), i*a)
    return fn
obj("Disc_Inner", "DiscInner", disc(40, 7, HOT)); obj("Disc_Mid", "DiscMid", disc(44, 4.6, GOLD)); obj("Disc_Outer", "DiscOuter", disc(48, 2.8, AMBER, .9))
obj("Disc_Outer2", "DiscOuter", lambda f: (lambda s: s and S(s.p, s.q @ rz(1.6), s.k*1.28, EMBER, s.a*.7))(disc(54, 2, EMBER)(f)))
for i, (ax, sp, r) in enumerate((((1, .2, 0), 2.2, 1.28), ((.1, 1, .3), -1.7, 1.52))):
    obj(f"Gyro_{i+1}", "GyroRing", lambda f, ax=ax, sp=sp, r=r: None if not 50 <= f < 101 else S(CORE, Quaternion(Vector(ax).normalized(), sp*(f/30)*(1+seg(f, 60, 100))) @ Quaternion((1, 0, 0), 1.2), max(.02, r*back(seg(f, 50, 66))*(1-seg(f, 93, 101)**2)), GOLD, seg(f, 50, 56)))
for i in range(9):   # energy crescents being swallowed
    t0 = 48 + i*5; q = Euler((rnd.uniform(-1.1, 1.1), rnd.uniform(-1.1, 1.1), rnd.random()*6)).to_quaternion()
    obj(f"Slash_{i+1}", "Slash", lambda f, t=t0, q=q, i=i: None if not t <= f < t+13 else S(CORE, q @ rz((f-t)*.42), (mix(17, 7, sm(seg(f, t, t+13))),)*2 + (17,), (HOT, GOLD, AMBER)[i % 3], math.sin(math.pi*seg(f, t-1, t+13))))

# ---------------- debris
for i in range(30):
    a0, r0, t0 = rnd.random()*TAU, rnd.uniform(7, 24), rnd.uniform(12, 34); h = rnd.uniform(3, 15); k = rnd.uniform(.35, 1.15)
    tin = rnd.uniform(60, 82); ax = Vector([rnd.uniform(-1, 1) for _ in range(3)]).normalized(); av = rnd.uniform(1, 4)
    out_a, out_v, up = rnd.random()*TAU, rnd.uniform(26, 62), rnd.uniform(14, 48)
    def fn(f, a0=a0, r0=r0, t0=t0, h=h, k=k, tin=tin, ax=ax, av=av, oa=out_a, ov=out_v, up=up):
        spin = Quaternion(ax, av*f/30)
        if f < t0: return None
        if f < tin + 17:
            l = sm(seg(f, t0, t0+26)); s = seg(f, tin, tin+17)
            p = polar(r0, a0 + (f-t0)*.018 + 5.5*s**2, mix(-1.2, h, l) + .5*math.sin(f*.12+a0)); c = CORE.copy()
            p = Vector((p.x*(1-s**2), p.y*(1-s**2), mix(p.z, c.z, sm(s))))
            return S(p, spin, max(.03, k*l**.4*(1-s**3)), cmix(ROCK, EMBER, s), 1)
        t = (f-BOOM-1)/30
        if t < 0 or t > 1.9: return None
        p = CORE + polar(ov*t*(1-.18*t), oa, up*t - 32*t*t)
        if p.z < .5: p.z = .5
        return S(p, Quaternion(ax, av*5*t), max(.03, k*1.2*(1-seg(t, 1.2, 1.9))), cmix(CYAN, ROCK, t*1.6), 1)
    obj(f"Debris_{i+1:02d}", f"Rock{i % 3 + 1}", fn, "Rock")

# ---------------- lightning
def bolt(name, v, t, p, q, w, c, life=5):
    d = q - p; L = d.length; rot = align(d) @ rz(rnd.random()*6)
    obj(name, f"Bolt{v}", lambda f: None if not t <= f < t+life else S(p, rot, (L*w, L*w, L), c, (1, .25, .95, .5, .15, .1)[int(f-t)]))
for i in range(15):
    t = 58 + int(i*2.5); bolt(f"BoltCharge_{i+1:02d}", i % 4 + 1, t, CORE + polar(3, i), polar(rnd.uniform(8, 23), i*2.4, .2), rnd.uniform(.7, 1.1), GOLD if i % 2 else HOT)
for i in range(16):
    t = BOOM + 3 + int(i*3.3); a = i*2.2; r = rnd.uniform(16, 32)
    bolt(f"BoltNova_{i+1:02d}", i % 4 + 1, t, polar(2, a, rnd.uniform(18, 55)), polar(r, a + rnd.uniform(-.5, .5), .3), rnd.uniform(.7, 1.2), WHITE if i % 3 == 0 else CYAN)

# ---------------- silence, glint
obj("Glint", "Star", lambda f: None if not 100 <= f < BOOM+6 else S(CORE, None, (mix(.5, 13, seg(f, 101, BOOM)**2) if f < BOOM else mix(26, 58, out(seg(f, BOOM, BOOM+6)))), WHITE, 1 if f < BOOM+1 else 1-seg(f, BOOM+1, BOOM+6)), billboard=True)
obj("Seed", "Sphere", lambda f: None if not 99 <= f <= BOOM else S(CORE, None, .45 + .25*math.sin(f*3), WHITE, 1))

# ---------------- detonation
B = BOOM
def expand(t0, dur, r0, r1, c0, c1, a0=1, p=(0, 0, 0), q=None, z=None, pw=3, spin=0):
    def fn(f):
        if not t0 <= f < t0+dur: return None
        t = seg(f, t0, t0+dur); r = mix(r0, r1, out(t, pw)); return S(p, (q or Quaternion()) @ rz(spin*t), r if z is None else (r, r, z), cmix(c0, c1, t*1.6), a0*(1-t**1.6))
    return fn
obj("Flash", "Sphere", expand(B, 7, 5, 22, WHITE, CYAN, .9, CORE, pw=2))
obj("Dome", "Sphere", expand(B+1, 24, 6, 50, CYAN, DEEP, .22, (0, 0, 2)))
obj("Lattice_Dome", "Lattice", expand(B+1, 26, 6, 52, CYAN, DEEP, .75, (0, 0, 2), spin=.5))
obj("Burst_1", "Burst", expand(B, 14, 8, 60, CYAN, AZURE, 1, CORE, pw=4))
obj("Burst_2", "Burst", expand(B+3, 20, 5, 44, HOT, AMBER, 1, CORE, rz(1.1), pw=3))
obj("Shock_Ground1", "ShockA", expand(B, 26, 5, 78, CYAN, DEEP, 1, (0, 0, .8), z=20, spin=.4))
obj("Shock_Ground2", "ShockB", expand(B+5, 32, 4, 60, CYAN, DEEP, 1, (0, 0, 1), z=20, spin=-.5))
obj("Shock_Ground3", "ShockA", expand(B+24, 32, 4, 66, WHITE, AZURE, .9, (0, 0, .9), rz(2), z=20))
obj("Shock_Gold", "ShockB", expand(B+2, 22, 6, 50, HOT, EMBER, 1, (0, 0, 1.4), rz(1), z=20))
for i, (x, y, dl) in enumerate(((.42, .25, 0), (-.5, .35, 2), (.15, -.75, 4))):
    obj(f"Shock_Air{i+1}", "ShockB", expand(B+dl, 20, 4, 48, WHITE, (CYAN, GOLD, AZURE)[i], 1, CORE, Euler((x, y, i)).to_quaternion(), z=14))
for i, (r, c, dl, h) in enumerate(((21, CYAN, 1, 17), (13, WHITE, 3, 24), (27, DEEP, 5, 11))):
    obj(f"Petals_{i+1}", "Petals", lambda f, r=r, c=c, dl=dl, h=h, i=i: None if not B+dl <= f < B+dl+24 else (lambda t: S((0, 0, 0), rz(i*.7+.5*t), (mix(3, r, out(t)),)*2 + (max(.1, h*math.sin(math.pi*min(1, .15+t**.55*.85))),), cmix(WHITE, c, t*6), .9*(1-t**1.5)))(seg(f, B+dl, B+dl+24)))
for i, (t0, sz) in enumerate(((B, 40), (B+2, 30), (B+3, 46), (B+6, 36))):
    q = Euler((rnd.uniform(-.5, .5), rnd.uniform(-.5, .5), i*1.6)).to_quaternion()
    obj(f"NovaSlash_{i+1}", "Slash", lambda f, t=t0, q=q, z=sz, i=i: None if not t <= f < t+15 else S(CORE, q @ rz((f-t)*.3), (mix(10, z, out(seg(f, t, t+15))),)*2 + (30,), (WHITE, CYAN, GOLD, CYAN)[i], 1-seg(f, t+3, t+15)))

def beam(f, r):     # pillar radius envelope
    if f < B: return 0
    k = back(seg(f, B, B+9), 5)*(1 - .35*sm(seg(f, B+12, B+50)))*(1-sm(seg(f, B+54, B+80)))
    return r*k*(1 + .09*math.sin(f*2.6) + .05*math.sin(f*4.1))
H = lambda f: mix(12, 190, out(seg(f, B-1, B+7), 2))
for n, r, c, a in (("Core", 2.1, WHITE, 1), ("Mid", 3.9, CYAN, .38), ("Outer", 6.6, AZURE, .16)):
    obj(f"Pillar_{n}", "Pillar", lambda f, r=r, c=c, a=a: None if beam(f, r) < .03 else S((0, 0, 0), rz(f*.1), (beam(f, r), beam(f, r), H(f)), c, a))
for i, (r, sp, c) in enumerate(((9.5, 4.5, CYAN), (12.5, -3.1, GOLD))):
    obj(f"Helix_{i+1}", "Helix", lambda f, r=r, sp=sp, c=c: None if not B+2 <= f < B+78 else S((0, 0, 0), rz(sp*f/30), (max(.1, r*back(seg(f, B+2, B+16))*(1+.8*seg(f, B+50, B+78)**2)),)*2 + (mix(8, 130, out(seg(f, B+2, B+20))),), c, min(1, 1.6*(1-seg(f, B+44, B+78)))))
for i in range(5):
    t0, per = B+4+i*5, 24
    def fn(f, t0=t0, i=i):
        if f < t0 or f >= B+82: return None
        n = int((f-t0)//per); u = (f-t0)/per - n
        if t0 + n*per > B+60: return None
        return S((0, 0, -10+95*u), rz(i*1.3+n), (7.5+2.5*(i % 2), 7.5+2.5*(i % 2), 48), (WHITE, CYAN, HOT)[i % 3], math.sin(math.pi*u)**.6)
    obj(f"Streaks_{i+1}", "Streaks", fn)
for i, (z, k, me, c, sp) in enumerate(((9, 1.15, "RuneInner", WHITE, 2), (22, 1.0, "RuneStar", CYAN, -1.5), (38, .8, "RuneOuter", AZURE, 1.2), (56, 1.0, "RuneStar", CYAN, -1), (78, .9, "RuneOuter", GOLD, .8))):
    t0 = B+5+i*4
    obj(f"Halo_{i+1}", me, lambda f, t0=t0, z=z, k=k, c=c, sp=sp: None if not t0 <= f < B+80 else S((0, 0, z+2*math.sin(f*.07)), rz(sp*f/30 + 3*(1-out(seg(f, t0, t0+18)))), (max(.02, k*back(seg(f, t0, t0+11), 2.6)*(1+.5*seg(f, B+56, B+80)**2)),)*2 + (2.5,), cmix(WHITE, c, seg(f, t0, t0+10)), 1-seg(f, B+54+z*.12, B+80)))
obj("Cracks", "Cracks", lambda f: None if f < B+1 else S((0, 0, .12), None, (mix(.15, 1.25, out(seg(f, B+1, B+10))),)*2 + (1,), cmix(cmix(WHITE, CYAN, seg(f, B+6, B+24)), DEEP, seg(f, B+45, B+90)), (1-.25*(.5+.5*math.sin(f*.8)))*(1-seg(f, B+62, B+102))))
obj("Rune_Nova", "RuneOuter", lambda f: None if f < B+4 else S((0, 0, .3), rz(-f*.02), (1.5*back(seg(f, B+4, B+16)),)*2 + (1,), cmix(WHITE, CYAN, seg(f, B+8, B+26)), min(1, seg(f, B+4, B+8))*(1-seg(f, B+60, B+95))))

n = 0
for ring, (r, cnt, hh) in enumerate(((13.5, 9, 8), (21.5, 13, 11.5), (31, 16, 15))):
    for i in range(cnt):
        a = TAU*(i + rnd.uniform(-.25, .25))/cnt + ring*.4; rr = r + rnd.uniform(-1.5, 1.5); h = hh*rnd.uniform(.6, 1.25)
        tilt = math.radians(rnd.uniform(16, 38)); q = align(polar(math.sin(tilt), a, math.cos(tilt))) @ rz(rnd.random()*6); t0 = B+2+ring*3.5+rnd.uniform(0, 2.5); te = B+66+rnd.uniform(0, 20)
        n += 1; v = n % 3 + 1
        def fn(f, c, p=polar(rr, a, -.4), h=h, q=q, t0=t0, te=te):
            if f < t0 or f > te+14: return None
            g = back(seg(f, t0, t0+7), 2.8); e = seg(f, te, te+14); w = h*(1-e)
            return S(p + Vector((0, 0, 7*e*e)), q, (max(.02, w), max(.02, w), max(.02, h*g*(1-.6*e))), c(f), 1-e)
        obj(f"Crystal_{n:02d}", f"Crystal{v}", lambda f, fn=fn: fn(f, lambda f: OBSIDIAN), "Obsidian")
        obj(f"CrystalEdge_{n:02d}", f"CrystalEdge{v}", lambda f, fn=fn, t0=t0: fn(f, lambda f: cmix(WHITE, CYAN if t0 % 1 > .22 else GOLD, seg(f, t0+4, t0+16))))

# ---------------- preview-only sparks (ParticleEmitters do this job in Roblox)
def spark(name, fn): obj(name, "Spark", fn, preview=True)
for i in range(110):
    t0 = rnd.uniform(36, 88); d = Vector([rnd.gauss(0, 1) for _ in range(3)]).normalized(); d.z = abs(d.z)*.9 - .25; R = rnd.uniform(18, 34); L = rnd.uniform(10, 15)
    def fn(f, t0=t0, d=d, R=R, L=L):
        if not t0 <= f < t0+L: return None
        t = seg(f, t0, t0+L); return S(CORE + rz(1.5*t*t) @ d*R*(1-t*t)*.98, align(rz(1.5*t*t) @ d), (.8, .8, 1+2.5*t), GOLD, sm(min(1, t*3)))
    spark(f"In_{i:03d}", fn)
for i in range(190):
    a, el, v = rnd.random()*TAU, rnd.uniform(-.15, 1.3), rnd.uniform(25, 95); L = rnd.uniform(18, 52); d = Vector((math.cos(a)*math.cos(el), math.sin(a)*math.cos(el), math.sin(el)))
    def fn(f, d=d, v=v, L=L, i=i):
        t = (f-B)/30
        if t < 0 or f > B+L: return None
        dr = (1-math.exp(-2.2*t))/2.2; p = CORE + d*v*dr*1.6 - Vector((0, 0, 9*t*t)); vel = d*v*math.exp(-2.2*t)*1.6 - Vector((0, 0, 18*t))
        if p.z < .1: return None
        return S(p, align(vel), (1.5, 1.5, .8+vel.length*.05), (WHITE, CYAN, GOLD)[i % 3], 1-seg(f, B+L*.6, B+L))
    spark(f"Out_{i:03d}", fn)
for i in range(110):
    t0, r, a = rnd.uniform(B+16, B+72), rnd.uniform(3, 36), rnd.random()*TAU; L, up = rnd.uniform(24, 42), rnd.uniform(8, 22)
    spark(f"Rise_{i:03d}", lambda f, t0=t0, r=r, a=a, L=L, up=up, i=i: None if not t0 <= f < t0+L or f > 207 else S(polar(r, a + .02*(f-t0), up*(f-t0)/30), None, (1.3, 1.3, 1.3), CYAN if i % 4 else GOLD, math.sin(math.pi*seg(f, t0, t0+L))))

# ------------------------------------------------------------------ bake
def lin(c): return [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c]
F = list(range(1, END+1))
def bake(o, chans):
    act = bpy.data.actions.new(o.name); o.animation_data_create().action = act
    slot = act.slots.new("OBJECT", o.name); o.animation_data.action_slot = slot
    bag = act.layers.new("L").strips.new(type="KEYFRAME").channelbag(slot, ensure=True)
    for path, arr in chans.items():
        for i in range(arr.shape[1]):
            y = arr[:, i]; keep = np.ones(len(y), bool)
            keep[1:-1] = ~((np.abs(y[1:-1]-y[:-2]) < 1e-6) & (np.abs(y[1:-1]-y[2:]) < 1e-6))   # drop flat runs
            x, y = np.array(F)[keep], y[keep]
            fc = bag.fcurves.new(path, index=i); fc.keyframe_points.add(len(x))
            fc.keyframe_points.foreach_set("co", np.stack([x, y], 1).ravel().astype("f"))
            fc.keyframe_points.foreach_set("interpolation", [1]*len(x)); fc.update()

cams = [cam_state(f) for f in F]
bake(CAM, {"location": np.array([p[:] for p, q in cams]), "rotation_quaternion": np.array([q[:] for p, q in cams])})
for o, fn, bb in OBJ:
    st = [fn(f) for f in F]; live = [i for i, s in enumerate(st) if s]
    assert live, o.name
    P, Q, K, C = [], [], [], []; prev = None
    for i, s in enumerate(st):
        vis = s is not None
        if not vis: s = st[min(live, key=lambda j: abs(j-i))]
        q = s.q
        if bb:
            z = (cams[i][0] - s.p).normalized(); x = Vector((0, 0, 1)).cross(z).normalized(); q = Matrix((x, z.cross(x), z)).transposed().to_quaternion()
        if prev and prev.dot(q) < 0: q = -q
        prev = q; P.append(s.p[:]); Q.append(q[:]); K.append(s.k[:] if vis else (.001,)*3); C.append(lin(s.c) + [s.a if vis else 0])
    bake(o, {"location": np.array(P), "rotation_quaternion": np.array(Q), "scale": np.array(K), "color": np.array(C)})
    hid = np.array([[0. if s else 1.] for s in st]); bake_h = {"hide_render": hid}
    bag = o.animation_data.action.layers[0].strips[0].channelbag(o.animation_data.action_slot)
    fc = bag.fcurves.new("hide_render"); prevh = None
    for f, h in zip(F, hid[:, 0]):
        if h != prevh: k = fc.keyframe_points.insert(f, h); k.interpolation = "CONSTANT"; prevh = h

# ------------------------------------------------------------------ stage, lights, render
gm = bpy.data.meshes.new("Ground"); gm.from_pydata([(-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)], [], [(0, 1, 2, 3)])
ma = bpy.data.materials.new("Ground"); ma.use_nodes = True; nt = ma.node_tree; bs = nt.nodes["Principled BSDF"]
bs.inputs["Base Color"].default_value = (.022, .024, .032, 1)
no, rp, bp = nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeMapRange"), nt.nodes.new("ShaderNodeBump")
co = nt.nodes.new("ShaderNodeNewGeometry"); nt.links.new(co.outputs["Position"], no.inputs["Vector"]); no.inputs["Scale"].default_value = .16; no.inputs["Detail"].default_value = 8
rp.inputs["To Min"].default_value, rp.inputs["To Max"].default_value = .12, .6
nt.links.new(no.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], bs.inputs["Roughness"]); bp.inputs["Strength"].default_value = .35
nt.links.new(no.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], bs.inputs["Normal"])
gm.materials.append(ma); go = bpy.data.objects.new("Ground", gm); sc.collection.objects.link(go)
w = bpy.data.worlds.new("World"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.002, .003, .008, 1)
Ld = bpy.data.lights.new("BlastLight", "POINT"); Ld.shadow_soft_size = 4; Lo = bpy.data.objects.new("BlastLight", Ld); Lo.location = (0, 0, 20); sc.collection.objects.link(Lo)
for f, e, c in ((1, 0, AMBER), (30, 4e3, AMBER), (94, 3e4, GOLD), (102, 0, WHITE), (105, 2e3, WHITE), (107, 6e5, WHITE), (116, 1.6e5, CYAN), (160, 6e4, CYAN), (195, 0, AZURE)):
    Ld.energy = e; Ld.color = lin(c); Ld.keyframe_insert("energy", frame=f); Ld.keyframe_insert("color", frame=f)

r = sc.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = 1280, 720; r.use_persistent_data = True; r.use_motion_blur = True; r.motion_blur_shutter = .45
cy = sc.cycles; cy.samples = 10; cy.use_adaptive_sampling = False; cy.use_denoising = True; cy.max_bounces = 3; cy.diffuse_bounces = 1; cy.glossy_bounces = 2; cy.transparent_max_bounces = 14; cy.sample_clamp_indirect = 4; cy.caustics_reflective = cy.caustics_refractive = False
sc.view_settings.view_transform = "Standard"
sc.use_nodes = True; nt = sc.node_tree; nt.nodes.clear(); rl, gl, cp = nt.nodes.new("CompositorNodeRLayers"), nt.nodes.new("CompositorNodeGlare"), nt.nodes.new("CompositorNodeComposite")
gl.glare_type = "BLOOM"
for k, v in (("Threshold", .9), ("Strength", .38), ("Size", .55), ("Smoothness", .3)):
    gl.inputs[k].default_value = v
nt.links.new(rl.outputs[0], gl.inputs["Image"]); nt.links.new(gl.outputs[0], cp.inputs[0])
r.image_settings.file_format = "PNG"
for n, f in (("Runes ignite", 1), ("Singularity", 34), ("Collapse", 94), ("DETONATION", B), ("Dissolve", B+62)): sc.timeline_markers.new(n, frame=f)
sc.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
print("OBJECTS", len(OBJ), "roblox", len(col["Roblox"].objects), {k: sum(len(p.vertices)-2 for p in v.polygons) for k, v in MESH.items() if "|" not in k})
