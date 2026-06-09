"""Warship models from Mobile Suit Gundam."""
from shapes import box, cyl, cyl_z, sphere, cone, cone_z, combine, T, Rx, Ry, Rz
import numpy as np


def build_white_base():
    """ホワイトベース - Pegasus-class assault carrier (250m)"""
    parts = []
    cy = 15.0

    # Main hull (rectangular, distinctive angled bow)
    parts.append(box(45.0, 18.0, 120.0, (0, cy, 0)))
    # Bow angled section (forward narrow part)
    parts.append(box(30.0, 14.0, 60.0, (0, cy, -70.0)))
    # Pointed bow
    parts.append(cone_z(12.0, 30.0, (0, cy, -100.0)))
    # Main bridge tower
    parts.append(box(12.0, 25.0, 18.0, (0, cy + 18.0, -10.0)))
    # Bridge windows
    parts.append(box(10.0, 4.0, 0.5, (0, cy + 27.0, -19.2)))
    parts.append(box(10.0, 4.0, 0.5, (0, cy + 27.0, -9.2)))
    # Crew quarters bulge
    parts.append(box(35.0, 8.0, 30.0, (0, cy + 8.0, 10.0)))
    # MS hangar bay (front center)
    parts.append(box(25.0, 12.0, 8.0, (0, cy - 2.0, -55.0)))
    # Hangar doors
    parts.append(box(22.0, 10.0, 1.0, (0, cy - 2.0, -59.5)))
    # Side pontoons (the distinctive WB twin hulls)
    parts.append(box(12.0, 10.0, 120.0, (-35.0, cy - 2.0, 0)))
    parts.append(box(12.0, 10.0, 120.0, (35.0, cy - 2.0, 0)))
    # Thruster section (back)
    parts.append(box(45.0, 15.0, 30.0, (0, cy, 65.0)))
    # Main engines (4 large engines)
    parts.append(cyl_z(7.0, 12.0, (-12.0, cy - 2.0, 76.0)))
    parts.append(cyl_z(7.0, 12.0, (12.0, cy - 2.0, 76.0)))
    parts.append(cyl_z(5.0, 10.0, (-22.0, cy - 2.0, 74.0)))
    parts.append(cyl_z(5.0, 10.0, (22.0, cy - 2.0, 74.0)))
    # Engines on side hulls
    parts.append(cyl_z(4.5, 10.0, (-35.0, cy - 2.0, 66.0)))
    parts.append(cyl_z(4.5, 10.0, (35.0, cy - 2.0, 66.0)))
    # Minovsky craft (underside)
    parts.append(box(40.0, 4.0, 80.0, (0, cy - 11.0, 0)))
    # Main gun turrets
    for pos in [(-15.0, cy + 9.5, -40.0), (15.0, cy + 9.5, -40.0),
                (-15.0, cy + 9.5, 10.0), (15.0, cy + 9.5, 10.0)]:
        parts.append(cyl_z(3.5, 3.0, pos))
        parts.append(cyl_z(0.8, 5.0, (pos[0], pos[1] + 0.5, pos[2] - 4.0)))
        parts.append(cyl_z(0.8, 5.0, (pos[0] + 1.2, pos[1] + 0.5, pos[2] - 4.0)))
    # Mega particle cannons (bow)
    parts.append(cyl_z(3.0, 15.0, (-8.0, cy + 4.0, -110.0)))
    parts.append(cyl_z(3.0, 15.0, (8.0, cy + 4.0, -110.0)))
    # Landers (belly, shuttle craft)
    parts.append(box(14.0, 4.0, 20.0, (0, cy - 9.0, 30.0)))

    return combine(*parts)


