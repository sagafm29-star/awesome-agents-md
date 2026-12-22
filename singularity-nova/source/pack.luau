-- lune run pack.luau <data.json> <out.rbxm>   : bundles scripts + baked data into one Roblox model file
local fs, roblox, serde, process = require("@lune/fs"), require("@lune/roblox"), require("@lune/serde"), require("@lune/process")
local Instance, Vector3, CFrame, Color3, Enum = roblox.Instance, roblox.Vector3, roblox.CFrame, roblox.Color3, roblox.Enum
local data = serde.decode("json", fs.readFile(process.args[1]))
local here = "source/roblox/"

local function make(class, name, parent, source)
	local i = Instance.new(class)
	i.Name = name
	if source then i.Source = source end
	i.Parent = parent
	return i
end
local model = make("Model", "SingularityNova")
for k, v in { AutoLoop = true, NightMode = true, Scale = 1, SoundId = "" } do model:SetAttribute(k, v) end
local pad = make("Part", "Origin", model)
pad.Size, pad.CFrame, pad.Anchored, pad.CanCollide = Vector3.new(4, 0.2, 4), CFrame.new(0, 0.5, 0), true, false
pad.Transparency, pad.Color, pad.Material = 0.6, Color3.fromRGB(90, 240, 255), Enum.Material.Neon
model.PrimaryPart = pad
local demo = make("Script", "Demo", model, fs.readFile(here .. "Demo.client.luau"))
demo.RunContext = Enum.RunContext.Client
local module = make("ModuleScript", "SingularityNova", model, fs.readFile(here .. "SingularityNova.luau"))
local folder = make("Folder", "Data", module)

local out = { "-- Baked from Blender by export_roblox.py. { name, mesh, material, billboard, keys }", `return \{ fps = {data.fps}, frames = {data.frames}, objects = \{` }
for _, o in data.objects do table.insert(out, `\{ "{o.n}", "{o.m}", "{o.t}", {o.bb}, "{o.k}" },`) end
table.insert(out, "} }")
make("ModuleScript", "Animation", folder, table.concat(out, "\n"))

local names = {}
for n in data.meshes do table.insert(names, n) end
table.sort(names)
local chunk, size, index = {}, 0, 0
local function flush()
	if #chunk == 0 then return end
	index += 1
	make("ModuleScript", `Meshes{index}`, folder, "-- Blender geometry (int16 vertices + uint16 triangles, base64)\nreturn {\n" .. table.concat(chunk, "\n") .. "\n}")
	chunk, size = {}, 0
end
for _, n in names do
	local m = data.meshes[n]
	if size + #m.b > 150000 then flush() end
	table.insert(chunk, `{n} = \{ size = \{ {table.concat(m.size, ", ")} }, data = "{m.b}" },`)
	size += #m.b
end
flush()
folder:SetAttribute("MeshModules", index)
for _, m in folder:GetChildren() do assert(#m.Source < 199000, m.Name .. " exceeds the script size limit"); print(m.Name, #m.Source) end
fs.writeFile(process.args[2], roblox.serializeModel({ model }))
print("wrote", process.args[2])
