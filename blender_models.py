"""
All Gundam model builders for Blender.
Coordinate system: X=left/right, Z=up, Y=front/back.
Every build_* function returns a list of Blender objects.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from blender_utils import box, cyl, sph, cone_z, cone_neg_z, wedge, vfin, panel_cut, _mat

PI = math.pi


# ═══════════════════════════════════════════════════════════════
#  SHARED HUMANOID BASE
# ═══════════════════════════════════════════════════════════════

def humanoid(
    # scale (total height)
    total_h=18.0,
    # torso
    torso_w=4.2, torso_h=4.0, torso_d=2.2,
    # head
    head_w=2.2, head_h=2.4, head_d=1.9,
    # shoulder pads  ← wide anime proportions
    spd_w=3.2, spd_h=1.9, spd_d=2.4,
    # arms
    uarm_r=0.68, uarm_h=3.0,
    larm_w=1.20, larm_h=2.6, larm_d=1.15,
    hand_w=1.00, hand_h=0.90, hand_d=0.80,
    # pelvis / hip
    hip_w=3.6, hip_h=1.8, hip_d=2.2,
    # legs
    uleg_w=1.70, uleg_h=4.2, uleg_d=1.90,
    lleg_w=1.48, lleg_h=3.8, lleg_d=2.10,
    foot_w=1.40, foot_h=1.00, foot_d=2.80,
    # colours
    main='white', accent='lt_blue', detail='yellow',
    dark='dk_grey', visor='cyan',
):
    """Return (parts_list, dim_dict) for a standard humanoid MS."""
    p = []
    foot_z   = foot_h / 2
    lleg_z   = foot_h + lleg_h / 2
    uleg_z   = foot_h + lleg_h + uleg_h / 2
    hip_z    = foot_h + lleg_h + uleg_h + hip_h / 2
    torso_z  = hip_z + hip_h / 2 + torso_h / 2
    neck_z   = torso_z + torso_h / 2
    head_z   = neck_z + head_h / 2
    head_top = head_z + head_h / 2
    spd_z    = torso_z + torso_h * 0.32
    arm_x    = torso_w / 2 + spd_w + uarm_r * 0.6
    spd_x    = torso_w / 2 + spd_w / 2
    leg_x    = hip_w * 0.35

    # --- feet ---
    p.append(box(-leg_x, foot_z,  0.30, foot_w*1.7, foot_h, foot_d,   main))
    p.append(box( leg_x, foot_z,  0.30, foot_w*1.7, foot_h, foot_d,   main))
    # toe cap
    p.append(box(-leg_x, foot_z+foot_h*0.20, -foot_d*0.52,
                  foot_w*1.5, foot_h*0.55, 0.20, main, bw=0.02))
    p.append(box( leg_x, foot_z+foot_h*0.20, -foot_d*0.52,
                  foot_w*1.5, foot_h*0.55, 0.20, main, bw=0.02))
    # --- lower legs (wedge: wider at knee, narrower at ankle) ---
    p.append(wedge(-leg_x, lleg_z, 0, lleg_w*1.18, lleg_w*0.72, lleg_h, lleg_d, main))
    p.append(wedge( leg_x, lleg_z, 0, lleg_w*1.18, lleg_w*0.72, lleg_h, lleg_d, main))
    # shin front plate (flat panel protruding forward)
    p.append(wedge(-leg_x, lleg_z+lleg_h*0.08, -lleg_d*0.55,
                   lleg_w*1.02, lleg_w*0.78, lleg_h*0.68, 0.26, main))
    p.append(wedge( leg_x, lleg_z+lleg_h*0.08, -lleg_d*0.55,
                   lleg_w*1.02, lleg_w*0.78, lleg_h*0.68, 0.26, main))
    # knee cap
    knee_z = foot_h + lleg_h
    p.append(box(-leg_x, knee_z+0.40, -lleg_d*0.56,
                  lleg_w*1.05, 0.80, 0.32, detail, bw=0.02))
    p.append(box( leg_x, knee_z+0.40, -lleg_d*0.56,
                  lleg_w*1.05, 0.80, 0.32, detail, bw=0.02))
    # --- upper legs (wedge: wider at hip, narrower at knee) ---
    p.append(wedge(-leg_x, uleg_z, 0, uleg_w*1.22, uleg_w*0.85, uleg_h, uleg_d, accent))
    p.append(wedge( leg_x, uleg_z, 0, uleg_w*1.22, uleg_w*0.85, uleg_h, uleg_d, accent))
    # thigh front armor plate
    p.append(wedge(-leg_x, uleg_z+uleg_h*0.15, -uleg_d*0.53,
                   uleg_w*1.02, uleg_w*0.78, uleg_h*0.60, 0.24, main))
    p.append(wedge( leg_x, uleg_z+uleg_h*0.15, -uleg_d*0.53,
                   uleg_w*1.02, uleg_w*0.78, uleg_h*0.60, 0.24, main))
    # --- hip ---
    p.append(box(0, hip_z, 0, hip_w, hip_h, hip_d, main))
    # front skirt flaps (2 panels)
    p.append(box(-leg_x*0.65, hip_z-hip_h*0.55, -hip_d*0.57,
                  1.20, hip_h*0.90, 0.26, main, bw=0.03))
    p.append(box( leg_x*0.65, hip_z-hip_h*0.55, -hip_d*0.57,
                  1.20, hip_h*0.90, 0.26, main, bw=0.03))
    # rear skirt
    p.append(box(0, hip_z-hip_h*0.42, hip_d*0.55,
                  hip_w*0.72, hip_h*0.80, 0.28, accent, bw=0.03))
    # side skirt flaps
    p.append(box(-hip_w*0.55, hip_z-hip_h*0.42, 0,
                  0.28, hip_h*0.78, hip_d*0.82, accent, bw=0.02))
    p.append(box( hip_w*0.55, hip_z-hip_h*0.42, 0,
                  0.28, hip_h*0.78, hip_d*0.82, accent, bw=0.02))
    # --- torso ---
    p.append(box(0, torso_z, 0, torso_w, torso_h, torso_d, main))
    # chest vent blocks (tall, prominent)
    p.append(box(-torso_w*0.28, torso_z+torso_h*0.15, -torso_d*0.52,
                  torso_w*0.22, torso_h*0.52, 0.18, detail, bw=0.01))
    p.append(box( torso_w*0.28, torso_z+torso_h*0.15, -torso_d*0.52,
                  torso_w*0.22, torso_h*0.52, 0.18, detail, bw=0.01))
    # lower belly plate
    p.append(box(0, torso_z-torso_h*0.38, -torso_d*0.52,
                  torso_w*0.78, torso_h*0.20, 0.16, accent, bw=0.02))
    # --- shoulders ---
    p.append(box(-spd_x, spd_z, 0, spd_w, spd_h, spd_d, main))
    p.append(box( spd_x, spd_z, 0, spd_w, spd_h, spd_d, main))
    # shoulder top rim
    p.append(box(-spd_x, spd_z+spd_h*0.52, 0, spd_w*1.06, 0.32, spd_d*1.10, main, bw=0.03))
    p.append(box( spd_x, spd_z+spd_h*0.52, 0, spd_w*1.06, 0.32, spd_d*1.10, main, bw=0.03))
    # --- upper arms ---
    p.append(cyl(-arm_x, spd_z - uarm_h*0.45, 0, uarm_r, uarm_h, accent))
    p.append(cyl( arm_x, spd_z - uarm_h*0.45, 0, uarm_r, uarm_h, accent))
    # elbow joint
    elbow_z = spd_z - uarm_h*0.90
    p.append(cyl(-arm_x, elbow_z, 0, uarm_r*0.88, 0.55, dark))
    p.append(cyl( arm_x, elbow_z, 0, uarm_r*0.88, 0.55, dark))
    # --- forearms (wedge: wider at elbow, narrower at wrist) ---
    fa_z = spd_z - uarm_h - larm_h*0.45
    p.append(wedge(-arm_x, fa_z, 0, larm_w*1.25, larm_w*0.75, larm_h, larm_d, main))
    p.append(wedge( arm_x, fa_z, 0, larm_w*1.25, larm_w*0.75, larm_h, larm_d, main))
    # --- hands ---
    hd_z = fa_z - larm_h*0.5 - hand_h*0.5
    p.append(box(-arm_x, hd_z, 0, hand_w, hand_h, hand_d, dark))
    p.append(box( arm_x, hd_z, 0, hand_w, hand_h, hand_d, dark))
    # --- neck ---
    p.append(cyl(0, neck_z+0.28, 0, 0.42, 0.56, dark))
    # --- head (base block, MS-specific features added in each build_*) ---
    p.append(box(0, head_z, 0, head_w, head_h, head_d, main))
    # face plate (slightly forward)
    p.append(box(0, head_z-head_h*0.05, -head_d*0.52,
                  head_w*0.72, head_h*0.78, 0.18, main, bw=0.02))
    # visor strip
    p.append(box(0, head_z+head_h*0.14, -head_d*0.58,
                  head_w*0.70, head_h*0.22, 0.14, visor, bw=0.01))
    # chin guard
    p.append(box(0, head_z-head_h*0.36, -head_d*0.52,
                  head_w*0.60, head_h*0.18, 0.16, dark, bw=0.01))

    dim = dict(
        head_z=head_z, head_top=head_top, head_w=head_w,
        head_d=head_d, head_h=head_h,
        torso_z=torso_z, torso_w=torso_w, torso_d=torso_d, torso_h=torso_h,
        spd_z=spd_z, spd_x=spd_x, spd_w=spd_w, spd_d=spd_d,
        arm_x=arm_x, fa_z=fa_z, larm_h=larm_h,
        hd_z=hd_z, hip_z=hip_z, hip_d=hip_d,
        leg_x=leg_x, foot_h=foot_h, lleg_h=lleg_h,
        uleg_h=uleg_h, lleg_d=lleg_d,
    )
    return p, dim


# ═══════════════════════════════════════════════════════════════
#  EARTH FEDERATION MS
# ═══════════════════════════════════════════════════════════════

def _rx78_head(hz, hw, hh, hd):
    """RX-78-2 head built via bmesh face-extrusion."""
    import mathutils
    bm = _bmesh.new()
    # ── Base head block (slightly inset from full dims) ──
    W = hw*0.92; H = hh; D = hd*0.88
    hw2 = W/2; hh2 = H/2; hd2 = D/2
    v = [
        bm.verts.new((-hw2, -hd2, -hh2)), bm.verts.new(( hw2, -hd2, -hh2)),
        bm.verts.new(( hw2,  hd2, -hh2)), bm.verts.new((-hw2,  hd2, -hh2)),
        bm.verts.new((-hw2, -hd2,  hh2)), bm.verts.new(( hw2, -hd2,  hh2)),
        bm.verts.new(( hw2,  hd2,  hh2)), bm.verts.new((-hw2,  hd2,  hh2)),
    ]
    bottom = bm.faces.new([v[0], v[3], v[2], v[1]])
    top    = bm.faces.new([v[4], v[5], v[6], v[7]])
    front  = bm.faces.new([v[0], v[1], v[5], v[4]])
    back   = bm.faces.new([v[2], v[3], v[7], v[6]])
    left   = bm.faces.new([v[3], v[0], v[4], v[7]])
    right  = bm.faces.new([v[1], v[2], v[6], v[5]])

    # ── Extrude front face forward to create face plate ──
    ret = _bmesh.ops.extrude_face_region(bm, geom=[front])
    new_verts = [g for g in ret['geom'] if isinstance(g, _bmesh.types.BMVert)]
    _bmesh.ops.translate(bm, verts=new_verts, vec=(0, -hd*0.22, 0))
    # Shrink face plate slightly in X so cheeks look wider
    cx = sum(v.co.x for v in new_verts) / len(new_verts)
    for nv in new_verts:
        nv.co.x = cx + (nv.co.x - cx) * 0.80

    # ── Extrude top face up for helmet dome ──
    ret2 = _bmesh.ops.extrude_face_region(bm, geom=[top])
    top_verts = [g for g in ret2['geom'] if isinstance(g, _bmesh.types.BMVert)]
    _bmesh.ops.translate(bm, verts=top_verts, vec=(0, 0, hh*0.18))
    # taper top inward
    cz2 = sum(v.co.z for v in top_verts) / len(top_verts)
    for tv in top_verts:
        tv.co.x *= 0.88
        tv.co.y *= 0.85

    me = bpy.data.meshes.new("rx78_head")
    bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("rx78_head", me)
    bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o
    o.location = (0, 0, hz)   # Blender: X=0, Y=0, Z=hz

    # Bevel sharp edges, then smooth with Subdivision
    bev = o.modifiers.new("Bev", 'BEVEL')
    bev.width = hd*0.06; bev.segments = 3
    bev.limit_method = 'ANGLE'; bev.angle_limit = math.radians(40)
    sub = o.modifiers.new("Sub", 'SUBSURF')
    sub.levels = 2; sub.render_levels = 2

    from blender_utils import _mat
    if o.data.materials: o.data.materials[0] = _mat('white')
    else:                o.data.materials.append(_mat('white'))
    return o


def build_rx78():
    """RX-78-2 ガンダム  18.0m"""
    p, d = humanoid(main='white', accent='blue', detail='yellow', visor='cyan',
                    dark='dk_grey')
    t  = d['head_top']; hz = d['head_z']
    hd = d['head_d'];   hw = d['head_w']; hh = d['head_h']
    ax = d['arm_x'];    fz = d['fa_z']
    tx = d['torso_w'];  tz = d['torso_z']; td = d['torso_d']
    sx = d['spd_x'];    sz = d['spd_z'];   sw = d['spd_w'];  sp = d['spd_d']

    # ── Head (bmesh, proper face-extrusion geometry) ──
    p.append(_rx78_head(hz, hw, hh, hd))
    # blue helmet top
    p.append(box(0, hz+hh*0.30, 0, hw*0.84, hh*0.45, hd*0.88, 'blue', sd=1))
    # Twin camera eyes
    p.append(box(-hw*0.20, hz+hh*0.12, -hd*0.78,
                  hw*0.26, hh*0.21, 0.14, 'cyan', bw=0.008, sd=0))
    p.append(box( hw*0.20, hz+hh*0.12, -hd*0.78,
                  hw*0.26, hh*0.21, 0.14, 'cyan', bw=0.008, sd=0))
    # Red chin guard
    p.append(box(0, hz-hh*0.41, -hd*0.74, hw*0.50, hh*0.16, 0.16, 'red', bw=0.008, sd=0))
    # Forehead sensor
    p.append(cyl(0, hz+hh*0.38, -hd*0.72, 0.13, 0.10, 'red', axis='Y'))
    # Cheek side armor
    p.append(box(-hw*0.56, hz, 0, 0.32, hh*0.82, hd*1.05, 'white', bw=0.02, sd=1))
    p.append(box( hw*0.56, hz, 0, 0.32, hh*0.82, hd*1.05, 'white', bw=0.02, sd=1))

    # ── V-fin (true angled mesh geometry) ──
    p.append(box(0, t+2.00, -hd*0.70, 0.34, 3.50, 0.16, 'yellow', bw=0.01, sd=0))
    p.append(vfin(-0.18, t+0.10, -hd*0.68, 0.55, 2.90, 0.15, -1.30, 'yellow'))
    p.append(vfin( 0.18, t+0.10, -hd*0.68, 0.55, 2.90, 0.15,  1.30, 'yellow'))

    # ── Torso: chest vents + panel lines ──
    torso_obj = box(0, tz, 0, tx, d['torso_h'], td, 'white', sd=1)
    panel_cut(torso_obj, tz + 0.55)   # upper panel line
    panel_cut(torso_obj, tz - 0.80)   # lower panel line
    p.append(torso_obj)
    # yellow vent strips
    p.append(box(-tx*0.26, tz+0.30, -td*0.54, tx*0.19, 1.80, 0.22, 'yellow', bw=0.01, sd=0))
    p.append(box( tx*0.26, tz+0.30, -td*0.54, tx*0.19, 1.80, 0.22, 'yellow', bw=0.01, sd=0))
    # red belly band
    p.append(box(0, tz-1.35, -td*0.53, tx*0.80, 0.48, 0.18, 'red', bw=0.01, sd=0))
    # cockpit hatch
    p.append(box(0, tz+0.60, -td*0.53, 1.35, 0.70, 0.18, 'dk_grey', bw=0.02, sd=0))

    # ── Shoulders ──
    p.append(box(-sx, sz-sp*0.20, -sp*0.50, sw*0.90, 0.28, 0.20, 'red', bw=0.01, sd=0))
    p.append(box( sx, sz-sp*0.20, -sp*0.50, sw*0.90, 0.28, 0.20, 'red', bw=0.01, sd=0))

    # ── Backpack ──
    bpz = tz + 0.45
    p.append(box(0, bpz, 1.75, 3.10, 2.30, 1.10, 'white', sd=1))
    p.append(cyl(-0.80, bpz-0.18, 2.40, 0.50, 1.00, 'dk_grey'))
    p.append(cyl( 0.80, bpz-0.18, 2.40, 0.50, 1.00, 'dk_grey'))
    p.append(cyl(-0.38, bpz+0.78, 1.88, 0.16, 1.60, 'gold'))
    p.append(cyl( 0.38, bpz+0.78, 1.88, 0.16, 1.60, 'gold'))

    # ── Shield ──
    p.append(box(-ax-1.08, fz+0.30, -0.35, 2.00, 4.80, 0.38, 'white', sd=1))
    p.append(box(-ax-1.08, fz+2.35, -0.35, 1.55, 0.55, 0.45, 'red', bw=0.02, sd=0))
    p.append(box(-ax-1.08, fz+0.88, -0.35, 1.55, 0.45, 0.45, 'red', bw=0.02, sd=0))
    p.append(box(-ax-1.08, fz-1.10, -0.35, 1.55, 0.55, 0.45, 'red', bw=0.02, sd=0))
    p.append(box(-ax-1.08, fz+1.62, -0.35, 1.18, 0.42, 0.48, 'yellow', bw=0.02, sd=0))

    # ── Beam rifle ──
    p.append(box(ax+0.15, fz+0.42, -2.20, 0.42, 0.42, 5.00, 'dk_grey', sd=0))
    p.append(box(ax+0.15, fz+0.88, -0.45, 0.22, 0.28, 1.10, 'black', bw=0.01, sd=0))
    p.append(box(ax+0.15, fz+0.72, -3.80, 0.62, 0.26, 0.50, 'dk_grey', bw=0.02, sd=0))

    return p


def build_rx77():
    """RX-77-2 ガンキャノン  17.5m"""
    p, d = humanoid(
        torso_w=4.2, torso_h=3.8, torso_d=2.2,
        spd_w=2.6, spd_h=2.0, spd_d=2.2,
        uarm_r=0.72, main='off_white', accent='red', detail='yellow', visor='cyan',
    )
    spx = d['spd_x']; spz = d['spd_z']; ht = d['head_top']

    # ── head: round dome ──
    p.append(sph(0, d['head_z']+0.30, 0, 1.08, 'off_white'))
    p.append(cyl(0, ht+0.55, 0, 0.08, 1.10, 'lt_grey'))  # antenna
    # ── shoulder cannons ──
    p.append(cyl(-spx, spz+1.05, -0.90, 0.52, 3.60, 'red', axis='Y'))
    p.append(cyl( spx, spz+1.05, -0.90, 0.52, 3.60, 'red', axis='Y'))
    p.append(cyl(-spx, spz+1.05, -2.75, 0.34, 0.60, 'dk_grey', axis='Y'))
    p.append(cyl( spx, spz+1.05, -2.75, 0.34, 0.60, 'dk_grey', axis='Y'))
    # ── large shoulder block ──
    p.append(box(-spx, spz, 0, 2.80, 2.10, 2.20, 'off_white'))
    p.append(box( spx, spz, 0, 2.80, 2.10, 2.20, 'off_white'))
    # ── backpack ──
    p.append(box(0, d['torso_z']+0.30, 1.55, 3.00, 2.20, 1.00, 'off_white'))
    p.append(cyl(-0.78, d['torso_z']+0.10, 2.10, 0.45, 0.88, 'dk_grey'))
    p.append(cyl( 0.78, d['torso_z']+0.10, 2.10, 0.45, 0.88, 'dk_grey'))
    return p


def build_rx75():
    """RX-75-4 ガンタンク  15.6m"""
    p = []
    # ── tank lower body ──
    tank_z = 2.0
    p.append(box(0,  tank_z,       0,   5.80, 3.60,  7.60, 'off_white'))
    p.append(box(-3.50, tank_z, 0, 1.55, 3.60, 8.10, 'lt_blue'))
    p.append(box( 3.50, tank_z, 0, 1.55, 3.60, 8.10, 'lt_blue'))
    for i in range(-3, 4):
        p.append(cyl(-3.50, 0.55, i*1.15, 0.58, 1.60, 'dk_grey', axis='X'))
        p.append(cyl( 3.50, 0.55, i*1.15, 0.58, 1.60, 'dk_grey', axis='X'))
    p.append(box(0, tank_z+2.0, 0, 4.80, 2.0, 5.80, 'lt_blue'))
    # ── torso ──
    t_z = 9.0
    p.append(box(0, t_z, 0, 3.80, 3.60, 2.20, 'white'))
    # ── head ──
    h_z = 12.5
    p.append(box(0, h_z, 0, 2.20, 2.00, 1.90, 'white'))
    p.append(box(0, h_z+0.18, -1.01, 1.60, 0.40, 0.15, 'cyan', bw=0.01))
    # ── cannons ──
    p.append(cyl(-2.60, t_z+1.25, -1.80, 0.68, 5.20, 'lt_blue', axis='Y'))
    p.append(cyl( 2.60, t_z+1.25, -1.80, 0.68, 5.20, 'lt_blue', axis='Y'))
    p.append(cyl(-2.60, t_z+1.25, -4.25, 0.48, 0.72, 'dk_grey', axis='Y'))
    p.append(cyl( 2.60, t_z+1.25, -4.25, 0.48, 0.72, 'dk_grey', axis='Y'))
    # ── missile pods (arms) ──
    p.append(box(-3.10, t_z-0.50, 0, 1.20, 1.00, 2.60, 'white'))
    p.append(box( 3.10, t_z-0.50, 0, 1.20, 1.00, 2.60, 'white'))
    return p


def build_rgm79():
    """RGM-79 ジム  18.0m"""
    p, d = humanoid(main='white', accent='lt_blue', detail='yellow', visor='lt_blue')
    ht = d['head_top']; hd = d['head_d']; ax = d['arm_x']

    # ── GM head: wrap-around visor ──
    p.append(sph(0, d['head_z']+0.12, 0, 1.05, 'white'))
    p.append(box(0, d['head_z']+0.08, -hd*0.53, d['head_w']*0.88, 0.40, 0.14,
                  'lt_blue', bw=0.01))  # wide visor
    p.append(cyl(0, ht+0.62, -0.45, 0.07, 1.18, 'lt_grey'))  # antenna
    # ── backpack ──
    p.append(box(0, d['torso_z']+0.35, 1.45, 2.30, 1.80, 0.85, 'white'))
    p.append(cyl(-0.60, d['torso_z']+0.12, 1.96, 0.38, 0.72, 'dk_grey'))
    p.append(cyl( 0.60, d['torso_z']+0.12, 1.96, 0.38, 0.72, 'dk_grey'))
    # ── shield ──
    p.append(box(-ax-0.85, d['fa_z']+0.20, -0.22, 1.42, 3.10, 0.28, 'white'))
    p.append(box(-ax-0.85, d['fa_z']+1.25, -0.22, 1.10, 0.42, 0.32, 'lt_blue'))
    # ── beam spray gun ──
    p.append(box(ax, d['hd_z']-0.20, -1.05, 0.34, 0.28, 2.20, 'dk_grey'))
    return p


def build_rb79():
    """RB-79 ボール  12.0m"""
    p = []
    cy = 5.5
    p.append(sph(0, cy, 0, 3.50, 'lt_grey'))
    p.append(cyl(0, cy+1.45, -4.35, 0.50, 5.50, 'dk_grey', axis='Y'))
    p.append(cyl(0, cy+1.45, -7.18, 0.34, 0.72, 'black', axis='Y'))
    p.append(box(0, cy+1.45, -2.05, 1.18, 1.18, 0.50, 'lt_grey'))
    p.append(cyl(-2.78, cy-0.40, -0.95, 0.24, 2.55, 'lt_grey', axis='Z'))
    p.append(cyl( 2.78, cy-0.40, -0.95, 0.24, 2.55, 'lt_grey', axis='Z'))
    p.append(box(-2.78, cy-2.22, -0.80, 0.62, 0.52, 0.52, 'dk_grey'))
    p.append(box( 2.78, cy-2.22, -0.80, 0.62, 0.52, 0.52, 'dk_grey'))
    p.append(cyl(0, cy-3.22, 0.48, 0.62, 0.82, 'dk_grey'))
    p.append(sph(0, cy+3.52, 0, 0.52, 'cyan'))
    p.append(box(0, cy+0.48, -3.57, 0.82, 0.52, 0.12, 'cyan', bw=0.01))
    return p


# ═══════════════════════════════════════════════════════════════
#  ZEON MS
# ═══════════════════════════════════════════════════════════════

def _zaku_head(p, d, commander=False):
    """Zaku-style monocular head: dome-top + cylindrical chin."""
    hz = d['head_z']; ht = d['head_top']; hd = d['head_d']; hw = d['head_w']
    # main head dome (wide sphere squashed slightly)
    p.append(sph(0, hz+0.18, 0, 1.32, 'olive'))
    # lower cylindrical chin piece (the distinctive Zaku "jaw")
    p.append(cyl(0, hz-0.52, -0.62, 0.72, 0.72, 'dk_olive', axis='Y'))
    # side vent armor
    p.append(box(-1.10, hz+0.05, 0.22, 0.28, 1.05, 0.92, 'olive', bw=0.02))
    p.append(box( 1.10, hz+0.05, 0.22, 0.28, 1.05, 0.92, 'olive', bw=0.02))
    # head crest ridge
    p.append(box(0, ht+0.12, 0.22, 1.62, 0.42, 0.68, 'dk_olive', bw=0.02))
    # mono-eye housing (prominent ring)
    p.append(cyl(0.22, hz+0.28, -1.30, 0.58, 0.24, 'dk_grey', axis='Y'))
    # mono-eye lens (large, red for Zaku II / cyan for older types)
    p.append(cyl(0.22, hz+0.28, -1.46, 0.45, 0.14, 'red', axis='Y'))
    p.append(cyl(0.22, hz+0.28, -1.54, 0.32, 0.10, 'cyan', axis='Y'))
    if commander:
        # V-fin style commander antenna
        p.append(box( 0.00, ht+1.10, -0.62, 0.30, 1.85, 0.12, 'yellow', bw=0.01))
        p.append(box(-0.48, ht+0.90, -0.62, 0.10, 1.42, 0.08, 'yellow', bw=0.01))
        p.append(box( 0.48, ht+0.90, -0.62, 0.10, 1.42, 0.08, 'yellow', bw=0.01))
    else:
        # sensor/antenna
        p.append(cyl(0.55, ht+0.72, -0.50, 0.07, 1.25, 'lt_grey'))

def _zaku_shoulder(p, d, spike=True):
    """Zaku left (large) / right (small) shoulder + power pipes on left."""
    sx = d['spd_x']; sz = d['spd_z']; sd = d['spd_d']
    # Left shoulder (much larger, iconic Zaku feature)
    p.append(box(-sx, sz, 0, 3.20, 1.80, 2.55, 'olive'))
    p.append(box(-sx, sz+1.00, 0, 3.30, 0.38, 2.65, 'dk_olive', bw=0.03))  # top rim
    # Right shoulder (standard)
    p.append(box( sx, sz, 0, 2.30, 1.55, 2.20, 'olive'))
    p.append(box( sx, sz+0.88, 0, 2.40, 0.32, 2.30, 'dk_olive', bw=0.03))
    if spike:
        # shoulder spike (large, prominent cone)
        p.append(cone_z(-sx, sz+1.28, -0.45, 0.68, 2.00, 'dk_olive'))
    # Power pipes (6 tubes running shoulder-to-torso, very distinctive)
    for i in range(6):
        p.append(cyl(-sx+0.25, sz+0.22 - i*0.38, -sd*0.55,
                      0.15, 0.32, 'dk_grey', axis='Y', segs=8))

def build_ms05():
    """MS-05B ザクI  17.4m"""
    p, d = humanoid(torso_w=3.6, torso_h=3.2,
                    main='olive', accent='dk_olive', detail='dk_grey', visor='cyan')
    _zaku_head(p, d)
    _zaku_shoulder(p, d, spike=True)
    # heat hawk
    ax = d['arm_x']; hz2 = d['hd_z']
    p.append(box(ax, hz2-0.50, 0, 0.20, 1.30, 0.20, 'steel'))
    p.append(box(ax-0.30, hz2-1.32, 0, 0.85, 0.85, 0.14, 'steel'))
    # backpack
    p.append(box(0, d['torso_z']+0.20, 1.40, 2.10, 1.82, 0.82, 'olive'))
    p.append(cyl(0, d['torso_z']-0.02, 1.88, 0.35, 0.62, 'dk_grey'))
    return p


def build_ms06f():
    """MS-06F ザクII  17.5m"""
    p, d = humanoid(main='olive', accent='dk_olive', detail='dk_grey', visor='cyan')
    _zaku_head(p, d)
    _zaku_shoulder(p, d, spike=True)
    ax = d['arm_x']; fa = d['fa_z']
    # machine gun
    p.append(box(ax, fa+0.35, -1.55, 0.34, 0.30, 3.30, 'dk_grey'))
    p.append(cyl(ax, fa+0.55, -0.02, 0.18, 0.62, 'dk_grey'))  # drum mag
    # backpack
    p.append(box(0, d['torso_z']+0.28, 1.52, 2.25, 1.95, 0.90, 'olive'))
    p.append(cyl(-0.62, d['torso_z']+0.08, 2.02, 0.38, 0.72, 'dk_grey'))
    p.append(cyl( 0.62, d['torso_z']+0.08, 2.02, 0.38, 0.72, 'dk_grey'))
    return p


def build_ms06s():
    """MS-06S ザクII 指揮官型 (シャア専用)  17.5m"""
    p, d = humanoid(main='red', accent='dk_red', detail='dk_grey', visor='cyan')
    _zaku_head(p, d, commander=True)
    _zaku_shoulder(p, d, spike=True)
    # enhanced backpack (3 nozzles)
    bz = d['torso_z']+0.35
    p.append(box(0, bz, 1.62, 2.55, 2.25, 1.02, 'red'))
    for dx in [-0.82, 0, 0.82]:
        p.append(cyl(dx, bz+0.10, 2.18, 0.44, 0.85, 'dk_grey'))
    ax = d['arm_x']; fa = d['fa_z']
    p.append(box(ax, fa+0.35, -1.55, 0.34, 0.30, 3.30, 'dk_grey'))
    return p


def build_ms06j():
    """MS-06J ザクII 陸戦型  17.5m"""
    p, d = humanoid(main='olive', accent='dk_olive', detail='dk_grey', visor='cyan')
    _zaku_head(p, d)
    _zaku_shoulder(p, d, spike=True)
    # 175mm recoilless cannon
    ax = d['arm_x']; fa = d['fa_z']
    p.append(cyl(ax, fa, -2.0, 0.60, 4.55, 'dk_grey', axis='Y'))
    p.append(cyl(ax, fa, -4.35, 0.40, 0.62, 'black', axis='Y'))
    # ground backpack (no thruster, just power plant)
    p.append(box(0, d['torso_z']+0.22, 1.45, 2.80, 1.90, 1.00, 'dk_olive'))
    return p


def build_ms06r():
    """MS-06R ザクII 高機動型  17.5m"""
    p, d = humanoid(main='olive', accent='dk_olive', detail='dk_grey', visor='cyan')
    _zaku_head(p, d)
    _zaku_shoulder(p, d, spike=True)
    # leg thrusters
    lx = d['leg_x']; fh = d['foot_h']; lh = d['lleg_h']
    p.append(cyl(-lx, fh+lh*0.55, 1.22, 0.55, 1.22, 'dk_grey'))
    p.append(cyl( lx, fh+lh*0.55, 1.22, 0.55, 1.22, 'dk_grey'))
    # 3-nozzle backpack
    bz = d['torso_z']+0.38
    p.append(box(0, bz, 1.68, 2.82, 2.50, 1.22, 'olive'))
    for dx in [-0.92, 0, 0.92]:
        p.append(cyl(dx, bz+0.15, 2.35, 0.50, 1.02, 'dk_grey'))
    ax = d['arm_x']
    p.append(box(ax, d['fa_z']+0.35, -1.55, 0.34, 0.30, 3.30, 'dk_grey'))
    return p


def build_ms07b():
    """MS-07B グフ  18.2m"""
    p, d = humanoid(torso_w=4.0, torso_h=3.8, torso_d=2.2,
                    spd_w=2.3, spd_h=1.7, spd_d=2.1,
                    main='blue', accent='dk_blue', detail='dk_grey', visor='cyan')
    hz = d['head_z']; ht = d['head_top']
    # head
    p.append(sph(0, hz+0.15, 0, 1.08, 'blue'))
    p.append(cyl(0, hz+0.25, -1.02, 0.42, 0.17, 'cyan', axis='Y'))
    # heat radiator fin
    p.append(box(0, ht+0.05, 0.32, 0.08, 1.82, 1.22, 'steel', bw=0.02))
    # large shoulder armour + spikes both sides
    sx = d['spd_x']; sz = d['spd_z']
    p.append(box(-sx, sz, 0, 2.55, 1.82, 2.22, 'blue'))
    p.append(box( sx, sz, 0, 2.55, 1.82, 2.22, 'blue'))
    p.append(cone_z(-sx, sz+1.02, -0.32, 0.60, 1.55, 'dk_blue'))
    p.append(cone_z( sx, sz+1.02, -0.32, 0.60, 1.55, 'dk_blue'))
    # finger guns (5 barrels right hand)
    ax = d['arm_x']; hz2 = d['hd_z']
    for i in range(5):
        p.append(cyl(ax-0.26+i*0.13, hz2-0.40, -0.98, 0.08, 0.82, 'dk_grey', axis='Y'))
    # heat sword
    p.append(box(-ax, hz2-1.0, 0, 0.14, 2.55, 0.08, 'cyan', bw=0.01))
    # heat rod (coil segments, right forearm)
    for i in range(5):
        p.append(cyl(ax+0.28+i*0.22, d['fa_z']-1.52-i*0.32, 0,
                      0.10, 0.80, 'yellow'))
    p.append(box(0, d['torso_z']+0.30, 1.55, 2.50, 2.18, 1.00, 'blue'))
    p.append(cyl(-0.70, d['torso_z']+0.08, 2.10, 0.42, 0.82, 'dk_grey'))
    p.append(cyl( 0.70, d['torso_z']+0.08, 2.10, 0.42, 0.82, 'dk_grey'))
    return p


def build_ms09():
    """MS-09 ドム  18.6m"""
    p, d = humanoid(
        torso_w=5.0, torso_h=4.5, torso_d=3.0,
        head_w=2.2, head_h=2.0, head_d=1.8,
        spd_w=2.0, spd_h=2.5, spd_d=2.5,
        uarm_r=0.80, larm_w=1.30, larm_h=3.00, larm_d=1.20,
        hip_w=4.2, hip_h=2.0, hip_d=2.6,
        uleg_w=2.0, uleg_h=4.2, uleg_d=2.5,
        lleg_w=3.0, lleg_h=3.2, lleg_d=3.2,
        foot_w=2.0, foot_h=1.0, foot_d=3.6,
        main='dk_purple', accent='purple', detail='dk_grey', visor='cyan',
    )
    hz = d['head_z']; ht = d['head_top']; sx = d['spd_x']; sz = d['spd_z']
    # Dom head box + mono-eye
    p.append(box(0, hz, 0, 2.20, 2.00, 1.85, 'dk_purple'))
    p.append(cyl(0, hz+0.32, -1.00, 0.50, 0.20, 'cyan', axis='Y'))
    p.append(box(0, ht+0.18, 0.28, 1.55, 0.58, 0.52, 'dk_purple', bw=0.03))
    # Round shoulder blobs
    p.append(sph(-sx, sz, 0, 1.85, 'dk_purple'))
    p.append(sph( sx, sz, 0, 1.85, 'dk_purple'))
    # Wide skirt
    p.append(box(0, d['hip_z']-0.50, 0, 5.20, 1.18, 3.65, 'dk_purple'))
    # Front skirt panels
    p.append(box(-1.20, d['hip_z']-1.55, -1.88, 1.55, 2.60, 0.38, 'purple', bw=0.03))
    p.append(box( 1.20, d['hip_z']-1.55, -1.88, 1.55, 2.60, 0.38, 'purple', bw=0.03))
    # Hover jets
    p.append(cyl(-1.52, d['hip_z']-1.82, 1.22, 0.92, 0.82, 'dk_grey'))
    p.append(cyl( 1.52, d['hip_z']-1.82, 1.22, 0.92, 0.82, 'dk_grey'))
    # Heat saber
    ax = d['arm_x']; hz2 = d['hd_z']
    p.append(box(ax, hz2-1.52, 0, 0.14, 3.60, 0.08, 'cyan', bw=0.01))
    # Giant bazooka
    p.append(cyl(-ax, d['fa_z'], -2.25, 0.65, 5.10, 'dk_grey', axis='Y'))
    # Backpack
    bz = d['torso_z']+0.50
    p.append(box(0, bz, 1.92, 3.10, 2.52, 1.22, 'dk_purple'))
    p.append(cyl(-0.90, bz+0.18, 2.55, 0.52, 1.02, 'dk_grey'))
    p.append(cyl( 0.90, bz+0.18, 2.55, 0.52, 1.02, 'dk_grey'))
    return p


def build_ms09r():
    """MS-09R リック・ドム  18.6m (space use)"""
    p, d = humanoid(
        torso_w=5.0, torso_h=4.5, torso_d=3.0,
        head_w=2.2, head_h=2.0, head_d=1.8,
        spd_w=2.0, spd_h=2.5, spd_d=2.5,
        uarm_r=0.80, larm_w=1.30, larm_h=3.00, larm_d=1.20,
        hip_w=4.2, hip_h=2.0, hip_d=2.6,
        uleg_w=2.0, uleg_h=4.2, uleg_d=2.5,
        lleg_w=3.0, lleg_h=3.2, lleg_d=3.2,
        foot_w=2.0, foot_h=1.0, foot_d=3.6,
        main='dk_purple', accent='purple', detail='dk_grey', visor='cyan',
    )
    hz = d['head_z']; ht = d['head_top']; sx = d['spd_x']; sz = d['spd_z']
    p.append(box(0, hz, 0, 2.20, 2.00, 1.85, 'dk_purple'))
    p.append(cyl(0, hz+0.32, -1.00, 0.50, 0.20, 'cyan', axis='Y'))
    p.append(box(0, ht+0.18, 0.28, 1.55, 0.58, 0.52, 'dk_purple', bw=0.03))
    p.append(sph(-sx, sz, 0, 1.85, 'dk_purple'))
    p.append(sph( sx, sz, 0, 1.85, 'dk_purple'))
    p.append(box(0, d['hip_z']-0.50, 0, 5.20, 1.18, 3.65, 'dk_purple'))
    p.append(box(-1.20, d['hip_z']-1.55, -1.88, 1.55, 2.60, 0.38, 'purple', bw=0.03))
    p.append(box( 1.20, d['hip_z']-1.55, -1.88, 1.55, 2.60, 0.38, 'purple', bw=0.03))
    # Space leg thrusters instead of hover jets
    lx = d['leg_x']; fh = d['foot_h']; lh = d['lleg_h']
    p.append(cyl(-lx, fh+lh*0.50, 1.52, 0.82, 1.52, 'dk_grey'))
    p.append(cyl( lx, fh+lh*0.50, 1.52, 0.82, 1.52, 'dk_grey'))
    ax = d['arm_x']; hz2 = d['hd_z']
    p.append(box(ax, hz2-1.52, 0, 0.14, 3.60, 0.08, 'cyan', bw=0.01))
    p.append(cyl(-ax, d['fa_z'], -2.25, 0.65, 5.10, 'dk_grey', axis='Y'))
    bz = d['torso_z']+0.55
    p.append(box(0, bz, 2.02, 3.55, 2.82, 1.42, 'dk_purple'))
    for dx in [-1.12, 0, 1.12]:
        p.append(cyl(dx, bz+0.22, 2.75, 0.55, 1.22, 'dk_grey'))
    return p


def build_ms14a():
    """MS-14A ゲルググ  19.2m"""
    p, d = humanoid(
        torso_w=4.3, torso_h=4.1, torso_d=2.5,
        head_w=2.1, head_h=2.1, head_d=1.8,
        spd_w=2.5, spd_h=1.9, spd_d=2.4,
        uarm_r=0.75, uleg_w=1.8, uleg_h=4.1,
        main='dk_green', accent='green', detail='dk_grey', visor='cyan',
    )
    hz = d['head_z']; ht = d['head_top']
    # head
    p.append(sph(0, hz+0.15, 0, 1.12, 'dk_green'))
    p.append(cyl(0, hz+0.28, -1.04, 0.46, 0.20, 'cyan', axis='Y'))
    # crest / horns
    p.append(box(0, ht+0.15, 0.22, 2.10, 0.50, 0.42, 'dk_green', bw=0.03))
    p.append(box(-0.92, ht+0.10, 0.52, 0.30, 0.42, 1.05, 'dk_green', bw=0.02))
    p.append(box( 0.92, ht+0.10, 0.52, 0.30, 0.42, 1.05, 'dk_green', bw=0.02))
    # large shoulder armour
    sx = d['spd_x']; sz = d['spd_z']
    p.append(box(-sx, sz, 0, 2.62, 2.10, 2.52, 'dk_green'))
    p.append(box( sx, sz, 0, 2.62, 2.10, 2.52, 'dk_green'))
    ax = d['arm_x']; hz2 = d['hd_z']; fa = d['fa_z']
    # beam naginata (double-ended)
    p.append(box(ax, hz2-0.52, -1.05, 0.20, 0.20, 6.20, 'steel', bw=0.02))
    p.append(box(ax, hz2-0.52, -4.28, 0.52, 0.52, 0.32, 'cyan', bw=0.02))
    p.append(box(ax, hz2-0.52,  2.18, 0.52, 0.52, 0.32, 'cyan', bw=0.02))
    # large shield
    p.append(box(-ax-1.02, fa+0.22, 0.32, 2.55, 4.62, 0.42, 'dk_green'))
    p.append(box(-ax-1.02, fa+2.58, 0.32, 1.85, 1.02, 0.42, 'dk_green'))
    # backpack
    bz = d['torso_z']+0.50
    p.append(box(0, bz, 1.85, 3.10, 2.55, 1.22, 'dk_green'))
    p.append(cyl(-0.92, bz+0.20, 2.50, 0.52, 1.02, 'dk_grey'))
    p.append(cyl( 0.92, bz+0.20, 2.50, 0.52, 1.02, 'dk_grey'))
    return p


def build_ms14s():
    """MS-14S ゲルググ 指揮官型 (シャア専用)  19.2m"""
    p, d = humanoid(
        torso_w=4.3, torso_h=4.1, torso_d=2.5,
        head_w=2.1, head_h=2.1, head_d=1.8,
        spd_w=2.5, spd_h=1.9, spd_d=2.4,
        uarm_r=0.75, uleg_w=1.8, uleg_h=4.1,
        main='dk_red', accent='maroon', detail='dk_grey', visor='cyan',
    )
    hz = d['head_z']; ht = d['head_top']
    p.append(sph(0, hz+0.15, 0, 1.12, 'dk_red'))
    p.append(cyl(0, hz+0.28, -1.04, 0.46, 0.20, 'cyan', axis='Y'))
    p.append(box(0, ht+0.15, 0.22, 2.10, 0.50, 0.42, 'dk_red', bw=0.03))
    p.append(box(-0.92, ht+0.10, 0.52, 0.30, 0.42, 1.05, 'dk_red', bw=0.02))
    p.append(box( 0.92, ht+0.10, 0.52, 0.30, 0.42, 1.05, 'dk_red', bw=0.02))
    # commander fin
    p.append(box(0, ht+0.95, -0.82, 0.26, 1.62, 0.10, 'yellow', bw=0.01))
    sx = d['spd_x']; sz = d['spd_z']
    p.append(box(-sx, sz, 0, 2.62, 2.10, 2.52, 'dk_red'))
    p.append(box( sx, sz, 0, 2.62, 2.10, 2.52, 'dk_red'))
    ax = d['arm_x']; hz2 = d['hd_z']; fa = d['fa_z']
    p.append(box(ax, hz2-0.52, -1.05, 0.20, 0.20, 6.20, 'steel', bw=0.02))
    p.append(box(ax, hz2-0.52, -4.28, 0.52, 0.52, 0.32, 'cyan', bw=0.02))
    p.append(box(ax, hz2-0.52,  2.18, 0.52, 0.52, 0.32, 'cyan', bw=0.02))
    p.append(box(-ax-1.02, fa+0.22, 0.32, 2.55, 4.62, 0.42, 'dk_red'))
    bz = d['torso_z']+0.55
    p.append(box(0, bz, 2.02, 3.55, 2.82, 1.42, 'dk_red'))
    for dx in [-1.12, 0, 1.12]:
        p.append(cyl(dx, bz+0.22, 2.75, 0.55, 1.22, 'dk_grey'))
    return p


def build_ms15():
    """MS-15 ギャン  18.5m"""
    p, d = humanoid(
        torso_w=4.1, torso_h=3.9, torso_d=2.3,
        head_w=2.1, head_h=2.3, head_d=1.85,
        main='purple', accent='dk_purple', detail='gold', visor='cyan',
    )
    hz = d['head_z']; ht = d['head_top']
    p.append(sph(0, hz+0.20, 0, 1.15, 'purple'))
    p.append(cyl(0, hz+0.32, -1.06, 0.46, 0.20, 'cyan', axis='Y'))
    # tall crest
    p.append(box(0, ht+1.02, -0.20, 0.30, 2.02, 0.15, 'gold', bw=0.02))
    p.append(box(0, ht+1.92, -0.20, 1.42, 0.30, 0.15, 'gold', bw=0.02))
    sx = d['spd_x']; sz = d['spd_z']
    p.append(sph(-sx, sz, 0, 1.62, 'purple'))
    p.append(sph( sx, sz, 0, 1.62, 'purple'))
    ax = d['arm_x']; hz2 = d['hd_z']; fa = d['fa_z']
    # beam sword
    p.append(box(ax, hz2-1.02, 0, 0.16, 3.05, 0.08, 'cyan', bw=0.01))
    # large shield with needle missiles
    p.append(box(-ax-1.12, fa+0.22, 0, 2.85, 5.10, 0.42, 'purple'))
    for i in range(4):
        p.append(cone_neg_z(-ax-2.48, fa+1.52-i*1.02, -0.22, 0.12, 0.62, 'steel'))
    # mine disc on right shoulder
    p.append(cyl(sx, sz, -1.25, 0.50, 0.30, 'gold', axis='Y'))
    p.append(box(0, d['torso_z']+0.30, 1.55, 2.50, 2.20, 1.00, 'purple'))
    p.append(cyl(-0.68, d['torso_z']+0.08, 2.08, 0.44, 0.82, 'dk_grey'))
    p.append(cyl( 0.68, d['torso_z']+0.08, 2.08, 0.44, 0.82, 'dk_grey'))
    return p


def _aqua_body(main, segs=False):
    """Shared base for aquatic MS (Gogg/Acguy/Z'Gok)."""
    return humanoid(
        torso_w=5.2, torso_h=5.2, torso_d=3.5,
        head_w=2.6, head_h=2.2,
        spd_w=3.2, spd_h=2.6, spd_d=3.2,
        uarm_r=1.02, uarm_h=3.5,
        larm_w=1.50, larm_h=3.20, larm_d=1.35,
        hip_w=4.8, hip_h=2.5, hip_d=2.8,
        uleg_w=2.3, uleg_h=4.2, uleg_d=2.8,
        lleg_w=2.2, lleg_h=3.8, lleg_d=3.6,
        foot_w=3.0, foot_h=1.2, foot_d=4.2,
        main=main, accent=main, detail='dk_grey', visor='cyan',
    )


def build_msm03():
    """MSM-03 ゴッグ  18.3m"""
    p, d = _aqua_body('dk_grey')
    hz = d['head_z']; ax = d['arm_x']
    p.append(sph(0, hz+0.22, 0, 1.62, 'dk_grey'))
    p.append(cyl(0, hz+0.42, -1.50, 0.55, 0.20, 'cyan', axis='Y'))
    # torpedo launchers
    p.append(cyl(-0.82, d['torso_z']+0.52, -1.88, 0.40, 0.52, 'dk_grey', axis='Y'))
    p.append(cyl( 0.82, d['torso_z']+0.52, -1.88, 0.40, 0.52, 'dk_grey', axis='Y'))
    # claws (cylindrical forearms with fingers)
    p.append(cyl(-ax, d['hd_z']-0.52, -0.82, 0.92, 1.55, 'dk_grey', axis='Y'))
    p.append(cyl( ax, d['hd_z']-0.52, -0.82, 0.92, 1.55, 'dk_grey', axis='Y'))
    for i in range(4):
        a = i * 90
        cx = 0.62 * math.sin(math.radians(a)); cz = 0.62 * math.cos(math.radians(a))
        p.append(box(-ax+cx*0.5, d['hd_z']-1.22, -1.62+cz*0.5, 0.24, 0.24, 0.88, 'steel'))
        p.append(box( ax-cx*0.5, d['hd_z']-1.22, -1.62+cz*0.5, 0.24, 0.24, 0.88, 'steel'))
    p.append(cyl(0, d['torso_z']-0.52, 2.05, 0.80, 1.02, 'dk_grey'))
    return p


def build_msm04():
    """MSM-04 アッガイ  18.4m"""
    p, d = _aqua_body('olive')
    hz = d['head_z']; ht = d['head_top']; ax = d['arm_x']
    p.append(sph(0, hz+0.22, 0, 1.48, 'olive'))
    p.append(cyl(0, hz+0.40, -1.42, 0.52, 0.20, 'cyan', axis='Y'))
    # missile launchers on head
    p.append(cyl(-0.62, ht+0.32, -1.22, 0.30, 0.82, 'dk_grey', axis='Y'))
    p.append(cyl( 0.62, ht+0.32, -1.22, 0.30, 0.82, 'dk_grey', axis='Y'))
    # Acguy claws
    p.append(cyl(-ax, d['hd_z']-0.52, -0.72, 0.82, 1.52, 'olive', axis='Y'))
    p.append(cyl( ax, d['hd_z']-0.52, -0.72, 0.82, 1.52, 'olive', axis='Y'))
    for off in [-0.40, 0, 0.40]:
        p.append(box(-ax+off, d['hd_z']-1.85, -1.02, 0.28, 1.55, 0.20, 'steel'))
        p.append(box( ax+off, d['hd_z']-1.85, -1.02, 0.28, 1.55, 0.20, 'steel'))
    p.append(box(0, d['torso_z']+0.28, 1.82, 3.10, 2.52, 1.02, 'olive'))
    p.append(cyl(0, d['torso_z']+0.05, 2.40, 0.52, 0.92, 'dk_grey'))
    return p


def build_msm07():
    """MSM-07 ズゴック  18.4m"""
    p, d = _aqua_body('teal')
    hz = d['head_z']; ht = d['head_top']; ax = d['arm_x']
    p.append(sph(0, hz+0.22, 0, 1.55, 'teal'))
    # 3 sensor eyes
    p.append(cyl(-0.52, hz+0.45, -1.45, 0.25, 0.16, 'cyan', axis='Y'))
    p.append(cyl( 0.52, hz+0.45, -1.45, 0.25, 0.16, 'cyan', axis='Y'))
    p.append(cyl( 0,    hz+0.72, -1.38, 0.25, 0.16, 'cyan', axis='Y'))
    # top fin
    p.append(box(0, ht+0.62, 0.30, 0.52, 1.22, 0.82, 'dk_grey', bw=0.03))
    # mega particle gun
    p.append(cyl(0, d['torso_z']+0.82, -1.72, 0.62, 0.52, 'cyan', axis='Y'))
    # 5-claw arms
    p.append(cyl(-ax, d['hd_z']-0.42, -0.72, 1.02, 1.55, 'teal', axis='Y'))
    p.append(cyl( ax, d['hd_z']-0.42, -0.72, 1.02, 1.55, 'teal', axis='Y'))
    for i in range(5):
        a = i * 72
        cx = 0.82 * math.sin(math.radians(a)); cz = 0.82 * math.cos(math.radians(a))
        p.append(box(-ax+cx*0.5, d['hd_z']-1.25, -1.82+cz*0.5, 0.20, 0.20, 1.02, 'steel'))
        p.append(box( ax-cx*0.5, d['hd_z']-1.25, -1.82+cz*0.5, 0.20, 0.20, 1.02, 'steel'))
    p.append(box(0, d['torso_z']+0.42, 2.02, 3.25, 2.82, 1.22, 'teal'))
    for dx in [-1.22, 0, 1.22]:
        p.append(cyl(dx, d['torso_z']+0.12, 2.68, 0.72, 1.22, 'dk_grey'))
    return p


def build_msm07s():
    """MSM-07S ズゴック 指揮官型 (シャア専用)"""
    p = build_msm07()
    # commander antenna fin
    import bpy as _bpy
    # Find head position from first sphere part – just add fin
    p.append(box(0, 20.8, -1.22, 0.26, 1.85, 0.10, 'yellow', bw=0.01))
    return p


def build_msm08():
    """MSM-08 ゾゴック  17.3m"""
    p, d = humanoid(
        torso_w=4.2, torso_h=4.0, torso_d=2.8,
        head_w=2.0, head_h=2.0, head_d=1.82,
        spd_w=2.6, spd_h=2.1, spd_d=2.6,
        uarm_r=0.90, uleg_w=2.0, uleg_h=4.1,
        main='dk_grey', accent='grey', detail='dk_grey', visor='cyan',
    )
    hz = d['head_z']; ht = d['head_top']; ax = d['arm_x']
    p.append(sph(0, hz+0.15, 0, 1.32, 'dk_grey'))
    p.append(cyl(0, hz+0.32, -1.24, 0.44, 0.20, 'cyan', axis='Y'))
    # blade/cutter on head
    p.append(box(0, ht+1.82, -0.52, 0.20, 3.62, 0.10, 'steel', bw=0.01))
    p.append(box(0, ht+3.35, -0.52, 0.20, 0.52, 1.55, 'steel', bw=0.01))
    # crab claws
    p.append(cyl(-ax, d['hd_z']-0.32, -0.62, 1.02, 1.22, 'dk_grey', axis='Y'))
    p.append(cyl( ax, d['hd_z']-0.32, -0.62, 1.02, 1.22, 'dk_grey', axis='Y'))
    p.append(box(-ax-0.82, d['hd_z']-1.52, -0.52, 0.30, 2.02, 0.20, 'steel'))
    p.append(box(-ax+0.22, d['hd_z']-1.52, -0.52, 0.30, 2.02, 0.20, 'steel'))
    p.append(box( ax-0.22, d['hd_z']-1.52, -0.52, 0.30, 2.02, 0.20, 'steel'))
    p.append(box( ax+0.82, d['hd_z']-1.52, -0.52, 0.30, 2.02, 0.20, 'steel'))
    p.append(box(0, d['torso_z']+0.30, 1.82, 3.55, 3.05, 1.22, 'dk_grey'))
    p.append(cyl(-1.02, d['torso_z']+0.10, 2.52, 0.72, 1.22, 'dk_grey'))
    p.append(cyl( 1.02, d['torso_z']+0.10, 2.52, 0.72, 1.22, 'dk_grey'))
    return p


def build_msm10():
    """MSM-10 ゾック  25.6m"""
    p = []
    by = 10.0
    p.append(sph(0, by, 0, 8.0, 'dk_grey'))
    p.append(box(0, by, 0, 12.0, 10.0, 12.0, 'dk_grey'))
    hz = by + 7.2
    p.append(sph(0, hz, 0, 2.55, 'dk_grey'))
    for i in range(6):
        a = i * 60
        ex = 2.25 * math.sin(math.radians(a)); ez = -2.25 * math.cos(math.radians(a))
        p.append(cyl(ex, hz+0.32, ez, 0.36, 0.16, 'cyan', axis='Y'))
    # stubby legs
    p.append(box(-3.05, 2.55, 0, 3.55, 4.05, 3.55, 'dk_grey'))
    p.append(box( 3.05, 2.55, 0, 3.55, 4.05, 3.55, 'dk_grey'))
    p.append(box(-3.05, 0.52, 0, 4.05, 1.02, 5.05, 'dk_grey'))
    p.append(box( 3.05, 0.52, 0, 4.05, 1.02, 5.05, 'dk_grey'))
    for i in range(3):
        a = i * 120
        ax = 8.55 * math.sin(math.radians(a)); az = -8.55 * math.cos(math.radians(a))
        p.append(cyl(ax, by+2.05, az, 1.02, 6.22, 'dk_grey'))
        p.append(cyl(-ax, by+2.05, az, 1.02, 6.22, 'dk_grey'))
    p.append(cyl(0, by-5.55, -1.52, 1.22, 0.82, 'cyan', axis='Y'))
    return p


def build_msn02():
    """MSN-02 ジオング  35.1m (legless)"""
    p = []
    by = 15.0
    # large body
    p.append(sph(0, by, 0, 12.5, 'charcoal'))
    p.append(box(0, by+2.05, 0, 18.5, 8.25, 14.5, 'charcoal'))
    p.append(box(0, by-5.25, 0, 14.5, 5.05, 10.5, 'charcoal'))
    # 7 bottom thrusters
    for i in range(7):
        a = i * (360/7)
        tx = 6.05 * math.sin(math.radians(a)); tz = 6.05 * math.cos(math.radians(a))
        p.append(cyl(tx, by-9.25, tz, 1.52, 4.05, 'dk_grey'))
    p.append(cyl(0, by-9.25, 0, 2.05, 4.05, 'dk_grey'))
    # head
    hz = by + 13.0
    p.append(box(0, hz, 0, 8.55, 5.25, 6.55, 'charcoal'))
    # head flares
    p.append(box(-6.72, hz+0.52, 0, 4.05, 3.62, 2.55, 'charcoal'))
    p.append(box( 6.72, hz+0.52, 0, 4.05, 3.62, 2.55, 'charcoal'))
    # 5 mega particle guns in head
    p.append(cyl(0, hz+2.05, -5.05, 0.82, 2.05, 'cyan', axis='Y'))
    for i in range(4):
        a = i * 90
        hx = 2.55 * math.sin(math.radians(a)); hz2 = -4.55 + 0.82 * math.cos(math.radians(a))
        p.append(cyl(hx, hz+1.52, hz2, 0.62, 1.85, 'cyan', axis='Y'))
    # mono-eye
    p.append(cyl(0, hz+0.52, -4.72, 1.22, 0.42, 'red', axis='Y'))
    # arms
    for sx in [-14.05, 14.05]:
        p.append(cyl(sx, by+4.05, 0, 1.52, 10.25, 'charcoal', axis='Z'))
        # forearms
        p.append(box(sx, by-2.25, 0, 4.05, 7.25, 4.05, 'charcoal'))
        # detachable hands
        p.append(box(sx, by-7.55, 0, 3.05, 3.05, 3.05, 'dk_grey'))
        for i in range(5):
            off = -1.22 + i * 0.62
            p.append(cyl(sx+off, by-9.25, -1.82, 0.30, 2.55, 'cyan', axis='Y'))
    # shoulder armor
    p.append(box(-14.05, by+6.05, 0, 6.05, 5.05, 6.05, 'charcoal'))
    p.append(box( 14.05, by+6.05, 0, 6.05, 5.05, 6.05, 'charcoal'))
    # psycommu antenna
    p.append(cyl(-2.05, hz+5.25, 0, 0.30, 5.05, 'steel', axis='Z'))
    p.append(cyl( 2.05, hz+5.25, 0, 0.30, 5.05, 'steel', axis='Z'))
    return p


def build_ms06v():
    """MS-06V ザクタンク"""
    p = []
    # tank lower
    p.append(box(0, 2.05, 0, 5.55, 3.05, 7.05, 'olive'))
    p.append(box(-3.52, 2.05, 0, 1.55, 3.05, 8.05, 'dk_olive'))
    p.append(box( 3.52, 2.05, 0, 1.55, 3.05, 8.05, 'dk_olive'))
    for i in range(-3, 4):
        p.append(cyl(-3.52, 0.55, i*1.12, 0.60, 1.62, 'dk_grey', axis='X'))
        p.append(cyl( 3.52, 0.55, i*1.12, 0.60, 1.62, 'dk_grey', axis='X'))
    p.append(box(0, 3.52, 0, 4.55, 1.22, 5.05, 'olive'))
    # Zaku upper body
    t_z = 8.5
    p.append(box(0, t_z, 0, 3.62, 3.05, 2.22, 'olive'))
    h_z = 11.55
    p.append(sph(0, h_z+0.12, 0, 1.05, 'olive'))
    p.append(cyl(0.28, h_z+0.22, -1.02, 0.38, 0.16, 'cyan', axis='Y'))
    p.append(box( 0, h_z+t_z*0.02+2.22, 0.12, 1.55, 0.38, 0.55, 'olive', bw=0.02))
    p.append(cyl(0.48, h_z+1.42, -0.42, 0.065, 1.10, 'lt_grey'))
    for i in range(5):
        p.append(cyl(-2.22, t_z+0.28-i*0.33, -1.12, 0.12, 0.28, 'dk_grey', axis='Y', segs=8))
    p.append(box(-2.45, t_z, 0, 2.05, 1.42, 1.95, 'olive'))
    p.append(box( 2.45, t_z, 0, 1.85, 1.32, 1.85, 'olive'))
    p.append(cone_z(-2.45, t_z+0.82, -0.32, 0.58, 1.45, 'dk_olive'))
    # 120mm cannon
    p.append(cyl(0, t_z+0.52, -2.05, 0.82, 7.25, 'dk_grey', axis='Y'))
    p.append(cyl(0, t_z+0.52, -5.55, 0.55, 0.82, 'black', axis='Y'))
    return p
