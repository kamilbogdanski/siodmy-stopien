class_name Glowa
extends SkeletonModifier3D
## Obraca szyję i głowę w stronę tego, na co patrzy postać.

var kat := 0.0


func _process_modification() -> void:
	if absf(kat) < 0.01:
		return
	var s := get_skeleton()
	for q in [["Neck", 0.35], ["Head", 0.65]]:
		var i := s.find_bone(q[0])
		var g := s.get_bone_global_pose(i)
		g.basis = Basis(Vector3.UP, kat * q[1]) * g.basis
		s.set_bone_global_pose(i, g)
