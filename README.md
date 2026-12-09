# Viral

Cartoon shorts pipeline built on Mr Quad's Cartoon Shorts Kit (Blender 5.3), adapted for our channel.

Rules
- Full kit style: hand-drawn 2D character cards inside a real-lit Poly Haven Blender world.
- Our own stories and characters only. Never the Salted Cows characters, story or art.
- 1080x1920, 30 fps, ACES 1.3 (AgX banned).
- Voice untouched at -14 LUFS, no music, light CC0 SFX only.
- Captions: Cairo Black, white, thin black outline, no box, ~70% from top, 1-2 words, never on faces or key props.
- All rendering on GitHub Actions. Nothing is published from this repo.
- Agents work on their own branch (agent/<name>), never push to main.

Layout
- quad-kit/                 the kit (skill, references, kit code, tools)
- quad-kit/tools/           gates: motion_check, camera_measure + camera_gate, shimmer, cuts
- quad-kit/ci/              CI smoke scene and render estimate
- .github/workflows/        quad-kit-smoke.yml (CPU smoke test + timing)
