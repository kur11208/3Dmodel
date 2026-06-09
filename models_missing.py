"""
Missing models from original Mobile Suit Gundam:
- MS: Zeong, Zaku Tank, Zogok
- Federation support: Core Fighter, G-Armor, Medea
- Zeon support: Komusai, Dopp, Samson
- Ships: Gwazine, Big Tray, Gallop, Mad Angler, Papua, Columbus
- Terrain: Granada, Odessa, Texas Colony
"""
from shapes import box, cyl, cyl_z, sphere, cone, cone_z, combine, T, Rx, Ry, Rz
from models_federation import humanoid_base
import numpy as np


# ─────────────────────────────────────────
#  追加 MS / MA
# ─────────────────────────────────────────

def build_msn02():
    """MSN-02 ジオング - 35.1m (Char's final MS, legless)"""
    parts = []

    # Zeong is unusual: no legs, massive upper body, detachable hands/wires
    torso_y = 15.0
    head_y  = 27.0

    # Main body - large rounded torso
    parts.append(sphere(12.0, (0, torso_y, 0), subdivisions=3))
    # Body detail panels
    parts.append(box(18.0, 8.0, 14.0, (0, torso_y + 2.0, 0)))
    parts.append(box(14.0, 5.0, 10.0, (0, torso_y - 5.0, 0)))

    # Skirt/base section (where legs would be)
    parts.append(cyl_z(10.0, 8.0, (0, 4.0, 0), sections=32))
    parts.append(cyl_z(8.0, 3.0, (0, 0.5, 0), sections=32))

    # Thruster array at bottom (7 large nozzles)
    for i in range(7):
        angle = i * (360 / 7)
        tx = 6.0 * np.sin(np.radians(angle))
        tz = 6.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(1.5, 4.0, (tx, -2.0, tz)))
    parts.append(cyl_z(2.0, 4.0, (0, -2.0, 0)))

    # Head - large distinctive Zeong head
    parts.append(sphere(4.5, (0, head_y, 0), subdivisions=2))
    parts.append(box(8.0, 5.0, 6.0, (0, head_y, 0)))
    # Zeong head flares (side extensions)
    parts.append(box(4.0, 3.5, 2.5, (-6.5, head_y + 0.5, 0)))
    parts.append(box(4.0, 3.5, 2.5, (6.5, head_y + 0.5, 0)))
    # 5 Mega particle guns in head (Zeong's main weapons)
    parts.append(cyl_z(0.8, 2.0, (0, head_y + 2.0, -5.0)))
    for i in range(4):
        angle = i * 90
        hx = 2.5 * np.sin(np.radians(angle))
        hz = -4.5 + 0.8 * np.cos(np.radians(angle))
        parts.append(cyl_z(0.6, 1.8, (hx, head_y + 1.5, hz)))

    # Mono-eye (single large sensor)
    parts.append(cyl_z(1.2, 0.4, (0, head_y + 0.5, -4.6)))

    # Arms with wire hands (Zeong's hands detach and float)
    arm_x = 14.0
    arm_y = torso_y + 4.0

    parts.append(cyl(1.5, 10.0, (-arm_x, arm_y, 0)))
    parts.append(cyl(1.5, 10.0, (arm_x, arm_y, 0)))

    # Forearms (bulky)
    parts.append(box(4.0, 7.0, 4.0, (-arm_x, arm_y - 7.0, 0)))
    parts.append(box(4.0, 7.0, 4.0, (arm_x, arm_y - 7.0, 0)))

    # Detachable wire hands
    hand_y = arm_y - 12.0
    parts.append(box(3.0, 3.0, 3.0, (-arm_x, hand_y, 0)))
    parts.append(box(3.0, 3.0, 3.0, (arm_x, hand_y, 0)))
    # Wire fingers (5 per hand, each with mega cannon)
    for i in range(5):
        off = -1.2 + i * 0.6
        parts.append(cyl_z(0.3, 2.5, (-arm_x + off, hand_y, -1.8)))
        parts.append(cyl_z(0.3, 2.5, (arm_x + off, hand_y, -1.8)))

    # Shoulder armor (massive)
    parts.append(box(6.0, 5.0, 6.0, (-arm_x, arm_y + 3.0, 0)))
    parts.append(box(6.0, 5.0, 6.0, (arm_x, arm_y + 3.0, 0)))

    # Psycommu antennae on head
    parts.append(cyl(0.3, 5.0, (-2.0, head_y + 5.0, 0)))
    parts.append(cyl(0.3, 5.0, (2.0, head_y + 5.0, 0)))

    return combine(*parts)


