"""Drawer test (Redrawn, 2026-12-09): our drawn character cards on the kit's own rig, in the kit's smoke-test world.

The kit's smoke world (quad-kit/ci/smoke_scene.py: kit render settings, HDRI sky, one key sun + bounce fill, Poly Haven
ground), with 2-3 of OUR characters hung on the kit's UNCHANGED rig (stories/01-salted-cows/rig/toonrig.py, class Toon):
the rig only gets told where our parts live (toonrig.HERE -> the drawer's output dir, which holds parts/<role>/...).
Faces are painted per frame by our drawer (draw.py faces, the rig's face-job format) outside Blender.
Renders a few stills (camera locked per still) so the cards are seen lit, with the rig's sun-facing shadow proxies.

blender -b -y --factory-startup -P blender_test.py -- --parts DRAWER_OUT --out DIR [--pct 25] [--samples 16]
        [--roles tycoon,br_maya,blind5_mo] [--python python3] [--close 50]"""
import bpy, sys, os, math, json, time, glob, hashlib, subprocess
from mathutils import Vector

KIT = os.environ.get("KIT_ROOT", "/opt/cartoon-kit")
RM = os.path.join(KIT, "rick-match"); ST = os.path.join(RM, "stories", "01-salted-cows")
for p in (KIT, RM, ST, os.path.join(ST, "cow3d"), os.path.join(RM, "kit2"), os.path.join(ST, "rig")):
    if p not in sys.path: sys.path.insert(0, p)
import kit_config as KC
import sets as S
import toonrig as TR
HERE = os.path.dirname(os.path.abspath(__file__))

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def arg(k, d): return argv[argv.index(k) + 1] if k in argv else d
PARTS = os.path.abspath(arg("--parts", "drawer_out")); OUT = os.path.abspath(arg("--out", "out"))
PCT = int(arg("--pct", "25")); SPP = int(arg("--samples", "16")); PY = arg("--python", "python3")
ROLES = arg("--roles", "tycoon,br_maya,blind5_mo").split(","); CLOSE = int(arg("--close", "0"))
os.makedirs(OUT, exist_ok=True)
T0 = time.time()

TR.HERE = PARTS    # the ONLY change: where the rig reads parts/<role>/ (our drawer's output), rig code untouched

# ---------------------------------------------------------------- the smoke world (same recipe as quad-kit/ci/smoke_scene.py)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
S.render_settings(samples=SPP, w=KC.RES[0], h=KC.RES[1])
view = KC.apply_view(sc); device = KC.apply_device(sc)
sc.render.resolution_percentage = PCT; sc.render.fps = KC.FPS
hdr = sorted(glob.glob(os.path.join(KC.ASSETS, "dl_hdri", "kloofendal_48d_partly_cloudy_puresky_*.hdr")))
assert hdr, "HDRI missing: run scripts/polyhaven.py get hdri:kloofendal_48d_partly_cloudy_puresky"
S.sky(os.path.basename(hdr[0]), strength=1.0, sun_az=210.0)
key_sun = S.sun(S.sky_sun_az(210.0), 32.0, 4.5, "#fff0d8", angle=S.KEY_ANGLE, name="key_sun")
S.bounce_fill(key_sun, 0.4)
S.one_shadow_check()
gm = S.ground_mat("smoke_ground", [("sparse_grass", "#6f7a45", 1.6, 0.35), ("park_dirt", "#8a7456", 1.3, 0.35)])
def hf(x, y): return 0.25 * S.fbm(x, y, s=0.06, oct=3) * min(1.0, (abs(x) + abs(y)) / 6.0)
def g1(x, y): return 0.5 + 0.5 * math.sin(x * 0.21 + 0.6) * math.cos(y * 0.17)
S.ground("smoke_ground", (70.0, 70.0), (90, 90), hf, gm, attrs={"g1": g1}, center=(0.0, 12.0))
key = S.key_from_sun(key_sun, 60.0, (0, 0, 1))     # the cards' light key (flatshade side lighting follows the sun)

cd = bpy.data.cameras.new("cam"); cam = S.link(bpy.data.objects.new("cam", cd)); sc.camera = cam
cd.sensor_fit = "AUTO"; cd.sensor_width = 36.0; cd.clip_start = 0.05; cd.clip_end = 3000
cd.dof.use_dof = False; cam.rotation_mode = "QUATERNION"
def set_cam(loc, aim, lens):
    cam.location = Vector(loc); cam.rotation_quaternion = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y"); cd.lens = lens
    bpy.context.view_layer.update()

