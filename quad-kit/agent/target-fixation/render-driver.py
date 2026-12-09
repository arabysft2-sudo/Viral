"""Target Fixation — render driver (Phase 5).

Blender driver: one shot (or all shots) -> PNG frames f_%04d.png
(one-based GLOBAL film frames) + faces_sNN.json + timing_sNN.json.

  blender -b -y --factory-startup -P render-driver.py -- \
      --shots-json quad-kit/agent/target-fixation/shots.json \
      --shot s01 --out dbg/s01 [--samples 8] [--pct 50] [--nocache]

Render settings (kit sets.render_settings, copied verbatim in spirit):
Cycles, seed 0, no animated seed, adaptive sampling OFF, OIDN
ACCURATE/HIGH, bounces 8/3/3/8/1/32, clamp indirect 8, no caustics,
motion blur OFF, ACES 1.3 view, look None (AgX banned), PNG 16-bit,
1080x1920, 30 fps. DOF on (7 blades, f/2.8).

Fail-fast: every film module import is checked up front; a missing module
(or a missing required function on it) aborts with a clear message naming
the module — never a silent half-built scene.

Faces: the kit's toonrig.paint_faces shells out to toonparts.py faces,
which paints the KIT's faces, not the drawer's. The drawer README says to
call draw.py faces instead, with the same jobs JSON — so this driver
collects the same face jobs (Toon.face_fp + md5 of the quantised controls)
and runs quad-kit/agent/drawer/draw.py faces. The eye-lock is verified by
faces_sNN.json: frames f205-f219 must map to the SAME face PNG key.

Cards parallel to camera (kit rule 9): the Toon rig does this itself in
Toon.pose (frame_axes). The tree/car/backdrop cards get it in the render pass:
rotation = camera-quaternion x lean/whip-quaternion, set per frame.
"""
import os, sys, json, math, time, hashlib, subprocess

FILM_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, FILM_ROOT)

# --- kit paths (SKILL.md §2: /opt/cartoon-kit symlink on CI; KIT_ROOT env) ---
for _r in [os.environ.get("KIT_ROOT"), "/opt/cartoon-kit",
           os.path.abspath(os.path.join(FILM_ROOT, "..", "..", "rick-style-short", "kit"))]:
    if not _r:
        continue
    for _sub in ("", "rick-match",
                 os.path.join("rick-match", "stories", "01-salted-cows"),
                 os.path.join("rick-match", "stories", "01-salted-cows", "rig"),
                 os.path.join("rick-match", "stories", "01-salted-cows", "cow3d"),
                 os.path.join("rick-match", "kit2")):
        _p = os.path.join(_r, _sub)
        if os.path.isdir(_p) and _p not in sys.path:
            sys.path.insert(0, _p)

# --- fail-fast module check -----------------------------------------------
NEED = {"terrain": ["verify_assets", "build_road_ground", "build_cabin_shell", "build_tree_patch"],
        "terrain_hdri": ["build_sky", "build_backdrop_strip", "scroll_strip"],
        "props": ["build_road_dressing", "build_wheel", "build_dials_mirror",
                  "build_windshield", "build_tree_cards", "build_car"],
        "lighting": ["build_road_light", "build_interior_light"],
        "composition": ["build_sets", "ease_cam", "ANCHORS"],
        "looks": ["paint_all", "card_material", "CAR_RED"],
        "mesh": ["card_plane", "shadow_twin"],
        "rig": ["build_driver", "Eyes"],
        "anim": ["apply_driver_pose", "apply_tree", "apply_car",
                 "pose_for_frame", "car_track_fn", "apply_backdrop",
                 "install_wheel_grabs"]}
_missing = []
_mods = {}
for _name, _attrs in NEED.items():
    try:
        _m = __import__(_name)
    except ImportError as _e:
        _missing.append("%s (import failed: %s)" % (_name, _e))
        continue
    for _a in _attrs:
        if not hasattr(_m, _a):
            _missing.append("%s.%s (attribute missing)" % (_name, _a))
    _mods[_name] = _m
if _missing:
    raise SystemExit("render-driver: MISSING FILM MODULES — refusing to render:\n  "
                     + "\n  ".join(_missing)
                     + "\nFix the module (or the kit link /opt/cartoon-kit) and re-run.")