def build_magellan():
    """マゼラン級戦艦 - Federation battleship (327m)"""
    parts = []
    cy = 12.0

    # Main hull (long, wide)
    parts.append(box(50.0, 20.0, 180.0, (0, cy, 0)))
    # Bow
    parts.append(cone_z(20.0, 50.0, (0, cy, -115.0)))
    # Stern
    parts.append(box(55.0, 22.0, 40.0, (0, cy, 105.0)))
    # Bridge island (top center)
    parts.append(box(18.0, 30.0, 35.0, (0, cy + 22.0, -20.0)))
    parts.append(box(14.0, 5.0, 0.5, (0, cy + 36.0, -36.0)))  # bridge windows
    # Secondary bridge / sensor array
    parts.append(box(10.0, 15.0, 15.0, (0, cy + 22.0, 20.0)))
    # Main gun batteries (8 heavy turrets, 4 per side)
    for side in [-1, 1]:
        for z in [-60.0, -30.0, 10.0, 40.0]:
            parts.append(cyl_z(5.0, 4.0, (side * 28.0, cy + 10.5, z)))
            parts.append(cyl_z(1.2, 12.0, (side * 28.0 - 2.0, cy + 12.0, z - 7.0)))
            parts.append(cyl_z(1.2, 12.0, (side * 28.0 + 2.0, cy + 12.0, z - 7.0)))
    # Mega particle cannons (bow, 4)
    for dx in [-8.0, -3.0, 3.0, 8.0]:
        parts.append(cyl_z(2.5, 20.0, (dx, cy + 5.0, -140.0)))
    # Engine block
    parts.append(box(50.0, 18.0, 30.0, (0, cy, 115.0)))
    for dx in [-15.0, -5.0, 5.0, 15.0]:
        parts.append(cyl_z(6.0, 14.0, (dx, cy - 2.0, 126.0)))
    # Missile launchers (side)
    for side in [-1, 1]:
        parts.append(box(6.0, 4.0, 20.0, (side * 28.0, cy + 4.0, -80.0)))
    # AA guns (many small turrets)
    for z in [-80.0, -50.0, -10.0, 30.0, 70.0]:
        parts.append(cyl_z(2.0, 2.5, (0, cy + 11.0, z)))

    return combine(*parts)


def build_salamis():
    """サラミス級巡洋艦 - Federation cruiser (228m)"""
    parts = []
    cy = 8.0

    # Main hull (smaller than Magellan)
    parts.append(box(28.0, 14.0, 130.0, (0, cy, 0)))
    # Bow
    parts.append(cone_z(12.0, 40.0, (0, cy, -85.0)))
    # Stern
    parts.append(box(32.0, 15.0, 25.0, (0, cy, 80.0)))
    # Bridge
    parts.append(box(10.0, 20.0, 22.0, (0, cy + 15.0, -10.0)))
    parts.append(box(8.0, 3.0, 0.4, (0, cy + 24.0, -21.2)))  # bridge windows
    # Sensor array
    parts.append(sphere(4.0, (0, cy + 25.0, 5.0)))
    parts.append(cyl(0.5, 8.0, (0, cy + 30.0, 5.0)))
    # Main gun turrets (4)
    for pos in [(-12.0, cy + 8.0, -45.0), (12.0, cy + 8.0, -45.0),
                (-12.0, cy + 8.0, 20.0), (12.0, cy + 8.0, 20.0)]:
        parts.append(cyl_z(3.0, 3.0, pos))
        parts.append(cyl_z(0.8, 10.0, (pos[0], pos[1] + 0.5, pos[2] - 6.0)))
    # Mega particle cannons (bow)
    parts.append(cyl_z(2.0, 15.0, (-4.0, cy + 3.0, -100.0)))
    parts.append(cyl_z(2.0, 15.0, (4.0, cy + 3.0, -100.0)))
    # Engines
    for dx in [-8.0, 0, 8.0]:
        parts.append(cyl_z(4.5, 10.0, (dx, cy - 2.0, 88.0)))
    # Missile pods (side)
    parts.append(box(4.0, 3.0, 15.0, (-15.0, cy + 2.0, -60.0)))
    parts.append(box(4.0, 3.0, 15.0, (15.0, cy + 2.0, -60.0)))

    return combine(*parts)


def build_musai():
    """ムサイ級軽巡洋艦 - Zeon light cruiser (234m)"""
    parts = []
    cy = 10.0

    # Central hull (Y-shaped cross section)
    parts.append(box(22.0, 12.0, 120.0, (0, cy, 0)))
    # Upper spine
    parts.append(box(8.0, 20.0, 110.0, (0, cy + 10.0, 5.0)))
    # Bow section
    parts.append(box(18.0, 10.0, 50.0, (0, cy, -75.0)))
    parts.append(cone_z(8.0, 30.0, (0, cy, -100.0)))
    # Bridge/cockpit pod (distinctive Zeon bridge)
    parts.append(sphere(6.0, (0, cy + 22.0, -15.0)))
    parts.append(box(8.0, 6.0, 12.0, (0, cy + 22.0, -5.0)))
    # Bridge windows
    parts.append(cyl_z(2.5, 0.3, (0, cy + 26.0, -18.5)))
    # Stern section (engine pods)
    parts.append(box(30.0, 8.0, 30.0, (0, cy - 2.0, 70.0)))
    # Engine nacelles (2 large)
    parts.append(cyl_z(6.0, 25.0, (-14.0, cy - 2.0, 82.0)))
    parts.append(cyl_z(6.0, 25.0, (14.0, cy - 2.0, 82.0)))
    # Engine bells
    parts.append(sphere(6.5, (-14.0, cy - 2.0, 96.0)))
    parts.append(sphere(6.5, (14.0, cy - 2.0, 96.0)))
    # Main guns (3 mega particle cannons, bow)
    parts.append(cyl_z(2.5, 20.0, (0, cy + 5.0, -118.0)))
    parts.append(cyl_z(2.0, 18.0, (-6.0, cy + 3.0, -115.0)))
    parts.append(cyl_z(2.0, 18.0, (6.0, cy + 3.0, -115.0)))
    # Gun turrets
    for z in [-40.0, 0.0, 35.0]:
        parts.append(cyl_z(3.5, 3.0, (0, cy + 20.0, z)))
        parts.append(cyl_z(0.9, 8.0, (0, cy + 22.5, z - 5.0)))
        parts.append(cyl_z(0.9, 8.0, (0, cy + 22.5, z + 1.0)))
    # MS catapult (bow launch)
    parts.append(box(3.0, 2.0, 40.0, (-4.0, cy, -60.0)))
    parts.append(box(3.0, 2.0, 40.0, (4.0, cy, -60.0)))

    return combine(*parts)


