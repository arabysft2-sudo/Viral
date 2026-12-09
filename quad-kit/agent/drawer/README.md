# Character card drawer

Turns one of Araby's character specs (`characters/specs/*.json`) into loose, hand-drawn 2D character cards in the exact
parts format the Cartoon Shorts Kit's rig loads (`quad-kit/rick-style-short/kit/rick-match/stories/01-salted-cows/rig/toonrig.py`, class `Toon`).
Drawn from scratch from each spec and its `_doc` (no kit character art is copied, traced or reused; the kit's Salted Cows
parts were only studied for format and style).

Python 3 + numpy, Pillow, scipy (`pip install -r requirements.txt`). Deterministic: every wobble and speckle is seeded from
the spec id (+ `hair.seed`), so the same spec always draws the same card.

```
python draw.py parts characters/specs/*.json --out OUT [-j 4] [--presets all|neutral]
python draw.py faces JOBS.json --out OUT [-j 8]          # the rig's per-frame face jobs (same JSON as toonparts.py faces)
python draw.py card characters/specs/boss.json --out OUT   # whole card, assembled (preview)
python sheet.py OUT sheet.jpg [--roles a,b] [--cols 9] [--scale 0.42] [--faces neutral,v_A,blink]
```

## Output (per character) = the kit's `rig/parts/<role>/`

| file | canvas (R = 160 px per head unit) | anchor | rig bone |
|---|---|---|---|
| `body.png` + `body_n.png` | 6R x 5R = 960x800 | head centre at (3R, -0.35R) | spine (pivot at the hips) |
| `head.png` + `head_n.png` | 4R x 4R = 640x640 | head centre at the canvas centre | head (pivot at the neck) |
| `hat.png` + `hat_n.png` (if a hat) | 4.6R x 5.4R = 736x864 | head centre at (2.3R, 3.7R) | hat (pivot at the head top, spring lag) |
| `tails.png` + `tails_n.png` (coats only) | same as body | same as body | tails grid, hung behind the legs, swings |
| `meta.json` | | | `role R geom has_hat has_tails colors head_c hat body coat_kind` (+ `drawer` extras) |
| `faces/*.png` | 640x640 head canvas | | presets: neutral, blink, smile, laugh, shock, angry, worried, look_l/r, visemes v_rest v_A v_E v_I v_O v_U v_MBP v_FV |
| `spec.json` | | | the source spec (so `faces` can paint per-frame faces) |
| `props/*.png` | | | spec props drawn as separate cards (cane, saw, teacup, newspaper, marble); not used by the rig |

`*_n.png` are tangent-space OpenGL normal maps made the kit's way (blurred silhouette bump). `geom` is the rig's rest
skeleton in head units (head centre 0,0, y down): body half-width from `torso.body.W`/build, torso height from `H`, feet from
`limbs.legLen`. Arms and legs are not painted: the rig draws them as ink strokes with ink ball hands and feet.

Faces: the rig keys face controls per frame (`eo ew arc look brow brow_lift mo_open mo_smile mo_wide mo_asym mo_teeth red sweat
vein`) and `toonrig.paint_faces` writes face jobs keyed by an md5 of the quantised controls. `draw.py faces` takes those
jobs and paints them for our characters into `OUT/faces/<role>/<key>.png` (eyes, brows, mouth, cheeks, facial hair,
glasses; the beard and moustache move with the mouth). To use the rig unchanged, point it at the drawer's output:
`toonrig.HERE = OUT` (it reads `HERE/parts/<role>`), and call `draw.py faces` instead of `toonparts.py faces`
(see `blender_test.py`).

## Test

`.github/workflows/drawer-test.yml` (manual): draws all 52 cards + contact sheet on ubuntu, then `blender_test.py`
hangs 2-3 of them on the kit rig in the kit smoke world and renders stills at 25% (+ a 50% close-up).