def build_ms06v():
    """MS-06V ザクタンク - hybrid Zaku upper / tank lower"""
    parts = []

    tank_y = 3.0
    torso_y = 7.5
    head_y  = 11.5

    # Tank body (lower)
    parts.append(box(5.5, 3.0, 7.0, (0, tank_y, 0)))
    # Treads
    parts.append(box(1.5, 3.0, 8.0, (-3.5, tank_y, 0)))
    parts.append(box(1.5, 3.0, 8.0, (3.5, tank_y, 0)))
    for i in range(-3, 4):
        parts.append(cyl_z(0.6, 1.6, (-3.5, 1.5, i * 1.1)))
        parts.append(cyl_z(0.6, 1.6, (3.5, 1.5, i * 1.1)))

    # Pivot deck
    parts.append(box(4.5, 1.2, 5.0, (0, tank_y + 1.5, 0)))

    # Zaku upper body (torso)
    parts.append(box(3.5, 3.0, 2.2, (0, torso_y, 0)))

    # Head (Zaku head)
    parts.append(sphere(1.0, (0, head_y + 0.1, 0)))
    parts.append(cyl_z(0.38, 0.15, (0.3, head_y + 0.2, -0.93)))
    parts.append(cyl(0.06, 1.0, (0.5, head_y + 1.0, -0.4)))

    # Power pipes
    for i in range(5):
        parts.append(cyl_z(0.12, 0.3, (-2.2, torso_y + 0.4 - i * 0.32, -1.1)))

    # Shoulder spike (left)
    parts.append(cone_z(0.5, 1.2, (-2.5, torso_y + 1.0, -0.3)))
    parts.append(box(2.0, 1.4, 1.8, (-2.5, torso_y, 0)))
    parts.append(box(1.8, 1.3, 1.6, (2.5, torso_y, 0)))

    # Arms
    parts.append(cyl(0.6, 2.5, (-3.8, torso_y - 0.5, 0)))
    parts.append(cyl(0.6, 2.5, (3.8, torso_y - 0.5, 0)))

    # 120mm cannon (tank turret-style on back)
    parts.append(cyl_z(0.8, 7.0, (0, torso_y + 0.5, -2.0)))
    parts.append(cyl_z(0.55, 0.8, (0, torso_y + 0.5, -5.5)))

    return combine(*parts)


def build_msm08():
    """MSM-08 ゾゴック - 17.3m (amphibious close-combat)"""
    parts, d = humanoid_base(
        torso_w=4.2, torso_h=4.0, torso_d=2.8,
        head_w=2.0, head_h=2.0,
        shoulder_w=2.5, shoulder_h=2.0, shoulder_d=2.5,
        uarm_r=0.9, uarm_h=3.2,
        larm_r=1.0, larm_h=2.8,
        uleg_w=2.0, uleg_h=4.0, uleg_d=2.5,
        lleg_w=1.8, lleg_h=3.5, lleg_d=3.0,
        foot_w=2.5, foot_h=1.0, foot_d=3.8,
    )
    head_top = d['head_top']
    arm_x = d['arm_x']

    # Zogok head - narrow with blade
    parts.append(sphere(1.3, (0, d['head_y'] + 0.15, 0)))
    parts.append(cyl_z(0.42, 0.2, (0, d['head_y'] + 0.3, -1.22)))
    # Blade/cutter on head (distinctive feature)
    parts.append(box(0.2, 3.5, 0.1, (0, head_top + 1.8, -0.5)))
    parts.append(box(0.2, 0.5, 1.5, (0, head_top + 3.3, -0.5)))

    # Crab-claw arms (close combat cutters)
    parts.append(cyl_z(1.0, 1.2, (-arm_x, d['hand_y'] - 0.3, -0.6)))
    parts.append(cyl_z(1.0, 1.2, (arm_x, d['hand_y'] - 0.3, -0.6)))
    # Claws
    parts.append(box(0.3, 2.0, 0.2, (-arm_x - 0.8, d['hand_y'] - 1.5, -0.5)))
    parts.append(box(0.3, 2.0, 0.2, (-arm_x + 0.2, d['hand_y'] - 1.5, -0.5)))
    parts.append(box(0.3, 2.0, 0.2, (arm_x - 0.2, d['hand_y'] - 1.5, -0.5)))
    parts.append(box(0.3, 2.0, 0.2, (arm_x + 0.8, d['hand_y'] - 1.5, -0.5)))

    # Shoulder armor
    parts.append(box(2.8, 2.2, 2.5, (-d['shoulder_x'], d['shoulder_y'], 0)))
    parts.append(box(2.8, 2.2, 2.5, (d['shoulder_x'], d['shoulder_y'], 0)))

    # Aquatic thruster pack
    parts.append(box(3.5, 3.0, 1.2, (0, d['torso_y'] + 0.3, 1.8)))
    parts.append(cyl_z(0.7, 1.2, (-1.0, d['torso_y'] + 0.1, 2.5)))
    parts.append(cyl_z(0.7, 1.2, (1.0, d['torso_y'] + 0.1, 2.5)))

    return combine(*parts)


# ─────────────────────────────────────────
#  連邦軍 支援機
# ─────────────────────────────────────────

def build_core_fighter():
    """FF-X7 コアファイター - Gundam's escape cockpit fighter"""
    parts = []

    # Fuselage (narrow delta shape)
    parts.append(box(4.0, 1.5, 10.0, (0, 1.0, 0)))
    # Nose (pointed)
    parts.append(cone_z(1.8, 4.5, (0, 1.0, -7.2)))
    # Cockpit canopy
    parts.append(box(2.0, 0.9, 2.5, (0, 1.8, -1.5)))
    # Delta wings
    parts.append(box(12.0, 0.4, 5.0, (0, 0.8, 1.0)))
    # Wing tip verniers
    parts.append(cyl(0.4, 0.8, (-6.5, 0.8, 2.5)))
    parts.append(cyl(0.4, 0.8, (6.5, 0.8, 2.5)))
    # Dorsal fin
    parts.append(box(0.3, 2.2, 4.0, (0, 2.2, 1.5)))
    # Engine nozzles (2)
    parts.append(cyl_z(0.7, 1.2, (-0.9, 0.8, 5.6)))
    parts.append(cyl_z(0.7, 1.2, (0.9, 0.8, 5.6)))
    # Vulcan guns (nose)
    parts.append(cyl_z(0.2, 1.5, (-0.5, 1.5, -8.5)))
    parts.append(cyl_z(0.2, 1.5, (0.5, 1.5, -8.5)))
    # Landing gear (3 struts)
    parts.append(cyl(0.2, 1.0, (0, -0.2, -1.0)))
    parts.append(cyl(0.2, 1.0, (-1.5, -0.2, 2.0)))
    parts.append(cyl(0.2, 1.0, (1.5, -0.2, 2.0)))

    return combine(*parts)


