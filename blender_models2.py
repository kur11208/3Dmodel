"""Mobile Armors, Ships, Terrain, and support craft models."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from blender_utils import box, cyl, sph, cone_z, cone_neg_z, wedge, vfin


def build_ma04x():
    """MA-04X ザクレロ  25.2m"""
    p = []
    cy = 12.0
    p.append(sph(0, cy, 0, 7.0, 'olive'))
    p.append(sph(0, cy+2.05, -6.05, 2.55, 'olive'))
    p.append(cyl(0, cy+2.55, -8.55, 0.62, 0.22, 'cyan', axis='Y'))
    # pincers
    p.append(box(-2.52, cy+1.52, -9.05, 0.52, 3.05, 0.42, 'dk_olive'))
    p.append(box( 2.52, cy+1.52, -9.05, 0.52, 3.05, 0.42, 'dk_olive'))
    p.append(box(-2.05, cy-1.52, -9.05, 0.52, 3.05, 0.42, 'dk_olive'))
    p.append(box( 2.05, cy-1.52, -9.05, 0.52, 3.05, 0.42, 'dk_olive'))
    # wings
    p.append(box(-8.55, cy, -1.05, 8.05, 1.02, 2.55, 'dk_olive'))
    p.append(box( 8.55, cy, -1.05, 8.05, 1.02, 2.55, 'dk_olive'))
    # wing guns
    p.append(cyl(-13.05, cy+0.22, -2.55, 0.52, 3.05, 'dk_grey', axis='Y'))
    p.append(cyl( 13.05, cy+0.22, -2.55, 0.52, 3.05, 'dk_grey', axis='Y'))
    # thrusters
    p.append(cyl(-1.52, cy-0.52, 6.85, 1.22, 1.55, 'dk_grey'))
    p.append(cyl( 1.52, cy-0.52, 6.85, 1.22, 1.55, 'dk_grey'))
    p.append(cyl( 0,    cy+2.05, 6.85, 0.82, 1.05, 'dk_grey'))
    p.append(box(0, cy-5.55, 1.05, 1.02, 4.05, 0.52, 'dk_olive'))
    return p


def build_ma05():
    """MA-05 ビグロ  72.6m"""
    p = []
    cy = 12.0
    p.append(cyl(0, cy, 0, 4.05, 30.05, 'steel', axis='Y'))
    p.append(cone_z(0, cy, -30.05, 4.05, 10.05, 'steel'))
    p.append(sph(0, cy+2.55, -18.05, 3.05, 'steel'))
    p.append(cyl(0, cy+3.52, -20.85, 0.52, 0.22, 'cyan', axis='Y'))
    # fins (4 fins, cross)
    p.append(box(0, cy, 5.05, 15.05, 1.55, 8.05, 'dk_grey'))
    p.append(box(0, cy, 5.05,  1.55, 15.05, 8.05, 'dk_grey'))
    # mega particle cannon
    p.append(cyl(0, cy, -30.05, 2.55, 5.05, 'cyan', axis='Y'))
    # arms with claws
    p.append(cyl(-8.05, cy, -10.05, 1.02, 15.05, 'steel', axis='Z'))
    p.append(cyl( 8.05, cy, -10.05, 1.02, 15.05, 'steel', axis='Z'))
    p.append(box(-8.05, cy-7.55, -9.05, 2.55, 2.55, 3.05, 'dk_grey'))
    p.append(box( 8.05, cy-7.55, -9.05, 2.55, 2.55, 3.05, 'dk_grey'))
    # thruster ball
    p.append(sph(0, cy, 16.05, 5.05, 'steel'))
    p.append(cyl(-2.05, cy, 17.55, 3.05, 2.05, 'dk_grey'))
    p.append(cyl( 2.05, cy, 17.55, 3.05, 2.05, 'dk_grey'))
    return p


def build_ma08():
    """MA-08 ビグ・ザム  59.6m"""
    p = []
    by = 20.0
    p.append(sph(0, by, 0, 16.05, 'dk_purple'))
    p.append(box(0, 5.05, 0, 25.05, 5.05, 25.05, 'dk_purple'))
    # cockpit
    p.append(sph(0, by+8.05, -14.05, 4.05, 'purple'))
    p.append(box(0, by+8.05, -17.05, 6.05, 4.05, 2.05, 'purple'))
    p.append(cyl(0, by+9.55, -17.55, 2.05, 0.52, 'cyan', axis='Y'))
    # i-field dome
    p.append(sph(0, by+14.05, 0, 3.05, 'cyan'))
    # 12 cannons
    for i in range(6):
        a = i * 60
        cx = 16.55 * math.sin(math.radians(a)); cz = 16.55 * math.cos(math.radians(a))
        p.append(cyl(cx, by, cz, 1.02, 6.05, 'steel'))
    # 3 legs
    for i in range(3):
        a = i * 120 + 60
        lx = 10.05 * math.sin(math.radians(a)); lz = 10.05 * math.cos(math.radians(a))
        p.append(cyl(lx, 9.05, lz, 2.55, 18.05, 'dk_purple'))
        p.append(box(lx, 0.82, lz, 5.05, 2.05, 5.05, 'dk_purple'))
    # top thrusters
    p.append(cyl(0, by+18.05, 0, 5.05, 4.05, 'dk_grey'))
    p.append(cyl(-4.05, by+20.05, 0, 3.55, 3.05, 'dk_grey'))
    p.append(cyl( 4.05, by+20.05, 0, 3.55, 3.05, 'dk_grey'))
    return p


def build_man08():
    """MAN-08 エルメス"""
    p = []
    cy = 15.0
    p.append(cyl(0, cy, 0, 18.05, 8.05, 'steel', segs=32))
    p.append(sph(0, cy+5.05, 0, 12.05, 'lt_grey'))
    p.append(sph(0, cy+12.05, 0, 4.05, 'white'))
    p.append(cyl(0, cy+13.52, -3.82, 2.05, 0.32, 'cyan', axis='Y'))
    # 8 bit tubes
    for i in range(8):
        a = i * 45
        bx = 14.05 * math.sin(math.radians(a)); bz = 14.05 * math.cos(math.radians(a))
        p.append(cyl(bx, cy+0.52, bz, 1.02, 1.55, 'dk_grey'))
    # floating bits
    for i in range(8):
        a = i * 45
        bx = 22.05 * math.sin(math.radians(a)); bz = 22.05 * math.cos(math.radians(a))
        p.append(box(bx, cy+5.05, bz, 1.55, 1.55, 2.55, 'steel'))
        p.append(cone_z(bx, cy+4.05, bz-1.52, 0.62, 1.55, 'cyan'))
    p.append(cyl(0, cy-5.05, -10.05, 3.05, 4.05, 'cyan', axis='Y'))
    p.append(cyl(0, cy-5.05, 0, 20.05, 2.05, 'dk_grey', segs=32))
    return p


def build_mam07():
    """MAM-07 グラブロ  73.1m"""
    p = []
    cy = 8.0
    p.append(cyl(0, cy, 0, 7.05, 50.05, 'teal', axis='Y'))
    p.append(sph(0, cy, -26.05, 7.05, 'teal'))
    p.append(cone_neg_z(0, cy, 25.05, 7.05, 12.05, 'teal'))
    p.append(sph(0, cy+5.55, -15.05, 3.55, 'teal'))
    p.append(cyl(0, cy+7.05, -17.05, 1.55, 0.32, 'cyan', axis='Y'))
    p.append(box(0, cy+7.05, -8.05, 4.05, 6.05, 8.05, 'dk_grey'))
    for side in [-1, 1]:
        p.append(cyl(side*8.05, cy, -12.05, 1.55, 18.05, 'dk_grey', axis='Z'))
        p.append(cyl(side*8.05, cy, 6.05, 1.55, 18.05, 'dk_grey', axis='Z'))
        p.append(box(side*8.05, cy-9.05, -12.05, 4.05, 4.05, 3.05, 'steel'))
        p.append(box(side*8.05, cy-9.05, 6.05, 4.05, 4.05, 3.05, 'steel'))
    for i in range(4):
        dy = -3.05 + i * 2.05
        p.append(cyl(-2.05, cy+dy, -72.05, 1.22, 2.05, 'dk_grey', axis='Y'))
        p.append(cyl( 2.05, cy+dy, -72.05, 1.22, 2.05, 'dk_grey', axis='Y'))
    p.append(box(0, cy, -30.05, 30.05, 1.02, 8.05, 'dk_grey'))
    p.append(box(0, cy, 40.05, 25.05, 1.02, 7.05, 'dk_grey'))
    p.append(box(0, cy+7.05, 55.05, 1.55, 15.05, 12.05, 'dk_grey'))
    p.append(cyl(-6.05, cy, 62.05, 5.05, 2.05, 'dk_grey'))
    p.append(cyl( 6.05, cy, 62.05, 5.05, 2.05, 'dk_grey'))
    return p


def build_max03():
    """MAX-03 アッザム  62.0m"""
    p = []
    cy = 12.0
    p.append(cyl(0, cy, 0, 16.05, 5.05, 'teal', segs=32))
    p.append(sph(0, cy+3.05, 0, 11.05, 'dk_grey'))
    p.append(cyl(0, cy-1.55, 0, 18.05, 2.05, 'dk_grey', segs=32))
    p.append(sph(0, cy+9.55, 0, 3.05, 'white'))
    p.append(cyl(0, cy+11.05, -2.82, 1.55, 0.32, 'cyan', axis='Y'))
    for i in range(4):
        a = i * 90 + 45
        lx = 14.05 * math.sin(math.radians(a)); lz = 14.05 * math.cos(math.radians(a))
        p.append(cyl(lx, 4.05, lz, 2.05, 8.05, 'dk_grey'))
        p.append(box(lx, 0.52, lz, 4.55, 1.55, 4.55, 'dk_grey'))
    for i in range(4):
        a = i * 90
        cx = 16.55 * math.sin(math.radians(a)); cz = 16.55 * math.cos(math.radians(a))
        p.append(cyl(cx, cy+1.05, cz, 1.22, 6.05, 'steel', axis='Y'))
    p.append(box(0, cy-4.05, 0, 8.05, 3.05, 8.05, 'dk_grey'))
    for dx in [-3.05, 0, 3.05]:
        p.append(cyl(dx, cy+1.05, 16.55, 1.55, 2.05, 'dk_grey'))
    return p


# ── Support craft ──────────────────────────────────────────────

def build_core_fighter():
    """FF-X7 コアファイター"""
    p = []
    p.append(box(0, 1.05, 0, 4.05, 1.55, 10.05, 'white'))
    p.append(cone_z(0, 1.05, -7.25, 1.82, 4.55, 'white'))
    p.append(box(0, 1.85, -1.55, 2.05, 0.92, 2.55, 'cyan', bw=0.02))
    p.append(box(0, 0.82, 1.05, 12.05, 0.42, 5.05, 'white'))
    p.append(box(0, 2.22, 1.55, 0.32, 2.25, 4.05, 'white'))
    p.append(cyl(-0.92, 0.82, 5.62, 0.72, 1.22, 'dk_grey'))
    p.append(cyl( 0.92, 0.82, 5.62, 0.72, 1.22, 'dk_grey'))
    for pos in [(-0.52, 1.55, -8.55), (0.52, 1.55, -8.55)]:
        p.append(cyl(pos[0], pos[1], pos[2], 0.22, 1.55, 'dk_grey', axis='Y'))
    for i in range(4):
        a = i * 90 + 45
        fx = 0.92 * math.sin(math.radians(a)); fz = 0.92 * math.cos(math.radians(a))
        p.append(box(fx, 0.82+fz, 6.55, 1.02, 1.02, 2.55, 'white'))
    return p


def build_g_armor():
    """Gアーマー"""
    p = []
    p.append(box(0, 0, 0, 8.05, 3.05, 16.05, 'white'))
    p.append(cone_z(0, 0, -11.05, 4.05, 6.05, 'white'))
    p.append(box(0, 2.05, -3.55, 4.05, 1.55, 9.05, 'white'))
    p.append(cone_z(0, 2.05, -8.05, 1.82, 4.05, 'white'))
    p.append(box(0, 2.85, -2.05, 2.05, 0.92, 2.05, 'cyan', bw=0.02))
    p.append(box(0, 3.55, 4.05, 5.05, 5.05, 5.05, 'white'))
    p.append(box(0, 6.55, 3.05, 2.05, 2.05, 1.85, 'white'))
    p.append(box(0, 7.45, 2.35, 0.15, 2.15, 0.08, 'yellow', bw=0.01))
    p.append(box(0, -0.52, 1.05, 22.05, 0.62, 8.05, 'white'))
    p.append(box(-5.55, 0.52, 2.05, 2.55, 2.55, 10.05, 'lt_blue'))
    p.append(box( 5.55, 0.52, 2.05, 2.55, 2.55, 10.05, 'lt_blue'))
    for ex in [-2.05, 2.05]:
        p.append(cyl(ex, 0, 8.55, 1.55, 3.05, 'dk_grey'))
    return p


def build_medea():
    """メデア輸送機"""
    p = []
    p.append(box(0, 8.05, 0, 20.05, 10.05, 65.05, 'off_white'))
    p.append(sph(0, 8.05, -35.05, 9.05, 'off_white'))
    p.append(box(0, 8.05, 38.05, 18.05, 8.05, 20.05, 'off_white'))
    p.append(box(0, 14.05, -36.05, 12.05, 3.05, 0.52, 'cyan', bw=0.02))
    p.append(box(0, 3.55, 0, 18.05, 5.05, 50.05, 'lt_grey'))
    p.append(box(0, 3.55, 26.05, 16.05, 4.05, 2.05, 'dk_grey'))
    p.append(box(0, 14.55, 5.05, 80.05, 2.05, 25.05, 'off_white'))
    for ex in [-25.05, -38.05, 25.05, 38.05]:
        p.append(cyl(ex, 13.55, 5.05, 3.05, 12.05, 'dk_grey'))
        p.append(cyl(ex, 13.55, -1.55, 4.55, 0.42, 'dk_grey'))
    p.append(box(0, 17.05, 38.05, 1.22, 12.05, 12.05, 'off_white'))
    p.append(box(0, 14.05, 40.05, 30.05, 1.55, 10.05, 'off_white'))
    return p


def build_komusai():
    """コムサイ"""
    p = []
    p.append(box(0, 4.05, 0, 14.05, 6.05, 22.05, 'grey'))
    p.append(sph(0, 4.05, -13.05, 7.05, 'grey'))
    p.append(box(0, 7.05, -7.05, 6.05, 3.55, 5.05, 'grey'))
    p.append(box(0, 8.55, -9.55, 5.05, 2.05, 0.52, 'cyan', bw=0.02))
    p.append(box(0, 0.52, 0, 14.05, 1.55, 22.05, 'dk_grey'))
    p.append(box(0, 3.05, 4.05, 28.05, 0.82, 10.05, 'grey'))
    p.append(box(-1.02, 3.55, 5.05, 1.02, 4.05, 4.05, 'steel'))
    p.append(box( 1.02, 3.55, 5.05, 1.02, 4.05, 4.05, 'steel'))
    p.append(cyl(-3.55, 3.05, 12.05, 2.55, 5.05, 'dk_grey'))
    p.append(cyl( 3.55, 3.05, 12.05, 2.55, 5.05, 'dk_grey'))
    p.append(cyl(0, 8.05, 3.05, 3.05, 3.05, 'dk_grey'))
    p.append(cyl(0, 9.55, 3.05, 2.05, 1.05, 'dk_grey'))
    for dx in [-5.05, 5.05]:
        p.append(cyl(dx, 4.55, -15.05, 0.52, 1.05, 'dk_grey'))
    return p


def build_dopp():
    """ドップ戦闘機"""
    p = []
    p.append(cyl(0, 1.22, 0, 3.55, 1.55, 'olive', segs=24))
    p.append(box(0, 1.22, -1.05, 4.05, 2.55, 7.05, 'olive'))
    p.append(cone_z(0, 1.22, -5.05, 1.82, 3.55, 'olive'))
    p.append(sph(0, 2.55, -1.05, 1.55, 'cyan'))
    p.append(box(0, 0.82, 4.05, 5.55, 0.22, 2.55, 'dk_olive'))
    p.append(box(0, 0.82, -0.55, 14.05, 0.52, 5.05, 'olive'))
    p.append(cyl(-3.55, 0.82, 1.55, 1.22, 4.05, 'dk_grey'))
    p.append(cyl( 3.55, 0.82, 1.55, 1.22, 4.05, 'dk_grey'))
    p.append(cyl(-6.05, 0.92, -3.05, 0.25, 3.05, 'dk_grey', axis='Y'))
    p.append(cyl( 6.05, 0.92, -3.05, 0.25, 3.05, 'dk_grey', axis='Y'))
    p.append(cyl(0, 1.52, -7.55, 0.32, 2.05, 'dk_grey', axis='Y'))
    for i in range(4):
        a = i * 90 + 45
        fx = 0.92 * math.sin(math.radians(a)); fy = 0.92 * math.cos(math.radians(a))
        p.append(box(fx, 1.22+fy, 6.55, 1.02, 1.02, 2.55, 'dk_olive'))
    return p


def build_samson():
    """サムソン輸送車"""
    p = []
    p.append(box(0, 2.55, 0, 12.05, 3.05, 25.05, 'dk_olive'))
    p.append(box(0, 4.55, -15.55, 9.05, 5.05, 6.05, 'dk_olive'))
    p.append(box(0, 7.05, -18.32, 7.05, 2.55, 0.52, 'cyan', bw=0.02))
    for wx in [-5.55, 5.55]:
        for wz in [-8.05, -2.05, 4.05, 10.05]:
            p.append(cyl(wx, 0.82, wz, 1.22, 2.55, 'dk_grey', axis='X'))
    p.append(box(0, 4.55, 5.05, 8.05, 2.55, 15.05, 'dk_grey'))
    p.append(box(-4.55, 7.55, -8.05, 1.02, 8.05, 1.02, 'steel'))
    p.append(box(-4.55, 12.05, -3.05, 0.82, 0.82, 12.05, 'steel'))
    p.append(cyl(-5.55, 2.05, -12.05, 0.52, 3.05, 'dk_grey', axis='Z'))
    p.append(cyl( 5.55, 2.05, -12.05, 0.52, 3.05, 'dk_grey', axis='Z'))
    p.append(cyl(-5.55, 3.55, 5.05, 1.55, 6.05, 'lt_grey', axis='Y'))
    p.append(cyl( 5.55, 3.55, 5.05, 1.55, 6.05, 'lt_grey', axis='Y'))
    return p


# ── Ships ──────────────────────────────────────────────────────

def build_white_base():
    """ホワイトベース  Pegasus class"""
    p = []
    p.append(box(0, 15.05, 0, 45.05, 18.05, 120.05, 'white'))
    p.append(box(0, 15.05, -70.05, 30.05, 14.05, 60.05, 'white'))
    p.append(cone_z(0, 15.05, -100.05, 12.05, 30.05, 'lt_grey'))
    p.append(box(0, 26.05, -10.05, 12.05, 25.05, 18.05, 'white'))
    p.append(box(0, 36.05, -21.25, 10.05, 4.05, 0.52, 'cyan', bw=0.02))
    p.append(box(-35.05, 13.05, 0, 12.05, 10.05, 120.05, 'lt_blue'))
    p.append(box( 35.05, 13.05, 0, 12.05, 10.05, 120.05, 'lt_blue'))
    p.append(box(0, 8.05, -55.05, 25.05, 12.05, 8.05, 'white'))
    p.append(box(0, 15.05, 65.05, 45.05, 15.05, 30.05, 'white'))
    for ex in [-12.05, 12.05]:
        p.append(cyl(ex, 13.05, 76.05, 7.05, 12.05, 'dk_grey'))
    for ex in [-22.05, 22.05]:
        p.append(cyl(ex, 13.05, 74.05, 5.05, 10.05, 'dk_grey'))
    for ex in [-35.05, 35.05]:
        p.append(cyl(ex, 13.05, 66.05, 4.55, 10.05, 'dk_grey'))
    for pos in [(-15.05, 23.55, -40.05), (15.05, 23.55, -40.05),
                (-15.05, 23.55, 10.05),  (15.05, 23.55, 10.05)]:
        p.append(cyl(pos[0], pos[1], pos[2], 3.55, 3.05, 'steel'))
        p.append(cyl(pos[0], pos[1]+0.52, pos[2]-4.05, 0.82, 5.05, 'steel', axis='Y'))
        p.append(cyl(pos[0]+1.22, pos[1]+0.52, pos[2]-4.05, 0.82, 5.05, 'steel', axis='Y'))
    p.append(cyl(-8.05, 18.05, -110.05, 3.05, 15.05, 'cyan', axis='Y'))
    p.append(cyl( 8.05, 18.05, -110.05, 3.05, 15.05, 'cyan', axis='Y'))
    p.append(box(0, 9.05, 30.05, 14.05, 4.05, 20.05, 'lt_grey'))
    p.append(box(0, 4.55, -55.05, 40.05, 4.05, 80.05, 'dk_grey'))
    return p


def build_magellan():
    """マゼラン級戦艦"""
    p = []
    p.append(box(0, 12.05, 0, 50.05, 20.05, 180.05, 'white'))
    p.append(cone_z(0, 12.05, -115.05, 20.05, 50.05, 'lt_grey'))
    p.append(box(0, 12.05, 105.05, 55.05, 22.05, 40.05, 'white'))
    p.append(box(0, 26.05, -20.05, 18.05, 30.05, 35.05, 'white'))
    p.append(box(0, 40.05, -36.05, 14.05, 5.05, 0.52, 'cyan', bw=0.02))
    p.append(box(0, 26.05, 20.05, 10.05, 15.05, 15.05, 'white'))
    for side in [-1, 1]:
        for z in [-60.05, -30.05, 10.05, 40.05]:
            p.append(cyl(side*28.05, 22.55, z, 5.05, 4.05, 'steel'))
            p.append(cyl(side*28.05-2.05, 24.55, z-7.05, 1.22, 12.05, 'steel', axis='Y'))
            p.append(cyl(side*28.05+2.05, 24.55, z-7.05, 1.22, 12.05, 'steel', axis='Y'))
    for dx in [-8.05, -3.05, 3.05, 8.05]:
        p.append(cyl(dx, 17.05, -140.05, 2.55, 20.05, 'cyan', axis='Y'))
    for dx in [-15.05, -5.05, 5.05, 15.05]:
        p.append(cyl(dx, 10.05, 126.05, 6.05, 14.05, 'dk_grey'))
    return p


def build_salamis():
    """サラミス級巡洋艦"""
    p = []
    p.append(box(0, 8.05, 0, 28.05, 14.05, 130.05, 'white'))
    p.append(cone_z(0, 8.05, -85.05, 12.05, 40.05, 'lt_grey'))
    p.append(box(0, 8.05, 80.05, 32.05, 15.05, 25.05, 'white'))
    p.append(box(0, 17.05, -10.05, 10.05, 20.05, 22.05, 'white'))
    p.append(box(0, 26.05, -21.25, 8.05, 3.05, 0.42, 'cyan', bw=0.02))
    p.append(sph(0, 27.05, 5.05, 4.05, 'white'))
    p.append(cyl(0, 32.05, 5.05, 0.52, 8.05, 'steel', axis='Z'))
    for pos in [(-12.05, 16.05, -45.05), (12.05, 16.05, -45.05),
                (-12.05, 16.05, 20.05),  (12.05, 16.05, 20.05)]:
        p.append(cyl(pos[0], pos[1], pos[2], 3.05, 3.05, 'steel'))
        p.append(cyl(pos[0], pos[1]+0.52, pos[2]-6.05, 0.82, 10.05, 'steel', axis='Y'))
    p.append(cyl(-4.05, 11.05, -100.05, 2.05, 15.05, 'cyan', axis='Y'))
    p.append(cyl( 4.05, 11.05, -100.05, 2.05, 15.05, 'cyan', axis='Y'))
    for dx in [-8.05, 0, 8.05]:
        p.append(cyl(dx, 6.05, 88.05, 4.55, 10.05, 'dk_grey'))
    return p


def build_musai():
    """ムサイ級軽巡洋艦"""
    p = []
    p.append(box(0, 10.05, 0, 22.05, 12.05, 120.05, 'olive'))
    p.append(box(0, 22.05, 5.05, 8.05, 20.05, 110.05, 'olive'))
    p.append(box(0, 10.05, -75.05, 18.05, 10.05, 50.05, 'olive'))
    p.append(cone_z(0, 10.05, -100.05, 8.05, 30.05, 'dk_olive'))
    p.append(sph(0, 32.05, -15.05, 6.05, 'dk_olive'))
    p.append(box(0, 32.05, -5.05, 8.05, 6.05, 12.05, 'dk_olive'))
    p.append(cyl(0, 36.05, -18.55, 2.55, 0.42, 'cyan', axis='Y'))
    p.append(box(0, 8.05, 70.05, 30.05, 8.05, 30.05, 'olive'))
    p.append(cyl(-14.05, 8.05, 82.05, 6.05, 25.05, 'dk_grey'))
    p.append(cyl( 14.05, 8.05, 82.05, 6.05, 25.05, 'dk_grey'))
    p.append(sph(-14.05, 8.05, 96.05, 6.55, 'dk_grey'))
    p.append(sph( 14.05, 8.05, 96.05, 6.55, 'dk_grey'))
    p.append(cyl( 0, 15.05, -118.05, 2.55, 20.05, 'cyan', axis='Y'))
    p.append(cyl(-6.05, 13.05, -115.05, 2.05, 18.05, 'cyan', axis='Y'))
    p.append(cyl( 6.05, 13.05, -115.05, 2.05, 18.05, 'cyan', axis='Y'))
    for z in [-40.05, 0, 35.05]:
        p.append(cyl(0, 30.05, z, 3.55, 3.05, 'steel'))
        p.append(cyl(0, 32.55, z-5.05, 0.92, 8.05, 'steel', axis='Y'))
        p.append(cyl(0, 32.55, z+1.05, 0.92, 8.05, 'steel', axis='Y'))
    p.append(box(-4.05, 10.05, -60.05, 3.05, 2.05, 40.05, 'dk_grey'))
    p.append(box( 4.05, 10.05, -60.05, 3.05, 2.05, 40.05, 'dk_grey'))
    return p


def build_chibe():
    """チベ級重巡洋艦"""
    p = []
    p.append(box(0, 10.05, 0, 30.05, 15.05, 130.05, 'dk_grey'))
    p.append(box(0, 22.05, 5.05, 12.05, 25.05, 120.05, 'dk_grey'))
    p.append(box(0, 10.05, -85.05, 24.05, 12.05, 55.05, 'charcoal'))
    p.append(cone_z(0, 10.05, -112.05, 10.05, 35.05, 'charcoal'))
    p.append(sph(0, 37.05, -15.05, 7.55, 'charcoal'))
    p.append(cyl(0, 42.05, -18.55, 3.05, 0.42, 'cyan', axis='Y'))
    for side in [-1, 1]:
        for z in [-50.05, -15.05, 20.05]:
            p.append(cyl(side*17.05, 22.55, z, 5.05, 4.05, 'steel'))
            p.append(cyl(side*17.05, 24.55, z-9.05, 1.42, 15.05, 'steel', axis='Y'))
            p.append(cyl(side*17.05+2.55, 24.55, z-9.05, 1.42, 15.05, 'steel', axis='Y'))
    for dx in [-9.05, -3.05, 3.05, 9.05]:
        p.append(cyl(dx, 16.05, -130.05, 3.05, 22.05, 'cyan', axis='Y'))
    p.append(box(0, 10.05, 82.05, 35.05, 14.05, 35.05, 'dk_grey'))
    for dx in [-12.05, -4.05, 4.05, 12.05]:
        p.append(cyl(dx, 8.05, 96.05, 5.55, 14.05, 'dk_grey'))
    return p


def build_gaw():
    """ガウ攻撃空母"""
    p = []
    p.append(box(0, 12.05, 0, 60.05, 20.05, 220.05, 'olive'))
    p.append(box(0, 12.05, -130.05, 40.05, 16.05, 60.05, 'olive'))
    p.append(cone_z(0, 12.05, -160.05, 18.05, 40.05, 'dk_olive'))
    p.append(box(0, 10.05, 20.05, 160.05, 8.05, 120.05, 'dk_olive'))
    p.append(box(-90.05, 8.05, 20.05, 20.05, 6.05, 80.05, 'dk_olive'))
    p.append(box( 90.05, 8.05, 20.05, 20.05, 6.05, 80.05, 'dk_olive'))
    p.append(box(0, 35.05, -60.05, 20.05, 35.05, 40.05, 'olive'))
    p.append(box(0, 52.05, -80.05, 18.05, 5.05, 0.62, 'cyan', bw=0.03))
    p.append(box(0, 10.55, 10.05, 40.05, 4.05, 80.05, 'dk_grey'))
    for ex in [-55.05, -20.05, 20.05, 55.05]:
        p.append(cyl(ex, 4.05, 95.05, 10.05, 30.05, 'dk_grey'))
        p.append(sph(ex, 4.05, 111.05, 10.55, 'dk_grey'))
    for pos in [(-20.05, 22.55, -80.05), (20.05, 22.55, -80.05),
                (-20.05, 22.55, 20.05),  (20.05, 22.55, 20.05)]:
        p.append(cyl(pos[0], pos[1], pos[2], 5.05, 4.05, 'steel'))
        p.append(cyl(pos[0], pos[1]+2.55, pos[2]-7.05, 1.22, 12.05, 'steel', axis='Y'))
        p.append(cyl(pos[0]+2.05, pos[1]+2.55, pos[2]-7.05, 1.22, 12.05, 'steel', axis='Y'))
    p.append(box(-80.05, 2.05, 15.05, 1.55, 15.05, 40.05, 'dk_grey'))
    p.append(box( 80.05, 2.05, 15.05, 1.55, 15.05, 40.05, 'dk_grey'))
    return p


def build_zanzibar():
    """ザンジバル級機動巡洋艦"""
    p = []
    p.append(box(0, 10.05, 0, 35.05, 16.05, 130.05, 'olive'))
    p.append(box(0, 28.05, 10.05, 25.05, 30.05, 100.05, 'dk_olive'))
    p.append(box(0, 10.05, -80.05, 28.05, 13.05, 55.05, 'olive'))
    p.append(cone_z(0, 10.05, -107.05, 12.05, 30.05, 'dk_olive'))
    p.append(sph(0, 45.05, -5.05, 7.05, 'charcoal'))
    p.append(cyl(0, 50.05, -9.55, 2.82, 0.42, 'cyan', axis='Y'))
    p.append(cyl(-5.05, 17.05, -122.05, 3.05, 20.05, 'cyan', axis='Y'))
    p.append(cyl( 5.05, 17.05, -122.05, 3.05, 20.05, 'cyan', axis='Y'))
    p.append(box(0, 10.05, 80.05, 40.05, 14.05, 30.05, 'olive'))
    p.append(cyl(-14.05, 10.05, 95.05, 8.05, 18.05, 'dk_grey'))
    p.append(cyl( 14.05, 10.05, 95.05, 8.05, 18.05, 'dk_grey'))
    p.append(box(0, 0.55, 10.05, 30.05, 5.05, 80.05, 'dk_grey'))
    p.append(box(0, 2.05, -55.05, 20.05, 10.05, 8.05, 'dk_grey'))
    for pos in [(-14.05, 18.55, -30.05), (14.05, 18.55, -30.05)]:
        p.append(cyl(pos[0], pos[1], pos[2], 4.05, 3.55, 'steel'))
        p.append(cyl(pos[0], pos[1]+1.55, pos[2]-6.05, 1.02, 10.05, 'steel', axis='Y'))
    return p


def build_dolos():
    """ドロス級大型機動母艦"""
    p = []
    p.append(cyl(0, 40.05, 0, 60.05, 1500.05, 'dk_grey', axis='Y'))
    p.append(cone_z(0, 40.05, -900.05, 60.05, 300.05, 'charcoal'))
    p.append(box(0, 40.05, 900.05, 130.05, 130.05, 400.05, 'dk_grey'))
    for side in [-1, 1]:
        for z in [-300.05, -100.05, 100.05, 300.05, 500.05]:
            p.append(box(side*65.05, 40.05, z, 40.05, 30.05, 80.05, 'charcoal'))
            p.append(box(side*85.05, 40.05, z, 38.05, 28.05, 1.55, 'dk_grey'))
    p.append(box(0, 120.05, -100.05, 30.05, 150.05, 60.05, 'charcoal'))
    for dx in [-40.05, -15.05, 15.05, 40.05]:
        p.append(cyl(dx, 60.05, -1100.05, 15.05, 200.05, 'cyan', axis='Y'))
    for dx in [-40.05, -13.05, 13.05, 40.05]:
        for dy in [-40.05, 0, 40.05]:
            p.append(cyl(dx, 40.05+dy, 1100.05, 20.05, 60.05, 'dk_grey'))
    p.append(cyl(0, 40.05, 200.05, 75.05, 5.05, 'steel', segs=48))
    p.append(cyl(0, 40.05, -200.05, 75.05, 5.05, 'steel', segs=48))
    return p


def build_gwazine():
    """グワジン級大型戦艦"""
    p = []
    p.append(box(0, 18.05, 0, 60.05, 28.05, 220.05, 'charcoal'))
    p.append(box(0, 18.05, -140.05, 50.05, 22.05, 60.05, 'dk_grey'))
    p.append(cone_z(0, 18.05, -170.05, 22.05, 50.05, 'dk_grey'))
    p.append(box(0, 18.05, 130.05, 65.05, 25.05, 50.05, 'charcoal'))
    p.append(box(0, 40.05, -20.05, 30.05, 40.05, 80.05, 'charcoal'))
    p.append(sph(0, 65.05, -10.05, 12.05, 'dk_grey'))
    p.append(box(0, 73.05, -20.05, 16.05, 8.05, 0.82, 'cyan', bw=0.03))
    for side in [-1, 1]:
        for z in [-80.05, -40.05, 0, 40.05, 80.05]:
            p.append(cyl(side*35.05, 25.05, z, 7.05, 6.05, 'steel'))
            p.append(cyl(side*35.05, 27.05, z-12.05, 2.05, 20.05, 'steel', axis='Y'))
            p.append(cyl(side*35.05+3.05, 27.05, z-12.05, 2.05, 20.05, 'steel', axis='Y'))
    for dx in [-12.05, -4.05, 4.05, 12.05]:
        p.append(cyl(dx, 18.05, -200.05, 4.55, 35.05, 'cyan', axis='Y'))
    p.append(box(0, 18.05, 160.05, 65.05, 25.05, 40.05, 'charcoal'))
    for dx in [-20.05, -7.05, 7.05, 20.05]:
        p.append(cyl(dx, 14.05, 176.05, 8.55, 18.05, 'dk_grey'))
    for side in [-1, 1]:
        p.append(box(side*42.05, 18.05, 0, 20.05, 18.05, 30.05, 'dk_grey'))
        p.append(box(side*52.05, 18.05, 0, 18.05, 16.05, 1.55, 'charcoal'))
    return p


def build_big_tray():
    """ビッグトレー陸上巡洋艦"""
    p = []
    p.append(box(0, 8.05, 0, 60.05, 12.05, 140.05, 'white'))
    p.append(box(-40.05, 7.05, 0, 18.05, 10.05, 145.05, 'lt_blue'))
    p.append(box( 40.05, 7.05, 0, 18.05, 10.05, 145.05, 'lt_blue'))
    for i in range(-7, 8):
        for side in [-40.05, 40.05]:
            p.append(cyl(side, 3.55, i*9.55, 4.05, 19.05, 'dk_grey', axis='X'))
    p.append(box(-40.05, 11.05, 0, 16.05, 8.05, 148.05, 'white'))
    p.append(box( 40.05, 11.05, 0, 16.05, 8.05, 148.05, 'white'))
    p.append(box(0, 26.05, -30.05, 18.05, 28.05, 30.05, 'white'))
    p.append(box(0, 40.05, -45.05, 14.05, 4.05, 0.55, 'cyan', bw=0.03))
    for pos in [(-20.05, 15.05, -50.05), (20.05, 15.05, -50.05),
                (-20.05, 15.05, 0),      (20.05, 15.05, 0),
                (-20.05, 15.05, 50.05),  (20.05, 15.05, 50.05)]:
        p.append(cyl(pos[0], pos[1], pos[2], 6.05, 5.05, 'steel'))
        p.append(cyl(pos[0], pos[1]+3.05, pos[2]-11.05, 1.55, 18.05, 'steel', axis='Y'))
        p.append(cyl(pos[0]+2.55, pos[1]+3.05, pos[2]-11.05, 1.55, 18.05, 'steel', axis='Y'))
    for dx in [-10.05, -3.05, 3.05, 10.05]:
        p.append(cyl(dx, 18.05, -80.05, 3.05, 25.05, 'cyan', axis='Y'))
    p.append(box(0, 7.55, 20.05, 45.05, 5.05, 60.05, 'lt_grey'))
    return p


def build_gallop():
    """ガロップ陸上巡洋艦"""
    p = []
    p.append(box(0, 6.05, 0, 30.05, 10.05, 80.05, 'dk_olive'))
    p.append(box(0, 6.05, -52.55, 22.05, 8.05, 25.05, 'dk_olive'))
    p.append(cone_z(0, 6.05, -65.05, 10.05, 20.05, 'dk_olive'))
    p.append(box(0, 0.55, 0, 35.05, 4.05, 85.05, 'dk_grey'))
    for dx in [-14.05, 14.05]:
        for dz in [-30.05, 0, 30.05]:
            p.append(cyl(dx, 0.05, dz, 4.05, 1.55, 'dk_grey'))
    p.append(box(0, 18.05, -25.05, 10.05, 16.05, 15.05, 'dk_olive'))
    p.append(box(0, 24.05, -32.55, 8.05, 3.05, 0.52, 'cyan', bw=0.02))
    p.append(cyl(0, 14.05, -30.05, 6.05, 5.05, 'steel'))
    p.append(cyl(-2.05, 16.55, -40.05, 1.82, 20.05, 'steel', axis='Y'))
    p.append(cyl( 2.05, 16.55, -40.05, 1.82, 20.05, 'steel', axis='Y'))
    for side in [-1, 1]:
        p.append(box(side*18.05, 10.05, -10.05, 6.05, 5.05, 12.05, 'charcoal'))
        p.append(cyl(side*18.05, 12.55, -17.05, 1.02, 12.05, 'steel', axis='Y'))
    p.append(box(0, 11.05, 25.05, 25.05, 5.05, 25.05, 'dk_olive'))
    p.append(cyl(-8.05, 6.05, 42.05, 3.05, 6.05, 'dk_grey'))
    p.append(cyl( 8.05, 6.05, 42.05, 3.05, 6.05, 'dk_grey'))
    return p


def build_mad_angler():
    """マッドアングラー潜水艦"""
    p = []
    p.append(cyl(0, 8.05, 0, 10.05, 120.05, 'teal', axis='Y'))
    p.append(sph(0, 8.05, -62.05, 10.05, 'teal'))
    p.append(sph(0, 8.05, 62.05, 11.05, 'teal'))
    p.append(box(0, 21.05, -10.05, 12.05, 18.05, 25.05, 'dk_grey'))
    p.append(box(0, 28.05, -22.55, 10.05, 4.05, 0.52, 'cyan', bw=0.02))
    p.append(cyl(0, 30.05, -12.05, 1.05, 15.05, 'steel', axis='Z'))
    p.append(box(-12.05, 8.05, -5.05, 30.05, 12.05, 2.05, 'dk_grey'))
    p.append(box( 12.05, 8.05, -5.05, 30.05, 12.05, 2.05, 'dk_grey'))
    for i in range(4):
        dy = -3.05 + i * 2.05
        p.append(cyl(-2.05, 8.05+dy, -72.05, 1.22, 2.05, 'dk_grey', axis='Y'))
        p.append(cyl( 2.05, 8.05+dy, -72.05, 1.22, 2.05, 'dk_grey', axis='Y'))
    p.append(cyl(0, 20.25, 5.05, 2.55, 3.05, 'steel'))
    p.append(cyl(0, 21.55, -3.05, 0.82, 15.05, 'steel', axis='Y'))
    p.append(cyl(-6.05, 8.05, 62.05, 5.05, 2.05, 'dk_grey'))
    p.append(cyl( 6.05, 8.05, 62.05, 5.05, 2.05, 'dk_grey'))
    p.append(box(0, 8.05, -30.05, 30.05, 1.02, 8.05, 'dk_grey'))
    p.append(box(0, 8.05, 40.05, 25.05, 1.02, 7.05, 'dk_grey'))
    p.append(box(0, 15.05, 55.05, 1.55, 15.05, 12.05, 'dk_grey'))
    p.append(sph(0, 8.05, -70.05, 6.05, 'cyan'))
    return p


def build_papua():
    """パプア級補給艦"""
    p = []
    p.append(cyl(0, 8.05, 0, 5.05, 200.05, 'dk_grey', axis='Y'))
    p.append(sph(0, 8.05, -108.05, 12.05, 'dk_grey'))
    p.append(box(0, 8.05, -90.05, 14.05, 10.05, 25.05, 'charcoal'))
    p.append(box(0, 13.05, -103.05, 10.05, 4.05, 0.52, 'cyan', bw=0.02))
    p.append(box(0, 8.05, 110.05, 20.05, 20.05, 30.05, 'dk_grey'))
    for dx in [-6.05, 0, 6.05]:
        for dy in [-6.05, 0, 6.05]:
            p.append(cyl(dx, 8.05+dy, 126.05, 2.55, 12.05, 'dk_grey'))
    for i, pos in enumerate([
        (-12.05, 14.05, -50.05), (12.05, 14.05, -50.05),
        (-12.05, 2.05, -50.05),  (12.05, 2.05, -50.05),
        (0, 20.05, -20.05),      (0, -4.05, -20.05),
        (-12.05, 14.05, 10.05),  (12.05, 14.05, 10.05),
        (-12.05, 2.05, 10.05),   (12.05, 2.05, 10.05),
        (0, 20.05, 40.05),       (0, -4.05, 40.05),
        (-12.05, 14.05, 70.05),  (12.05, 14.05, 70.05),
    ]):
        p.append(box(pos[0], pos[1], pos[2], 10.05, 10.05, 20.05, 'charcoal'))
    for i in range(4):
        a = i * 90 + 45
        fx = 15.05 * math.sin(math.radians(a)); fy = 15.05 * math.cos(math.radians(a))
        p.append(cyl(fx, 8.05+fy, -10.05, 4.05, 60.05, 'dk_grey'))
    for dz in [-60.05, 0, 60.05]:
        p.append(cyl(0, 8.05, dz, 6.05, 3.05, 'steel'))
    return p


def build_columbus():
    """コロンブス級輸送艦"""
    p = []
    p.append(box(0, 8.05, 0, 40.05, 18.05, 160.05, 'white'))
    p.append(sph(0, 8.05, -125.05, 14.05, 'white'))
    p.append(box(0, 8.05, 80.05, 45.05, 16.05, 25.05, 'white'))
    p.append(box(0, 21.05, -20.05, 14.05, 22.05, 22.05, 'white'))
    p.append(box(0, 32.05, -31.05, 12.05, 4.05, 0.52, 'cyan', bw=0.02))
    p.append(box(0, 3.55, 10.05, 36.05, 10.05, 100.05, 'lt_grey'))
    for side in [-1, 1]:
        for dz in [-30.05, 10.05, 50.05]:
            p.append(box(side*21.05, 6.05, dz, 2.05, 8.05, 18.05, 'white'))
    p.append(box(0, 8.05, 95.05, 45.05, 16.05, 30.05, 'white'))
    for dx in [-12.05, -4.05, 4.05, 12.05]:
        p.append(cyl(dx, 6.05, 107.05, 5.05, 12.05, 'dk_grey'))
    for dz in [-40.05, 0, 40.05]:
        p.append(box(0, 19.05, dz, 0.82, 8.05, 0.82, 'steel'))
        p.append(box(0, 24.05, dz, 16.05, 0.82, 0.82, 'steel'))
    for pos in [(0, 18.05, -60.05), (0, 18.05, 40.05)]:
        p.append(cyl(pos[0], pos[1], pos[2], 3.55, 3.05, 'steel'))
        p.append(cyl(pos[0], pos[1]+1.55, pos[2]-6.05, 0.92, 10.05, 'steel', axis='Y'))
    return p


# ── Terrain ────────────────────────────────────────────────────

def build_jaburo():
    """ジャブロー"""
    import numpy as np
    rng = np.random.default_rng(42)
    p = []
    p.append(box(0, 10.05, 0, 500.05, 20.05, 500.05, 'dk_green'))
    for cx, cz, r in [(-100, -80, 80), (80, 60, 60), (-50, 100, 100),
                      (120, -120, 70), (0, -150, 90)]:
        p.append(sph(cx, 40.05, cz, r, 'green'))
    for tx, tz in [(-180,-180),(-140,100),(160,80),(140,-160),(-160,180),
                   (200,200),(-200,50),(50,200),(-100,200),(0,-200),(180,-50),(-80,-200)]:
        h = float(rng.uniform(25, 45))
        r = float(rng.uniform(2, 4))
        p.append(cyl(tx, h/2, tz, r, h, 'dk_green'))
        p.append(sph(tx, h+8.05, tz, float(rng.uniform(12, 20)), 'green'))
    p.append(box(0, 50.05, -250.05, 80.05, 40.05, 10.05, 'dk_grey'))
    p.append(box(0, 50.05, -254.55, 60.05, 30.05, 2.05, 'charcoal'))
    p.append(box(0, 22.05, 0, 200.05, 60.05, 300.05, 'dk_grey'))
    p.append(box(0, -3.55, 0, 180.05, 5.05, 280.05, 'charcoal'))
    for dx in [-60.05, -20.05, 20.05, 60.05]:
        p.append(box(dx, 13.55, -130.05, 25.05, 35.05, 8.05, 'charcoal'))
    for dx in [-10.05, 10.05]:
        p.append(box(dx, 3.55, 0, 4.05, 80.05, 4.05, 'steel'))
    for pos in [(-150, 22.05, -150), (150, 22.05, 150),
                (-150, 22.05, 150),  (150, 22.05, -150)]:
        p.append(cyl(pos[0], pos[1], pos[2], 5.05, 8.05, 'steel'))
        p.append(cyl(pos[0], pos[1], pos[2], 1.22, 15.05, 'steel', axis='Z'))
    return p


def build_a_baoa_qu():
    """ア・バオア・クー"""
    import numpy as np
    rng = np.random.default_rng(7)
    p = []
    p.append(sph(0, 0, 0, 120.05, 'charcoal'))
    for _ in range(20):
        x = float(rng.uniform(-100, 100))
        y = float(rng.uniform(-100, 100))
        z = float(rng.uniform(-100, 100))
        r = float(rng.uniform(15, 40))
        p.append(sph(x, y, z, r, 'dk_grey'))
    for gx, gy, gz in [(120,0,0),(-120,0,0),(0,120,0),(0,-120,0),(0,0,120),(0,0,-120),
                       (85,85,0),(-85,85,0),(85,-85,0),(-85,-85,0),(0,85,85),(0,-85,85),
                       (0,85,-85),(0,-85,-85),(85,0,85),(-85,0,85),(85,0,-85),(-85,0,-85)]:
        p.append(cyl(gx, gy, gz, 8.05, 6.05, 'dk_grey'))
        p.append(cyl(gx, gy, gz, 2.55, 25.05, 'steel'))
    p.append(box(0, -80.05, 0, 80.05, 40.05, 60.05, 'charcoal'))
    p.append(box(0, 0, -80.05, 60.05, 35.05, 80.05, 'charcoal'))
    for i in range(8):
        a = i * 45
        tx = 110.05 * math.sin(math.radians(a)); tz = 110.05 * math.cos(math.radians(a))
        p.append(cyl(tx, 0, tz, 6.05, 30.05, 'dk_grey', axis='Z'))
    p.append(sph(0, 130.05, 0, 20.05, 'charcoal'))
    return p


def build_solomon():
    """ソロモン"""
    p = []
    p.append(sph(0, 0, 0, 100.05, 'charcoal'))
    p.append(box(0, 0, 0, 150.05, 80.05, 150.05, 'charcoal'))
    for side in [1, -1]:
        p.append(sph(side*60.05, 0, 0, 70.05, 'dk_grey'))
        p.append(sph(0, side*60.05, 0, 70.05, 'dk_grey'))
        p.append(sph(0, 0, side*60.05, 70.05, 'dk_grey'))
    for i in range(12):
        a = i * 30
        gx = 110.05 * math.sin(math.radians(a)); gz = 110.05 * math.cos(math.radians(a))
        p.append(cyl(gx, 0, gz, 10.05, 8.05, 'steel'))
        p.append(cyl(gx, 0, gz, 3.05, 30.05, 'steel'))
    for i in range(6):
        a = i * 60
        gx = 70.05 * math.sin(math.radians(a)); gz = 70.05 * math.cos(math.radians(a))
        p.append(cyl(gx, 105.05, gz, 8.05, 7.05, 'steel'))
        p.append(cyl(gx, 105.05, gz, 2.55, 25.05, 'steel'))
    for a in [0, 90, 180, 270]:
        hx = 90.05 * math.sin(math.radians(a)); hz = 90.05 * math.cos(math.radians(a))
        p.append(box(hx, -20.05, hz, 50.05, 25.05, 40.05, 'charcoal'))
    p.append(sph(0, 110.05, 0, 25.05, 'charcoal'))
    for i in range(4):
        a = i * 90 + 45
        px = 105.05 * math.sin(math.radians(a)); pz = 105.05 * math.cos(math.radians(a))
        p.append(cyl(px, -30.05, pz, 12.05, 10.05, 'steel'))
    return p


def build_luna_ii():
    """ルナツー"""
    import numpy as np
    rng = np.random.default_rng(21)
    p = []
    p.append(sph(0, 0, 0, 80.05, 'grey'))
    p.append(sph(60.05, 0, 0, 50.05, 'grey'))
    p.append(sph(-60.05, 20.05, 0, 50.05, 'grey'))
    p.append(sph(0, 0, 60.05, 40.05, 'grey'))
    p.append(sph(0, -50.05, 0, 35.05, 'grey'))
    for _ in range(25):
        x = float(rng.uniform(-80, 80)); z = float(rng.uniform(-80, 80))
        r = float(rng.uniform(5, 20)); h = float(rng.uniform(4, 15))
        p.append(box(x, 60.05+h/2, z, r, h, r, 'dk_grey'))
    p.append(sph(0, 80.05, 0, 18.05, 'white'))
    for i in range(4):
        a = i * 90
        rx = 65.05 * math.sin(math.radians(a)); rz = 65.05 * math.cos(math.radians(a))
        p.append(cyl(rx, 55.05, rz, 3.05, 20.05, 'steel', axis='Z'))
        p.append(sph(rx, 75.05, rz, 8.05, 'steel'))
    for i in range(8):
        a = i * 45
        gx = 85.05 * math.sin(math.radians(a)); gz = 85.05 * math.cos(math.radians(a))
        p.append(cyl(gx, 30.05, gz, 5.05, 5.05, 'steel'))
        p.append(cyl(gx, 30.05, gz, 1.55, 20.05, 'steel', axis='Z'))
    for i in range(4):
        a = i * 90
        px = 75.05 * math.sin(math.radians(a)); pz = 75.05 * math.cos(math.radians(a))
        p.append(cyl(px, -20.05, pz, 12.05, 8.05, 'steel'))
    p.append(box(0, -30.05, 0, 120.05, 40.05, 150.05, 'charcoal'))
    return p


def build_side3():
    """サイド3 / ズム・シティ"""
    p = []
    r, l = 30.05, 320.05
    p.append(cyl(0, 0, 0, r, l, 'lt_grey', axis='Y', segs=32))
    p.append(sph(0, 0, -l/2, r, 'lt_grey'))
    p.append(sph(0, 0,  l/2, r, 'lt_grey'))
    for i in range(6):
        a = i * 60
        px = (r + 15.05) * math.sin(math.radians(a)); py = (r + 15.05) * math.cos(math.radians(a))
        p.append(box(px, py, 0, 25.05, 2.05, 200.05, 'steel'))
    for i in range(6):
        a = i * 60 + 30
        mx = (r + 20.05) * math.sin(math.radians(a)); my = (r + 20.05) * math.cos(math.radians(a))
        p.append(box(mx, my, 0, 20.05, 0.55, 200.05, 'white'))
    p.append(cyl(0, 0, -l/2-15.05, 5.05, 30.05, 'steel', axis='Y'))
    p.append(cyl(0, 0,  l/2+15.05, 5.05, 30.05, 'steel', axis='Y'))
    # second colony
    p.append(cyl(r*2+30.05, 0, 30.05, r, l, 'dk_grey', axis='Y', segs=32))
    # third colony
    p.append(cyl(-(r*2+30.05), 0, -30.05, r, l, 'dk_grey', axis='Y', segs=32))
    # defensive stations
    for i in range(6):
        a = i * 60
        dx = (r+50.05) * math.sin(math.radians(a)); dy = (r+50.05) * math.cos(math.radians(a))
        p.append(sph(dx, dy, 0, 8.05, 'charcoal'))
        p.append(cyl(dx, dy, 0, 2.05, 20.05, 'steel', axis='Y'))
    return p


def build_granada():
    """グラナダ月面基地"""
    import numpy as np
    rng = np.random.default_rng(55)
    p = []
    p.append(box(0, 0, 0, 600.05, 8.05, 600.05, 'dk_grey'))
    for i in range(20):
        a = i * 18
        cx = 280.05 * math.sin(math.radians(a)); cz = 280.05 * math.cos(math.radians(a))
        h = float(rng.uniform(15, 35))
        p.append(sph(cx, h, cz, float(rng.uniform(20, 40)), 'charcoal'))
    p.append(sph(0, 50.05, 0, 60.05, 'dk_grey'))
    p.append(box(0, 8.05, 0, 100.05, 8.05, 100.05, 'charcoal'))
    p.append(box(0, 70.05, -59.55, 80.05, 5.05, 0.55, 'cyan', bw=0.03))
    p.append(box(-80.05, 12.05, 100.05, 200.05, 20.05, 8.05, 'charcoal'))
    p.append(box(-80.05, 12.05, -100.05, 200.05, 20.05, 8.05, 'charcoal'))
    p.append(box(-180.05, 12.05, 0, 8.05, 20.05, 200.05, 'charcoal'))
    p.append(cyl(-80.05, 20.05, 0, 15.05, 100.05, 'steel', axis='Y'))
    for i in range(8):
        a = i * 45
        gx = 200.05 * math.sin(math.radians(a)); gz = 200.05 * math.cos(math.radians(a))
        p.append(sph(gx, 12.05, gz, 12.05, 'charcoal'))
        p.append(cyl(gx, 12.05, gz, 3.05, 20.05, 'steel', axis='Z'))
    for i in range(6):
        a = i * 60 + 30
        rx = 150.05 * math.sin(math.radians(a)); rz = 150.05 * math.cos(math.radians(a))
        p.append(cyl(rx, 8.05, rz, 2.05, 25.05, 'steel', axis='Z'))
        p.append(sph(rx, 35.05, rz, 8.05, 'steel'))
    for dx in [-100.05, -50.05, 0, 50.05, 100.05]:
        p.append(box(dx, 20.05, -250.05, 40.05, 25.05, 10.05, 'dk_grey'))
    p.append(box(100.05, 10.05, 0, 5.05, 3.05, 200.05, 'charcoal'))
    p.append(box(115.05, 10.05, 0, 5.05, 3.05, 200.05, 'charcoal'))
    return p


def build_odessa():
    """オデッサ鉱山基地"""
    import numpy as np
    rng = np.random.default_rng(33)
    p = []
    p.append(box(0, 7.05, 0, 800.05, 15.05, 800.05, 'dk_green'))
    for i in range(12):
        a = i * 30
        mx = 300.05 * math.sin(math.radians(a)); mz = 300.05 * math.cos(math.radians(a))
        h = float(rng.uniform(80, 180))
        p.append(sph(mx, h*0.5, mz, float(rng.uniform(60, 100)), 'brown'))
    for i in range(4):
        dx = -120.05 + i * 80.05
        p.append(cyl(dx, -5.05, -50.05, 40.05, 30.05, 'sand', segs=24))
    p.append(box(0, 22.05, 50.05, 120.05, 30.05, 80.05, 'charcoal'))
    for dx in [-40.05, 0, 40.05]:
        p.append(cyl(dx, 40.05, 80.05, 8.05, 50.05, 'dk_grey'))
    p.append(box(-60.05, 25.05, 0, 8.05, 5.05, 200.05, 'steel'))
    p.append(box( 60.05, 25.05, 0, 8.05, 5.05, 200.05, 'steel'))
    p.append(box(-150.05, 27.05, -100.05, 50.05, 40.05, 60.05, 'charcoal'))
    for dx in range(6):
        p.append(box(-150.05 + dx*60.05, 15.55, 150.05, 18.05, 2.05, 18.05, 'dk_grey'))
        p.append(cyl(-150.05 + dx*60.05, 16.55, 150.05, 2.05, 1.55, 'steel'))
    for dx in [-240.05 + i*50.05 for i in range(10)]:
        p.append(box(dx, 15.55, -200.05, 30.05, 3.05, 5.05, 'charcoal'))
        p.append(cyl(dx, 16.05, -200.05, 4.05, 5.05, 'steel'))
    p.append(box(-10.05, 15.55, 0, 4.05, 1.55, 500.05, 'steel'))
    p.append(box( 10.05, 15.55, 0, 4.05, 1.55, 500.05, 'steel'))
    p.append(box(200.05, 15.55, 0, 25.05, 1.05, 400.05, 'cyan'))
    return p


def build_texas_colony():
    """テキサスコロニー"""
    p = []
    r, l = 25.05, 250.05
    p.append(cyl(0, 0, 0, r, l, 'dk_grey', axis='Y', segs=48))
    p.append(sph(0, 0, -l/2, r, 'charcoal'))
    p.append(cyl(0, 0, l/2, r, 3.05, 'charcoal', axis='Y', segs=48))
    # damage rings
    p.append(cyl(0, 0, 30.05, r-2.05, 1.05, 'dk_grey', axis='Y', segs=48))
    p.append(cyl(0, 0, -30.05, r-2.05, 1.05, 'dk_grey', axis='Y', segs=48))
    # desert floor
    p.append(box(0, -r+4.05, 0, 45.05, 5.05, 200.05, 'sand'))
    # rock outcroppings
    for pos in [(-15, -r+12.05, -80), (10, -r+10.05, -40),
                (-5, -r+14.05, 30), (18, -r+8.05, 80)]:
        p.append(sph(pos[0], pos[1], pos[2], 8.05, 'dark_sand'))
    # ruins
    for dx, dz in [(-10, -60), (8, -20), (-15, 40), (12, 70)]:
        p.append(box(dx, -r+7.05, dz, 8.05, 6.05, 8.05, 'charcoal'))
    # mirrors (some damaged/tilted)
    for i in range(6):
        a = i * 60
        mx = (r+12.05) * math.sin(math.radians(a)); my = (r+12.05) * math.cos(math.radians(a))
        p.append(box(mx, my, 0, 18.05, 0.52, 150.05, 'steel'))
    # solar panels
    for i in range(6):
        a = i * 60 + 30
        px = (r+18.05) * math.sin(math.radians(a)); py = (r+18.05) * math.cos(math.radians(a))
        p.append(box(px, py, 0, 20.05, 1.55, 120.05, 'dk_grey'))
    p.append(cyl(0, 0, -l/2-10.05, 4.05, 20.05, 'steel', axis='Y'))
    return p


# keep 'dark_sand' alias
from blender_utils import C as _C
_C['dark_sand'] = (0.50, 0.42, 0.28, 1)
