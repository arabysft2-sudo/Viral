"""Target Fixation — props.py (Phase 5).

Road dressing, interior props, hero tree cards, hero car card.
Kit helpers used (grep-verified present in the clean Viral clone):
  sets.fence / telegraph_line / ground_litter / grass_scatter / grass_kit
  sets.flat_mat / image_mat / plane
  props_lib.tex_mat
  kit2/flatshade.card_material, cow3d/toon_cow.add_ink, looks.paint_*
  mesh.card_plane / shadow_twin

The hero tree, the car, the steering wheel and the driver are hand-drawn
cards, not Poly Haven models, by design. No other Poly Haven asset ID is
used here beyond the kit-verified list in render/assets.txt.
"""
import os, sys, math, random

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
                    os.path.join("rick-match", "stories", "01-salted-cows", "cow3d"),
                    os.path.join("rick-match", "kit2")):
            p = os.path.join(r, sub)
            if os.path.isdir(p) and p not in sys.path:
                sys.path.insert(0, p)


_kit_paths()
try:
    import bpy
    import sets as S
    import looks
    import mesh
    from toon_cow import add_ink
except ImportError as e:
    raise RuntimeError("props.py: kit helper missing (%s); "
                       "link /opt/cartoon-kit at the kit root (SKILL.md §2)" % e)

import terrain

CAR_RED = looks.CAR_RED


def _fields_region(rng):
    """Grass/litter sampler (kit callable pattern: region(rng) -> (x, y) or
    None). Roadside fields only: outside the 4.6 m fence line, foreground
    weighted, 5 m clear of TREE_SPOT, never on the road."""
    for _ in range(20):
        x = rng.uniform(-120, 120)
        y = rng.uniform(-30, 400)
        if abs(x - S.road_x(y)) < 4.6:
            continue
        tx, ty = terrain.TREE_SPOT
        if (x - tx) ** 2 + (y - ty) ** 2 < 25.0:
            continue
        return (x, y)
    return None


def build_road_dressing():
    """Sparse dressing so the road reads EMPTY: fences both sides (+-4.6 m,
    posts every 4 m), telegraph line right side only, pale pebbles (dark rocks
    are banned — they read as poop), grass 1200 clumps: one type
    (grass_medium_01) + low under-layer (grass_bermuda_01, low=1..2)."""
    gz = S.road_gz
    for sd in (-1, 1):
        S.fence([(S.road_x(y) + sd * 4.6, y) for y in range(-30, 400, 4)], gz, seed=4 + (sd > 0))
    S.telegraph_line(-30, 900, 9.0, gz, 45)
    S.ground_litter(_fields_region, gz, n_straw=0, n_sticks=0, n_pebbles=140, seed=7)
    S.grass_scatter(1200, _fields_region, gz,
                    ("#2a3818", "#7a8a40", "#d8d090"), (0.3, 0.8), seed=11)
    return {"dressing": True}


def build_wheel(cards_dir, key, origin=(600.0, 0.0, 0.0)):
    """Steering wheel: a separate pivoted card layer. Pivot empty at the
    column (local (-0.55, 0.82, 1.05)); the wheel card rides the pivot and
    rotates in the card plane only (anim.apply_car keys wheel_deg). Ink
    #141018, 0.006 m (add_ink). The driver's hands grip the rim (rig.py)."""
    ox, oy, oz = origin
    png = os.path.join(cards_dir, "wheel.png")
    if not os.path.exists(png):
        looks.paint_wheel(png)
    pivot = bpy.data.objects.new("wheel_pivot", None)
    pivot.location = (ox - 0.55, oy + 0.82, oz + 1.05)
    pivot.rotation_mode = "QUATERNION"
    bpy.context.scene.collection.objects.link(pivot)
    mat = looks.card_material("wheel", png, png[:-4] + "_n.png", key)
    card = mesh.card_plane("wheel", 0.55, 0.55, mat, loc=pivot.location)
    add_ink(card, 0.006)
    card.parent = pivot
    card.location = (0, 0, 0)
    return {"pivot": pivot, "card": card}


def build_dials_mirror(cards_dir, origin=(600.0, 0.0, 0.0)):
    """Dashboard dial faces (painted PNGs, image_mat, emission 0.15), mirror
    + hanging ornament card on the windshield header. The ornament is a
    small painted charm on a thread, hung just below the mirror; it is a
    static card (no swing channel is keyed — the car's motion carries the
    beat)."""
    ox, oy, oz = origin
    png = os.path.join(cards_dir, "dial.png")
    if not os.path.exists(png):
        looks.paint_dial(png)
    mat = S.image_mat("dial", png, rough=0.55, emit=0.15, alpha=False)
    dials = []
    for i, dx in enumerate((-0.85, -0.25)):
        d = mesh.card_plane("dial_%d" % i, 0.22, 0.22, mat,
                            loc=(ox + dx, oy + 0.86, oz + 1.02))
        dials.append(d)
    mirror = mesh.card_plane("mirror", 0.30, 0.10,
                             S.flat_mat("mirror", "#3a3230", rough=0.4, metal=0.0, coat=0.3),
                             loc=(ox, oy + 1.0, oz + 1.38))
    opng = os.path.join(cards_dir, "ornament.png")
    if not os.path.exists(opng):
        looks.paint_ornament(opng)
    omat = S.image_mat("mirror_ornament", opng, rough=0.55, emit=0.0, alpha=True)
    ornament = mesh.card_plane("mirror_ornament", 0.12, 0.18, omat,
                               loc=(ox, oy + 1.0, oz + 1.22))
    return {"dials": dials, "mirror": mirror, "ornament": ornament}


