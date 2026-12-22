extends SceneTree

var results: Dictionary={}
var w: Node3D

func _initialize() -> void:
	call_deferred("run")
func test(id:String, ok:bool) -> void:
	if results.has(id):
		quit(2)
	results[id]={"passou":ok,"verificacoes":1}
	print(("PASS " if ok else "FAIL ")+id)
func n(a:float,b:float) -> bool:
	return absf(a-b)<.0001

func lote_assets() -> void:
	var surf:=SurfaceTool.new()
	surf.begin(Mesh.PRIMITIVE_TRIANGLES)
	surf.set_uv(Vector2.ZERO)
	surf.add_vertex(Vector3.ZERO)
	surf.set_uv(Vector2.RIGHT)
	surf.add_vertex(Vector3(2,0,0))
	surf.set_uv(Vector2.DOWN)
	surf.add_vertex(Vector3(0,3,0))
	surf.add_index(0)
	surf.add_index(1)
	surf.add_index(2)
	surf.generate_normals()
	var mesh:=surf.commit()
	var a:=mesh.surface_get_arrays(0)
	test("mesh.indexed-surface",mesh.get_surface_count()==1 and a[Mesh.ARRAY_VERTEX].size()==3 and a[Mesh.ARRAY_INDEX].size()==3)
	test("mesh.vertex-uv",a[Mesh.ARRAY_TEX_UV][0]==Vector2.ZERO and a[Mesh.ARRAY_TEX_UV][1]==Vector2.RIGHT and a[Mesh.ARRAY_TEX_UV][2]==Vector2.DOWN)
	test("mesh.generate-normals",a[Mesh.ARRAY_NORMAL].size()==3 and n(a[Mesh.ARRAY_NORMAL][0].length(),1) and a[Mesh.ARRAY_NORMAL][0].is_equal_approx(a[Mesh.ARRAY_NORMAL][2]))
	print("QA_BOUNDS ",mesh.get_aabb().position," ",mesh.get_aabb().size)
	test("mesh.local-bounds",mesh.get_aabb().position==Vector3.ZERO and n(mesh.get_aabb().size.x,2) and n(mesh.get_aabb().size.y,3) and absf(mesh.get_aabb().size.z-.00001)<.00000001)
	var img:=Image.create_empty(4,4,false,Image.FORMAT_RGBA8)
	img.fill(Color.BLACK)
	img.set_pixel(1,2,Color(0,1,0,1))
	test("texture.pixel-edit",img.get_pixel(1,2).is_equal_approx(Color(0,1,0,1)) and img.get_pixel(2,1).is_equal_approx(Color.BLACK))
	test("texture.mipmaps",img.generate_mipmaps()==OK and img.get_mipmap_count()==2)
	var tex:=ImageTexture.create_from_image(img)
	test("texture.image-resource",tex.get_width()==4 and tex.get_height()==4)
	var mat:=StandardMaterial3D.new()
	mat.albedo_color=Color(.2,.4,.7)
	mat.roughness=.37
	mat.metallic=.6
	mat.albedo_texture=tex
	test("material.pbr-parameters",n(mat.roughness,.37) and n(mat.metallic,.6) and mat.albedo_texture==tex)
	mesh.surface_set_material(0,mat)
	test("material.bind-surface",mesh.surface_get_material(0)==mat)
	var holder:=Node3D.new()
	holder.name="AssetFixture"
	w.add_child(holder)
	var item:=MeshInstance3D.new()
	item.name="Bloco"
	item.mesh=mesh
	holder.add_child(item)
	item.owner=holder
	var ts:PackedScene=PackedScene.new()
	var saved:=ts.pack(holder)==OK and ResourceSaver.save(ts,"res://qa-b-persistencia.tscn")==OK
	var loaded:=ResourceLoader.load("res://qa-b-persistencia.tscn","PackedScene",ResourceLoader.CACHE_MODE_IGNORE) as PackedScene if saved else null
	var reopened:=loaded.instantiate() if loaded!=null else null
	var m2:=reopened.get_node_or_null("Bloco") as MeshInstance3D if reopened!=null else null
	test("resource.save-load",m2!=null and n(m2.mesh.surface_get_material(0).roughness,.37))
	if reopened!=null:
		reopened.free()
	var gd:=GLTFDocument.new()
	var state:=GLTFState.new()
	var path:="res://qa-b.glb"
	var ok_write:=gd.append_from_scene(holder,state)==OK and gd.write_to_filesystem(state,path)==OK
	var magic:=FileAccess.open(path,FileAccess.READ) if ok_write else null
	test("gltf.export-glb",magic!=null and magic.get_32()==0x46546C67)
	if magic!=null:
		magic.close()
	var load_state:=GLTFState.new()
	var ok_read:=ok_write and gd.append_from_file(path,load_state)==OK
	var recon:=gd.generate_scene(load_state) if ok_read else null
	var found:=recon.find_child("Bloco",true,false) as MeshInstance3D if recon!=null else null
	test("gltf.import-glb",found!=null and found.mesh.get_surface_count()==1)
	if recon!=null:
		recon.free()

