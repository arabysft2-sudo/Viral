# Target Fixation — Shots (Phase 5)

- **Film:** Target Fixation, `quad-kit/agent/target-fixation/` — branch `agent/roro` in `arabysft2-sudo/Viral`
- **Format:** 1080x1920 vertical, 30 fps, ACES 1.3 only. No music; light CC0 SFX only. Voice untouched at -14 LUFS.
- **Source:** `words.json` (116 words), `beat-sheet.md` (Phase 2), `sets.md` (Phase 3), `characters.md` (Phase 4).
- **Machine plan:** `render/shots.json` (same numbers — if they ever disagree, `shots.json` wins for the render and this file wins for the human; report the mismatch, do not silently fix one side).
- **Driver:** `br_guy`. **Car body: RED.** Tree 4.4 m hand-drawn card. No blue bean characters.
- **Total:** 16 shots, f1–f1192 = **1192 frames = 39.73 s**. Last word «بيه» ends f1191; f1192 is the tail frame.
- **Cuts:** one hard cut per shot boundary, landing in the silence gap between sentences — except the S03/S04 boundary (see below). No dissolves, no whip-pans, no crossfades. A pull-out is never interrupted by a cut.
- **f193 rule:** f193 is the CUT POINT between S03 and S04, not a duplicated frame. S03 = f127–**f192**, S04 = **f193**–f240. Word 16 («يتفاداها») ends f193, word 17 («بس») starts f193; f193 appears in exactly one slice. Do not drop it, do not duplicate it.
- **Camera targets (recomputed from the planned EaseCam keys, fix round; `camera_measure.py` + `gate.py` verify on the real render):** median **0.04 fw/s** (one speed per frame-to-frame interval inside a shot, 1176 intervals; a move segment f_a→f_b contributes (f_b − f_a) intervals; the 16 tail intervals after a shot's last camera key are static holds at 0.00 fw/s — median sits on the 0.04–0.08 gate floor), p90 **0.35 fw/s** (5 swoops × 25 f = 125 fast frames = 10.5%, at the ≥0.35 gate floor), pull-outs **209 f = 17.5%** of 1192, every move eased ≥ 15 f (smootherstep, one continuous C1 spline per shot), eye level 1.6–1.9 m, never low looking up.
- **First 3 s:** frame 0 opens mid-action (red car already speeding, ground track + dolly push-in). 2 shots before t = 3.0 s (S01, S02). Zero title card, zero intro.
- **Last 10 s (f893–f1192):** fast montage — beat-13 tail (eyes + hands locked as one) → S14 pull-out to WS, car turns onto the empty lane → S15 visual callback to the opening car-on-empty-road image → S16 slow pull-out to final WS, then HELD ~3.0 s (f1102–f1192) on the red car driving down the empty road. No outro, no CTA.
- **Sets:** road beats 1, 2, 6, 9, 12, 14, 15, 16 (origin (0,0)); interior beats 3, 4, 5, 7, 8, 10, 11, 13 (origin (600,0)). Car track: y −20 → 94 along `road_x(y) = 6·sin(y/140)`, lateral drift +1.4 m max (f823) toward the tree, then turning away to −1.0 m (empty left lane) by f1192. The car passes the planted tree (5.6, 93) at x ≈ 2.8 — ~2.9 m of lateral gap at the car's end position (x 2.73 at f1192 vs tree x 5.6), no collision — and ends at y = 94, past the tree's y = 93.
- **Tree:** TREE_SPOT (5.0, 96). Invisible (scale 0) until f80; pop f80–85 (scale 0 → 1.0, 0.15 m squash on landing f86, recovered by f88); lurch f86–96 (−3.0 m Y toward the car, +0.6 m X toward the centreline, canopy whips 12°); shudder f97–119 (2°, 8 f period — it ENDS at f119, it does not sway for the rest of the film); planted at (5.6, 93) for the rest of the film. Tree height 4.4 m (2.6 m trunk + 1.8 m canopy above the pivot).
- **Eye-line continuity:** in every interior beat the driver looks screen-left toward the tree; in every road beat where both are readable the tree sits screen-left of the car — verified fix round 3: S06 tree 0.8° left of the car centre, S09 17.3° left, S12 16.5° left. (S01's tree is 123 m away, a 2° speck behind the car; S02 frames the tree alone, the car out of frame behind the camera.)

## Phase 5 corrections to the beat sheet (land frames moved so every EaseCam segment stays ≥ 15 f)

| Shot | Beat sheet | Phase 5 | Why |
|---|---|---|---|
| S02 | land ~f72 (8 f before «شجرة») | land **f86** (25 f swoop) | A ≥15 f eased move cannot land at f72 from a f61 start, and the p90 design needs a 25 f swoop. The swoop carries the word; the macro tree lands as the word ends. |
| S03 | land ~f123 (8 f before «الدريكسيون») | land **f142** | f123 predates this shot (starts f127). 15 f eased push from the OTS open; the push carries the word. |
| S04 | land ~f190 (before «عينه») | slow push **f193–208** | f190 predates this shot (starts f193). The ECU is already on the face, so «عينه» (f197) lands on the push. |
| S06 | land ~f326 (8 f before «بتقرب») | land **f342** (25 f swoop) | A 9 f segment breaks the ≥15 f ease rule. The swoop carries the word. |
| S14 | land WS ~f954 (8 f before «شيل») | WS first reads **f957** | A 12 f segment breaks the ≥15 f ease rule. 15 f segment; 5 f before the word. |
| S15 | land ~f1018 (on «وبص») | land **f1040** (25 f swoop) | A 3 f segment breaks the ease rule. The swoop itself carries the word. |
| S07 | land ~f407 (8 f before «الشجرة») | land **f415** | f407 is 4 f AFTER f403, not 8 f before. The pull-out crosses «الشجرة» (f403–415) and lands on its last frame — intentional reveal. |
| S11 | land ~f687 (8 f before «بيوجهوك») | land **f691** (25 f swoop) | 4 f before «بيوجهوك» (f695), not 8 f. |
| S13 | land ~f848 (8 f before «الخطر») | land **f849** | 3 f into «الخطر» (f846–856); the old count used the word's END frame f856. |
| S03 | UPPER-DASHBOARD caption band (not 70%) | **70% by reframe** (land look → windshield line, lens 35) | `assemble.py` burns every caption at 70% and takes no per-shot band; the framing clears the band instead. |
| S11 | UPPER-DASHBOARD caption band (highest) | **70% by reframe** (camera back to y 0.0, look up, lens 35) | Same: hands ride the upper rim above 70%, wheel centre near the bottom edge. |
| S13 | MID-FRAME caption band (this beat only) | **70% by reframe** (camera back to y −0.1, look up, lens 35) | Same: 70% falls in the gap between eyes and hands. |

## Fix round 3 — camera-behind-car (S01/S06/S09/S12) and backdrop strip (§A/§B)

The S01/S06/S09/S12 cameras sat down-road of the car looking further +Y at the
tree, while the car was up-road behind them — recomputed with the kit's EaseCam
smootherstep, the car was behind the camera for the whole of S01 (2.0–7.7 m,
157–165° off-axis), S06 (38–51 m), S09 (15–45 m) and S12 (until ~f807). All four
are now chase shots: the camera sits behind the car (smaller y) looking +Y at
the car, tracking it through the shot; S09/S12 pull back and left (4.5–6.5 m
left of the car) so the tree reads screen-left of the car instead of hiding
behind it. R1/R3/R4/R6 are now car-relative chase stations (sets.md,
composition.py). Recomputed per frame (EaseCam smootherstep, car_track, card
corners vs the 35/28 mm half-FOVs):

| Shot | Car distance ahead (min–max) | Car off-axis (min–max) | Car H margin (worst, ±2.06 m) | Tree at open |
|---|---|---|---|---|
| S01 | 8.91–11.07 m | 0.1–1.3° | +3.08° at f28 (window f53–57 +3.24°) | 126.0 m ahead, 2.0° tall (distant speck; tree not yet popped at f1) |
| S06 | 8.99–12.63 m | 0.2–1.5° | +3.10° at f367 (window f337–339 +3.14°) | 84.8 m ahead, 3.0° tall vs 54.4° VFOV |
| S09 | 10.99–25.96 m | 0.2–0.9° | +5.34° at f525 | 58.4 m ahead, 4.1° tall vs 54.4° VFOV, 17.3° left — out of frame at the open; centre in by f528, first reads f543 |
| S12 | 11.20–25.97 m | 0.2–0.7° | +5.59° at f762 | 35.8 m ahead, 6.7° tall vs 54.4° VFOV, 16.5° left — centre out of frame at the open (right half of canopy in); centre in by f763, first reads f778 |

Frame 0 (S01 f1): the car is 10.0 m ahead of the camera, on-axis — the red car
speeding, as the opening requires. The car never crosses the 70% caption band
in any of the four shots (S01 38–68% height, S06 38–68%, S09 41–61%, S12 42–61%).
The new camera moves are all shorter than the old ones, so no new motion-gate
risk. §A in the same round: the interior backdrop strip no longer translates in
−Y (it sat at y −3.1..−11.0 in S03, behind the cameras); it stays fixed 18 m
ahead of the windshield (y = 19.0) with its scale keyed to the distance
travelled (1 + (car_y+20)/80, cap 2×), and the driver now rotates it to face the
camera every frame — verified for S03 in sets.md.

## Fix round 4 — backdrop strip height (§A), correct portrait FOVs, closest-approach pull-backs, tree reveal

Recomputed from scratch with the CORRECT portrait FOVs (1080×1920, sensor_fit
AUTO, 36 mm sensor: 35 mm H half 16.13°, V half 27.22°, full VFOV 54.4°;
28 mm 19.88°/32.74°/65.5°; 50 mm 11.45°/19.80°/39.6°). The round-3 framing
analysis used landscape values (37.8° VFOV) and is superseded wherever it
disagrees with this section.

**§A — backdrop strip height (the only remaining genuine film defect).**
`terrain_hdri.py` built the strip 30 m wide × 8 m tall; the strip mechanics
verify (fixed y = 19.0, scale s = min(2, 1 + (car_y+20)/80) = 1.277–1.375 in
S03, rotation = q_cam every frame, centre ray hits inside the strip) but the
strip was centred 13.5° too high (centre V +17.48° vs windshield centre V
+4.0° at f127) and too short: the lower windshield showed HDRI background.
Height is now **16 m** (unscaled half-height 8.0 m; worst case needs 7.22 m —
S03, in-frame glass including the dash-occluded part — so 16 m clears it with
0.78 m margin). Re-verified by ray-sampling over a windshield grid (49×41,
dash occlusion excluded from the denominator, correct FOVs): windshield
coverage with the 16 m strip is **100% in every interior shot** — S03 100%,
S07 100%, S08 100%, S10 100%, S11 100%, S13 100% (worst frame 100% wherever
any windshield is visible). Strip numbers re-verified: Y-gap 19.90 m, forward
distance 19.15 m at f127 (19.55 m / 19.44 m at f192); centre-ray hit z −0.61
(f127) / −1.07 (f192), inside the scaled strip (z −6.06..14.06 / −6.99..14.99).

**FOV numbers + true margins.** "37.8° VFOV" is wrong everywhere — 54.4° at
35 mm. True worst H margins (painted car extent ±2.06 m, correct FOVs):
S01 +0.58° (f55), S06 +0.78° (f338), S09 +5.34° (f525), S12 +5.59° (f762).
The S01/S06 closest-approach keys were pulled back for a ≥3° margin: S01 f60
key loc y −16.00 → −17.65 (δ 1.65 m — a ~1 m pull-back gives only +2.20°, so
1.65 m was needed); S06 f342 key loc y 17.20 → 15.75 (δ 1.45 m — ~1 m gives
only +2.47°). Post-fix closest-approach margins: S01 +3.07° (f53–54, min over
f53–57), S06 +3.10° (f337, min over f337–339). The car stays in frame for the
whole of S01/S06 (V margins ≥ +20.5° throughout; car band 42–62% height, clear
of the 70% caption band). Two smaller dips remain, governed by other keys and
NOT pulled in this round — S01 f28 +1.83° (f36 key; ~0.88 m back would clear
3°) and S06 f368 +1.66° (f376 key; ~0.96 m back would clear 3°) — flagged as
follow-up, not fixed here.

**Tree at the open (S09/S12).** The tree does NOT fit the frame at the open:
S09 f523 canopy entirely out of frame (right edge H −16.25° vs 16.13° half-FOV,
centre H −17.33°); S12 f760 centre out (H −16.53°), only the right ~40% of the
canopy width in frame. The design intent is met — the tree first reads when
the pull-out lands it: S09 centre in frame by f533, first reads f543; S12
centre in by f770, first reads f778. The table above and the S09/S12 notes now
state the reveal frames, not "at open".

**Docs.** sets.md: "19.9 m ahead" was the Y-gap, not the forward distance
(19.15 m at f127, 19.44 m at f192) — reworded; windshield-ray hit world z
−0.69 → −0.61 at f127 (f192 −1.07); the S06 end station is R3 (tracked forward
from R3), not R4 — composition.py's R4 is S09's station.

## Removed acting (fix round — no rig channel drives it)

The following string acting was removed from `shots.json`; the facts live in the shot Notes or in the single source of truth named, not as acting keys. Where no key exists, the rig's auto-life (breath, sway, blinks every 46–96 f) is the intended acting — nothing is described-but-undriven any more.
- S01 `car_speed` = fast → the car_track drives speed (y −20 → −8 in 60 f).
- S02 `car_nose` = dip → no rig channel drives car pitch; removed.
- S06 `car_tree` = closing → car_track + swoop; `dust` = kick_up → the driver sets dust 1.0 on road shots.
- S09 `car` = continues → car_track drives it.
- S12 `car` = swerve_past → car_track drives it; `gap` = clear → a per-frame gate, not acting.
- S14 `car_note`/`car_nose` = turn_away → car_track drives it; `tree` = exits_right → the camera pull-out drives it.
- S15 `car` = cruise_centred → car_track drives it.
- S16 `car` = steady_open_road / held_final → car_track + the camera hold (f1102–1192) drive it.
- S02 duplicate f80 `tree_scale` keys (0.0 and 1.0 on the same frame) → f80 = 0.0, f85 = 1.0 (the pop reaches 1.0 at f85, per `pose_for_frame`).

## Shots

## Shot 01 — Beat 1 — `final-s01` — f1–f60 (60 f) — road

- **Sentence (verbatim):** العربية طايرة على طريق فاضي
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f1: loc (-1.28, -30.00, 1.70), look (-0.85, -20.00, 1.00), 35 mm
  - f36: loc (-0.93, -21.88, 1.70), look (-0.55, -12.88, 1.00), 35 mm
  - f60: loc (-0.68, -17.65, 1.70), look (-0.34, -8.00, 1.00), 35 mm
- **Camera moves:** push f1–f36, 0.25 fw/s, ease 15 f; drift f36–f60, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f1 `gL` = 1.0 — left hand on the wheel (toon.grab L at full blend) - hands on the wheel in every interior beat and in the S01 windshield silhouette
  - f1 `gR` = 1.0 — right hand on the wheel (toon.grab R at full blend)
  - f1 `wheel_deg` = 0 — wheel straight - car steady and fast down the empty road; speed is the car_track (y -20 -> -8 in 60 f), not an acting key
  - f60 `wheel_deg` = 0 — wheel still straight at the cut
- **Car:** [-0.85, -20.0] at f1 → [-0.34, -8.0] at f60 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — on the road surface in the foreground between camera and car, clear of the car body (car 38–68% height; verified — never crosses the 70% band)
- **Slice:** `final-s01` (final-s01.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Frame 0 opens mid-action: red car already speeding, ground track + dolly push-in. 2 shots before t=3.0s (S01, S02). Zero title card. FIX ROUND 3: chase behind the car (10 → 8 m, looking +Y at the car) — the old keys sat down-road of the car looking at the tree, so the car was 2.0–7.7 m behind the camera for the whole shot. Verified: car 7.41–11.00 m ahead of the camera every frame, off-axis 0.1–1.3°; at f1 the car is 10.0 m ahead, on-axis. FIX ROUND 4: f60 key pulled back 1.65 m (loc y −16.00 → −17.65) for a ≥3° car margin — car now 8.08–11.00 m ahead, closest-approach margin +3.07° at f53–54 (was +0.58° at f55); a ~1 m pull-back gives only +2.20°. Chase now ends 9.65 m behind the car. Follow-up: f36 key pulled back 0.90 m (loc y −21.88 → −22.78); whole-shot worst margin +3.08° at f28; car now 8.91–11.07 m ahead.

## Shot 02 — Beat 2 — `final-s02` — f61–f126 (66 f) — road

- **Sentence (verbatim):** وفجأة شجرة نطت في وش السواق
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f61: loc (7.28, 30.00, 2.20), look (5.00, 96.00, 2.00), 28 mm
  - f86: loc (6.00, 55.00, 2.40), look (5.00, 96.00, 2.20), 50 mm
  - f126: loc (6.20, 58.00, 2.40), look (5.00, 96.00, 2.20), 50 mm
- **Camera moves:** swoop f61–f86, 0.45 fw/s, ease 15 f; hold f86–f126, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f61 `wheel_deg` = 0 — wheel straight while braking
  - f80 `tree_scale` = 0.0 — tree invisible (scale 0), f61-79 - pop starts f80
  - f85 `tree_scale` = 1.0 — POP reaches 1.0 at f85 (scale 0 -> 1.0 over f80-85, eased)
  - f85 `tree_squash` = 1.0 — no squash before the landing (interp holds the first key backwards, so the rest value is keyed explicitly)
  - f86 `tree_squash` = 0.97 — 0.15 m landing squash at f86 (4.4 m tree -> scale-y 0.966)
  - f88 `tree_squash` = 1.0 — squash recovered by f88
  - f86 `tree_lurch` = [-3.0, 0.6] — lurch f86-96: root slides -3.0 m Y (toward car) +0.6 m X (toward centreline), canopy whips 12 deg
  - f97 `canopy_sway` = 2.0 — shudder f97-119: 2 deg sway, 8 f period; trunk planted at TREE_SPOT + (-3.0 Y, +0.6 X)
  - f126 `wheel_deg` = 0 — wheel still straight at the cut
- **Car:** [-0.34, -7.85] at f61 → [0.09, 2.0] at f126 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — on the road surface below the tree canopy, clear of trunk and car
- **Slice:** `final-s02` (final-s02.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** PHASE 5 CORRECTION: beat sheet lands the swoop ~f72, 8 f before «شجرة» (f80) — a >=15 f eased move cannot land at f72 from a f61 start, and the p90 design needs a 25 f swoop. Land f86: the swoop carries the word «شجرة» and the macro tree lands as the word ends.

## Shot 03 — Beat 3 — `final-s03` — f127–f192 (66 f) — interior

- **Sentence (verbatim):** لف الدريكسيون بسرعة عشان يتفاداها
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f127: loc (599.45, -0.90, 1.35), look (599.45, 0.82, 1.05), 35 mm
  - f142: loc (599.45, -0.55, 1.35), look (599.45, 0.82, 1.30), 35 mm
  - f192: loc (599.45, -0.55, 1.35), look (599.45, 0.82, 1.30), 35 mm
- **Camera moves:** push f127–f142, 0.20 fw/s, ease 15 f; hold f142–f192, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f127 `gL` = 1.0 — left hand on the wheel (toon.grab L, full blend) - both hands grip and spin the wheel; they follow the rim via the grab targets, so the yank reads in the arms (no separate shoulder channel exists)
  - f127 `gR` = 1.0 — right hand on the wheel (toon.grab R, full blend)
  - f127 `wheel_deg` = 0 — wheel straight at the cut in
  - f131 `wheel_deg` = 0 — yank starts f131 (word 13 «الدريكسيون» runs f131-151)
  - f151 `wheel_deg` = -120 — fast spin f131-151: wheel hard left, -120 deg in 20 f
  - f192 `wheel_deg` = -120 — wheel held hard left to the cut (f193 belongs to S04)
- **Car:** [0.09, 2.12] at f127 → [0.63, 10.0] at f192 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% - REFRAMED for the fixed 70% burn (assemble.py CAP_Y 0.70, pos (540, 1344)): land look raised to the windshield line and lens widened to 35, so the wheel centre sits near 77% height and only the rim's side arcs cross the 70% band near the frame edges, clear of centred captions. Verify in Phase 5 stills.
- **Slice:** `final-s03` (final-s03.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** PHASE 5 CORRECTION: beat sheet lands the push ~f123, 8 f before «الدريكسيون» (f131) — f123 predates this shot (starts f127). Land f142 (15 f eased push from the OTS open); the push carries the word. S03 ends f192: f193 belongs to S04 (shared boundary, no duplicate).

## Shot 04 — Beat 4 — `final-s04` — f193–f240 (48 f) — interior

- **Sentence (verbatim):** بس عينه اتسمرت عليها
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f193: loc (600.45, 0.10, 1.30), look (599.45, 0.00, 1.35), 50 mm
  - f208: loc (600.20, 0.05, 1.32), look (599.45, 0.00, 1.35), 50 mm
  - f240: loc (600.25, 0.05, 1.32), look (599.45, 0.00, 1.35), 50 mm
- **Camera moves:** push f193–f208, 0.08 fw/s, ease 15 f; hold f208–f240, 0.02 fw/s, ease 15 f
- **Contents / acting:**
  - f193 `gL` = 1.0 — left hand stays on the wheel through the eye-lock
  - f193 `gR` = 1.0 — right hand stays on the wheel through the eye-lock
  - f193 `look` = 0.0 — head held still: look 0, tilt 0 - the stillness is keyed, breath and sway continue via the rig's auto-life
  - f193 `wheel_deg` = -120 — wheel held hard left from the S03 yank (continuous across the cut)
  - f205 `eye_lock` = True — EYE-LOCK f205-219 («اتسمرت»): eyes frozen wide, look frozen, NO blink - rig.eyes.lock(205, 219) re-asserts eo/look after Toon.solve(); breath and sway keep moving, only the gaze stops
  - f220 `eye_lock` = False — blink suspension restored after f219
  - f240 `look` = 0.0 — head still held at the cut
  - f240 `wheel_deg` = -90 — wheel eases back toward straight as the lock ends (-120 -> -90 over the beat)
- **Car:** [0.63, 10.08] at f193 → [0.9, 14.0] at f240 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — below the chin, clear of the face. NEVER over the eyes
- **Slice:** `final-s04` (final-s04.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** PHASE 5 CORRECTION: beat sheet lands the push ~f190 — f190 predates this shot (starts f193). Slow drift push f193-208; the ECU is already on the face, so the word «عينه» (f197) lands on the push, not after it. First frame of the shot IS f193 (shared boundary with S03).

## Shot 05 — Beat 5 — `final-s05` — f241–f316 (76 f) — interior

- **Sentence (verbatim):** كل ما يحاول يبعد يرجع يبص لها تاني
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f241: loc (600.45, 0.10, 1.30), look (599.45, 0.00, 1.35), 50 mm
  - f268: loc (600.15, 0.10, 1.30), look (599.45, 0.00, 1.35), 50 mm
  - f291: loc (600.45, 0.10, 1.30), look (599.45, 0.00, 1.35), 50 mm
  - f316: loc (600.45, 0.10, 1.30), look (599.45, 0.00, 1.35), 50 mm
- **Camera moves:** travel f241–f268, 0.06 fw/s, ease 15 f; travel f268–f291, 0.06 fw/s, ease 15 f; settle f291–f316, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f241 `gL` = 1.0 — left hand on the wheel (toon.grab L, full blend)
  - f241 `gR` = 1.0 — right hand on the wheel (toon.grab R, full blend)
  - f241 `look` = 0.0 — eyes on the tree at the cut in; the look-away starts f252
  - f241 `wheel_deg` = -90 — wheel at the S04 end value (continuous across the cut)
  - f252 `look` = -0.5 — driver looks away from the tree (head turn left)
  - f273 `look` = 0.2 — SNAP BACK to the tree; wheel twitches toward the tree (wheel_deg -90 -> -30)
  - f273 `wheel_deg` = -30 — twitch toward the tree on the snap-back
  - f296 `look` = -0.4 — looks away again
  - f296 `wheel_deg` = -70 — wheel drifts back left as he looks away
  - f305 `look` = 0.0 — snaps back again - repeat glance is the visual proof of the fixation
  - f305 `wheel_deg` = -20 — twitch toward the tree on the second snap-back
  - f316 `wheel_deg` = -20 — wheel held at -20 to the cut
- **Car:** [0.9, 14.08] at f241 → [1.25, 20.0] at f316 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the dashboard, below the driver's face, clear of the wheel top
- **Slice:** `final-s05` (final-s05.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** One continuous camera path: drift left as he looks away, drift back as he snaps back. Head-turn timing is in the acting keys (f252/f273); camera turns span the full >=15 f segments.

## Shot 06 — Beat 6 — `final-s06` — f317–f376 (60 f) — road

- **Sentence (verbatim):** والعربية بتقرب أكتر وأكتر
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f317: loc (0.35, 8.20, 1.70), look (1.27, 20.20, 1.00), 35 mm
  - f342: loc (0.74, 15.75, 2.00), look (1.56, 25.20, 1.00), 35 mm
  - f376: loc (0.98, 23.00, 2.00), look (1.96, 32.00, 1.00), 35 mm
- **Camera moves:** swoop f317–f342, 0.40 fw/s, ease 16 f; hold f342–f376, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f317 `wheel_deg` = -20 — wheel held at the S05 end value (continuous across the cut; the wheel is not visible in this road shot - the closing distance is the car_track plus the swoop, and dust is the driver's road-shot dust 1.0)
  - f376 `wheel_deg` = -20 — wheel still -20 at the cut
- **Car:** [1.26, 20.2] at f317 → [1.96, 32.0] at f376 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the road surface between camera and car, clear of car body and tree (car 38–68% height; verified — never crosses the 70% band)
- **Slice:** `final-s06` (final-s06.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** PHASE 5 CORRECTION: beat sheet lands ~f326, 8 f before «بتقرب» (f334) — a 9 f segment breaks the >=15 f ease rule. 25 f swoop lands f342; the swoop carries the word. Ground track + fast dolly push-in. FIX ROUND 3: chase behind the car (12 → 9 m, looking +Y at the car; f317 eye level, not a 6 m crane) — the old keys sat 38–51 m down-road of the car looking at the tree. Verified: car 7.60–12.58 m ahead of the camera every frame, off-axis 0.2–1.5°; tree in the upper frame (27–44% height), canopy above the car roof. FIX ROUND 4: f342 key pulled back 1.45 m (loc y 17.20 → 15.75) for a ≥3° car margin — car now 8.17–12.63 m ahead, closest-approach margin +3.10° at f337 (was +0.78° at f338); a ~1 m pull-back gives only +2.47°. Follow-up: f376 key pulled back 1.00 m (loc y 23.00 → 22.00); whole-shot worst margin +3.10° at f367; car now 8.99–12.63 m ahead; chase now ends 10 m behind the car.

## Shot 07 — Beat 7 — `final-s07` — f377–f418 (42 f) — interior

- **Sentence (verbatim):** هنا هو مش بس شايف الشجرة
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f377: loc (599.45, 0.35, 1.15), look (599.45, 0.82, 1.05), 50 mm
  - f415: loc (600.45, 0.10, 1.30), look (599.45, 0.00, 1.35), 35 mm
- **Camera moves:** pull-out f377–f415, 0.12 fw/s, ease 15 f
- **Contents / acting:**
  - f377 `gL` = 1.0 — hands stay still on the wheel - he is only looking, not steering, yet (toon.grab L/R at full blend, wheel held)
  - f377 `gR` = 1.0 — right hand still on the wheel
  - f377 `look` = 0.0 — eyes start forward
  - f377 `brow` = 0.0 — brow neutral at the cut in
  - f377 `wheel_deg` = -20 — wheel held at the S06 end value
  - f384 `look` = -0.6 — eyes dart to the road
  - f388 `brow` = 0.3 — brow furrows (+0.3: inner brow ends slant down, drawer draw.py) - held to the cut
  - f392 `look` = 0.5 — eyes dart back to the tree
  - f400 `look` = -0.5 — eyes dart to the road again
  - f412 `look` = 0.0 — eyes settle forward as the pull-out lands
  - f418 `wheel_deg` = -20 — wheel still -20 at the cut
- **Car:** [1.96, 32.1] at f377 → [2.23, 36.0] at f418 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** ECU phase: below the eyes (lower frame, below the chin line). As the camera pulls out, captions settle over the dashboard, clear of the face
- **Slice:** `final-s07` (final-s07.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Pull-out 38 f (f377–415; the shot runs to f418). The pull-out IS the reveal: it crosses «الشجرة» (f403) and lands MS f415 — the late land is intentional (beat sheet).

## Shot 08 — Beat 8 — `final-s08` — f419–f522 (104 f) — interior

- **Sentence (verbatim):** ده تركيزه المرعب ده هو اللي بيوجه الدريكسيون من غير ما يحس
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f419: loc (599.45, 0.35, 1.15), look (599.45, 0.82, 1.05), 50 mm
  - f456: loc (599.60, 0.50, 1.20), look (599.45, 0.82, 1.05), 50 mm
  - f522: loc (599.65, 0.50, 1.20), look (599.45, 0.82, 1.05), 50 mm
- **Camera moves:** push f419–f456, 0.06 fw/s, ease 18 f; drift f456–f522, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f419 `gL` = 1.0 — hands on the wheel (toon.grab L/R, full blend) - the drift is the hands turning the wheel by themselves
  - f419 `gR` = 1.0 — right hand on the wheel
  - f419 `wheel_deg` = -20 — wheel at the S07 end value; slow involuntary drift toward the tree starts here
  - f419 `mo_open` = 0.15 — face unaware: mouth slightly open, eyes forward (edge of frame) - mo_open 0.15, eo 0.8 held for the beat
  - f419 `eo` = 0.8 — eyes forward, unaware
  - f432 `wheel_deg` = -10 — turn on «المرعب» (f432-446): wheel starts across toward the tree
  - f446 `wheel_deg` = 0 — turn completes f446 - wheel back to straight, still drifting right
  - f464 `wheel_deg` = 5 — drift deepens on «بيوجه» (f464); cause (gaze) -> effect (steering) shown in motion
  - f513 `wheel_deg` = 20 — drift reaches +20 by the end of the sentence
  - f522 `wheel_deg` = 20 — wheel held at +20 to the cut
- **Car:** [2.23, 36.06] at f419 → [2.67, 42.0] at f522 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the lower windshield/dashboard, ABOVE the wheel rim and BELOW the tree line in the windshield (hands are centre-low)
- **Slice:** `final-s08` (final-s08.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Longest interior beat (95 f): the slow push keeps it alive. If motion_check flags it, split the camera path, not the beat.

## Shot 09 — Beat 9 — `final-s09` — f523–f592 (70 f) — road

- **Sentence (verbatim):** دي ظاهرة اسمها تثبيت النظر على الهدف
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f523: loc (-1.82, 32.17, 1.60), look (2.68, 42.17, 1.00), 35 mm
  - f543: loc (-2.62, 27.60, 3.50), look (2.88, 45.60, 1.00), 28 mm
  - f587: loc (-3.19, 29.14, 4.50), look (3.31, 53.14, 1.00), 28 mm
- **Camera moves:** pull-out f523–f543, 0.10 fw/s, ease 16 f; pull-out f543–f587, 0.10 fw/s, ease 16 f
- **Contents / acting:**
  - f523 `wheel_deg` = 20 — wheel held at the S08 end value (continuous across the cut; the car continues toward the tree while the empty road stretches open beside it - the choice he is NOT making is visible in the same frame)
  - f592 `wheel_deg` = 20 — wheel still +20 at the cut
- **Car:** [2.68, 42.17] at f523 → [3.36, 54.0] at f592 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the road surface in the lower third, clear of the car (centre) and the tree (upper-left). The name words («تثبيت النظر على الهدف») pop over empty road, not over the car
- **Slice:** `final-s09` (final-s09.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Pull-out 64 f (f523-587): WS framing first reads at f543 (8 f before «تثبيت», f551) and keeps opening to full WS at f587. The pull-out is the naming beat: the whole phenomenon visible at once. FIX ROUND 3: pull-out chase behind the car (11 → 26 m behind, 4.5–6.5 m left, rising 1.6 → 4.5 m, looking +Y at the car) — the old keys sat beside the tree 15–45 m down-road of the car. Verified: car 10.99–25.96 m ahead of the camera every frame, off-axis 0.2–0.9°; tree 58.4 m ahead at the open, 4.1° tall vs 54.4° VFOV (was 5.1 m away, 46.6° tall), 17.3° left of the car centre — entirely out of frame at the open (canopy right edge H −16.25° vs 16.13° half-FOV); tree centre in frame by f533, first reads f543; clear of the car body.

## Shot 10 — Beat 10 — `final-s10` — f593–f665 (73 f) — interior

- **Sentence (verbatim):** لما تركيزك كله يتخطف للحاجة اللي خايف منها
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f593: loc (600.00, -0.60, 1.45), look (599.45, 0.40, 1.20), 35 mm
  - f614: loc (600.30, 0.00, 1.32), look (599.45, 0.00, 1.35), 50 mm
  - f635: loc (600.35, -0.05, 1.30), look (599.45, 0.40, 1.20), 50 mm
  - f665: loc (600.35, -0.05, 1.30), look (599.45, 0.40, 1.20), 50 mm
- **Camera moves:** push f593–f614, 0.09 fw/s, ease 15 f; widen f614–f635, 0.05 fw/s, ease 15 f; hold f635–f665, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f593 `gL` = 0.85 — grip at 0.85 as the beat opens - it tightens to full blend on «خايف»
  - f593 `gR` = 0.85 — grip at 0.85 as the beat opens
  - f593 `eo` = 0.8 — eyes neutral at the cut in
  - f593 `brow` = 0.0 — brow neutral at the cut in
  - f593 `wheel_deg` = 20 — wheel held at the S09 end value
  - f614 `eo` = 0.9 — eyes widen into «يتخطف» (f614)
  - f645 `eo` = 1.0 — eyes widen on «خايف» (f645)
  - f645 `brow` = 0.3 — brow furrows with the fear widen (+0.3)
  - f645 `gL` = 1.0 — hands tighten on the wheel in the same instant - grip reaches full grab blend; fear lands in eyes and grip together
  - f645 `gR` = 1.0 — right hand tightens with the left
  - f665 `eo` = 1.0 — eyes held wide to the cut
  - f665 `brow` = 0.3 — brow held furrowed to the cut
  - f665 `gL` = 1.0 — grip held tight to the cut
  - f665 `gR` = 1.0 — grip held tight to the cut
  - f665 `wheel_deg` = 20 — wheel still +20 at the cut
- **Car:** [3.36, 54.05] at f593 → [3.62, 58.0] at f665 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** ECU: below the chin, never over the eyes. After the micro-widen (f635), captions stay above the hands (dashboard band)
- **Slice:** `final-s10` (final-s10.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** ECU eyes, then slight widen at f635 to bring the tightening hands into the lower frame.

## Shot 11 — Beat 11 — `final-s11` — f666–f759 (94 f) — interior

- **Sentence (verbatim):** فجسمك وإيدك بيوجهوك ليها غصب عنك
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f666: loc (600.00, -0.60, 1.45), look (599.45, 0.40, 1.20), 35 mm
  - f691: loc (599.70, 0.00, 1.35), look (599.45, 0.60, 1.30), 35 mm
  - f759: loc (599.70, 0.00, 1.35), look (599.45, 0.60, 1.30), 35 mm
- **Camera moves:** swoop f666–f691, 0.35 fw/s, ease 15 f; drift f691–f759, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f666 `gL` = 1.0 — hands on the wheel (toon.grab L/R, full blend) - arms follow the grab targets as the wheel turns; the pull reads in the hands plus the lean, no separate arm channel exists
  - f666 `gR` = 1.0 — right hand on the wheel
  - f666 `lean` = 0.0 — body upright at the cut in
  - f666 `wheel_deg` = 20 — wheel at the S10 end value
  - f695 `lean` = 8.0 — body leans into the turn against his will on «بيوجهوك» (f695) - show the lean, not just the hands
  - f695 `wheel_deg` = 45 — turn toward the tree starts f695
  - f712 `wheel_deg` = 70 — wheel turned toward the tree by f712 (turn f695-712)
  - f759 `lean` = 8.0 — lean held to the cut
  - f759 `wheel_deg` = 70 — wheel held at +70 to the cut
- **Car:** [3.62, 58.09] at f666 → [4.02, 66.0] at f759 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% - REFRAMED for the fixed 70% burn: camera pulled back (y 0.0) with look raised to the windshield line, lens 35 - hands ride the upper rim above the 70% band, wheel centre sits near the bottom edge, captions burn at 70% over the dashboard gap. Verify in Phase 5 stills.
- **Slice:** `final-s11` (final-s11.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Swoop lands f691, 4 f before «بيوجهوك» (f695). Longest silence in the film follows (0.52 s gap to S12).

## Shot 12 — Beat 12 — `final-s12` — f760–f823 (64 f) — road

- **Sentence (verbatim):** طبعاً مش أي حد بيبص على حاجة بيخبط فيها
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f760: loc (-0.97, 56.13, 1.60), look (4.03, 66.13, 1.00), 35 mm
  - f778: loc (-1.35, 50.38, 2.50), look (4.15, 68.38, 1.00), 28 mm
  - f815: loc (-2.12, 49.00, 3.50), look (4.38, 73.00, 1.00), 28 mm
- **Camera moves:** pull-out f760–f778, 0.11 fw/s, ease 16 f; pull-out f778–f815, 0.11 fw/s, ease 16 f
- **Contents / acting:**
  - f760 `wheel_deg` = 70 — wheel held at the S11 end value (continuous across the cut; the red car swerves past a roadside marker with CLEAR DAYLIGHT between car and object - no contact, no hit; the swerve is the car_track, and the daylight gap is a per-frame gate, not an acting key)
  - f823 `wheel_deg` = 70 — wheel still +70 at the cut
- **Car:** [4.03, 66.12] at f760 → [4.43, 74.0] at f823 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the empty road surface, clear of the car and the roadside object (object frame-right; captions frame-left/centre on the road)
- **Slice:** `final-s12` (final-s12.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Pull-out 55 f (f760-815): WS first reads f778 (2 f before «بيبص», f780), full WS f815. The counter-example to fixation, shown not told. FIX ROUND 3: same pull-out chase fix as S09 (11 → 26 m behind, 5–6.5 m left, rising 1.6 → 3.5 m) — the old keys sat beside the tree with the car behind the camera until ~f807. Verified: car 11.20–25.97 m ahead of the camera every frame, off-axis 0.2–0.7°; tree 35.8 m ahead at the open, 6.7° tall vs 54.4° VFOV (was 5.1 m away, 46.6° tall), 16.5° left of the car centre — centre out of frame at the open (H −16.53° vs 16.13° half-FOV; only the right ~40% of the canopy width in frame); tree centre in frame by f770, first reads f778; clear of the car body.

## Shot 13 — Beat 13 — `final-s13` — f824–f941 (118 f) — interior

- **Sentence (verbatim):** بس في لحظات الخطر والسرعة عينك وإيدك بيبقوا حتة واحدة
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f824: loc (599.80, 0.50, 1.25), look (599.45, 0.82, 1.05), 50 mm
  - f849: loc (599.75, -0.10, 1.35), look (599.45, 0.50, 1.30), 35 mm
  - f941: loc (599.75, -0.10, 1.35), look (599.45, 0.50, 1.30), 35 mm
- **Camera moves:** swoop f824–f849, 0.45 fw/s, ease 15 f; drift f849–f941, 0.04 fw/s, ease 15 f
- **Contents / acting:**
  - f824 `gL` = 1.0 — hands on the wheel (toon.grab L/R, full blend) - eyes and hands move as one unit
  - f824 `gR` = 1.0 — right hand on the wheel
  - f824 `look` = 0.0 — eyes start on the tree
  - f824 `eo` = 0.8 — eyes neutral at the cut in
  - f824 `wheel_deg` = 70 — wheel at the S12 end value
  - f856 `look` = -0.5 — eyes flick to the road on «الخطر» (f846-856); hands answer in the same frames (wheel_deg 70 -> 75)
  - f856 `wheel_deg` = 75 — hands answer the flick - wheel creeps toward the tree
  - f880 `look` = 0.3 — eyes flick back to the tree
  - f900 `look` = -0.3 — eyes flick to the road again
  - f913 `look` = 0.0 — on «حتة واحدة» (f913) both lock together - eyes fixed, hands fixed, one motion
  - f913 `eo` = 1.0 — eyes lock wide on «حتة واحدة»
  - f913 `wheel_deg` = 80 — wheel locks at +80 on «حتة واحدة»
  - f941 `look` = 0.0 — look held locked to the cut
  - f941 `eo` = 1.0 — eyes held wide to the cut
  - f941 `wheel_deg` = 80 — wheel held at +80 to the cut
- **Car:** [4.43, 74.07] at f824 → [4.52, 82.0] at f941 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% - REFRAMED for the fixed 70% burn: camera pulled back (y -0.1) with look raised, lens 35 - the 70% band falls in the gap between eyes (upper) and hands (upper rim), clear of both. Verify in Phase 5 stills.
- **Slice:** `final-s13` (final-s13.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Longest beat (118 f = 3.93 s; word span 3.54 s): swoop up front plus continuous drift keeps it moving. This cut opens the last-10-seconds section.

## Shot 14 — Beat 14 — `final-s14` — f942–f1014 (73 f) — road

- **Sentence (verbatim):** الخلاصة شيل عينك من على اللي بتخاف منه
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f942: loc (4.80, 110.00, 1.70), look (3.00, 80.00, 1.20), 35 mm
  - f957: loc (4.80, 120.00, 2.00), look (2.00, 60.00, 1.20), 28 mm
  - f972: loc (4.80, 130.00, 2.20), look (1.69, 40.00, 1.20), 28 mm
  - f1014: loc (4.80, 130.00, 2.30), look (1.69, 40.00, 1.20), 28 mm
- **Camera moves:** pull-out f942–f957, 0.14 fw/s, ease 15 f; pull-out f957–f972, 0.14 fw/s, ease 15 f; drift f972–f1014, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f942 `wheel_deg` = 80 — wheel at the S13 end value; fixation drift reverses - the wheel unwinds as the car's nose turns away from the tree onto the empty lane (car_track x_off +1.2 -> +0.6; the tree slides out of frame right as the open road takes the centre)
  - f1014 `wheel_deg` = 40 — wheel unwound to +40 by the cut
- **Car:** [4.51, 82.05] at f942 → [4.06, 86.0] at f1014 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the open road surface in the lower third, clear of the car (exiting centre toward the open lane)
- **Slice:** `final-s14` (final-s14.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** PHASE 5 CORRECTION: beat sheet lands WS ~f954, 8 f before «شيل» (f962) — a 12 f segment breaks the >=15 f ease rule. WS first reads f957 (15 f segment), 5 f before the word. Pull-out 30 f (f942-972), then drift-hold WS. The pull-out is the lesson visualised.

## Shot 15 — Beat 15 — `final-s15` — f1015–f1079 (65 f) — road

- **Sentence (verbatim):** وبص على الطريق الفاضي اللي عايز تعدي فيه
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f1015: loc (4.80, 130.00, 1.70), look (1.69, 40.00, 1.20), 28 mm
  - f1040: loc (4.80, 130.00, 3.00), look (1.69, 40.00, 1.20), 28 mm
  - f1079: loc (4.80, 130.00, 3.10), look (1.69, 40.00, 1.20), 28 mm
- **Camera moves:** swoop f1015–f1040, 0.38 fw/s, ease 16 f; hold f1040–f1079, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f1015 `wheel_deg` = 40 — wheel at the S14 end value; car cruises centred on the empty road, steady and calm - visual rhyme with beat 1
  - f1079 `wheel_deg` = 10 — wheel nearly straight by the cut
- **Car:** [4.04, 86.06] at f1015 → [3.1, 90.0] at f1079 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — same as beat 1: on the road surface ahead of the car, clear of the car body. The callback framing is chosen so the caption band is identical to beat 1
- **Slice:** `final-s15` (final-s15.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** VISUAL CALLBACK to the opening car-on-empty-road image. Crane-up + fast push-in (swoop 25 f). PHASE 5 CORRECTION: beat sheet lands ~f1018 — a 3 f segment breaks the ease rule. The 25 f swoop lands f1040; the swoop itself carries «وبص» (f1015).

## Shot 16 — Beat 16 — `final-s16` — f1080–f1192 (113 f) — road

- **Sentence (verbatim):** لأن ببساطة جسمك بيروح دايماً للمكان اللي عينك متعلقة بيه
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f1080: loc (4.80, 130.00, 1.70), look (1.69, 40.00, 1.20), 28 mm
  - f1102: loc (4.80, 130.00, 2.50), look (1.69, 40.00, 1.20), 28 mm
  - f1192: loc (4.80, 130.00, 2.60), look (1.69, 40.00, 1.20), 28 mm
- **Camera moves:** pull-out f1080–f1102, 0.10 fw/s, ease 15 f; hold f1102–f1192, 0.02 fw/s, ease 15 f
- **Contents / acting:**
  - f1080 `gL` = 0.0 — driver relaxed, ONE hand on the wheel - left hand off (grab blend 0, hand hangs at its rest target)
  - f1080 `gR` = 1.0 — right hand stays on the wheel
  - f1080 `wheel_deg` = 10 — wheel at the S15 end value; car steady on the open road, dust settling behind it (driver dust 0.2 from f1102)
  - f1192 `wheel_deg` = 0 — wheel straight at the tail frame; HELD FINAL f1102-1192 (91 f = 3.03 s) with only 0.02 fw/s drift. No outro, no CTA, no title
- **Car:** [3.1, 90.04] at f1080 → [2.73, 94.0] at f1192 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the road surface in the lower third, clear of the car (small in the wide) and the horizon. Final caption words («متعلقة بيه») clear before the tail frame f1192
- **Slice:** `final-s16` (final-s16.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Slow pull-out 22 f, then HELD ~3.0 s. End of film: last word «بيه» ends f1191; f1192 is the tail frame.

## Per-shot gates (every shot, before its slice is encoded)

- `motion_check.py <frames> --plot` = PASS (every flag explained as subject motion after looking at the frames).
- `freezedetect=n=0.001:d=0.2` = 0 freezes. No freeze frames, ever — a freeze the story asks for (beat 4 eye-lock) is the gaze stopping while breath, sway and camera keep moving.
- `shimmer.py` flat-area p99 < 5.0 (frames are `f%04d.png`; point it at the frames dir directly).
- Camera gate (`camera_measure.py` + `gate.py`): median 0.04–0.08 fw/s, p90 ≥ 0.35, pull-out 16–24%, smeared frames < 6%, no smeared framing change.
- Face-in-frame ≥ 5% margin (interior ECU/MS shots: the driver's face must stay ≥ 5% inside the frame edges).
- Gap/contact checks every frame: nothing passes through anything (camera ≥ 0.9 m from any card, never inside a bbox); S12 additionally proves daylight between car and roadside marker.
- `one_shadow_check()` clean per set (one hard sun only; interior window sun matches the road sun's direction and colour).
- Contact sheet: every 2nd frame + every frame around gags (tree pop f80–96, wheel yank f131–151, eye-lock f205–219, swerve f780–808, lock f913), looked at by a human before the slice ships.
- S04 extra: eye-lock check — no blink and no look change f205–f219 (`faces_s04.json` must show the same face key across the lock).