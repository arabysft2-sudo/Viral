"""Target Fixation — looks.py (Phase 5).

Paints the film's hand-drawn cards with PIL and the kit's paint pipeline,
and wraps the kit card material. No Poly Haven model is used for the car,
the tree, the wheel or the driver: all four are hand-drawn cards by design
(sets.md Set 3, characters.md).

Kit helpers used (all grep-verified present in the clean Viral clone):
  kit2/flat_paint.py : normal_map (blurred-silhouette bump normal map)
                       — imported LAZILY inside _normal_map only (see below)
  kit2/flatshade.py  : card_material (normal-map half-Lambert card light)

LAZY flat_paint (fix round): flat_paint.py imports PIL and scipy at its
module level, and Blender 5.3.1's bundled Python ships NEITHER (it bundles
numpy only; Pillow is the manual's own example of a wheel to bundle). This
module used to import flat_paint at the top, so the render driver died at
its fail-fast import before rendering a frame. flat_paint is now imported
inside _normal_map() only — the one place that needs it — so importing
looks.py inside Blender is safe. The paint_* functions run in prep on
system Python (which has numpy/Pillow/scipy); at render time the PNGs
already exist, so paint_* never runs. Ink on cards is drawn here with PIL
lines (ImageDraw); the inverted-hull ink (toon_cow.add_ink) is called by
props.py, not here. No kit2/rick10.py or cow3d/toon_cow.add_ink import
lives in this file.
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
        for sub in ("", "rick-match", os.path.join("rick-match", "kit2"),
                    os.path.join("rick-match", "stories", "01-salted-cows"),
                    os.path.join("rick-match", "stories", "01-salted-cows", "cow3d")):
            p = os.path.join(r, sub)
            if os.path.isdir(p) and p not in sys.path:
                sys.path.insert(0, p)


_kit_paths()
try:
    import flatshade
except ImportError as e:  # Blender runtime: fail fast, name the helper
    raise RuntimeError("looks.py: kit paint helper missing (%s); "
                       "link /opt/cartoon-kit at the kit root (SKILL.md §2)" % e)

INK = "#141018"
CAR_RED = "#b81f24"       # car body RED, always (beat-sheet / characters.md)
CAR_RED_DARK = "#7e161b"
CAR_RED_LIFT = "#d8402e"  # gloss band = the part's own colour lifted, never white
TRUNK = "#5a4632"
CANOPY = "#4a6a3a"
CANOPY_DRY = "#8a7a3a"
WHEEL_RIM = "#3a3230"


def _hex_rgba(hexcol, alpha):
    h = hexcol.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha)


def _normal_map(png_path, rad=0.05):
    """Write the kit's blurred-silhouette normal map next to a painted PNG.
    Lazy flat_paint import: flat_paint needs PIL + scipy, which Blender's
    bundled Python does not ship — this runs in prep (system Python) only."""
    import flat_paint as FP
    import numpy as np
    from PIL import Image
    im = np.asarray(Image.open(png_path).convert("RGBA"), float)[..., 3] / 255.0
    FP.normal_map(im, png_path[:-4] + "_n.png", rad=rad)


def _save(im, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path)
    _normal_map(path)


def paint_car_body(path, w=1200, h=420):
    """Red car, side view (~4.4 m long x 1.5 m tall card). PIL-painted:
    wonky hand-drawn outline, red body, darker lower band, lacquer sheen
    panels (the body's own red lifted, never a white gloss), ink outline.
    The sheen is painted here with PIL: a translucent band of CAR_RED_LIFT
    over the upper body (the kit lacquer() fill function cannot work on a
    PIL image — it returns a kit-Canvas fill — so the dead lacquer() call
    was removed and the sheen is drawn directly).
    Windows are separate panes painted into the same card; the four wheels
    are separate layers built by props.build_car (spun by anim.apply_car)."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # body: long wonky slab with a cabin hump (hand-drawn, no straight lines)
    body = [(40, 300), (60, 210), (180, 190), (330, 150), (430, 145),
            (560, 150), (700, 185), (980, 195), (1130, 230), (1160, 300),
            (1140, 340), (80, 340), (45, 320)]
    d.polygon(body, fill=CAR_RED)
    d.polygon([(60, 300), (1140, 300), (1140, 340), (80, 340)], fill=CAR_RED_DARK)
    # cabin windows (two panes, pale glass, no ink fill)
    d.polygon([(360, 165), (430, 160), (540, 160), (540, 195), (360, 195)], fill="#c8d4d8")
    d.polygon([(570, 160), (680, 185), (680, 195), (570, 195)], fill="#b8c4c8")
    # lacquer sheen (PIL): the body's own red lifted, translucent, over the
    # upper body; a darker lifted band low down. Never a white gloss.
    sheen = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sheen)
    sd.polygon([(180, 200), (700, 192), (980, 202), (700, 218), (180, 214)],
               fill=_hex_rgba(CAR_RED_LIFT, 70))
    sd.polygon([(80, 300), (1140, 300), (1140, 318), (80, 318)],
               fill=_hex_rgba(CAR_RED_DARK, 60))
    im = Image.alpha_composite(im, sheen)
    _save(im, path)
    return path


