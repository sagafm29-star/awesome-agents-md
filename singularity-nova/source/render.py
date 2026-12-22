"""blender -b scene.blend -P render.py -- <outdir> <scale%> <samples> f1,f2,... | start:step"""
import bpy, sys, os
o, pc, sp, fr = sys.argv[sys.argv.index("--")+1:]
s = bpy.context.scene; s.render.resolution_percentage = int(pc); s.cycles.samples = int(sp)
fs = [int(x) for x in fr.split(",")] if ":" not in fr else range(int(fr.split(":")[0]), s.frame_end+1, int(fr.split(":")[1]))
for f in fs:
    p = f"{o}/f{f:04d}.png"
    if os.path.exists(p): continue
    s.frame_set(f); s.render.filepath = p; bpy.ops.render.render(write_still=True)
