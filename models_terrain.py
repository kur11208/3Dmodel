"""Terrain, bases, and locations from Mobile Suit Gundam."""
from shapes import box, cyl, cyl_z, sphere, cone, cone_z, combine, T, Rx, Ry, Rz
import numpy as np


def _random_rocks(rng, n, x_range, y_base, z_range, size_range):
    """Generate rock-like boxes at random positions."""
    parts = []
    for _ in range(n):
        x = rng.uniform(*x_range)
        y = y_base + rng.uniform(0, size_range[1] * 0.3)
        z = rng.uniform(*z_range)
        w = rng.uniform(*size_range)
        h = rng.uniform(*size_range) * 0.6
        d = rng.uniform(*size_range)
        parts.append(box(w, h, d, (x, y, z)))
    return parts


def build_jaburo():
    """ジャブロー - Underground Federation HQ, Amazon jungle (1km scale, simplified)"""
    rng = np.random.default_rng(42)
    parts = []

    # Ground surface terrain (hills)
    parts.append(box(500.0, 20.0, 500.0, (0, 10.0, 0)))  # base ground
    # Hills
    parts.append(sphere(80.0, (-100.0, 40.0, -80.0), subdivisions=2))
    parts.append(sphere(60.0, (80.0, 30.0, 60.0), subdivisions=2))
    parts.append(sphere(100.0, (-50.0, 50.0, 100.0), subdivisions=2))
    parts.append(sphere(70.0, (120.0, 35.0, -120.0), subdivisions=2))
    parts.append(sphere(90.0, (0.0, 45.0, -150.0), subdivisions=2))

    # Jungle trees (cylinders + spheres)
    tree_pos = [
        (-180.0, 0, -180.0), (-140.0, 0, 100.0), (160.0, 0, 80.0),
        (140.0, 0, -160.0), (-160.0, 0, 180.0), (200.0, 0, 200.0),
        (-200.0, 0, 50.0), (50.0, 0, 200.0), (-100.0, 0, 200.0),
        (0, 0, -200.0), (180.0, 0, -50.0), (-80.0, 0, -200.0),
    ]
    for tx, ty, tz in tree_pos:
        h = rng.uniform(25.0, 45.0)
        r = rng.uniform(2.0, 4.0)
        parts.append(cyl_z(r, h, (tx, ty + h / 2, tz)))
        parts.append(sphere(rng.uniform(12.0, 20.0), (tx, ty + h + 8.0, tz)))

    # Underground base entrance (large doors in cliff face)
    parts.append(box(80.0, 40.0, 10.0, (0, 50.0, -250.0)))  # cliff wall
    parts.append(box(60.0, 30.0, 2.0, (0, 50.0, -254.5)))   # hangar door
    parts.append(box(55.0, 28.0, 1.0, (0, 50.0, -255.5)))   # door detail

    # River (flowing water surface)
    parts.append(box(30.0, 1.0, 300.0, (-70.0, 21.0, 50.0)))

    # Underground hangar (visible section)
    parts.append(box(200.0, 60.0, 300.0, (0, -30.0, 0)))     # main cavern
    parts.append(box(180.0, 5.0, 280.0, (0, -2.0, 0)))       # hangar floor
    # MS maintenance bays
    for dx in [-60.0, -20.0, 20.0, 60.0]:
        parts.append(box(25.0, 35.0, 8.0, (dx, -15.0, -130.0)))
    # Underground runways
    parts.append(box(300.0, 3.0, 30.0, (0, -3.5, 0)))
    parts.append(box(300.0, 3.0, 30.0, (0, -3.5, 70.0)))
    # Control room
    parts.append(box(40.0, 15.0, 20.0, (80.0, -10.0, -50.0)))
    # Elevator shafts
    for dx in [-80.0, 0, 80.0]:
        parts.append(box(10.0, 80.0, 10.0, (dx, 0.0, 80.0)))
    # Water drainage channels
    parts.append(box(8.0, 2.0, 300.0, (-120.0, -4.0, 0)))
    parts.append(box(8.0, 2.0, 300.0, (120.0, -4.0, 0)))

    # Anti-aircraft guns on surface
    for pos in [(-150.0, 22.0, -150.0), (150.0, 22.0, 150.0),
                (-150.0, 22.0, 150.0), (150.0, 22.0, -150.0)]:
        parts.append(cyl_z(5.0, 8.0, pos))
        parts.append(cyl_z(1.2, 15.0, pos))

    return combine(*parts)


