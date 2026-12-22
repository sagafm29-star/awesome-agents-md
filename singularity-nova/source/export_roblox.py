"""blender -b nova.blend -P export_roblox.py -- <outdir>
Reads the baked scene, writes meshes + key-reduced animation as base64 blobs (data.json) and meshes.fbx.
Blender Z-up (x,y,z) -> Roblox Y-up (x,z,-y). Mesh vertices are centred on their bounding box.
"""
import bpy, sys, json, base64, struct
import numpy as np
from mathutils import Matrix, Quaternion
OUT = sys.argv[sys.argv.index("--")+1]
sc = bpy.context.scene; F = range(sc.frame_start, sc.frame_end+1)
C = Matrix(((1, 0, 0), (0, 0, 1), (0, -1, 0)))
objs = sorted(bpy.data.collections["Roblox"].objects, key=lambda o: o.name)
srgb = lambda x: 12.92*x if x <= .0031308 else 1.055*x**(1/2.4)-.055

meshes, info = {}, {}
for o in objs:
    n = o["mesh"]
    if n in meshes: continue
    me = o.data; me.calc_loop_triangles()
    v = np.array([C @ x.co for x in me.vertices]); t = np.array([x.vertices[:] for x in me.loop_triangles])
    lo, hi = v.min(0), v.max(0); c, size = (lo+hi)/2, np.maximum(hi-lo, 1e-4)
    q = np.round((v-c)/size*65534).astype("<i2")          # -0.5..0.5 -> int16
    blob = struct.pack("<HH", len(v), len(t)) + q.tobytes() + t.astype("<u2").tobytes()
    meshes[n] = dict(b=base64.b64encode(blob).decode(), size=[round(float(x), 5) for x in size], tris=len(t)); info[n] = (c, size)

raw = {o.name: [] for o in objs}
for f in F:
    sc.frame_set(f)
    for o in objs:
        p, q, s = o.location, o.rotation_quaternion, o.scale
        c, size = info[o["mesh"]]; R = C @ q.to_matrix() @ C.transposed(); k = np.array((s.x, s.z, s.y))
        pos = np.array(C @ p) + np.array(R) @ (c*k); Q = R.to_quaternion(); a = o.color[3]
        raw[o.name].append([*pos, *(size*k), Q.x, Q.y, Q.z, Q.w, *(srgb(max(0, x)) for x in o.color[:3]), a])

tol = np.array([.04]*3 + [.05]*3 + [.004]*4 + [.02]*3 + [.02])
def lerp(a, b, t):
    r = a + (b-a)*t; r[6:10] /= np.linalg.norm(r[6:10]); return r
objects = []; nk = 0
for o in objs:
    A = np.array(raw[o.name]); live = np.where(A[:, 13] > .004)[0]
    for i in range(1, len(A)):
        if A[i, 6:10] @ A[i-1, 6:10] < 0: A[i, 6:10] *= -1
    # visible spans, each reduced on its own so nothing smears across a gap
    spans = np.split(live, np.where(np.diff(live) > 1)[0]+1); keys = []
    for sp in spans:
        a, b = sp[0], sp[-1]; out = [a]; i = a
        while i < b:
            j = i+1
            while j < b and j-i < 60 and all((np.abs(lerp(A[i], A[j+1], (m-i)/(j+1-i)) - A[m]) <= tol*(1 + (np.abs(A[m]) > 20)*(np.arange(14) < 6)*2)).all() for m in range(i+1, j+1)): j += 1
            out.append(j); i = j
        keys.append([(k, A[k]) for k in out])
    blob = struct.pack("<B", len(keys))
    for ks in keys:
        blob += struct.pack("<B", len(ks)); nk += len(ks)
        for f, r in ks:
            blob += struct.pack("<B3h3H4h4B", f+1, *[int(round(x*100)) for x in r[:3]], *[int(min(65535, max(1, round(x*100)))) for x in r[3:6]],
                                *[int(round(max(-1, min(1, x))*32767)) for x in r[6:10]], *[int(round(max(0, min(1, x))*255)) for x in r[10:14]])
    objects.append(dict(n=o.name, m=o["mesh"], t=o["material"], bb=bool(o["billboard"]), k=base64.b64encode(blob).decode()))
json.dump(dict(meshes=meshes, objects=objects, frames=len(F), fps=sc.render.fps), open(OUT+"/data.json", "w"))
json.dump({k: np.array(v).round(4).tolist() for k, v in raw.items()}, open(OUT+"/truth.json", "w"))
print("KEYS", nk, "of", len(objs)*len(F), "mesh b64", sum(len(m["b"]) for m in meshes.values()), "anim b64", sum(len(o["k"]) for o in objects))
peak = max((sum(meshes[o["mesh"]]["tris"] for o in objs if raw[o.name][i][13] > .004), i+1) for i in range(len(F))); print("PEAK TRIS", peak)

# mesh library for people who want real uploaded meshes instead of runtime ones
bpy.ops.object.select_all(action="DESELECT"); seen = {}
sc.frame_set(1)
for o in objs: o.name = "FX_"+o.name     # free the plain names for the library meshes
for o in objs:
    if o["mesh"] in seen: continue
    n = bpy.data.objects.new("LIB_"+o["mesh"], o.data.copy()); n.name = o["mesh"]; n.data.materials.clear(); sc.collection.objects.link(n); n.select_set(True); seen[o["mesh"]] = n
bpy.ops.export_scene.fbx(filepath=OUT+"/meshes.fbx", use_selection=True, bake_anim=False, axis_forward="-Z", axis_up="Y", bake_space_transform=True, object_types={"MESH"})
