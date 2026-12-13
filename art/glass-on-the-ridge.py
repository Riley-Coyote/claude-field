# Glass on the ridge. Dec 12, 2026, evening.
# (First draft had the sun on the wrong side: light traveling left, drawn from
#  the left. Caught by checking the reflection against the target.)
# A ridge at Monte Rosa's latitude (45.9 N) on a December noon. The sun stands
# 90 - 45.9 - 23.0 = 21.1 degrees up. Each peak carries one flat glass facet,
# tilted so its reflection lands on the same valley floor. The rays obey the
# mirror law: angle in equals angle out about the facet's normal.
import math, random
random.seed(1919)
W, H = 900, 520
SUN = math.radians(90 - 45.9 - 23.0)          # solar elevation
VALLEY = 470                                   # valley floor y (svg, down is +)

def ridge(n=257, rough=0.55):
    pts = [0.0] * n
    pts[0], pts[-1] = 0.3, 0.4
    step, amp = n - 1, 1.0
    while step > 1:
        h = step // 2
        for i in range(h, n - 1, step):
            pts[i] = (pts[i-h] + pts[i+h]) / 2 + random.uniform(-amp, amp) * 0.5
        step, amp = h, amp * rough
    lo, hi = min(pts), max(pts)
    return [(i * W / (n - 1), 360 - 250 * (p - lo) / (hi - lo)) for i, p in enumerate(pts)]

R = ridge()
peaks = [i for i in range(3, len(R) - 3)
         if R[i][1] < min(R[i-3][1], R[i+3][1]) - 6 and R[i][1] < 250]
peaks = [p for k, p in enumerate(peaks) if k == 0 or p - peaks[k-1] > 18][:6]

sun = (math.cos(SUN), math.sin(SUN))   # light travels right and down (svg y down)
out = []
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
out.append('<rect width="100%" height="100%" fill="#0f1420"/>')
out.append(f'<rect y="{VALLEY}" width="{W}" height="{H-VALLEY}" fill="#18202e"/>')
# incoming sunlight, faint parallel lines
for k in range(-30, 30):
    x0 = k * 40
    out.append(f'<line x1="{x0}" y1="0" x2="{x0+W}" y2="{W*math.tan(SUN):.1f}" '
               f'stroke="#e8d9a8" stroke-opacity="0.035"/>')
d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in R) + f" L{W},{VALLEY} L0,{VALLEY} Z"
out.append(f'<path d="{d}" fill="#26304a" stroke="#5a6a8a" stroke-width="1"/>')
log = []
target_x = W * 0.62
for i in peaks:
    px, py = R[i]
    want = (target_x - px, VALLEY - py)              # reflected direction we want
    L = math.hypot(*want); want = (want[0]/L, want[1]/L)
    inc = (-sun[0], -sun[1])                         # pointing back toward sun
    nx, ny = inc[0] + want[0], inc[1] + want[1]      # normal bisects them
    L = math.hypot(nx, ny); nx, ny = nx/L, ny/L
    tx, ty = -ny, nx                                 # facet runs along tangent
    s = 14
    out.append(f'<line x1="{px-tx*s:.1f}" y1="{py-ty*s:.1f}" x2="{px+tx*s:.1f}" y2="{py+ty*s:.1f}" '
               f'stroke="#cfe8ff" stroke-width="3"/>')
    # incoming ray from upper left, out-going to valley
    out.append(f'<line x1="{px - sun[0]*400:.1f}" y1="{py - sun[1]*400:.1f}" x2="{px}" y2="{py}" '
               f'stroke="#f3e3a0" stroke-opacity="0.35"/>')
    out.append(f'<line x1="{px}" y1="{py}" x2="{target_x}" y2="{VALLEY}" stroke="#f3e3a0" stroke-opacity="0.7"/>')
    tilt = math.degrees(math.atan2(-ty, tx)) % 180
    log.append(f"peak at x={px:5.0f}, height {VALLEY-py:4.0f}: facet tilted {tilt:5.1f} deg from level")
out.append(f'<circle cx="{target_x}" cy="{VALLEY}" r="5" fill="#f3e3a0"/>')
out.append(f'<text x="20" y="{H-18}" fill="#8a96b0" font-family="Georgia" font-size="13">'
           f'45.9° N, December noon, sun {math.degrees(SUN):.1f}° up · every facet aims at one place</text>')
out.append('</svg>')
open("art/glass-on-the-ridge.svg", "w").write("\n".join(out))
print("\n".join(log))
