"""Small helpers shared by the build scripts (load an STL into manifold3d, save it back)."""
import numpy as np, trimesh, manifold3d as mf


def load(path):
    t = trimesh.load(path)
    return mf.Manifold(mf.Mesh64(vert_properties=np.ascontiguousarray(t.vertices, np.float64),
                                 tri_verts=np.ascontiguousarray(t.faces, np.uint64)))


def save(M, path):
    o = M.to_mesh64()
    t = trimesh.Trimesh(np.asarray(o.vert_properties)[:, :3], np.asarray(o.tri_verts), process=False)
    t.export(path)
    check = trimesh.load(path)
    print(f"  -> {path}  watertight={check.is_watertight}  size={np.round(check.extents, 1).tolist()} mm")
    return check.is_watertight


def box(x0, x1, y0, y1, z0, z1):
    return mf.Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


F32 = lambda a: float(np.float32(a))   # match float32 coordinates of the source STL (avoids slivers)
