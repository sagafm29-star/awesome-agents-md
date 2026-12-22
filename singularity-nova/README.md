# Singularity Nova

A 7-second ultimate-ability VFX. It is animated in Blender and plays in Roblox Studio from one drag-in file.
Runes ignite, a black hole forms and swallows debris, everything collapses into silence, then it detonates
into a sky pillar, shockwaves and a ring of erupting crystals.

## Put it in Roblox Studio

**Quickest:** open `SingularityNova_Demo.rbxl` in Studio and press **Play**. To add the effect to your own place:

1. Open a place (a Baseplate works well).
2. In the Explorer, right-click **Workspace**, choose **Insert > Import Roblox Model** (or **Insert from File**), and pick `SingularityNova.rbxm`.
   Dragging the file into the viewport also works.
3. Press **Play**. It runs after about 2 seconds and then loops. Press **F** to replay it.

The effect plays on the ground under the small cyan `Origin` pad, so move the model to move the effect.

If only particles show up, read the warning in the Output window. If it is about permissions, turn on **Experience Settings > Security > Allow Mesh / Image APIs** and press Play again.

Attributes on the model:

| Attribute | What it does |
|---|---|
| `Scale` | Size. 1 is about 60 studs across; 0.4 suits a normal ability |
| `AutoLoop` | Replays forever. Turn off to use only F |
| `NightMode` | Makes the demo place dark so the glow reads |
| `SoundId` | Upload `SingularityNova.ogg` to Roblox and paste its `rbxassetid://...` here |

## Use it in your own game

Move the `SingularityNova` ModuleScript to ReplicatedStorage, delete the `Demo` script, and call it from a LocalScript:

```lua
local Nova = require(game.ReplicatedStorage.SingularityNova)
Nova.preload() -- call while loading to avoid a hitch on first use

local fx = Nova.play(CFrame.new(0, 0, 0), { Scale = 0.5 })
task.wait(Nova.IMPACT_TIME) -- 3.5 s: the explosion
```

It is client side only. For multiplayer, fire a RemoteEvent to all clients, let each one call `Nova.play`,
and do the damage on the server after `Nova.IMPACT_TIME`.

### Before you publish

The meshes are built at runtime, which published games only allow with **Allow Mesh / Image APIs** turned on.
To avoid that, import `SingularityNova_meshes.fbx` with Studio's 3D Importer, then put the resulting MeshParts
in a Folder named `UploadedMeshes` inside the `SingularityNova` module. Keep the mesh names. The module uses them automatically.

## Files

| File | |
|---|---|
| `SingularityNova.rbxm` | The Roblox model |
| `SingularityNova_Demo.rbxl` | A ready-to-play place with the effect in it |
| `SingularityNova.blend` | Blender 4.5 scene (camera, lights, 610 animated objects) |
| `SingularityNova.mp4` | Blender render |
| `SingularityNova.ogg` | Synced sound |
| `SingularityNova_meshes.fbx` | Meshes for uploading |
| `source/` | Scripts that generate all of the above |

## Rebuild after changing the animation

```bash
blender -b --factory-startup -P source/build_scene.py -- SingularityNova.blend
mkdir -p build && blender -b SingularityNova.blend -P source/export_roblox.py -- build
lune run source/pack.luau build/data.json SingularityNova.rbxm
lune run source/make_place.luau SingularityNova.rbxm SingularityNova_Demo.rbxl
```

If you only changed the scripts in `source/roblox/`, you don't need Blender:

```bash
lune run source/update_scripts.luau SingularityNova.rbxm
lune run source/make_place.luau SingularityNova.rbxm SingularityNova_Demo.rbxl
```