def build_g_armor():
    """Gアーマー - Core Fighter + G-Fighter combined form"""
    parts = []

    # G-Fighter lower body (sled shape)
    parts.append(box(8.0, 3.0, 16.0, (0, 0, 0)))
    # Nose
    parts.append(cone_z(4.0, 6.0, (0, 0, -11.0)))
    # Wings (large delta)
    parts.append(box(22.0, 0.6, 8.0, (0, -0.5, 1.0)))
    # Core fighter integrated (top front)
    parts.append(box(4.0, 1.5, 9.0, (0, 2.0, -3.5)))
    parts.append(cone_z(1.8, 4.0, (0, 2.0, -8.0)))
    parts.append(box(2.0, 0.9, 2.0, (0, 2.8, -2.0)))
    # Gundam torso integrated (center)
    parts.append(box(5.0, 5.0, 5.0, (0, 3.5, 4.0)))
    # Gundam head (top)
    parts.append(box(2.0, 2.0, 1.8, (0, 6.5, 3.0)))
    parts.append(box(0.15, 1.8, 0.08, (0, 8.2, 2.3)))  # V-fin
    # Beam cannons (G-Fighter side pods)
    parts.append(box(2.5, 2.5, 10.0, (-5.5, 0.5, 2.0)))
    parts.append(box(2.5, 2.5, 10.0, (5.5, 0.5, 2.0)))
    # Main engines (back)
    parts.append(cyl_z(1.5, 3.0, (-2.0, 0, 8.5)))
    parts.append(cyl_z(1.5, 3.0, (2.0, 0, 8.5)))
    parts.append(cyl_z(1.0, 2.5, (-4.5, 0, 8.0)))
    parts.append(cyl_z(1.0, 2.5, (4.5, 0, 8.0)))
    # Missile launchers
    for dx in [-9.0, 9.0]:
        parts.append(box(1.5, 1.0, 3.0, (dx, -0.5, 0)))

    return combine(*parts)


def build_medea():
    """メデア輸送機 - Federation heavy transport aircraft"""
    parts = []

    # Very large flying boat / cargo plane fuselage
    parts.append(box(20.0, 10.0, 65.0, (0, 8.0, 0)))
    # Nose (rounded)
    parts.append(sphere(9.0, (0, 8.0, -35.0)))
    # Tail
    parts.append(box(18.0, 8.0, 20.0, (0, 8.0, 38.0)))
    # Cockpit windows (nose upper)
    parts.append(box(12.0, 3.0, 0.5, (0, 14.0, -36.0)))
    # Cargo bay (massive, lower)
    parts.append(box(18.0, 5.0, 50.0, (0, 3.5, 0)))
    # Cargo ramp doors
    parts.append(box(16.0, 4.0, 2.0, (0, 3.5, 26.0)))
    # Wings (high-wing design)
    parts.append(box(80.0, 2.0, 25.0, (0, 14.5, 5.0)))
    # Engine nacelles (4 engines on wings)
    parts.append(cyl_z(3.0, 12.0, (-25.0, 13.5, 5.0)))
    parts.append(cyl_z(3.0, 12.0, (-38.0, 13.0, 5.0)))
    parts.append(cyl_z(3.0, 12.0, (25.0, 13.5, 5.0)))
    parts.append(cyl_z(3.0, 12.0, (38.0, 13.0, 5.0)))
    # Props (discs)
    for ex in [-25.0, -38.0, 25.0, 38.0]:
        parts.append(cyl_z(4.5, 0.4, (ex, 13.5, -1.5)))
    # Vertical tail
    parts.append(box(1.2, 12.0, 12.0, (0, 17.0, 38.0)))
    # Horizontal stabilizers
    parts.append(box(30.0, 1.5, 10.0, (0, 14.0, 40.0)))
    # Belly gondola (lower observation / fuselage)
    parts.append(box(12.0, 4.0, 30.0, (0, 1.0, -5.0)))
    # Landing gear (large)
    for lx in [-6.0, 6.0]:
        parts.append(cyl(1.0, 5.0, (lx, 1.5, 10.0)))
        parts.append(sphere(1.8, (lx, -1.5, 10.0)))

    return combine(*parts)


# ─────────────────────────────────────────
#  ジオン 支援機 / 航空機
# ─────────────────────────────────────────