terrain = _mods["terrain"]
terrain_hdri = _mods["terrain_hdri"]
props = _mods["props"]
lighting = _mods["lighting"]
composition = _mods["composition"]
looks = _mods["looks"]
mesh = _mods["mesh"]
rig = _mods["rig"]
anim = _mods["anim"]

import bpy
from mathutils import Vector, Quaternion
try:
    import sets as S
    import toonrig as TR
    from shotlib import EaseCam
except ImportError as _e:
    raise SystemExit("render-driver: kit helper missing (%s); "
                     "link /opt/cartoon-kit at the kit root (SKILL.md §2)" % _e)

FPS = 30
W, H = 1080, 1920

a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(k, d=None):
    return a[a.index(k) + 1] if k in a else d


def parse_shots(spec, n_shots=16):
    """--shot: all | s01 | s01,s03 | s02-s05."""
    if spec in (None, "all"):
        return list(range(1, n_shots + 1))
    out = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part and part.startswith("s"):
            lo, hi = part.split("-")
            out += list(range(int(lo[1:]), int(hi[1:]) + 1))
        elif part.startswith("s"):
            out.append(int(part[1:]))
        else:
            out.append(int(part))
    return sorted(set(out))


SHOTS_JSON = os.path.abspath(arg("--shots-json", os.path.join(FILM_ROOT, "shots.json")))
SHOT_SPEC = arg("--shot", "all")
OUT = os.path.abspath(arg("--out", os.path.join(FILM_ROOT, "dbg", "test")))
SPP = int(arg("--samples", "32"))
PCT = int(arg("--pct", "100"))
NOCACHE = "--nocache" in a
CARDS_DIR = os.path.abspath(arg("--cards-dir", os.path.join(FILM_ROOT, "cards")))
ASSETS_DIR = os.path.abspath(arg("--assets-dir", os.path.join(
    FILM_ROOT, "..", "..", "rick-style-short", "kit", "rick-match", "assets")))
DRAWER = os.path.abspath(os.path.join(FILM_ROOT, "..", "drawer", "draw.py"))

if not os.path.exists(SHOTS_JSON):
    raise SystemExit("render-driver: shots.json not found: %s" % SHOTS_JSON)
DOC = json.load(open(SHOTS_JSON, encoding="utf-8"))
SHOTS = {s["n"]: s for s in DOC["shots"]}
WANT = parse_shots(SHOT_SPEC, len(DOC["shots"]))
os.makedirs(OUT, exist_ok=True)


def log(*x):
    print("[render-driver]", *x, flush=True)


def paint_faces_drawer(toon, frames, cards_dir):
    """Per-frame face PNGs via the DRAWER (not the kit's toonparts.py).
    Same jobs JSON as toonrig.paint_faces (role/key/fp/R, md5 of the
    quantised face controls), run through draw.py faces. Returns
    {(name, f): png}. The eye-lock check reads this back: f205-f219 must
    share one face key."""
    jobs, out = [], {}
    for f in frames:
        fp = toon.face_fp(f)
        q = {k: (round(v / 0.02) * 0.02 if isinstance(v, float) else v)
             for k, v in sorted(fp.items())}
        q["_v"] = TR.MOUTH_V
        key = hashlib.md5(json.dumps(q, sort_keys=True).encode()).hexdigest()[:14]
        jobs.append(dict(role=toon.role, key=key, fp=q, R=toon.R))
        out[(toon.name, f)] = os.path.join(cards_dir, "faces", toon.role, key + ".png")
    jp = os.path.join(cards_dir, "faces", "_jobs_%d.json" % os.getpid())
    os.makedirs(os.path.dirname(jp), exist_ok=True)
    json.dump(jobs, open(jp, "w"))
    if not os.path.exists(DRAWER):
        raise SystemExit("render-driver: drawer not found: %s" % DRAWER)
    subprocess.run([sys.executable, "-I", DRAWER, "faces", jp,
                    "--out", cards_dir, "-j", "8"], check=True)
    return out


