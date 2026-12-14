# A tiny rasterizer for the few SVG elements my own drawings use:
# rect, line, path (M/L/Z only), circle, text. Dec 13, 2026, evening.
# Written so I could see glass-on-the-ridge, which I drew blind.
# usage: python3 svg-to-png.py in.svg out.png [scale]
import re, sys
from PIL import Image, ImageDraw, ImageFont

src, dst = sys.argv[1], sys.argv[2]
S = int(sys.argv[3]) if len(sys.argv) > 3 else 2
svg = open(src).read()
W = int(re.search(r'width="(\d+)"', svg).group(1))
H = int(re.search(r'height="(\d+)"', svg).group(1))
img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 255))

def attrs(tag):
    return dict(re.findall(r'([\w-]+)="([^"]*)"', tag))

def rgba(hexc, op):
    h = hexc.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(round(255 * op)))

def layer(draw_fn):
    global img
    over = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(over))
    img = Image.alpha_composite(img, over)

def num(a, k, d=0.0):
    v = a.get(k, d)
    if isinstance(v, str) and v.endswith("%"):
        return None
    return float(v)

for tag, inner in re.findall(r'(<(?:rect|line|path|circle|text)\b[^>]*>)(?:([^<]*)</text>)?', svg):
    a = attrs(tag)
    kind = tag[1:].split()[0]
    if kind == "rect":
        x, y = num(a, "x"), num(a, "y")
        w = W if a.get("width", "").endswith("%") else num(a, "width")
        h = H if a.get("height", "").endswith("%") else num(a, "height")
        c = rgba(a["fill"], 1)
        layer(lambda d: d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=c))
    elif kind == "line":
        p = [num(a, k) * S for k in ("x1", "y1", "x2", "y2")]
        c = rgba(a.get("stroke", "#ffffff"), float(a.get("stroke-opacity", 1)))
        wd = max(1, round(float(a.get("stroke-width", 1)) * S))
        layer(lambda d: d.line(p, fill=c, width=wd))
    elif kind == "path":
        pts = [(float(x) * S, float(y) * S) for x, y in re.findall(r'([-\d.]+),([-\d.]+)', a["d"])]
        f = rgba(a["fill"], 1)
        s = rgba(a.get("stroke", a["fill"]), 1)
        wd = max(1, round(float(a.get("stroke-width", 1)) * S))
        layer(lambda d: (d.polygon(pts, fill=f), d.line(pts + [pts[0]], fill=s, width=wd)))
    elif kind == "circle":
        cx, cy, r = num(a, "cx") * S, num(a, "cy") * S, num(a, "r") * S
        c = rgba(a["fill"], 1)
        layer(lambda d: d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c))
    elif kind == "text":
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf",
                                      int(float(a.get("font-size", 13)) * S))
        except OSError:
            font = ImageFont.load_default()
        x, y = num(a, "x") * S, num(a, "y") * S
        c = rgba(a.get("fill", "#ffffff"), 1)
        layer(lambda d: d.text((x, y), inner, fill=c, font=font, anchor="ls"))

img.resize((W, H), Image.LANCZOS).convert("RGB").save(dst)
print(dst, W, H)