def build_komusai():
    """コムサイ - Zeon re-entry shuttle (docks with Musai)"""
    parts = []

    # Lifting body shuttle shape
    parts.append(box(14.0, 6.0, 22.0, (0, 4.0, 0)))
    # Rounded nose
    parts.append(sphere(7.0, (0, 4.0, -13.0)))
    # Flat bottom (heat shield)
    parts.append(box(14.0, 1.5, 22.0, (0, 0.5, 0)))
    # Cockpit
    parts.append(box(6.0, 3.5, 5.0, (0, 7.0, -7.0)))
    parts.append(box(5.0, 2.0, 0.5, (0, 8.5, -9.5)))  # windows
    # Delta wings
    parts.append(box(28.0, 0.8, 10.0, (0, 3.0, 4.0)))
    # Winglets
    parts.append(box(1.0, 4.0, 4.0, (-15.0, 3.5, 5.0)))
    parts.append(box(1.0, 4.0, 4.0, (15.0, 3.5, 5.0)))
    # Engine nozzles (2 main)
    parts.append(cyl_z(2.5, 5.0, (-3.5, 3.0, 12.0)))
    parts.append(cyl_z(2.5, 5.0, (3.5, 3.0, 12.0)))
    # Docking port (top, connects to Musai)
    parts.append(cyl_z(3.0, 3.0, (0, 8.0, 3.0)))
    parts.append(cyl_z(2.0, 1.0, (0, 9.5, 3.0)))
    # Verniers (attitude control)
    for dx in [-5.0, 5.0]:
        parts.append(cyl_z(0.5, 1.0, (dx, 4.5, -15.0)))
    # MS bay (internal - show as highlighted section)
    parts.append(box(10.0, 4.0, 10.0, (0, 4.0, -2.0)))

    return combine(*parts)


def build_dopp():
    """ドップ戦闘機 - Zeon atmospheric fighter"""
    parts = []

    # Disc-like body (saucer shape)
    parts.append(cyl_z(3.5, 1.5, (0, 1.2, 0), sections=24))
    # Center fuselage
    parts.append(box(4.0, 2.5, 7.0, (0, 1.2, -1.0)))
    # Nose
    parts.append(cone_z(1.8, 3.5, (0, 1.2, -5.0)))
    # Cockpit bubble
    parts.append(sphere(1.5, (0, 2.5, -1.0), subdivisions=2))
    # Tail boom
    parts.append(box(2.0, 1.5, 4.5, (0, 1.2, 5.0)))
    # Swept wings
    parts.append(box(14.0, 0.5, 5.0, (0, 0.8, -0.5)))
    # Wing guns
    parts.append(cyl_z(0.25, 3.0, (-6.0, 0.9, -3.0)))
    parts.append(cyl_z(0.25, 3.0, (6.0, 0.9, -3.0)))
    # Engine pods (2)
    parts.append(cyl_z(1.2, 4.0, (-3.5, 0.8, 1.5)))
    parts.append(cyl_z(1.2, 4.0, (3.5, 0.8, 1.5)))
    # Tailfins (4)
    for i in range(4):
        angle = i * 90 + 45
        fx = 0.9 * np.sin(np.radians(angle))
        fy = 0.9 * np.cos(np.radians(angle))
        parts.append(box(1.0, 1.0, 2.5, (fx, 1.2 + fy, 6.5)))
    # Nose cannon
    parts.append(cyl_z(0.3, 2.0, (0, 1.5, -7.5)))

    return combine(*parts)


def build_samson():
    """サムソン - Zeon MS carrier/transport trailer"""
    parts = []

    # Long flatbed trailer body
    parts.append(box(12.0, 3.0, 25.0, (0, 2.5, 0)))
    # Cab (front)
    parts.append(box(9.0, 5.0, 6.0, (0, 4.5, -15.5)))
    parts.append(box(7.0, 2.5, 0.5, (0, 7.0, -18.3)))  # windshield
    # Wheels (8 large wheels)
    for wx in [-5.5, 5.5]:
        for wz in [-8.0, -2.0, 4.0, 10.0]:
            parts.append(cyl(1.2, 2.5, (wx, 0.8, wz)))
    # MS mount cradle (on flatbed)
    parts.append(box(8.0, 2.5, 15.0, (0, 4.5, 5.0)))
    # Crane arm (for loading MS)
    parts.append(box(1.0, 8.0, 1.0, (-4.5, 7.5, -8.0)))
    parts.append(box(0.8, 0.8, 12.0, (-4.5, 12.0, -3.0)))
    # Support struts
    parts.append(cyl(0.5, 3.0, (-5.5, 2.0, -12.0)))
    parts.append(cyl(0.5, 3.0, (5.5, 2.0, -12.0)))
    # Spare fuel tanks
    parts.append(cyl_z(1.5, 6.0, (-5.5, 3.5, 5.0)))
    parts.append(cyl_z(1.5, 6.0, (5.5, 3.5, 5.0)))
    # Tow hitch
    parts.append(box(2.0, 1.0, 3.0, (0, 2.5, 13.5)))

    return combine(*parts)


# ─────────────────────────────────────────
#  追加 艦艇
# ─────────────────────────────────────────

