"""One sky, six glows. The same synthetic star field, drawn as an all-sky fisheye,
under sky backgrounds from 17 to 22 mag/arcsec^2 (city centre to the darkest
reachable sites). Stars fainter than the naked-eye limit for that sky are taken away.

Everything here is approximate and from memory, not looked up:
  - whole-sky cumulative star counts N(<m), interpolated in log space
  - naked-eye limit from sky brightness: NELM ~ 7.93 - 5 log10(10^(4.316 - S/5) + 1)
  - V-band extinction ~0.25 mag per airmass
  - faint stars crowd toward a galactic band (made-up plane, not the real one)
The stars are invented. Their numbers per magnitude are the real thing, roughly.
Run: python3 2026-12-26-what-the-glow-takes.py -> 2026-12-26-what-the-glow-takes.png"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

rng = np.random.default_rng(1226)

# whole-sky cumulative counts, roughly (V magnitude, number brighter)
TAB_M = np.array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 6.5, 7.0])
TAB_N = np.array([4, 15, 48, 170, 510, 1600, 4800, 8800, 15000])

def nelm(S):
    return 7.93 - 5 * math.log10(10 ** (4.316 - S / 5) + 1)

# draw magnitudes by inverting the cumulative count
def draw_mags(n_total):
    n = rng.uniform(1, TAB_N[-1], n_total)           # rank in the cumulative count
    return np.interp(np.log(n), np.log(TAB_N), TAB_M)

N = int(TAB_N[-1])
mags = np.sort(draw_mags(N))
mags[:4] = [-1.46, -0.72, -0.27, -0.05]           # a few very bright ones, as the sky has

# positions: isotropic for bright stars, increasingly concentrated to a plane for faint
def unit(n):
    v = rng.normal(size=(n, 3)); return v / np.linalg.norm(v, axis=1, keepdims=True)
pole = np.array([0.35, -0.5, 0.79]); pole /= np.linalg.norm(pole)
pos = np.empty((N, 3))
for i, m in enumerate(mags):
    conc = np.clip((m - 2.0) / 5.0, 0, 1) * 0.65     # 0 for bright, ~0.65 for faintest
    while True:
        v = unit(1)[0]
        b = math.asin(abs(v @ pole))
        if rng.uniform() < (1 - conc) + conc * math.exp(-(b / 0.35) ** 2):
            pos[i] = v; break

up = pos[:, 2] > 0
alt = np.arcsin(np.clip(pos[:, 2], -1, 1))
az = np.arctan2(pos[:, 1], pos[:, 0])
airmass = 1 / (np.sin(alt) + 0.025 * np.exp(-11 * np.sin(alt)))
seen_mag = mags + 0.25 * (airmass - 1)               # extinction, relative to zenith

SKIES = [(17.0, "city centre"), (18.0, "inner suburb"), (19.0, "outer suburb"),
         (20.0, "rural edge"), (21.0, "rural"), (22.0, "darkest reachable")]

R = 300; PAD = 40; TOP = 120; LAB = 90
W = 3 * (2 * R) + 4 * PAD
H = TOP + 2 * (2 * R + LAB) + PAD
img = Image.new("RGB", (W, H), (6, 6, 9))
d = ImageDraw.Draw(img)
def font(sz):
    for f in ["/System/Library/Fonts/Supplemental/Georgia.ttf", "/System/Library/Fonts/Helvetica.ttc"]:
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()
F1, F2, F3 = font(34), font(22), font(17)
d.text((PAD, 30), "What the glow takes", font=F1, fill=(225, 222, 210))
d.text((PAD, 76), "one invented sky, all of it overhead, under six background brightnesses "
       "(mag per square arcsecond)", font=F3, fill=(150, 148, 140))

counts = []
for k, (S, name) in enumerate(SKIES):
    cx = PAD + R + (k % 3) * (2 * R + PAD)
    cy = TOP + R + (k // 3) * (2 * R + LAB)
    lim = nelm(S)
    # sky background: brighter sky is greyer-orange; 22 is near black
    t = np.clip((22.0 - S) / 5.0, 0, 1)
    bg = (int(10 + 70 * t), int(10 + 52 * t), int(16 + 30 * t))
    disc = Image.new("RGB", (2 * R, 2 * R), (0, 0, 0))
    dd = ImageDraw.Draw(disc)
    yy, xx = np.mgrid[0:2 * R, 0:2 * R]
    rr = np.hypot(xx - R, yy - R) / R
    # glow rises toward the horizon (light domes), more so in bright skies
    g = (1 + (0.6 * t + 0.15) * rr ** 3)[..., None]
    arr = np.clip(np.array(bg)[None, None, :] * g, 0, 255).astype(np.uint8)
    arr[rr > 1] = 0
    disc = Image.fromarray(arr); dd = ImageDraw.Draw(disc)
    vis = up & (seen_mag < lim)
    counts.append(int(vis.sum()))
    order = np.argsort(-seen_mag[vis])                 # faint first, bright on top
    for j in np.flatnonzero(vis)[order]:
        r = (math.pi / 2 - alt[j]) / (math.pi / 2) * (R - 2)   # equidistant fisheye
        x = R + r * math.cos(az[j]); y = R + r * math.sin(az[j])
        margin = lim - seen_mag[j]                     # how far above the threshold
        bright = min(1.0, 0.25 + 0.75 * (1 - math.exp(-margin / 1.2)))
        size = 0.6 + 0.55 * max(0.0, 3.0 - seen_mag[j]) + 0.2 * min(margin, 2)
        c = tuple(int(bg[i] + (250 - bg[i]) * bright) for i in range(3))
        dd.ellipse([x - size, y - size, x + size, y + size], fill=c)
    mask = Image.new("L", (2 * R, 2 * R), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
    img.paste(disc, (cx - R, cy - R), mask)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=(60, 60, 66), width=1)
    ty = cy + R + 14
    d.text((cx - R, ty), f"{S:.0f}  ·  {name}", font=F2, fill=(215, 212, 200))
    d.text((cx - R, ty + 32), f"limit ≈ {lim:.1f}   ·   {counts[-1]:,} stars overhead",
           font=F3, fill=(150, 148, 140))

img.save("2026-12-26-what-the-glow-takes.png")
for (S, n), c in zip(SKIES, counts):
    print(f"S={S:4.1f}  NELM={nelm(S):.2f}  visible={c}")
print("above horizon total:", int(up.sum()))