def build_a_baoa_qu():
    """ア・バオア・クー - Zeon asteroid fortress (final battle site)"""
    rng = np.random.default_rng(7)
    parts = []

    # Main asteroid body (irregular)
    parts.append(sphere(120.0, (0, 0, 0), subdivisions=3))
    # Surface irregularities
    for _ in range(20):
        x = rng.uniform(-100.0, 100.0)
        y = rng.uniform(-100.0, 100.0)
        z = rng.uniform(-100.0, 100.0)
        r = rng.uniform(15.0, 40.0)
        parts.append(sphere(r, (x, y, z)))
    # Rock outcroppings
    parts += _random_rocks(rng, 30, (-120.0, 120.0), 100.0, (-120.0, 120.0), (8.0, 25.0))

    # Gun emplacements (many around the surface)
    gun_positions = [
        (120.0, 0, 0), (-120.0, 0, 0),
        (0, 120.0, 0), (0, -120.0, 0),
        (0, 0, 120.0), (0, 0, -120.0),
        (85.0, 85.0, 0), (-85.0, 85.0, 0), (85.0, -85.0, 0), (-85.0, -85.0, 0),
        (0, 85.0, 85.0), (0, -85.0, 85.0), (0, 85.0, -85.0), (0, -85.0, -85.0),
        (85.0, 0, 85.0), (-85.0, 0, 85.0), (85.0, 0, -85.0), (-85.0, 0, -85.0),
    ]
    for gx, gy, gz in gun_positions:
        # Gun base
        parts.append(cyl_z(8.0, 6.0, (gx, gy, gz)))
        # Gun barrel direction (toward center)
        angle = np.arctan2(gx, gz) if gz != 0 else np.pi / 2
        parts.append(cyl_z(2.5, 25.0, (gx, gy, gz)))

    # Interior docking bays
    parts.append(box(80.0, 40.0, 60.0, (0, -80.0, 0)))
    parts.append(box(60.0, 35.0, 80.0, (0, 0, -80.0)))
    # MS launch tubes
    for i in range(8):
        angle = i * 45
        tx = 110.0 * np.sin(np.radians(angle))
        tz = 110.0 * np.cos(np.radians(angle))
        parts.append(cyl(6.0, 30.0, (tx, 0, tz)))

    # Solar power panels
    parts.append(box(60.0, 2.0, 40.0, (130.0, 30.0, 0)))
    parts.append(box(60.0, 2.0, 40.0, (-130.0, 30.0, 0)))

    # Command center dome
    parts.append(sphere(20.0, (0, 130.0, 0), subdivisions=2))
    parts.append(box(15.0, 3.0, 0.5, (0, 148.0, -19.5)))

    return combine(*parts)


def build_solomon():
    """ソロモン (コンペイトウ) - Zeon asteroid fortress"""
    rng = np.random.default_rng(13)
    parts = []

    # Solomon is more angular/processed than A Baoa Qu
    parts.append(sphere(100.0, (0, 0, 0), subdivisions=3))
    # Angular cuts and artificial additions
    parts.append(box(150.0, 80.0, 150.0, (0, 0, 0)))
    # Trimming back to asteroid shape by adding more sphere
    for side in [1, -1]:
        parts.append(sphere(70.0, (side * 60.0, 0, 0)))
        parts.append(sphere(70.0, (0, side * 60.0, 0)))
        parts.append(sphere(70.0, (0, 0, side * 60.0)))

    # Heavy gun batteries (Corregidor-style fortress)
    for i in range(12):
        angle = i * 30
        gx = 110.0 * np.sin(np.radians(angle))
        gz = 110.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(10.0, 8.0, (gx, 0, gz)))
        parts.append(cyl_z(3.0, 30.0, (gx, 0, gz)))

    # Top gun array
    for i in range(6):
        angle = i * 60
        gx = 70.0 * np.sin(np.radians(angle))
        gz = 70.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(8.0, 7.0, (gx, 105.0, gz)))
        parts.append(cyl_z(2.5, 25.0, (gx, 105.0, gz)))

    # MS hangars
    for angle in [0, 90, 180, 270]:
        hx = 90.0 * np.sin(np.radians(angle))
        hz = 90.0 * np.cos(np.radians(angle))
        parts.append(box(50.0, 25.0, 40.0, (hx, -20.0, hz)))

    # Command center
    parts.append(sphere(25.0, (0, 110.0, 0), subdivisions=2))
    parts.append(box(20.0, 4.0, 0.8, (0, 133.0, -24.5)))

    # Docking collars
    for i in range(4):
        angle = i * 90 + 45
        dx = 105.0 * np.sin(np.radians(angle))
        dz = 105.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(12.0, 10.0, (dx, -30.0, dz)))

    return combine(*parts)


