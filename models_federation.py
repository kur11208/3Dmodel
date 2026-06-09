"""Federation MS models: RX-78-2, RX-77-2, RX-75-4, RGM-79, RB-79"""
from shapes import box, cyl, cyl_z, sphere, cone, cone_z, combine, T, Rx, Ry, Rz
import numpy as np


def humanoid_base(
    height=18.0,
    torso_w=3.8, torso_h=3.5, torso_d=2.2,
    head_w=1.8, head_h=1.8, head_d=1.6,
    shoulder_w=2.0, shoulder_h=1.4, shoulder_d=1.8,
    uarm_r=0.65, uarm_h=2.8,
    larm_r=0.55, larm_h=2.5,
    hand_w=0.9, hand_h=0.8, hand_d=0.7,
    hip_w=3.2, hip_h=1.6, hip_d=2.0,
    uleg_w=1.5, uleg_h=3.8, uleg_d=1.8,
    lleg_w=1.3, lleg_h=3.5, lleg_d=2.0,
    foot_w=1.2, foot_h=0.8, foot_d=2.6,
):
    """Standard humanoid MS base geometry. Y-up, feet at y=0."""
    parts = []

    foot_y = foot_h / 2
    lleg_y = foot_h + lleg_h / 2
    uleg_y = foot_h + lleg_h + uleg_h / 2
    hip_y = foot_h + lleg_h + uleg_h + hip_h / 2
    torso_y = hip_y + hip_h / 2 + torso_h / 2
    neck_y = torso_y + torso_h / 2
    head_y = neck_y + head_h / 2
    shoulder_y = torso_y + torso_h * 0.35

    leg_x = hip_w * 0.38

    # Feet
    parts.append(box(foot_w * 1.8, foot_h, foot_d, (-leg_x, foot_y, 0.2)))
    parts.append(box(foot_w * 1.8, foot_h, foot_d, (leg_x, foot_y, 0.2)))
    # Lower legs
    parts.append(box(uleg_w * 0.95, lleg_h, lleg_d, (-leg_x, lleg_y, 0)))
    parts.append(box(uleg_w * 0.95, lleg_h, lleg_d, (leg_x, lleg_y, 0)))
    # Upper legs
    parts.append(box(uleg_w, uleg_h, uleg_d, (-leg_x, uleg_y, 0)))
    parts.append(box(uleg_w, uleg_h, uleg_d, (leg_x, uleg_y, 0)))
    # Hip/pelvis
    parts.append(box(hip_w, hip_h, hip_d, (0, hip_y, 0)))
    # Torso
    parts.append(box(torso_w, torso_h, torso_d, (0, torso_y, 0)))
    # Shoulders
    shoulder_x = torso_w / 2 + shoulder_w / 2 + 0.1
    parts.append(box(shoulder_w, shoulder_h, shoulder_d, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(shoulder_w, shoulder_h, shoulder_d, (shoulder_x, shoulder_y, 0)))
    # Upper arms
    arm_x = torso_w / 2 + shoulder_w + uarm_r + 0.1
    uarm_y = shoulder_y - uarm_h / 2
    parts.append(cyl(uarm_r, uarm_h, (-arm_x, uarm_y, 0)))
    parts.append(cyl(uarm_r, uarm_h, (arm_x, uarm_y, 0)))
    # Lower arms
    larm_y = uarm_y - uarm_h / 2 - larm_h / 2
    parts.append(cyl(larm_r, larm_h, (-arm_x, larm_y, 0)))
    parts.append(cyl(larm_r, larm_h, (arm_x, larm_y, 0)))
    # Hands
    hand_y = larm_y - larm_h / 2 - hand_h / 2
    parts.append(box(hand_w, hand_h, hand_d, (-arm_x, hand_y, 0)))
    parts.append(box(hand_w, hand_h, hand_d, (arm_x, hand_y, 0)))
    # Head
    parts.append(box(head_w, head_h, head_d, (0, head_y, 0)))
    # Neck
    parts.append(cyl(0.4, 0.6, (0, neck_y + 0.3, 0)))

    return parts, {
        'head_y': head_y, 'head_top': head_y + head_h / 2,
        'torso_y': torso_y, 'torso_w': torso_w, 'torso_d': torso_d, 'torso_h': torso_h,
        'shoulder_y': shoulder_y, 'shoulder_x': shoulder_x,
        'shoulder_w': shoulder_w, 'shoulder_d': shoulder_d,
        'arm_x': arm_x, 'larm_y': larm_y, 'larm_h': larm_h,
        'hand_y': hand_y, 'hip_y': hip_y, 'hip_w': hip_w,
    }


def build_rx78():
    """RX-78-2 ガンダム - 18.0m"""
    parts, d = humanoid_base()
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']
    shoulder_w = d['shoulder_w']
    shoulder_d = d['shoulder_d']

    # V-fin (antenna)
    parts.append(box(0.15, 1.8, 0.08, (0, head_top + 1.0, -0.7)))
    parts.append(box(0.08, 1.4, 0.06, (-0.6, head_top + 0.8, -0.7), Rz(-20)))
    parts.append(box(0.08, 1.4, 0.06, (0.6, head_top + 0.8, -0.7), Rz(20)))
    # Camera eye visor
    parts.append(box(1.4, 0.4, 0.1, (0, d['head_y'] + 0.2, -0.85)))
    # Side head protrusions
    parts.append(box(0.3, 0.8, 1.6, (-1.1, d['head_y'], 0)))
    parts.append(box(0.3, 0.8, 1.6, (1.1, d['head_y'], 0)))
    # Shoulder guards (large flat plates)
    parts.append(box(shoulder_w * 1.1, 0.5, shoulder_d * 1.3, (-shoulder_x, shoulder_y + 0.8, 0)))
    parts.append(box(shoulder_w * 1.1, 0.5, shoulder_d * 1.3, (shoulder_x, shoulder_y + 0.8, 0)))
    # Core fighter / chest vent
    parts.append(box(1.0, 0.6, 0.2, (0, d['torso_y'] + 0.5, -1.2)))
    # Shield (left arm)
    parts.append(box(1.5, 3.5, 0.3, (-arm_x - 0.9, d['larm_y'], 0.3)))
    # Beam rifle (right hand)
    parts.append(box(0.3, 0.3, 3.5, (arm_x, d['hand_y'], -1.5)))
    parts.append(box(0.15, 0.15, 0.8, (arm_x + 0.1, d['hand_y'] + 0.15, -0.8)))
    # Backpack
    parts.append(box(2.5, 2.0, 1.0, (0, d['torso_y'] + 0.5, 1.6)))
    # Thruster nozzles on backpack
    parts.append(cyl_z(0.4, 0.8, (-0.7, d['torso_y'] + 0.3, 2.2)))
    parts.append(cyl_z(0.4, 0.8, (0.7, d['torso_y'] + 0.3, 2.2)))

    return combine(*parts)


def build_rx77():
    """RX-77-2 ガンキャノン - 17.5m"""
    parts, d = humanoid_base(
        torso_w=4.2, torso_h=4.0, torso_d=2.5,
        shoulder_w=2.5, shoulder_h=2.0,
        uarm_r=0.8,
    )
    head_top = d['head_top']
    torso_y = d['torso_y']
    shoulder_y = d['shoulder_y']
    shoulder_x = d['shoulder_x']

    # Helmet/head - round sensor dome
    parts.append(sphere(1.0, (0, d['head_y'] + 0.3, 0)))
    # Antenna
    parts.append(cyl(0.08, 1.5, (0, head_top + 0.9, 0)))
    # Camera eye
    parts.append(box(0.8, 0.3, 0.1, (0, d['head_y'] + 0.1, -0.85)))
    # Shoulder cannons (the iconic Guncannon feature)
    parts.append(cyl_z(0.5, 3.5, (-shoulder_x, shoulder_y + 0.8, -1.0)))
    parts.append(cyl_z(0.5, 3.5, (shoulder_x, shoulder_y + 0.8, -1.0)))
    # Cannon muzzle
    parts.append(cyl_z(0.3, 0.5, (-shoulder_x, shoulder_y + 0.8, -2.8)))
    parts.append(cyl_z(0.3, 0.5, (shoulder_x, shoulder_y + 0.8, -2.8)))
    # Large shoulder armor plates
    parts.append(box(2.8, 2.2, 2.0, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(2.8, 2.2, 2.0, (shoulder_x, shoulder_y, 0)))
    # Backpack thrusters
    parts.append(box(3.0, 2.5, 1.2, (0, torso_y + 0.3, 1.8)))
    parts.append(cyl_z(0.5, 1.0, (-0.8, torso_y + 0.2, 2.4)))
    parts.append(cyl_z(0.5, 1.0, (0.8, torso_y + 0.2, 2.4)))

    return combine(*parts)


def build_rx75():
    """RX-75-4 ガンタンク - 15.6m (tank lower body)"""
    # Tank body - no legs, has treads
    parts = []

    tank_body_y = 4.0
    torso_y = 8.5
    head_y = 12.0

    # Tank lower body / hull
    parts.append(box(6.0, 3.5, 8.0, (0, tank_body_y * 0.5, 0)))
    # Treads left/right
    parts.append(box(1.5, 3.5, 8.5, (-3.5, tank_body_y * 0.5, 0)))
    parts.append(box(1.5, 3.5, 8.5, (3.5, tank_body_y * 0.5, 0)))
    # Tread detail wheels
    for i in range(-3, 4):
        parts.append(cyl_z(0.6, 1.6, (-3.5, 1.5, i * 1.2)))
        parts.append(cyl_z(0.6, 1.6, (3.5, 1.5, i * 1.2)))
    # Upper tank body
    parts.append(box(5.0, 2.0, 6.0, (0, tank_body_y + 1.0, 0)))
    # Torso
    parts.append(box(3.5, 3.5, 2.2, (0, torso_y, 0)))
    # Head
    parts.append(box(2.0, 1.8, 1.8, (0, head_y, 0)))
    # Main cannons (two large cannons on shoulders)
    parts.append(cyl_z(0.7, 5.0, (-2.5, torso_y + 1.2, -2.0)))
    parts.append(cyl_z(0.7, 5.0, (2.5, torso_y + 1.2, -2.0)))
    # Cannon muzzle brakes
    parts.append(cyl_z(0.55, 0.6, (-2.5, torso_y + 1.2, -4.5)))
    parts.append(cyl_z(0.55, 0.6, (2.5, torso_y + 1.2, -4.5)))
    # Arms (short arms with missile pods)
    parts.append(box(1.2, 1.0, 2.5, (-2.8, torso_y - 0.5, 0)))
    parts.append(box(1.2, 1.0, 2.5, (2.8, torso_y - 0.5, 0)))
    # Sensor eye on head
    parts.append(box(1.2, 0.4, 0.1, (0, head_y + 0.2, -0.95)))

    return combine(*parts)


def build_rgm79():
    """RGM-79 ジム - 18.0m"""
    parts, d = humanoid_base()
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    # GM head - rounded with visor strip
    parts.append(sphere(1.05, (0, d['head_y'] + 0.1, 0)))
    # Visor strip (full width)
    parts.append(box(1.7, 0.35, 0.15, (0, d['head_y'] + 0.05, -0.9)))
    # Single antenna
    parts.append(cyl(0.07, 1.2, (0, head_top + 0.7, -0.4)))
    # Small shoulder armor
    parts.append(box(1.8, 1.2, 1.6, (-shoulder_x, shoulder_y + 0.4, 0)))
    parts.append(box(1.8, 1.2, 1.6, (shoulder_x, shoulder_y + 0.4, 0)))
    # Shield (left arm)
    parts.append(box(1.4, 3.0, 0.3, (-arm_x - 0.8, d['larm_y'], 0.2)))
    # Beam spray gun (right hand)
    parts.append(box(0.35, 0.3, 2.2, (arm_x, d['hand_y'], -1.0)))
    # Backpack
    parts.append(box(2.2, 1.8, 0.9, (0, d['torso_y'] + 0.3, 1.5)))
    parts.append(cyl_z(0.38, 0.7, (-0.6, d['torso_y'] + 0.1, 1.95)))
    parts.append(cyl_z(0.38, 0.7, (0.6, d['torso_y'] + 0.1, 1.95)))

    return combine(*parts)


def build_rb79():
    """RB-79 ボール - 12.0m"""
    parts = []

    center_y = 5.5

    # Main spherical body
    parts.append(sphere(3.5, (0, center_y, 0), subdivisions=3))
    # 180mm cannon
    parts.append(cyl_z(0.5, 5.5, (0, center_y + 1.5, -4.5)))
    parts.append(cyl_z(0.35, 0.7, (0, center_y + 1.5, -7.1)))
    # Cannon mount
    parts.append(box(1.2, 1.2, 0.5, (0, center_y + 1.5, -2.0)))
    # Manipulator arms (2)
    parts.append(cyl(0.25, 2.5, (-2.8, center_y - 0.5, -1.0)))
    parts.append(cyl(0.25, 2.5, (2.8, center_y - 0.5, -1.0)))
    # Hand/claw at arm end
    parts.append(box(0.6, 0.5, 0.5, (-2.8, center_y - 2.2, -0.8)))
    parts.append(box(0.6, 0.5, 0.5, (2.8, center_y - 2.2, -0.8)))
    # Thruster nozzles (bottom)
    parts.append(cyl_z(0.6, 0.8, (0, center_y - 3.2, 0.5)))
    parts.append(cyl_z(0.4, 0.6, (-1.2, center_y - 3.0, 0.5)))
    parts.append(cyl_z(0.4, 0.6, (1.2, center_y - 3.0, 0.5)))
    # Sensor dome on top
    parts.append(sphere(0.5, (0, center_y + 3.5, 0)))
    # Viewport
    parts.append(box(0.8, 0.5, 0.1, (0, center_y + 0.5, -3.55)))

    return combine(*parts)
