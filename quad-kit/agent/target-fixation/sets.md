# Target Fixation — Phase 3: Sets (`sets.md`)

**Film:** Target Fixation · **Voice:** `hady-raie-b28o4shpw.wav` (39.73 s, 116 words) ·
**Clock:** `words.json` (Phase 1) · **Total:** 1192 frames @ 30 fps · **Format:** 1080×1920,
30 fps, ACES 1.3 only (look None), Cycles, seed 0, no animated seed, no adaptive sampling
(`sets.render_settings`, kit rule).

**Method source:** `quad-kit/rick-style-short/SKILL.md` Phase 3 and
`kit/rick-match/stories/01-salted-cows/sets.py` (helpers named below are real kit helpers —
nothing invented). This file is a build spec; the five build files per set (§6) implement it.

**Global rules (Viral lane):** one sun key, real shadows, never two shadow directions —
every set ends with `sets.one_shadow_check()` clean. No music; light CC0 SFX only
(Freesound via `sfx_library/fetch_freesound.py`). Car is a hand-drawn card with a **RED**
body — never blue. **NO blue bean characters anywhere.** All character/prop cards stay
exactly parallel to the camera every frame (Copy Rotation from camera) and take the scene
light via `kit2/flatshade.card_material` with shadow-only twins facing the one hard sun.

## Beat clock (from `words.json`, frame = word start/end frames)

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
  far, small) to y ≈ 130 (beat 16, passing camera). Car speed is keyed to the VO:
  fast in beat 1, closing on the tree through beats 2 and 6, veering toward the tree
  spot from beat 9 on (the fixation pull — the car drifts off the centreline toward
  the tree by up to +1.8 m lateral by beat 16, never leaving the road surface).
- The car is a hand-drawn 2D card (RED body, `kit2/flatshade.card_material`, ink
  `#141018` via `cow3d/toon_cow.add_ink` at 0.006–0.012 m on the card edges), always
  flat to camera, with a shadow-only twin on the ground facing the one sun.
  Car card size: ~4.4 m long × 1.5 m tall (side view), ~1.8 m wide (front/rear views
  are separate painted cards, swapped only on a hard cut, never mid-beat).
- The camera never sits inside the car's bounding box and never closer than 0.9 m
  to any card (kit `shot_render` clearance rule).

### Reserved tree spot
- **TREE_SPOT = (road_x(96) + 1.2, 96, gz)** — 1.2 m right of the centreline at
  y = 96 m, i.e. in the car's path once it drifts right. The spot is kept clear of
  fences, grass and pebbles (5 m radius exclusion). The hero tree prop (Set 3) lives
  here; it is invisible (scale 0 / parked below ground) until beat 2, f61.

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
- A curved backdrop strip 30 m wide × 8 m tall, centred on the car's forward axis,
  placed 18 m ahead of the windshield (y ≈ +19), showing a flat-shaded render of
  Set 1 (road + centreline + hills + sky gradient) as one wide painted PNG via
  `sets.image_mat` (alpha=False). The strip scrolls in −Y at the car's speed so the
  road appears to move under the car; the tree (Set 3) is painted into the strip as a
  small distant shape that grows as the car closes in beats 6/9/12 — the strip and
  the real Set 3 tree are never visible in the same shot, so they can never disagree.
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
- `sets.one_shadow_check()` must pass for the interior set too (one hard sun only).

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
- **~4 m tall total.** Trunk card: 2.6 m tall × 0.9 m wide at the base, rooted at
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
- f61–79: tree parked below ground at TREE_SPOT (scale 0, invisible); ground shows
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
| R1 | (road_x(−18), −18, 1.7) low, on the centreline behind the car | car, y = 0 | 35 | Beat 1 open — car flying at camera, road vanishing ahead |
| R2 | (road_x(30) + 6, 30, 2.2) right verge, 3/4 front | car + tree spot, y = 96 | 28 | Beat 2 — tree jump reads against the car |
| R3 | (road_x(60) − 5, 60, 6.0) high left, crane | car closing on tree, y = 96 | 50 | Beat 6 — distance closing, tree growing |
| R4 | (road_x(96) + 2.5, 88, 1.6) beside the tree, eye level | tree trunk + car approaching | 35 | Beats 9, 12 — the phenomenon named; not everyone crashes |
| R5 | (road_x(130), 130, 1.7) on the centreline ahead, looking back down the road | empty road stretching away, car small | 28 | Beats 14, 15, 16 — takeaway + final held shot on the empty road |

### Interior anchors (Set 2, cabin-local coords; driver at x = −0.55, facing +Y)
| Anchor | Location | Look at | Lens | Use |
|---|---|---|---|---|
| I1 | (−0.55, −0.9, 1.35) over the driver's right shoulder | steering wheel + windshield/road | 35 | Beat 3 — the fast wheel turn |
| I2 | (0.45, 0.1, 1.30) passenger side, profile | driver's face (ECU) | 50 | Beats 4, 5 — eyes locked, look away / look back |
| I3 | (−0.55, 0.35, 1.15) low, near the wheel | wheel + driver's hands | 50 | Beats 7, 8 — focus steering the wheel unfelt |
| I4 | (0.0, −0.6, 1.45) high centre, slight down | driver + wheel + windshield | 35 | Beats 10, 11 — focus snatched; body steers |
| I5 | (−0.2, 0.5, 1.25) close on the wheel hub | wheel + road through windshield | 50 | Beat 13 — eyes and hands become one |

