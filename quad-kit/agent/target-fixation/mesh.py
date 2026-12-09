"""Target Fixation — mesh.py (Phase 5).

Small mesh builders the film's modules share. Kit helpers used
(grep-verified present in the clean Viral clone):
  props_lib.MB        : mesh builder (box / grid / tube)
  props_lib.tex_mat   : texture gives luminance, we choose the colour
  cow3d/toon_cow.py   : add_ink (inverted-hull ink on card edges)

Cards stay exactly parallel to the camera every frame (Copy Rotation from
the camera is applied by the render driver per frame, kit rule 9); these
builders only make the geometry.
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
                    os.path.join("rick-match", "stories", "01-salted-cows"),
                    os.path.join("rick-match", "stories", "01-salted-cows", "cow3d")):
            p = os.path.join(r, sub)
            if os.path.isdir(p) and p not in sys.path:
                sys.path.insert(0, p)


_kit_paths()
try:
    import bpy
    import props_lib as P
    from toon_cow import add_ink
except ImportError as e:
    raise RuntimeError("mesh.py: kit helper missing (%s); "
                       "link /opt/cartoon-kit at the kit root (SKILL.md §2)" % e)

INK = "#141018"


def link(obj, coll=None):
    coll = coll or bpy.context.scene.collection
    if obj.name not in coll.objects:
        coll.objects.link(obj)
    return obj


def card_plane(name, w, h, mat, loc=(0, 0, 0)):
    """A flat card plane (w x h metres) with UVs, QUATERNION rotation so the
    driver can copy the camera rotation onto it every frame. Ink hulls on
    cards never cast shadows (kit rule) — the shadow comes from the twin."""
    me = bpy.data.meshes.new(name)
    vs = [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)]
    me.from_pydata(vs, [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for poly in me.polygons:
        for li in poly.loop_indices:
            v = vs[me.loops[li].vertex_index]
            uv.data[li].uv = ((v[0] + w / 2) / w, (v[1] + h / 2) / h)
    if mat is not None:
        me.materials.append(mat)
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_mode = "QUATERNION"
    o.visible_shadow = False
    return link(o)


def shadow_twin(name, w, h, loc, sun_az_deg=-50.0):
    """Shadow-only twin: a flat black card laid on the ground plane, rotated
    to face the one sun (sun azimuth -50 deg), casting the card's real shadow.
    The painted card itself has visible_shadow=False on its ink hull; the twin
    is what the sun sees."""
    import math
    me = bpy.data.meshes.new(name)
    vs = [(-w / 2, -h / 2, 0), (w / 2, -h / 2, 0), (w / 2, h / 2, 0), (-w / 2, h / 2, 0)]
    me.from_pydata(vs, [], [(0, 1, 2, 3)])
    m = bpy.data.materials.get("shadow_twin")
    if m is None:
        m = bpy.data.materials.new("shadow_twin")
        m.use_nodes = True
        bsdf = m.node_tree.nodes["Principled BSDF"]
        bsdf.inputs["Base Color"].default_value = (0.0, 0.0, 0.0, 1.0)
        bsdf.inputs["Alpha"].default_value = 0.85
        try:
            m.surface_render_method = "DITHERED"
        except Exception:
            pass
    me.materials.append(m)
    o = bpy.data.objects.new(name, me)
    o.location = loc
    o.rotation_euler = (0, 0, math.radians(sun_az_deg))
    return link(o)


def ground_patch(name, cx, cy, r, gz, bump=0.08, res=24):
    """A small fbm-displaced ground disc (root mound under the tree).
    Height comes from sets.fbm (kit helper), so the patch matches the road.
    The disc gets a real flat dirt material — without one it would render
    as a pale grey untextured disc."""
    import math
    sys.path.insert(0, os.path.join(os.environ.get("KIT_ROOT", "/opt/cartoon-kit"),
                                    "rick-match", "stories", "01-salted-cows"))
    import sets as S
    vs, fs = [], []
    for j in range(res + 1):
        for i in range(res + 1):
            a = 2 * math.pi * i / res
            rr = r * j / res
            x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
            z = gz(x, y) + bump * S.fbm(x, y, s=0.35, seed=3.0)
            vs.append((x, y, z))
    for j in range(res):
        for i in range(res):
            a = j * (res + 1) + i
            fs.append((a, a + 1, a + res + 2, a + res + 1))
    me = bpy.data.meshes.new(name)
    me.from_pydata(vs, [], fs)
    me.materials.append(S.flat_mat("tree_mound", "#6a5a44", rough=0.9))
    o = bpy.data.objects.new(name, me)
    return link(o)


def add_card_ink(obj, thick):
    """Inverted-hull ink on a card's edges (kit toon_cow.add_ink)."""
    return add_ink(obj, thick)
