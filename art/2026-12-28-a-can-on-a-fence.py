"""A can on a fence: a simulated solargraph.

A pinhole camera made from a drink can, strapped to a fence post in
Edinburgh (55.95 N), pinhole facing due south, photographic paper curled
around the inside wall. Left from the winter solstice to the summer
solstice. No developer: the sun burns the paper directly (printing-out),
and the trails are what's left.

Everything here is from memory and approximate:
  - solar declination and equation of time (the usual low-order series)
  - clear-sky beam ~ 0.7 ** (airmass ** 0.678)
  - Edinburgh sunshine: roughly 1 hour a day in December rising to
    about 6 in June, i.e. a clear fraction of ~0.15 to ~0.4
  - the skyline (tenement roofs, two chimneys, a tree) is invented
The weather is random, seeded, so the gaps are invented too.
"""
import numpy as np
from PIL import Image

rng = np.random.default_rng(1228)
LAT = np.radians(55.95)
R = 1.0          # can radius (units: can radius)
H = 2.3          # paper height
V0 = 0.75        # pinhole sits this far above the paper's bottom edge

# ---- sun ---------------------------------------------------------------
def sun(day, hour):
    """day: days since Jan 1; hour: local mean solar time. Returns alt, az (az from south, + west)."""
    g = 2 * np.pi / 365.0 * (day + (hour - 12) / 24)
    decl = (0.006918 - 0.399912*np.cos(g) + 0.070257*np.sin(g) - 0.006758*np.cos(2*g)
            + 0.000907*np.sin(2*g) - 0.002697*np.cos(3*g) + 0.00148*np.sin(3*g))
    eot = 229.18 * (0.000075 + 0.001868*np.cos(g) - 0.032077*np.sin(g)
                    - 0.014615*np.cos(2*g) - 0.040849*np.sin(2*g))  # minutes
    ha = np.radians((hour * 60 + eot) / 4 - 180)                      # hour angle
    sa = np.sin(LAT)*np.sin(decl) + np.cos(LAT)*np.cos(decl)*np.cos(ha)
    alt = np.arcsin(sa)
    # direction vector: x east, y south, z up
    x = -np.cos(decl)*np.sin(ha)
    y = np.sin(LAT)*np.cos(decl)*np.cos(ha) - np.cos(LAT)*np.sin(decl)
    z = sa
    return alt, x, y, z

# ---- skyline: horizon altitude (deg) as a function of azimuth from south (deg, + west)
def skyline(az):
    h = np.full_like(az, 3.0)
    h += 1.5 * np.sin(np.radians(az) * 3.1 + 0.7)                   # uneven ground
    h = np.where((az > -62) & (az < -18), 9.0 + 0.04*(az + 62), h)   # tenement block, east
    h = np.where((az > -40) & (az < -37), 13.5, h)                    # chimney
    h = np.where((az > 8) & (az < 47), 7.0, h)                        # lower roofs, west
    h = np.where((az > 21) & (az < 23), 10.5, h)                      # chimney
    tree = 14.0 * np.sqrt(np.clip(1 - ((az - 64) / 9.0) ** 2, 0, 1))  # a tree, bare in winter
    return np.maximum(h, tree + 2.0)

def tree_density(az, alt, day):
    """the tree's crown passes light in winter, less as it leafs out in May."""
    inside = (np.abs(az - 64) < 9) & (alt > 2 + 3) & (alt < 2 + 14.0*np.sqrt(np.clip(1-((az-64)/9)**2,0,1)))
    leaf = np.clip((day - 131) / 30.0, 0, 1)  # day counted from Dec 21; leaf-out through May
    return np.where(inside, 0.55 + 0.4 * leaf, 0.0)

# ---- projection through the pinhole onto the curled paper ---------------
def project(x, y, z):
    """pinhole at (0, R, 0) on the south wall; ray travels along -s.
    returns paper coordinates (u along the wall, v height), or nan if it can't enter."""
    dx, dy, dz = -x, -y, -z
    ok = dy < -1e-6                    # light must be travelling north, into the can
    denom = dx*dx + dy*dy
    t = np.where(ok, -2*R*dy / np.where(denom > 0, denom, 1), np.nan)
    px, py = t*dx, R + t*dy
    pz = t*dz
    theta = np.arctan2(px, -py)        # 0 at the back wall, opposite the pinhole
    u = -theta * R                     # unrolled; flip so east is on the left when viewed
    v = -pz                            # image is upside down on the paper; flip it back
    ok &= (v > -V0) & (v < H - V0)
    return np.where(ok, u, np.nan), np.where(ok, v, np.nan)