def build_chibe():
    """チベ級重巡洋艦 - Zeon heavy cruiser (234m)"""
    parts = []
    cy = 10.0

    # Larger than Musai, more angular
    parts.append(box(30.0, 15.0, 130.0, (0, cy, 0)))
    parts.append(box(12.0, 25.0, 120.0, (0, cy + 12.0, 5.0)))
    # Bow
    parts.append(box(24.0, 12.0, 55.0, (0, cy, -85.0)))
    parts.append(cone_z(10.0, 35.0, (0, cy, -112.0)))
    # Bridge pod
    parts.append(sphere(7.5, (0, cy + 27.0, -15.0)))
    parts.append(box(10.0, 7.0, 14.0, (0, cy + 26.0, -5.0)))
    parts.append(cyl_z(3.0, 0.4, (0, cy + 32.0, -18.5)))
    # Heavy gun batteries
    for side in [-1, 1]:
        for z in [-50.0, -15.0, 20.0]:
            parts.append(cyl_z(5.0, 4.0, (side * 17.0, cy + 12.5, z)))
            parts.append(cyl_z(1.4, 15.0, (side * 17.0, cy + 14.5, z - 9.0)))
            parts.append(cyl_z(1.4, 15.0, (side * 17.0 + 2.5, cy + 14.5, z - 9.0)))
    # Mega particle cannons (bow, 4)
    for dx in [-9.0, -3.0, 3.0, 9.0]:
        parts.append(cyl_z(3.0, 22.0, (dx, cy + 6.0, -130.0)))
    # Engine block
    parts.append(box(35.0, 14.0, 35.0, (0, cy, 82.0)))
    for dx in [-12.0, -4.0, 4.0, 12.0]:
        parts.append(cyl_z(5.5, 14.0, (dx, cy - 2.0, 96.0)))

    return combine(*parts)


def build_gaw():
    """ガウ攻撃空母 - Zeon atmospheric carrier (450m length)"""
    parts = []
    cy = 12.0

    # Very wide flying wing design
    # Central hull
    parts.append(box(60.0, 20.0, 220.0, (0, cy, 0)))
    # Bow
    parts.append(box(40.0, 16.0, 60.0, (0, cy, -130.0)))
    parts.append(cone_z(18.0, 40.0, (0, cy, -160.0)))
    # Wide wing extensions
    parts.append(box(160.0, 8.0, 120.0, (0, cy - 2.0, 20.0)))
    # Wing tips
    parts.append(box(20.0, 6.0, 80.0, (-90.0, cy - 4.0, 20.0)))
    parts.append(box(20.0, 6.0, 80.0, (90.0, cy - 4.0, 20.0)))
    # Bridge/command tower
    parts.append(box(20.0, 35.0, 40.0, (0, cy + 25.0, -60.0)))
    parts.append(box(18.0, 5.0, 0.6, (0, cy + 42.0, -80.0)))  # bridge windows
    # MS hangar doors (very large, belly)
    parts.append(box(40.0, 4.0, 80.0, (0, cy - 10.5, 10.0)))
    parts.append(box(36.0, 2.0, 1.0, (0, cy - 12.5, -30.0)))  # front door
    parts.append(box(36.0, 2.0, 1.0, (0, cy - 12.5, 50.0)))   # rear door
    # Engine nacelles (4, under wings)
    for ex in [-55.0, -20.0, 20.0, 55.0]:
        parts.append(cyl_z(10.0, 30.0, (ex, cy - 8.0, 95.0)))
        parts.append(sphere(10.5, (ex, cy - 8.0, 111.0)))
    # Turrets on top
    for pos in [(-20.0, cy + 10.5, -80.0), (20.0, cy + 10.5, -80.0),
                (-20.0, cy + 10.5, 20.0), (20.0, cy + 10.5, 20.0)]:
        parts.append(cyl_z(5.0, 4.0, pos))
        parts.append(cyl_z(1.2, 12.0, (pos[0], pos[1] + 2.5, pos[2] - 7.0)))
        parts.append(cyl_z(1.2, 12.0, (pos[0] + 2.0, pos[1] + 2.5, pos[2] - 7.0)))
    # Bottom fins
    parts.append(box(1.5, 15.0, 40.0, (-80.0, cy - 10.0, 15.0)))
    parts.append(box(1.5, 15.0, 40.0, (80.0, cy - 10.0, 15.0)))

    return combine(*parts)


