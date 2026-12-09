"""Target Fixation — anim.py (Phase 5).

Per-frame acting application. Kit channels used (rig/toonrig.py DEF):
  lean, tilt, hdx, hdy, look, eo, brow, brow_lift, mo_open, mo_smile —
  keyed via toon.key(f, ...) then baked by toon.solve(frames).
  Face changes snap over the last ~3-4 frames before a key (snap_interp,
  FAST_T) — never melt. The driver never speaks (narration only), so no
  lip-sync: the mouth is expression-only (mo_*), visemes are not used.

Interfaces (exactly as the render driver calls them):
  apply_driver_pose(toon, pose, f) — key one frame of driver acting
  apply_tree(tree, x, canopy, f, squash=1.0) — key one frame of tree acting
  apply_car(car, wheel_deg, lean, dust, f) — key one frame of car acting
  install_wheel_grabs(toon, wheel_deg_by_frame) — point toon.grab L/R at the
      steering-wheel rim (rim points rotate with wheel_deg; see _rim_point)
  apply_backdrop(backdrop, car_y, f) — scroll the interior backdrop strip

pose_for_frame(shot, f, doc) builds the pose dict from a shots.json shot:
it interpolates the shot's acting keys (sorted by frame) so the driver
holds a single source of truth with shots.json — no second set of numbers.
Every acting key the rig drives is numeric: look/eo/brow/mo_open (face),
lean/tilt/hdx/hdy (head/body), gL/gR (grab blend to the wheel rim),
wheel_deg (steering angle, continuous across cuts). String acting was
removed in the fix round — what the rig cannot drive is not in the plan;
the rig's auto-life (breath, sway, blinks every 46-96 f) is the acting
where no key exists.
"""
import os, sys, math

FILM_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, FILM_ROOT)

# toonrig DEF channels this film keys (all others stay at kit defaults).
# gL/gR are the grab blends: 1.0 = hand glued to the wheel rim via
# toon.grab (install_wheel_grabs); 0.0 = hand hangs at its rest target.
TOON_CHANNELS = ("lean", "tilt", "hdx", "hdy", "look", "eo", "brow",
                 "brow_lift", "mo_open", "mo_smile", "gL", "gR")

# Steering-wheel rim, world coords: interior origin (600,0,0) + local
# pivot (-0.55, 0.82, 1.05) from props.build_wheel. Rim radius 0.275 m
# (0.55 m card); hands sit at 10 o'clock (L) and 2 o'clock (R).
WHEEL_PIVOT = (599.45, 0.82, 1.05)
WHEEL_RIM_R = 0.275
WHEEL_HAND = {"L": (-0.19, 0.0, 0.19), "R": (0.19, 0.0, 0.19)}


def _interp(keys, f, default=0.0):
    """Linear interp of [(frame, value)] at frame f; hold ends outside."""
    if not keys:
        return default
    if f <= keys[0][0]:
        return keys[0][1]
    if f >= keys[-1][0]:
        return keys[-1][1]
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if f0 <= f <= f1:
            t = (f - f0) / max(1, f1 - f0)
            return v0 + (v1 - v0) * t
    return default


