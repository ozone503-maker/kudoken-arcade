#!/usr/bin/env python3
"""BROBOTSvsHUMANSvsALIENS v4 — asset packager.

Converts source art into the v4 manifest (external files, lazy-loaded by the game):

  fighter-v4-assets/
    fighters/{id}-hero.webp   select-screen hero art      (WebP q85)
    fighters/{id}-cut.webp    in-game idle cutout         (WebP q90, alpha)
    fighters/{id}-atk.webp    in-game attack cutout       (WebP q90, alpha)
    stages/{id}.webp          stage painting, 1280w       (WebP q80)
    logo/logo-final.png       locked title logo (copied)
    logo/logo-stacked.png     stacked logo (copied)

ids (fighters): ipo erv monkey shockbot nonna buff tank ozone ryan rich
                gavin jay jeff 4waze dia vidu gabe pilot mantis
ids (stages):   maunakea kilauea flashtown roosterisland spacefactory
                edennova rainbowfalls konapier makuu hilobay waikoloa

OVERRIDE RULE: if redraw-v5/ exists and holds corrected art for
tank / shockbot / erv / ryan / jeff / nonna, those files win over the
older sources for the same slots. Re-run this script any time to
refresh those slots after a correction pass lands.

Space Factory grade: its keeper painting predates the bright style law
and ships staged-but-ungraded per canon; we apply a mild saturation
x1.15 grade at packaging time so it sits with the bright pool.

Usage: python3 package_assets.py [--out DIR]
Default out: ~/workspace/brobots/fighter-v4-assets/
"""
import argparse
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parent  # ~/workspace/your_files/brobots-fighter

FIGHTER_IDS = ["ipo", "erv", "monkey", "shockbot", "nonna", "buff", "tank",
               "ozone", "ryan", "rich", "gavin", "jay", "jeff", "4waze",
               "dia", "vidu", "gabe", "pilot", "mantis"]
STAGE_IDS = ["maunakea", "kilauea", "flashtown", "roosterisland",
             "spacefactory", "edennova", "rainbowfalls", "konapier",
             "makuu", "hilobay", "waikoloa"]

# --- source resolution -------------------------------------------------------
# Each slot lists candidate paths in priority order; the first that exists
# wins. redraw-v5 candidates are listed first so corrected art overrides.

def v5(*names):
    return [ROOT / "redraw-v5" / n for n in names]

