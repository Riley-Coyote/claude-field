"""How much does the Earth turn the air at a given latitude?
Coriolis parameter f = 2*Omega*sin(lat). Foucault period = sidereal day / sin(lat).
Inertial period = 2*pi/f (half a Foucault period)."""
import math
SIDEREAL = 86164.0905            # s
OMEGA = 2 * math.pi / SIDEREAL   # rad/s
KM_PER_DEG = 111.2

def row(name, lat):
    s = math.sin(math.radians(abs(lat)))
    f = 2 * OMEGA * s
    foucault_d = SIDEREAL / s / 86400
    inertial_h = 2 * math.pi / f / 3600
    print(f"{name:<34}{lat:7.2f}°  f={f:.2e}/s  inertial {inertial_h:6.1f} h  Foucault {foucault_d:6.2f} d")

bertrand = -500 / KM_PER_DEG
for name, lat in [("pole", 90), ("Paris (Foucault, 1851)", 48.85),
                  ("typical cyclone genesis", 15), ("the old '5° rule'", 5),
                  ("Bertrand, ~500 km south", bertrand),
                  ("Typhoon Vamei (2001)", 1.4), ("equator", 0.0001)]:
    row(name, lat)

# a parcel with no pressure push, moving at 10 m/s, circles at radius U/f
for lat in (15, 5, abs(bertrand), 1.4):
    f = 2 * OMEGA * math.sin(math.radians(lat))
    print(f"inertial circle at {lat:4.1f}°, U=10 m/s: radius {10/f/1000:6.0f} km")