def build_gwazine():
    """グワジン級大型戦艦 - Zeon's largest battleship (Degwin's flagship, 400m)"""
    parts = []
    cy = 18.0

    # Massive rectangular main hull
    parts.append(box(60.0, 28.0, 220.0, (0, cy, 0)))
    # Bow (angled wedge)
    parts.append(box(50.0, 22.0, 60.0, (0, cy, -140.0)))
    parts.append(cone_z(22.0, 50.0, (0, cy, -170.0)))
    # Stern section
    parts.append(box(65.0, 25.0, 50.0, (0, cy, 130.0)))
    # Massive superstructure/citadel
    parts.append(box(30.0, 40.0, 80.0, (0, cy + 30.0, -20.0)))
    # Flag bridge (Degwin's throne room area)
    parts.append(sphere(12.0, (0, cy + 55.0, -10.0)))
    parts.append(box(16.0, 8.0, 0.8, (0, cy + 65.0, -20.0)))  # panoramic windows
    # Secondary bridge
    parts.append(box(20.0, 20.0, 25.0, (0, cy + 30.0, 30.0)))
    # Main mega particle cannon batteries (very large)
    for side in [-1, 1]:
        for z in [-80.0, -40.0, 0.0, 40.0, 80.0]:
            parts.append(cyl_z(7.0, 6.0, (side * 35.0, cy + 15.0, z)))
            parts.append(cyl_z(2.0, 20.0, (side * 35.0, cy + 18.0, z - 12.0)))
            parts.append(cyl_z(2.0, 20.0, (side * 35.0 + 3.0, cy + 18.0, z - 12.0)))
    # Bow main guns (4 massive cannons)
    for dx in [-12.0, -4.0, 4.0, 12.0]:
        parts.append(cyl_z(4.5, 35.0, (dx, cy + 8.0, -200.0)))
    # Engine block (huge)
    parts.append(box(65.0, 25.0, 40.0, (0, cy, 160.0)))
    for dx in [-20.0, -7.0, 7.0, 20.0]:
        parts.append(cyl_z(8.5, 18.0, (dx, cy - 4.0, 176.0)))
    # MS hangar bays
    for side in [-1, 1]:
        parts.append(box(20.0, 18.0, 30.0, (side * 42.0, cy, 0)))
        parts.append(box(18.0, 16.0, 1.5, (side * 52.0, cy, 0)))  # hangar door
    # Propulsion rings
    parts.append(cyl_z(35.0, 4.0, (0, cy, 170.0), sections=48))

    return combine(*parts)


def build_big_tray():
    """ビッグトレー級陸上巡洋艦 - Federation land battleship (200m)"""
    parts = []
    cy = 8.0

    # Land battleship hull (very wide, tracked)
    parts.append(box(60.0, 12.0, 140.0, (0, cy, 0)))
    # Tread housings (4 wide tracks)
    parts.append(box(18.0, 10.0, 145.0, (-40.0, cy - 1.0, 0)))
    parts.append(box(18.0, 10.0, 145.0, (40.0, cy - 1.0, 0)))
    # Tread detail
    for i in range(-7, 8):
        for side in [-40.0, 40.0]:
            parts.append(cyl_z(4.0, 19.0, (side, 3.5, i * 9.5)))
    # Armor skirt over treads
    parts.append(box(16.0, 8.0, 148.0, (-40.0, cy + 4.0, 0)))
    parts.append(box(16.0, 8.0, 148.0, (40.0, cy + 4.0, 0)))
    # Bridge tower
    parts.append(box(18.0, 28.0, 30.0, (0, cy + 18.0, -30.0)))
    parts.append(box(14.0, 4.0, 0.5, (0, cy + 40.0, -45.0)))  # bridge windows
    # Main gun turrets (mega particle guns)
    for pos in [(-20.0, cy + 7.0, -50.0), (20.0, cy + 7.0, -50.0),
                (-20.0, cy + 7.0, 0.0),   (20.0, cy + 7.0, 0.0),
                (-20.0, cy + 7.0, 50.0),  (20.0, cy + 7.0, 50.0)]:
        parts.append(cyl_z(6.0, 5.0, pos))
        parts.append(cyl_z(1.5, 18.0, (pos[0], pos[1] + 3.0, pos[2] - 11.0)))
        parts.append(cyl_z(1.5, 18.0, (pos[0] + 2.5, pos[1] + 3.0, pos[2] - 11.0)))
    # Bow gun array (main forward armament)
    for dx in [-10.0, -3.0, 3.0, 10.0]:
        parts.append(cyl_z(3.0, 25.0, (dx, cy + 10.0, -80.0)))
    # MS hangar (belly)
    parts.append(box(45.0, 5.0, 60.0, (0, cy - 4.5, 20.0)))
    # Hangar doors
    parts.append(box(40.0, 4.5, 2.0, (0, cy - 4.5, 50.0)))
    parts.append(box(40.0, 4.5, 2.0, (0, cy - 4.5, -10.0)))
    # AA gun mounts (on top)
    for dx in [-25.0, 0, 25.0]:
        for dz in [-60.0, 0, 60.0]:
            parts.append(cyl_z(2.5, 2.5, (dx, cy + 7.0, dz)))
    # Stern
    parts.append(box(55.0, 10.0, 20.0, (0, cy, 75.0)))

    return combine(*parts)


