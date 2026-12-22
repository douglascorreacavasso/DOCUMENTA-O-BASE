extends SceneTree

var results: Dictionary = {}
var root_fixture: Node3D

func _initialize() -> void:
	call_deferred("run")

func test(id: String, ok: bool) -> void:
	if results.has(id):
		push_error("Duplicate operation receipt: " + id)
		quit(2)
	results[id] = {"passou": ok, "verificacoes": 1}
	print(("PASS " if ok else "FAIL ") + id)

func v3(a: Vector3,b: Vector3) -> bool:
	return a.is_equal_approx(b)

func n(a: float,b: float) -> bool:
	return absf(a-b) < 0.0001

func lote_cenas() -> void:
	var pai := Node3D.new()
	pai.name = "GrupoA"
	pai.position = Vector3(3,0,0)
	root_fixture.add_child(pai)
	pai.owner = root_fixture
	var destino := Node3D.new()
	destino.name = "GrupoB"
	destino.position = Vector3(-2,2,0)
	root_fixture.add_child(destino)
	destino.owner = root_fixture
	var peca := Node3D.new()
	peca.name = "Bloco"
	pai.add_child(peca)
	test("scene.add-child",peca.get_parent() == pai and pai.get_child_count() == 1)
	test("scene.node-path",root_fixture.get_node("GrupoA/Bloco") == peca)
	pai.add_to_group("qa_blocos")
	test("scene.group",pai in get_nodes_in_group("qa_blocos"))
	root_fixture.move_child(destino,0)
	test("scene.reorder",destino.get_index() == 0 and pai.get_index() == 1)
	peca.owner = root_fixture
	var adorno := Node3D.new()
	adorno.name = "Preview"
	peca.add_child(adorno)
	var pack := PackedScene.new()
	var packed_ok := pack.pack(root_fixture) == OK
	var inst := pack.instantiate() if packed_ok else null
	test("scene.ownership",inst != null and inst.has_node("GrupoA/Bloco") and not inst.has_node("GrupoA/Bloco/Preview"))
	test("scene.pack-instance",inst != null and inst != root_fixture and inst.get_child_count() == 2)
	if inst != null:
		inst.free()
	peca.position = Vector3(1,4,0)
	var mundo := peca.global_position
	peca.reparent(destino,true)
	test("scene.reparent-preserve-world",peca.get_parent() == destino and v3(peca.global_position,mundo) and v3(peca.position,Vector3(6,2,0)))
	var local := peca.position
	peca.reparent(pai,false)
	test("scene.reparent-preserve-local",peca.get_parent() == pai and v3(peca.position,local) and not v3(peca.global_position,mundo))
	var cp := peca.duplicate()
	test("scene.duplicate",cp != peca and cp.get_child_count() == 1 and cp.get_parent() == null)
	cp.free()
	pai.remove_child(peca)
	test("scene.remove-child",peca.get_parent() == null and pai.get_child_count() == 0 and is_instance_valid(peca))
	peca.free()

func lote_transform() -> void:
	var p := Node3D.new()
	root_fixture.add_child(p)
	var c := Node3D.new()
	p.add_child(c)
	p.position = Vector3(5,2,0)
	p.rotation.y = PI/2
	p.scale = Vector3(2,2,2)
	c.position = Vector3(1,0,0)
	var m := p.global_transform
	test("transform.translate-local",v3(c.to_global(Vector3.ZERO),Vector3(5,2,-2)))
	test("transform.compose",c.global_transform.is_equal_approx(m*c.transform))
	var v := Vector3(.23,2.5,-.45)
	test("transform.local-global-roundtrip",v3(c.to_local(c.to_global(v)),v))
	var r := Node3D.new()
	root_fixture.add_child(r)
	r.rotate_y(PI/2)
	test("transform.rotate-axis",v3(r.basis*Vector3.RIGHT,Vector3(0,0,-1)))
	r.scale = Vector3(2,3,4)
	test("transform.scale",v3(r.scale,Vector3(2,3,4)))
	var affine := Transform3D(Basis.from_scale(Vector3(2,3,4)),Vector3(1,2,3))
	test("transform.affine-inverse",v3(affine.affine_inverse()*(affine*v),v))
	test("snap.grid-nearest",n(snappedf(.62,.25),.5) and n(snappedf(-.14,.25),-.25))
	test("snap.zero-noop",n(snappedf(.62,0),.62))
	var bv := Vector3(.64,-.61,2.35)
	test("snap.vector-grid",v3(bv.snapped(Vector3(.25,.25,1)),Vector3(.75,-.5,2)))
	r.position = Vector3(1,1,0)
	r.scale = Vector3.ONE
	r.look_at(Vector3(3,1,0),Vector3.UP)
	test("transform.look-at",v3(-r.global_basis.z,Vector3.RIGHT))
	var seg := Geometry3D.get_closest_point_to_segment(Vector3(3,1,0),Vector3.ZERO,Vector3(2,0,0))
	test("geometry.closest-segment",v3(seg,Vector3(2,0,0)))
	var bb := AABB(Vector3.ZERO,Vector3(2,2,2))
	test("geometry.aabb-overlap",bb.intersects(AABB(Vector3.ONE,Vector3.ONE)) and not bb.intersects(AABB(Vector3(4,4,4),Vector3.ONE)))

func run() -> void:
	var version := Engine.get_version_info()
	test("runtime.source-revision",str(version.get("hash"))=="6b1d9928daae3867beddb1110a99468b4b09cf34")
	root_fixture=Node3D.new()
	root_fixture.name="Fixture"
	root.add_child(root_fixture)
	lote_cenas()
	lote_transform()
	var arquivo := FileAccess.open("res://recibo-a.json",FileAccess.WRITE)
	if arquivo == null:
		quit(2)
		return
	arquivo.store_string(JSON.stringify({"engine":version.get("string"),"revisao":version.get("hash"),"casos":results},"\t"))
	arquivo.close()
	var erros := 0
	for caso in results.values():
		if not caso.passou:
			erros += 1
	print("LOTE-A TOTAL=" + str(results.size()) + " FALHAS=" + str(erros))
	root_fixture.queue_free()
	quit(1 if erros else 0)

