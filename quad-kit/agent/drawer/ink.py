"""Hand-drawn ink + flat-fill painter for the character card drawer (Redrawn, 2026-12-09).

Pure python (numpy + Pillow + scipy). Everything is drawn in HEAD UNITS (hu): origin = the head centre, x right, y DOWN,
1 hu = R output pixels (the kit's R = 160). Rasterised at SS x supersampling and downscaled (premultiplied) so edges are soft.

Look (the Cartoon Shorts Kit's card style, re-implemented here, no kit art reused):
  - one dark ink line round every piece, a slight hand wobble (low-frequency noise along the path, seeded), and a varying
    weight: heavier on the bottom-right of a shape, lighter top-left, a little pressure noise, tapered open ends
  - flat colour fills with a gentle form gradient (light from the top-left), a soft shade crescent, and a faint paper /
    brush grain, so it reads drawn-and-painted, not clean vector and not 3D
Deterministic: every random choice comes from the Canvas's seeded generator, in drawing order."""
import math, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageChops, ImageFilter

SS = 3
INK = "#1b1622"
HEAVY = (0.6, 0.8)            # direction (x right, y down) where the line is heaviest
W_MIN, W_MAX = 0.62, 1.55     # line width multipliers light side / heavy side


def rgb(c):
    if isinstance(c, (tuple, list)): return tuple(int(v) for v in c[:3])
    c = c.lstrip("#")
    if len(c) == 3: c = "".join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def hexc(c): return "#%02x%02x%02x" % rgb(c)


def mix(a, b, t):
    a, b = rgb(a), rgb(b); return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def shade(c, k):
    """k < 0 darker (toward a cool shadow), k > 0 lighter (toward a warm white)"""
    return mix(c, (40, 30, 52), -k) if k < 0 else mix(c, (255, 250, 240), k)


def lum(c):
    r, g, b = rgb(c); return (0.299 * r + 0.587 * g + 0.114 * b) / 255.0


def sseed(*parts):
    return zlib.crc32("|".join(str(p) for p in parts).encode()) & 0x7FFFFFFF


# ------------------------------------------------------------------ geometry (hu)
def catmull(pts, closed=True, n=10):
    """centripetal Catmull-Rom through control points -> dense polyline. ('c', x, y) = sharp corner."""
    P = [((p[1], p[2]), True) if (len(p) == 3 and p[0] == "c") else ((p[0], p[1]), False) for p in pts]
    m = len(P); out = []
    if m < 3: return [p for p, _ in P]
    segs = range(m) if closed else range(m - 1)
    for i in segs:
        (p1, c1), (p2, c2) = P[i], P[(i + 1) % m]
        p0 = P[(i - 1) % m][0] if (closed or i > 0) else p1
        p3 = P[(i + 2) % m][0] if (closed or i + 2 < m) else p2
        if c1: p0 = p1
        if c2: p3 = p2
        a0, a1, a2, a3 = (np.array(p, float) for p in (p0, p1, p2, p3))
        def tj(ti, pi, pj): return ti + max(np.linalg.norm(pj - pi), 1e-6) ** 0.5
        t0 = 0.0; t1 = tj(t0, a0, a1); t2 = tj(t1, a1, a2); t3 = tj(t2, a2, a3)
        for k in range(n):
            t = t1 + (t2 - t1) * k / n
            A1 = (t1 - t) / (t1 - t0) * a0 + (t - t0) / (t1 - t0) * a1 if t1 > t0 else a1
            A2 = (t2 - t) / (t2 - t1) * a1 + (t - t1) / (t2 - t1) * a2
            A3 = (t3 - t) / (t3 - t2) * a2 + (t - t2) / (t3 - t2) * a3 if t3 > t2 else a2
            B1 = (t2 - t) / (t2 - t0) * A1 + (t - t0) / (t2 - t0) * A2
            B2 = (t3 - t) / (t3 - t1) * A2 + (t - t1) / (t3 - t1) * A3
            C = (t2 - t) / (t2 - t1) * B1 + (t - t1) / (t2 - t1) * B2
            out.append((float(C[0]), float(C[1])))
    if not closed: out.append(P[-1][0])
    return out


