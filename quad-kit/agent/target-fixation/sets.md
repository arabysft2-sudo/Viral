# Target Fixation — Phase 3: Sets (`sets.md`)

**Film:** Target Fixation · **Voice:** `hady-raie-b28o4shpw.wav` (39.73 s, 116 words) ·
**Clock:** `words.json` (Phase 1) · **Total:** 1192 frames @ 30 fps · **Format:** 1080×1920,
30 fps, ACES 1.3 only (look None), Cycles, seed 0, no animated seed, no adaptive sampling
(`sets.render_settings`, kit rule).

**Method source:** `quad-kit/rick-style-short/SKILL.md` Phase 3 and
`kit/rick-match/stories/01-salted-cows/sets.py` (helpers named below are real kit helpers —
nothing invented). This file is a build spec; the five build files per set (§6) implement it.

**Global rules (Viral lane):** one sun key, real shadows, never two shadow directions —
the road set ends with `sets.one_shadow_check()` clean; the interior set ends with
`lighting.direction_match_check()` clean (two hard suns in one scene, one shared
direction — see `lighting.py`). No music; light CC0 SFX only
(Freesound via `sfx_library/fetch_freesound.py`). Car is a hand-drawn card with a **RED**
body — never blue. **NO blue bean characters anywhere.** All character/prop cards stay
exactly parallel to the camera every frame (Copy Rotation from camera) and take the scene
light via `kit2/flatshade.card_material` with shadow-only twins facing the one hard sun.

## Beat clock (from `words.json`, frame = word start/end frames)

Beats 2–15 give WORD spans (first word's start frame → last word's end frame).
Beats 1 and 16 give SHOT-SLICE ranges instead: beat 1's words run f2–f52 (f1 is the
pre-roll frame) and beat 16's words run f1080–f1191 (f1192 is the 1-frame tail) —
the table shows the slices f1–f60 and f1080–f1192 for those two, because the
camera plan is cut on slices, not on words.

| Beat | Frames | Set | Sentence |
|---|---|---|---|
| 1 | 1–60 | Road | car flying on an empty road |
| 2 | 61–119 | Road | a tree suddenly jumps in front of the driver ("نطت" starts f86) |
| 3 | 127–193 | Interior | he turns the steering wheel fast to avoid it |
| 4 | 193–231 | Interior | his eyes lock on the tree |
| 5 | 241–307 | Interior | every time he tries to look away he looks back |
| 6 | 317–370 | Road | the car gets closer |
| 7 | 377–415 | Interior | he is not just seeing the tree |
| 8 | 419–513 | Interior | his terrifying focus steers the wheel without him feeling it |
| 9 | 523–587 | Road | this is the phenomenon called target fixation |
| 10 | 593–658 | Interior | all focus is snatched by what you fear |
| 11 | 666–744 | Interior | body and hands steer you toward it against your will |
| 12 | 760–815 | Road | not everyone who looks at something crashes |
| 13 | 824–930 | Interior | in danger and speed eyes and hands become one |
| 14 | 942–1010 | Road | takeaway: take your eyes off what you fear |
| 15 | 1015–1073 | Road | look at the empty road you want to pass through |
| 16 | 1080–1192 | Road | the body always goes where the eyes are fixed (last word ends f1191; f1192 = 1-frame hold) |

Road beats: 1, 2, 6, 9, 12, 14, 15, 16. Interior beats: 3, 4, 5, 7, 8, 10, 11, 13.

---

## Set 1 — Empty road, day (main set)

The S7 road-noon recipe from `sets.build_road()` is the base; this set strips it down to
one empty desert/highway road (no farms, no herd, no traffic) and adds the car track and
the reserved tree spot.

### Dimensions
- Ground: `sets.ground("ground", (240, 1400), (160, 700), road_gz, gm, attrs, center=(0, 640))`
  — same footprint as `build_road`. Road centreline follows the kit curve
  `road_x(y) = 6.0 * sin(y / 140.0)` (`sets.road_x`); the road is a long straight
  desert/highway road that only gently bends (amplitude 6 m over 140 m wavelength).
