"""Contact sheets of assembled cards.
    python sheet.py OUT sheet.jpg [--roles a,b,c] [--cols 9] [--scale 0.42] [--faces neutral,v_A,blink]"""
import os, sys, glob
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import draw


def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()


def main():
    a = sys.argv[1:]; out, dst = a[0], a[1]
    def opt(k, d=None): return a[a.index(k) + 1] if k in a else d
    roles = opt("--roles"); roles = roles.split(",") if roles else sorted(os.path.basename(p) for p in glob.glob(os.path.join(out, "parts", "*")) if os.path.isdir(p))
    cols = int(opt("--cols", "9")); sc = float(opt("--scale", "0.42")); faces = opt("--faces")
    tiles = []
    for r in roles:
        if faces:
            for f in faces.split(","):
                fim = Image.open(os.path.join(out, "parts", r, "faces", f + ".png"))
                tiles.append((r + " " + f, draw.assemble(out, r, face=fim, scale=sc)))
        else:
            tiles.append((r, draw.assemble(out, r, scale=sc)))
    tw = max(t.width for _, t in tiles); th = max(t.height for _, t in tiles) + 26
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (tw * cols, th * rows), (236, 230, 218))
    d = ImageDraw.Draw(sheet); f = font(max(12, int(18 * sc / 0.42)))
    for i, (lab, t) in enumerate(tiles):
        x, y = (i % cols) * tw, (i // cols) * th
        sheet.paste(t, (x + (tw - t.width) // 2, y + (th - 26 - t.height)), t)
        d.text((x + 6, y + th - 24), lab, fill=(40, 32, 48), font=f)
    sheet.save(dst, quality=90)
    print("sheet", dst, sheet.size)


if __name__ == "__main__":
    main()
