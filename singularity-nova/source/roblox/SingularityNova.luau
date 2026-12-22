--!strict
--[[
	SINGULARITY NOVA  -  7 second ultimate-ability VFX, animated in Blender.

	Client side only (LocalScript, or Script with RunContext = Client):

		local Nova = require(path.to.SingularityNova)
		Nova.preload()                                -- optional: call early to avoid a hitch
		local fx = Nova.play(CFrame.new(0, 0, 0))     -- the CFrame is the point on the ground
		fx:Stop()                                     -- optional early cancel

	Nova.play(cframe, { Scale = 0.5, Speed = 1, ScreenEffects = true, SoundId = "rbxassetid://..." })
	Nova.IMPACT_TIME is the number of seconds from play() to the explosion: deal damage then.
]]

local AssetService = game:GetService("AssetService")
local EncodingService = game:GetService("EncodingService")
local Lighting = game:GetService("Lighting")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local Data = script:WaitForChild("Data")
local Anim = require(Data:WaitForChild("Animation")) :: any

local FPS: number, FRAMES: number = Anim.fps, Anim.frames
local BOOM = 106
local CORE = Vector3.new(0, 16, 0)
local ROW = 15 -- frame, pos3, size3, quat4, rgb3, alpha

export type Options = { Scale: number?, Speed: number?, ScreenEffects: boolean?, SoundId: string? }
type Item = { mesh: string, material: string, billboard: boolean, spans: { { number } } }
type PartSet = { folder: Folder, parts: { [number]: MeshPart } }

local Nova = {}
Nova.IMPACT_TIME = (BOOM - 1) / FPS
Nova.DURATION = FRAMES / FPS

---------------------------------------------------------------- decoding

local function decode(text: string): buffer
	return EncodingService:Base64Decode(buffer.fromstring(text))
end

local function decodeSpans(text: string): { { number } }
	local b, at = decode(text), 1
	local spans: { { number } } = {}
	for s = 1, buffer.readu8(b, 0) do
		local count = buffer.readu8(b, at)
		at += 1
		local rows: { number } = {}
		for _ = 1, count do
			table.insert(rows, buffer.readu8(b, at))
			for i = 0, 2 do
				table.insert(rows, buffer.readi16(b, at + 1 + i * 2) / 100)
			end
			for i = 0, 2 do
				table.insert(rows, buffer.readu16(b, at + 7 + i * 2) / 100)
			end
			for i = 0, 3 do
				table.insert(rows, buffer.readi16(b, at + 13 + i * 2) / 32767)
			end
			for i = 0, 3 do
				table.insert(rows, buffer.readu8(b, at + 21 + i) / 255)
			end
			at += 25
		end
		spans[s] = rows
	end
	return spans
end

local items: { Item } = {}
for i, o in Anim.objects do
	items[i] = { mesh = o[2], material = o[3], billboard = o[4], spans = decodeSpans(o[5]) }
end

---------------------------------------------------------------- meshes

local meshContent: { [string]: Content } = {}
local uploaded = script:FindFirstChild("UploadedMeshes")
local warned = false

local function buildMesh(entry: any): EditableMesh
	local b, size = decode(entry.data), Vector3.new(entry.size[1], entry.size[2], entry.size[3])
	local mesh = AssetService:CreateEditableMesh()
	local vertices, triangles = buffer.readu16(b, 0), buffer.readu16(b, 2)
	local ids: { number }, at = {}, 4
	for i = 1, vertices do
		ids[i] = mesh:AddVertex(
			Vector3.new(buffer.readi16(b, at), buffer.readi16(b, at + 2), buffer.readi16(b, at + 4)) / 65534 * size
		)
		at += 6
	end
	for _ = 1, triangles do
		mesh:AddTriangle(
			ids[buffer.readu16(b, at) + 1],
			ids[buffer.readu16(b, at + 2) + 1],
			ids[buffer.readu16(b, at + 4) + 1]
		)
		at += 6
	end
	return mesh
end

