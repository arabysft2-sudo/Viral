"""Target Fixation — rig.py (Phase 5).

The driver rig. Kit helpers used (grep-verified present):
  rig/toonrig.py : Toon (the one rig: 2-bone IK, Bezier tube limbs, snap_interp
                   face changes over FACE_T frames, auto blinks every 46-96 f,
                   breath/sway/overlap, shadow twins, paint_faces, render_mblur)
  rig/toonrig.py : DEF channels (lean, squash, hop, dx, turn, tilt, hdx, hdy,
                   look, eo, ew, arc, brow, brow_lift, mo_*, red, sweat, vein)
  drawer/draw.py : parts format Toon loads (body/head + _n, meta.json, faces/)

build_driver() returns a Toon with .eyes and .pose():
  .pose(f, face_png=None, sub=0.0) — the kit's Toon.pose, unchanged.
  .eyes — an Eyes helper (below) that owns the beat-4 eye-lock.

EYE-LOCK (beat 4, f205-f219, word «اتسمرت»): the kit bakes auto-blinks
inside Toon.solve() (blinks every 46-96 f, eo *= (1-bl)). A blink keyed
before solve() would be overwritten by that layer, so the lock is applied
AFTER solve() and BEFORE pose()/paint_faces(): Eyes.apply_lock() re-asserts
eo/look/arc in toon.solved for every lock frame. Breath and sway keep moving
(they live in other channels); only the gaze stops. Do not "fix" the stillness.
"""
import os, sys, json

FILM_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, FILM_ROOT)


def _kit_paths():
    roots = []
    if os.environ.get("KIT_ROOT"):
        roots.append(os.environ["KIT_ROOT"])
    roots.append("/opt/cartoon-kit")
    roots.append(os.path.abspath(os.path.join(FILM_ROOT, "..", "..", "rick-style-short", "kit")))
    for r in roots:
        for sub in ("", "rick-match",
                    os.path.join("rick-match", "stories", "01-salted-cows"),
                    os.path.join("rick-match", "stories", "01-salted-cows", "rig")):
            p = os.path.join(r, sub)
            if os.path.isdir(p) and p not in sys.path:
                sys.path.insert(0, p)


_kit_paths()
try:
    import bpy
    import toonrig as TR
except ImportError as e:
    raise RuntimeError("rig.py: kit helper missing (%s); "
                       "link /opt/cartoon-kit at the kit root (SKILL.md §2)" % e)

# Seated hip point, world coords: driver sits left (x = -0.55 local) in the
# cabin at origin (600,0,0); seat-top height ~0.85 m. The driver never stands
# in this film — the rig root stays here for every interior shot.
SEATED_ROOT = (599.45, -0.15, 0.85)
DRIVER_HEIGHT_M = 1.85
# B2: the kit Toon rig measures from the FEET (toonrig.up(): rig y = 0 at
# feet, u = h / 6.02), but SEATED_ROOT is the HIP point — passing it as the
# root floated the driver ~0.9 m too high (no face in any interior frame).
# build_driver() computes HIP_DROP from the drawer meta.json geom at build
# time (no hardcoded number); seated_root_fn returns the FEET point.
HIP_DROP = None


class Eyes:
    """Eye-lock + blink control for the driver.

    lock(f0, f1, eo=1.0, look=0.0): freeze the gaze over [f0, f1] — eyes wide
    open (eo), look fixed, no blink arc. apply_lock() patches toon.solved
    AFTER solve() (the kit's blink layer runs inside solve()); call it after
    solve() and before pose()/paint_faces() or the lock will not hold.
    """

    def __init__(self, toon):
        self.toon = toon
        self.locks = []  # [(f0, f1, eo, look)]

    def lock(self, f0, f1, eo=1.0, look=0.0):
        self.locks.append((int(f0), int(f1), float(eo), float(look)))
        return self

    def is_locked(self, f):
        return any(f0 <= f <= f1 for f0, f1, _, _ in self.locks)

    def apply_lock(self):
        solved = getattr(self.toon, "solved", None)
        if not solved:
            raise RuntimeError("rig.Eyes.apply_lock: toon.solve(frames) must run first")
        n = 0
        for f0, f1, eo, look in self.locks:
            for f in range(f0, f1 + 1):
                if f in solved:
                    solved[f]["eo"] = eo
                    solved[f]["look"] = look
                    solved[f]["arc"] = 0.0
                    n += 1
        return n


def seated_root_fn(f):
    """Root function for Toon: the FEET point under the seated hip,
    constant — the driver is belted in; all acting is head/arms/lean,
    never a travelling root. HIP_DROP is computed by build_driver() from
    the drawer meta.json (feet-to-hips height in head units x
    DRIVER_HEIGHT_M / 6.02)."""
    from mathutils import Vector
    if HIP_DROP is None:
        raise RuntimeError("rig.seated_root_fn: HIP_DROP not computed — build_driver() must run first")
    return Vector((SEATED_ROOT[0], SEATED_ROOT[1], SEATED_ROOT[2] - HIP_DROP))


def build_driver(cam=None, key=None, cards_dir=None):
    """Build the driver (br_guy) on the kit Toon rig.

    cards_dir is the drawer output (draw.py parts ... --out cards_dir):
    Toon reads cards_dir/parts/br_guy/{body,head}.png + _n + meta.json.
    Fail fast if the cards are missing — the workflow's prep job runs the
    drawer before the render, so a missing card is a prep failure, not a
    silent faceless driver.
    """
    cards_dir = cards_dir or os.path.join(FILM_ROOT, "cards")
    parts = os.path.join(cards_dir, "parts", "br_guy")
    for need in ("body.png", "body_n.png", "head.png", "head_n.png", "meta.json"):
        if not os.path.exists(os.path.join(parts, need)):
            raise RuntimeError("rig.build_driver: missing driver card %s "
                               "(run the drawer first: python quad-kit/agent/drawer/draw.py "
                               "parts characters/specs/br_guy.json --out %s)"
                               % (os.path.join(parts, need), cards_dir))
    # B2: compute the hip drop from the drawer meta (geom in head units;
    # toonrig: u = h / 6.02, up() measures from the feet). The root must be
    # the FEET point, not the hip.
    global HIP_DROP
    _meta = json.load(open(os.path.join(parts, "meta.json")))
    _g = _meta["geom"]
    HIP_DROP = (_g["feet"] - _g["hips"][1]) * (DRIVER_HEIGHT_M / 6.02)
    if cam is None:
        cam = bpy.context.scene.camera
    if cam is None:
        raise RuntimeError("rig.build_driver: no camera in the scene")
    TR.HERE = cards_dir  # drawer README: point the rig at the drawer output
    toon = TR.Toon("driver", "br_guy", DRIVER_HEIGHT_M, key, cam,
                   seed=7, root=seated_root_fn)
    toon.eyes = Eyes(toon)
    return toon
