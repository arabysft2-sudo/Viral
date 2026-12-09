# Target Fixation — Shots (Phase 5)

- **Film:** Target Fixation, `quad-kit/agent/target-fixation/` — branch `agent/roro` in `arabysft2-sudo/Viral`
- **Format:** 1080x1920 vertical, 30 fps, ACES 1.3 only. No music; light CC0 SFX only. Voice untouched at -14 LUFS.
- **Source:** `words.json` (116 words), `beat-sheet.md` (Phase 2), `sets.md` (Phase 3), `characters.md` (Phase 4).
- **Machine plan:** `render/shots.json` (same numbers — if they ever disagree, `shots.json` wins for the render and this file wins for the human; report the mismatch, do not silently fix one side).
- **Driver:** `br_guy`. **Car body: RED.** Tree ~4 m hand-drawn card. No blue bean characters.
- **Total:** 16 shots, f1–f1192 = **1192 frames = 39.73 s**. Last word «بيه» ends f1191; f1192 is the tail frame.
- **Cuts:** one hard cut per shot boundary, landing in the silence gap between sentences — except the S03/S04 boundary (see below). No dissolves, no whip-pans, no crossfades. A pull-out is never interrupted by a cut.
- **f193 rule:** f193 is the CUT POINT between S03 and S04, not a duplicated frame. S03 = f127–**f192**, S04 = **f193**–f240. Word 16 («يتفاداها») ends f193, word 17 («بس») starts f193; f193 appears in exactly one slice. Do not drop it, do not duplicate it.
- **Camera targets (design, from the planned EaseCam keys; `camera_measure.py` + `gate.py` verify on the real render):** median ~0.065 fw/s, p90 ≥ 0.35 fw/s (5 swoops × 25 f = 125 fast frames = 10.5%), pull-outs 214 f = 18.0%, every move eased ≥ 15 f (smootherstep, one continuous C1 spline per shot), eye level 1.6–1.9 m, never low looking up.
- **First 3 s:** frame 0 opens mid-action (red car already speeding, ground track + dolly push-in). 2 shots before t = 3.0 s (S01, S02). Zero title card, zero intro.
- **Last 10 s (f893–f1192):** fast montage — beat-13 tail (eyes + hands locked as one) → S14 pull-out to WS, car turns onto the empty lane → S15 visual callback to the opening car-on-empty-road image → S16 slow pull-out to final WS, then HELD ~3.0 s (f1102–f1192) on the red car driving down the empty road. No outro, no CTA.
- **Sets:** road beats 1, 2, 6, 9, 12, 14, 15, 16 (origin (0,0)); interior beats 3, 4, 5, 7, 8, 10, 11, 13 (origin (600,0)). Car track: y −20 → 94 along `road_x(y) = 6·sin(y/140)`, lateral drift +1.2 m toward the tree by f941, then turning away to −1.0 m (empty left lane) by f1192. The car ends 2 m short of the tree line (y = 96) — it never reaches the tree.
- **Tree:** TREE_SPOT (5.0, 96). Parked invisible (scale 0) until f80; pop f80–85 (scale 0 → 1.0, 0.15 m squash on landing f86); lurch f86–96 (−3.0 m Y toward the car, +0.6 m X toward the centreline, canopy whips 12°); shudder f97–119 (2°, 8 f period); planted at (5.6, 93) for the rest of the film.
- **Eye-line continuity:** in every interior beat the driver looks screen-left toward the tree; in every road beat the tree sits screen-left of the car.

## Phase 5 corrections to the beat sheet (land frames moved so every EaseCam segment stays ≥ 15 f)