local function getContent(name: string): Content
	local found = meshContent[name]
	if found then
		return found
	end
	local custom = uploaded and uploaded:FindFirstChild(name, true)
	local content: Content
	if custom and custom:IsA("MeshPart") then
		content = custom.MeshContent
	else
		local source = nil
		-- the modules are large and can replicate after this script starts, so wait for each one
		for i = 1, Data:GetAttribute("MeshModules") :: number do
			source = source or (require(Data:WaitForChild("Meshes" .. i)) :: any)[name]
		end
		assert(source, "no mesh data for " .. name)
		content = Content.fromObject(buildMesh(source))
	end
	meshContent[name] = content
	return content
end

local function style(part: MeshPart, material: string)
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.DoubleSided = true
	part.Transparency = 1
	part.Material = if material == "Rock"
		then Enum.Material.Slate
		elseif material == "Obsidian" then Enum.Material.SmoothPlastic
		else Enum.Material.Neon
	if material == "Obsidian" then
		part.Reflectance = 0.15
	end
end

local pool: { PartSet } = {}

local function buildSet(): PartSet
	local folder = Instance.new("Folder")
	folder.Name = "SingularityNovaFX"
	local parts: { [number]: MeshPart } = {}
	local pending = #items
	for i, item in items do
		task.spawn(function()
			local ok, result = pcall(function(): MeshPart
				local part = AssetService:CreateMeshPartAsync(getContent(item.mesh), {
					CollisionFidelity = Enum.CollisionFidelity.Box,
					RenderFidelity = Enum.RenderFidelity.Precise,
				})
				style(part, item.material)
				part.Name = item.mesh
				part.Parent = folder
				return part
			end)
			if ok then
				parts[i] = result
			elseif not warned then
				warned = true
				warn(
					"[SingularityNova] Could not build some Blender meshes, so parts of the effect are missing. Reason: "
						.. tostring(result)
						.. " (If this is about permissions, turn on Experience Settings > Security > Allow Mesh / Image APIs.)"
				)
			end
			pending -= 1
		end)
		if i % 25 == 0 then
			task.wait()
		end
	end
	while pending > 0 do
		task.wait()
	end
	return { folder = folder, parts = parts }
end

local building = false
function Nova.preload()
	if building then
		while building do
			task.wait()
		end
	elseif #pool == 0 then
		building = true
		local ok, result = pcall(buildSet)
		building = false
		if not ok then
			error(result)
		end
		table.insert(pool, result)
	end
end

---------------------------------------------------------------- particles, light, screen

local function numbers(...: number): NumberSequence
	local args, keys = { ... }, {}
	for i = 1, #args, 2 do
		table.insert(keys, NumberSequenceKeypoint.new(args[i], args[i + 1]))
	end
	return NumberSequence.new(keys)
end

local SPARK = "rbxasset://textures/particles/sparkles_main.dds"
local SMOKE = "rbxasset://textures/particles/smoke_main.dds"
local GOLD, AMBER = Color3.fromRGB(255, 200, 90), Color3.fromRGB(255, 95, 15)
local CYAN, AZURE, WHITE = Color3.fromRGB(90, 240, 255), Color3.fromRGB(20, 120, 255), Color3.new(1, 1, 1)

local function anchor(name: string, parent: Instance, size: Vector3, cf: CFrame): Part
	local part = Instance.new("Part")
	part.Name = name
	part.Anchored = true
	part.CanCollide = false
	part.CanQuery = false
	part.CanTouch = false
	part.CastShadow = false
	part.Transparency = 1
	part.Size = size
	part.CFrame = cf
	part.Parent = parent
	return part
end

local function emitter(parent: Instance, props: { [string]: any }): ParticleEmitter
	local e = Instance.new("ParticleEmitter")
	e.Enabled = false
	e.LightEmission = 1
	e.LightInfluence = 0
	e.Texture = SPARK
	for key, value in props do
		(e :: any)[key] = value
	end
	e.Parent = parent
	return e
end

local function key(a: number, b: number, x: number): number
	return math.clamp((x - a) / (b - a), 0, 1)
end

type Rig = { update: (f: number) -> (), stop: () -> () }

