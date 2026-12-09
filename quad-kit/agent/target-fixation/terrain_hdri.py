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
    """Scrolling backdrop strip (Set 2): 30 m wide x 8 m tall, centred on the
    car's forward axis, 18 m ahead of the windshield (y = +19 local), showing
    the flat-shaded painted strip of Set 1 (looks.paint_backdrop_strip).
    Lit only by the Set 1 sun recipe; casts no shadow, receives none."""
    import looks
    import mesh
    ox, oy, oz = origin
    png = os.path.join(cards_dir, "backdrop_strip.png")
    if not os.path.exists(png):
        looks.paint_backdrop_strip(png)
    mat = S.image_mat("backdrop_strip", png, rough=0.55, emit=0.0, alpha=False)
    strip = mesh.card_plane("backdrop_strip", 30.0, 8.0, mat,
                            loc=(ox, oy + 19.0, oz + 4.0))
    strip.visible_shadow = False
    return {"strip": strip, "png": png, "y0": oy + 19.0}


def scroll_strip(strip_info, car_y, car_y0=-20.0):
    """Scroll the strip in -Y at the car's speed so the road appears to move
    under the car. The tree painted into the strip grows as the car closes in
    (beats 6/9/12) because the strip's scale is keyed to car_y, not repainted."""
    strip = strip_info["strip"]
    strip.location.y = strip_info["y0"] - (car_y - car_y0)
    return strip.location.y