def build_luna_ii():
    """ルナツー - Federation asteroid base (near side of moon)"""
    rng = np.random.default_rng(21)
    parts = []

    # Irregular asteroid
    parts.append(sphere(80.0, (0, 0, 0), subdivisions=3))
    parts.append(sphere(50.0, (60.0, 0, 0)))
    parts.append(sphere(50.0, (-60.0, 20.0, 0)))
    parts.append(sphere(40.0, (0, 0, 60.0)))
    parts.append(sphere(35.0, (0, -50.0, 0)))
    # Surface detail
    parts += _random_rocks(rng, 25, (-80.0, 80.0), 60.0, (-80.0, 80.0), (5.0, 20.0))

    # Federation base facilities
    # Command dome
    parts.append(sphere(18.0, (0, 80.0, 0), subdivisions=2))
    parts.append(box(14.0, 3.0, 0.5, (0, 96.0, -17.5)))
    # Radar arrays
    for i in range(4):
        angle = i * 90
        rx = 65.0 * np.sin(np.radians(angle))
        rz = 65.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(3.0, 20.0, (rx, 55.0, rz)))
        parts.append(sphere(8.0, (rx, 75.0, rz)))

    # Defense guns (Federation style)
    for i in range(8):
        angle = i * 45
        gx = 85.0 * np.sin(np.radians(angle))
        gz = 85.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(5.0, 5.0, (gx, 30.0, gz)))
        parts.append(cyl_z(1.5, 20.0, (gx, 30.0, gz)))

    # Ship docking ports
    for i in range(4):
        angle = i * 90
        px = 75.0 * np.sin(np.radians(angle))
        pz = 75.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(12.0, 8.0, (px, -20.0, pz)))
        parts.append(cyl_z(8.0, 3.0, (px, -24.5, pz)))

    # Underground hangar
    parts.append(box(120.0, 40.0, 150.0, (0, -30.0, 0)))
    parts.append(box(100.0, 5.0, 130.0, (0, -12.0, 0)))

    # Supply depot
    for dx in [-40.0, 0, 40.0]:
        parts.append(box(20.0, 15.0, 20.0, (dx, -20.0, 50.0)))

    return combine(*parts)


def build_side3():
    """サイド3 / ズム・シティ - Zeon space colony cluster"""
    parts = []

    # Space colony cylinders (O'Neill cylinders)
    # Main colony #1
    r = 3.0    # 3km radius (scaled 1unit=100m → r=30 units)
    l = 32.0   # 32km long

    r, l = 30.0, 320.0  # scaled

    # Colony cylinder shell
    parts.append(cyl_z(r, l, (0, 0, 0), sections=48))
    # End caps
    parts.append(sphere(r, (0, 0, -l / 2), subdivisions=3))
    parts.append(sphere(r, (0, 0, l / 2), subdivisions=3))
    # Solar panels (6 panels along cylinder)
    for i in range(6):
        angle = i * 60
        px = (r + 15.0) * np.sin(np.radians(angle))
        py = (r + 15.0) * np.cos(np.radians(angle))
        parts.append(box(25.0, 2.0, 200.0, (px, py, 0)))

    # Mirror system (sunlight reflectors)
    for i in range(6):
        angle = i * 60 + 30
        mx = (r + 20.0) * np.sin(np.radians(angle))
        my = (r + 20.0) * np.cos(np.radians(angle))
        parts.append(box(20.0, 0.5, 200.0, (mx, my, 0)))

    # Docking ports at end caps
    parts.append(cyl_z(5.0, 30.0, (0, 0, -l / 2 - 15.0)))
    parts.append(cyl_z(5.0, 30.0, (0, 0, l / 2 + 15.0)))

    # Second colony (offset)
    parts.append(cyl_z(r, l, (r * 2 + 30.0, 0, 30.0), sections=48))
    parts.append(sphere(r, (r * 2 + 30.0, 0, -l / 2 + 30.0), subdivisions=3))
    parts.append(sphere(r, (r * 2 + 30.0, 0, l / 2 + 30.0), subdivisions=3))

    # Third colony
    parts.append(cyl_z(r, l, (-(r * 2 + 30.0), 0, -30.0), sections=48))
    parts.append(sphere(r, (-(r * 2 + 30.0), 0, -l / 2 - 30.0), subdivisions=3))
    parts.append(sphere(r, (-(r * 2 + 30.0), 0, l / 2 - 30.0), subdivisions=3))

    # Zum City (capital city inside colony - interior view)
    # City buildings at center axis
    for i in range(12):
        angle = i * 30
        bx = rng_val = 8.0 * np.sin(np.radians(angle))
        bz = 8.0 * np.cos(np.radians(angle))
        h = 5.0 + abs(np.sin(np.radians(angle * 2))) * 10.0
        parts.append(box(2.0, 2.0, h, (bx, bz, -50.0)))

    # Defensive stations
    for i in range(6):
        angle = i * 60
        dx = (r + 50.0) * np.sin(np.radians(angle))
        dy = (r + 50.0) * np.cos(np.radians(angle))
        parts.append(sphere(8.0, (dx, dy, 0), subdivisions=2))
        parts.append(cyl_z(2.0, 20.0, (dx, dy, 0)))

    return combine(*parts)