def ell(cx, cy, rx, ry, n=72, rot=0.0, a0=0.0, a1=2 * math.pi, harm=()):
    """ellipse (or arc a0..a1) in hu; harm = [(k, amp, phase)] radial wobble"""
    c, s = math.cos(rot), math.sin(rot); out = []
    full = abs(a1 - a0 - 2 * math.pi) < 1e-6
    for i in range(n if full else n + 1):
        a = a0 + (a1 - a0) * i / n; r = 1.0 + sum(A * math.cos(k * a + ph) for k, A, ph in harm)
        x, y = rx * r * math.cos(a), ry * r * math.sin(a)
        out.append((cx + x * c - y * s, cy + x * s + y * c))
    return out


def resample(pts, step, closed):
    P = np.array(pts, float)
    if closed: P = np.vstack([P, P[:1]])
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    L = d[-1]
    if L < 1e-9: return P[:1], 0.0
    n = max(4, int(L / step))
    t = np.linspace(0, L, n + (0 if closed else 1), endpoint=not closed)
    return np.c_[np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1])], L


def normals(P, closed):
    if closed: T = np.roll(P, -1, 0) - np.roll(P, 1, 0)
    else: T = np.gradient(P, axis=0)
    T /= (np.linalg.norm(T, axis=1, keepdims=True) + 1e-12)
    return np.c_[T[:, 1], -T[:, 0]], T


def ccw_sign(P):
    a = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]); return 1.0 if a > 0 else -1.0