def render_shot(n):
    shot = SHOTS[n]
    tag = "s%02d" % n
    t0 = time.time()
    log("shot %s f%d-f%d (%d f) set=%s spp=%d pct=%d" %
        (tag, shot["start"], shot["end"], shot["frames"], shot["set"], SPP, PCT))
    frames = list(range(shot["start"], shot["end"] + 1))
    fr = arg("--frames")
    if fr:
        frames = [f for part in fr.split(",")
                  for f in (range(int(part.split("-")[0]), int(part.split("-")[1]) + 1)
                            if "-" in part else [int(part)])]
        frames = [f for f in frames if shot["start"] <= f <= shot["end"]]
    cam = bpy.context.scene.camera
    ease = composition.ease_cam(shot)
    ease.key_camera(cam, frames)

    # --- keying pass: acting + tree + car (no rendering yet) ---
    for f in frames:
        pose = anim.pose_for_frame(shot, f, DOC)
        anim.apply_driver_pose(TOON, pose, f)
        tr = pose["tree"]
        anim.apply_tree(TREE, (tr["x"], tr["y"], tr["scale"]), (tr["canopy_deg"], 0.0), f,
                        squash=tr["squash"])
        wheel = pose["wheel_deg"]
        lean = pose["toon"]["lean"]
        dust = 1.0 if shot["set"] == "road" else 0.3
        if n == 16 and f >= 1102:
            dust = 0.2  # dust settling behind the car in the held final
        anim.apply_car(CAR, wheel, lean, dust, f)
        if shot["set"] == "interior":
            _cx, cy = CAR["track_fn"](f)
            anim.apply_backdrop(BACKDROP, cy, f)
    # --- solve + eye-lock + faces ---
    TOON.solve(frames)
    # eye-lock only belongs to the shot that contains it (S04, f205-f219);
    # the lock is recorded once and re-asserted after solve(), never per shot.
    lock_f0, lock_f1 = DOC["eye_lock"]["frames"]
    if shot["start"] <= lock_f0 and lock_f1 <= shot["end"]:
        TOON.eyes.lock(lock_f0, lock_f1)
        n_locked = TOON.eyes.apply_lock()
        log("shot %s: eye-lock re-asserted on %d frames (f%d-f%d)" %
            (tag, n_locked, lock_f0, lock_f1))
    face_map = paint_faces_drawer(TOON, frames, CARDS_DIR)

    # --- render pass ---
    sc = bpy.context.scene
    per_frame_s = []
    for f in frames:
        ft0 = time.time()
        sc.frame_set(f)
        loc, look, lens = ease.at(f)
        cam.location = loc
        cam.rotation_quaternion = (Vector(look) - Vector(loc)).to_track_quat("-Z", "Y")
        cam.data.lens = lens
        q_cam = cam.rotation_quaternion
        # cards parallel to camera (kit rule 9), lean/whip folded in
        TREE["trunk"].rotation_quaternion = q_cam
        TREE["canopy_pivot"].rotation_quaternion = q_cam @ Quaternion(
            (1, 0, 0), math.radians(TREE.get("canopy_deg", {}).get(f, 0.0)))
        CAR["body"].rotation_quaternion = q_cam @ Quaternion(
            (0, 1, 0), math.radians(CAR.get("lean_deg", {}).get(f, 0.0)))
        # steering wheel: parallel to camera (kit rule 9) with the steering
        # angle folded in as a local-Z spin, so the f131-151 yank and the
        # f432-446 / f695-712 turns actually animate. Nothing keyed this
        # pivot before the fix round — the wheel card sat edge-on and never
        # turned. WHEEL_DEG is built once below from shots.json (pure python).
        WHEEL["pivot"].rotation_quaternion = q_cam @ Quaternion(
            (0, 0, 1), math.radians(WHEEL_DEG.get(f, 0.0)))
        # backdrop strip: parallel to camera (kit rule 9), same as TREE/CAR/
        # WHEEL. FIX ROUND 3: no rotation was ever set on the strip, so it
        # sat in its build orientation and never faced the camera; and
        # scroll_strip keeps it fixed 18 m ahead of the windshield with its
        # scale keyed to the distance travelled (see terrain_hdri.py).
        BACKDROP["strip"].rotation_quaternion = q_cam
        TOON.pose(f, face_png=face_map.get((TOON.name, f)))
        # B1: write_still does NOT expand the #### placeholder, so a single
        # filepath set once made all 12 renders overwrite one file (run
        # 48410860011 test previews held 1 frame, not 12). Set the filepath
        # per frame with the global frame number, matching the workflow's
        # copy loop and ffmpeg -start_number.
        sc.render.filepath = os.path.join(OUT, "f_%04d.png" % f)
        bpy.ops.render.render(write_still=True)
        per_frame_s.append(round(time.time() - ft0, 2))
    faces_out = {str(f): face_map.get((TOON.name, f)) for f in frames}
    json.dump({"shot": tag, "frames": frames, "faces": faces_out},
              open(os.path.join(OUT, "faces_%s.json" % tag), "w"), indent=1)
    json.dump({"shot": tag, "frames": frames, "seconds_per_frame": per_frame_s,
               "total_s": round(time.time() - t0, 1),
               "samples": SPP, "pct": PCT},
              open(os.path.join(OUT, "timing_%s.json" % tag), "w"), indent=1)
    log("shot %s done: %d frames in %.1fs" % (tag, len(frames), time.time() - t0))


