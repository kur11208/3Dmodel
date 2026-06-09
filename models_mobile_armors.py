"""Zeon Mobile Armor models."""
from shapes import box, cyl, cyl_z, sphere, cone, cone_z, combine, T, Rx, Ry, Rz
import numpy as np


def build_ma04x():
    """MA-04X ザクレロ - 25.2m (bizarre bird-like MA)"""
    parts = []
    center_y = 12.0

    # Large rounded main body
    parts.append(sphere(6.5, (0, center_y, 0), subdivisions=3))
    # Head/cockpit front
    parts.append(sphere(2.5, (0, center_y + 2.0, -6.0), subdivisions=2))
    # Single eye
    parts.append(cyl_z(0.6, 0.2, (0, center_y + 2.5, -8.4)))
    # Distinctive pincers/claws (front)
    # Upper pincers
    parts.append(box(0.5, 3.0, 0.4, (-2.5, center_y + 1.5, -9.0), Rz(-15)))
    parts.append(box(0.5, 3.0, 0.4, (2.5, center_y + 1.5, -9.0), Rz(15)))
    # Lower pincers
    parts.append(box(0.5, 3.0, 0.4, (-2.0, center_y - 1.5, -9.0), Rz(20)))
    parts.append(box(0.5, 3.0, 0.4, (2.0, center_y - 1.5, -9.0), Rz(-20)))
    # Wing-like arms
    parts.append(box(8.0, 1.0, 2.5, (-8.5, center_y, -1.0)))
    parts.append(box(8.0, 1.0, 2.5, (8.5, center_y, -1.0)))
    # Wing tips with guns
    parts.append(cyl_z(0.5, 3.0, (-13.0, center_y + 0.2, -2.5)))
    parts.append(cyl_z(0.5, 3.0, (13.0, center_y + 0.2, -2.5)))
    # Thruster nozzles (back)
    parts.append(cyl_z(1.2, 1.5, (-1.5, center_y - 0.5, 6.8)))
    parts.append(cyl_z(1.2, 1.5, (1.5, center_y - 0.5, 6.8)))
    parts.append(cyl_z(0.8, 1.0, (0, center_y + 2.0, 6.8)))
    # Bottom fin
    parts.append(box(1.0, 4.0, 0.5, (0, center_y - 5.5, 1.0)))

    return combine(*parts)


def build_ma05():
    """MA-05 ビグロ - 72.6m (space MA, large)"""
    parts = []
    center_y = 12.0

    # Main cylindrical body (very long)
    parts.append(cyl_z(4.0, 30.0, (0, center_y, 0)))
    # Nose cone
    parts.append(cone_z(4.0, 10.0, (0, center_y, -25.0)))
    # Cockpit bulge
    parts.append(sphere(3.0, (0, center_y + 2.5, -18.0)))
    # Eye sensors
    parts.append(cyl_z(0.5, 0.2, (-0.8, center_y + 3.5, -20.8)))
    parts.append(cyl_z(0.5, 0.2, (0.8, center_y + 3.5, -20.8)))
    # Large fins (4 fins)
    parts.append(box(15.0, 1.5, 8.0, (0, center_y, 5.0)))  # horizontal fins
    parts.append(box(1.5, 15.0, 8.0, (0, center_y, 5.0)))  # vertical fins
    # Mega particle cannon (front, large)
    parts.append(cyl_z(2.5, 5.0, (0, center_y, -30.0)))
    # Arm claws (2 large extendable arms)
    parts.append(cyl(1.0, 15.0, (-8.0, center_y, -10.0)))
    parts.append(cyl(1.0, 15.0, (8.0, center_y, -10.0)))
    # Claw tips
    parts.append(box(2.5, 2.5, 3.0, (-8.0, center_y - 7.5, -9.0)))
    parts.append(box(2.5, 2.5, 3.0, (8.0, center_y - 7.5, -9.0)))
    # Thruster (back)
    parts.append(sphere(5.0, (0, center_y, 16.0)))
    parts.append(cyl_z(3.0, 2.0, (-2.0, center_y, 17.5)))
    parts.append(cyl_z(3.0, 2.0, (2.0, center_y, 17.5)))

    return combine(*parts)


