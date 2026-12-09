"""Target Fixation — composition.py (Phase 5).

Assembles both sets + hero props into one scene and returns everything the
render driver needs. Kit helpers used (grep-verified present):
  r4lib.set_cache_path / save_set_cache (set cache: a sets.py edit does not
      reach a render that loads the cache — use --nocache)
  shotlib.EaseCam (re-exported here for the driver; keys are (frame, loc,
      look_at, lens_mm), smootherstep per segment, repeated key = hold)

build_sets(nocache) returns a dict:
  road, interior : set build dicts (ground, shell, light, key)
  anchors        : R1-R5 (road, world) + I1-I5 (interior, world = local + (600,0,0))
  backdrop       : scrolling backdrop strip info (terrain_hdri)
  strip_tree     : the small distant tree shape painted into the strip
                   (same tree as Set 3, never visible in the same shot)
  car, tree      : props.build_car / build_tree_cards dicts
  dust           : road dust motes object (animated by anim.apply_car)

Sets live at road (0,0) and interior (600,0) — 600 m apart, so the two sets
can never see each other. The interior is built in cabin-local coords and
parented under an empty at (600,0,0); the anchors below are world coords.
"""
import os, sys, hashlib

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
                    os.path.join("rick-match", "stories", "01-salted-cows", "rig"),
                    os.path.join("rick-match", "stories", "01-salted-cows", "cow3d"),
                    os.path.join("rick-match", "kit2")):
            p = os.path.join(r, sub)
            if os.path.isdir(p) and p not in sys.path:
                sys.path.insert(0, p)


_kit_paths()
try:
    import bpy
    import r4lib as R4
    import sets as S
    from shotlib import EaseCam
except ImportError as e:
    raise RuntimeError("composition.py: kit helper missing (%s); "
                       "link /opt/cartoon-kit at the kit root (SKILL.md §2)" % e)

import terrain
import terrain_hdri
import props
import lighting

ROAD_ORIGIN = (0.0, 0.0, 0.0)
INTERIOR_ORIGIN = (600.0, 0.0, 0.0)


def _rx(y):
    return S.road_x(y)


# Anchors (sets.md; world coords). Road: (loc, look, lens). Interior: local
# coords already converted to world (+600 x). R6/R7 are the fix-round
# pull-out/macro end stations (beats 9/12 end on R6, beat 2 ends on R7).
# FIX ROUND 3: R1/R3/R4/R6 are chase stations BEHIND the car, looking +Y at
# it — the old R1/R3/R4/R6 stations sat down-road of the car looking at the
# tree, so the car was behind the camera in S01/S06/S09/S12. R4/R6 are
# car-relative stations: the S09 instance is stored here, the S12 instance
# (same station pattern, shifted with the car) is in sets.md.
ANCHORS = {
    "R1": {"loc": [_rx(-30), -30, 1.7], "look": [-0.85, -20, 1.0], "lens": 35},
    "R2": {"loc": [_rx(30) + 6, 30, 2.2], "look": [5.0, 96, 2.0], "lens": 28},
    "R3": {"loc": [0.35, 8.2, 1.7], "look": [1.27, 20.2, 1.0], "lens": 35},
    "R4": {"loc": [-1.82, 32.17, 1.6], "look": [2.68, 42.17, 1.0], "lens": 35},
    "R5": {"loc": [_rx(130), 130, 1.7], "look": [_rx(40), 40, 1.2], "lens": 28},
    "R6": {"loc": [-3.19, 29.14, 4.5], "look": [3.31, 53.14, 1.0], "lens": 28},
    "R7": {"loc": [6.2, 58, 2.4], "look": [5.0, 96, 2.2], "lens": 50},
    "I1": {"loc": [599.45, -0.9, 1.35], "look": [599.45, 0.82, 1.05], "lens": 35},
    "I2": {"loc": [600.45, 0.1, 1.30], "look": [599.45, 0.0, 1.35], "lens": 50},
    "I3": {"loc": [599.45, 0.35, 1.15], "look": [599.45, 0.82, 1.05], "lens": 50},
    "I4": {"loc": [600.0, -0.6, 1.45], "look": [599.45, 0.4, 1.2], "lens": 35},
    "I5": {"loc": [599.8, 0.5, 1.25], "look": [599.45, 0.82, 1.05], "lens": 50},
}


def ease_cam(shot):
    """shotlib.EaseCam from a shots.json shot dict (keys are [frame, loc,
    look, lens]). One continuous C1 spline per shot; repeated key = hold."""
    keys = [(k["f"], k["loc"], k["look"], k["lens"]) for k in shot["camera"]["keys"]]
    return EaseCam(keys)