- Road surface: 7.4 m wide (two 3.2 m lanes + 0.5 m shoulders), centreline dashes painted
  into the ground texture strip, no other cars, no people, no road signs with text.
- Distant hill ring: `sets.hill_ring("hills", 0, 0, 260, 1700, 110, hm, seed=7.0)` —
  ring rises with distance^1.4 × ridge fbm, horizon never flat, no domes/mounds.
  No gap toward a city (the `build_road` city gap is removed; `skyline()` is NOT used —
  this road has no town at its end, only hills).

### Ground / road build (kit helpers)
- `sets.ground_mat("road", [("leafy_grass", "#8a9048", 3.0, 0.5),
  ("gravel_road", "#b09a7a", 3.0, 0.6), ("rocky_trail", "#86704f", 2.5, 0.7)],
  haze_col="#d4d8dc", haze_d=(150, 1100, 0.85))` — the exact `build_road` blend.
  Layer attrs written by `sets.ground`: `g1` = 1.0 within 3.6 m of `road_x(y)` (road band),
  `g2` = ruts at ±0.85 m from the centreline.
- Height: `sets.road_gz` (berms 0.12/m beyond 3.2 m, ruts −0.05 at 0.85 m, fbm 0.12),
  then `sets.road_detail_ground(gm, gz)` for real-depth ruts/prints (step 0.025, half 3.7).
- Hills material: `sets.ground_mat("hills", [("forest_ground_04", "#8a9a5a", 8, 0.4)],
  haze_col="#d4d8dc", haze_d=(150, 1500, 0.95))`.
- Grass: `sets.grass_scatter(1200, fields, gz, ("#2a3818", "#7a8a40", "#d8d090"),
  (0.3, 0.8), seed=11)` — kit `grass_kit` tints, road-day palette; clumps only
  outside the 4.6 m fence line, foreground-weighted, one type (`grass_medium_01`) +
  low under-layer (`grass_bermuda_01`, `low=1..2` per tall clump). No grass on the road.
- Roadside dressing (sparse, so the road reads EMPTY): `sets.fence` both sides at
  ±4.6 m from `road_x(y)`, posts every 4 m (`M_post` pine_bark, `M_rail` rough_wood);
  `sets.telegraph_line(-30, 900, 9.0, gz, 45)` on the right side only; pale pebbles
  from `sets.ground_litter` (dark rocks are banned — they read as poop). No buildings,
  no wagon, no signpost, no parked vehicles.

### Sky / HDRI and sun recipe (kit's known set recipe — S7 road noon, `build_road`)
- Sky: `sets.sky("kloofendal_48d_partly_cloudy_puresky_4k.hdr", 1.0,
  sky_only=(1.05, 0.85), sun_az=-50, sat=1.35)` — Poly Haven puresky HDRI, split
  camera vs lighting branches (`sets.sky` clamps the lighting branch so the HDRI sun
  never makes a second shadow). Camera branch may drift for cloud motion at 1.4°/s;
  lighting branch never moves. **HDRI ID verified in the kit** (used by ALL day sets).
- Sun: `s = sets.sun(sets.sky_sun_az(-50), 40, 8.0, "#fff2dc", angle=KEY_ANGLE)` —
  elevation 40°, energy 8.0, warm white `#fff2dc`, `KEY_ANGLE = 2.5°` (soft-edged,
  one direction). `key = sets.key_from_sun(s)` so the 2D cards shade toward it.
- Fill: `sets.bounce_fill(s, 0.4, "#fff4e4")` — 0.4× from the opposite azimuth,
  angle 60° (soft diffuse only, never a second hard shadow).
- Atmosphere: `sets.haze((0, 400, 20), (900, 1300, 40), 0.0009, "#fff2e0", 0.5)`;
  ground haze colour `#d4d8dc`; `sets.motes((0, 15, 2.5), (20, 40, 5), 900,
  "#fff4dc", seed=6, emit=0.35)` dust in the light.
