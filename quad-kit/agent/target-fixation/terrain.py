"""Target Fixation — terrain.py (Phase 5).

Ground for both sets, from sets.md Phase 3. Kit helpers used
(grep-verified present in the clean Viral clone, stories/01-salted-cows/sets.py):
  sets.ground / ground_mat / road_gz / road_detail_ground / hill_ring
  sets.road_x / fbm / one_shadow_check (via lighting.py)
  props_lib.MB / tex_mat (cabin shell)

Road centreline: road_x(y) = 6.0 * sin(y / 140.0). TREE_SPOT =
(road_x(96) + 1.2, 96) — 1.2 m right of the centreline at y = 96 m.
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
    import props_lib as P
except ImportError as e:
    raise RuntimeError("terrain.py: kit helper missing (%s); "
                       "link /opt/cartoon-kit at the kit root (SKILL.md §2)" % e)

TREE_SPOT = (S.road_x(96) + 1.2, 96)
TREE_SPOT_Z = 0.0
ROAD_ORIGIN = (0.0, 0.0, 0.0)
INTERIOR_ORIGIN = (600.0, 0.0, 0.0)


def road_x(y):
    return S.road_x(y)


def verify_assets(assets_dir):
    """Fail fast if a Poly Haven asset the sets need is not downloaded.
    REQUIRED (terrain.verify_assets): model:grass_medium_01 alongside
    model:grass_bermuda_01 — the grass kit (sets.grass_kit) needs both the
    tall clumps and the low under-layer. Layout-agnostic: any file or dir
    under assets_dir whose name starts with the asset id counts."""
    required = {
        "model": ["grass_medium_01", "grass_bermuda_01"],
        "texture": ["leafy_grass", "gravel_road", "rocky_trail", "forest_ground_04",
                    "brown_mud_dry", "pine_bark", "rough_wood", "weathered_planks",
                    "hessian_230"],
        "hdri": ["kloofendal_48d_partly_cloudy_puresky_4k"],
    }
    names = set()
    for root, dirs, files in os.walk(assets_dir):
        for n in dirs + files:
            names.add(n)
    missing = []
    for kind, ids in required.items():
        for aid in ids:
            if not any(n.startswith(aid) for n in names):
                missing.append("%s:%s" % (kind, aid))
    if missing:
        raise RuntimeError("terrain.verify_assets: missing Poly Haven assets under %s: %s "
                           "(fetch with: python -I scripts/polyhaven.py get <kind>:<id> "
                           "--assets %s; see render/assets.txt)"
                           % (assets_dir, ", ".join(missing), assets_dir))
    return True


def build_road_ground():
    """Set 1 ground: the exact build_road blend (sets.md), minus the city gap
    (no skyline — this road has no town at its end, only hills)."""
    gm = S.ground_mat("road", [("leafy_grass", "#8a9048", 3.0, 0.5),
                               ("gravel_road", "#b09a7a", 3.0, 0.6),
                               ("rocky_trail", "#86704f", 2.5, 0.7)],
                      haze_col="#d4d8dc", haze_d=(150, 1100, 0.85))
    attrs = {"g1": lambda x, y: 1.0 if abs(x - S.road_x(y)) < 3.6 else 0.0,
             "g2": lambda x, y: max(0, 1 - abs(abs(x - S.road_x(y)) - 0.85) / 0.4)}
    ground = S.ground("ground", (240, 1400), (160, 700), S.road_gz, gm, attrs, center=(0, 640))
    gz = S.road_detail_ground(gm, S.road_gz)
    hm = S.ground_mat("hills", [("forest_ground_04", "#8a9a5a", 8, 0.4)],
                      haze_col="#d4d8dc", haze_d=(150, 1500, 0.95))
    hills = S.hill_ring("hills", 0, 0, 260, 1700, 110, hm, seed=7.0)
    return {"ground": ground, "hills": hills, "gz": gz, "ground_mat": gm}


def build_cabin_shell(origin=INTERIOR_ORIGIN):
    """Set 2 shell (cabin-local coords + origin): floor at z = 0.55 m above
    road level, seat, dashboard slab, door panels. All warm greys/browns —
    no blue anywhere in the cabin. Geometry only; wheel/dials/mirror/glass
    are props.py (separate pivoted card layers).
    One MB per part: P.box takes a material INDEX (mi), so each part gets its
    own MB built with its own tex_mat list (kit pattern: mb.build(name, [mat]))."""
    ox, oy, oz = origin

    def _box(name, center, size, mat):
        mb = P.MB()
        P.box(mb, center, size)
        return mb.build(name, [mat], sharp=30)

    parts = {}
    # floor 2.6 (x) x 2.4 (y), top at z = 0.55
    parts["floor"] = _box("cabin_floor", (ox, oy, oz + 0.50), (2.6, 2.4, 0.10),
                          P.tex_mat("floor", "brown_mud_dry", "#2a2422", contrast=0.7, size=0.6, rough=0.85))
    # dashboard slab at y = +0.95, top z ~ 1.05
    parts["dash"] = _box("cabin_dash", (ox, oy + 0.95, oz + 0.95), (2.4, 0.25, 0.22),
                         P.tex_mat("dash", "rough_wood", "#3a3230", contrast=0.7, size=0.6, rough=0.85))
    # driver seat at x = -0.55 (local): base + backrest + headrest
    seat = P.tex_mat("seat", "hessian_230", "#5a4a3a", contrast=0.8, size=0.8, rough=0.9)
    parts["seat_base"] = _box("cabin_seat", (ox - 0.55, oy - 0.15, oz + 0.75), (0.55, 0.55, 0.18), seat)
    parts["seat_back"] = _box("cabin_seat_back", (ox - 0.55, oy - 0.40, oz + 1.05), (0.55, 0.16, 0.65), seat)
    parts["headrest"] = _box("cabin_headrest", (ox - 0.55, oy - 0.42, oz + 1.45), (0.30, 0.12, 0.18), seat)
    # door panels (both sides)
    door = P.tex_mat("door", "weathered_planks", "#4a3a30", contrast=0.8, size=1.0, rough=0.85)
    for i, sx in enumerate((-1.28, 1.28)):
        parts["door_%d" % i] = _box("cabin_door_%d" % i, (ox + sx, oy, oz + 0.95), (0.08, 2.2, 0.75), door)
    return {"shell": parts, "origin": origin, "floor_z": oz + 0.55}


def build_tree_patch():
    """Set 3 ground: 5 m clear radius around TREE_SPOT (no grass, pebbles or
    fence) + a small fbm root mound (0.08 m) under the trunk."""
    import mesh
    x, y = TREE_SPOT
    mound = mesh.ground_patch("tree_mound", x, y, 1.2, S.road_gz, bump=0.08)
    return {"mound": mound, "clear_radius": 5.0, "spot": TREE_SPOT}
