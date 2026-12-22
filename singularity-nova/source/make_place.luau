-- lune run source/make_place.luau <model.rbxm> <out.rbxl>  : baseplate + spawn + the effect, ready to open and Play
local fs, roblox, process = require("@lune/fs"), require("@lune/roblox"), require("@lune/process")
local Vector3, CFrame, Color3, Enum = roblox.Vector3, roblox.CFrame, roblox.Color3, roblox.Enum
local game = roblox.Instance.new("DataModel")
local workspace = game:GetService("Workspace")
local function part(class, name, size, cf, color)
	local p = roblox.Instance.new(class)
	p.Name, p.Size, p.CFrame, p.Color, p.Anchored = name, size, cf, color, true
	p.TopSurface, p.BottomSurface = Enum.SurfaceType.Smooth, Enum.SurfaceType.Smooth
	p.Parent = workspace
	return p
end
part("Part", "Baseplate", Vector3.new(1024, 16, 1024), CFrame.new(0, -8, 0), Color3.fromRGB(38, 40, 48)).Material = Enum.Material.SmoothPlastic
part("SpawnLocation", "SpawnLocation", Vector3.new(8, 1, 8), CFrame.new(0, 0.5, 75), Color3.fromRGB(70, 74, 88)) -- faces the effect
for _, i in roblox.deserializeModel(fs.readFile(process.args[1])) do i.Parent = workspace end
fs.writeFile(process.args[2], roblox.serializePlace(game))
local check = roblox.deserializePlace(fs.readFile(process.args[2])):GetService("Workspace")
for _, i in check:GetChildren() do print(i.ClassName, i.Name, #i:GetDescendants()) end