# ---------------------------------------------------------------- our characters on the kit rig
H = {"tycoon": 1.86, "br_maya": 1.78, "blind5_mo": 1.62, "dotty": 1.15, "pip": 1.2}
xs = [-0.95, 0.0, 0.95][:len(ROLES)] if len(ROLES) == 3 else [(-0.55 + 1.1 * i) for i in range(len(ROLES))]
toons = []
for i, (role, x) in enumerate(zip(ROLES, xs)):
    assert os.path.exists(os.path.join(PARTS, "parts", role, "meta.json")), "no parts for " + role
    P = Vector((x, 0.15 * (i % 2), hf(x, 0.0)))
    t = TR.Toon(role, role, H.get(role, 1.75), key, cam, seed=7 + 11 * i, root=(lambda f, P=P: P))
    toons.append(t)
NF = 40
# a little acting so the stills differ: a grin, a talk shape, a turn of the head, a blink lands on its own
acts = [
    [(1, dict(mo_smile=0.2)), (12, dict(mo_smile=0.75, brow=0.3, tilt=-6, aRx=0.9, aRy=2.9)), (26, dict(mo_open=0.6, mo_wide=1.05, mo_teeth=0.8, brow_lift=0.5, lean=4)), (38, dict(mo_open=0.0, mo_smile=0.3))],
    [(1, dict(mo_smile=0.05)), (12, dict(look=0.8, brow=-0.5, mo_smile=-0.2)), (26, dict(look=-0.6, eo=1.0, ew=1.0, mo_open=0.5, mo_wide=0.6, hop=0.05)), (38, dict(look=0.0, eo=0.8, ew=0.0))],
    [(1, dict(mo_smile=0.3)), (12, dict(mo_open=0.85, mo_smile=0.8, arc=0.8, eo=0.0, mo_teeth=1.0, aLx=-1.0, aLy=3.0)), (26, dict(mo_open=0.0, mo_smile=0.4, eo=0.8, arc=0.0, tilt=8)), (38, dict(mo_smile=0.2))],
]
for t, ac in zip(toons, acts):
    for f, kv in ac: t.key(f, **kv)
frames = list(range(1, NF + 1))
for t in toons: t.solve(frames)

# ---------------------------------------------------------------- faces: same job/key format as toonrig.paint_faces, painted by our drawer
STILLS = [(8, "wide"), (20, "wide_left"), (32, "three_quarter")]
need = sorted({f for f, _ in STILLS})
jobs = []; FACE = {}
for t in toons:
    for f in need:
        fp = t.face_fp(f); q = {k: (round(v / 0.02) * 0.02 if isinstance(v, float) else v) for k, v in sorted(fp.items())}
        q["_v"] = TR.MOUTH_V
        k_ = hashlib.md5(json.dumps(q, sort_keys=True).encode()).hexdigest()[:14]
        jobs.append(dict(role=t.role, key=k_, fp=q, R=t.R)); FACE[(t.name, f)] = os.path.join(PARTS, "faces", t.role, k_ + ".png")
jp = os.path.join(OUT, "face_jobs.json"); json.dump(jobs, open(jp, "w"))
subprocess.run([PY, os.path.join(HERE, "draw.py"), "faces", jp, "--out", PARTS, "-j", "4"], check=True)

# ---------------------------------------------------------------- stills
CAMS = {
    "wide": ((0.0, -5.6, 1.25), (0.0, 0.0, 1.0), 30.0),
    "wide_left": ((-1.6, -5.2, 1.5), (0.0, 0.1, 0.95), 30.0),
    "three_quarter": ((2.6, -4.4, 1.05), (0.0, 0.2, 1.05), 32.0),
    "close": ((0.35, -2.4, 1.45), (0.0, 0.0, 1.45), 38.0),
}
TIM = {}
def still(f, view_, pct, name):
    sc.render.resolution_percentage = pct
    sc.frame_set(f); set_cam(*CAMS[view_])
    for t in toons: t.pose(f, FACE[(t.name, f)])
    bpy.context.view_layer.update()
    p = os.path.join(OUT, name); sc.render.filepath = p
    t0 = time.time(); bpy.ops.render.render(write_still=True); TIM[name] = round(time.time() - t0, 1)
    print("DRAWER still", name, TIM[name], "s", flush=True)
for f, v in STILLS: still(f, v, PCT, "still_%s_f%02d_p%d.png" % (v, f, PCT))
if CLOSE:
    still(20, "close", CLOSE, "still_close_f20_p%d.png" % CLOSE)
json.dump(dict(timings=TIM, view=view, device=device, spp=SPP, roles=ROLES, total_s=round(time.time() - T0, 1)), open(os.path.join(OUT, "drawer_test.json"), "w"), indent=1)
print("DRAWER DONE", json.dumps(TIM), flush=True)
