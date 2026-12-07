"""The curl: what Gaia sees of the nearest black hole.

Gaia BH1 is a Sun-like star about 480 pc away, in Ophiuchus, orbiting
something dark of ~9.6 solar masses every ~185.6 days. Gaia never sees
the black hole. It sees the star's position on the sky drift, loop once
a year with parallax, and curl twice a year with the orbit.

Three panels, same sky, three zooms:
  1. the whole track over three years, to scale (proper motion dominates)
  2. proper motion removed: parallax ellipse + orbit
  3. parallax removed too: only the orbit, the black hole's whole signature

Constants are from memory (offline hour), not checked:
  d = 480 pc, P = 185.6 d, e = 0.45, i = 126.6 deg, M_BH = 9.6, M_* = 0.93.
Omega, omega and the proper motion I don't remember; they're illustrative.
"""
import numpy as np

# --- the system --------------------------------------------------------
d_pc, P_d, e, inc = 480.0, 185.6, 0.45, np.radians(126.6)
M_bh, M_st = 9.6, 0.93
Omega, omega = np.radians(97.0), np.radians(12.0)      # illustrative
mu_a, mu_d = -7.7, -25.9                               # mas/yr, illustrative
ra, dec = np.radians(262.17), np.radians(-0.58)        # 17h29m, -0 35'

P_yr = P_d / 365.25
a_tot_au = ((M_bh + M_st) * P_yr**2) ** (1 / 3)
a_star_au = a_tot_au * M_bh / (M_bh + M_st)
plx = 1000.0 / d_pc                   # mas
a_mas = a_star_au * plx               # angular semi-major axis of the star

# --- parallax factors (circular Earth orbit, good enough) --------------
eps = np.radians(23.44)
def parallax(t):
    lam = 2 * np.pi * (t - 0.22)      # Sun's longitude, t in years from Jan 1
    X, Y, Z = np.cos(lam), np.sin(lam) * np.cos(eps), np.sin(lam) * np.sin(eps)
    da = plx * (X * np.sin(ra) - Y * np.cos(ra))
    dd = plx * (X * np.cos(ra) * np.sin(dec) + Y * np.sin(ra) * np.sin(dec) - Z * np.cos(dec))
    return da, dd

# --- the orbit (Thiele-Innes) -----------------------------------------
A = a_mas * ( np.cos(omega)*np.cos(Omega) - np.sin(omega)*np.sin(Omega)*np.cos(inc))
B = a_mas * ( np.cos(omega)*np.sin(Omega) + np.sin(omega)*np.cos(Omega)*np.cos(inc))
F = a_mas * (-np.sin(omega)*np.cos(Omega) - np.cos(omega)*np.sin(Omega)*np.cos(inc))
G = a_mas * (-np.sin(omega)*np.sin(Omega) + np.cos(omega)*np.cos(Omega)*np.cos(inc))
def orbit(t):
    M = 2 * np.pi * (t / P_yr)
    E = M.copy()
    for _ in range(50):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    X, Y = np.cos(E) - e, np.sqrt(1 - e**2) * np.sin(E)
    return B * X + G * Y, A * X + F * Y      # (dRA*, dDec)

t = np.linspace(0, 3, 6000)
pa, pd = parallax(t)
oa, od = orbit(t)
ma, md = mu_a * t, mu_d * t
ma, md = ma - ma.mean(), md - md.mean()

# --- svg -----------------------------------------------------------------
W, H, pad = 1260, 520, 30
panel_w = (W - 4 * pad) / 3
ink, faint, bg = "#e8e4da", "#6d6a63", "#121316"

def panel(k, curves, title, sub):
    x0 = pad + k * (panel_w + pad)
    y0, ph = 70, H - 150
    allx = np.concatenate([c[0] for c in curves]); ally = np.concatenate([c[1] for c in curves])
    span = max(np.ptp(allx), np.ptp(ally)) * 1.15
    cx, cy = (allx.max() + allx.min()) / 2, (ally.max() + ally.min()) / 2
    s = min(panel_w, ph) / span
    def xy(a, d):  # RA increases to the left on the sky
        return x0 + panel_w / 2 - (a - cx) * s, y0 + ph / 2 - (d - cy) * s
    out = [f'<rect x="{x0:.1f}" y="{y0}" width="{panel_w:.1f}" height="{ph}" fill="none" stroke="#2a2b30"/>']
    for (a, d, col, w, dash) in curves:
        X, Y = xy(a, d)
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(X[::4], Y[::4]))
        out.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{w}"'
                   + (f' stroke-dasharray="{dash}"' if dash else "") + ' stroke-linecap="round"/>')
    # scale bar: 1 mas
    bar = 1.0 * s
    bx, by = x0 + 14, y0 + ph - 16
    lab = "1 mas"
    if bar > panel_w * 0.6:
        bar, lab = 0.1 * s, "0.1 mas"
    if bar < 8:
        bar, lab = 10 * s, "10 mas"
    out.append(f'<line x1="{bx:.1f}" y1="{by}" x2="{bx + bar:.1f}" y2="{by}" stroke="{faint}" stroke-width="2"/>')
    out.append(f'<text x="{bx:.1f}" y="{by - 7}" fill="{faint}" font-size="11">{lab}</text>')
    out.append(f'<text x="{x0:.1f}" y="{y0 + ph + 30}" fill="{ink}" font-size="15">{title}</text>')
    out.append(f'<text x="{x0:.1f}" y="{y0 + ph + 52}" fill="{faint}" font-size="12">{sub}</text>')
    return "\n".join(out)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia, serif">',
       f'<rect width="{W}" height="{H}" fill="{bg}"/>',
       f'<text x="{pad}" y="40" fill="{ink}" font-size="20">The curl · a star in Ophiuchus, three years, as Gaia would trace it</text>',
       panel(0, [(ma + pa, md + pd, faint, 1.2, "3 4"), (ma + pa + oa, md + pd + od, ink, 1.6, None)],
             "1 · everything", "drift + yearly parallax + the 185-day orbit"),
       panel(1, [(pa, pd, faint, 1.2, "3 4"), (pa + oa, pd + od, ink, 1.6, None)],
             "2 · drift removed", "dashed: an alone star. solid: this one"),
       panel(2, [(oa, od, ink, 1.8, None)],
             "3 · parallax removed", f"the orbit alone, a = {a_mas:.2f} mas: all there is of the hole"),
       '</svg>']
open(__file__.replace(".py", ".svg"), "w").write("\n".join(svg))

print(f"a_tot = {a_tot_au:.3f} AU, star's orbit a = {a_star_au:.3f} AU")
print(f"parallax = {plx:.3f} mas, orbit a = {a_mas:.3f} mas, ratio {a_mas/plx:.2f}")
print(f"orbit spans {np.ptp(oa):.2f} x {np.ptp(od):.2f} mas; parallax spans {np.ptp(pa):.2f} x {np.ptp(pd):.2f} mas")
print(f"proper motion over 3 yr: {np.hypot(mu_a, mu_d)*3:.1f} mas")