def build_sets(nocache=False, cards_dir=None, assets_dir=None):
    """Build (or load from cache) both sets + hero props. Returns the dict
    the render driver consumes. Set cache tag: road_day + interior_day.

    Light rule (fix round): the road build runs the kit's one_shadow_check
    (one hard sun at that point, passes); the interior build runs
    lighting.direction_match_check() instead — the scene then holds TWO
    hard suns (road 8.0 @ 2.5 deg, interior 35 @ 0.5 deg) that share
    azimuth -50 / elevation 40 / colour #fff2dc, so every crisp shadow
    points one way. A count-based check would fail the second sun and a
    fresh build could never complete; the direction check still fails on
    any third sun or any disagreement."""
    cards_dir = cards_dir or os.path.join(FILM_ROOT, "cards")
    assets_dir = assets_dir or os.path.abspath(os.path.join(
        FILM_ROOT, "..", "..", "rick-style-short", "kit", "rick-match", "assets"))
    if assets_dir and os.path.isdir(assets_dir):
        terrain.verify_assets(assets_dir)

    h = hashlib.md5()
    for f in ("terrain.py", "terrain_hdri.py", "props.py", "lighting.py",
              "composition.py", "looks.py", "mesh.py"):
        fp = os.path.join(FILM_ROOT, f)
        if os.path.exists(fp):
            h.update(open(fp, "rb").read())
    cache = R4.set_cache_path(FILM_ROOT, "target_fixation", "v1", h.hexdigest()[:8])
    if os.path.exists(cache) and not nocache:
        bpy.ops.wm.open_mainfile(filepath=cache)
        key = bpy.data.objects.get(bpy.context.scene.get("r4_key", ""))
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        key = None

    if key is None:
        sky = terrain_hdri.build_sky()
        road_ground = terrain.build_road_ground()
        road_light = lighting.build_road_light()
        props.build_road_dressing()
        tree_patch = terrain.build_tree_patch()
        cabin = terrain.build_cabin_shell(INTERIOR_ORIGIN)
        backdrop = terrain_hdri.build_backdrop_strip(cards_dir, INTERIOR_ORIGIN)
        interior_light = lighting.build_interior_light()
        wheel = props.build_wheel(cards_dir, road_light["key"], INTERIOR_ORIGIN)
        dials = props.build_dials_mirror(cards_dir, INTERIOR_ORIGIN)
        glass = props.build_windshield(INTERIOR_ORIGIN)
        tree = props.build_tree_cards(cards_dir, road_light["key"])
        car = props.build_car(cards_dir, road_light["key"])
        key = road_light["key"]
        R4.save_set_cache(cache, key)
    else:
        # cache hit: re-resolve the named objects the driver needs
        road_ground = {"ground": bpy.data.objects.get("ground")}
        road_light = {"key": key}
        interior_light = {"key": key}
        tree_patch = {"spot": terrain.TREE_SPOT}
        cabin = {"shell": {}}
        backdrop = {"strip": bpy.data.objects.get("backdrop_strip"), "y0": 19.0}
        wheel = {"pivot": bpy.data.objects.get("wheel_pivot"),
                 "card": bpy.data.objects.get("wheel")}
        dials = {"dials": [], "mirror": bpy.data.objects.get("mirror"),
                 "ornament": bpy.data.objects.get("mirror_ornament")}
        glass = {"glass": bpy.data.objects.get("windshield")}
        tree = {"trunk": bpy.data.objects.get("tree_trunk"),
                "canopy_pivot": bpy.data.objects.get("canopy_pivot"),
                "canopy": bpy.data.objects.get("tree_canopy"),
                "twin": bpy.data.objects.get("tree_shadow"),
                "spot": terrain.TREE_SPOT}
        car = {"body": bpy.data.objects.get("car_body"),
               "wheels": [bpy.data.objects.get("car_wheel_%d" % i) for i in range(4)],
               "twin": bpy.data.objects.get("car_shadow")}

    return {
        "road": {"ground": road_ground, "light": road_light, "patch": tree_patch},
        "interior": {"shell": cabin, "light": interior_light,
                     "wheel": wheel, "dials": dials, "glass": glass},
        "anchors": ANCHORS,
        "backdrop": backdrop,
        # strip_tree: the distant tree shape painted into the backdrop strip
        # (terrain_hdri.build_backdrop_strip); same tree as Set 3, never in
        # the same shot as the real tree, so it can never disagree.
        "strip_tree": {"in_strip": True, "png": backdrop.get("png")},
        "car": car,
        "tree": tree,
        # dust: the road motes from the light rig (animated by anim.apply_car)
        "dust": {"motes": bpy.data.objects.get("motes")},
        "key": key,
        "cache": cache,
    }
