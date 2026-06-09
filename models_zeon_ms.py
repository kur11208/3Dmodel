"""Zeon MS models."""
from shapes import box, cyl, cyl_z, sphere, cone, cone_z, combine, T, Rx, Ry, Rz
from models_federation import humanoid_base
import numpy as np


def build_ms05():
    """MS-05B ザクI - 17.4m"""
    parts, d = humanoid_base(
        torso_w=3.6, torso_h=3.2,
        head_w=1.7, head_h=1.6,
        shoulder_w=1.8, shoulder_h=1.3,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    # Zaku I monocular head
    parts.append(sphere(0.95, (0, d['head_y'] + 0.1, 0)))
    # Monocular (single eye)
    parts.append(cyl_z(0.35, 0.15, (0, d['head_y'] + 0.15, -0.92)))
    # Antenna
    parts.append(cyl(0.06, 1.0, (0.4, head_top + 0.6, -0.5)))
    # Power pipe on left shoulder
    for i in range(6):
        parts.append(cyl_z(0.15, 0.25, (-shoulder_x + 0.2, shoulder_y + 0.2 - i * 0.35, -0.95)))
    # Left shoulder spike
    parts.append(cone_z(0.5, 1.2, (-shoulder_x, shoulder_y + 1.0, -0.5)))
    # Shoulder armor (bulkier on left)
    parts.append(box(2.2, 1.5, 2.0, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(1.8, 1.3, 1.8, (shoulder_x, shoulder_y, 0)))
    # Heat hawk (axe weapon, right hand)
    parts.append(box(0.2, 1.5, 0.2, (arm_x, d['hand_y'] - 0.5, 0)))
    parts.append(box(0.8, 0.8, 0.15, (arm_x - 0.3, d['hand_y'] - 1.3, 0)))
    # Backpack
    parts.append(box(2.0, 1.8, 0.8, (0, d['torso_y'] + 0.2, 1.4)))
    parts.append(cyl_z(0.35, 0.6, (0, d['torso_y'] + 0.0, 1.85)))

    return combine(*parts)


def build_ms06f():
    """MS-06F ザクII - 17.5m"""
    parts, d = humanoid_base()
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    # Zaku II head
    parts.append(sphere(1.0, (0, d['head_y'] + 0.1, 0)))
    # Monocular eye
    parts.append(cyl_z(0.38, 0.15, (0.3, d['head_y'] + 0.2, -0.93)))
    # Antenna
    parts.append(cyl(0.06, 1.1, (0.5, head_top + 0.65, -0.4)))
    # Head crest
    parts.append(box(0.4, 0.4, 1.5, (0, head_top + 0.1, 0.1)))
    # Power pipes (left shoulder)
    for i in range(7):
        parts.append(cyl_z(0.12, 0.3, (-shoulder_x + 0.15, shoulder_y + 0.3 - i * 0.32, -0.98)))
    # Left shoulder spike
    parts.append(cone_z(0.55, 1.4, (-shoulder_x, shoulder_y + 1.05, -0.4)))
    # Shoulder armor
    parts.append(box(2.3, 1.5, 2.1, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(2.0, 1.4, 2.0, (shoulder_x, shoulder_y, 0)))
    # Zaku machine gun (right arm)
    parts.append(box(0.35, 0.3, 3.2, (arm_x, d['larm_y'] + 0.3, -1.5)))
    parts.append(cyl(0.18, 0.6, (arm_x, d['larm_y'] + 0.5, 0)))  # drum magazine
    # Heat hawk on backpack
    parts.append(box(0.15, 1.2, 0.15, (0.8, d['torso_y'] + 0.5, 1.2)))
    # Backpack
    parts.append(box(2.2, 2.0, 0.9, (0, d['torso_y'] + 0.4, 1.55)))
    parts.append(cyl_z(0.38, 0.7, (-0.6, d['torso_y'] + 0.15, 2.0)))
    parts.append(cyl_z(0.38, 0.7, (0.6, d['torso_y'] + 0.15, 2.0)))

    return combine(*parts)


def build_ms06s():
    """MS-06S ザクII 指揮官型 (シャア専用) - 17.5m"""
    parts, d = humanoid_base()
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    # Commander head with fin
    parts.append(sphere(1.0, (0, d['head_y'] + 0.1, 0)))
    parts.append(cyl_z(0.38, 0.15, (0.3, d['head_y'] + 0.2, -0.93)))
    # Commander fin antenna
    parts.append(box(0.3, 1.5, 0.1, (0, head_top + 0.85, -0.6)))
    parts.append(box(0.08, 1.2, 0.06, (-0.4, head_top + 0.75, -0.6), Rz(-15)))
    parts.append(box(0.08, 1.2, 0.06, (0.4, head_top + 0.75, -0.6), Rz(15)))
    # Power pipes
    for i in range(7):
        parts.append(cyl_z(0.12, 0.3, (-shoulder_x + 0.15, shoulder_y + 0.3 - i * 0.32, -0.98)))
    # Commander shoulder spike (larger)
    parts.append(cone_z(0.65, 1.7, (-shoulder_x, shoulder_y + 1.15, -0.3)))
    parts.append(box(2.3, 1.5, 2.1, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(2.0, 1.4, 2.0, (shoulder_x, shoulder_y, 0)))
    # Machine gun
    parts.append(box(0.35, 0.3, 3.2, (arm_x, d['larm_y'] + 0.3, -1.5)))
    # Enhanced backpack (high mobility)
    parts.append(box(2.5, 2.2, 1.0, (0, d['torso_y'] + 0.4, 1.6)))
    parts.append(cyl_z(0.45, 0.8, (-0.8, d['torso_y'] + 0.15, 2.1)))
    parts.append(cyl_z(0.45, 0.8, (0, d['torso_y'] + 0.15, 2.1)))
    parts.append(cyl_z(0.45, 0.8, (0.8, d['torso_y'] + 0.15, 2.1)))

    return combine(*parts)


def build_ms06j():
    """MS-06J ザクII 陸戦型 - 17.5m"""
    parts, d = humanoid_base()
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    parts.append(sphere(1.0, (0, d['head_y'] + 0.1, 0)))
    parts.append(cyl_z(0.38, 0.15, (0.3, d['head_y'] + 0.2, -0.93)))
    parts.append(cyl(0.06, 1.1, (0.5, head_top + 0.65, -0.4)))
    for i in range(7):
        parts.append(cyl_z(0.12, 0.3, (-shoulder_x + 0.15, shoulder_y + 0.3 - i * 0.32, -0.98)))
    parts.append(cone_z(0.55, 1.4, (-shoulder_x, shoulder_y + 1.05, -0.4)))
    parts.append(box(2.3, 1.5, 2.1, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(2.0, 1.4, 2.0, (shoulder_x, shoulder_y, 0)))
    # Ground-type backpack (no flight, larger power plant)
    parts.append(box(2.8, 2.0, 1.0, (0, d['torso_y'] + 0.3, 1.5)))
    # 175mm cannon (ground weapon)
    parts.append(cyl_z(0.6, 4.5, (arm_x, d['larm_y'], -2.0)))
    parts.append(cyl_z(0.4, 0.6, (arm_x, d['larm_y'], -4.3)))

    return combine(*parts)


def build_ms06r():
    """MS-06R ザクII 高機動型 - 17.5m"""
    parts, d = humanoid_base()
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    parts.append(sphere(1.0, (0, d['head_y'] + 0.1, 0)))
    parts.append(cyl_z(0.38, 0.15, (0.3, d['head_y'] + 0.2, -0.93)))
    parts.append(cyl(0.06, 1.1, (0.5, head_top + 0.65, -0.4)))
    for i in range(7):
        parts.append(cyl_z(0.12, 0.3, (-shoulder_x + 0.15, shoulder_y + 0.3 - i * 0.32, -0.98)))
    parts.append(cone_z(0.55, 1.4, (-shoulder_x, shoulder_y + 1.05, -0.4)))
    parts.append(box(2.3, 1.5, 2.1, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(2.0, 1.4, 2.0, (shoulder_x, shoulder_y, 0)))
    # High-mobility thruster legs
    parts.append(cyl_z(0.55, 1.2, (-1.5, 2.0, 1.2)))
    parts.append(cyl_z(0.55, 1.2, (1.5, 2.0, 1.2)))
    # Large backpack with multiple thrusters
    parts.append(box(2.8, 2.5, 1.2, (0, d['torso_y'] + 0.5, 1.7)))
    parts.append(cyl_z(0.5, 1.0, (-0.9, d['torso_y'] + 0.2, 2.3)))
    parts.append(cyl_z(0.5, 1.0, (0, d['torso_y'] + 0.2, 2.3)))
    parts.append(cyl_z(0.5, 1.0, (0.9, d['torso_y'] + 0.2, 2.3)))
    # Machine gun
    parts.append(box(0.35, 0.3, 3.2, (arm_x, d['larm_y'] + 0.3, -1.5)))

    return combine(*parts)


def build_ms07b():
    """MS-07B グフ - 18.2m"""
    parts, d = humanoid_base(
        torso_w=4.0, torso_h=3.8, torso_d=2.3,
        shoulder_w=2.2, shoulder_h=1.6,
        uarm_r=0.7,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    # Gouf head - rounder, different monocular
    parts.append(sphere(1.05, (0, d['head_y'] + 0.15, 0)))
    # Monocular with heat radiator fin on head
    parts.append(cyl_z(0.42, 0.18, (0, d['head_y'] + 0.2, -0.97)))
    # Heat radiator fin
    parts.append(box(0.08, 1.8, 1.2, (0, head_top + 0.05, 0.3)))
    # Large shoulder armor
    parts.append(box(2.5, 1.8, 2.2, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(2.5, 1.8, 2.2, (shoulder_x, shoulder_y, 0)))
    # Shoulder spike on both
    parts.append(cone_z(0.6, 1.5, (-shoulder_x, shoulder_y + 1.1, -0.3)))
    parts.append(cone_z(0.6, 1.5, (shoulder_x, shoulder_y + 1.1, -0.3)))
    # Heat rod (whip, right hand) - coiled representation
    for i in range(5):
        parts.append(cyl(0.1, 0.8, (arm_x + 0.3 + i * 0.2, d['hand_y'] - 1.5 - i * 0.3, 0)))
    # Heat sword (left hand)
    parts.append(box(0.15, 2.5, 0.1, (-arm_x, d['hand_y'] - 1.0, 0)))
    # Finger guns on right arm (5-barrel)
    for i in range(5):
        parts.append(cyl_z(0.08, 0.8, (arm_x - 0.25 + i * 0.12, d['hand_y'] - 0.4, -0.95)))
    # Backpack
    parts.append(box(2.5, 2.2, 1.0, (0, d['torso_y'] + 0.4, 1.6)))
    parts.append(cyl_z(0.42, 0.8, (-0.7, d['torso_y'] + 0.1, 2.1)))
    parts.append(cyl_z(0.42, 0.8, (0.7, d['torso_y'] + 0.1, 2.1)))

    return combine(*parts)


def build_ms09():
    """MS-09 ドム - 18.6m"""
    parts, d = humanoid_base(
        torso_w=4.5, torso_h=4.2, torso_d=2.8,
        head_w=2.0, head_h=1.9,
        shoulder_w=2.8, shoulder_h=2.0, shoulder_d=2.5,
        uarm_r=0.8, uarm_h=3.0,
        larm_r=0.7,
        hip_w=4.0, hip_h=2.0,
        uleg_w=2.0, uleg_h=4.2, uleg_d=2.5,
        lleg_w=2.8, lleg_h=3.0, lleg_d=3.0,
        foot_w=2.0, foot_h=1.0, foot_d=3.5,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    # Dom head - large mono-eye with face mask
    parts.append(box(2.0, 1.9, 1.8, (0, d['head_y'], 0)))
    parts.append(cyl_z(0.5, 0.2, (0, d['head_y'] + 0.3, -0.95)))
    # Crest on head
    parts.append(box(1.5, 0.6, 0.5, (0, head_top + 0.2, 0.3)))
    # Large rounded shoulders
    parts.append(sphere(1.8, (-shoulder_x, shoulder_y, 0)))
    parts.append(sphere(1.8, (shoulder_x, shoulder_y, 0)))
    # Giant skirt armor
    parts.append(box(5.0, 1.2, 3.5, (0, d['hip_y'] - 0.5, 0)))
    # Front skirt flaps
    parts.append(box(1.5, 2.5, 0.4, (-1.2, d['hip_y'] - 1.5, -1.8)))
    parts.append(box(1.5, 2.5, 0.4, (1.2, d['hip_y'] - 1.5, -1.8)))
    # Heat saber (right hand)
    parts.append(box(0.15, 3.5, 0.1, (arm_x, d['hand_y'] - 1.5, 0)))
    # Giant bazooka (left arm)
    parts.append(cyl_z(0.65, 5.0, (-arm_x, d['larm_y'], -2.2)))
    # Dom hover jets (bottom of skirt)
    parts.append(cyl_z(0.9, 0.8, (-1.5, d['hip_y'] - 1.8, 1.2)))
    parts.append(cyl_z(0.9, 0.8, (1.5, d['hip_y'] - 1.8, 1.2)))
    # Backpack
    parts.append(box(3.0, 2.5, 1.2, (0, d['torso_y'] + 0.5, 1.9)))
    parts.append(cyl_z(0.5, 1.0, (-0.9, d['torso_y'] + 0.2, 2.5)))
    parts.append(cyl_z(0.5, 1.0, (0.9, d['torso_y'] + 0.2, 2.5)))

    return combine(*parts)


def build_ms09r():
    """MS-09R リック・ドム - 18.6m (space use Dom)"""
    parts, d = humanoid_base(
        torso_w=4.5, torso_h=4.2, torso_d=2.8,
        head_w=2.0, head_h=1.9,
        shoulder_w=2.8, shoulder_h=2.0, shoulder_d=2.5,
        uarm_r=0.8, uarm_h=3.0,
        uleg_w=2.0, uleg_h=4.2, uleg_d=2.5,
        lleg_w=2.8, lleg_h=3.0, lleg_d=3.0,
        foot_w=2.0, foot_h=1.0, foot_d=3.5,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    parts.append(box(2.0, 1.9, 1.8, (0, d['head_y'], 0)))
    parts.append(cyl_z(0.5, 0.2, (0, d['head_y'] + 0.3, -0.95)))
    parts.append(box(1.5, 0.6, 0.5, (0, head_top + 0.2, 0.3)))
    parts.append(sphere(1.8, (-shoulder_x, shoulder_y, 0)))
    parts.append(sphere(1.8, (shoulder_x, shoulder_y, 0)))
    parts.append(box(5.0, 1.2, 3.5, (0, d['hip_y'] - 0.5, 0)))
    parts.append(box(1.5, 2.5, 0.4, (-1.2, d['hip_y'] - 1.5, -1.8)))
    parts.append(box(1.5, 2.5, 0.4, (1.2, d['hip_y'] - 1.5, -1.8)))
    parts.append(box(0.15, 3.5, 0.1, (arm_x, d['hand_y'] - 1.5, 0)))
    parts.append(cyl_z(0.65, 5.0, (-arm_x, d['larm_y'], -2.2)))
    # Rick Dom: large thrusters on legs instead of hover jets
    parts.append(cyl_z(0.8, 1.5, (-1.5, 2.5, 1.5)))
    parts.append(cyl_z(0.8, 1.5, (1.5, 2.5, 1.5)))
    # Enhanced backpack for space
    parts.append(box(3.5, 2.8, 1.4, (0, d['torso_y'] + 0.6, 2.0)))
    parts.append(cyl_z(0.55, 1.2, (-1.1, d['torso_y'] + 0.25, 2.7)))
    parts.append(cyl_z(0.55, 1.2, (0, d['torso_y'] + 0.25, 2.7)))
    parts.append(cyl_z(0.55, 1.2, (1.1, d['torso_y'] + 0.25, 2.7)))

    return combine(*parts)


def build_ms14a():
    """MS-14A ゲルググ - 19.2m"""
    parts, d = humanoid_base(
        torso_w=4.2, torso_h=4.0, torso_d=2.5,
        head_w=2.0, head_h=2.0,
        shoulder_w=2.3, shoulder_h=1.8, shoulder_d=2.2,
        uarm_r=0.75, uarm_h=3.2,
        larm_r=0.65,
        uleg_w=1.8, uleg_h=4.0,
        lleg_w=1.6, lleg_h=3.8,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    # Gelgoog head - distinctive with crest
    parts.append(sphere(1.1, (0, d['head_y'] + 0.15, 0)))
    parts.append(cyl_z(0.45, 0.2, (0, d['head_y'] + 0.25, -1.0)))
    # Distinctive head crest/horns
    parts.append(box(2.0, 0.5, 0.4, (0, head_top + 0.15, 0.2)))
    parts.append(box(0.3, 0.4, 1.0, (-0.9, head_top + 0.1, 0.5)))
    parts.append(box(0.3, 0.4, 1.0, (0.9, head_top + 0.1, 0.5)))
    # Large rounded shoulder armor
    parts.append(box(2.5, 2.0, 2.4, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(2.5, 2.0, 2.4, (shoulder_x, shoulder_y, 0)))
    # Gelgoog beam naginata (two-ended beam weapon)
    parts.append(box(0.2, 0.2, 6.0, (arm_x, d['hand_y'] - 0.5, -1.0)))
    parts.append(box(0.5, 0.5, 0.3, (arm_x, d['hand_y'] - 0.5, -4.2)))
    parts.append(box(0.5, 0.5, 0.3, (arm_x, d['hand_y'] - 0.5, 2.2)))
    # Gelgoog shield (large, distinctive shape)
    parts.append(box(2.5, 4.5, 0.4, (-arm_x - 1.0, d['larm_y'], 0.3)))
    parts.append(box(1.8, 1.0, 0.4, (-arm_x - 1.0, d['larm_y'] + 2.5, 0.3)))
    # Backpack
    parts.append(box(3.0, 2.5, 1.2, (0, d['torso_y'] + 0.5, 1.8)))
    parts.append(cyl_z(0.5, 1.0, (-0.9, d['torso_y'] + 0.2, 2.4)))
    parts.append(cyl_z(0.5, 1.0, (0.9, d['torso_y'] + 0.2, 2.4)))

    return combine(*parts)


def build_ms14s():
    """MS-14S ゲルググ 指揮官型 (シャア専用) - 19.2m"""
    parts, d = humanoid_base(
        torso_w=4.2, torso_h=4.0, torso_d=2.5,
        head_w=2.0, head_h=2.0,
        shoulder_w=2.3, shoulder_h=1.8, shoulder_d=2.2,
        uarm_r=0.75, uarm_h=3.2,
        larm_r=0.65,
        uleg_w=1.8, uleg_h=4.0,
        lleg_w=1.6, lleg_h=3.8,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    parts.append(sphere(1.1, (0, d['head_y'] + 0.15, 0)))
    parts.append(cyl_z(0.45, 0.2, (0, d['head_y'] + 0.25, -1.0)))
    parts.append(box(2.0, 0.5, 0.4, (0, head_top + 0.15, 0.2)))
    parts.append(box(0.3, 0.4, 1.0, (-0.9, head_top + 0.1, 0.5)))
    parts.append(box(0.3, 0.4, 1.0, (0.9, head_top + 0.1, 0.5)))
    # Commander fin
    parts.append(box(0.25, 1.6, 0.1, (0, head_top + 0.9, -0.8)))
    parts.append(box(2.5, 2.0, 2.4, (-shoulder_x, shoulder_y, 0)))
    parts.append(box(2.5, 2.0, 2.4, (shoulder_x, shoulder_y, 0)))
    # Beam naginata
    parts.append(box(0.2, 0.2, 6.0, (arm_x, d['hand_y'] - 0.5, -1.0)))
    parts.append(box(0.5, 0.5, 0.3, (arm_x, d['hand_y'] - 0.5, -4.2)))
    parts.append(box(0.5, 0.5, 0.3, (arm_x, d['hand_y'] - 0.5, 2.2)))
    # Shield
    parts.append(box(2.5, 4.5, 0.4, (-arm_x - 1.0, d['larm_y'], 0.3)))
    # Enhanced backpack
    parts.append(box(3.5, 2.8, 1.4, (0, d['torso_y'] + 0.6, 2.0)))
    parts.append(cyl_z(0.55, 1.2, (-1.1, d['torso_y'] + 0.25, 2.7)))
    parts.append(cyl_z(0.55, 1.2, (0, d['torso_y'] + 0.25, 2.7)))
    parts.append(cyl_z(0.55, 1.2, (1.1, d['torso_y'] + 0.25, 2.7)))

    return combine(*parts)


def build_ms15():
    """MS-15 ギャン - 18.5m"""
    parts, d = humanoid_base(
        torso_w=4.0, torso_h=3.8, torso_d=2.3,
        head_w=2.0, head_h=2.2,
        shoulder_w=2.2, shoulder_h=1.6,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']
    shoulder_x = d['shoulder_x']
    shoulder_y = d['shoulder_y']

    # Gyan distinctive head - oval with crest
    parts.append(sphere(1.15, (0, d['head_y'] + 0.2, 0)))
    parts.append(cyl_z(0.45, 0.18, (0, d['head_y'] + 0.3, -1.0)))
    # Crest
    parts.append(box(0.3, 2.0, 0.15, (0, head_top + 1.1, -0.2)))
    parts.append(box(1.4, 0.3, 0.15, (0, head_top + 1.9, -0.2)))
    # Shoulder armor - round
    parts.append(sphere(1.6, (-shoulder_x, shoulder_y, 0)))
    parts.append(sphere(1.6, (shoulder_x, shoulder_y, 0)))
    # Gyan beam sword (right hand)
    parts.append(box(0.18, 3.0, 0.08, (arm_x, d['hand_y'] - 1.0, 0)))
    # Large Gyan shield (left arm) - distinctive shape with needle missiles
    parts.append(box(2.8, 5.0, 0.4, (-arm_x - 1.1, d['larm_y'], 0)))
    # Needle missiles on shield edge
    for i in range(4):
        parts.append(cone_z(0.12, 0.6, (-arm_x - 2.4, d['larm_y'] + 1.5 - i * 1.0, -0.2)))
    # Mine disc launcher (right shoulder)
    parts.append(cyl_z(0.5, 0.3, (shoulder_x, shoulder_y, -1.2)))
    # Backpack
    parts.append(box(2.5, 2.2, 1.0, (0, d['torso_y'] + 0.4, 1.6)))
    parts.append(cyl_z(0.45, 0.8, (-0.7, d['torso_y'] + 0.15, 2.1)))
    parts.append(cyl_z(0.45, 0.8, (0.7, d['torso_y'] + 0.15, 2.1)))

    return combine(*parts)


def build_msm03():
    """MSM-03 ゴッグ - 18.3m (amphibious)"""
    parts, d = humanoid_base(
        torso_w=5.0, torso_h=5.0, torso_d=3.5,
        head_w=2.5, head_h=2.0,
        shoulder_w=3.0, shoulder_h=2.5, shoulder_d=3.0,
        uarm_r=1.0, uarm_h=3.5,
        larm_r=1.2, larm_h=3.0,
        hip_w=4.5, hip_h=2.5,
        uleg_w=2.5, uleg_h=4.0, uleg_d=2.8,
        lleg_w=2.2, lleg_h=3.5, lleg_d=3.5,
        foot_w=3.0, foot_h=1.2, foot_d=4.0,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']

    # Gogg head - large rounded with single eye
    parts.append(sphere(1.6, (0, d['head_y'] + 0.2, 0)))
    parts.append(cyl_z(0.55, 0.2, (0, d['head_y'] + 0.4, -1.45)))
    # Gogg forearms - distinctive cylindrical claws
    parts.append(cyl_z(0.9, 1.5, (-arm_x, d['hand_y'] - 0.5, -0.8)))
    parts.append(cyl_z(0.9, 1.5, (arm_x, d['hand_y'] - 0.5, -0.8)))
    # Claw fingers
    for i in range(4):
        angle = i * 90
        cx = arm_x + 0.6 * np.sin(np.radians(angle))
        cz = -1.6 + 0.6 * np.cos(np.radians(angle))
        parts.append(box(0.25, 0.25, 0.8, (-cx, d['hand_y'] - 0.8, cz)))
        parts.append(box(0.25, 0.25, 0.8, (cx, d['hand_y'] - 0.8, cz)))
    # Torpedo launchers in chest
    parts.append(cyl_z(0.4, 0.5, (-0.8, d['torso_y'] + 0.5, -1.8)))
    parts.append(cyl_z(0.4, 0.5, (0.8, d['torso_y'] + 0.5, -1.8)))
    # Water jet propulsion (back/bottom)
    parts.append(cyl_z(0.8, 1.0, (0, d['torso_y'] - 0.5, 2.0)))
    parts.append(cyl_z(0.6, 0.8, (-1.2, 2.5, 1.8)))
    parts.append(cyl_z(0.6, 0.8, (1.2, 2.5, 1.8)))

    return combine(*parts)


def build_msm04():
    """MSM-04 アッガイ - 18.4m (amphibious)"""
    parts, d = humanoid_base(
        torso_w=4.5, torso_h=4.5, torso_d=3.2,
        head_w=2.2, head_h=2.0,
        shoulder_w=2.8, shoulder_h=2.3, shoulder_d=2.8,
        uarm_r=0.9, uarm_h=3.2,
        larm_r=1.0, larm_h=2.8,
        hip_w=4.2, hip_h=2.2,
        uleg_w=2.2, uleg_h=3.8, uleg_d=2.5,
        lleg_w=2.0, lleg_h=3.2, lleg_d=3.0,
        foot_w=2.5, foot_h=1.0, foot_d=3.8,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']

    # Acguy head - rounded dome
    parts.append(sphere(1.45, (0, d['head_y'] + 0.2, 0)))
    parts.append(cyl_z(0.5, 0.2, (0, d['head_y'] + 0.4, -1.38)))
    # Acguy forearm claws
    parts.append(cyl_z(0.8, 1.5, (-arm_x, d['hand_y'] - 0.5, -0.7)))
    parts.append(cyl_z(0.8, 1.5, (arm_x, d['hand_y'] - 0.5, -0.7)))
    # Distinctive Acguy claws (curved)
    parts.append(box(0.3, 1.5, 0.2, (-arm_x, d['hand_y'] - 1.8, -1.0)))
    parts.append(box(0.3, 1.5, 0.2, (-arm_x - 0.4, d['hand_y'] - 1.8, -0.8)))
    parts.append(box(0.3, 1.5, 0.2, (-arm_x + 0.4, d['hand_y'] - 1.8, -0.8)))
    parts.append(box(0.3, 1.5, 0.2, (arm_x, d['hand_y'] - 1.8, -1.0)))
    parts.append(box(0.3, 1.5, 0.2, (arm_x - 0.4, d['hand_y'] - 1.8, -0.8)))
    parts.append(box(0.3, 1.5, 0.2, (arm_x + 0.4, d['hand_y'] - 1.8, -0.8)))
    # Missile launchers (head-mounted)
    parts.append(cyl_z(0.3, 0.8, (-0.6, head_top + 0.3, -1.2)))
    parts.append(cyl_z(0.3, 0.8, (0.6, head_top + 0.3, -1.2)))
    # Backpack thrusters
    parts.append(box(3.0, 2.5, 1.0, (0, d['torso_y'] + 0.3, 1.8)))
    parts.append(cyl_z(0.5, 0.9, (0, d['torso_y'] + 0.1, 2.4)))

    return combine(*parts)


def build_msm07():
    """MSM-07 ズゴック - 18.4m (amphibious)"""
    parts, d = humanoid_base(
        torso_w=4.8, torso_h=4.8, torso_d=3.3,
        head_w=2.4, head_h=2.2,
        shoulder_w=3.0, shoulder_h=2.5, shoulder_d=3.0,
        uarm_r=1.0, uarm_h=3.5,
        larm_r=1.1, larm_h=3.2,
        hip_w=4.5, hip_h=2.3,
        uleg_w=2.3, uleg_h=4.0, uleg_d=2.8,
        lleg_w=2.1, lleg_h=3.5, lleg_d=3.5,
        foot_w=2.8, foot_h=1.1, foot_d=4.0,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']

    # Z'Gok head - pointed crab-like
    parts.append(sphere(1.5, (0, d['head_y'] + 0.2, 0)))
    # Multiple sensor eyes
    parts.append(cyl_z(0.25, 0.15, (-0.5, d['head_y'] + 0.4, -1.42)))
    parts.append(cyl_z(0.25, 0.15, (0.5, d['head_y'] + 0.4, -1.42)))
    parts.append(cyl_z(0.25, 0.15, (0, d['head_y'] + 0.7, -1.35)))
    # Head top fin/crest
    parts.append(box(0.5, 1.2, 0.8, (0, head_top + 0.6, 0.3)))
    # Mega particle gun (chest)
    parts.append(cyl_z(0.6, 0.5, (0, d['torso_y'] + 0.8, -1.7)))
    # Torpedo launchers
    parts.append(cyl_z(0.35, 0.5, (-0.9, d['torso_y'] + 0.2, -1.75)))
    parts.append(cyl_z(0.35, 0.5, (0.9, d['torso_y'] + 0.2, -1.75)))
    # Z'Gok claws (distinctive 5-claw arms)
    parts.append(cyl_z(1.0, 1.5, (-arm_x, d['hand_y'] - 0.4, -0.7)))
    parts.append(cyl_z(1.0, 1.5, (arm_x, d['hand_y'] - 0.4, -0.7)))
    # Claws
    for i in range(5):
        angle = i * 72
        cx_off = 0.8 * np.sin(np.radians(angle))
        cz_off = -1.8 + 0.8 * np.cos(np.radians(angle))
        parts.append(box(0.2, 0.2, 1.0, (-arm_x + cx_off * 0.5, d['hand_y'] - 1.2, cz_off + 0.5)))
        parts.append(box(0.2, 0.2, 1.0, (arm_x - cx_off * 0.5, d['hand_y'] - 1.2, cz_off + 0.5)))
    # Back propulsion
    parts.append(box(3.2, 2.8, 1.2, (0, d['torso_y'] + 0.4, 2.0)))
    parts.append(cyl_z(0.7, 1.2, (0, d['torso_y'] + 0.1, 2.65)))
    parts.append(cyl_z(0.5, 1.0, (-1.2, d['torso_y'] + 0.1, 2.6)))
    parts.append(cyl_z(0.5, 1.0, (1.2, d['torso_y'] + 0.1, 2.6)))

    return combine(*parts)


def build_msm07s():
    """MSM-07S ズゴック 指揮官型 - 18.4m"""
    # Same as Z'Gok but with commander antenna
    parts, d = humanoid_base(
        torso_w=4.8, torso_h=4.8, torso_d=3.3,
        head_w=2.4, head_h=2.2,
        shoulder_w=3.0, shoulder_h=2.5, shoulder_d=3.0,
        uarm_r=1.0, uarm_h=3.5,
        larm_r=1.1, larm_h=3.2,
        hip_w=4.5, hip_h=2.3,
        uleg_w=2.3, uleg_h=4.0, uleg_d=2.8,
        lleg_w=2.1, lleg_h=3.5, lleg_d=3.5,
        foot_w=2.8, foot_h=1.1, foot_d=4.0,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']

    parts.append(sphere(1.5, (0, d['head_y'] + 0.2, 0)))
    parts.append(cyl_z(0.25, 0.15, (-0.5, d['head_y'] + 0.4, -1.42)))
    parts.append(cyl_z(0.25, 0.15, (0.5, d['head_y'] + 0.4, -1.42)))
    parts.append(cyl_z(0.25, 0.15, (0, d['head_y'] + 0.7, -1.35)))
    # Commander fin
    parts.append(box(0.5, 1.2, 0.8, (0, head_top + 0.6, 0.3)))
    parts.append(box(0.25, 1.8, 0.1, (0, head_top + 1.0, -0.5)))
    parts.append(cyl_z(0.6, 0.5, (0, d['torso_y'] + 0.8, -1.7)))
    parts.append(cyl_z(0.35, 0.5, (-0.9, d['torso_y'] + 0.2, -1.75)))
    parts.append(cyl_z(0.35, 0.5, (0.9, d['torso_y'] + 0.2, -1.75)))
    parts.append(cyl_z(1.0, 1.5, (-arm_x, d['hand_y'] - 0.4, -0.7)))
    parts.append(cyl_z(1.0, 1.5, (arm_x, d['hand_y'] - 0.4, -0.7)))
    for i in range(5):
        angle = i * 72
        cx_off = 0.8 * np.sin(np.radians(angle))
        cz_off = -1.8 + 0.8 * np.cos(np.radians(angle))
        parts.append(box(0.2, 0.2, 1.0, (-arm_x + cx_off * 0.5, d['hand_y'] - 1.2, cz_off + 0.5)))
        parts.append(box(0.2, 0.2, 1.0, (arm_x - cx_off * 0.5, d['hand_y'] - 1.2, cz_off + 0.5)))
    parts.append(box(3.2, 2.8, 1.2, (0, d['torso_y'] + 0.4, 2.0)))
    parts.append(cyl_z(0.7, 1.2, (0, d['torso_y'] + 0.1, 2.65)))
    parts.append(cyl_z(0.5, 1.0, (-1.2, d['torso_y'] + 0.1, 2.6)))
    parts.append(cyl_z(0.5, 1.0, (1.2, d['torso_y'] + 0.1, 2.6)))

    return combine(*parts)


def build_msm10():
    """MSM-10 ゾック - 25.6m (amphibious assault)"""
    parts = []

    # Zock is very different - no neck, massive torso, stubby legs
    body_y = 8.0
    # Spherical-ish main body
    parts.append(sphere(7.0, (0, body_y, 0), subdivisions=3))
    # Head integrated into body top
    head_y = body_y + 6.5
    parts.append(sphere(2.5, (0, head_y, 0), subdivisions=2))
    # Multiple eyes (6 sensor eyes around head)
    for i in range(6):
        angle = i * 60
        ex = 2.2 * np.sin(np.radians(angle))
        ez = -2.2 * np.cos(np.radians(angle))
        parts.append(cyl_z(0.35, 0.15, (ex, head_y + 0.3, ez)))
    # Stubby legs
    parts.append(box(3.5, 4.0, 3.5, (-3.0, 2.5, 0)))
    parts.append(box(3.5, 4.0, 3.5, (3.0, 2.5, 0)))
    parts.append(box(4.0, 1.0, 5.0, (-3.0, 0.5, 0)))
    parts.append(box(4.0, 1.0, 5.0, (3.0, 0.5, 0)))
    # 6 arm cannons
    for i in range(3):
        angle = i * 120
        ax = 7.5 * np.sin(np.radians(angle))
        az = -7.5 * np.cos(np.radians(angle))
        parts.append(cyl_z(0.7, 3.0, (ax, body_y + 2.0, az)))
        parts.append(cyl_z(0.7, 3.0, (-ax, body_y + 2.0, az)))
    # Mega particle gun (belly)
    parts.append(cyl_z(1.2, 0.8, (0, body_y - 5.5, -1.5)))

    return combine(*parts)