def pose_for_frame(shot, f, doc):
    """Build the pose dict for frame f of a shots.json shot.

    Returns {"toon": {DEF channels}, "wheel_deg": float, "eye_lock": bool,
    "tree": {"scale": float, "x": float, "y": float, "canopy_deg": float,
             "squash": float}}.
    The car position is NOT in the pose: it comes from shots.json car_track
    via apply_car + car["track_fn"] (single source of truth).
    Acting keys are the shot's acting list (sorted by frame); numeric
    channels interpolate linearly, flags hold. The eye-lock frames come
    from doc["eye_lock"] (f205-f219): inside them eo is forced wide and
    look frozen — and the driver additionally records the lock on
    toon.eyes so Eyes.apply_lock() re-asserts it after solve().
    Hands: gL/gR default to 1.0 (both hands on the wheel) unless the shot
    keys otherwise (S16 keys gL 0.0 — one hand on the wheel).
    """
    acting = shot.get("acting", [])
    by_ch = {}
    for a in acting:
        by_ch.setdefault(a["channel"], []).append((a["f"], a["value"]))

    def num(ch, default=0.0):
        ks = [(f0, v) for f0, v in by_ch.get(ch, []) if isinstance(v, (int, float))]
        return _interp(ks, f, default) if ks else default

    eye_lock = doc.get("eye_lock", {})
    lock_f0, lock_f1 = eye_lock.get("frames", [205, 219])
    locked = lock_f0 <= f <= lock_f1
    toon = {
        "lean": num("lean", 0.0),
        "tilt": num("tilt", 0.0),
        "hdx": num("hdx", 0.0),
        "hdy": num("hdy", 0.0),
        "look": 0.0 if locked else num("look", 0.0),
        "eo": 1.0 if locked else num("eo", 0.8),
        "brow": num("brow", 0.0),
        "brow_lift": num("brow_lift", 0.0),
        "mo_open": num("mo_open", 0.0),
        "mo_smile": num("mo_smile", 0.1),
        "gL": num("gL", 1.0),
        "gR": num("gR", 1.0),
    }
    # wheel: hard yank in S03, slow involuntary drift in S08/S11/S13
    wheel = num("wheel_deg", 0.0)
    # tree: pop f80-85 (scale 0->1), lurch f86-96 (-3.0 Y, +0.6 X), shudder after
    tree = doc.get("tree", {})
    pop0, pop1 = tree.get("pop_frames", [80, 85])
    scale = 0.0 if f < pop0 else (1.0 if f >= pop1 else (f - pop0) / max(1, pop1 - pop0))
    # landing squash: 0.15 m on a 4.4 m tree -> scale-y 0.966 at f86,
    # recovered by f88 (shots.json tree_squash keys; default 1.0).
    squash = num("tree_squash", 1.0)
    lurch0, lurch1 = tree.get("lurch_frames", [86, 96])
    if f < lurch0:
        lx, ly = 0.0, 0.0
    elif f >= lurch1:
        lx, ly = tree.get("lurch_offset", [-3.0, 0.6])
    else:
        t = (f - lurch0) / max(1, lurch1 - lurch0)
        lx, ly = tree.get("lurch_offset", [-3.0, 0.6])[0] * t, tree.get("lurch_offset", [-3.0, 0.6])[1] * t
    canopy = 0.0
    if lurch0 <= f <= lurch1:
        canopy = tree.get("canopy_whip_deg", 12) * math.sin(math.pi * (f - lurch0) / max(1, lurch1 - lurch0))
    elif lurch1 < f <= tree.get("shudder_frames", [97, 119])[1]:
        # shudder ENDS at shudder_frames[1] (f119) — it must not sway for
        # the remaining 1073 frames (old code applied it for all f > 96).
        canopy = tree.get("shudder_deg", 2) * math.sin(2 * math.pi * (f - lurch1) / tree.get("shudder_period_f", 8))
    spot = doc.get("tree_spot", [5.0, 96, 0.0])
    return {
        "toon": toon,
        "wheel_deg": wheel,
        "eye_lock": locked,
        "tree": {"scale": scale, "x": spot[0] + ly, "y": spot[1] + lx, "canopy_deg": canopy,
                 "squash": squash},
    }


def _rim_point(side, wheel_deg):
    """Wheel-rim grab target (world) for one hand at a steering angle.

    Base offsets are the 10/2 o'clock rim points at wheel_deg 0. The render
    pass spins the wheel card as q_cam @ Qz(wheel_deg); every interior camera
    looks ~+Y with up ~+Z, so q_cam is ~Rx(90 deg) and a card-local Qz turn
    is a world Ry turn of the OPPOSITE sign: rim = pivot + Ry(-wheel_deg) @
    offset. Hands and wheel therefore agree on the spin by construction.
    """
    from mathutils import Vector, Quaternion
    off = Vector(WHEEL_HAND[side])
    q = Quaternion((0.0, 1.0, 0.0), math.radians(-wheel_deg))
    return Vector(WHEEL_PIVOT) + q @ off


def install_wheel_grabs(toon, wheel_deg_by_frame):
    """Point toon.grab L/R at the steering-wheel rim (kit toonrig grab
    system: grab is a callable f -> world Vector, blended in by the gL/gR
    channels that apply_driver_pose keys). wheel_deg_by_frame maps every
    film frame to its steering angle (built from shots.json by the driver);
    the lambda reads it per frame, so the hands track the spinning rim."""
    toon.grab["L"] = lambda f: _rim_point("L", wheel_deg_by_frame.get(int(f), 0.0))
    toon.grab["R"] = lambda f: _rim_point("R", wheel_deg_by_frame.get(int(f), 0.0))
    return toon


def apply_driver_pose(toon, pose, f):
    """Key one frame of driver acting. pose is pose_for_frame()'s dict.
    Only DEF channels are keyed (toon.key stores into self.ch for solve())."""
    toon.key(f, **{k: float(v) for k, v in pose["toon"].items() if k in TOON_CHANNELS})


