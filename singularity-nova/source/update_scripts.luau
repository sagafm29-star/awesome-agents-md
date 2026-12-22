-- lune run source/update_scripts.luau <model.rbxm>  : puts the current source/roblox scripts into an existing model.
-- Use it after editing only the Luau code; it needs no Blender. Run make_place.luau afterwards.
local fs, roblox, process = require("@lune/fs"), require("@lune/roblox"), require("@lune/process")
local model = roblox.deserializeModel(fs.readFile(process.args[1]))[1]
local module = model:FindFirstChild("SingularityNova")
model:FindFirstChild("Demo").Source = fs.readFile("source/roblox/Demo.client.luau")
module.Source = fs.readFile("source/roblox/SingularityNova.luau")
local data, count = module:FindFirstChild("Data"), 0
while data:FindFirstChild(`Meshes{count + 1}`) do count += 1 end
data:SetAttribute("MeshModules", count)
fs.writeFile(process.args[1], roblox.serializeModel({ model }))
print("updated", process.args[1], count, "mesh modules")