def paint_tree_trunk(path, w=360, h=1040):
    """Gnarled trunk, 2.6 m tall x 0.9 m wide card. Bark: dark #5a4632 with
    pine_bark luminance re-tint in the material (props_lib.tex_mat gives
    luminance, we choose the colour); ink outline #141018."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    trunk = [(120, 1040), (130, 700), (110, 420), (140, 180), (170, 60),
             (210, 55), (225, 200), (250, 430), (235, 700), (245, 1040)]
    d.polygon(trunk, fill=TRUNK)
    # dry branches reaching up (sparse, hand-drawn)
    for (x0, y0, x1, y1) in [(180, 200, 90, 90), (195, 160, 290, 70),
                             (185, 260, 80, 180), (200, 240, 300, 170)]:
        d.line([(x0, y0), (x1, y1)], fill=TRUNK, width=14)
        d.line([(x0, y0), (x1, y1)], fill=INK, width=2)
    d.line(trunk + [trunk[0]], fill=INK, width=6)
    _save(im, path)
    return path


def paint_tree_canopy(path, w=960, h=720):
    """Dense canopy, 2.4 m wide x 1.8 m tall card, pivoted at the trunk top.
    Deep green #4a6a3a with dry #8a7a3a tips; ink outline #141018."""
    from PIL import Image, ImageDraw
    import random
    rng = random.Random(11)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for _ in range(90):
        cx = rng.randint(90, w - 90)
        cy = rng.randint(90, h - 140)
        r = rng.randint(38, 95)
        col = CANOPY if rng.random() < 0.75 else CANOPY_DRY
        d.ellipse([cx - r, cy - r * 0.75, cx + r, cy + r * 0.75], fill=col)
    d.rectangle([0, 0, w, h], outline=INK, width=0)  # no frame; outline is the blobs
    _save(im, path)
    return path