def build_zanzibar():
    """ザンジバル級機動巡洋艦 - Zeon mobile cruiser (255m)"""
    parts = []
    cy = 10.0

    # Distinctive crescent/arc-shaped hull
    parts.append(box(35.0, 16.0, 130.0, (0, cy, 0)))
    # Upper hull arch
    parts.append(box(25.0, 30.0, 100.0, (0, cy + 18.0, 10.0)))
    # Bow section
    parts.append(box(28.0, 13.0, 55.0, (0, cy, -80.0)))
    parts.append(cone_z(12.0, 30.0, (0, cy, -107.0)))
    # Bridge
    parts.append(sphere(7.0, (0, cy + 35.0, -5.0)))
    parts.append(box(9.0, 7.0, 12.0, (0, cy + 34.0, 5.0)))
    parts.append(cyl_z(2.8, 0.4, (0, cy + 40.0, -9.5)))
    # Mega particle cannons (bow)
    parts.append(cyl_z(3.0, 20.0, (-5.0, cy + 7.0, -122.0)))
    parts.append(cyl_z(3.0, 20.0, (5.0, cy + 7.0, -122.0)))
    # Engine block (Zanzibar: large square engines)
    parts.append(box(40.0, 14.0, 30.0, (0, cy, 80.0)))
    parts.append(cyl_z(8.0, 18.0, (-14.0, cy, 95.0)))
    parts.append(cyl_z(8.0, 18.0, (14.0, cy, 95.0)))
    # Minovsky craft (belly)
    parts.append(box(30.0, 5.0, 80.0, (0, cy - 10.5, 10.0)))
    # MS hangar (bottom front)
    parts.append(box(20.0, 10.0, 8.0, (0, cy - 2.0, -55.0)))
    # Turrets
    for pos in [(-14.0, cy + 8.5, -30.0), (14.0, cy + 8.5, -30.0)]:
        parts.append(cyl_z(4.0, 3.5, pos))
        parts.append(cyl_z(1.0, 10.0, (pos[0], pos[1] + 1.5, pos[2] - 6.0)))

    return combine(*parts)


def build_dolos():
    """ドロス級大型機動艦隊母艦 - Zeon mega carrier (3500m)"""
    parts = []
    cy = 40.0

    # Enormous cylindrical hull
    parts.append(cyl_z(60.0, 1500.0, (0, cy, 0)))
    # Bow section
    parts.append(cone_z(60.0, 300.0, (0, cy, -900.0)))
    # Stern section
    parts.append(box(130.0, 130.0, 400.0, (0, cy, 900.0)))
    # Multiple hangar bays (sides)
    for side in [-1, 1]:
        for z in [-300.0, -100.0, 100.0, 300.0, 500.0]:
            parts.append(box(40.0, 30.0, 80.0, (side * 65.0, cy, z)))
            parts.append(box(38.0, 28.0, 1.5, (side * 85.0, cy, z)))  # hangar door
    # Bridge tower
    parts.append(box(30.0, 150.0, 60.0, (0, cy + 80.0, -100.0)))
    parts.append(box(25.0, 8.0, 1.0, (0, cy + 200.0, -130.0)))
    # Mega particle cannon arrays
    for dx in [-40.0, -15.0, 15.0, 40.0]:
        parts.append(cyl_z(15.0, 200.0, (dx, cy + 20.0, -1100.0)))
    # MS catapults
    for dx in [-20.0, 0, 20.0]:
        parts.append(box(8.0, 5.0, 500.0, (dx, cy, -600.0)))
    # Engine array (back)
    for dx in [-40.0, -13.0, 13.0, 40.0]:
        for dy in [-40.0, 0, 40.0]:
            parts.append(cyl_z(20.0, 60.0, (dx, cy + dy, 1100.0)))
    # Gravity control area (ring around hull)
    parts.append(cyl_z(75.0, 5.0, (0, cy, 200.0), sections=48))
    parts.append(cyl_z(75.0, 5.0, (0, cy, -200.0), sections=48))

    return combine(*parts)
