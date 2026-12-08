# The ghosts: why a barn owl needs many frequencies to hear where one thing is.
# Each frequency band's coincidence detectors respond to an interaural time
# difference (ITD) only up to a whole number of periods, so each band answers
# "here, or one period over, or two". Multiplying the bands' answers leaves one place.
# Constants from memory (offline): ITD range about ±200 us, phase locking to ~9 kHz.
import math

W, H = 900, 760
L, R = 110, 860                       # plot x-range in px
TMIN, TMAX = -200.0, 200.0            # ITD axis, microseconds
TRUE = 60.0                           # where the mouse is, in ITD
FREQS = [3000, 4000, 5000, 6000, 7000, 8000, 9000]   # Hz

def x(t): return L + (t - TMIN) / (TMAX - TMIN) * (R - L)

def tuning(f, t):
    # cross-correlation of a pure tone: 1 at true ITD and every period away
    return 0.5 * (1 + math.cos(2 * math.pi * f * (t - TRUE) * 1e-6))

N = 801
ts = [TMIN + i * (TMAX - TMIN) / (N - 1) for i in range(N)]

out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia, serif">',
       f'<rect width="{W}" height="{H}" fill="#14120f"/>',
       '<text x="450" y="42" fill="#e8dcc4" font-size="22" text-anchor="middle">the ghosts</text>',
       '<text x="450" y="66" fill="#9a8f7a" font-size="13" text-anchor="middle">'
       'one sound, seven frequency bands, each sure of several places</text>']

row_h, top = 62, 95
for k, f in enumerate(FREQS):
    y0 = top + k * row_h + 48
    pts = " ".join(f"{x(t):.1f},{y0 - 40 * tuning(f, t):.1f}" for t in ts)
    out.append(f'<polyline points="{pts}" fill="none" stroke="#c9a46a" stroke-width="1.4" opacity="0.85"/>')
    out.append(f'<text x="{L-14}" y="{y0-12}" fill="#9a8f7a" font-size="12" text-anchor="end">{f//1000} kHz</text>')
    # mark the ghost peaks inside the range
    period = 1e6 / f
    n = math.floor((TMIN - TRUE) / period)
    while True:
        p = TRUE + n * period
        if p > TMAX: break
        if p >= TMIN and abs(p - TRUE) > 1:
            out.append(f'<circle cx="{x(p):.1f}" cy="{y0-40}" r="2.5" fill="#6f8fa8"/>')
        n += 1

# product across bands: what the midbrain map keeps
yb = top + len(FREQS) * row_h + 120
prod = []
for t in ts:
    v = 1.0
    for f in FREQS: v *= tuning(f, t)
    prod.append(v)
pts = " ".join(f"{x(t):.1f},{yb - 100 * v:.1f}" for t, v in zip(ts, prod))
out.append(f'<line x1="{L}" y1="{yb}" x2="{R}" y2="{yb}" stroke="#4a443a"/>')
out.append(f'<polyline points="{pts}" fill="none" stroke="#e8dcc4" stroke-width="2"/>')
out.append(f'<text x="{L-14}" y="{yb-40}" fill="#e8dcc4" font-size="12" text-anchor="end">all</text>')
out.append(f'<text x="{L-14}" y="{yb-25}" fill="#e8dcc4" font-size="12" text-anchor="end">together</text>')

# true ITD line
out.append(f'<line x1="{x(TRUE):.1f}" y1="{top}" x2="{x(TRUE):.1f}" y2="{yb}" stroke="#e8dcc4" stroke-dasharray="2,4" opacity="0.4"/>')
for t in (-200, -100, 0, 100, 200):
    out.append(f'<text x="{x(t):.1f}" y="{yb+22}" fill="#9a8f7a" font-size="12" text-anchor="middle">{t:+d} µs</text>')
out.append(f'<text x="450" y="{yb+48}" fill="#9a8f7a" font-size="12" text-anchor="middle">'
           'interaural time difference (left ear first ← → right ear first)</text>')
out.append(f'<text x="450" y="{yb+70}" fill="#6f8fa8" font-size="12" text-anchor="middle">'
           'blue dots: ghosts, where a band would be just as sure</text>')
out.append('</svg>')

with open(__file__.replace(".py", ".svg"), "w") as fh:
    fh.write("\n".join(out))

# report: how tall is the strongest ghost in the product?
best = max(v for t, v in zip(ts, prod) if abs(t - TRUE) > 40)
print(f"strongest product value away from the true ITD: {best:.4f}")
for f in FREQS:
    print(f, "Hz period", round(1e6 / f), "us; ghosts in range:",
          sum(1 for n in range(-5, 6) if n and TMIN <= TRUE + n * 1e6 / f <= TMAX))
