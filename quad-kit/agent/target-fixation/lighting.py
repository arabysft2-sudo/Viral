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
"""
import os, sys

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


def build_road_light():
    """Set 1 light rig. Returns the key empty the 2D cards shade toward."""
    s = S.sun(S.sky_sun_az(SUN_AZ), SUN_EL, 8.0, SUN_COLOR, angle=S.KEY_ANGLE)
    key = S.key_from_sun(s)
    S.bounce_fill(s, 0.4, "#fff4e4")
    S.haze((0, 400, 20), (900, 1300, 40), 0.0009, "#fff2e0", 0.5)
    S.motes((0, 15, 2.5), (20, 40, 5), 900, "#fff4dc", seed=6, emit=0.35)
    ok = S.one_shadow_check()
    if not ok:
        raise RuntimeError("lighting.build_road_light: LIGHT RULE BROKEN "
                           "(one_shadow_check failed) — fix before going on")
    return {"sun": s, "key": key, "one_shadow_ok": ok}


def build_interior_light():
    """Set 2 light rig: same sun direction/colour as the road, energy 35 at
    angle 0.5 deg through the windshield. Interior haze 0.012 for visible
    sun shafts; dust motes in the shaft."""
    s = S.sun(S.sky_sun_az(SUN_AZ), SUN_EL, 35, SUN_COLOR, angle=0.5)
    key = S.key_from_sun(s)
    S.bounce_fill(s, 0.4, "#fff4e4")
    S.haze((600, 0, 1), (4, 4, 2), 0.012, "#fff2e0", 0.8)
    S.motes((600, 0, 1), (2, 2, 1), 300, "#fff4dc", seed=6, emit=0.4)
    ok = S.one_shadow_check()
    if not ok:
        raise RuntimeError("lighting.build_interior_light: LIGHT RULE BROKEN "
                           "(one_shadow_check failed) — fix before going on")
    return {"sun": s, "key": key, "one_shadow_ok": ok}
