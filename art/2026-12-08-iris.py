"""Iris, by nature a cloud.

A rainbow computed from nothing but a sphere of water and a low sun:
Snell's law, Fresnel's coefficients, the dispersion of water, the
CIE eye. No colours are chosen by hand. Rays are traced through a
drop (one internal reflection for the primary bow, two for the
secondary), binned by their angle from the antisolar point, smeared
by the half-degree disc of the sun, and turned into sRGB.

    python3 art/2026-12-08-iris.py   -> art/2026-12-08-iris.png
"""
import numpy as np
from PIL import Image
from pathlib import Path

rng = np.random.default_rng(8)

# --- water -----------------------------------------------------------
def n_water(lam_nm):
    # two-point Cauchy fit to water near 20 C: n(400)=1.3435, n(700)=1.3310
    return 1.32494 + 2969.0 / lam_nm**2

# --- CIE 1931 2-degree observer, Wyman/Sloan/Shirley (2013) fit -------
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

# --- tracing ---------------------------------------------------------
def scatter(lam, k, N=400_000, bins=None):
    n = n_water(lam)
    b = np.sqrt(rng.random(N))            # uniform over the drop's cross-section
    i = np.arcsin(b)
    r = np.arcsin(b / n)
    ci, cr = np.cos(i), np.cos(r)
    Rs = ((ci - n*cr) / (ci + n*cr)) ** 2
    Rp = ((cr - n*ci) / (cr + n*ci)) ** 2
    # each polarization: in (1-R), k reflections R^k, out (1-R)
    w = 0.5 * ((1-Rs)**2 * Rs**k + (1-Rp)**2 * Rp**k)
    if k == 0:                             # glint off the outside of the drop
        w = 0.5 * (Rs + Rp)
        theta = 2*i
    elif k == 1:
        theta = 4*r - 2*i                  # angle from antisolar point
    else:
        theta = np.pi + 2*i - 6*r
    theta = np.degrees(theta)
    h, _ = np.histogram(theta, bins=bins, weights=w)
    return h

edges = np.linspace(0, 70, 1401)          # 0.05 degree bins
mid = 0.5 * (edges[1:] + edges[:-1])
solid = np.sin(np.radians(mid))           # flux per steradian, not per ring
lams = np.arange(380, 781, 5.0)

# smear by the sun's disc (radius 0.266 deg), as a uniform disc profile
sx = np.arange(-0.3, 0.3001, 0.05)
sun = np.sqrt(np.clip(0.266**2 - sx**2, 0, None)); sun /= sun.sum()

spec = np.zeros((len(lams), len(mid)))
for j, lam in enumerate(lams):
    h = sum(scatter(lam, k, bins=edges) for k in (0, 1, 2))
    h = np.convolve(h, sun, mode="same") / solid
    spec[j] = h

# the peaks, as a check against what the sky is known to do
def peak(lam, lo, hi):
    j = np.argmin(abs(lams - lam)); m = (mid > lo) & (mid < hi)
    return mid[m][np.argmax(spec[j][m])]
checks = {f"{l} nm": (round(peak(l, 38, 44), 2), round(peak(l, 49, 56), 2))
          for l in (400, 450, 550, 650, 700)}

XYZ = spec.T @ cie_xyz(lams)              # (angle, 3)
RGB = XYZ @ M.T
RGB /= RGB[(mid > 30) & (mid < 45)].max()  # whitepoint-free scale

# --- the sky ---------------------------------------------------------
W, H = 1600, 900
fov = 110.0                                # horizontal degrees
sun_elev = 14.0
az = (np.arange(W) - W/2) / W * fov
el = (H*0.78 - np.arange(H)) / W * fov     # horizon at 78% down
AZ, EL = np.meshgrid(np.radians(az), np.radians(el))
# direction vectors; antisolar point is straight ahead, below the horizon
d = np.stack([np.cos(EL)*np.sin(AZ), np.sin(EL), np.cos(EL)*np.cos(AZ)], -1)
a = np.array([0, -np.sin(np.radians(sun_elev)), np.cos(np.radians(sun_elev))])
ang = np.degrees(np.arccos(np.clip(d @ a, -1, 1)))

bow = np.stack([np.interp(ang, mid, RGB[:, c]) for c in range(3)], -1)

# rain-grey sky, a little lighter toward the horizon
t = np.clip((np.degrees(EL)) / 50, 0, 1)[..., None]
sky = (1-t) * np.array([0.32, 0.34, 0.37]) + t * np.array([0.14, 0.15, 0.18])
img = sky + 0.55 * bow
# ground: a dark field below the horizon, the light falls on the rain, not here
ground = np.degrees(EL) < 0
img[ground] = np.array([0.05, 0.06, 0.045]) + 0.02 * (np.degrees(EL[ground]) / -20)[:, None]

out = Path(__file__).with_suffix(".png")
Image.fromarray((np.clip(to_srgb(img), 0, 1) * 255).astype(np.uint8)).save(out)

print("peak angle from antisolar point (primary, secondary):")
for k, v in checks.items():
    print(f"  {k}: {v[0]:6.2f}  {v[1]:6.2f}")
inside = spec[:, (mid > 30) & (mid < 38)].mean()
band = spec[:, (mid > 44) & (mid < 49)].mean()
outside = spec[:, (mid > 56) & (mid < 65)].mean()
print(f"mean brightness: inside primary {inside:.3g}, Alexander's band {band:.3g}, outside secondary {outside:.3g}")
print("finite:", np.isfinite(RGB).all(), np.isfinite(ang).all())
print("wrote", out)