def paint_wheel(path, w=480, h=480):
    """Steering wheel: rim + 3 spokes + hub, one PNG on a pivot card.
    Dark matte #3a3230, ink #141018; the pivot rotates in the card plane only."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy, r = w // 2, h // 2, 200
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHEEL_RIM, width=34)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=4)
    for ang in (90, 210, 330):
        import math
        a = math.radians(ang)
        d.line([(cx, cy), (cx + int(r * 0.92 * math.cos(a)), cy - int(r * 0.92 * math.sin(a)))],
               fill=WHEEL_RIM, width=26)
    d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=WHEEL_RIM, outline=INK, width=4)
    _save(im, path)
    return path


def paint_dial(path, w=200, h=200, needle_deg=-40.0):
    """Round dashboard dial: painted face, needle, worn edges. Emission 0.15
    in the material (props.py) so the dials read in the sun."""
    from PIL import Image, ImageDraw
    import math
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([8, 8, w - 8, h - 8], fill="#e8ddc0", outline=INK, width=5)
    for i in range(9):
        a = math.radians(210 - i * 30)
        x0 = 100 + int(78 * math.cos(a)); y0 = 100 - int(78 * math.sin(a))
        x1 = 100 + int(66 * math.cos(a)); y1 = 100 - int(66 * math.sin(a))
        d.line([(x0, y0), (x1, y1)], fill=INK, width=4)
    a = math.radians(needle_deg)
    d.line([(100, 100), (100 + int(70 * math.cos(a)), 100 - int(70 * math.sin(a)))],
           fill="#a02020", width=6)
    d.ellipse([92, 92, 108, 108], fill=INK)
    _save(im, path)
    return path


def paint_backdrop_strip(path, w=2400, h=640):
    """The scrolling backdrop strip (sets.md Set 2): a flat-shaded painted
    strip of Set 1 — sky gradient, hill silhouette, road with centreline
    dashes — as one wide PNG. The strip and the real Set 3 tree are never
    visible in the same shot, so they can never disagree. The tree is painted
    into the strip as a small distant shape that grows as the car closes in
    (the strip scrolls; the shape's size is keyed by anim, not repainted)."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in range(0, 300):  # sky gradient, pale desert noon
        t = y / 300.0
        d.line([(0, y), (w, y)], fill=(int(214 + 20 * t), int(222 + 10 * t), int(226 - 6 * t)))
    d.polygon([(0, 300), (300, 250), (700, 285), (1100, 240), (1600, 280),
               (2000, 250), (2400, 290), (2400, 340), (0, 340)], fill="#8a9a5a")
    d.rectangle([0, 340, w, h], fill="#b09a7a")  # road surface
    d.rectangle([0, 470, w, 500], fill="#8a7a5a")  # road band
    for x in range(0, w, 160):  # centreline dashes
        d.rectangle([x, 480, x + 90, 492], fill="#e8e0c8")
    # distant tree shape (small; grows as the car closes — the strip scrolls
    # via anim.apply_backdrop, which wraps terrain_hdri.scroll_strip)
    d.polygon([(1180, 470), (1195, 380), (1210, 470)], fill=TRUNK)
    d.ellipse([1160, 330, 1250, 400], fill=CANOPY)
    _save(im, path)
    return path


def paint_ornament(path, w=120, h=180):
    """Hanging mirror ornament: a small painted charm (gold diamond + red
    bead) on a thread, hung below the rear-view mirror (props.py)."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(w // 2, 0), (w // 2, 60)], fill=INK, width=4)  # thread
    d.polygon([(w // 2, 60), (w - 10, 110), (w // 2, 170), (10, 110)],
              fill="#c8a03a", outline=INK)  # gold diamond charm
    d.ellipse([w // 2 - 12, 98, w // 2 + 12, 122], fill=CAR_RED, outline=INK)
    _save(im, path)
    return path


def card_material(name, png, nrm_png, key, **kw):
    """flatshade.card_material with the kit's card defaults (rough 0.7,
    Specular IOR Level 0.1, gloss band = own colour lifted, never white)."""
    kw.setdefault("rough", 0.7)
    kw.setdefault("spec", 0.1)
    return flatshade.card_material(name, png, nrm_png, key, **kw)


def paint_all(cards_dir):
    """Paint every film card PNG (+ _n normal maps) into cards_dir.
    Called by the render workflow's prep step if the cards are missing."""
    import os
    os.makedirs(cards_dir, exist_ok=True)
    out = {}
    out["car_body.png"] = paint_car_body(os.path.join(cards_dir, "car_body.png"))
    out["tree_trunk.png"] = paint_tree_trunk(os.path.join(cards_dir, "tree_trunk.png"))
    out["tree_canopy.png"] = paint_tree_canopy(os.path.join(cards_dir, "tree_canopy.png"))
    out["wheel.png"] = paint_wheel(os.path.join(cards_dir, "wheel.png"))
    out["dial.png"] = paint_dial(os.path.join(cards_dir, "dial.png"))
    out["ornament.png"] = paint_ornament(os.path.join(cards_dir, "ornament.png"))
    out["backdrop_strip.png"] = paint_backdrop_strip(os.path.join(cards_dir, "backdrop_strip.png"))
    return out
