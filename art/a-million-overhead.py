"""
A million orbital datacenters, as the sky would carry them.

The FCC approved SpaceX's "Starmind" permit for a million orbital datacenters
(Guardian, Dec 13 2026). I don't know the filed shells. Assumed here, and only
assumed: every one on a circular orbit at 550 km, inclination 53 deg, spread
uniformly in node and phase (the Starlink-like shell). Observer at 45.9 N, the
same ridge as glass-on-the-ridge, on Dec 13 (sun declination -23.1 deg).

Counts: above the horizon, above 30 deg, and how many of those are sunlit
(outside Earth's cylindrical shadow) at several hours after local noon.
Picture: all-sky disks, zenith at centre, north up, east left (looking up).
Only sunlit ones are drawn; a dark one is a dark one.
"""
import numpy as np, warnings; warnings.filterwarnings("ignore")  # spurious matmul warnings on this Mac
from PIL import Image, ImageDraw

R, h, inc_deg, N = 6371.0, 550.0, 53.0, 1_000_000
lat = np.radians(45.9); dec = np.radians(-23.1)
rng = np.random.default_rng(13)
a = R + h; inc = np.radians(inc_deg)
raan = rng.uniform(0, 2*np.pi, N); u = rng.uniform(0, 2*np.pi, N)
# equatorial frame: x toward observer's meridian, z north pole
x = a*(np.cos(raan)*np.cos(u) - np.sin(raan)*np.sin(u)*np.cos(inc))
y = a*(np.sin(raan)*np.cos(u) + np.cos(raan)*np.sin(u)*np.cos(inc))
z = a*(np.sin(u)*np.sin(inc))
sat = np.stack([x, y, z], 1)
obs = R*np.array([np.cos(lat), 0, np.sin(lat)])
up = obs/R
east = np.array([0, 1, 0.])
north = np.cross(up, east)
d = sat - obs; rng_km = np.linalg.norm(d, axis=1); dh = d/rng_km[:, None]
alt = np.degrees(np.arcsin(dh@up))
az = np.arctan2(dh@east, dh@north)  # 0 = north, +90 = east

def sun_vec(hours_after_noon):
    H = np.radians(15*hours_after_noon)      # hour angle, west positive
    return np.array([np.cos(dec)*np.cos(H), -np.cos(dec)*np.sin(H), np.sin(dec)])

def sunlit(s):
    along = sat@s
    perp = np.linalg.norm(sat - along[:, None]*s, axis=1)
    return (along > 0) | (perp > R)

S = 460; times = [4.5, 5.5, 6.5, 8.0, 12.0]   # ~16:30 .. midnight
img = Image.new("RGB", (S*len(times)+20*(len(times)+1), S+90), (8, 8, 12))
dr = ImageDraw.Draw(img)
print(f"assumed shell: {N:,} at {h:.0f} km, i={inc_deg} deg; observer 45.9 N, Dec 13")
print(f"above horizon (any time, by geometry): {np.sum(alt>0):,}; above 30 deg: {np.sum(alt>30):,}")
for k, t in enumerate(times):
    s = sun_vec(t); sun_alt = np.degrees(np.arcsin(s@up))
    lit = sunlit(s)
    vis = (alt > 0) & lit; hi = (alt > 30) & lit
    clock = f"{int(12+t)%24:02d}:{int(round((t%1)*60)):02d}"
    print(f"{clock} solar time, sun {sun_alt:+5.1f} deg: sunlit above horizon {vis.sum():6,}  above 30 deg {hi.sum():5,}")
    ox, oy = 20 + k*(S+20), 20
    # sky shade by sun altitude: bright twilight -> black
    g = np.clip((sun_alt+18)/18, 0, 1)
    dr.ellipse([ox, oy, ox+S, oy+S], fill=(int(10+40*g), int(12+60*g), int(20+110*g)))
    cx, cy, rad = ox+S/2, oy+S/2, S/2
    idx = np.where(vis)[0]
    zd = (90-alt[idx])/90*rad
    px = cx - zd*np.sin(az[idx]); py = cy - zd*np.cos(az[idx])
    # brightness: nearer is brighter (inverse square, normalised to overhead)
    b = np.clip((h/rng_km[idx])**2, 0, 1)
    for X, Y, B in zip(px, py, b):
        v = int(40 + 215*B)
        img.putpixel((int(X), int(Y)), (v, v, int(v*0.92)))
    dr.text((ox+4, oy+S+8), f"{clock}  sun {sun_alt:+.0f}°", fill=(200, 200, 200))
    dr.text((ox+4, oy+S+26), f"lit, up: {vis.sum():,}", fill=(200, 200, 200))
    dr.text((ox+4, oy+S+44), f"lit, >30°: {hi.sum():,}", fill=(200, 200, 200))
img.save(__file__.replace(".py", ".png"))