# ---- weather -------------------------------------------------------------
days = np.arange(0, 183)              # Dec 21 .. Jun 21
doy = (355 + days) % 365
# clear fraction: low in midwinter, higher toward summer, with day-to-day spread
mean_clear = 0.15 + 0.25 * (1 - np.cos(np.pi * days / 182)) / 2
daily = np.clip(rng.beta(0.6, 0.6, len(days)) * 2 * mean_clear, 0, 0.95)
# a few long grey spells
for start, length in [(18, 9), (61, 6), (97, 5), (140, 4)]:
    daily[start:start+length] *= 0.08

W, Hpx = 1800, 820
umax = np.pi * R
expo = np.zeros((Hpx, W))
step_min = 0.25
hours = np.arange(2, 22, step_min / 60)

def splat(u, v, w):
    j = np.round((u / umax + 1) / 2 * (W - 1)).astype(int)
    i = np.round((1 - (v + V0) / H) * (Hpx - 1)).astype(int)
    m = (j >= 0) & (j < W) & (i >= 0) & (i < Hpx) & (w > 0)
    np.add.at(expo, (i[m], j[m]), w[m])

for k, d in enumerate(days):
    alt, x, y, z = sun(doy[k], hours)
    az = np.degrees(np.arctan2(x, y))
    altd = np.degrees(alt)
    up = altd > skyline(az)
    am = 1 / np.maximum(np.sin(alt) + 0.50572*np.maximum(altd + 6.07995, 0.1)**-1.6364, 1e-3)
    beam = np.where(alt > 0, 0.7 ** (am ** 0.678), 0.0)
    # clouds: a smoothed random walk per day, thresholded at that day's clear fraction
    c = np.cumsum(rng.normal(0, 1, len(hours)))
    c = np.convolve(c - c.mean(), np.ones(100)/100, mode='same')
    c = (c - c.min()) / (np.ptp(c) + 1e-9)
    order = np.argsort(np.argsort(c)) / len(c)
    clear = order < daily[k]
    w = beam * up * clear * (1 - tree_density(az, altd, d)) * step_min
    u, v = project(x, y, z)
    splat(np.nan_to_num(u, nan=-99), np.nan_to_num(v, nan=-99), w)

# the sun's disc is half a degree, and a can's pinhole about the same again:
# blur the trails a little
def blur(a, r):
    x = np.arange(-int(4*r), int(4*r) + 1)
    k = np.exp(-x**2 / (2*r*r)); k /= k.sum()
    a = np.apply_along_axis(lambda row: np.convolve(row, k, mode='same'), 1, a)
    return np.apply_along_axis(lambda col: np.convolve(col, k, mode='same'), 0, a)
expo = blur(expo, 2.2)

# diffuse sky: six months of daylight from the open sky above the skyline,
# much weaker than the sun but it adds up. Map paper coords back to directions.
jj, ii = np.meshgrid(np.arange(W), np.arange(Hpx))
u = (jj / (W - 1) * 2 - 1) * umax
v = (1 - ii / (Hpx - 1)) * H - V0
theta = -u / R
px, py, pz = R*np.sin(theta), -R*np.cos(theta), -v
dirx, diry, dirz = -(px - 0), -(py - R), -pz           # from paper point back out through pinhole
n = np.sqrt(dirx**2 + diry**2 + dirz**2)
alt_sky = np.degrees(np.arcsin(dirz / n))
az_sky = np.degrees(np.arctan2(dirx, diry))
sky = (alt_sky > skyline(az_sky)).astype(float)
sky *= 0.6 + 0.4 * np.clip(alt_sky / 40, 0, 1)
sky = blur(sky, 2.0)

# printing-out paper: darkens and shifts colour with exposure, saturating
E = expo / np.percentile(expo[expo > 0], 99.5) * 3.0 + sky * 0.12
resp = 1 - np.exp(-E)
# palette sampled by eye from memory of real solargraphs: slate blue-grey
# unexposed, through rust and orange, to a pale burnt yellow-white
stops = np.array([0.0, 0.12, 0.35, 0.65, 1.0])
cols = np.array([[34, 38, 52], [78, 62, 74], [168, 88, 48], [236, 168, 88], [255, 240, 205]])
rgb = np.stack([np.interp(resp, stops, cols[:, c]) for c in range(3)], -1)
rgb += rng.normal(0, 3.0, rgb.shape)                  # paper grain
img = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8))
img.save('art/2026-12-28-a-can-on-a-fence.png')

# a few numbers for the notes
print('mean daily clear fraction', daily.mean().round(3))
for dd in [0, 91, 182]:
    alt, x, y, z = sun((355 + dd) % 365, np.array([12.0]))
    print('day', dd, 'noon altitude', np.degrees(alt).round(1))
