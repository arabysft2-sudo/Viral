"""Spec reader: turns one of Araby's character spec JSONs (characters/specs/*.json) into a resolved card description.

Every key/value that appears in the 52 specs is handled here or in draw.py. Specs that only NAME an outfit (boss, inspector,
passenger, tycoon, townsperson 'jacket') or leave parts empty (engineer) are expanded from their _doc text into the same
layer list the other specs use (presets below, written from each _doc, not from any kit character)."""
import json, os, copy

HAIR = {"black": "#26212b", "dark": "#3b2c27", "brown": "#6e4a30", "auburn": "#8c3f24", "ginger": "#c9692c", "red": "#b9442c",
        "blond": "#e2c06c", "blonde": "#e2c06c", "grey": "#9c989f", "gray": "#9c989f", "white": "#ece8e3"}
SKIN = "#fbf1e8"

BUILD = {   # half width (hu), torso height (hu), shape
    "slim":   dict(W=0.64, H=0.95, shape="pill"),
    "medium": dict(W=0.80, H=0.95, shape="pill"),
    "stout":  dict(W=0.96, H=0.95, shape="egg"),
    "curvy":  dict(W=0.84, H=0.95, shape="pear"),
    "kid":    dict(W=0.70, H=0.72, shape="pill"),
}

# ---------------------------------------------------------------- named-outfit presets (from each spec's _doc)
PRESETS = {
    "boss": dict(   # egg body, mustard vest, shirt V, bow tie, 5 gold buttons, 3 welt pockets, gold chain; grey hair; bowler; cane
        hair=dict(style="bald_sides", colour="#5e565c"), face=dict(eyeSize=0.95, browThick=1.45, mouthWidth=1.05),
        hat=dict(kind="bowler", crown="#3a3438", band="#1f1a1e"),
        torso=dict(body=dict(build="stout", W=1.0, H=1.0), outfit=dict(trousers="#3c3640", layers=[
            dict(t="shirt", color="#f4eeec", collar="none"),
            dict(t="jacket", color="#d2a13a", lapels=False, buttons=5, buttonColor="#f2c64a", tip=0.6, openW=0.34, welts=3, vest=True),
            dict(t="bowtie", color="#5a2140"),
            dict(t="chain", color="#e9c04a", y=0.42)])),
        limbs=dict(legLen=1.18, armLen=0.95)),
    "inspector": dict(   # white hair under an officer cap (blue crown, black band + visor, gold piping + winged badge); navy coat
        hair=dict(style="lobe", colour="#ddd5d8"), face=dict(eyeSize=0.95, browThick=1.4, mouthWidth=0.9),
        hat=dict(kind="officer", crownLit="#3a5aa8", crownMid="#2f4c92", crownDark="#233a72", band="#16121a", visor="#16121a", gold="#e0b84a", wings=True),
        torso=dict(body=dict(build="slim", W=0.72, H=1.0), outfit=dict(trousers="#1e2438", layers=[
            dict(t="coat", color="#26335a", lapels=False, buttons=4, buttonColor="#e0b84a", tip=0.92, openW=0.12, collarButtons=2),
            dict(t="pocket", x=0.5, y=0.68, w=0.24, h=0.1, color="#34457a", flap=True),
            dict(t="belt", y=0.22, h=0.06, color="#16121a", buckle="#e0b84a")])),
        limbs=dict(legLen=1.34, armLen=0.96)),
    "passenger": dict(   # top hat (gold band + gold brim trim), purple lined suit, V lapels, shirt sliver, dotted tie, 2 buttons, 2 welts
        hair=dict(style="short", colour="#3f3238"), face=dict(eyeSize=0.98, browThick=1.3, mouthWidth=0.9),
        hat=dict(kind="tophat", crown="#211b26", band="#d8ae3c", trim="#d8ae3c"),
        torso=dict(body=dict(build="slim", W=0.7, H=1.02), outfit=dict(trousers="#3a2448", layers=[
            dict(t="shirt", color="#f4eeec", collar="none"),
            dict(t="tie", color="#2a2030", dots="#e8dcc8"),
            dict(t="jacket", color="#6a3f8e", lapels=True, buttons=2, buttonColor="#2a1c34", tip=0.5, openW=0.3,
                 pattern=dict(type="stripes", color="#5c3580", vertical=True, every=0.09, width=0.012), welts=2)])),
        limbs=dict(legLen=1.34, armLen=0.95)),
    "tycoon": dict(   # black hair + silver wings; top hat gold band/trim; tall pill black frock coat, charcoal lapels, 4 gold buttons, chain + fob, rose
        hair=dict(style="lobe", colour="#211b26", wings="#a79a9c"), face=dict(eyeSize=0.95, browThick=1.5, mouthWidth=0.95),
        hat=dict(kind="tophat", crown="#1c1720", band="#d8ae3c", trim="#d8ae3c", height=1.05),
        torso=dict(body=dict(build="slim", W=0.74, H=1.08), outfit=dict(trousers="#1c1820", layers=[
            dict(t="shirt", color="#f4eeec", collar="point"),
            dict(t="tie", color="#1c1720"),
            dict(t="coat", color="#26212c", lapels=True, lapelColor="#4a4452", buttons=4, buttonColor="#e9c04a", tip=0.48, openW=0.32, tails=True),
            dict(t="chain", color="#e9c04a", y=0.38, fob=True),
            dict(t="rose", color="#c8283a", x=-0.45, y=0.8)])),
        limbs=dict(legLen=1.34, armLen=0.95)),
    "jacket": dict(   # townsperson: brown hair on the sides under a grey bowler; brown jacket, lapels, shirt V, dotted tie, 1 button, welt
        hair=dict(style="lobe", colour="#7e5c48"), face=dict(eyeSize=0.98, browThick=1.3, mouthWidth=0.95),
        torso=dict(body=dict(build="medium", W=0.8, H=0.98), outfit=dict(trousers="#4a4048", layers=[
            dict(t="shirt", color="#efe8dc", collar="none"),
            dict(t="tie", color="#6a2a30", dots="#e8d0b0"),
            dict(t="jacket", color="#7a5640", lapels=True, buttons=1, buttonColor="#3a2a22", tip=0.42, openW=0.36, welts=1, rim=True)])),
        limbs=dict(legLen=1.3, armLen=0.95)),
    "engineer": dict(   # 'The young engineer': hickory-stripe engineer cap; inferred: work shirt, denim bib overalls, red neckerchief
        hair=dict(style="short", colour="brown"), face=dict(eyeSize=1.02, browThick=1.3, mouthWidth=0.95),
        torso=dict(body=dict(build="slim", W=0.68, H=0.94), outfit=dict(trousers="#3d5a86", layers=[
            dict(t="shirt", color="#d9cdb4", collar="point"),
            dict(t="apron", color="#3d5a86", bib=0.55, width=0.86, bibW=0.56, overalls=True),
            dict(t="scarf", color="#c23a32", tail=0.22)])),
        limbs=dict(legLen=1.34, armLen=0.95)),
}