def build_gallop():
    """ガロップ級陸上巡洋艦 - Zeon land battleship"""
    parts = []
    cy = 6.0

    # Zeon land warship - hover-type
    parts.append(box(30.0, 10.0, 80.0, (0, cy, 0)))
    # Bow wedge
    parts.append(box(22.0, 8.0, 25.0, (0, cy, -52.5)))
    parts.append(cone_z(10.0, 20.0, (0, cy, -65.0)))
    # Hover skirt (Minovsky craft)
    parts.append(box(35.0, 4.0, 85.0, (0, cy - 5.5, 0)))
    # Hover fans (visible under skirt edges)
    for dx in [-14.0, 14.0]:
        for dz in [-30.0, 0, 30.0]:
            parts.append(cyl_z(4.0, 1.5, (dx, cy - 6.0, dz)))
    # Bridge
    parts.append(box(10.0, 16.0, 15.0, (0, cy + 10.0, -25.0)))
    parts.append(box(8.0, 3.0, 0.5, (0, cy + 22.0, -32.5)))
    # Main gun turret (large)
    parts.append(cyl_z(6.0, 5.0, (0, cy + 6.0, -30.0)))
    parts.append(cyl_z(1.8, 20.0, (-2.0, cy + 8.5, -40.0)))
    parts.append(cyl_z(1.8, 20.0, (2.0, cy + 8.5, -40.0)))
    # Side sponson guns
    for side in [-1, 1]:
        parts.append(box(6.0, 5.0, 12.0, (side * 18.0, cy + 2.0, -10.0)))
        parts.append(cyl_z(1.0, 12.0, (side * 18.0, cy + 4.5, -17.0)))
    # MS hangar deck (back)
    parts.append(box(25.0, 5.0, 25.0, (0, cy + 3.0, 25.0)))
    # Engine exhausts
    parts.append(cyl_z(3.0, 6.0, (-8.0, cy, 42.0)))
    parts.append(cyl_z(3.0, 6.0, (8.0, cy, 42.0)))

    return combine(*parts)


def build_mad_angler():
    """マッドアングラー級潜水艦 - Zeon submarine carrier"""
    parts = []
    cy = 8.0

    # Submarine hull
    parts.append(cyl_z(10.0, 120.0, (0, cy, 0)))
    # Bow (pointed)
    parts.append(sphere(10.0, (0, cy, -62.0)))
    # Stern bulge
    parts.append(sphere(11.0, (0, cy, 62.0)))
    # Conning tower
    parts.append(box(12.0, 18.0, 25.0, (0, cy + 13.0, -10.0)))
    parts.append(box(10.0, 4.0, 0.5, (0, cy + 28.0, -22.5)))
    # Periscope / sensor mast
    parts.append(cyl_z(1.0, 15.0, (0, cy + 30.0, -12.0)))
    # MS hangar doors (side)
    parts.append(box(30.0, 12.0, 2.0, (-12.0, cy, -5.0)))
    parts.append(box(30.0, 12.0, 2.0, (12.0, cy, -5.0)))
    # Torpedo tubes (bow, 8)
    for i in range(4):
        dy = -3.0 + i * 2.0
        parts.append(cyl_z(1.2, 2.0, (-2.0, cy + dy, -72.0)))
        parts.append(cyl_z(1.2, 2.0, (2.0, cy + dy, -72.0)))
    # Deck gun
    parts.append(cyl_z(2.5, 3.0, (0, cy + 10.2, 5.0)))
    parts.append(cyl_z(0.8, 15.0, (0, cy + 11.5, -3.0)))
    # Propellers (2)
    parts.append(cyl_z(5.0, 2.0, (-6.0, cy, 62.0)))
    parts.append(cyl_z(5.0, 2.0, (6.0, cy, 62.0)))
    # Diving planes
    parts.append(box(30.0, 1.0, 8.0, (0, cy, -30.0)))
    parts.append(box(25.0, 1.0, 7.0, (0, cy, 40.0)))
    # Vertical rudder
    parts.append(box(1.5, 15.0, 12.0, (0, cy + 7.0, 55.0)))
    # Sonar dome (bow)
    parts.append(sphere(6.0, (0, cy, -70.0)))

    return combine(*parts)


def build_papua():
    """パプア級補給艦 - Zeon supply ship (320m)"""
    parts = []
    cy = 8.0

    # Supply ship: cargo containers arranged around central spine
    # Central spine
    parts.append(cyl_z(5.0, 200.0, (0, cy, 0)))
    # Command module (front)
    parts.append(sphere(12.0, (0, cy, -108.0)))
    parts.append(box(14.0, 10.0, 25.0, (0, cy, -90.0)))
    parts.append(box(10.0, 4.0, 0.5, (0, cy + 7.0, -103.0)))  # bridge windows
    # Engine module (back)
    parts.append(box(20.0, 20.0, 30.0, (0, cy, 110.0)))
    for dx in [-6.0, 0, 6.0]:
        for dy in [-6.0, 0, 6.0]:
            parts.append(cyl_z(2.5, 12.0, (dx, cy + dy, 126.0)))
    # Cargo containers (modular, attached to spine)
    container_positions = [
        (-12.0, cy + 6.0, -50.0), (12.0, cy + 6.0, -50.0),
        (-12.0, cy - 6.0, -50.0), (12.0, cy - 6.0, -50.0),
        (0, cy + 12.0, -20.0),    (0, cy - 12.0, -20.0),
        (-12.0, cy + 6.0, 10.0),  (12.0, cy + 6.0, 10.0),
        (-12.0, cy - 6.0, 10.0),  (12.0, cy - 6.0, 10.0),
        (0, cy + 12.0, 40.0),     (0, cy - 12.0, 40.0),
        (-12.0, cy + 6.0, 70.0),  (12.0, cy + 6.0, 70.0),
    ]
    for cx, ccy, cz in container_positions:
        parts.append(box(10.0, 10.0, 20.0, (cx, ccy, cz)))
    # Fuel tanks (large cylinders around mid-section)
    for i in range(4):
        angle = i * 90 + 45
        fx = 15.0 * np.sin(np.radians(angle))
        fy = 15.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(4.0, 60.0, (fx, cy + fy, -10.0)))
    # Docking clamps
    for dz in [-60.0, 0, 60.0]:
        parts.append(cyl_z(6.0, 3.0, (0, cy, dz)))

    return combine(*parts)


