# Phase 4 — Characters — Target Fixation Short

- Format: 1080x1920, 30 fps, ACES 1.3 only. Total 1192 frames (39.73 s voice, 116 words).
- Source: voice `hady-raie-b28o4shpw.wav`, `words.json`, `script.txt` (Phase 1, branch `agent/roro`).
- Method: the Viral repo method (`quad-kit/rick-style-short/SKILL.md`); 52 character specs in `characters/specs/` plus the drawing rule — draw a new character only if the 52 are not enough.
- No music; light CC0 SFX only. No blue bean characters (araby's no-blue meant the blue characters, not every blue).
- Exactly three cast items. No extras.

## 1. Driver — spec `br_guy` (read verbatim from `characters/specs/br_guy.json`)

Spec as read, exactly:

- `id`: `br_guy`, `name`: `Cal`.
- `_doc`: "Cal, the guy Maya grabs by the collar: average build, messy brown hair, a rust-red flannel shirt with a big pointed collar under an open navy work jacket with lapels, a dark backpack strap, dark trousers; unshaven after nine days."
- `head`: `{}` (defaults). `face`: `eyeSize` 1.0, `browThick` 1.38, `mouthSize` 1.05.
- `hair`: style `messy`, colour `brown`, `seed` 7.
- `facialHair`: kind `stubble`, colour `dark`.
- `hat`: kind `none` — bare head.
- `torso.body`: build `medium`, `W` 0.82, `H` 0.93, `band` 0.1. `trousers`: `#33303a`.
- `torso.outfit.layers`:
  - shirt: colour `#9a3b2c` (rust red), collar `point`, `collarW` 0.55, `placket` true, tartan pattern colour `#6e2a22`, `every` 0.2;
  - jacket: colour `#2c3a5c` (navy), `lapels` true, `buttons` 0, `tip` 0.3, `openW` 0.5, speckle pattern colour `#243050`;
  - pocket: `x` -0.55, `y` 0.3, `w` 0.24, `h` 0.07, colour `#232f4c`.
- `limbs`: `legLen` 1.3, `armLen` 0.95, `width` 0.058, `handR` 0.06.
- `hide`: `[]`.
- What it does NOT have: no hat, no glasses, no props entry in the spec (the `_doc` line mentions a dark backpack strap, but the JSON defines no strap or prop — the drawn card carries none unless one is added as a new spec entry), no coat/tails.

Why it fits: an ordinary guy — average/medium build, everyday clothes, unshaven stubble — not a hero, not a caricature. Bare head (hat: none) gives clean fast head snaps and clean close framing in beats 3–5, with nothing to lag, spring, or occlude the eyes. Colours read against desert, asphalt, and sky and contrast with tree-green: the rust-red shirt (`#9a3b2c`) sits opposite the green canopy, the navy jacket (`#2c3a5c`) holds against pale sky and sand, dark trousers (`#33303a`) anchor against the road.

Drawer hookup (`quad-kit/agent/drawer/`, see its README):

- `python draw.py parts characters/specs/br_guy.json --out quad-kit/agent/target-fixation/cards`
- Output per character: `body.png` + `body_n.png` (960x800), `head.png` + `head_n.png` (640x640), `meta.json`, `faces/*.png`, `spec.json`. Arms and legs are not painted: the rig draws them as ink strokes with ink ball hands and feet.
- Face presets the drawer provides: `neutral, blink, smile, laugh, shock, angry, worried, look_l/r`.
- Visemes the drawer provides: `v_rest, v_A, v_E, v_I, v_O, v_U, v_MBP, v_FV`.
- Per-frame faces via `python draw.py faces JOBS.json --out quad-kit/agent/target-fixation/cards`.

The driver never speaks. The voiceover is narration only, so the mouth is expression-only — never lip-synced; the visemes above are not used for speech in this film. Acting is eyes, brows, head snaps, and hands on the wheel.

Fallback spec: none named. The other specs read for this role do not plausibly fit (cyclist woman with headband and yellow jersey; top-hat passenger with teacup; hickory-hat engineer with a saw; old man with white horseshoe hair, walrus moustache, and round glasses; stout older bearded man in a forest-green coat). The fallback is to be decided from the specs — not invented here.

## 2. Tree — hero hand-drawn card

- One hero tree, 4.4 m tall (2.6 m trunk + 1.8 m canopy above the pivot), drawn as a hand-drawn 2D card in the same loose hand-drawn style as the driver.
- Two layers: trunk layer plus a separate canopy layer. The canopy shakes while the trunk stays planted — the shake is the tree's acting.
- A shadow-only twin card (silhouette, no ink detail) for the tree's shadow on the road.
- Jump key in beat 2: the tree jumps in front of the driver on the words «شجرة نطت» (f80–96 in `words.json`).
- No face, no mouth, no limbs. Expression is motion only: stillness, shake, jump, lean.

## 3. Car — hero hand-drawn card

- One hero car, hand-drawn 2D card.
- Exterior: body RED — do not use blue, do not invent another colour. Four spinning wheel layers (one per wheel, spun by hand key). Windows as separate painted panes.
- Interior: dashboard, seat, door panel as separate cards.
- Windshield glass: transmission, no ink — the driver and the road read through it.
- Steering wheel: a separate pivoted card layer, so it can turn under the driver's hands.
- Framing: the interior is framed low (bottom 25% of frame) so captions fall on the dashboard, never on the driver's face.
- No face, no mouth. Expression is lean vs holding the line: body roll and wheel angle carry the acting.

## Critical acting detail — beat 4, the eye-lock

- Verified from `words.json`: the lock is the word «اتسمرت» — 6.80–7.25 s, frames f205–f219 exactly (phrase «عينه اتسمرت عليها» runs f197–231).
- During f205–f219 the driver's eyes do not move and do not blink. The look control is frozen; the blink suspension must be keyed off by hand for the lock and restored after it.
- Do not "fix" the stillness. The still eyes are the gag — the whole phenomenon is in that frozen look.

## Unpinned items (stated honestly, not decided here)

- Car body is RED per the approved reference; no other body colour is set.
- The seated driving pose is hand-keyed, not taken from any existing pose.
- Hands-on-wheel is wheel-first: the wheel's pivot rotates per frame from `wheel_deg`
  (`render-driver.py`), and the hands follow the rim via `toon.grab` — `anim.install_wheel_grabs()`
  installs per-hand grab targets on the rim (10 o'clock L, 2 o'clock R, rotating with
  `wheel_deg`), blended by the `gL`/`gR` channels in `shots.json` (default 1.0; S16
  gL 0.0 / gR 1.0 = one hand on the wheel). The pivot drives the hands, not the other
  way round.