HAT_DEFAULTS = {
    "bowler": dict(crown="#3a3438", band="#1f1a1e"),
    "tophat": dict(crown="#211b26", band="#d8ae3c", trim="#d8ae3c"),
    "officer": dict(crownLit="#3a5aa8", crownMid="#2f4c92", crownDark="#233a72", band="#16121a", visor="#16121a", gold="#e0b84a"),
    "flatcap": dict(crown="#7a7470", band="#4e4a48"),
    "beanie": dict(crown="#2f4566", cuff=None),
    "ballcap": dict(crown="#c8562e", bill=None),
    "headscarf": dict(crown="#c23a32"),
    "headband": dict(crown="#c23a32"),
    "strawhat": dict(crown="#e2c47a", band="#8a4a2a"),
    "diver": dict(shell="#c79a3e", trim="#7e5d22"),
    "chef": dict(crown="#fbf8f4"),
    "hickory": dict(crown="#3f5f9a", stripe="#f2efe8"),
}


def hair_colour(c, fallback="#3b2c27"):
    if not c: return fallback
    if isinstance(c, str) and c.startswith("#"): return c
    return HAIR.get(str(c).lower(), fallback)


def load(path):
    d = json.load(open(path))
    role = d.get("id") or os.path.splitext(os.path.basename(path))[0]
    return resolve(d, role)


