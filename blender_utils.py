"""Blender utility functions for Gundam model generation (background-mode safe)."""
import bpy, bmesh as _bmesh, math, os

# ── Colour palette ─────────────────────────────────────────────
C = {
    'white':     (0.90, 0.90, 0.90, 1), 'off_white':  (0.85, 0.85, 0.78, 1),
    'lt_blue':   (0.28, 0.48, 0.72, 1), 'blue':       (0.14, 0.28, 0.65, 1),
    'dk_blue':   (0.06, 0.12, 0.40, 1), 'navy':       (0.04, 0.08, 0.28, 1),
    'yellow':    (0.95, 0.82, 0.06, 1), 'gold':       (0.78, 0.62, 0.06, 1),
    'red':       (0.78, 0.10, 0.10, 1), 'dk_red':     (0.48, 0.04, 0.04, 1),
    'grey':      (0.45, 0.45, 0.45, 1), 'lt_grey':    (0.72, 0.72, 0.72, 1),
    'dk_grey':   (0.18, 0.18, 0.18, 1), 'black':      (0.04, 0.04, 0.04, 1),
    'charcoal':  (0.10, 0.10, 0.12, 1), 'steel':      (0.55, 0.60, 0.65, 1),
    'olive':     (0.22, 0.30, 0.12, 1), 'dk_olive':   (0.14, 0.20, 0.07, 1),
    'green':     (0.10, 0.32, 0.10, 1), 'dk_green':   (0.06, 0.20, 0.06, 1),
    'teal':      (0.08, 0.40, 0.38, 1), 'cyan':       (0.06, 0.62, 0.76, 1),
    'purple':    (0.28, 0.06, 0.42, 1), 'dk_purple':  (0.16, 0.04, 0.26, 1),
    'maroon':    (0.42, 0.04, 0.10, 1), 'brown':      (0.35, 0.20, 0.08, 1),
    'orange':    (0.85, 0.40, 0.04, 1), 'rust':       (0.55, 0.22, 0.04, 1),
    'sand':      (0.72, 0.65, 0.44, 1), 'cream':      (0.94, 0.90, 0.76, 1),
    'pink':      (0.90, 0.55, 0.55, 1), 'lime':       (0.55, 0.85, 0.10, 1),
}

_mats = {}
def _mat(key):
    if key in _mats:
        return _mats[key]
    m = bpy.data.materials.new(name=key)
    m.use_nodes = True
    ns = m.node_tree.nodes
    ns.clear()
    b = ns.new('ShaderNodeBsdfPrincipled')
    o = ns.new('ShaderNodeOutputMaterial')
    m.node_tree.links.new(b.outputs['BSDF'], o.inputs['Surface'])
    b.inputs['Base Color'].default_value = C.get(key, (0.5,0.5,0.5,1))
    b.inputs['Metallic'].default_value   = 0.30
    b.inputs['Roughness'].default_value  = 0.48
    _mats[key] = m
    return m

def _setmat(obj, key):
    m = _mat(key)
    if obj.data.materials: obj.data.materials[0] = m
    else:                   obj.data.materials.append(m)

def _bevel(obj, w, segs=3):
    mod = obj.modifiers.new("Bev", 'BEVEL')
    mod.width = w; mod.segments = segs
    mod.limit_method = 'ANGLE'; mod.angle_limit = math.radians(55)

def _subdiv(obj, levels=1):
    mod = obj.modifiers.new("Sub", 'SUBSURF')
    mod.levels = levels; mod.render_levels = levels

# ── Primitives ─────────────────────────────────────────────────
# All positions: x=left/right  z=height(up)  y=front/back

def box(x, z, y, w, h, d, col='grey', bw=None, rot=(0, 0, 0), sd=1):
    """Bevelled+subdivided box. sd=subdivision level (0=off)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z), rotation=rot)
    o = bpy.context.active_object
    o.scale = (w, d, h)
    bpy.ops.object.transform_apply(scale=True)
    bevel_w = bw if bw is not None else min(w, d, h) * 0.045
    _bevel(o, bevel_w)
    if sd > 0:
        _subdiv(o, sd)
    _setmat(o, col)
    return o

def panel_cut(obj, z_world, thickness=0.038):
    """Boolean-cut a horizontal panel line groove across obj at world-Z height."""
    bb = [obj.matrix_world @ __import__('mathutils').Vector(v)
          for v in obj.bound_box]
    xs = [v.x for v in bb]; ys = [v.y for v in bb]
    cx = (max(xs)+min(xs))/2; cy = (max(ys)+min(ys))/2
    w  = (max(xs)-min(xs))*1.10
    d  = (max(ys)-min(ys))*1.10
    bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, cy, z_world))
    cut = bpy.context.active_object
    cut.scale = (w, d, thickness)
    bpy.ops.object.transform_apply(scale=True)
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True); bpy.context.view_layer.objects.active = obj
    for mod in list(obj.modifiers):
        try: bpy.ops.object.modifier_apply(modifier=mod.name)
        except Exception: pass
    mod = obj.modifiers.new("PL", 'BOOLEAN')
    mod.operation = 'DIFFERENCE'; mod.object = cut
    try: bpy.ops.object.modifier_apply(modifier="PL")
    except Exception: pass
    bpy.data.objects.remove(cut, do_unlink=True)
    return obj

def cyl(x, z, y, r, h, col='grey', axis='Z', segs=16):
    """Cylinder centred at (x, z, y), axis along 'Z','X','Y'."""
    rot = {'Z':(0,0,0), 'X':(0,math.pi/2,0), 'Y':(math.pi/2,0,0)}[axis]
    bpy.ops.mesh.primitive_cylinder_add(vertices=segs, radius=r, depth=h,
                                        location=(x, y, z), rotation=rot)
    o = bpy.context.active_object
    _setmat(o, col)
    return o

def sph(x, z, y, r, col='grey'):
    """UV sphere centred at (x, z, y)."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8,
                                         radius=r, location=(x, y, z))
    o = bpy.context.active_object
    bpy.ops.object.shade_smooth()
    _setmat(o, col)
    return o