# ------------------------------------------------------------------ the canvas
class Canvas:
    def __init__(self, W, H, ox, oy, R, seed=0, grain=1.0):
        """W, H output pixels; (ox, oy) = output pixel of the hu origin; R = output pixels per hu"""
        self.W, self.H, self.R = int(W), int(H), float(R)
        self.ox, self.oy = ox, oy
        self.img = Image.new("RGBA", (self.W * SS, self.H * SS), (0, 0, 0, 0))
        self.rng = np.random.default_rng(seed)
        self.seed = seed; self.grain = grain
        self.lw = 0.05          # default ink width (hu)
        self.wob = 0.010        # default wobble amplitude (hu)
        self.on = True          # False: build masks, paint nothing
        self._paper = None

    # ---- coordinates
    def px(self, P):
        P = np.asarray(P, float); return np.c_[(self.ox + P[:, 0] * self.R) * SS, (self.oy + P[:, 1] * self.R) * SS]

    def mask_of(self, pts):
        m = Image.new("L", self.img.size, 0)
        q = self.px(pts)
        if len(q) >= 3: ImageDraw.Draw(m).polygon([tuple(v) for v in q], fill=255)
        return m

    def full(self): return Image.new("L", self.img.size, 255)

    # ---- the hand: wobble a path
    def hand(self, pts, closed=True, amp=None, step=0.012):
        amp = self.wob if amp is None else amp
        P, L = resample(pts, step, closed)
        if len(P) < 3 or amp <= 0: return P, L
        N, _ = normals(P, closed)
        s = np.linspace(0, 1, len(P), endpoint=not closed) * L
        off = np.zeros(len(P))
        for wl, a in ((0.9, 1.0), (0.37, 0.55), (0.16, 0.25)):
            if closed:   # whole number of waves round a closed loop (no seam)
                k = max(1, round(L / wl)); ph = self.rng.uniform(0, 2 * math.pi)
                off += a * np.sin(2 * math.pi * k * s / max(L, 1e-9) + ph)
            else:
                off += a * np.sin(2 * math.pi * s / wl + self.rng.uniform(0, 2 * math.pi))
        off *= amp / 1.8
        if not closed:   # ends stay put (strokes meet what they touch)
            e = np.clip(np.minimum(s, L - s) / 0.06, 0, 1); off *= e
        return P + N * off[:, None], L

    # ---- paint primitives
    def _paper_tex(self):
        if self._paper is None:
            r = np.random.default_rng(self.seed + 7)
            h, w = self.img.size[1] // 4 + 2, self.img.size[0] // 4 + 2
            a = r.normal(0, 1, (h, w)).astype(np.float32)
            from scipy import ndimage as nd
            fine = nd.gaussian_filter(a, 0.7); coarse = nd.gaussian_filter(r.normal(0, 1, (h // 4 + 2, w // 4 + 2)).astype(np.float32), 1.5)
            coarse = np.kron(coarse, np.ones((4, 4), np.float32))[:h, :w]
            streak = nd.gaussian_filter(r.normal(0, 1, (h, w)).astype(np.float32), (0.6, 5.0))   # dry-brush streaks (horizontal-ish)
            t = fine / (fine.std() + 1e-6) * 0.5 + coarse / (coarse.std() + 1e-6) * 0.6 + streak / (streak.std() + 1e-6) * 0.45
            t = np.kron(t, np.ones((4, 4), np.float32))[:self.img.size[1], :self.img.size[0]]
            self._paper = t
        return self._paper

    def fill(self, pts, color, clip=None, grad=0.10, tex=0.022, wob=None, lightdir=(-0.55, -0.75), opacity=1.0, mask=None, form=True):
        """flat fill of a closed hu path (hand-wobbled). Returns the fill's mask (L, SS)."""
        if mask is None:
            P, _ = self.hand(pts, True, amp=(self.wob * 0.6 if wob is None else wob))
            m = self.mask_of(P)
        else:
            m = mask
        if clip is not None: m = ImageChops.multiply(m, clip)
        if not self.on: return m
        bb = m.getbbox()
        if not bb: return m
        x0, y0, x1, y1 = bb
        base = np.array(rgb(color), np.float32)
        Y, X = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        col = np.broadcast_to(base, (y1 - y0, x1 - x0, 3)).copy()
        if grad:
            # form gradient across this piece's own box: lit top-left, shaded bottom-right
            u = (X - x0) / max(1, x1 - x0) - 0.5; v = (Y - y0) / max(1, y1 - y0) - 0.5
            g = -(u * lightdir[0] + v * lightdir[1]) * 2.0          # +1 lit .. -1 shade
            k = np.clip(g, -1, 1)[..., None] * grad
            lit = np.array([255, 250, 238], np.float32); dark = np.array([46, 34, 60], np.float32)
            col = np.where(k > 0, col + (lit - col) * k * 0.55, col + (dark - col) * (-k))
        if tex:
            t = self._paper_tex()[y0:y1, x0:x1][..., None]
            col = col * (1.0 + tex * t)
        col = np.clip(col, 0, 255).astype(np.uint8)
        mm = m.crop(bb)
        if opacity < 1: mm = mm.point(lambda a: int(a * opacity))
        self._comp(Image.fromarray(col, "RGB"), bb, mm)
        return m

    def _comp(self, rgbimg, bb, mask):
        p = rgbimg.convert("RGBA"); p.putalpha(mask)
        self.img.alpha_composite(p, (bb[0], bb[1]))

    def blob(self, pts, color, clip=None, opacity=1.0, blur=0.0, closed=True):
        """a soft unoutlined patch (shade crescents, blush, highlights)"""
        if not self.on: return None
        P, _ = self.hand(pts, True, amp=self.wob * 0.4)
        m = self.mask_of(P)
        if blur: m = m.filter(ImageFilter.GaussianBlur(blur * self.R * SS))
        if clip is not None: m = ImageChops.multiply(m, clip)
        if opacity < 1: m = m.point(lambda a: int(a * opacity))
        bb = m.getbbox()
        if not bb: return None
        self._comp(Image.new("RGB", (bb[2] - bb[0], bb[3] - bb[1]), rgb(color)), bb, m.crop(bb)); return m

    def stroke(self, pts, lw=None, color=INK, closed=False, clip=None, opacity=1.0, wob=None, taper=True, heavy=True, prepared=False):
        """ink line along a hu path: wobble + width varying with direction (heavy bottom-right) + pressure noise"""
        if not self.on: return
        lw = self.lw if lw is None else lw
        if prepared: P = np.asarray(pts, float); L = float(np.sum(np.hypot(*np.diff(P, axis=0).T)))
        else: P, L = self.hand(pts, closed, amp=wob)
        if len(P) < 2: return
        N, T = normals(P, closed)
        n = len(P)
        w = np.full(n, lw, np.float64)
        if heavy:
            sg = ccw_sign(P) if closed else 1.0
            outward = N * sg * (-1.0)      # for a closed shape: outward normal (y-down screen coords)
            d = outward[:, 0] * HEAVY[0] + outward[:, 1] * HEAVY[1] if closed else np.abs(T[:, 1]) * 0.6 + 0.2
            d = d / math.hypot(*HEAVY)
            w *= W_MIN + (W_MAX - W_MIN) * np.clip((d + 1) / 2, 0, 1) ** 1.3
        # pressure: slow random variation
        k = max(1, n // 6)
        pr = np.interp(np.arange(n), np.linspace(0, n - 1, k + 2), self.rng.uniform(0.82, 1.15, k + 2))
        w *= pr
        if taper and not closed:
            s = np.linspace(0, 1, n); e = np.clip(np.minimum(s, 1 - s) * L / 0.05, 0, 1)
            w *= 0.35 + 0.65 * np.sqrt(e)
        q = self.px(P); rr = w * self.R * SS / 2.0
        layer = Image.new("L", self.img.size, 0); dr = ImageDraw.Draw(layer)
        Nn, _ = normals(q, closed)
        idx = list(range(n)) + ([0] if closed else [])
        for a, b in zip(idx[:-1], idx[1:]):
            pa, pb = q[a], q[b]
            dr.polygon([tuple(pa + Nn[a] * rr[a]), tuple(pb + Nn[b] * rr[b]), tuple(pb - Nn[b] * rr[b]), tuple(pa - Nn[a] * rr[a])], fill=255)
        for i in range(0, n, 2):
            r_ = rr[i]; dr.ellipse([q[i][0] - r_, q[i][1] - r_, q[i][0] + r_, q[i][1] + r_], fill=255)
        r_ = rr[-1]; dr.ellipse([q[-1][0] - r_, q[-1][1] - r_, q[-1][0] + r_, q[-1][1] + r_], fill=255)
        if clip is not None: layer = ImageChops.multiply(layer, clip)
        a = 0.93 * opacity
        layer = layer.point(lambda v: int(v * a))
        bb = layer.getbbox()
        if not bb: return
        self._comp(Image.new("RGB", (bb[2] - bb[0], bb[3] - bb[1]), rgb(color)), bb, layer.crop(bb))
        # a touch more density in the middle of thick lines (ink pools)
        if lw > 0.03 and opacity >= 1:
            pass

    def shape(self, pts, color, lw=None, clip=None, grad=0.10, tex=0.022, ink=INK, closed=True, smooth=True):
        """fill + ink outline. pts are control points (smoothed with Catmull-Rom unless smooth=False)."""
        path = catmull(pts, closed=True) if smooth else list(pts)
        P, _ = self.hand(path, True, amp=self.wob)
        m = self.fill(None, color, clip=clip, grad=grad, tex=tex, mask=self.mask_of(P))
        self.stroke(P, lw, ink, closed=True, clip=clip, prepared=True)
        return m

    def oval(self, cx, cy, rx, ry, color, lw=None, clip=None, grad=0.10, rot=0.0, harm=(), tex=0.022):
        return self.shape(ell(cx, cy, rx, ry, n=max(24, int(60 * max(rx, ry) + 24)), rot=rot, harm=harm), color, lw, clip, grad, tex=tex, smooth=False)

    def line(self, pts, lw=None, color=INK, clip=None, opacity=1.0, smooth=True, taper=True):
        path = catmull(pts, closed=False) if (smooth and len(pts) > 2) else list(pts)
        self.stroke(path, lw, color, closed=False, clip=clip, opacity=opacity, taper=taper)

    def dot(self, x, y, r, color, clip=None):
        if not self.on: return
        self.blob(ell(x, y, r, r, n=16), color, clip=clip)

    def out(self):
        im = self.img.convert("RGBa").resize((self.W, self.H), Image.LANCZOS).convert("RGBA")
        return im


def normal_map(alpha, rad):
    """tangent-space (OpenGL) normals for a flat card: a smooth bump from its blurred silhouette (edges tilt out, middle faces
    the lens). Same recipe the kit's cards use, so our parts light like theirs."""
    from scipy import ndimage as nd
    m = (alpha > 0.5).astype(np.float64); sig = max(1.0, rad * 0.5)
    h = nd.gaussian_filter(m, sig) * (3.0 * sig)
    gy, gx = np.gradient(h)
    n = np.dstack([-gx, gy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
    return Image.fromarray(((n * 0.5 + 0.5) * 255).clip(0, 255).astype(np.uint8), "RGB")


def save_part(im, path, R, nrm=True):
    im.save(path, optimize=True)
    if nrm:
        normal_map(np.asarray(im, np.float64)[..., 3] / 255.0, 0.08 * R).save(path[:-4] + "_n.png", optimize=True)