local function buildRig(parent: Instance, base: CFrame, s: number, speed: number): Rig
	local core = anchor("Core", parent, Vector3.one * 52 * s, base * CFrame.new(CORE * s))
	local ground = anchor("Ground", parent, Vector3.new(46, 1, 46) * s, base * CFrame.new(0, s, 0))
	local center = Instance.new("Attachment")
	center.Parent = core

	local light = Instance.new("PointLight")
	light.Range = 60
	light.Brightness = 0
	light.Shadows = false
	light.Parent = center

	local inward = emitter(core, {
		Color = ColorSequence.new(GOLD, AMBER),
		Size = numbers(0, 0.2 * s, 0.3, 1.1 * s, 1, 0.1 * s),
		Transparency = numbers(0, 1, 0.2, 0, 1, 0),
		Lifetime = NumberRange.new(0.55, 0.75),
		Speed = NumberRange.new(30 * s, 38 * s),
		Shape = Enum.ParticleEmitterShape.Sphere,
		ShapeInOut = Enum.ParticleEmitterShapeInOut.Inward,
		ShapeStyle = Enum.ParticleEmitterShapeStyle.Surface,
		Orientation = Enum.ParticleOrientation.VelocityParallel,
		Squash = numbers(0, 1.5, 1, 2.5),
		Rate = 130,
	})
	local embers = emitter(ground, {
		Color = ColorSequence.new(GOLD, AMBER),
		Size = numbers(0, 0.7 * s, 1, 0),
		Lifetime = NumberRange.new(0.8, 1.6),
		Speed = NumberRange.new(6 * s, 16 * s),
		SpreadAngle = Vector2.new(12, 12),
		Rate = 60,
	})
	local sparks = emitter(center, {
		Color = ColorSequence.new(WHITE, CYAN),
		Size = numbers(0, 2.2 * s, 1, 0),
		Lifetime = NumberRange.new(0.5, 1.7),
		Speed = NumberRange.new(50 * s, 170 * s),
		SpreadAngle = Vector2.new(180, 180),
		Drag = 2.4,
		Acceleration = Vector3.new(0, -26 * s, 0),
		Orientation = Enum.ParticleOrientation.VelocityParallel,
		Squash = numbers(0, 2.4, 1, 1),
	})
	local goldSparks = emitter(center, {
		Color = ColorSequence.new(GOLD, AMBER),
		Size = numbers(0, 1.6 * s, 1, 0),
		Lifetime = NumberRange.new(0.8, 2.2),
		Speed = NumberRange.new(30 * s, 110 * s),
		SpreadAngle = Vector2.new(180, 180),
		Drag = 1.6,
		Acceleration = Vector3.new(0, -34 * s, 0),
		Orientation = Enum.ParticleOrientation.VelocityParallel,
		Squash = numbers(0, 2, 1, 1),
	})
	local dust = emitter(ground, {
		Texture = SMOKE,
		LightEmission = 0.35,
		Color = ColorSequence.new(Color3.fromRGB(120, 200, 235), Color3.fromRGB(35, 45, 75)),
		Size = numbers(0, 6 * s, 1, 22 * s),
		Transparency = numbers(0, 0.55, 0.3, 0.75, 1, 1),
		Lifetime = NumberRange.new(1.1, 2.1),
		Speed = NumberRange.new(35 * s, 65 * s),
		Drag = 2.2,
		Shape = Enum.ParticleEmitterShape.Cylinder,
		ShapeStyle = Enum.ParticleEmitterShapeStyle.Surface,
		RotSpeed = NumberRange.new(-60, 60),
		Rotation = NumberRange.new(0, 360),
	})
	local motes = emitter(ground, {
		Color = ColorSequence.new(CYAN, AZURE),
		Size = numbers(0, 0, 0.2, 0.9 * s, 1, 0),
		Lifetime = NumberRange.new(1, 2),
		Speed = NumberRange.new(10 * s, 30 * s),
		SpreadAngle = Vector2.new(8, 8),
		Rate = 90,
	})
	for _, e in { inward, embers, sparks, goldSparks, dust, motes } do
		e.TimeScale = math.clamp(speed, 0, 1)
	end

	local exploded = false
	return {
		update = function(f)
			embers.Enabled = f > 14 and f < 92
			inward.Enabled = f > 34 and f < 86
			motes.Enabled = f > BOOM + 10 and f < BOOM + 66
			if f >= BOOM and not exploded then
				exploded = true
				sparks:Emit(260)
				goldSparks:Emit(120)
				dust:Emit(70)
			end
			if f < BOOM then
				light.Color = AMBER:Lerp(GOLD, key(60, 96, f))
				light.Brightness = 5 * key(20, 94, f) * (1 - key(95, 102, f)) * (1 + 0.15 * math.sin(f * 1.7))
			else
				light.Color = WHITE:Lerp(CYAN, key(BOOM, BOOM + 14, f))
				light.Brightness = (6 + 24 * (1 - key(BOOM, BOOM + 14, f))) * (1 - key(BOOM + 58, BOOM + 90, f))
			end
		end,
		stop = function()
			for _, e in { inward, embers, sparks, goldSparks, dust, motes } do
				e.Enabled = false
				e:Clear()
			end
		end,
	}