def apply_tree(tree, x, canopy, f, squash=1.0):
    """Key one frame of tree acting. x = (x, y, scale): trunk base position
    + pop scale. canopy = (whip_deg, sway_deg): canopy pivot rotation about
    the card's local X axis (whip forward on the lurch, shudder after).
    squash = vertical scale-y factor (1.0 = rest): the f86 landing squash
    (0.15 m on the 4.4 m tree -> 0.966) compresses trunk + canopy pivot in
    height only; the shadow twin is NOT squashed (the shadow stays on the
    ground).
    The shadow twin slides with the trunk so the shadow never detaches.
    ORIENTATION: this function keys location/scale only and RECORDS the
    canopy angle in tree["canopy_deg"][f]. Cards must stay exactly parallel
    to the camera (kit rule 9), so the render pass sets the final rotation
    as camera-quaternion x whip-quaternion each frame — keyframing the
    rotation here would fight the camera copy."""
    tx, ty, scale = x
    whip_deg, _sway = canopy
    trunk = tree["trunk"]
    trunk.location = (tx, ty, trunk.location.z)
    trunk.scale = (scale, scale * squash, scale)
    trunk.keyframe_insert("location", frame=f)
    trunk.keyframe_insert("scale", frame=f)
    pivot = tree["canopy_pivot"]
    pivot.location = (tx, ty, pivot.location.z)
    pivot.scale = (scale, scale * squash, scale)
    pivot.keyframe_insert("location", frame=f)
    pivot.keyframe_insert("scale", frame=f)
    tree.setdefault("canopy_deg", {})[f] = whip_deg
    twin = tree["twin"]
    twin.location = (tx, ty, twin.location.z)
    twin.scale = (scale, scale, scale)
    twin.keyframe_insert("location", frame=f)
    twin.keyframe_insert("scale", frame=f)


def car_track_fn(track):
    """shots.json car_track [(f, y, x_off)] -> callable f -> (x, y) world.
    x = road_x(y) + x_off, road_x(y) = 6*sin(y/140) (sets.road_x)."""
    def road_x(y):
        return 6.0 * math.sin(y / 140.0)

    def fn(f):
        pts = track
        if f <= pts[0]["f"]:
            y, xo = pts[0]["y"], pts[0]["x_off"]
        elif f >= pts[-1]["f"]:
            y, xo = pts[-1]["y"], pts[-1]["x_off"]
        else:
            for a, b in zip(pts, pts[1:]):
                if a["f"] <= f <= b["f"]:
                    t = (f - a["f"]) / max(1, b["f"] - a["f"])
                    y = a["y"] + (b["y"] - a["y"]) * t
                    xo = a["x_off"] + (b["x_off"] - a["x_off"]) * t
                    break
        return (road_x(y) + xo, y)
    return fn


def apply_car(car, wheel_deg, lean, dust, f):
    """Key one frame of car acting. car["track_fn"] (installed by the driver
    from shots.json car_track) gives the body position; wheel_deg spins all
    four wheel layers about the card normal; lean rolls the body about the
    travel axis; dust scales the road-dust motes (0 = settled)."""
    from mathutils import Quaternion
    body = car["body"]
    x, y = car["track_fn"](f)
    body.location = (x, y, 0.9)
    body.keyframe_insert("location", frame=f)
    # ORIENTATION: lean is RECORDED, not keyed — the render pass sets the
    # body rotation as camera-quaternion x lean-quaternion each frame
    # (kit rule 9: cards exactly parallel to the camera, every frame).
    car.setdefault("lean_deg", {})[f] = lean
    q = Quaternion((0, 0, 1), math.radians(wheel_deg))
    for w in car["wheels"]:
        w.rotation_quaternion = q
        w.keyframe_insert("rotation_quaternion", frame=f)
    twin = car["twin"]
    twin.location = (x, y, 0.02)
    twin.keyframe_insert("location", frame=f)
    if dust is not None:
        motes = car.get("dust_obj")
        if motes is not None:
            motes.scale = (dust, dust, dust)
            motes.keyframe_insert("scale", frame=f)


def apply_backdrop(backdrop, car_y, f):
    """Scroll the interior backdrop strip. Wraps terrain_hdri.scroll_strip
    (there is no anim.scroll_strip). FIX ROUND 3: scroll_strip keeps the
    strip fixed 18 m ahead of the windshield and keys its SCALE to the
    distance travelled, so the scale must be keyframed per frame alongside
    the location or the growth would never bake."""
    import terrain_hdri
    terrain_hdri.scroll_strip(backdrop, car_y)
    backdrop["strip"].keyframe_insert("location", frame=f)
    backdrop["strip"].keyframe_insert("scale", frame=f)
