"""
機動戦士ガンダム Blender モデル一括生成スクリプト
実行方法:
  "C:/Program Files/Blender Foundation/Blender 5.1/blender.exe" --background --python blender_generate.py
"""
import bpy, sys, os, time, traceback

# ── パス設定 ────────────────────────────────────────────────────
DIR = r"C:\work\３Dmodel"
sys.path.insert(0, DIR)

OUTPUT = os.path.join(DIR, "output_blender")

# ── インポート ──────────────────────────────────────────────────
from blender_utils import export_ms

from blender_models import (
    build_rx78, build_rx77, build_rx75, build_rgm79, build_rb79,
    build_ms05, build_ms06f, build_ms06s, build_ms06j, build_ms06r,
    build_ms07b, build_ms09, build_ms09r,
    build_ms14a, build_ms14s, build_ms15,
    build_msm03, build_msm04, build_msm07, build_msm07s, build_msm08, build_msm10,
    build_msn02, build_ms06v,
)

from blender_models2 import (
    build_ma04x, build_ma05, build_ma08,
    build_man08, build_mam07, build_max03,
    build_core_fighter, build_g_armor, build_medea,
    build_komusai, build_dopp, build_samson,
    build_white_base, build_magellan, build_salamis, build_columbus, build_big_tray,
    build_musai, build_chibe, build_gaw, build_zanzibar, build_dolos,
    build_gwazine, build_gallop, build_mad_angler, build_papua,
    build_jaburo, build_a_baoa_qu, build_solomon, build_luna_ii, build_side3,
    build_granada, build_odessa, build_texas_colony,
)

# ── モデル定義 ──────────────────────────────────────────────────
MODELS = {
    "federation_ms": [
        ("RX-78-2_ガンダム",        build_rx78),
        ("RX-77-2_ガンキャノン",    build_rx77),
        ("RX-75-4_ガンタンク",      build_rx75),
        ("RGM-79_ジム",             build_rgm79),
        ("RB-79_ボール",            build_rb79),
        ("FF-X7_コアファイター",     build_core_fighter),
        ("Gアーマー",               build_g_armor),
        ("メデア輸送機",            build_medea),
    ],
    "zeon_ms": [
        ("MS-05B_ザクI",                build_ms05),
        ("MS-06F_ザクII",               build_ms06f),
        ("MS-06S_ザクII_シャア専用",    build_ms06s),
        ("MS-06J_ザクII_陸戦型",        build_ms06j),
        ("MS-06R_ザクII_高機動型",      build_ms06r),
        ("MS-06V_ザクタンク",           build_ms06v),
        ("MS-07B_グフ",                 build_ms07b),
        ("MS-09_ドム",                  build_ms09),
        ("MS-09R_リック・ドム",         build_ms09r),
        ("MS-14A_ゲルググ",             build_ms14a),
        ("MS-14S_ゲルググ_シャア専用",  build_ms14s),
        ("MS-15_ギャン",                build_ms15),
        ("MSM-03_ゴッグ",               build_msm03),
        ("MSM-04_アッガイ",             build_msm04),
        ("MSM-07_ズゴック",             build_msm07),
        ("MSM-07S_ズゴック_シャア専用", build_msm07s),
        ("MSM-08_ゾゴック",             build_msm08),
        ("MSM-10_ゾック",               build_msm10),
        ("MSN-02_ジオング",             build_msn02),
    ],
    "mobile_armors": [
        ("MA-04X_ザクレロ",  build_ma04x),
        ("MA-05_ビグロ",     build_ma05),
        ("MA-08_ビグ・ザム", build_ma08),
        ("MAN-08_エルメス",  build_man08),
        ("MAM-07_グラブロ",  build_mam07),
        ("MAX-03_アッザム",  build_max03),
    ],
    "zeon_support": [
        ("コムサイ",        build_komusai),
        ("ドップ戦闘機",    build_dopp),
        ("サムソン輸送車",  build_samson),
    ],
    "ships_federation": [
        ("ホワイトベース",         build_white_base),
        ("マゼラン級戦艦",         build_magellan),
        ("サラミス級巡洋艦",       build_salamis),
        ("コロンブス級輸送艦",     build_columbus),
        ("ビッグトレー陸上巡洋艦", build_big_tray),
    ],
    "ships_zeon": [
        ("ムサイ級軽巡洋艦",       build_musai),
        ("チベ級重巡洋艦",         build_chibe),
        ("グワジン級大型戦艦",     build_gwazine),
        ("ガウ攻撃空母",           build_gaw),
        ("ザンジバル級機動巡洋艦", build_zanzibar),
        ("ドロス級大型機動母艦",   build_dolos),
        ("ガロップ陸上巡洋艦",     build_gallop),
        ("マッドアングラー潜水艦", build_mad_angler),
        ("パプア級補給艦",         build_papua),
    ],
    "terrain": [
        ("ジャブロー",           build_jaburo),
        ("ア・バオア・クー",     build_a_baoa_qu),
        ("ソロモン_コンペイトウ", build_solomon),
        ("ルナツー",             build_luna_ii),
        ("サイド3_ズム・シティ", build_side3),
        ("グラナダ_月面基地",    build_granada),
        ("オデッサ鉱山基地",     build_odessa),
        ("テキサスコロニー",     build_texas_colony),
    ],
}

CATEGORY_LABELS = {
    "federation_ms":   "地球連邦軍 MS・支援機",
    "zeon_ms":         "ジオン公国軍 MS",
    "mobile_armors":   "ジオン モビルアーマー",
    "zeon_support":    "ジオン 支援機・車両",
    "ships_federation": "連邦軍 艦艇",
    "ships_zeon":      "ジオン軍 艦艇",
    "terrain":         "地形・施設・拠点",
}


def clear_scene():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    for block in list(bpy.data.meshes):
        bpy.data.meshes.remove(block)


def main():
    total  = sum(len(v) for v in MODELS.values())
    done   = 0
    errors = []

    print(f"\n{'='*60}")
    print("  機動戦士ガンダム Blender 3Dモデル生成")
    print(f"  合計 {total} モデル")
    print(f"{'='*60}\n")

    for category, items in MODELS.items():
        label   = CATEGORY_LABELS.get(category, category)
        out_dir = os.path.join(OUTPUT, category)
        os.makedirs(out_dir, exist_ok=True)

        print(f"\n── {label} ({len(items)} モデル) ──")

        for name, build_fn in items:
            done += 1
            print(f"  [{done}/{total}] {name} ...", end=" ", flush=True)
            t0 = time.time()
            try:
                clear_scene()
                parts = build_fn()
                export_ms(parts, name, out_dir)
                elapsed = time.time() - t0
                print(f"({elapsed:.1f}s)")
            except Exception as e:
                elapsed = time.time() - t0
                print(f"✗  {e}  ({elapsed:.1f}s)")
                errors.append((name, traceback.format_exc()))

    print(f"\n{'='*60}")
    print(f"  完了: {done - len(errors)}/{total} 成功")
    if errors:
        print(f"  失敗: {len(errors)} モデル")
        for name, tb in errors:
            print(f"\n  [{name}]\n{tb}")
    print(f"  出力先: {OUTPUT}")
    print(f"{'='*60}\n")


main()
