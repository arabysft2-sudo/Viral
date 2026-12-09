# Target Fixation — render/ (Phase 5)

What each file is and how the workflow uses it. Film root is
`quad-kit/agent/target-fixation/`; this folder is `render/` under it.
`shots.json`, `render-driver.py` and `assets.txt` ALSO live at the film
root — the workflow reads them there, not from `render/`. The two copies
are identical; if they ever differ, the film-root copy wins and the
mismatch must be reported, not silently fixed.

## Files

| File | What it is | Used by |
|---|---|---|
| `shots.json` | Machine-readable 16-shot plan: frame ranges, EaseCam keys (frame, loc, look, lens), moves (kind, speed, ease ≥ 15 f), acting keys (sorted by frame), car track, tree jump, eye-lock f205–f219, sets (road at (0,0), interior at (600,0)). Total 1192 frames, slices `final-s01`…`final-s16`. | render driver (`--shots-json`), workflow (shot list / chunking) |
| `render-driver.py` | Blender driver. Builds the sets (`composition.build_sets`), the driver rig (`rig.build_driver`), keys acting/tree/car per frame from `shots.json`, solves the Toon, re-asserts the eye-lock after `solve()`, paints per-frame faces via the drawer, renders PNG 16-bit `f_%04d.png` (one-based global frames), writes `faces_sNN.json` + `timing_sNN.json`. Cycles seed 0, no animated seed, adaptive sampling off, OIDN, ACES 1.3. Fails fast with a clear message if a film module is missing. | render job (Blender 5.3, `-P render-driver.py -- …`) |
| `assets.txt` | Poly Haven fetch list, `<kind>:<id>` lines. Every ID is kit-verified (see the file's header). Must include `model:grass_medium_01` (required by `terrain.verify_assets` alongside `grass_bermuda_01`). | prep job (fetch) + `terrain.verify_assets` at build time |
| `render-workflow.yml` | The GitHub Actions workflow, **prepared locally only**. DO NOT push via the API (the token has no workflow scope — it 403s). Upload via the GitHub web editor to `.github/workflows/target-fixation-render.yml`. | coordinator (manual upload) |
| `target-fixation-render.yml` | Identical copy of `render-workflow.yml` (same content, workflow file name). One of the two is what gets uploaded; both are kept so the name is never the thing that blocks the run. | coordinator (manual upload) |

## The 9 film-root build modules (siblings of this folder)

`terrain.py`, `terrain_hdri.py`, `props.py`, `lighting.py`,
`composition.py`, `looks.py`, `mesh.py`, `rig.py`, `anim.py` — see
`shots.md` and each module's docstring for the kit helper each call is
grounded in. They run inside Blender only (`bpy` is unavailable locally);
they pass `python3 -m py_compile` (syntax) but cannot be executed locally.

## Workflow shape (see the yml)

`prep` → `render` → `stitch`.

- **prep**: runs the drawer on Actions (`draw.py parts
  characters/specs/br_guy.json --out quad-kit/agent/target-fixation/cards`),
  verifies `cards/parts/br_guy/body.png` + `faces/shock.png`, then
  fail-fast checks the film-root files exist.
- **render**: one job per shot (max-parallel 20). Test mode renders preview
  frames per shot at pct 50 / spp 8 → artifacts `test-sNN`. Final mode
  renders full slices at pct 100 / spp 32, chunked to ≤ 40 frames,
  per-shot gates before encoding, identical ffmpeg encode line for every
  slice (`libx264 -preset medium -crf 10 -pix_fmt yuv420p -g 30`) →
  artifacts exactly `final-s01`…`final-s16`.
- **stitch**: downloads the 16 slice artifacts and concatenates them with
  the assembler (`assemble.py`, lossless concat, voice untouched at
  -14 LUFS, Cairo Black captions at ~70%).

## Local checks (before pushing)

```sh
python3 -m py_compile terrain.py terrain_hdri.py props.py lighting.py \
  composition.py looks.py mesh.py rig.py anim.py render/render-driver.py
python3 -c "import yaml; yaml.safe_load(open('render/render-workflow.yml'))"
python3 /tmp/build_shots.py   # regenerates shots.json + shots.md from one spec
```