| Shot | Beat sheet | Phase 5 | Why |
|---|---|---|---|
| S02 | land ~f72 (8 f before «شجرة») | land **f86** (25 f swoop) | A ≥15 f eased move cannot land at f72 from a f61 start, and the p90 design needs a 25 f swoop. The swoop carries the word; the macro tree lands as the word ends. |
| S03 | land ~f123 (8 f before «الدريكسيون») | land **f142** | f123 predates this shot (starts f127). 15 f eased push from the OTS open; the push carries the word. |
| S04 | land ~f190 (before «عينه») | slow push **f193–208** | f190 predates this shot (starts f193). The ECU is already on the face, so «عينه» (f197) lands on the push. |
| S06 | land ~f326 (8 f before «بتقرب») | land **f342** (25 f swoop) | A 9 f segment breaks the ≥15 f ease rule. The swoop carries the word. |
| S14 | land WS ~f954 (8 f before «شيل») | WS first reads **f957** | A 12 f segment breaks the ≥15 f ease rule. 15 f segment; 5 f before the word. |
| S15 | land ~f1018 (on «وبص») | land **f1040** (25 f swoop) | A 3 f segment breaks the ease rule. The swoop itself carries the word. |

## Shots

## Shot 01 — Beat 1 — `final-s01` — f1–f60 (60 f) — road

- **Sentence (verbatim):** العربية طايرة على طريق فاضي
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f1: loc (-0.77, -18.00, 1.70), look (0.00, 0.00, 1.20), 35 mm
  - f36: loc (0.90, -2.00, 1.70), look (0.30, 4.00, 1.20), 35 mm
  - f60: loc (1.10, 0.00, 1.70), look (0.50, 6.00, 1.20), 35 mm
- **Camera moves:** push f1–f36, 0.25 fw/s, ease 15 f; drift f36–f60, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f1 `car_speed` = fast — car steady and fast down the empty road, slight weave
  - f1 `driver` = hands_on_wheel — driver silhouette visible through windshield, hands on wheel