- Exposure 0 (day), ACES 1.3, look None. Run `sets.one_shadow_check()` after build —
  must print `ONE-SHADOW OK`.

### Car track along the centreline
- The car travels along +Y on the centreline `x = road_x(y)`, from y ≈ −20 (beat 1,
  far, small) to y ≈ 94 (beat 16, past the tree). Car speed is keyed to the VO:
  fast in beat 1, closing on the tree through beats 2 and 6, veering toward the tree
  spot from beat 9 on (the fixation pull — the car drifts off the centreline toward
  the tree by up to +1.4 m lateral at f823, then turns away to −1.0 m by beat 16,
  never leaving the road surface). y = 130 is a CAMERA position (R5, beats 14–16),
  not the car's end — the car ends at y = 94.
- The car is a hand-drawn 2D card (RED body, `kit2/flatshade.card_material`, ink
  `#141018` via `cow3d/toon_cow.add_ink` at 0.006–0.012 m on the card edges), always
  flat to camera, with a shadow-only twin on the ground facing the one sun.
  Car card size: ~4.4 m long × 1.5 m tall (side view only — no shot uses a
  front/rear view, so none is built).
- The camera never sits inside the car's bounding box and never closer than 0.9 m
  to any card (kit `shot_render` clearance rule).

### Reserved tree spot
- **TREE_SPOT = (road_x(96) + 1.2, 96, gz)** — 1.2 m right of the centreline at
  y = 96 m, i.e. in the car's path once it drifts right. The spot is kept clear of
  fences, grass and pebbles (5 m radius exclusion). The hero tree prop (Set 3) lives
  here; it is invisible (scale 0) until the f80 pop in beat 2.

---

## Set 2 — Car interior

A static interior built as code-built geometry + painted cards; the world outside the
windshield is a scrolling backdrop strip of Set 1, so the interior and exterior always
agree on road, hills and light.

### Dimensions
- Cabin box: 2.6 m wide (x) × 2.4 m long (y) × 1.5 m high (z), floor at z = 0.55 m
  above road level (car ride height). Driver sits on the left (x = −0.55), facing +Y
  (direction of travel). Dashboard at y = +0.95, windshield plane at y = +1.05,
  tilted back 28° from vertical. Rear-view mirror on the windshield header.
- The cabin is open at the back (−Y) for the camera; no rear window geometry is built
  (the camera never looks backward through it).

### Build (kit helpers)
- Shell: `props_lib` mesh builder (`MB.box` / `MB.grid`) with
  `props_lib.tex_mat` materials — dashboard `tex_mat("dash", "rough_wood", "#3a3230",
  contrast=0.7, size=0.6, rough=0.85)` (dark, matte, no gloss), door panels
  `tex_mat("door", "weathered_planks", "#4a3a30", ...)`, floor mat
  `tex_mat("floor", "brown_mud_dry", "#2a2422", ...)`. All texture IDs are kit-verified
  (used by Salted Cows sets). No Poly Haven model is used for the cabin.
