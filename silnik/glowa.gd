class_name Glowa
extends SkeletonModifier3D
## Obraca szyję i głowę w stronę tego, na co patrzy postać, i dokłada oddech, przechył tułowia oraz kiwanie głową.

var kat := 0.0
var pochyl := 0.0     ## tułów do przodu
var bok := 0.0        ## tułów na bok
var kiw := 0.0        ## głowa do przodu
var wlaczone := true


func _process_modification() -> void:
	if not wlaczone:
		return
	_obroc("Spine1", Basis(Vector3.RIGHT, pochyl) * Basis(Vector3.BACK, bok))
	_obroc("Neck", Basis(Vector3.UP, kat * 0.35) * Basis(Vector3.RIGHT, kiw - pochyl * 0.7) * Basis(Vector3.BACK, -bok * 0.6))
	_obroc("Head", Basis(Vector3.UP, kat * 0.65))


func _obroc(kosc: String, o: Basis) -> void:
	var s := get_skeleton()
	var i := s.find_bone(kosc)
	var g := s.get_bone_global_pose(i)
	g.basis = o * g.basis
	s.set_bone_global_pose(i, g)