# --- scene ---------------------------------------------------------------
bpy.ops.wm.read_factory_settings(use_empty=True)
SETS = composition.build_sets(nocache=NOCACHE, cards_dir=CARDS_DIR, assets_dir=ASSETS_DIR)
TREE = SETS["tree"]
CAR = SETS["car"]
WHEEL = SETS["interior"]["wheel"]
BACKDROP = SETS["backdrop"]
CAR["track_fn"] = anim.car_track_fn(DOC["car_track"])
CAR["dust_obj"] = SETS["dust"]["motes"]
S.render_settings(SPP)
sc = bpy.context.scene
sc.render.resolution_percentage = PCT
sc.render.fps = FPS
sc.frame_start = 1
sc.frame_end = DOC["total_frames"]
try:
    import kit_config as KC
    log("view:", KC.apply_view(sc, exposure=0))
    KC.apply_device(sc)
except ImportError:
    sc.view_settings.view_transform = "ACES 1.3"
    sc.view_settings.look = "None"
    if "agx" in sc.view_settings.view_transform.lower():
        raise SystemExit("render-driver: AgX is banned on this channel")
# Cycles flicker lock (also set by render_settings — asserted here so a kit
# drift can never silently re-enable boil):
assert sc.cycles.seed == 0 and not sc.cycles.use_animated_seed
assert not sc.cycles.use_adaptive_sampling
assert sc.cycles.denoiser == "OPENIMAGEDENOISE"
assert sc.render.image_settings.file_format == "PNG"
assert sc.render.image_settings.color_depth == "16"

cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.sensor_fit = "AUTO"
cam.data.sensor_width = 36.0
cam.data.clip_start = 0.03
cam.data.clip_end = 400
cam.rotation_mode = "QUATERNION"
cam.data.dof.use_dof = True
cam.data.dof.aperture_blades = 7
cam.data.dof.aperture_fstop = 2.8

TOON = rig.build_driver(cam=cam, key=SETS["key"], cards_dir=CARDS_DIR)
log("driver built: br_guy, cards %s" % CARDS_DIR)
# Wheel through-line (fix round): one steering angle per film frame, from
# shots.json via pose_for_frame (pure python, no bpy). The render pass spins
# the steering-wheel pivot from it, and the toon's hands track the rim
# through the kit grab system (anim.install_wheel_grabs).
WHEEL_DEG = {}
for _s in DOC["shots"]:
    for _f in range(_s["start"], _s["end"] + 1):
        WHEEL_DEG[_f] = anim.pose_for_frame(_s, _f, DOC)["wheel_deg"]
anim.install_wheel_grabs(TOON, WHEEL_DEG)
log("wheel grabs installed: %d frames, deg range %s..%s" %
    (len(WHEEL_DEG), min(WHEEL_DEG.values()), max(WHEEL_DEG.values())))
log("rendering shots %s -> %s" % (WANT, OUT))
for n in WANT:
    render_shot(n)
log("ALL DONE")
