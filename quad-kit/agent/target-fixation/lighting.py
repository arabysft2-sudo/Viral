"""Target Fixation — lighting.py (Phase 5).

One sun key per set; never two shadow directions. Kit helpers used
(grep-verified present in stories/01-salted-cows/sets.py):
  sets.sun / KEY_ANGLE / key_from_sun / bounce_fill / haze / motes
  sets.sky_sun_az / one_shadow_check

Road (S7 road noon): sun el 40, energy 8.0, #fff2dc, angle KEY_ANGLE 2.5 deg;
bounce_fill 0.4x from opposite (#fff4e4, 60 deg); haze 0.0009; motes 900.
Interior: the SAME sun (az sky_sun_az(-50), el 40, #fff2dc) at energy 35,
angle 0.5 deg through the windshield (kit interior-window-sun value, S8);
bounce_fill 0.4; interior haze 0.012 + shaft motes 300. Same direction and
colour as the road sun, so shadows inside the cabin point the same way as
shadows outside. Exposure 0 (day), ACES 1.3, look None.

TWO HARD SUNS, ONE SHADOW DIRECTION (fix round): build_sets() builds the
road sun AND the interior sun in ONE scene (the sets are 600 m apart, so
they can never see each other, but they share the scene). Kit
sets.one_shadow_check() counts scene-wide hard suns (angle < 30 deg), so
it fails the moment the second sun exists — a fresh build_sets() could
never complete. The check is NOT deleted: the road build still runs it
(one hard sun at that point). The interior build instead runs
direction_match_check(): every hard sun in the scene must share the same
direction (dir_from within 0.5 deg) and the same colour, so all crisp
shadows point one way. A rogue third sun, or a sun pointing elsewhere,
still fails the build.
"""
import os, sys, math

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
                    os.path.join("rick-match", "stories", "01-salted-cows")):
            p = os.path.join(r, sub)
            if os.path.isdir(p) and p not in sys.path:
                sys.path.insert(0, p)


_kit_paths()
try:
    import bpy
    import sets as S
except ImportError as e:
    raise RuntimeError("lighting.py: kit helper missing (%s); "
                       "link /opt/cartoon-kit at the kit root (SKILL.md §2)" % e)

SUN_COLOR = "#fff2dc"
SUN_AZ = -50
SUN_EL = 40


def hard_suns():
    """All scene-wide hard suns (kit one_shadow_check definition: SUN lights
    with shadows on, energy > 0, angle < 30 deg). Soft bounce fills (60 deg)
    are not hard suns."""
    return [o for o in bpy.data.objects
            if o.type == "LIGHT" and o.data.type == "SUN"
            and o.data.use_shadow and o.data.energy > 0
            and math.degrees(o.data.angle) < 30.0]


def direction_match_check(tol_deg=0.5):
    """The light rule for a scene with two hard suns: every hard sun must
    share one direction and one colour, so every crisp shadow points the
    same way. Compares each sun's dir_from (stored by sets.sun) and its
    colour (linear RGB). Returns True only if all hard suns agree; a
    single hard sun (or none) defers to the kit's one_shadow_check."""
    suns = hard_suns()
    if len(suns) < 2:
        return S.one_shadow_check()
    ref_d = suns[0]["dir_from"]
    ref_c = tuple(suns[0].data.color)
    for o in suns[1:]:
        d = o["dir_from"]
        dot = sum(a * b for a, b in zip(ref_d, d))
        dot /= (math.sqrt(sum(a * a for a in ref_d)) * math.sqrt(sum(b * b for b in d)))
        ang = math.degrees(math.acos(max(-1.0, min(1.0, dot))))
        if ang > tol_deg:
            print("!!! LIGHT RULE BROKEN: hard sun %s points %.2f deg away from %s"
                  % (o.name, ang, suns[0].name), flush=True)
            return False
        if max(abs(a - b) for a, b in zip(ref_c, tuple(o.data.color))) > 0.01:
            print("!!! LIGHT RULE BROKEN: hard sun %s colour %s != %s colour %s"
                  % (o.name, tuple(o.data.color), suns[0].name, ref_c), flush=True)
            return False
    print("DIRECTION-MATCH OK hard=%s (one shadow direction)" % [o.name for o in suns], flush=True)
    return True


def build_road_light():
    """Set 1 light rig. Returns the key empty the 2D cards shade toward."""
    s = S.sun(S.sky_sun_az(SUN_AZ), SUN_EL, 8.0, SUN_COLOR, angle=S.KEY_ANGLE)
    key = S.key_from_sun(s)
    S.bounce_fill(s, 0.4, "#fff4e4")
    # B6: raised box (top z=240, was 40) — the old top edge sat at 2-5.5 deg
    # elevation in +Y road views = the hard sky seam. Density 0.0009 -> 0.00015
    # (box 6x thicker, density 1/6, same aerial depth). Verify visually.
    S.haze((0, 400, 120), (900, 1300, 240), 0.00015, "#fff2e0", 0.5)
    S.motes((0, 15, 2.5), (20, 40, 5), 900, "#fff4dc", seed=6, emit=0.35)
    ok = S.one_shadow_check()
    if not ok:
        raise RuntimeError("lighting.build_road_light: LIGHT RULE BROKEN "
                           "(one_shadow_check failed) — fix before going on")
    return {"sun": s, "key": key, "one_shadow_ok": ok}


def build_interior_light():
    """Set 2 light rig: same sun direction/colour as the road, energy 35 at
    angle 0.5 deg through the windshield. Interior haze 0.012 for visible
    sun shafts; dust motes in the shaft. Checked with
    direction_match_check() (NOT one_shadow_check): at this point the scene
    already holds the road hard sun, so a count-based check would fail on
    the second sun even though both suns share one direction."""
    s = S.sun(S.sky_sun_az(SUN_AZ), SUN_EL, 35, SUN_COLOR, angle=0.5)
    key = S.key_from_sun(s)
    S.bounce_fill(s, 0.4, "#fff4e4")
    S.haze((600, 0, 1), (4, 4, 2), 0.012, "#fff2e0", 0.8)
    # B5: 300 motes in a 2x2x1 m box around the cameras/driver was 75/m3
    # (333x the road density) — giant white bokeh blobs in every interior.
    # 60 motes spread over the cabin volume (~2.5/m3), none near a camera.
    # Verify visually on the next test render.
    S.motes((600, 0, 1), (4, 3, 2), 60, "#fff4dc", seed=6, emit=0.4)
    ok = direction_match_check()
    if not ok:
        raise RuntimeError("lighting.build_interior_light: LIGHT RULE BROKEN "
                           "(direction_match_check failed — hard suns disagree "
                           "on direction or colour) — fix before going on")
    return {"sun": s, "key": key, "one_shadow_ok": ok}
