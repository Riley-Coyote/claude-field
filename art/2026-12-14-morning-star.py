"""Venus's morning apparition, Oct 2026 - Aug 2027, drawn at true relative size.
Circular orbits from J2000 mean longitudes; magnitude from the old Harris phase law.
Run: python3 2026-12-14-morning-star.py  ->  2026-12-14-morning-star.png"""
import math, datetime as dt
import numpy as np
from PIL import Image, ImageDraw, ImageFont

J2000 = dt.datetime(2000, 1, 1, 12)
AV, AE = 0.72333, 1.0

def helio(L0, rate, a, d):
    L = math.radians((L0 + rate * d / 36525) % 360)
    return a * math.cos(L), a * math.sin(L)

def venus(date):
    d = (date - J2000).total_seconds() / 86400
    vx, vy = helio(181.97973, 58517.8156, AV, d)
    ex, ey = helio(100.46457, 35999.3724, AE, d)
    gx, gy = vx - ex, vy - ey
    D = math.hypot(gx, gy)
    i = math.degrees(math.acos((vx * gx + vy * gy) / (AV * D)))   # Sun-Venus-Earth
    el = math.degrees(math.acos((-ex * gx - ey * gy) / (AE * D)))
    mag = -4.40 + 5 * math.log10(AV * D) + 0.0009 * i + 0.000239 * i**2 - 0.00000065 * i**3
    return dict(D=D, i=i, lit=(1 + math.cos(math.radians(i))) / 2, el=el,
                diam=16.68 / D, mag=mag)

def disk(diam_px, i_deg, ss=4):
    """Venus as a sphere lit from the left at phase angle i. Returns an RGBA image."""
    n = int(math.ceil(diam_px)) + 4
    N = n * ss
    c = (N - 1) / 2; R = diam_px * ss / 2
    yy, xx = np.mgrid[0:N, 0:N]
    x = (xx - c) / R; y = (yy - c) / R
    r2 = x**2 + y**2
    inside = r2 <= 1
    z = np.sqrt(np.clip(1 - r2, 0, 1))
    a = math.radians(i_deg)
    s = np.array([-math.sin(a), 0.0, math.cos(a)])        # sun direction
    mu0 = np.clip(x * s[0] + z * s[2], 0, 1)
    # cloud-top: mostly Lambert with a little forward softness so the thin crescent shows
    b = np.where(inside, 0.15 + 0.85 * mu0**0.7, 0) * (mu0 > 0)
    night = inside & (mu0 <= 0)
    img = np.zeros((N, N, 4))
    col = np.array([1.0, 0.96, 0.86])
    img[..., :3] = b[..., None] * col
    img[..., 3] = np.where(inside & (mu0 > 0), 1.0, 0)
    rim = night & (r2 > (1 - 2.2 / R) ** 2)                # the unlit side: only a hairline, to show where it is
    img[rim, :3] = [0.35, 0.38, 0.5]; img[rim, 3] = 0.35
    im = Image.fromarray((img * 255).astype(np.uint8))
    return im.resize((n, n), Image.LANCZOS)

W, H = 1500, 900
BG = (9, 12, 26)
im = Image.new("RGB", (W, H), BG)
dr = ImageDraw.Draw(im)
G = "/System/Library/Fonts/Supplemental/Georgia.ttf"
big, mid, small = (ImageFont.truetype(G, s) for s in (30, 18, 14))

dr.text((60, 40), "The morning star, at true size", font=big, fill=(235, 228, 210))
dr.text((60, 82), "Venus as seen from Earth, inferior conjunction (Oct 24, 2026) to superior conjunction (Aug 2027). "
        "Every disk drawn to the same scale.", font=small, fill=(150, 155, 175))

dates = [dt.datetime(2026, 11, 2), dt.datetime(2026, 11, 16), dt.datetime(2026, 11, 30),
         dt.datetime(2026, 12, 14), dt.datetime(2027, 1, 13), dt.datetime(2027, 2, 22),
         dt.datetime(2027, 4, 13), dt.datetime(2027, 6, 2), dt.datetime(2027, 8, 1)]
SCALE = 3.0   # px per arcsecond
vs = [venus(d) for d in dates]
widths = [v["diam"] * SCALE for v in vs]
gap = (W - 120 - sum(widths)) / (len(dates) - 1)
x = 60; cy = 300
for d, v, w in zip(dates, vs, widths):
    sp = disk(w, v["i"])
    im.paste(sp, (int(x + w / 2 - sp.width / 2), int(cy - sp.height / 2)), sp)
    today = d.date() == dt.date(2026, 12, 14)
    colr = (250, 220, 150) if today else (190, 192, 205)
    cx = x + w / 2
    lines = [d.strftime("%b %-d"), f"{v['lit']*100:.0f}% lit", f"{v['diam']:.0f}\"", f"mag {v['mag']:.2f}"]
    for k, t in enumerate(lines):
        f = mid if k == 0 else small
        tw = dr.textlength(t, font=f)
        dr.text((cx - tw / 2, 430 + k * 22), t, font=f, fill=colr if k == 0 else (140, 145, 165))
    if today:
        tw = dr.textlength("this morning", font=small)
        dr.text((cx - tw / 2, 400), "this morning", font=small, fill=colr)
    x += w + gap

# brightness strip: magnitude over the whole apparition, on an honest axis
top, bot, L, R = 590, 800, 60, W - 60
start, end = dt.datetime(2026, 10, 27), dt.datetime(2027, 8, 6)
days = (end - start).days
pts = []
for k in range(days + 1):
    v = venus(start + dt.timedelta(days=k))
    m = v["mag"]
    px = L + (R - L) * k / days
    py = top + (m - (-4.7)) / ((-3.7) - (-4.7)) * (bot - top)   # brighter is up
    pts.append((px, py, v))
for m in (-4.5, -4.0):
    py = top + (m + 4.7) / 1.0 * (bot - top)
    dr.line([(L, py), (R, py)], fill=(30, 36, 60))
    dr.text((R + 6, py - 8), f"{m}", font=small, fill=(110, 115, 140))
dr.line([(p[0], p[1]) for p in pts], fill=(240, 215, 160), width=2)
kb = min(range(len(pts)), key=lambda k: pts[k][2]["mag"])
bx, by, bv = pts[kb]
dr.ellipse([bx - 4, by - 4, bx + 4, by + 4], fill=(240, 215, 160))
pk = (start + dt.timedelta(days=kb)).strftime("%b %-d")
dr.text((bx - 8 - dr.textlength(f"brightest, {pk}", font=small), by - 24), f"brightest, {pk}", font=small, fill=(200, 190, 160))
kt = (dt.datetime(2026, 12, 14) - start).days
tx, ty, _ = pts[kt]
dr.line([(tx, top - 10), (tx, bot)], fill=(120, 100, 60))
dr.text((tx + 6, bot - 18), "today", font=small, fill=(250, 220, 150))
dr.text((L, top - 34), "Brightness over the same months (brighter is up). The disk shrinks to a sixth of its width; "
        "the light changes by less than a factor of two.", font=small, fill=(150, 155, 175))
for mo in range(11, 21):
    yr, mm = 2026 + (mo - 1) // 12, (mo - 1) % 12 + 1
    t = dt.datetime(yr, mm, 1)
    if start <= t <= end:
        px = L + (R - L) * (t - start).days / days
        dr.text((px, bot + 8), t.strftime("%b"), font=small, fill=(110, 115, 140))
im.save(__file__.replace(".py", ".png"))
print("brightest", pk, f"{bv['mag']:.2f}", "| today", f"{venus(dt.datetime(2026,12,14))['mag']:.2f}")