def cone_z(x, z, y, r, h, col='grey', segs=12):
    """Cone, base centred at (x,z,y), tip pointing +Z."""
    bpy.ops.mesh.primitive_cone_add(vertices=segs, radius1=r, radius2=0,
                                    depth=h, location=(x, y, z + h/2))
    o = bpy.context.active_object
    _setmat(o, col)
    return o

def cone_neg_z(x, z, y, r, h, col='grey', segs=12):
    """Cone tip pointing −Z (spike hanging down)."""
    bpy.ops.mesh.primitive_cone_add(vertices=segs, radius1=r, radius2=0,
                                    depth=h, location=(x, y, z - h/2),
                                    rotation=(math.pi, 0, 0))
    o = bpy.context.active_object
    _setmat(o, col)
    return o

def _bmesh_obj(bm, name, x, z, y, col, bw=None):
    """Convert bmesh → Blender object at (x,z,y), apply bevel, set material."""
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    o.location = (x, y, z)   # Blender: X=x, Y=our_y, Z=our_z(height)
    if bw is None:
        bw = 0.04
    if bw > 0:
        mod = o.modifiers.new("Bev", 'BEVEL')
        mod.width = bw; mod.segments = 3
        mod.limit_method = 'ANGLE'; mod.angle_limit = math.radians(55)
        _subdiv(o, 1)
    _setmat(o, col)
    return o

def wedge(x, z, y, w_bot, w_top, h, d, col='grey', bw=None):
    """Tapered box: w_bot at bottom, w_top at top (both in X). Z-up."""
    bm = _bmesh.new()
    hh = h/2; hd = d/2
    v = [
        bm.verts.new((-w_bot/2, -hd, -hh)), bm.verts.new(( w_bot/2, -hd, -hh)),
        bm.verts.new(( w_bot/2,  hd, -hh)), bm.verts.new((-w_bot/2,  hd, -hh)),
        bm.verts.new((-w_top/2, -hd,  hh)), bm.verts.new(( w_top/2, -hd,  hh)),
        bm.verts.new(( w_top/2,  hd,  hh)), bm.verts.new((-w_top/2,  hd,  hh)),
    ]
    bm.faces.new([v[0], v[3], v[2], v[1]])
    bm.faces.new([v[4], v[5], v[6], v[7]])
    bm.faces.new([v[0], v[1], v[5], v[4]])
    bm.faces.new([v[2], v[3], v[7], v[6]])
    bm.faces.new([v[3], v[0], v[4], v[7]])
    bm.faces.new([v[1], v[2], v[6], v[5]])
    bw2 = bw if bw is not None else min(w_bot, w_top, h, d) * 0.04
    return _bmesh_obj(bm, "wedge", x, z, y, col, bw=bw2)

def vfin(x, z, y, base_w, height, thick, lean_x, col='yellow'):
    """Proper V-fin panel: base at (x,z,y), tip leans lean_x to the side."""
    bm = _bmesh.new()
    hd = thick / 2; hw = base_w / 2; tip = 0.06
    v = [
        bm.verts.new((-hw, -hd, 0)), bm.verts.new(( hw, -hd, 0)),
        bm.verts.new(( hw,  hd, 0)), bm.verts.new((-hw,  hd, 0)),
        bm.verts.new((lean_x - tip, -hd, height)),
        bm.verts.new((lean_x + tip, -hd, height)),
        bm.verts.new((lean_x + tip,  hd, height)),
        bm.verts.new((lean_x - tip,  hd, height)),
    ]
    bm.faces.new([v[0], v[3], v[2], v[1]])
    bm.faces.new([v[4], v[5], v[6], v[7]])
    bm.faces.new([v[0], v[1], v[5], v[4]])
    bm.faces.new([v[2], v[3], v[7], v[6]])
    bm.faces.new([v[3], v[0], v[4], v[7]])
    bm.faces.new([v[1], v[2], v[6], v[5]])
    return _bmesh_obj(bm, "vfin", x, z, y, col, bw=0.02)

# ── Export ─────────────────────────────────────────────────────
def export_ms(parts, name, out_dir):
    """Apply modifiers on every part, join, export OBJ, then delete."""
    valid = [p for p in parts if p and p.name in bpy.data.objects]
    if not valid:
        print(f"  SKIP  {name}")
        return

    for p in valid:
        bpy.ops.object.select_all(action='DESELECT')
        p.select_set(True)
        bpy.context.view_layer.objects.active = p
        for mod in list(p.modifiers):
            try: bpy.ops.object.modifier_apply(modifier=mod.name)
            except Exception: pass

    bpy.ops.object.select_all(action='DESELECT')
    for p in valid: p.select_set(True)
    bpy.context.view_layer.objects.active = valid[0]
    if len(valid) > 1:
        bpy.ops.object.join()
    joined = bpy.context.active_object
    joined.name = name

    os.makedirs(out_dir, exist_ok=True)
    fp = os.path.join(out_dir, f"{name}.obj")
    bpy.ops.object.select_all(action='DESELECT')
    joined.select_set(True)
    bpy.ops.wm.obj_export(filepath=fp, export_selected_objects=True,
                          export_materials=True, path_mode='COPY')
    bpy.ops.object.delete()
    print(f"  ✓ {name}")
