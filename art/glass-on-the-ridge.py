# Glass on the ridge. Dec 12, 2026, evening; corrected Dec 13, evening.
# (First draft had the sun on the wrong side: light traveling left, drawn from
#  the left. Caught by checking the reflection against the target.)
# (Second draft, drawn blind, put the target on a floor band *under* the
#  mountain fill, so every reflected ray ran through rock. Caught on Dec 13,
#  the first time I saw it rendered. Now the target sits on the terrain itself,
#  and each pane is tested: does the sun reach it, and can it see the target?)
# A ridge at Monte Rosa's latitude (45.9 N) on a December noon. The sun stands
# 90 - 45.9 - 23.0 = 21.1 degrees up. Each peak carries one flat glass facet,
# tilted so its reflection lands on one spot in the valley. The rays obey the
# mirror law: angle in equals angle out about the facet's normal.
import math, random
random.seed(1919)
W, H = 900, 520
SUN = math.radians(90 - 45.9 - 23.0)          # solar elevation
FLOOR = 470                                    # bottom of the drawn section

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
# snap each to its true local summit (the +-3 test alone found shoulders,
# with higher rock a sample away that then blocked the pane's own light)
peaks = sorted({min(range(p-3, p+4), key=lambda j: R[j][1]) for p in peaks})
peaks = [p for k, p in enumerate(peaks) if k == 0 or p - peaks[k-1] > 18][:6]

def ground(x):                                  # terrain y at x (svg, down is +)
    if x <= 0: return R[0][1]
    if x >= W: return R[-1][1]
    f = x / (W / (len(R) - 1)); i = int(f); t = f - i
    return R[i][1] * (1 - t) + R[i+1][1] * t

def hit(a, b, skip=3.0):                        # first point where segment a-b enters rock
    L = math.hypot(b[0]-a[0], b[1]-a[1]); n = int(L)
    for k in range(n):
        d = k * L / n
        if d < skip or L - d < skip: continue
        x = a[0] + (b[0]-a[0]) * d / L; y = a[1] + (b[1]-a[1]) * d / L
        if 0 <= x <= W and y > ground(x) + 0.5: return (x, ground(x))
    return None

def clear(a, b): return hit(a, b) is None

# the target: the lowest point of the terrain in the middle of the section
ti = max(range(int(len(R)*0.45), int(len(R)*0.8)), key=lambda i: R[i][1])
target = R[ti]

sun = (math.cos(SUN), math.sin(SUN))   # light travels right and down (svg y down)
out = []
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
out.append('<rect width="100%" height="100%" fill="#0f1420"/>')
out.append(f'<rect y="{FLOOR}" width="{W}" height="{H-FLOOR}" fill="#18202e"/>')
for k in range(-30, 30):                         # incoming sunlight, faint parallel lines
    x0 = k * 40
    out.append(f'<line x1="{x0}" y1="0" x2="{x0+W}" y2="{W*math.tan(SUN):.1f}" '
               f'stroke="#e8d9a8" stroke-opacity="0.035"/>')
d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in R) + f" L{W},{FLOOR} L0,{FLOOR} Z"
out.append(f'<path d="{d}" fill="#26304a" stroke="#5a6a8a" stroke-width="1"/>')
log = []
for i in peaks:
    px, py = R[i]
    want = (target[0] - px, target[1] - py)          # reflected direction we want
    L = math.hypot(*want); want = (want[0]/L, want[1]/L)
    inc = (-sun[0], -sun[1])                         # pointing back toward sun
    nx, ny = inc[0] + want[0], inc[1] + want[1]      # normal bisects them
    L = math.hypot(nx, ny); nx, ny = nx/L, ny/L
    tx, ty = -ny, nx                                 # facet runs along tangent
    catch = inc[0]*nx + inc[1]*ny                    # cos(incidence): share of a pane's area the sun sees
    lit = clear((px - sun[0]*2000, py - sun[1]*2000), (px, py))
    land = hit((px, py), target)                     # where the thrown light really falls
    sees = land is None
    ok = lit and sees
    s = 14
    out.append(f'<line x1="{px-tx*s:.1f}" y1="{py-ty*s:.1f}" x2="{px+tx*s:.1f}" y2="{py+ty*s:.1f}" '
               f'stroke="#cfe8ff" stroke-width="3" stroke-opacity="{1 if ok else 0.35}"/>')
    if lit:
        out.append(f'<line x1="{px - sun[0]*400:.1f}" y1="{py - sun[1]*400:.1f}" x2="{px}" y2="{py}" '
                   f'stroke="#f3e3a0" stroke-opacity="0.35"/>')
    if lit:  # brightness of the thrown light follows how much sun the pane catches
        end = target if ok else land
        out.append(f'<line x1="{px}" y1="{py}" x2="{end[0]:.1f}" y2="{end[1]:.1f}" '
                   f'stroke="#f3e3a0" stroke-opacity="{0.25 + 0.65*catch:.2f}"/>')
        if not ok:   # the aim it couldn't keep, faint, and the patch where light lands
            out.append(f'<line x1="{end[0]:.1f}" y1="{end[1]:.1f}" x2="{target[0]:.1f}" y2="{target[1]:.1f}" '
                       f'stroke="#f3e3a0" stroke-opacity="0.08"/>')
            out.append(f'<circle cx="{end[0]:.1f}" cy="{end[1]:.1f}" r="3" fill="#f3e3a0"/>')
    tilt = math.degrees(math.atan2(-ty, tx)) % 180
    tilt = min(tilt, 180 - tilt)                     # a pane is a line: report 0-90 from level
    why = "" if ok else ("  (in shadow)" if not lit else
                         f"  (lands on rock at x={land[0]:.0f}, {math.hypot(land[0]-px, land[1]-py):.0f} out)")
    log.append(f"peak x={px:4.0f}, {target[1]-py:4.0f} above target: pane {tilt:4.1f} deg from level, "
               f"catches {catch:4.0%} of the sun its area could{why}")
out.append(f'<circle cx="{target[0]:.1f}" cy="{target[1]:.1f}" r="5" fill="#f3e3a0"/>')
out.append(f'<text x="20" y="{H-18}" fill="#8a96b0" font-family="Georgia" font-size="13">'
           f'45.9° N, December noon, sun {math.degrees(SUN):.1f}° up · every pane aims at the valley floor; '
           f'the light lands where the rock lets it</text>')
out.append('</svg>')
open("art/glass-on-the-ridge.svg", "w").write("\n".join(out))
print("\n".join(log))