end

local function buildScreen(base: CFrame, s: number): Rig
	local color = Instance.new("ColorCorrectionEffect")
	color.Name = "SingularityNovaColor"
	color.Parent = Lighting
	local bloom = Instance.new("BloomEffect")
	bloom.Name = "SingularityNovaBloom"
	bloom.Intensity = 0
	bloom.Size = 24
	bloom.Threshold = 1.4
	bloom.Parent = Lighting
	local kick = 0

	local function setKick(value: number)
		local camera = Workspace.CurrentCamera
		if camera then
			camera.FieldOfView += value - kick
			kick = value
		end
	end

	return {
		update = function(f)
			local camera = Workspace.CurrentCamera
			if not camera then
				return
			end
			-- everything on screen gets weaker with distance
			local near = 1 - key(120 * s, 420 * s, (camera.CFrame.Position - base.Position).Magnitude)
			local hush = key(94, 102, f) * (1 - key(BOOM - 1, BOOM, f)) -- the dark, silent beat
			local flash = if f >= BOOM then 1 - key(BOOM, BOOM + 9, f) else 0
			color.Brightness = near * (0.55 * flash - 0.22 * hush)
			color.Contrast = near * (0.12 * key(30, 90, f) * (1 - key(BOOM + 50, BOOM + 90, f)) + 0.2 * hush)
			color.Saturation = near * (0.15 * key(30, 90, f) * (1 - key(BOOM + 50, BOOM + 90, f)) - 0.7 * hush)
			bloom.Intensity = near * (0.5 * key(20, 60, f) + 0.9 * flash) * (1 - key(BOOM + 60, BOOM + 95, f))

			local after = math.max(0, f - BOOM)
			setKick(near * (-9 * key(40, 102, f) ^ 2 * (1 - key(BOOM, BOOM + 2, f))
				+ (if f >= BOOM then 16 * math.exp(-after / 9) else 0)))

			local shake = near * (0.35 * key(66, 98, f) * (if f < 102 then 1 else 0)
				+ (if f >= BOOM then 2.6 * math.exp(-after / 12) + 0.18 * (1 - key(BOOM + 40, BOOM + 70, f)) else 0))
			-- offset + roll only: these never alter the look direction, so the camera cannot drift
			camera.CFrame *= CFrame.new(
				math.noise(f * 0.9, 1) * shake * 1.6,
				math.noise(f * 0.9, 2) * shake * 1.6,
				0
			) * CFrame.Angles(0, 0, math.noise(f * 0.7, 3) * shake * 0.05)
		end,
		stop = function()
			setKick(0)
			color:Destroy()
			bloom:Destroy()
		end,
	}
end

---------------------------------------------------------------- playback

local function billboard(position: Vector3, eye: Vector3): CFrame
	local up = eye - position
	up = if up.Magnitude > 1e-3 then up.Unit else Vector3.zAxis
	local right = Vector3.yAxis:Cross(up)
	right = if right.Magnitude > 1e-3 then right.Unit else Vector3.xAxis
	return CFrame.fromMatrix(position, right, up)