- **Car:** [-0.85, -20.0] at f1 → [-0.34, -8.0] at f60 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — on the road surface ahead of the car, clear of the car body
- **Slice:** `final-s01` (final-s01.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Frame 0 opens mid-action: red car already speeding, ground track + dolly push-in. 2 shots before t=3.0s (S01, S02). Zero title card.

## Shot 02 — Beat 2 — `final-s02` — f61–f126 (66 f) — road

- **Sentence (verbatim):** وفجأة شجرة نطت في وش السواق
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f61: loc (7.28, 30.00, 2.20), look (5.00, 96.00, 2.00), 28 mm
  - f86: loc (6.00, 55.00, 2.40), look (5.00, 96.00, 2.20), 50 mm
  - f126: loc (6.20, 58.00, 2.40), look (5.00, 96.00, 2.20), 50 mm
- **Camera moves:** swoop f61–f86, 0.45 fw/s, ease 15 f; hold f86–f126, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f80 `tree_scale` = 0.0 — tree parked below ground, invisible, f61-79
  - f80 `tree_scale` = 1.0 — POP f80-85: scale 0 -> 1.0 over 6 f, eased, 0.15 m squash on landing f86
  - f80 `car_nose` = dip — red car nose dips as it brakes
  - f86 `tree_lurch` = [-3.0, 0.6] — lurch f86-96: root slides -3.0 m Y (toward car) +0.6 m X (toward centreline), canopy whips 12 deg
  - f97 `canopy_sway` = 2.0 — shudder f97-119: 2 deg sway, 8 f period; trunk planted at TREE_SPOT + (-3.0 Y, +0.6 X)
- **Car:** [-0.34, -7.85] at f61 → [0.09, 2.0] at f126 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — on the road surface below the tree canopy, clear of trunk and car
- **Slice:** `final-s02` (final-s02.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** PHASE 5 CORRECTION: beat sheet lands the swoop ~f72, 8 f before «شجرة» (f80) — a >=15 f eased move cannot land at f72 from a f61 start, and the p90 design needs a 25 f swoop. Land f86: the swoop carries the word «شجرة» and the macro tree lands as the word ends.

## Shot 03 — Beat 3 — `final-s03` — f127–f192 (66 f) — interior

- **Sentence (verbatim):** لف الدريكسيون بسرعة عشان يتفاداها
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f127: loc (599.45, -0.90, 1.35), look (599.45, 0.82, 1.05), 35 mm
  - f142: loc (599.45, 0.35, 1.15), look (599.45, 0.82, 1.05), 50 mm
  - f192: loc (599.45, 0.35, 1.15), look (599.45, 0.82, 1.05), 50 mm
- **Camera moves:** push f127–f142, 0.20 fw/s, ease 15 f; hold f142–f192, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f131 `wheel_deg` = -120 — driver yanks the wheel hard left, fast readable single motion, f131-151
  - f131 `hands` = grip_spin — both hands grip and spin the wheel; shoulders twist with the yank
- **Car:** [0.09, 2.12] at f127 → [0.63, 10.0] at f192 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** UPPER-DASHBOARD band (not 70%): wheel is lower-centre, 70% would sit on the wheel rim — captions ride above the spokes, below the chin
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
  - f193 `head` = still — head stops turning; ECU face
  - f205 `eye_lock` = True — EYE-LOCK f205-219 («اتسمرت»): eyes frozen wide, look frozen, NO blink — rig.eyes.lock(205, 219) re-asserts eo/look after Toon.solve(); breath and sway keep moving, only the gaze stops
  - f220 `eye_lock` = False — blink suspension restored after f219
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
  - f252 `look` = -0.5 — driver looks away from the tree (head turn left)
  - f273 `look` = 0.2 — SNAP BACK to the tree; wheel twitches toward the tree
  - f296 `look` = -0.4 — looks away again
  - f305 `look` = 0.0 — snaps back again — repeat glance is the visual proof of the fixation
- **Car:** [0.9, 14.08] at f241 → [1.25, 20.0] at f316 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the dashboard, below the driver's face, clear of the wheel top
- **Slice:** `final-s05` (final-s05.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** One continuous camera path: drift left as he looks away, drift back as he snaps back. Head-turn timing is in the acting keys (f252/f273); camera turns span the full >=15 f segments.

## Shot 06 — Beat 6 — `final-s06` — f317–f376 (60 f) — road

- **Sentence (verbatim):** والعربية بتقرب أكتر وأكتر
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f317: loc (-2.51, 60.00, 6.00), look (4.00, 96.00, 1.50), 50 mm
  - f342: loc (2.00, 78.00, 2.00), look (4.50, 93.00, 1.50), 35 mm
  - f376: loc (2.20, 80.00, 2.00), look (4.50, 93.00, 1.50), 35 mm
- **Camera moves:** swoop f317–f342, 0.40 fw/s, ease 16 f; hold f342–f376, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f317 `car_tree` = closing — car grows in frame and the tree grows with it — the closing distance is the shot
  - f317 `dust` = kick_up — dust kicks up behind the car
- **Car:** [1.26, 20.2] at f317 → [1.96, 32.0] at f376 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the road surface between camera and car, clear of car body and tree
- **Slice:** `final-s06` (final-s06.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** PHASE 5 CORRECTION: beat sheet lands ~f326, 8 f before «بتقرب» (f334) — a 9 f segment breaks the >=15 f ease rule. 25 f swoop lands f342; the swoop carries the word. Ground track + fast dolly push-in.

## Shot 07 — Beat 7 — `final-s07` — f377–f418 (42 f) — interior

- **Sentence (verbatim):** هنا هو مش بس شايف الشجرة
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f377: loc (599.45, 0.35, 1.15), look (599.45, 0.82, 1.05), 50 mm
  - f415: loc (600.45, 0.10, 1.30), look (599.45, 0.00, 1.35), 35 mm
- **Camera moves:** pull-out f377–f415, 0.12 fw/s, ease 15 f
- **Contents / acting:**
  - f377 `eyes` = dart — eyes dart between tree and road
  - f388 `brow` = furrow — brow furrows; hands stay still on the wheel — he is only looking, not steering, yet
- **Car:** [1.96, 32.1] at f377 → [2.23, 36.0] at f418 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** ECU phase: below the eyes (lower frame, below the chin line). As the camera pulls out, captions settle over the dashboard, clear of the face
- **Slice:** `final-s07` (final-s07.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Pull-out 39 f (whole beat). The pull-out IS the reveal: it crosses «الشجرة» (f403) and lands MS f415 — the late land is intentional (beat sheet).

## Shot 08 — Beat 8 — `final-s08` — f419–f522 (104 f) — interior

- **Sentence (verbatim):** ده تركيزه المرعب ده هو اللي بيوجه الدريكسيون من غير ما يحس
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f419: loc (599.45, 0.35, 1.15), look (599.45, 0.82, 1.05), 50 mm
  - f456: loc (599.60, 0.50, 1.20), look (599.45, 0.82, 1.05), 50 mm
  - f522: loc (599.65, 0.50, 1.20), look (599.45, 0.82, 1.05), 50 mm
- **Camera moves:** push f419–f456, 0.06 fw/s, ease 18 f; drift f456–f522, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f419 `wheel_deg` = 40 — hands drift the wheel toward the tree BY THEMSELVES, slow continuous drift f419-513
  - f419 `face` = unaware — driver's face (edge of frame) stays unaware — eyes forward, mouth slightly open
  - f464 `wheel_deg` = 55 — drift deepens on «بيوجه» (f464); cause (gaze) -> effect (steering) shown in motion
- **Car:** [2.23, 36.06] at f419 → [2.67, 42.0] at f522 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the lower windshield/dashboard, ABOVE the wheel rim and BELOW the tree line in the windshield (hands are centre-low)
- **Slice:** `final-s08` (final-s08.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Longest interior beat (95 f): the slow push keeps it alive. If motion_check flags it, split the camera path, not the beat.

## Shot 09 — Beat 9 — `final-s09` — f523–f592 (70 f) — road

- **Sentence (verbatim):** دي ظاهرة اسمها تثبيت النظر على الهدف
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f523: loc (6.30, 88.00, 1.60), look (5.00, 96.00, 1.80), 35 mm
  - f543: loc (5.50, 70.00, 3.50), look (4.00, 96.00, 1.50), 28 mm
  - f587: loc (5.00, 70.00, 4.50), look (3.00, 96.00, 1.50), 28 mm
- **Camera moves:** pull-out f523–f543, 0.10 fw/s, ease 16 f; pull-out f543–f587, 0.10 fw/s, ease 16 f
- **Contents / acting:**
  - f523 `car` = continues — car continues toward the tree while the empty road stretches open beside it — the choice he is NOT making is visible in the same frame
- **Car:** [2.68, 42.17] at f523 → [3.36, 54.0] at f592 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the road surface in the lower third, clear of the car (centre) and the tree (upper-left). The name words («تثبيت النظر على الهدف») pop over empty road, not over the car
- **Slice:** `final-s09` (final-s09.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Pull-out 65 f (f523-587): WS framing first reads at f543 (8 f before «تثبيت», f551) and keeps opening to full WS at f587. The pull-out is the naming beat: the whole phenomenon visible at once.

## Shot 10 — Beat 10 — `final-s10` — f593–f665 (73 f) — interior

- **Sentence (verbatim):** لما تركيزك كله يتخطف للحاجة اللي خايف منها
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f593: loc (600.00, -0.60, 1.45), look (599.45, 0.40, 1.20), 35 mm
  - f614: loc (600.30, 0.00, 1.32), look (599.45, 0.00, 1.35), 50 mm
  - f635: loc (600.35, -0.05, 1.30), look (599.45, 0.40, 1.20), 50 mm
  - f665: loc (600.35, -0.05, 1.30), look (599.45, 0.40, 1.20), 50 mm
- **Camera moves:** push f593–f614, 0.09 fw/s, ease 15 f; widen f614–f635, 0.05 fw/s, ease 15 f; hold f635–f665, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f614 `eyes` = widen_start — eyes widen into «يتخطف» (f614)
  - f645 `eyes` = widen — eyes widen on «خايف» (f645)
  - f645 `hands` = tighten — hands tighten on the wheel in the same instant — fear lands in eyes and grip together
- **Car:** [3.36, 54.05] at f593 → [3.62, 58.0] at f665 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** ECU: below the chin, never over the eyes. After the micro-widen (f635), captions stay above the hands (dashboard band)
- **Slice:** `final-s10` (final-s10.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** ECU eyes, then slight widen at f635 to bring the tightening hands into the lower frame.

## Shot 11 — Beat 11 — `final-s11` — f666–f759 (94 f) — interior

- **Sentence (verbatim):** فجسمك وإيدك بيوجهوك ليها غصب عنك
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f666: loc (600.00, -0.60, 1.45), look (599.45, 0.40, 1.20), 35 mm
  - f691: loc (599.60, 0.40, 1.20), look (599.45, 0.82, 1.05), 50 mm
  - f759: loc (599.65, 0.40, 1.20), look (599.45, 0.82, 1.05), 50 mm
- **Camera moves:** swoop f666–f691, 0.35 fw/s, ease 15 f; drift f691–f759, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f680 `arms` = pull — arms pull the wheel toward the tree; shoulders follow the arms
  - f695 `lean` = 8.0 — body leans into the turn against his will on «بيوجهوك» (f695) — show the lean, not just the hands
  - f712 `wheel_deg` = 70 — wheel turned toward the tree by f712
- **Car:** [3.62, 58.09] at f666 → [4.02, 66.0] at f759 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** UPPER-DASHBOARD band (highest of any beat): hands and wheel fill centre-low — captions sit below the windshield tree line and above the wheel
- **Slice:** `final-s11` (final-s11.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Swoop lands f691, 4 f before «بيوجهوك» (f695). Longest silence in the film follows (0.52 s gap to S12).

## Shot 12 — Beat 12 — `final-s12` — f760–f823 (64 f) — road

- **Sentence (verbatim):** طبعاً مش أي حد بيبص على حاجة بيخبط فيها
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f760: loc (6.30, 88.00, 1.60), look (5.00, 96.00, 1.80), 35 mm
  - f778: loc (5.80, 80.00, 2.50), look (4.00, 96.00, 1.50), 28 mm
  - f815: loc (5.00, 72.00, 3.50), look (3.00, 96.00, 1.50), 28 mm
- **Camera moves:** pull-out f760–f778, 0.11 fw/s, ease 16 f; pull-out f778–f815, 0.11 fw/s, ease 16 f
- **Contents / acting:**
  - f780 `car` = swerve_past — red car swerves past a roadside marker with CLEAR DAYLIGHT between car and object — no contact, no hit; smooth and controlled
  - f780 `gap` = clear — gate: gap/contact check must show daylight between car and marker every frame
- **Car:** [4.03, 66.12] at f760 → [4.43, 74.0] at f823 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the empty road surface, clear of the car and the roadside object (object frame-right; captions frame-left/centre on the road)
- **Slice:** `final-s12` (final-s12.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Pull-out 56 f (f760-815): WS first reads f778 (8 f before «بيبص», f780), full WS f815. The counter-example to fixation, shown not told.

## Shot 13 — Beat 13 — `final-s13` — f824–f941 (118 f) — interior

- **Sentence (verbatim):** بس في لحظات الخطر والسرعة عينك وإيدك بيبقوا حتة واحدة
- **Set + anchors:** interior (origin (600,0)). Camera keys (frame, loc, look, lens mm):
  - f824: loc (599.80, 0.50, 1.25), look (599.45, 0.82, 1.05), 50 mm
  - f849: loc (599.70, 0.30, 1.28), look (599.45, 0.40, 1.20), 50 mm
  - f941: loc (599.75, 0.30, 1.28), look (599.45, 0.40, 1.20), 50 mm
- **Camera moves:** swoop f824–f849, 0.45 fw/s, ease 15 f; drift f849–f941, 0.04 fw/s, ease 15 f
- **Contents / acting:**
  - f856 `eyes_hands` = one_unit — eyes and hands move as one unit: eyes flick to the tree, hands answer in the same frames
  - f913 `eyes_hands` = lock — on «حتة واحدة» (f913) both lock together — eyes fixed, hands fixed, one motion
- **Car:** [4.43, 74.07] at f824 → [4.52, 82.0] at f941 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** MID-FRAME band (this beat only): split composition (eyes upper, hands lower) — captions ride in the gap between eyes and hands, over the dashboard shadow, clear of both. 70% would land on the hands
- **Slice:** `final-s13` (final-s13.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** Longest beat (118 f, 3.54 s): swoop up front plus continuous drift keeps it moving. This cut opens the last-10-seconds section.

## Shot 14 — Beat 14 — `final-s14` — f942–f1014 (73 f) — road

- **Sentence (verbatim):** الخلاصة شيل عينك من على اللي بتخاف منه
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f942: loc (4.80, 110.00, 1.70), look (3.00, 80.00, 1.20), 35 mm
  - f957: loc (4.80, 120.00, 2.00), look (2.00, 60.00, 1.20), 28 mm
  - f972: loc (4.80, 130.00, 2.20), look (1.69, 40.00, 1.20), 28 mm
  - f1014: loc (4.80, 130.00, 2.30), look (1.69, 40.00, 1.20), 28 mm
- **Camera moves:** pull-out f942–f957, 0.14 fw/s, ease 15 f; pull-out f957–f972, 0.14 fw/s, ease 15 f; drift f972–f1014, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f942 `car_note` = turn_away — fixation drift reverses: lateral offset falls from +1.2 (f941) toward the empty left lane — the car track in shots.json (not this note) drives the position
  - f962 `car_nose` = turn_away — car's nose turns away from the tree and onto the empty lane on «شيل» (f962)
  - f975 `tree` = exits_right — tree slides out of frame right as the open road takes the centre
- **Car:** [4.51, 82.05] at f942 → [4.06, 86.0] at f1014 (world x,y; y along the road, x = road_x(y) + offset).
- **Caption collision:** 70% — over the open road surface in the lower third, clear of the car (exiting centre toward the open lane)
- **Slice:** `final-s14` (final-s14.mp4). **Per-shot gates:** motion_check, freezedetect, shimmer, camera_gate, face_in_frame>=5%, gap_contact, one_shadow_check, contact_sheet.
- **Notes:** PHASE 5 CORRECTION: beat sheet lands WS ~f954, 8 f before «شيل» (f962) — a 12 f segment breaks the >=15 f ease rule. WS first reads f957 (15 f segment), 5 f before the word. Pull-out 31 f (f942-972), then drift-hold WS. The pull-out is the lesson visualised.

## Shot 15 — Beat 15 — `final-s15` — f1015–f1079 (65 f) — road

- **Sentence (verbatim):** وبص على الطريق الفاضي اللي عايز تعدي فيه
- **Set + anchors:** road (origin (0,0)). Camera keys (frame, loc, look, lens mm):
  - f1015: loc (4.80, 130.00, 1.70), look (1.69, 40.00, 1.20), 28 mm
  - f1040: loc (4.80, 130.00, 3.00), look (1.69, 40.00, 1.20), 28 mm
  - f1079: loc (4.80, 130.00, 3.10), look (1.69, 40.00, 1.20), 28 mm
- **Camera moves:** swoop f1015–f1040, 0.38 fw/s, ease 16 f; hold f1040–f1079, 0.03 fw/s, ease 15 f
- **Contents / acting:**
  - f1015 `car` = cruise_centred — car cruises centred on the empty road, steady and calm — visual rhyme with beat 1, same road, same car, now on the open lane instead of toward the tree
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
  - f1080 `car` = steady_open_road — car steady on the open road, dust settling behind it; driver relaxed, one hand on the wheel
  - f1102 `car` = held_final — HELD FINAL: f1102-1192 (91 f = 3.03 s) with only 0.02 fw/s drift. Car shrinks slightly into the distance; the road holds the frame. No outro, no CTA, no title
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