def build_ma08():
    """MA-08 ビグ・ザム - 59.6m (massive mobile fortress)"""
    parts = []

    # Main body - giant egg shape
    body_y = 20.0
    parts.append(sphere(16.0, (0, body_y, 0), subdivisions=3))
    # Flat bottom
    parts.append(box(25.0, 5.0, 25.0, (0, 5.0, 0)))
    # Cockpit area
    parts.append(sphere(4.0, (0, body_y + 8.0, -14.0)))
    parts.append(box(6.0, 4.0, 2.0, (0, body_y + 8.0, -17.0)))
    # Giant mono-eye
    parts.append(cyl_z(2.0, 0.5, (0, body_y + 9.5, -17.5)))
    # I-field generator domes (defensive barrier)
    parts.append(sphere(3.0, (0, body_y + 14.0, 0)))
    # Main mega particle cannons (12 cannons around body)
    for i in range(6):
        angle = i * 60
        cx = 16.5 * np.sin(np.radians(angle))
        cz = 16.5 * np.cos(np.radians(angle))
        # Horizontal cannon
        cannon = cyl(1.0, 6.0, (cx, body_y, cz))
        parts.append(cannon)
    # Legs (3 large legs)
    for i in range(3):
        angle = i * 120
        lx = 10.0 * np.sin(np.radians(angle + 60))
        lz = 10.0 * np.cos(np.radians(angle + 60))
        parts.append(cyl_z(2.5, 18.0, (lx, 9.0, lz)))
        parts.append(box(5.0, 2.0, 5.0, (lx, 0.8, lz)))  # foot
    # Large thruster assembly (top)
    parts.append(cyl_z(5.0, 4.0, (0, body_y + 18.0, 0)))
    parts.append(cyl_z(3.5, 3.0, (-4.0, body_y + 20.0, 0)))
    parts.append(cyl_z(3.5, 3.0, (4.0, body_y + 20.0, 0)))

    return combine(*parts)


def build_man08():
    """MAN-08 エルメス - 345.0m (Lalah's Newtype MA)"""
    parts = []
    center_y = 15.0

    # Main body - large disc/saucer shape
    parts.append(cyl_z(18.0, 8.0, (0, center_y, 0), sections=32))
    # Upper dome
    parts.append(sphere(12.0, (0, center_y + 5.0, 0), subdivisions=3))
    # Cockpit sphere (center top)
    parts.append(sphere(4.0, (0, center_y + 12.0, 0)))
    # Cockpit window
    parts.append(cyl_z(2.0, 0.3, (0, center_y + 13.5, -3.8)))
    # Bit launch tubes (8 bits - small remote weapons)
    for i in range(8):
        angle = i * 45
        bx = 14.0 * np.sin(np.radians(angle))
        bz = 14.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(1.0, 1.5, (bx, center_y + 0.5, bz)))
    # Bits (floating at various positions - shown nearby)
    for i in range(8):
        angle = i * 45
        bx = 22.0 * np.sin(np.radians(angle))
        bz = 22.0 * np.cos(np.radians(angle))
        # Each bit is a small diamond/rhombus shape
        parts.append(box(1.5, 1.5, 2.5, (bx, center_y + 5.0, bz)))
        parts.append(cone_z(0.6, 1.5, (bx, center_y + 5.0, bz - 1.5)))
    # Mega particle cannon (underside)
    parts.append(cyl_z(3.0, 4.0, (0, center_y - 5.0, -10.0)))
    # Propulsion rings
    parts.append(cyl_z(20.0, 2.0, (0, center_y - 5.0, 0), sections=48))

    return combine(*parts)