- Dashboard: code-built slab with two round dial faces — painted PNGs via
  `sets.image_mat` (kit `tex_paint.py` style: PIL-painted dial, needle, worn edges),
  emission 0.15 so the dials read in the sun. A small hanging ornament on the mirror
  (painted card, swings with the car's motion).
- Steering wheel: **a separate pivoted card layer** — hand-drawn wheel (rim + 3 spokes
  + hub) painted as one PNG, mounted on a pivot empty at the column
  (`(x=-0.55, y=0.82, z=1.05)`), rotation keyed per frame by Phase 4/5 acting
  (fast turn in beat 3, slow involuntary drift toward the tree in beats 8, 11, 13).
  The wheel card stays flat to camera; the pivot rotates in the card plane only.
  Ink `#141018`, 0.006 m (`add_ink`). The driver's hands (Phase 4) grip the rim.
- Windshield: a single plane with `sets.flat_mat("glass", "#c8d4d8", rough=0.05,
  metal=0.0, coat=0.6)` — near-clear, no tint colour cast, `visible_shadow=False`
  (glass must not cast a shadow bar across the driver). A thin sun-glare streak is
  painted on the glass card only where the sun hits it (never a white gloss blob).
- Driver's seat: code-built seat (`MB.box` with bevel, `tex_mat("seat", "hessian_230",
  "#5a4a3a", ...)`) + headrest; seatbelt strap as a flat painted strip.
- No blue anywhere in the cabin (seat, dash, wheel, trim — all warm greys/browns).

### Scrolling backdrop strip (the road set outside the windshield)
- A curved backdrop strip 30 m wide × 16 m tall, centred on the car's forward axis,
  placed 18 m ahead of the windshield (y ≈ +19), showing a flat-shaded render of
  Set 1 (road + centreline + hills + sky gradient) as one wide painted PNG via
  `sets.image_mat` (alpha=False). The strip is FIXED at y ≈ +19 — it never
  translates in −Y: the old scroll (y0 − (car_y − car_y0)) drove it through the
  cabin and behind the interior cameras (S03: y = −3.1..−11.0 while the cameras
  sit at y = −0.9..−0.55), so it was never visible through the windshield. The
  distance the car has travelled drives the strip's SCALE instead
  (s = min(2.0, 1 + (car_y + 20)/80), ~1.25% per metre, capped at 2×), so the
  painted tree/road grows as the car closes in — the tree (Set 3) is painted
  into the strip as a small distant shape that grows as the car closes in
  beats 6/9/12; the strip and the real Set 3 tree are never visible in the
  same shot, so they can never disagree. The render driver rotates the strip
  to face the camera every frame (rotation_quaternion = q_cam, kit rule 9);
  it was never rotated before. Verified S03: strip y = 19.0, 19.9 m Y-gap to
  the f127 camera (19.55 m at f192) — 19.15 m / 19.44 m forward distance to
  the strip plane — centre 1.6° H / 17.5° V off-axis at f127
  (9.8° V at f192) inside the 35 mm half-FOVs, scale 1.28→1.38; the
  windshield-centre ray hits the strip at z = −0.61 (f127) / −1.07 (f192),
  inside the scaled strip (z −6.06..14.06 / −6.99..14.99). Fix round 4: height
  8 → 16 m (the strip was too short — the lower windshield showed HDRI);
  ray-sampled windshield coverage is 100% in every interior shot
  (S03/S07/S08/S10/S11/S13) at 16 m.
- The strip is lit only by the Set 1 sun recipe (same azimuth/elevation); it casts no
  shadow and receives none.

### Sun through the windshield (matched to Set 1)
- The interior uses the SAME sun as Set 1: azimuth from `sets.sky_sun_az(-50)`,
  elevation 40°, energy **35** at angle 0.5° — the kit's interior-window-sun value
  (S8 trading floor: sun 35 at 0.5° through the −x windows). The higher energy and
  narrower angle compensate for the windshield cutting the light; the direction and
  colour (`#fff2dc`) are identical to Set 1, so shadows inside the cabin point the
  same way as shadows outside. `bounce_fill` 0.4× from opposite, angle 60°.
- Interior haze: `sets.haze` cube over the cabin, density 0.012, colour `#fff2e0`,
  aniso 0.8 — the kit's interior range (0.012–0.02) for visible sun shafts through
  the windshield. Dust motes in the shaft: `sets.motes` 300, emit 0.4.
- `sets.one_shadow_check()` must pass for the interior set too — as
  `lighting.direction_match_check()`: by the time the interior sun is built the
  scene already holds the road hard sun, so a count-based check would fail on the
  second sun even though both share one direction (az −50, el 40, `#fff2dc`). The
  direction check fails on any third hard sun or any disagreement.

---

## Set 3 — Hero tree prop (inside the road set, NOT a Poly Haven model)

