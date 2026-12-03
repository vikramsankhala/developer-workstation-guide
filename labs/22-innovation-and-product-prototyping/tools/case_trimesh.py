import trimesh
b=trimesh.creation.box((60,40,20))
print(b.is_watertight, b.volume, b.extents.tolist())