def build_columbus():
    """コロンブス級輸送艦 - Federation supply/transport ship (300m)"""
    parts = []
    cy = 8.0

    # Wide-body transport
    parts.append(box(40.0, 18.0, 160.0, (0, cy, 0)))
    # Bow
    parts.append(box(30.0, 14.0, 45.0, (0, cy, -102.5)))
    parts.append(sphere(14.0, (0, cy, -125.0)))
    # Bridge
    parts.append(box(14.0, 22.0, 22.0, (0, cy + 17.0, -20.0)))
    parts.append(box(12.0, 4.0, 0.5, (0, cy + 28.0, -31.0)))
    # Cargo bays (huge)
    parts.append(box(36.0, 10.0, 100.0, (0, cy - 5.0, 10.0)))
    # Side hatches
    for side in [-1, 1]:
        for dz in [-30.0, 10.0, 50.0]:
            parts.append(box(2.0, 8.0, 18.0, (side * 21.0, cy - 2.0, dz)))
    # Engines (back)
    parts.append(box(45.0, 16.0, 30.0, (0, cy, 95.0)))
    for dx in [-12.0, -4.0, 4.0, 12.0]:
        parts.append(cyl_z(5.0, 12.0, (dx, cy - 2.0, 107.0)))
    # Cargo cranes (top)
    for dz in [-40.0, 0, 40.0]:
        parts.append(box(0.8, 8.0, 0.8, (0, cy + 11.0, dz)))
        parts.append(box(16.0, 0.8, 0.8, (0, cy + 16.0, dz)))
    # Federation gun turrets (minimal - supply ship)
    for pos in [(0, cy + 10.0, -60.0), (0, cy + 10.0, 40.0)]:
        parts.append(cyl_z(3.5, 3.0, pos))
        parts.append(cyl_z(0.9, 10.0, (pos[0], pos[1] + 1.5, pos[2] - 6.0)))

    return combine(*parts)


# ─────────────────────────────────────────
#  追加 地形・拠点
# ─────────────────────────────────────────

def build_granada():
    """グラナダ - Zeon lunar base (dark side of moon)"""
    rng = np.random.default_rng(55)
    parts = []

    # Lunar surface (flat crater area)
    parts.append(box(600.0, 8.0, 600.0, (0, 0, 0)))
    # Crater rim
    for i in range(20):
        angle = i * 18
        cx = 280.0 * np.sin(np.radians(angle))
        cz = 280.0 * np.cos(np.radians(angle))
        h = rng.uniform(15.0, 35.0)
        parts.append(sphere(rng.uniform(20.0, 40.0), (cx, h, cz)))
    # Crater floor (lower)
    parts.append(box(500.0, 3.0, 500.0, (0, -8.0, 0)))

    # Base facilities (Zeon industrial complex)
    # Main factory dome
    parts.append(sphere(60.0, (0, 50.0, 0), subdivisions=3))
    parts.append(box(100.0, 8.0, 100.0, (0, 8.0, 0)))  # base ring
    # Factory windows
    parts.append(box(80.0, 5.0, 0.5, (0, 70.0, -59.5)))

    # Shipyard structures (open to space)
    parts.append(box(200.0, 20.0, 8.0, (-80.0, 12.0, 100.0)))
    parts.append(box(200.0, 20.0, 8.0, (-80.0, 12.0, -100.0)))
    parts.append(box(8.0, 20.0, 200.0, (-180.0, 12.0, 0)))
    # Docked ship frame
    parts.append(cyl_z(15.0, 100.0, (-80.0, 20.0, 0)))

    # Defense guns (domes on crater rim)
    for i in range(8):
        angle = i * 45
        gx = 200.0 * np.sin(np.radians(angle))
        gz = 200.0 * np.cos(np.radians(angle))
        parts.append(sphere(12.0, (gx, 12.0, gz), subdivisions=2))
        parts.append(cyl_z(3.0, 20.0, (gx, 12.0, gz)))

    # Radar arrays
    for i in range(6):
        angle = i * 60 + 30
        rx = 150.0 * np.sin(np.radians(angle))
        rz = 150.0 * np.cos(np.radians(angle))
        parts.append(cyl_z(2.0, 25.0, (rx, 8.0, rz)))
        parts.append(sphere(8.0, (rx, 35.0, rz)))

    # MS hangars (cliff face)
    for i in range(5):
        dx = -100.0 + i * 50.0
        parts.append(box(40.0, 25.0, 10.0, (dx, 20.0, -250.0)))
        parts.append(box(35.0, 22.0, 2.0, (dx, 20.0, -255.0)))

    # Supply depot
    for dx in [-60.0, 0, 60.0]:
        parts.append(box(25.0, 15.0, 20.0, (dx, 12.0, 150.0)))

    # Launch catapult (MS launch)
    parts.append(box(5.0, 3.0, 200.0, (100.0, 10.0, 0)))
    parts.append(box(5.0, 3.0, 200.0, (115.0, 10.0, 0)))

    return combine(*parts)