The tree is a hand-drawn card, built with the kit's 2D-card pipeline — never
`sets.trees()` / `island_tree_02` (that is background dressing; the hero tree must read
as a drawn character-like object, big and readable, with its own acting).

### Build
- Painted with the kit's paint pipeline (`kit2/rick10.py` + `kit2/vec.py` brush ink,
  exported via `kit2/rick10_export.card`): gnarled trunk, sparse dry branches, one
  dense canopy. Painted PNGs applied via `kit2/flatshade.card_material`
  (normal-map half-Lambert gradient from the key; gloss band = the part's own colour
  lifted, never a white gloss; Principled rough 0.7, Specular IOR Level 0.1).
- **4.4 m tall total.** Trunk card: 2.6 m tall × 0.9 m wide at the base, rooted at
  TREE_SPOT. Canopy: **a separate card layer** 2.4 m wide × 1.8 m tall, pivoted at the
  trunk top so it can shudder and sway independently of the trunk.
- Ink: `#141018` inverted hull via `cow3d/toon_cow.add_ink`, 0.012 m on trunk,
  0.008 m on canopy (kit thickness range for props of this size).
- Colours: trunk `#5a4632` (dark bark, `pine_bark` luminance via `props_lib.tex_mat`
  re-tint — texture gives luminance, we choose the colour), canopy deep green
  `#4a6a3a` with dry `#8a7a3a` tips. No blue.
- **Shadow-only twin:** a flat black card twin of the trunk + canopy, laid on the
  ground plane at TREE_SPOT, rotated to face the one sun (sun azimuth −50°), casting
  the tree's real shadow; the painted cards themselves have `visible_shadow=False`
  on their ink hulls (kit rule: ink hulls never cast). The twin scales and slides
  with the jump keyframes so the shadow never detaches from the trunk base.

### Jump / lurch keyframes (beat 2, frames 61–119)
- f61–79: tree invisible (scale 0) at TREE_SPOT; ground shows
  only the empty road.
- f80 ("شجرة" starts f80): trunk pops up — scale 0 → 1.0 over 6 frames (f80–85),
  eased, with a 0.15 m ground-impact squash on landing (f86).
- f86–96 ("نطت", f86–96): the whole tree **lurches toward the car** — root base
  slides −3.0 m in Y (toward the camera/car) and +0.6 m in X (toward the centreline),
  canopy whips forward 12° on its pivot, then settles; shadow twin slides with it.
  This is the jump the VO names — the tree comes AT the driver, it does not just appear.
- f97–119: tree holds, canopy shudders (small 2° sway, 8-frame period) while the
  driver reacts; trunk stays planted at its new spot
  (TREE_SPOT + (−3.0 Y, +0.6 X)) for the rest of the film — beats 6, 9, 12, 14–16
  all frame the car closing on THIS tree at THIS spot.
- No other tree in the film is ever this big, this close to the road, or this green —
  the hero tree is unmistakable in every shot.

---

## Camera anchors

Every beat starts or ends on a named anchor. Anchors are (location, look_at, lens_mm)
starting points for `shotlib.EaseCam` keys in Phase 5; exact keys are set per beat
there, but no beat may open or close off-anchor.

### Road anchors (Set 1, world coords; road runs along +Y, centreline x = road_x(y))
| Anchor | Location | Look at | Lens | Use |
|---|---|---|---|---|
| R1 | (road_x(−30), −30, 1.7) low, on the centreline 10 m behind the car | car at f1 (−0.85, −20, 1.0) | 35 | Beat 1 open — chase behind the car, car speeding ahead, road vanishing ahead |
| R2 | (road_x(30) + 6, 30, 2.2) right verge, 3/4 front | car + tree spot, y = 96 | 28 | Beat 2 — tree jump reads against the car |
| R3 | (0.35, 8.2, 1.7) eye level, on the centreline 12 m behind the car | car at f317 (1.27, 20.2, 1.0) | 35 | Beat 6 open — low ground track behind the car, tree in the upper frame |
| R4 | eye level, 10 m behind the car and 4.5–5 m left of it — S09 (−1.82, 32.17, 1.6), S12 (−0.97, 56.13, 1.6) | car at the open (S09 (2.68, 42.17, 1.0); S12 (4.03, 66.13, 1.0)) | 35 | Beats 9, 12 open — the phenomenon named; not everyone crashes |
| R5 | (road_x(130), 130, 1.7) on the centreline ahead, looking back down the road | empty road stretching away, car small | 28 | Beats 14, 15, 16 — takeaway + final held shot on the empty road |