def build_windshield(origin=(600.0, 0.0, 0.0)):
    """Windshield plane, tilted back 28 deg from vertical, near-clear glass
    (flat_mat, rough 0.05, coat 0.6, no tint cast), visible_shadow=False —
    glass must not cast a shadow bar across the driver."""
    ox, oy, oz = origin
    mat = S.flat_mat("glass", "#c8d4d8", rough=0.05, metal=0.0, coat=0.6)
    glass = S.plane("windshield", 2.4, 1.0, mat,
                    loc=(ox, oy + 1.05, oz + 1.15), rot=(math.radians(28), 0, 0))
    glass.visible_shadow = False
    return {"glass": glass}


def build_tree_cards(cards_dir, key):
    """Hero tree (Set 3): trunk card 2.6 x 0.9 m + canopy as a separate pivoted
    card layer 2.4 x 1.8 m (pivot at the trunk top, so it shudders and sways
    independently). 4.4 m tall total (2.6 m trunk + 1.8 m canopy above the
    pivot). Ink #141018 via add_ink: 0.012 m trunk, 0.008 m canopy.
    Shadow-only twin on the ground at TREE_SPOT, sized 2.4 x 4.4 m so it
    covers trunk + canopy, not the canopy alone."""
    x, y = terrain.TREE_SPOT
    z = S.road_gz(x, y)
    trunk_png = os.path.join(cards_dir, "tree_trunk.png")
    canopy_png = os.path.join(cards_dir, "tree_canopy.png")
    if not os.path.exists(trunk_png):
        looks.paint_tree_trunk(trunk_png)
    if not os.path.exists(canopy_png):
        looks.paint_tree_canopy(canopy_png)
    trunk_mat = looks.card_material("tree_trunk", trunk_png, trunk_png[:-4] + "_n.png", key)
    trunk = mesh.card_plane("tree_trunk", 0.9, 2.6, trunk_mat, loc=(x, y, z + 1.3))
    add_ink(trunk, 0.012)
    pivot = bpy.data.objects.new("canopy_pivot", None)
    pivot.location = (x, y, z + 2.6)
    pivot.rotation_mode = "QUATERNION"
    bpy.context.scene.collection.objects.link(pivot)
    canopy_mat = looks.card_material("tree_canopy", canopy_png, canopy_png[:-4] + "_n.png", key)
    canopy = mesh.card_plane("tree_canopy", 2.4, 1.8, canopy_mat, loc=(0, 0, 0.9))
    add_ink(canopy, 0.008)
    canopy.parent = pivot
    twin = mesh.shadow_twin("tree_shadow", 2.4, 4.4, (x, y, z + 0.02))
    # invisible (scale 0) until the f80 pop (beat 2 starts f61; pop f80-85)
    trunk.scale = (0.0, 0.0, 0.0)
    pivot.scale = (0.0, 0.0, 0.0)
    twin.scale = (0.0, 0.0, 0.0)
    return {"trunk": trunk, "canopy_pivot": pivot, "canopy": canopy,
            "twin": twin, "spot": terrain.TREE_SPOT, "base_z": z}


def build_car(cards_dir, key):
    """Hero car: hand-drawn RED body card (~4.4 m long x 1.5 m tall, side
    view) + 4 spinning wheel layers (spun by anim.apply_car) + shadow-only
    twin. Side view only — no shot uses a front/rear view, so none is built.
    Ink #141018, 0.006-0.012 m on the card edges."""
    png = os.path.join(cards_dir, "car_body.png")
    if not os.path.exists(png):
        looks.paint_car_body(png)
    mat = looks.card_material("car_body", png, png[:-4] + "_n.png", key)
    body = mesh.card_plane("car_body", 4.4, 1.5, mat, loc=(0, -20, 0.9))
    add_ink(body, 0.010)
    wheels = []
    # 4 layers: near-side pair (dz +0.02) and far-side pair (dz -0.02),
    # same x so the side view reads as two wheels; all four spin.
    for i, (dx, dz) in enumerate(((-1.5, 0.02), (1.5, 0.02), (-1.5, -0.02), (1.5, -0.02))):
        w = mesh.card_plane("car_wheel_%d" % i, 0.62, 0.62,
                            S.flat_mat("car_wheel", "#1a1410", rough=0.9),
                            loc=(dx, -20, 0.35))
        w.parent = body
        # B4: card_plane is an XY plane (normal +Z), so -0.55 belongs on
        # local Y (0.55 m BELOW the body centre, world z 0.35), not on
        # local Z (0.55 m BEHIND the card, where the wheels hid and only
        # their tops poked above the roofline as black trapezoids).
        w.location = (dx, -0.55, dz)
        wheels.append(w)
    twin = mesh.shadow_twin("car_shadow", 4.4, 1.5, (0, -20, 0.02))
    return {"body": body, "wheels": wheels, "twin": twin, "colour": CAR_RED}