def _merge(base, over):
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict) and v: out[k] = _merge(out[k], v)
        elif v not in (None, {}, []) or k not in out: out[k] = copy.deepcopy(v)
    return out


DOC_FIX = {   # where a spec value contradicts its own _doc, the _doc's stated intent wins (listed in the report)
    "br_maya": {"hair": {"style": "bob"}},   # _doc: "a sharp black bob ... black bob = the helmet shape nobody else has" (spec says bun)
}


def resolve(d, role):
    """-> dict with every part filled in (hair, face, facial hair, glasses, hat, body, layers, skirt, limbs, props)."""
    d = copy.deepcopy(d)
    for k, v in DOC_FIX.get(role, {}).items(): d[k] = _merge(d.get(k) or {}, v)
    outfit = (d.get("torso") or {}).get("outfit")
    preset_key = outfit if isinstance(outfit, str) else ("engineer" if role == "engineer" else None)
    if preset_key in PRESETS:
        P = PRESETS[preset_key]
        torso = d.get("torso") or {}
        beltY = torso.get("beltY")
        d["torso"] = copy.deepcopy(P["torso"])
        if beltY is not None:
            for L in d["torso"]["outfit"]["layers"]:
                if L["t"] == "belt": L["y"] = beltY
        for k in ("hair", "face", "limbs"):
            d[k] = _merge(P.get(k, {}), d.get(k) or {})
        if P.get("hat") and ((d.get("hat") or {}).get("kind") in (None, P["hat"]["kind"])):
            d["hat"] = _merge(P["hat"], d.get("hat") or {})
    head = d.get("head") or {}
    hair = dict(d.get("hair") or {})
    if not hair:   # head-tracked specs (boss / townsperson ...) give colours on head + backHair
        hair = dict(style="lobe", colour=head.get("hairLit") or (d.get("backHair") or {}).get("color") or "dark")
    hair["colour"] = hair_colour(head.get("hairLit") if (head.get("hairLit") and not (d.get("hair") or {}).get("colour")) else hair.get("colour"))
    if head.get("hairHi") and head.get("hairHi") != head.get("hairLit"): hair.setdefault("wings", head["hairHi"])
    if head.get("hairDark"): hair.setdefault("dark", head["hairDark"])
    bh = d.get("backHair") or {}
    if bh: hair["back"] = hair_colour(bh.get("color"), hair["colour"])
    hair.setdefault("style", "lobe"); hair.setdefault("seed", 1)
    face = dict(eyeSize=1.0, browThick=1.3, mouthWidth=1.0, mouthSize=1.0); face.update(d.get("face") or {})
    fh = d.get("facialHair") or None
    if fh:
        fh = dict(fh); fh["color"] = hair_colour(fh.get("colour"), hair["colour"]); fh.setdefault("scale", 1.0)
    gl = d.get("glasses") or None
    hat = dict(d.get("hat") or {"kind": "none"})
    kind = hat.get("kind", "none")
    if kind == "sun": kind = hat["kind"] = "strawhat"
    if kind in HAT_DEFAULTS:
        for k, v in HAT_DEFAULTS[kind].items():
            if hat.get(k) is None and v is not None: hat[k] = v
    torso = d.get("torso") or {}
    body = dict(torso.get("body") or {})
    build = body.get("build", "medium"); B = BUILD.get(build, BUILD["medium"])
    body.setdefault("W", B["W"]); body.setdefault("H", B["H"]); body["shape"] = B["shape"]; body["build"] = build
    of = torso.get("outfit") if isinstance(torso.get("outfit"), dict) else {}
    layers = copy.deepcopy(of.get("layers") or [])
    if not layers: layers = [dict(t="shirt", color="#d8d0c4", collar="point")]
    limbs = dict(legLen=1.3, armLen=0.95, width=0.058, handR=0.06); limbs.update(d.get("limbs") or {})
    if build == "kid": limbs.setdefault("legLen", 0.72)
    return dict(role=role, name=d.get("name") or role, doc=d.get("_doc", ""), hair=hair, face=face, facialHair=fh, glasses=gl, hat=hat,
                body=body, layers=layers, skirt=of.get("skirt"), trousers=of.get("trousers"), limbs=limbs,
                props=d.get("props") or [], hide=d.get("hide") or [], skin=SKIN, preset=preset_key)