func lote_camera() -> void:
	var cam:=Camera3D.new()
	w.add_child(cam)
	cam.position=Vector3(0,1,4)
	cam.look_at(Vector3.ZERO,Vector3.UP)
	cam.make_current()
	test("camera.set-active",root.get_camera_3d()==cam)
	var center:=root.get_visible_rect().size/2
	var ray:=cam.project_ray_normal(center)
	test("camera.ray-projection",ray.dot(-cam.global_basis.z)>.9999)
	test("camera.screen-projection",cam.unproject_position(Vector3.ZERO).distance_to(center)<.25 and not cam.is_position_behind(Vector3.ZERO))
	cam.projection=Camera3D.PROJECTION_ORTHOGONAL
	cam.size=6
	var ra:=cam.project_ray_normal(center+Vector2(50,25))
	var rb:=cam.project_ray_normal(center-Vector2(50,25))
	test("camera.orthographic-parallel",ra.dot(rb)>.9999)
	var light:=OmniLight3D.new()
	w.add_child(light)
	light.omni_range=7
	light.light_energy=2
	light.shadow_enabled=true
	test("light.omni-parameters",n(light.omni_range,7) and n(light.light_energy,2) and light.shadow_enabled)

func lote_anim() -> void:
	var alvo:=Node3D.new()
	alvo.name="BlocoAnimado"
	w.add_child(alvo)
	var player:=AnimationPlayer.new()
	w.add_child(player)
	var anim:=Animation.new()
	anim.length=1.0
	var track:=anim.add_track(Animation.TYPE_VALUE)
	anim.track_set_path(track,NodePath("BlocoAnimado:position:x"))
	anim.track_insert_key(track,0,0.0)
	anim.track_insert_key(track,1,10.0)
	test("animation.insert-keys",anim.track_get_key_count(track)==2 and n(anim.track_get_key_time(track,1),1))
	anim.track_set_interpolation_type(track,Animation.INTERPOLATION_LINEAR)
	test("animation.linear-interpolation",n(anim.value_track_interpolate(track,.25),2.5))
	anim.track_set_interpolation_type(track,Animation.INTERPOLATION_NEAREST)
	test("animation.nearest-interpolation",n(anim.value_track_interpolate(track,.25),0))
	anim.track_set_interpolation_type(track,Animation.INTERPOLATION_LINEAR)
	anim.track_set_key_time(track,1,.8)
	test("animation.key-retime",n(anim.track_get_key_time(track,1),.8) and n(anim.value_track_interpolate(track,.4),5))
	var lib:=AnimationLibrary.new()
	lib.add_animation("movimento",anim)
	player.add_animation_library("",lib)
	test("animation.library",player.has_animation("movimento") and player.get_animation("movimento")==anim)
	player.play("movimento")
	player.seek(.4,true)
	player.advance(0)
	test("animation.seek-timeline",n(player.current_animation_position,.4) and n(alvo.position.x,5))