### Interior anchors (Set 2, cabin-local coords; driver at x = −0.55, facing +Y)
| Anchor | Location | Look at | Lens | Use |
|---|---|---|---|---|
| I1 | (−0.55, −0.9, 1.35) over the driver's right shoulder | steering wheel + windshield/road | 35 | Beat 3 — the fast wheel turn |
| I2 | (0.45, 0.1, 1.30) passenger side, profile | driver's face (ECU) | 50 | Beats 4, 5 — eyes locked, look away / look back |
| I3 | (−0.55, 0.35, 1.15) low, near the wheel | wheel + driver's hands | 50 | Beats 7, 8 — focus steering the wheel unfelt |
| I4 | (0.0, −0.6, 1.45) high centre, slight down | driver + wheel + windshield | 35 | Beats 10, 11, 13 — focus snatched; body steers; eyes + hands one |
| I5 | (−0.2, 0.5, 1.25) close on the wheel hub | wheel + road through windshield | 50 | Beat 13 open; beat 8 end — eyes and hands become one |

Two more road anchors, added in the fix round for the Phase 5 end framings:
| Anchor | Location | Look at | Lens | Use |
|---|---|---|---|---|
| R6 | high wide pull-out station, 24–26 m behind the car and ~6.5 m left of it — S09 (−3.19, 29.14, 4.5), S12 (−2.12, 49.0, 3.5) | car at the close (S09 (3.31, 53.14, 1.0); S12 (4.38, 73.0, 1.0)) | 28 | Beats 9, 12 ends — pull-out WS high station, car + tree + empty road in one frame |
| R7 | (6.2, 58, 2.4) low right verge | tree, y = 96 | 50 | Beat 2 end — macro tree station (S02 lands here exactly) |

An anchor is a framing station: a beat opens/closes ON an anchor when its first/last
camera key matches that anchor's framing (same lens, same look target, same height
band ±0.5 m, station within ~0.7 m) — or, for tracking/pull-out/crane beats, when the
key has travelled along the shot's path from the anchor's station while keeping its
lens and look target (beat 1 ends on R1 after tracking forward from it; beats 14–16
end on R5 after the pull-out/crane rise; beat 7 closes on I2's station after the
pull-out widened the lens 50 → 35). R1/R3/R4/R6 for the chase shots are
car-relative stations (defined by distance behind/left of the car, lens and look
target), so the same anchor names different absolute stations in different beats —
the table gives each beat's instance. The map below names the anchor AND the exact
final key, so the check is auditable — no beat may open or close off-anchor.

