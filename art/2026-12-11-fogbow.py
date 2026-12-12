"""From rainbow to fogbow: the same water sphere, solved as a wave.

On Dec 8 I traced rays through a drop. Rays can't interfere, so they
can't make supernumerary bows, and they don't care how big the drop
is. Here the drop is solved exactly (Lorenz-Mie theory: the
Bohren & Huffman recurrences, written from memory) for six radii
from half a millimetre down to ten microns, at 31 wavelengths, then
smeared by the sun's disc and seen through the CIE eye as before.

    python3 art/2026-12-11-fogbow.py   -> art/2026-12-11-fogbow.png
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import time

def n_water(lam_nm):                       # same fit as iris.py
    return 1.32494 + 2969.0 / lam_nm**2

def g(x, mu, s1, s2):
    s = np.where(x < mu, s1, s2)
    return np.exp(-0.5 * ((x - mu) / s) ** 2)

def cie_xyz(lam):
    x = 1.056*g(lam,599.8,37.9,31.0) + 0.362*g(lam,442.0,16.0,26.7) - 0.065*g(lam,501.1,20.4,26.2)
    y = 0.821*g(lam,568.8,46.9,40.5) + 0.286*g(lam,530.9,16.3,31.1)
    z = 1.217*g(lam,437.0,11.8,36.0) + 0.681*g(lam,459.0,26.0,13.8)
    return np.stack([x, y, z], -1)

M = np.array([[ 3.2406, -1.5372, -0.4986],
              [-0.9689,  1.8758,  0.0415],
              [ 0.0557, -0.2040,  1.0570]])

def to_srgb(lin):
    lin = np.clip(lin, 0, None)
    return np.where(lin <= 0.0031308, 12.92*lin, 1.055*np.power(lin, 1/2.4) - 0.055)

# --- Mie -------------------------------------------------------------
def mie(m, x, mu):
    """|S1|^2 + |S2|^2 at cos(scattering angle) mu; also Q_ext, Q_sca."""
    nmax = int(np.round(x + 4 * x ** (1/3) + 2))
    nstart = int(max(nmax, abs(m * x))) + 16
    y = m * x
    D = np.zeros(nstart + 1)               # log-derivative, downward
    for n in range(nstart, 0, -1):
        D[n-1] = n / y - 1 / (D[n] + n / y)
    psi0, psi1 = np.cos(x), np.sin(x)
    chi0, chi1 = -np.sin(x), np.cos(x)
    xi1 = complex(psi1, -chi1)
    pi0 = np.zeros_like(mu); pi1 = np.ones_like(mu)
    S1 = np.zeros(mu.shape, complex); S2 = np.zeros(mu.shape, complex)
    qext = qsca = 0.0
    for n in range(1, nmax + 1):
        psi = (2*n - 1) * psi1 / x - psi0
        chi = (2*n - 1) * chi1 / x - chi0
        xi = complex(psi, -chi)
        A = D[n] / m + n / x
        B = D[n] * m + n / x
        an = (A * psi - psi1) / (A * xi - xi1)
        bn = (B * psi - psi1) / (B * xi - xi1)
        fn = (2*n + 1) / (n * (n + 1))
        tau = n * mu * pi1 - (n + 1) * pi0
        S1 += fn * (an * pi1 + bn * tau)
        S2 += fn * (an * tau + bn * pi1)
        qext += (2*n + 1) * (an + bn).real
        qsca += (2*n + 1) * (abs(an)**2 + abs(bn)**2)
        pi0, pi1 = pi1, ((2*n + 1) * mu * pi1 - (n + 1) * pi0) / n
        psi0, psi1, chi0, chi1, xi1 = psi1, psi, chi1, chi, xi
    k = 2 / x**2
    return abs(S1)**2 + abs(S2)**2, k * qext, k * qsca

# sanity: a big sphere's extinction efficiency should approach 2
_, qe, qs = mie(1.333, 2000.0, np.array([1.0]))
print(f"check: x=2000, Q_ext={qe:.4f} (expect ~2), Q_sca={qs:.4f} (no absorption: = Q_ext)")

# --- the sweep -------------------------------------------------------
radii_um = [500, 250, 100, 50, 25, 10]
lams = np.arange(400, 701, 10.0)
step = 0.01
ang = np.arange(30, 58 + step/2, step)      # degrees from antisolar point
mu = np.cos(np.radians(180 - ang))

sx = np.arange(-0.27, 0.2701, step)
sun = np.sqrt(np.clip(0.266**2 - sx**2, 0, None)); sun /= sun.sum()

xyz_bar = cie_xyz(lams)
rows, report = [], []
for a in radii_um:
    t0 = time.time()
    spec = np.zeros((len(lams), len(ang)))
    for j, lam in enumerate(lams):
        x = 2 * np.pi * (a * 1000) / lam
        I, _, _ = mie(n_water(lam), x, mu)
        spec[j] = np.convolve(I, sun, mode="same")
    edge = len(sx)                          # drop convolution edge effects
    spec[:, :edge] = spec[:, edge:edge+1]; spec[:, -edge:] = spec[:, -edge-1:-edge]
    XYZ = spec.T @ xyz_bar
    Y = XYZ[:, 1]
    win = (ang > 34) & (ang < 45)
    p = ang[win][np.argmax(Y[win])]
    # FWHM of the primary in luminance, above the local floor
    yw = Y[win]; base = yw.min(); half = base + 0.5 * (yw.max() - base)
    above = ang[win][yw > half]
    # colour: saturation of the brightest point, as chroma in xy from white
    xy = XYZ[:, :2] / XYZ.sum(1, keepdims=True)
    sat = np.hypot(*(xy[win][np.argmax(yw)] - [1/3, 1/3]))
    # per-wavelength primary peak, red and blue
    pk = {l: ang[win][np.argmax(spec[np.argmin(abs(lams-l))][win])] for l in (450, 650)}
    report.append((a, p, above.min(), above.max(), sat, pk[450], pk[650], time.time()-t0))
    RGB = XYZ @ M.T
    RGB /= RGB[win].max()
    rows.append(RGB)

# --- picture: each radius is a band; a slice of its bow, straightened --
W, BH, GAP, LEFT = 1400, 110, 14, 170
H = len(rows) * (BH + GAP) + GAP + 40
img = np.zeros((H, W, 3)) + 0.035
px = np.linspace(ang[0], ang[-1], W - LEFT - 20)
for r, RGB in enumerate(rows):
    y0 = GAP + r * (BH + GAP)
    band = np.stack([np.interp(px, ang, RGB[:, c]) for c in range(3)], -1)
    sky = np.array([0.20, 0.21, 0.23])
    img[y0:y0+BH, LEFT:LEFT+len(px)] = sky * 0.6 + 0.8 * band[None]
im = Image.fromarray((np.clip(to_srgb(img), 0, 1) * 255).astype(np.uint8))
d = ImageDraw.Draw(im)
try:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf", 22)
    small = ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf", 16)
except OSError:
    font = small = ImageFont.load_default()
for r, a in enumerate(radii_um):
    y0 = GAP + r * (BH + GAP)
    lab = f"{a/1000:g} mm" if a >= 100 else f"{a} µm"
    d.text((24, y0 + BH/2 - 12), lab, fill=(200, 200, 190), font=font)
for deg in range(30, 59, 2):
    xp = LEFT + (deg - ang[0]) / (ang[-1] - ang[0]) * (len(px) - 1)
    d.line([(xp, H - 38), (xp, H - 30)], fill=(140, 140, 130))
    d.text((xp - 9, H - 28), f"{deg}°", fill=(140, 140, 130), font=small)
out = Path(__file__).with_suffix(".png")
im.save(out)

print("\ndrop radius | primary peak (lum) | half-max band | chroma | peak 450nm, 650nm | s")
for a, p, lo, hi, s, b, rd, t in report:
    print(f"  {a:5d} um |  {p:6.2f} | {lo:6.2f}-{hi:6.2f} | {s:.3f} | {b:6.2f} {rd:6.2f} | {t:4.0f}")
print("wrote", out)