Beat → anchor map: 1 starts R1, ends R2 · 2 starts R2, ends R3 · 3 starts I1, ends I2 ·
4 starts I2, ends I2 · 5 starts I2, ends I1 · 6 starts R3, ends R4 · 7 starts I3, ends I2 ·
8 starts I3, ends I1 · 9 starts R4, ends R4 · 10 starts I4, ends I2 · 11 starts I4, ends I3 ·
12 starts R4, ends R5 · 13 starts I5, ends I1 · 14 starts R5, ends R5 · 15 starts R5, ends R5 ·
16 starts R5, ends R5 (held ~3 s final shot on the empty road).

---

## §6 — Build files (per set)

Each set is built by five files under `quad-kit/agent/target-fixation/sets/<set>/`.
Shared kit imports come from `sets.py` / `props_lib.py` / `kit2/` — the files below
contain only this film's numbers.

### Set 1 — `sets/road/`
| File | Builds |
|---|---|
| `terrain.py` | `road_gz` heightfield via `sets.ground` (240×1400, 160×700 quads, centre (0,640)); `road_detail_ground` ruts/prints; `hill_ring` (260–1700, hmax 110); `ground_mat` road + hills blends with `g1`/`g2` attrs |
| `terrain_hdri.py` | `sets.sky` kloofendal HDRI (sky_only, sun_az −50, sat 1.35); camera-branch cloud drift 1.4°/s; horizon haze mix (`_haze_mix`, `#d4d8dc`) |
| `props.py` | Fences both sides (±4.6 m, `M_post`/`M_rail`); `telegraph_line` right side; `ground_litter` pale pebbles; `grass_scatter` 1200; TREE_SPOT exclusion zone (5 m clear) |
| `lighting.py` | Sun (az sky_sun_az(−50), el 40, 8.0, `#fff2dc`, KEY_ANGLE 2.5°); `key_from_sun`; `bounce_fill` 0.4 `#fff4e4`; `haze` box + `motes`; `one_shadow_check()` |
| `composition.py` | Car track along `road_x(y)` (y −20 → 130, drift +1.8 m right by beat 16); camera anchors R1–R5; set cache tag `road_day` via `r4lib.set_cache_path` |

### Set 2 — `sets/interior/`
| File | Builds |
|---|---|
| `terrain.py` | Cabin floor/ride height (z = 0.55 m above road); seat + dashboard + door-panel geometry via `props_lib` MB builder; floor mat |
| `terrain_hdri.py` | Scrolling backdrop strip (30×8 m at y ≈ +19, Set 1 painted PNG, `image_mat`); strip scroll driver keyed to car speed; distant tree shape in the strip |
| `props.py` | Steering wheel as separate pivoted card layer (pivot at (−0.55, 0.82, 1.05)); dial faces (painted PNGs, `image_mat`); mirror + ornament card; seatbelt strip; windshield plane (`flat_mat` glass, `visible_shadow=False`) |
| `lighting.py` | Same sun as Set 1 (az sky_sun_az(−50), el 40, **35**, `#fff2dc`, 0.5° through windshield); `bounce_fill` 0.4; interior `haze` 0.012 `#fff2e0` + shaft `motes`; `one_shadow_check()` |
| `composition.py` | Camera anchors I1–I5; driver seat position (−0.55, facing +Y); windshield sight-lines (no anchor looks through the rear opening); set cache tag `interior_day` |

### Set 3 — `sets/tree/` (lives inside Set 1 at TREE_SPOT)
| File | Builds |
|---|---|
| `terrain.py` | TREE_SPOT ground patch (5 m clear radius, no grass/pebbles/fence); root mound (small `fbm` bump, 0.08 m) under the trunk |
| `terrain_hdri.py` | Nothing sky-side (tree uses Set 1's sky); records the tree's HDRI/sun azimuth so the painted shading matches Set 1 |
| `props.py` | Trunk card (2.6×0.9 m, `rick10` paint, `flatshade.card_material`); canopy as separate pivoted card layer (2.4×1.8 m, pivot at trunk top); `add_ink` 0.012/0.008 m; shadow-only twin on the ground |
| `lighting.py` | No new lights (tree takes Set 1's sun); verifies the twin's shadow direction matches `key_from_sun`; `one_shadow_check()` re-run with the tree in scene |
| `composition.py` | Jump/lurch keyframes (f61–119: pop f80–85, lurch −3.0 Y / +0.6 X f86–96, canopy whip 12°, shudder f97–119); final planted spot; anchors R2/R3/R4 framing notes |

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