Beat → anchor map (opens / closes; close key = last Phase 5 camera key):
| Beat | Opens | Closes | Close key (loc, look, lens) |
|---|---|---|---|
| 1 | R1 | R1 | (−0.68, −17.65, 1.70), look (−0.34, −8.00, 1.00), 35 — tracked forward from R1, 9.65 m behind the car |
| 2 | R2 | R7 | (6.20, 58.00, 2.40), look (5.00, 96.00, 2.20), 50 — R7 exact |
| 3 | I1 | I1 | (599.45, −0.55, 1.35), look (599.45, 0.82, 1.30), 35 — reframed for the 70% caption band |
| 4 | I2 | I2 | (600.25, 0.05, 1.32), look (599.45, 0.00, 1.35), 50 |
| 5 | I2 | I2 | (600.45, 0.10, 1.30), look (599.45, 0.00, 1.35), 50 — I2 exact |
| 6 | R3 | R3 | (0.98, 22.00, 2.00), look (1.96, 32.00, 1.00), 35 — R3 framing (lens 35, look at the car, 10 m behind, tracked forward from R3) |
| 7 | I3 | I2 | (600.45, 0.10, 1.30), look (599.45, 0.00, 1.35), 35 — I2 station (loc + look exact; lens 35 — the pull-out widened it from I2's 50) |
| 8 | I3 | I5 | (599.65, 0.50, 1.20), look (599.45, 0.82, 1.05), 50 — I5 framing (lens + look exact) |
| 9 | R4 | R6 | (−3.19, 29.14, 4.50), look (3.31, 53.14, 1.00), 28 — R6 (S09 instance exact) |
| 10 | I4 | I2 | (600.35, −0.05, 1.30), look (599.45, 0.40, 1.20), 50 — I2 framing (lens + loc) |
| 11 | I4 | I4 | (599.70, 0.00, 1.35), look (599.45, 0.60, 1.30), 35 — I4 framing (lens + look), reframed for the 70% caption band |
| 12 | R4 | R6 | (−2.12, 49.00, 3.50), look (4.38, 73.00, 1.00), 28 — R6 (S12 instance exact) |
| 13 | I5 | I4 | (599.75, −0.10, 1.35), look (599.45, 0.50, 1.30), 35 — I4 framing (lens + look), reframed for the 70% caption band |
| 14 | R5 | R5 | (4.80, 130.00, 2.30), look (1.69, 40.00, 1.20), 28 — R5 (z +0.6, pull-out rise) |
| 15 | R5 | R5 | (4.80, 130.00, 3.10), look (1.69, 40.00, 1.20), 28 — R5 (z +1.4, crane rise) |
| 16 | R5 | R5 | (4.80, 130.00, 2.60), look (1.69, 40.00, 1.20), 28 — R5 (z +0.9, pull-out rise) |

---

## §6 — Build files (film-root modules, NOT per-set directories)

The pushed layout is root-level modules in `quad-kit/agent/target-fixation/` —
there is no `sets/` directory. Each module builds its piece of every set that needs
it; `composition.build_sets()` calls them in order (see `composition.py`). Shared
kit imports come from `sets.py` / `props_lib.py` / `kit2/` — the files below
contain only this film's numbers.

| File | Builds |
|---|---|
| `terrain.py` | Set 1: `road_gz` heightfield via `sets.ground` (240×1400, 160×700 quads, centre (0,640)); `road_detail_ground` ruts/prints; `hill_ring` (260–1700, hmax 110); `ground_mat` road + hills blends with `g1`/`g2` attrs. Set 3: TREE_SPOT ground patch (5 m clear radius, no grass/pebbles/fence); root mound (small `fbm` bump, 0.08 m) under the trunk |
| `terrain_hdri.py` | Set 1: `sets.sky` kloofendal HDRI (sky_only, sun_az −50, sat 1.35); camera-branch cloud drift 1.4°/s; horizon haze mix (`_haze_mix`, `#d4d8dc`). Set 2: scrolling backdrop strip (30×16 m at y ≈ +19, Set 1 painted PNG, `image_mat`); strip FIXED at y ≈ +19, scale keyed to distance travelled (1 + (car_y+20)/80, cap 2×), rotated to face the camera by the driver (fix round 3 — the old −Y scroll put it behind the camera); distant tree shape in the strip. Set 3: nothing sky-side (tree uses Set 1's sky); records the tree's HDRI/sun azimuth so the painted shading matches Set 1 |
| `props.py` | Set 1: fences both sides (±4.6 m, `M_post`/`M_rail`); `telegraph_line` right side; `ground_litter` pale pebbles; `grass_scatter` 1200; TREE_SPOT exclusion zone (5 m clear). Set 2: steering wheel as separate pivoted card layer (pivot at (−0.55, 0.82, 1.05)); dial faces (painted PNGs, `image_mat`); mirror + hanging ornament card; seatbelt strip; windshield plane (`flat_mat` glass, `visible_shadow=False`). Set 3: trunk card (2.6×0.9 m, `rick10` paint, `flatshade.card_material`); canopy as separate pivoted card layer (2.4×1.8 m, pivot at trunk top); `add_ink` 0.012/0.008 m; shadow-only twin on the ground |
| `lighting.py` | Set 1: sun (az sky_sun_az(−50), el 40, 8.0, `#fff2dc`, KEY_ANGLE 2.5°); `key_from_sun`; `bounce_fill` 0.4 `#fff4e4`; `haze` box + `motes`; `one_shadow_check()`. Set 2: same sun (az sky_sun_az(−50), el 40, **35**, `#fff2dc`, 0.5° through windshield); `bounce_fill` 0.4; interior `haze` 0.012 `#fff2e0` + shaft `motes`; `direction_match_check()` (two hard suns, one shared direction — see the fix round). Set 3: no new lights (tree takes Set 1's sun); verifies the twin's shadow direction matches `key_from_sun` |
| `composition.py` | Car track along `road_x(y)` (y −20 → 94, drift +1.4 m max at f823, turning away to −1.0 m by beat 16); camera anchors R1–R7, I1–I5; beat→anchor map (§ Camera anchors); Set 3 jump/lurch keyframes (f61–119: pop f80–85, lurch −3.0 Y / +0.6 X f86–96, canopy whip 12°, shudder f97–119); set cache tags `road_day` / `interior_day` via `r4lib.set_cache_path` |
| `mesh.py` | Set 1: `ground_patch()` — tree root mound disc with a real material (`tree_mound`, `#6a5a44`, rough 0.9); Set 3: shadow twin sized 2.4×4.4 m (trunk + canopy) |
| `rig.py` | Driver Toon rig (`br_guy`): `toon.grab` L/R targets on the steering-wheel rim, driven by `gL`/`gR`; auto-life (breath, sway, blinks every 46–96 f) |
| `anim.py` | `pose_for_frame()` — numeric acting keys per frame (look, lean, wheel_deg, gL/gR, brow, eo, mo_open, tree_scale, tree_squash, tree_lurch, canopy_sway); `apply_tree()`; `install_wheel_grabs()`; `apply_backdrop()` (wraps `terrain_hdri.scroll_strip`) |
| `looks.py` | All painted PNGs (`paint_all()`): car body (RED, PIL sheen), dial faces, ornament, tree trunk/canopy, backdrop strip; `flat_paint` imported lazily (Blender 5.3.1 ships neither PIL nor scipy) |
| `render-driver.py` + `render/shots.json` + `render/assets.txt` | `render-driver.py` fail-fast NEED table (incl. `anim.apply_backdrop`, `anim.install_wheel_grabs`), per-frame wheel-pivot rotation from `wheel_deg`, 16 shots, 1192 frames; `assets.txt` card-PNG manifest |

---

## Verification notes (asset IDs)

- **Verified in the kit** (used by Salted Cows sets / named in `SKILL.md` §3 or
  `references/world.md`): HDRI `kloofendal_48d_partly_cloudy_puresky_4k`; textures
  `leafy_grass`, `gravel_road`, `rocky_trail`, `forest_ground_04`, `dry_ground_01`,
  `sparse_grass`, `park_dirt`, `brown_mud_dry`, `pine_bark`, `rough_wood`,
  `weathered_planks`, `hessian_230`; models `grass_medium_01`, `grass_bermuda_01`.
- **No other Poly Haven asset ID is used in this file.** If a build file needs an
  additional texture/model/HDRI, its ID must be verified against the Poly Haven API
  (`https://api.polyhaven.com/files/<id>`) or the kit's cached catalogues
  (`assets/ph_textures.json`, `assets/ph_models.json`) BEFORE use — never guessed.
  Mark any unverified ID in the build file with `# UNVERIFIED — needs Poly Haven check`.
- The hero tree, the car, the steering wheel and the driver are hand-drawn cards, not
  Poly Haven models, by design — no asset ID applies to them.