def build_mam07():
    """MAM-07 グラブロ - 73.1m (submarine MA)"""
    parts = []
    center_y = 8.0

    # Main body - large submarine shape
    parts.append(cyl_z(7.0, 50.0, (0, center_y, 0)))
    # Nose (front)
    parts.append(sphere(7.0, (0, center_y, -26.0)))
    # Tail (back)
    parts.append(cone_z(7.0, 12.0, (0, center_y, 25.0)))
    # Cockpit
    parts.append(sphere(3.5, (0, center_y + 5.5, -15.0)))
    parts.append(cyl_z(1.5, 0.3, (0, center_y + 7.0, -17.0)))
    # Conning tower
    parts.append(box(4.0, 6.0, 8.0, (0, center_y + 7.0, -8.0)))
    # Main claws (4 large grabbing arms)
    parts.append(cyl(1.5, 18.0, (-8.0, center_y, -12.0)))
    parts.append(cyl(1.5, 18.0, (8.0, center_y, -12.0)))
    parts.append(cyl(1.5, 18.0, (-8.0, center_y, 6.0)))
    parts.append(cyl(1.5, 18.0, (8.0, center_y, 6.0)))
    # Claw heads
    parts.append(box(4.0, 4.0, 3.0, (-8.0, center_y - 9.0, -12.0)))
    parts.append(box(4.0, 4.0, 3.0, (8.0, center_y - 9.0, -12.0)))
    parts.append(box(4.0, 4.0, 3.0, (-8.0, center_y - 9.0, 6.0)))
    parts.append(box(4.0, 4.0, 3.0, (8.0, center_y - 9.0, 6.0)))
    # Torpedo launchers
    for i in range(4):
        parts.append(cyl_z(0.8, 1.0, (-2.0 + i * 1.2, center_y + 2.0, -27.0)))
    # Mega particle cannons (side)
    parts.append(cyl(2.0, 8.0, (-10.0, center_y + 3.0, -5.0)))
    parts.append(cyl(2.0, 8.0, (10.0, center_y + 3.0, -5.0)))
    # Fins
    parts.append(box(20.0, 0.8, 6.0, (0, center_y, 15.0)))  # horizontal
    parts.append(box(0.8, 10.0, 6.0, (0, center_y + 5.0, 15.0)))  # vertical

    return combine(*parts)


def build_max03():
    """MAX-03 アッザム - 62.0m (atmospheric MA, bowl shape)"""
    parts = []
    center_y = 12.0

    # Main body - inverted bowl / disc shape
    parts.append(cyl_z(16.0, 5.0, (0, center_y, 0), sections=32))
    # Upper dome
    parts.append(sphere(11.0, (0, center_y + 3.0, 0), subdivisions=3))
    # Lower flange
    parts.append(cyl_z(18.0, 2.0, (0, center_y - 1.5, 0), sections=32))
    # Cockpit area
    parts.append(sphere(3.0, (0, center_y + 9.5, 0)))
    parts.append(cyl_z(1.5, 0.3, (0, center_y + 11.0, -2.8)))
    # Amusingly labeled 'Minovsky craft' legs (4 stubby legs)
    for i in range(4):
        angle = i * 90 + 45
        lx = 14.0 * np.sin(np.radians(angle))
        lz = 14.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(2.0, 8.0, (lx, 4.0, lz)))
        parts.append(box(4.5, 1.5, 4.5, (lx, 0.5, lz)))
    # Mega particle cannons (around body, 4 cannons)
    for i in range(4):
        angle = i * 90
        cx = 16.5 * np.sin(np.radians(angle))
        cz = 16.5 * np.cos(np.radians(angle))
        parts.append(cyl_z(1.2, 6.0, (cx, center_y + 1.0, cz)))
        parts.append(cyl_z(0.8, 1.0, (cx, center_y + 1.0, cz - 3.5)))
    # Agg (sub-unit) bay under body
    parts.append(box(8.0, 3.0, 8.0, (0, center_y - 4.0, 0)))
    # Thrusters (back array)
    for dx in [-3.0, 0, 3.0]:
        parts.append(cyl_z(1.5, 2.0, (dx, center_y + 1.0, 16.5)))

    return combine(*parts)