func lote_outros() -> void:
	var panel:=Control.new()
	root.add_child(panel)
	panel.size=Vector2(240,120)
	var follow:=Control.new()
	panel.add_child(follow)
	follow.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	var bar:=HBoxContainer.new()
	panel.add_child(bar)
	bar.size=Vector2(240,45)
	bar.add_theme_constant_override("separation",9)
	var one:=Control.new()
	one.custom_minimum_size=Vector2(48,24)
	var two:=Control.new()
	two.custom_minimum_size=Vector2(70,24)
	bar.add_child(one)
	bar.add_child(two)
	await process_frame
	await process_frame
	test("ui.full-rect-anchors",follow.position.is_equal_approx(Vector2.ZERO) and follow.size.is_equal_approx(panel.size))
	test("ui.minimum-size",two.get_combined_minimum_size().is_equal_approx(Vector2(70,24)))
	test("ui.hbox-separation",n(two.position.x-one.position.x-one.size.x,9))
	var body:=StaticBody3D.new()
	body.collision_layer=4
	var collider:=CollisionShape3D.new()
	collider.shape=BoxShape3D.new()
	body.add_child(collider)
	w.add_child(body)
	test("physics.collision-layer-bit",body.get_collision_layer_value(3) and not body.get_collision_layer_value(2))
	await physics_frame
	await physics_frame
	var ds:=w.get_world_3d().direct_space_state
	var q:=PhysicsRayQueryParameters3D.create(Vector3(0,3,0),Vector3(0,-3,0),4)
	var hit:=ds.intersect_ray(q)
	test("physics.ray-hit-layer",hit.get("collider")==body and n(hit.position.y,.5))
	q.collision_mask=2
	test("physics.ray-excluded-layer",ds.intersect_ray(q).is_empty())
	var qs:=PhysicsShapeQueryParameters3D.new()
	qs.shape=SphereShape3D.new()
	qs.collision_mask=4
	test("physics.shape-overlap",ds.intersect_shape(qs).size()==1)
	var im:=Image.create_empty(16,16,false,Image.FORMAT_RGBA8)
	im.fill(Color.WHITE)
	var tiles:=TileSet.new()
	tiles.tile_size=Vector2i(16,16)
	var atlas:=TileSetAtlasSource.new()
	atlas.texture=ImageTexture.create_from_image(im)
	atlas.texture_region_size=Vector2i(16,16)
	var sid:=tiles.add_source(atlas)
	atlas.create_tile(Vector2i.ZERO)
	test("tile.atlas-cell",atlas.has_tile(Vector2i.ZERO) and tiles.has_source(sid))
	var layer:=TileMapLayer.new()
	layer.tile_set=tiles
	root.add_child(layer)
	var cel:=Vector2i(-2,3)
	layer.set_cell(cel,sid,Vector2i.ZERO,0)
	test("tile.set-cell",layer.get_cell_source_id(cel)==sid and layer.get_cell_atlas_coords(cel)==Vector2i.ZERO)
	test("tile.map-local-roundtrip",layer.local_to_map(layer.map_to_local(cel))==cel and layer.map_to_local(cel).is_equal_approx(Vector2(-24,56)))
	layer.set_cell(Vector2i(1,4),sid,Vector2i.ZERO,0)
	test("tile.used-rect",layer.get_used_rect()==Rect2i(-2,3,4,2))
	layer.erase_cell(cel)
	test("tile.erase-cell",layer.get_cell_source_id(cel)==-1 and layer.get_used_cells().size()==1)
	var before:=AudioServer.bus_count
	AudioServer.add_bus()
	var idx:=AudioServer.bus_count-1
	AudioServer.set_bus_name(idx,"QA-Tone")
	test("audio.add-bus",AudioServer.bus_count==before+1 and AudioServer.get_bus_index("QA-Tone")==idx)
	AudioServer.set_bus_volume_db(idx,-6.0205999)
	test("audio.gain-db",n(db_to_linear(AudioServer.get_bus_volume_db(idx)),.5))
	var wav:=AudioStreamWAV.new()
	wav.format=AudioStreamWAV.FORMAT_16_BITS
	wav.mix_rate=22050
	wav.stereo=false
	wav.data=PackedByteArray([0,0,0,0])
	var audio:=AudioStreamPlayer.new()
	root.add_child(audio)
	audio.stream=wav
	audio.bus= &"QA-Tone"
	test("audio.wav-duration",absf(wav.get_length()-(2.0/22050))<.0000001 and audio.stream==wav)
	test("audio.route-bus",audio.bus== &"QA-Tone" and not audio.playing)
	AudioServer.remove_bus(idx)
	test("audio.remove-bus",AudioServer.bus_count==before and AudioServer.get_bus_index("QA-Tone")==-1)
	panel.queue_free()
	layer.queue_free()
	audio.queue_free()

func run() -> void:
	w=Node3D.new()
	w.name="FixtureB"
	root.add_child(w)
	lote_assets()
	lote_camera()
	lote_anim()
	await lote_outros()
	var f:=FileAccess.open("res://recibo-b.json",FileAccess.WRITE)
	if f==null:
		quit(2)
		return
	f.store_string(JSON.stringify({"engine":Engine.get_version_info().get("string"),"revisao":Engine.get_version_info().get("hash"),"casos":results},"\t"))
	f.close()
	var errors:=0
	for r in results.values():
		if not r.passou:
			errors+=1
	print("LOTE-B TOTAL="+str(results.size())+" FALHAS="+str(errors))
	w.queue_free()
	quit(1 if errors else 0)