HERO_SRC = {
    "ipo":      [ROOT / "redraw-v4/ipo-hero.png"],
    "erv":      v5("erv-hero.png", "erv-hero-cutout.png", "erv-hero.webp") + [ROOT / "redraw-v1/erv-hero.webp"],
    "monkey":   [ROOT / "redraw-v1/monkey-hero.webp"],
    "shockbot": v5("shockbot-hero.png", "shockbot-hero-cutout.png", "shockbot-hero.webp") + [ROOT / "redraw-v1/shockbot-hero.webp"],
    "nonna":    v5("nonna-hero.png", "nonna-hero-cutout.png", "nonna-hero.webp") + [ROOT / "redraw-v1/nonna-hero.webp"],
    "buff":     [ROOT / "redraw-v1/buff-hero.webp"],
    "tank":     v5("tank-hero.png", "tank-hero-cutout.png", "tank-hero.webp") + [ROOT / "redraw-v1/tank-hero.webp"],
    "ozone":    [ROOT / "humans-art/ozone-hero.png"],
    "ryan":     v5("ryan-hero.png", "ryan-hero-cutout.png") + [ROOT / "humans-art/ryan-hero.png"],
    "rich":     [ROOT / "humans-art/rich-hero.png"],
    "gavin":    [ROOT / "humans-art/gavin-hero.png"],
    "jay":      [ROOT / "humans-art/jay-hero.png"],
    "jeff":     v5("jeff-hero.png", "jeff-hero-cutout.png") + [ROOT / "humans-art/jeff-hero.png"],
    "4waze":    [ROOT / "humans-art/4waze-hero.png"],
    "dia":      [ROOT / "humans-art/dia-hero.png"],
    "vidu":     [ROOT / "humans-art/vidu-hero.png"],
    "gabe":     [ROOT / "humans-art/gabe-hero.png"],
    "pilot":    [ROOT / "aliens-art/pilot-hero.png"],
    "mantis":   [ROOT / "aliens-art/mantis-hero.png"],
}
CUT_SRC = {
    "ipo":      [ROOT / "redraw-v4/ipo-hero-cutout.png"],
    "erv":      v5("erv-hero-cutout.png", "erv-cut.png") + [ROOT / "redraw-v1/erv-hero-cutout.png"],
    "monkey":   [ROOT / "redraw-v1/monkey-hero-cutout.png"],
    "shockbot": v5("shockbot-hero-cutout.png", "shockbot-cut.png") + [ROOT / "redraw-v1/shockbot-hero-cutout.png"],
    "nonna":    v5("nonna-hero-cutout.png", "nonna-cut.png") + [ROOT / "redraw-v1/nonna-hero-cutout.png"],
    "buff":     [ROOT / "redraw-v1/buff-hero-cutout.png"],
    "tank":     v5("tank-hero-cutout.png", "tank-cut.png") + [ROOT / "redraw-v1/tank-hero-cutout.png"],
    "ozone":    [ROOT / "humans-art/ozone-hero-cut.png"],
    "ryan":     v5("ryan-hero-cutout.png", "ryan-cut.png") + [ROOT / "humans-art/ryan-hero-cut.png"],
    "rich":     [ROOT / "humans-art/rich-hero-cut.png"],
    "gavin":    [ROOT / "humans-art/gavin-hero-cut.png"],
    "jay":      [ROOT / "humans-art/jay-hero-cut.png"],
    "jeff":     v5("jeff-hero-cutout.png", "jeff-cut.png") + [ROOT / "humans-art/jeff-hero-cut.png"],
    "4waze":    [ROOT / "humans-art/4waze-hero-cut.png"],
    "dia":      [ROOT / "humans-art/dia-hero-cut.png"],
    "vidu":     [ROOT / "humans-art/vidu-hero-cut.png"],
    "gabe":     [ROOT / "humans-art/gabe-hero-cut.png"],
    "pilot":    [ROOT / "aliens-art/pilot-hero-cutout.png"],
    "mantis":   [ROOT / "aliens-art/mantis-hero-cutout.png"],
}
ATK_SRC = {
    "ipo":      [ROOT / "redraw-v4/ipo-atk-cutout.png"],
    "erv":      v5("erv-atk-cutout.png", "erv-atk.png") + [ROOT / "redraw-v1/erv-atk-cutout.png"],
    "monkey":   [ROOT / "redraw-v1/monkey-atk-cutout.png"],
    "shockbot": v5("shockbot-atk-cutout.png", "shockbot-atk.png") + [ROOT / "redraw-v1/shockbot-atk-cutout.png"],
    "nonna":    v5("nonna-atk-cutout.png", "nonna-atk.png") + [ROOT / "redraw-v1/nonna-atk-cutout.png"],
    "buff":     [ROOT / "redraw-v1/buff-atk-cutout.png"],
    "tank":     v5("tank-atk-cutout.png", "tank-atk.png") + [ROOT / "redraw-v1/tank-atk-cutout.png"],
    "ozone":    [ROOT / "humans-art/ozone-atk-cut.png"],
    "ryan":     v5("ryan-atk-cutout.png", "ryan-atk.png") + [ROOT / "humans-art/ryan-atk-cut.png"],
    "rich":     [ROOT / "humans-art/rich-atk-cut.png"],
    "gavin":    [ROOT / "humans-art/gavin-atk-cut.png"],
    "jay":      [ROOT / "humans-art/jay-atk-cut.png"],
    "jeff":     v5("jeff-atk-cutout.png", "jeff-atk.png") + [ROOT / "humans-art/jeff-atk-cut.png"],
    "4waze":    [ROOT / "humans-art/4waze-atk-cut.png"],
    "dia":      [ROOT / "humans-art/dia-atk-cut.png"],
    "vidu":     [ROOT / "humans-art/vidu-atk-cut.png"],
    # gabe-atk.png on disk is already the promoted electric version; its
    # matching cutout is gabe-atk-elec-cut.png (fall back to gabe-atk-cut.png).
    "gabe":     [ROOT / "humans-art/gabe-atk-elec-cut.png", ROOT / "humans-art/gabe-atk-cut.png"],
    "pilot":    [ROOT / "aliens-art/pilot-atk-cutout.png"],
    "mantis":   [ROOT / "aliens-art/mantis-atk-cutout.png"],
}
STAGE_SRC = {
    "maunakea":      ROOT / "stages-art/stage-maunakea-2.jpg",
    "kilauea":       ROOT / "stages-art/stage-kilauea.jpg",
    "flashtown":     ROOT / "stages-art/stage-flashtown-3.jpg",
    "roosterisland": ROOT / "stages-art/stage-roosterisland-dusk-3.jpg",
    "spacefactory":  ROOT / "art/stage-tank.jpg",
    "edennova":      ROOT / "stages-art/stage-edennova-2.jpg",
    "rainbowfalls":  ROOT / "stages-art/stage-rainbowfalls.jpg",
    "konapier":      ROOT / "stages-art/stage-konapier.jpg",
    "makuu":         ROOT / "stages-art/stage-makuu.jpg",
    "hilobay":       ROOT / "stages-art/stage-hilobay.jpg",
    "waikoloa":      ROOT / "stages-art/stage-waikoloa.jpg",
}
DINNY_SRC = ROOT / "ui/dinny-booth.png"
LOGO_FINAL_SRC = ROOT / "logo-final/LOGO-FINAL-brobots-vs-humans-vs-aliens.png"
LOGO_STACKED_SRC = ROOT / "logo-final/logo-stacked-v1.png"


