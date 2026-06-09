"""
Generate all 3D models from Mobile Suit Gundam (1979).
Output: OBJ files organized by category.
"""
import os
import sys
import time
import traceback

sys.path.insert(0, os.path.dirname(__file__))

from shapes import save

OUTPUT_ROOT = os.path.join(os.path.dirname(__file__), "output")

CATEGORIES = {
    "federation_ms":      "地球連邦軍 MS・支援機",
    "zeon_ms":            "ジオン公国軍 MS",
    "mobile_armors":      "ジオン モビルアーマー",
    "zeon_support":       "ジオン 支援機・車両",
    "ships_federation":   "連邦軍 艦艇",
    "ships_zeon":         "ジオン軍 艦艇",
    "terrain":            "地形・施設・拠点",
}


def load_builders():
    from models_federation   import build_rx78, build_rx77, build_rx75, build_rgm79, build_rb79
    from models_zeon_ms      import (
        build_ms05, build_ms06f, build_ms06s, build_ms06j, build_ms06r,
        build_ms07b, build_ms09, build_ms09r,
        build_ms14a, build_ms14s, build_ms15,
        build_msm03, build_msm04, build_msm07, build_msm07s, build_msm10,
    )
    from models_mobile_armors import (
        build_ma04x, build_ma05, build_ma08,
        build_man08, build_mam07, build_max03,
    )
    from models_ships import (
        build_white_base, build_magellan, build_salamis,
        build_musai, build_chibe, build_gaw, build_zanzibar, build_dolos,
    )
    from models_terrain import (
        build_jaburo, build_a_baoa_qu, build_solomon,
        build_luna_ii, build_side3,
    )
    from models_missing import (
        # 追加 MS
        build_msn02, build_ms06v, build_msm08,
        # 連邦支援機
        build_core_fighter, build_g_armor, build_medea,
        # ジオン支援機
        build_komusai, build_dopp, build_samson,
        # 追加艦艇
        build_gwazine, build_big_tray, build_gallop,
        build_mad_angler, build_papua, build_columbus,
        # 追加地形
        build_granada, build_odessa, build_texas_colony,
    )

    return {
        # ── 地球連邦軍 MS・支援機 ──────────────────────────────────────
        "federation_ms": [
            ("RX-78-2_ガンダム",          build_rx78),
            ("RX-77-2_ガンキャノン",      build_rx77),
            ("RX-75-4_ガンタンク",        build_rx75),
            ("RGM-79_ジム",               build_rgm79),
            ("RB-79_ボール",              build_rb79),
            ("FF-X7_コアファイター",       build_core_fighter),
            ("Gアーマー",                 build_g_armor),
            ("メデア輸送機",              build_medea),
        ],
        # ── ジオン公国軍 MS ────────────────────────────────────────────
        "zeon_ms": [
            ("MS-05B_ザクI",                   build_ms05),
            ("MS-06F_ザクII",                  build_ms06f),
            ("MS-06S_ザクII_シャア専用",       build_ms06s),
            ("MS-06J_ザクII_陸戦型",           build_ms06j),
            ("MS-06R_ザクII_高機動型",         build_ms06r),
            ("MS-06V_ザクタンク",              build_ms06v),
            ("MS-07B_グフ",                    build_ms07b),
            ("MS-09_ドム",                     build_ms09),
            ("MS-09R_リック・ドム",            build_ms09r),
            ("MS-14A_ゲルググ",                build_ms14a),
            ("MS-14S_ゲルググ_シャア専用",     build_ms14s),
            ("MS-15_ギャン",                   build_ms15),
            ("MSM-03_ゴッグ",                  build_msm03),
            ("MSM-04_アッガイ",                build_msm04),
            ("MSM-07_ズゴック",                build_msm07),
            ("MSM-07S_ズゴック_シャア専用",    build_msm07s),
            ("MSM-08_ゾゴック",                build_msm08),
            ("MSM-10_ゾック",                  build_msm10),
            ("MSN-02_ジオング",                build_msn02),
        ],
        # ── ジオン モビルアーマー ──────────────────────────────────────
        "mobile_armors": [
            ("MA-04X_ザクレロ",  build_ma04x),
            ("MA-05_ビグロ",     build_ma05),
            ("MA-08_ビグ・ザム", build_ma08),
            ("MAN-08_エルメス",  build_man08),
            ("MAM-07_グラブロ",  build_mam07),
            ("MAX-03_アッザム",  build_max03),
        ],
        # ── ジオン 支援機・車両 ────────────────────────────────────────
        "zeon_support": [
            ("コムサイ",         build_komusai),
            ("ドップ戦闘機",     build_dopp),
            ("サムソン輸送車",   build_samson),
        ],
        # ── 連邦軍 艦艇 ─────────────────────────────────────────────────
        "ships_federation": [
            ("ホワイトベース",           build_white_base),
            ("マゼラン級戦艦",           build_magellan),
            ("サラミス級巡洋艦",         build_salamis),
            ("コロンブス級輸送艦",       build_columbus),
            ("ビッグトレー陸上巡洋艦",   build_big_tray),
        ],
        # ── ジオン軍 艦艇 ───────────────────────────────────────────────
        "ships_zeon": [
            ("ムサイ級軽巡洋艦",         build_musai),
            ("チベ級重巡洋艦",           build_chibe),
            ("グワジン級大型戦艦",       build_gwazine),
            ("ガウ攻撃空母",             build_gaw),
            ("ザンジバル級機動巡洋艦",   build_zanzibar),
            ("ドロス級大型機動母艦",     build_dolos),
            ("ガロップ陸上巡洋艦",       build_gallop),
            ("マッドアングラー潜水艦",   build_mad_angler),
            ("パプア級補給艦",           build_papua),
        ],
        # ── 地形・施設 ──────────────────────────────────────────────────
        "terrain": [
            ("ジャブロー",               build_jaburo),
            ("ア・バオア・クー",         build_a_baoa_qu),
            ("ソロモン_コンペイトウ",    build_solomon),
            ("ルナツー",                 build_luna_ii),
            ("サイド3_ズム・シティ",     build_side3),
            ("グラナダ_月面基地",        build_granada),
            ("オデッサ鉱山基地",         build_odessa),
            ("テキサスコロニー",         build_texas_colony),
        ],
    }


