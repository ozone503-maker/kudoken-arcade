# Maxwell Edison — front-facing frames STATUS

Fighter 20. 20/20 installed, QC-passed by eye. All files are 1280×1920 PNGs in
`sheets/maxwell-frames/<pose>.png`, figure ground line at y=1848 (Jeff convention),
solid green background, no text, no scenery.

## Per-pose results

| Pose | Result | Attempts | Notes |
|---|---|---|---|
| stance | PASS | 1 | |
| walk | PASS | 1 | |
| walk2 | PASS | 1 | |
| jab | PASS | 1 | Excellent — left fist huge in foreground, flat knuckle face at viewer |
| hook | PASS | 2 | 1st read as straight punch; retry with explicit bent-elbow wording passed |
| upper | PASS | 2 | 1st fist above head + foot cropped; retry passed. Nit: fist at temple height, slightly above ideal chin height |
| chamber | PASS | 1 | Green flag (see below) |
| kick | PASS | 1 | |
| rchamber | PASS | 1 | |
| rkick | PASS | 1 | Re-installed with width cap (see install note) |
| block | PASS | 2 | 1st read as guard/stance; retry with forearms-as-shield wording passed. Nit: beanie logo patch missing in this frame |
| dodge | PASS | 2 | 1st read as a punch (giant foreshortened fist); retry with lean + no-punch wording passed |
| hit | PASS | 1 | Re-installed with width cap |
| midfall | PASS | 2 | 1st both hands cropped at frame edges; retry with margin wording passed. Re-installed with width cap |
| down | PASS | 3 | 1st hair/feet at frame edges; 2nd far boot clipped at right edge; 3rd ("small in frame, middle 70% of width") passed. Installed with lying mode |
| getup | PASS | 1 | |
| jab_r | PASS | 1 | Right fist huge in foreground, flat knuckle face at viewer |
| hook_r | PASS | 3 | 1st + 2nd straight arm (same failure as hook's 1st). 3rd used passed hook.png as reference and asked for the mirror — bent arm landed. Nit: forearm crosses at chest height rather than head height |
| upper_r | PASS | 3 | 1st was a straight punch forward; 2nd fist above head; 3rd was a resume-edit of attempt 2 lowering the fist. Nit: fist at temple height, same as left upper |
| kick_r | PASS | 2 | 1st standing foot cropped at bottom edge; retry with margin wording passed |

No poses missing. No failures outstanding.

## Flags for the wiring step

- **Extrapolated outfit (flag):** references are head-and-shoulders only — no full-body
  photo of Maxwell exists. The lower half (dark black jeans, black belt, black boots)
  was invented and kept identical across all 20 frames. Jessie has not seen/confirmed it.
- **Chamber green flag:** chamber's source background is uniformly (1,241,21) — solid
  green but slightly muted vs the set's near-pure (0,250,1). Same class as the Jeff
  stance darker-green flag. Wiring should tolerate it or normalize.
- **Upper / upper_r fist height:** both uppers land with the fist at temple height,
  slightly above the ideal just-above-chin height. Reads as an uppercut; left as-is.
- **hook_r forearm height:** forearm crosses at chest height rather than head height.
  Reads as a hook; left as-is.
- **Block beanie:** the small brown logo patch on the beanie is missing in block.png
  only. Every other frame has it.
- **Wide poses are shorter:** rkick (1272), hit (1546), midfall (1483) installed
  shorter than the standing height (1766) because the width cap keeps the whole figure
  inside the 1280-wide canvas instead of cropping hands/feet. down is a lying frame,
  1150 wide, centered lower-middle (Gavin down convention).

## Install notes

- `install_frame.py` now has a MAX_W=1200 cap: scale = min(1766/fig_h, 1200/fig_w).
  Without it, wide sources (rkick, hit, midfall) got their hands/feet cropped by the
  portrait canvas on first install — all three were re-installed with the cap.
- `install_frame.py ... lying` mode added for down: scales by body length to 1150 wide,
  centers horizontally, figure center at y≈1220.
- Generation sources (media-generation-*.webp/png) kept in this folder alongside the
  installed PNGs.
- Nothing pushed to GitHub. No zips re-pushed. No other fighter's folder touched.