end

local serial = 0

function Nova.play(where: CFrame | Vector3, options: Options?)
	local o: Options = options or {}
	local s, speed = o.Scale or 1, o.Speed or 1
	local base = if typeof(where) == "CFrame" then where else CFrame.new(where)
	local handle = { Playing = true }
	local cleanup: (() -> ())? = nil

	function handle.Stop(_self: any)
		handle.Playing = false
		if cleanup then
			local run = cleanup
			cleanup = nil
			run()
		end
	end

	task.spawn(function()
		if #pool == 0 then
			Nova.preload()
		end
		local set = table.remove(pool) or buildSet()
		if not handle.Playing then
			table.insert(pool, set)
			return
		end
		set.folder.Parent = Workspace

		local fx = Instance.new("Folder")
		fx.Name = "SingularityNovaParticles"
		fx.Parent = Workspace
		local rigs = { buildRig(fx, base, s, speed) }
		if o.ScreenEffects ~= false then
			table.insert(rigs, buildScreen(base, s))
		end
		if o.SoundId and o.SoundId ~= "" then
			local sound = Instance.new("Sound")
			sound.SoundId = o.SoundId
			sound.Volume = 1
			sound.PlaybackSpeed = speed
			sound.RollOffMaxDistance = 600 * s
			sound.Parent = fx:FindFirstChild("Core")
			sound:Play()
		end

		local cursor: { { span: number, row: number, shown: boolean } } = {}
		for i in items do
			cursor[i] = { span = 1, row = 0, shown = false }
		end
		serial += 1
		local binding = "SingularityNova" .. serial
		local started = os.clock()

		cleanup = function()
			RunService:UnbindFromRenderStep(binding)
			for _, rig in rigs do
				rig.stop()
			end
			for _, part in set.parts do
				part.Transparency = 1
			end
			fx:Destroy()
			set.folder.Parent = nil
			table.insert(pool, set)
		end

		local function step()
			local f = 1 + (os.clock() - started) * FPS * speed
			if f >= FRAMES + 1 then
				handle:Stop()
				return
			end
			local camera = Workspace.CurrentCamera
			local eye = if camera then camera.CFrame.Position else base.Position + Vector3.new(0, 20, 60)

			for i, part in set.parts do
				local item, c = items[i], cursor[i]
				local rows = item.spans[c.span]
				-- a span stays visible until the frame after its last key
				while rows and f >= rows[#rows - ROW + 1] + 1 do
					c.span += 1
					c.row = 0
					rows = item.spans[c.span]
				end
				if not rows or f < rows[1] then
					if c.shown then
						c.shown = false
						part.Transparency = 1
					end
					continue
				end
				c.shown = true
				while c.row + ROW < #rows and f >= rows[c.row + ROW + 1] do
					c.row += ROW
				end
				local a = c.row
				local b = if a + ROW < #rows then a + ROW else a
				local t = if b > a then (f - rows[a + 1]) / (rows[b + 1] - rows[a + 1]) else 0
				local function v(n: number): number
					return rows[a + n] + (rows[b + n] - rows[a + n]) * t
				end

				local position = Vector3.new(v(2), v(3), v(4)) * s
				if item.billboard then
					part.CFrame = billboard(base * position, eye)
				else
					local x, y, z, w = v(8), v(9), v(10), v(11)
					local m = math.sqrt(x * x + y * y + z * z + w * w)
					part.CFrame = base * CFrame.new(position.X, position.Y, position.Z, x / m, y / m, z / m, w / m)
				end
				part.Size = Vector3.new(v(5), v(6), v(7)) * s
				part.Color = Color3.new(v(12), v(13), v(14))
				part.Transparency = 1 - v(15)
			end
			for _, rig in rigs do
				rig.update(f)
			end
		end
		RunService:BindToRenderStep(binding, Enum.RenderPriority.Camera.Value + 1, step)
	end)

	return handle
end

return Nova
