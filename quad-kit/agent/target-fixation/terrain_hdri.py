"""Target Fixation — terrain_hdri.py (Phase 5).

Sky + scrolling backdrop strip. Kit helpers used (grep-verified present):
  sets.sky / sky_sun_az : Poly Haven puresky HDRI, split camera vs lighting
                          branches (lighting branch clamped so the HDRI sun
                          never makes a second shadow)
  sets.image_mat        : painted PNG as a material (backdrop strip)
  sets.flat_mat         : flat colour material (glass uses this in props.py)

Day sky (S7 road noon, sets.md): kloofendal_48d_partly_cloudy_puresky_4k,
sky_only (1.05, 0.85), sun_az -50, sat 1.35. Camera branch may drift for
cloud motion at 1.4 deg/s; lighting branch never moves.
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
    raise RuntimeError("terrain_hdri.py: kit helper missing (%s); "
                       "link /opt/cartoon-kit at the kit root (SKILL.md §2)" % e)

HDRI = "kloofendal_48d_partly_cloudy_puresky_4k.hdr"
SUN_AZ = -50
CLOUD_DRIFT_DEG_PER_S = 1.4


def build_sky():
    """S7 road-noon sky. Returns the sun azimuth the light rig must match."""
    S.sky(HDRI, 1.0, sky_only=(1.05, 0.85), sun_az=SUN_AZ, sat=1.35)
    return {"hdri": HDRI, "sun_az": S.sky_sun_az(SUN_AZ), "sat": 1.35}


def cloud_drift_deg(frame, fps=30):
    """Camera-branch cloud drift: 1.4 deg/s. Lighting branch never moves."""
    return CLOUD_DRIFT_DEG_PER_S * (frame - 1) / fps


def build_backdrop_strip(cards_dir, origin=(600.0, 0.0, 0.0)):
    """Scrolling backdrop strip (Set 2): 30 m wide x 16 m tall, centred on the
    car's forward axis, 18 m ahead of the windshield (y = +19 local), showing
    the flat-shaded painted strip of Set 1 (looks.paint_backdrop_strip).
    Lit only by the Set 1 sun recipe; casts no shadow, receives none.
    The strip NEVER translates in -Y (see scroll_strip): it stays fixed at
    y0 = +19 and the distance the car has travelled drives its SCALE, so it
    is always in front of the interior cameras. The render driver rotates it
    to face the camera every frame (kit rule 9)."""
    import looks
    import mesh
    ox, oy, oz = origin
    png = os.path.join(cards_dir, "backdrop_strip.png")
    if not os.path.exists(png):
        looks.paint_backdrop_strip(png)
    # B7: the strip faces -Y (toward the interior cameras) while the sun sits
    # in the +Y sky, so its camera-facing side got no direct sun and rendered
    # dark through the glass (S11 flat grey-blue void). Make the painted
    # backdrop self-lit, per the kit's backdrop convention (sets.scroll_mat
    # uses emit for backdrops). Start emit 0.6; tune on the next test render
    # against the S11 frame.
    mat = S.image_mat("backdrop_strip", png, rough=0.55, emit=0.6, alpha=False)
    strip = mesh.card_plane("backdrop_strip", 30.0, 16.0, mat,
                            loc=(ox, oy + 19.0, oz + 4.0))
    strip.visible_shadow = False
    return {"strip": strip, "png": png, "y0": oy + 19.0, "z0": oz + 4.0,
            "width": 30.0, "height": 16.0}


def scroll_strip(strip_info, car_y, car_y0=-20.0):
    """Keep the strip fixed 18 m ahead of the windshield and grow it as the
    car closes in. FIX ROUND 3: the old formula translated the plane in -Y
    by the distance travelled (strip.location.y = y0 - (car_y - car_y0)),
    which drove it straight through the cabin and behind the interior
    cameras — in S03 it sat at y = -3.1..-11.0 while the cameras sit at
    y = -0.9..-0.55, so it was never visible through the windshield. A
    backdrop plane 18 m ahead cannot scroll 114 m in -Y and stay in front
    of the camera; the travelled distance is therefore spent on SCALE
    (the painted tree/road grows as the car closes in) instead of on
    translation: s = 1 + travelled/80 (~1.25% per metre), capped at 2x so
    the painted hills/road never overflow the frame. The render driver
    rotates the strip to face the camera every frame (kit rule 9).
    Returns (strip_y, scale)."""
    strip = strip_info["strip"]
    travelled = car_y - car_y0
    strip.location.y = strip_info["y0"]
    scale = min(2.0, 1.0 + travelled / 80.0)
    strip.scale = (scale, scale, scale)
    return strip.location.y, scale
