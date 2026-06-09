"""Primitive shape building utilities for Gundam 3D model generation."""
import trimesh
import numpy as np


def T(x=0, y=0, z=0):
    """Translation matrix."""
    m = np.eye(4)
    m[:3, 3] = [x, y, z]
    return m

def Rx(deg):
    return trimesh.transformations.rotation_matrix(np.radians(deg), [1, 0, 0])

def Ry(deg):
    return trimesh.transformations.rotation_matrix(np.radians(deg), [0, 1, 0])

def Rz(deg):
    return trimesh.transformations.rotation_matrix(np.radians(deg), [0, 0, 1])

def box(w, h, d, pos=(0, 0, 0), rot=None):
    m = trimesh.creation.box(extents=[w, h, d])
    if rot is not None:
        m.apply_transform(rot)
    m.apply_transform(T(*pos))
    return m

def cyl(r, h, pos=(0, 0, 0), rot=None, sections=16):
    """Cylinder along Y axis by default."""
    m = trimesh.creation.cylinder(radius=r, height=h, sections=sections)
    m.apply_transform(Rx(90))  # Z-axis → Y-axis
    if rot is not None:
        m.apply_transform(rot)
    m.apply_transform(T(*pos))
    return m

def cyl_z(r, h, pos=(0, 0, 0), rot=None, sections=16):
    """Cylinder along Z axis."""
    m = trimesh.creation.cylinder(radius=r, height=h, sections=sections)
    if rot is not None:
        m.apply_transform(rot)
    m.apply_transform(T(*pos))
    return m

def sphere(r, pos=(0, 0, 0), subdivisions=2):
    m = trimesh.creation.icosphere(subdivisions=subdivisions, radius=r)
    m.apply_transform(T(*pos))
    return m

def cone(r, h, pos=(0, 0, 0), rot=None, sections=12):
    """Cone tip pointing in +Y by default."""
    m = trimesh.creation.cone(radius=r, height=h, sections=sections)
    m.apply_transform(Rx(90))  # tip toward +Y
    if rot is not None:
        m.apply_transform(rot)
    m.apply_transform(T(*pos))
    return m

def cone_z(r, h, pos=(0, 0, 0), rot=None, sections=12):
    """Cone tip pointing in +Z."""
    m = trimesh.creation.cone(radius=r, height=h, sections=sections)
    if rot is not None:
        m.apply_transform(rot)
    m.apply_transform(T(*pos))
    return m

def combine(*meshes):
    valid = [m for m in meshes if m is not None and len(m.faces) > 0]
    if not valid:
        return trimesh.creation.box([0.01, 0.01, 0.01])
    return trimesh.util.concatenate(valid)

def save(mesh, path):
    mesh.export(path)
    print(f"  Saved: {path}")
