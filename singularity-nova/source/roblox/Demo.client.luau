--!strict
-- Plays the effect where this model stands: once on start, then whenever you press F.
-- Model attributes: AutoLoop, NightMode, Scale, SoundId. Delete this script when you use the module yourself.
local UserInputService = game:GetService("UserInputService")
local Lighting = game:GetService("Lighting")
local Workspace = game:GetService("Workspace")

local model = script.Parent :: Model
local pad = model:WaitForChild("Origin") :: Part
local Nova = require(model:WaitForChild("SingularityNova")) :: any

if model:GetAttribute("NightMode") then
	Lighting.ClockTime = 0
	Lighting.Brightness = 1
	Lighting.Ambient = Color3.fromRGB(28, 30, 44)
	Lighting.OutdoorAmbient = Color3.fromRGB(28, 30, 44)
end

local function groundPoint(): Vector3
	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { model }
	local hit = Workspace:Raycast(pad.Position + Vector3.new(0, 5, 0), Vector3.new(0, -500, 0), params)
	return if hit then hit.Position else pad.Position
end

local current: any = nil
local function play()
	if current and current.Playing then
		return
	end
	current = Nova.play(CFrame.new(groundPoint()), {
		Scale = model:GetAttribute("Scale"),
		SoundId = model:GetAttribute("SoundId"),
	})
end

UserInputService.InputBegan:Connect(function(input, typing)
	if not typing and input.KeyCode == Enum.KeyCode.F then
		play()
	end
end)

Nova.preload()
task.wait(2)
play()
while true do
	task.wait(1)
	if model:GetAttribute("AutoLoop") and not current.Playing then
		task.wait(1.5)
		play()
	end
end