def first_existing(cands):
    for c in cands:
        if c.exists():
            return c
    return None


def save_cutout(src: Path, dst: Path):
    """Cutout PNG -> WebP q90 with alpha preserved (lossless-ish)."""
    im = Image.open(src)
    if im.mode not in ("RGBA", "LA"):
        im = im.convert("RGBA")
    # Cap very large hero-cut sources (some human cuts are full-res) at 900px tall.
    if im.height > 900:
        im = im.resize((round(im.width * 900 / im.height), 900), Image.LANCZOS)
    im.save(dst, "WEBP", quality=90, method=6)
    return dst.stat().st_size


def save_hero(src: Path, dst: Path):
    """Hero art -> WebP q85, capped at 800px tall for phone weight."""
    im = Image.open(src).convert("RGB")
    if im.height > 800:
        im = im.resize((round(im.width * 800 / im.height), 800), Image.LANCZOS)
    im.save(dst, "WEBP", quality=85, method=6)
    return dst.stat().st_size


def save_stage(src: Path, dst: Path, saturate: float = 1.0):
    im = Image.open(src).convert("RGB")
    if im.width != 1280:
        im = im.resize((1280, round(im.height * 1280 / im.width)), Image.LANCZOS)
    if saturate != 1.0:
        im = ImageEnhance.Color(im).enhance(saturate)
    im.save(dst, "WEBP", quality=80, method=6)
    return dst.stat().st_size


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(Path.home() / "workspace/brobots/fighter-v4-assets"))
    args = ap.parse_args()
    out = Path(args.out)
    (out / "fighters").mkdir(parents=True, exist_ok=True)
    (out / "stages").mkdir(parents=True, exist_ok=True)
    (out / "logo").mkdir(parents=True, exist_ok=True)

    v5_present = (ROOT / "redraw-v5").exists()
    print(f"redraw-v5 override folder: {'PRESENT — corrected art wins' if v5_present else 'absent — base sources used'}")
    missing, total = [], 0
    for fid in FIGHTER_IDS:
        for table, suffix, fn in ((HERO_SRC, "hero", save_hero), (CUT_SRC, "cut", save_cutout), (ATK_SRC, "atk", save_cutout)):
            src = first_existing(table[fid])
            dst = out / "fighters" / f"{fid}-{suffix}.webp"
            if src is None:
                missing.append(f"fighters/{fid}-{suffix} (no source)")
                continue
            n = fn(src, dst)
            total += n
            tag = " [v5 override]" if "redraw-v5" in str(src) else ""
            print(f"fighters/{fid}-{suffix}.webp  <- {src.relative_to(ROOT)}  ({n//1024} KB){tag}")
    for sid in STAGE_IDS:
        src = STAGE_SRC[sid]
        dst = out / "stages" / f"{sid}.webp"
        if not src.exists():
            missing.append(f"stages/{sid} (missing {src})")
            continue
        sat = 1.15 if sid == "spacefactory" else 1.0
        n = save_stage(src, dst, sat)
        total += n
        print(f"stages/{sid}.webp  <- {src.relative_to(ROOT)}  ({n//1024} KB){' [sat x1.15 grade]' if sat != 1.0 else ''}")
    # Dinny booth portrait -> ui/dinny.webp (q90, alpha)
    (out / "ui").mkdir(parents=True, exist_ok=True)
    if DINNY_SRC.exists():
        im = Image.open(DINNY_SRC)
        if im.mode != "RGBA":
            im = im.convert("RGBA")
        dst = out / "ui" / "dinny.webp"
        im.save(dst, "WEBP", quality=90, method=6)
        total += dst.stat().st_size
        print(f"ui/dinny.webp  <- {DINNY_SRC.relative_to(ROOT)}  ({dst.stat().st_size//1024} KB)")
    else:
        missing.append(f"ui/dinny.webp (missing {DINNY_SRC})")
    for src, name in ((LOGO_FINAL_SRC, "logo-final.png"), (LOGO_STACKED_SRC, "logo-stacked.png")):
        dst = out / "logo" / name
        if not src.exists():
            missing.append(f"logo/{name} (missing {src})")
            continue
        shutil.copyfile(src, dst)
        total += dst.stat().st_size
        print(f"logo/{name}  <- {src.relative_to(ROOT)}  ({dst.stat().st_size//1024} KB)")
    count = sum(1 for _ in out.rglob("*") if _.is_file())
    print(f"\nfiles: {count}  total staged size: {total/1024/1024:.2f} MB")
    if missing:
        print("MISSING SOURCES:")
        for m in missing:
            print("  -", m)
        sys.exit(1)
    print("OK — full manifest packaged.")


if __name__ == "__main__":
    main()