def build_odessa():
    """オデッサ鉱山基地 - Zeon mining/resource base (Eastern Europe)"""
    rng = np.random.default_rng(33)
    parts = []

    # Terrain - mountainous mining region
    parts.append(box(800.0, 15.0, 800.0, (0, 7.0, 0)))  # base ground

    # Mountains (surrounding)
    for i in range(12):
        angle = i * 30
        mx = 300.0 * np.sin(np.radians(angle))
        mz = 300.0 * np.cos(np.radians(angle))
        h = rng.uniform(80.0, 180.0)
        parts.append(sphere(rng.uniform(60.0, 100.0), (mx, h * 0.5, mz)))

    # Mine shafts (open pit mines)
    for i in range(4):
        dx = -120.0 + i * 80.0
        parts.append(cyl_z(40.0, 30.0, (dx, -5.0, -50.0), sections=24))

    # Industrial facilities
    # Main processing plant
    parts.append(box(120.0, 30.0, 80.0, (0, 22.0, 50.0)))
    parts.append(box(100.0, 5.0, 0.8, (0, 37.0, 10.0)))  # windows
    # Ore processing towers
    for dx in [-40.0, 0, 40.0]:
        parts.append(cyl_z(8.0, 50.0, (dx, 40.0, 80.0)))
        parts.append(cyl_z(4.0, 8.0, (dx, 65.0, 80.0)))  # smoke stacks top
    # Conveyor belt structure
    parts.append(box(8.0, 5.0, 200.0, (-60.0, 25.0, 0)))
    parts.append(box(8.0, 5.0, 200.0, (60.0, 25.0, 0)))

    # Zeon military HQ
    parts.append(box(50.0, 40.0, 60.0, (-150.0, 27.0, -100.0)))
    parts.append(box(45.0, 5.0, 0.6, (-150.0, 45.0, -130.0)))

    # MS deployment pads
    for i in range(6):
        dx = -150.0 + i * 60.0
        parts.append(box(18.0, 2.0, 18.0, (dx, 15.5, 150.0)))
        parts.append(cyl_z(2.0, 1.5, (dx, 16.5, 150.0)))

    # Defense line (trenches and gun emplacements)
    for i in range(10):
        dx = -240.0 + i * 50.0
        parts.append(box(30.0, 3.0, 5.0, (dx, 15.5, -200.0)))
        parts.append(cyl_z(4.0, 5.0, (dx, 16.0, -200.0)))
        parts.append(cyl_z(1.0, 12.0, (dx, 17.5, -200.0)))

    # Supply train tracks
    parts.append(box(4.0, 1.5, 500.0, (-10.0, 15.5, 0)))
    parts.append(box(4.0, 1.5, 500.0, (10.0, 15.5, 0)))

    # River (supply route)
    parts.append(box(25.0, 1.0, 400.0, (200.0, 15.5, 0)))

    return combine(*parts)


def build_texas_colony():
    """テキサスコロニー - Abandoned space colony (battle site for Char vs Sayla)"""
    parts = []

    # Space colony cylinder (abandoned, damaged)
    r = 25.0
    l = 250.0

    # Main cylinder (broken/damaged)
    parts.append(cyl_z(r, l, (0, 0, 0), sections=48))
    # End caps (one broken)
    parts.append(sphere(r, (0, 0, -l / 2), subdivisions=3))
    # Broken end cap (other side, jagged)
    parts.append(cyl_z(r, 3.0, (0, 0, l / 2), sections=48))
    # Damage: hull breaches (represented as missing sections - add inner ring)
    parts.append(cyl_z(r - 2.0, 1.0, (0, 0, 30.0), sections=48))
    parts.append(cyl_z(r - 2.0, 1.0, (0, 0, -30.0), sections=48))

    # Interior (visible from breach)
    # Desert/rocky terrain inside
    parts.append(box(45.0, 5.0, 200.0, (0, -r + 4.0, 0)))  # ground floor
    # Rocky formations inside
    for dx, dy, dz in [(-15.0, -r + 12.0, -80.0), (10.0, -r + 10.0, -40.0),
                       (-5.0, -r + 14.0, 30.0), (18.0, -r + 8.0, 80.0)]:
        parts.append(sphere(8.0, (dx, dy, dz)))
    # Old colony buildings (abandoned)
    for dx, dz in [(-10.0, -60.0), (8.0, -20.0), (-15.0, 40.0), (12.0, 70.0)]:
        h = 6.0
        parts.append(box(8.0, h, 8.0, (dx, -r + 4.0 + h / 2, dz)))
    # Mirror arrays (some broken)
    for i in range(6):
        angle = i * 60
        mx = (r + 12.0) * np.sin(np.radians(angle))
        my = (r + 12.0) * np.cos(np.radians(angle))
        if i % 2 == 0:  # some mirrors broken (tilted)
            parts.append(box(18.0, 0.5, 150.0, (mx, my, 0), Rz(angle + 30.0)))
        else:
            parts.append(box(18.0, 0.5, 150.0, (mx, my, 0)))
    # Solar panels (exterior, some damaged)
    for i in range(6):
        angle = i * 60 + 30
        px = (r + 18.0) * np.sin(np.radians(angle))
        py = (r + 18.0) * np.cos(np.radians(angle))
        parts.append(box(20.0, 1.5, 120.0, (px, py, 0)))
    # Docking ports
    parts.append(cyl_z(4.0, 20.0, (0, 0, -l / 2 - 10.0)))

    return combine(*parts)