def main():
    builders = load_builders()
    total = sum(len(v) for v in builders.values())
    done = 0
    errors = []

    print(f"\n{'='*60}")
    print("  機動戦士ガンダム 3Dモデル生成")
    print(f"  合計 {total} モデル")
    print(f"{'='*60}\n")

    for category, items in builders.items():
        cat_label = CATEGORIES.get(category, category)
        out_dir = os.path.join(OUTPUT_ROOT, category)
        os.makedirs(out_dir, exist_ok=True)

        print(f"\n── {cat_label} ({len(items)} モデル) ──")
        for name, build_fn in items:
            out_path = os.path.join(out_dir, f"{name}.obj")
            print(f"  [{done+1}/{total}] {name} ...", end=" ", flush=True)
            t0 = time.time()
            try:
                mesh = build_fn()
                save(mesh, out_path)
                elapsed = time.time() - t0
                verts = len(mesh.vertices)
                faces = len(mesh.faces)
                print(f"✓  ({verts}頂点, {faces}面, {elapsed:.1f}s)")
            except Exception as e:
                elapsed = time.time() - t0
                print(f"✗  エラー: {e} ({elapsed:.1f}s)")
                errors.append((name, traceback.format_exc()))
            done += 1

    print(f"\n{'='*60}")
    print(f"  完了: {done - len(errors)}/{total} 成功")
    if errors:
        print(f"  失敗: {len(errors)} モデル")
        for name, tb in errors:
            print(f"\n  [{name}]\n{tb}")
    print(f"  出力先: {OUTPUT_ROOT}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
