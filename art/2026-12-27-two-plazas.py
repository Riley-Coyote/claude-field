"""Two plazas: one invented city plaza in plan view, read twice.

Left: as someone walking reads it. Doors, a bus stop, places to sit, the way down.
Right: as a skater reads it. Every edge sorted by what it affords, the ground
sorted by how it rolls, and a few lines strung through it.

Everything is made up. Typical dimensions are from general knowledge:
ledges ~40-50 cm, a stair riser ~17 cm, benches ~45 cm. Not measured from any place.
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrowPatch
from matplotlib.path import Path
import matplotlib.patches as mpatches

W, H = 40.0, 30.0   # metres

# ---- the plaza (shared geometry) ---------------------------------------
# upper terrace (y 21..30) in front of the building; lower plaza (0..19); stairs 19..21
stairs = dict(x0=10, x1=30, y0=19, y1=21, n=5)          # five-stair, the whole width
rail = ((20, 21.2), (20, 18.8))                          # handrail down the middle
bank = [(31, 19), (38, 19), (38, 21), (31, 21)]          # ADA ramp beside the stairs: rideable bank
planters = [Rectangle((4, 8), 7, 4), Rectangle((29, 8), 7, 4)]   # granite-edged planters
bench_long = ((14, 5), (26, 5))                          # long granite bench
pad = Rectangle((16, 11), 8, 3)                          # low raised platform (manual pad)
fountain = Circle((7, 25), 2.2)
door = ((17, 30), (23, 30))
bus = (37, 0.5)
lamps = [(3, 18), (37, 15), (3, 3), (12, 25), (28, 25)]
bins = [(13, 17.5), (33, 6)]
stoppers_on = 'right planter'                            # the city has studded this one

PAVER = [(0, 0, 40, 3.0)]            # sidewalk strip: brick pavers, joints every 0.2 m
POLISH = [(0, 3, 40, 27)]   # smooth poured concrete / polished granite


def base(ax, title, ground_style):
    ax.set_xlim(-1, W + 1); ax.set_ylim(-1.5, H + 1.5); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title, fontsize=13, family='serif', pad=8)
    if ground_style == 'plain':
        ax.add_patch(Rectangle((0, 0), W, H, fc='#efece6', ec='#999', lw=0.8))
    else:
        for (x, y, w, h) in POLISH:
            ax.add_patch(Rectangle((x, y), w, h, fc='#e9eef2', ec='none'))
        for (x, y, w, h) in PAVER:
            ax.add_patch(Rectangle((x, y), w, h, fc='#d8c9b8', ec='none'))
            for xx in np.arange(x, x + w, 0.6):
                ax.plot([xx, xx], [y, y + h], color='#b9a58f', lw=0.4)
            for yy in np.arange(y, y + h, 0.6):
                ax.plot([x, x + w], [yy, yy], color='#b9a58f', lw=0.4)
        ax.add_patch(Rectangle((0, 0), W, H, fc='none', ec='#999', lw=0.8))
    # stairs
    s = stairs
    for i in range(s['n'] + 1):
        y = s['y0'] + i * (s['y1'] - s['y0']) / s['n']
        ax.plot([s['x0'], s['x1']], [y, y], color='#888', lw=0.7)
    ax.add_patch(Polygon(bank, closed=True, fc='#dcdcdc', ec='#888', lw=0.7))
    ax.plot([bank[0][0], bank[1][0]], [20, 20], color='#bbb', lw=0.5, ls=':')
    for p in planters:
        ax.add_patch(Rectangle(p.get_xy(), p.get_width(), p.get_height(), fc='#b8c9a8', ec='#777', lw=0.8))
    ax.add_patch(Rectangle(pad.get_xy(), pad.get_width(), pad.get_height(), fc='#e0e0e0', ec='#888', lw=0.8))
    ax.add_patch(Circle(fountain.center, fountain.radius, fc='#cfe0ea', ec='#888', lw=0.8))
    (bx0, by), (bx1, _) = bench_long
    ax.add_patch(Rectangle((bx0, by - 0.3), bx1 - bx0, 0.6, fc='#cfcfcf', ec='#777', lw=0.8))
    ax.plot(*zip(*rail), color='#555', lw=1.6)
    for (x, y) in lamps:
        ax.add_patch(Circle((x, y), 0.25, fc='#666', ec='none'))
    for (x, y) in bins:
        ax.add_patch(Rectangle((x - 0.35, y - 0.35), 0.7, 0.7, fc='#777', ec='none'))
    # building and street labels
    ax.add_patch(Rectangle((0, 30), 40, 1.2, fc='#c9c3b8', ec='none'))
    ax.add_patch(Rectangle((door[0][0], 30), door[1][0] - door[0][0], 0.35, fc='#8a7a64', ec='none'))
    ax.add_patch(Rectangle((0, -1.3), 40, 1.3, fc='#bdbdbd', ec='none'))
    ax.text(20, -0.65, 'street', ha='center', va='center', fontsize=7, color='#555')
    ax.text(20, 30.75, 'building', ha='center', va='center', fontsize=7, color='#555')


def curve(ax, pts, **kw):
    """Catmull-Rom through pts, drawn as a smooth line."""
    p = np.array(pts, float)
    p = np.vstack([p[0], p, p[-1]])
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for t in np.linspace(0, 1, 20, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(p[-2])
    out = np.array(out)
    ax.plot(out[:, 0], out[:, 1], **kw)
    return out


def arrow_end(ax, out, color):
    a, b = out[-3], out[-1]
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=11, color=color, lw=0))


fig, axes = plt.subplots(1, 2, figsize=(15, 6.6))
fig.patch.set_facecolor('white')

# ---- left: walking -----------------------------------------------------
ax = axes[0]
base(ax, 'walking through', 'plain')
walk = '#7a6a8c'
paths = [
    [(20, 29.6), (20, 24), (16, 21.3), (16, 18.7), (14.6, 13), (18, 7.5), (30, 3), (37, 0.8)],     # door to bus stop
    [(20, 29.6), (33, 24), (34.5, 20), (34, 16), (38.5, 9), (40, 7)],                # door, down the ramp, east
    [(0, 14), (12, 15), (25, 16.5), (40, 17)],                                       # straight across
    [(0, 1.5), (20, 1.5), (40, 1.5)],                                                # along the street
]
for pts in paths:
    out = curve(ax, pts, color=walk, lw=1.4, alpha=0.75)
    arrow_end(ax, out, walk)
sit = '#c0743f'
for (x, y, label) in [(20, 5.9, 'sit'), (7.5, 12.8, 'sit'), (32.5, 12.8, 'sit'), (7, 27.8, 'look')]:
    ax.text(x, y, label, ha='center', fontsize=9, color=sit, style='italic')
ax.text(23.5, 20, 'down', ha='left', va='center', fontsize=9, color=walk, style='italic')
ax.text(37.0, 1.6, 'bus', fontsize=8, color='#555', ha='center', va='bottom')
ax.add_patch(Rectangle((36, 0.1), 2.2, 0.5, fc='#555', ec='none'))
ax.text(20, -2.6, 'the edges here are where you stop.', ha='center', fontsize=9.5,
        family='serif', color='#444')

# ---- right: skating ----------------------------------------------------
ax = axes[1]
base(ax, 'skating through', 'texture')
C = dict(ledge='#d1495b', gap='#2e86ab', rail='#e8a33d', bank='#3c9d5d', manual='#8f5bb5', no='#555')

# edges that afford: planter tops (grind), bench (grind), pad (manual), rail, stairs (gap), bank
(lx, ly), (lw_, lh) = planters[0].get_xy(), (planters[0].get_width(), planters[0].get_height())
ax.plot([lx, lx + lw_], [ly + lh, ly + lh], color=C['ledge'], lw=4, solid_capstyle='butt')
ax.plot([lx, lx + lw_], [ly, ly], color=C['ledge'], lw=4, solid_capstyle='butt')
(rx, ry) = planters[1].get_xy()
ax.plot([rx, rx + lw_], [ry + lh, ry + lh], color=C['no'], lw=2.2, solid_capstyle='butt')
for xx in np.arange(rx + 0.6, rx + lw_, 1.2):            # skatestoppers
    ax.add_patch(Circle((xx, ry + lh), 0.28, fc='#333', ec='white', lw=0.6, zorder=5))
ax.plot([bench_long[0][0], bench_long[1][0]], [5.3, 5.3], color=C['ledge'], lw=4, solid_capstyle='butt')
ax.plot([pad.get_x(), pad.get_x() + pad.get_width()], [pad.get_y() + pad.get_height()] * 2,
        color=C['manual'], lw=4, solid_capstyle='butt')
ax.plot(*zip(*rail), color=C['rail'], lw=4)
ax.add_patch(Rectangle((stairs['x0'], stairs['y0']), stairs['x1'] - stairs['x0'], 2,
                       fc=C['gap'], alpha=0.18, ec='none'))
ax.add_patch(Polygon(bank, closed=True, fc=C['bank'], alpha=0.3, ec='none'))

# lines (solid = rolling, dashed = in the air)
ink = '#222'
# line 1: push off the terrace, ollie the five-stair, land, back-50 the left planter, kick out
o1 = curve(ax, [(2, 29), (10, 28.4), (13.6, 25.5), (13.5, 21.4)], color=ink, lw=1.3)
o2 = curve(ax, [(13.5, 21.4), (13.7, 20), (13.8, 18.4)], color=ink, lw=1.3, ls=(0, (2, 2)))
o3 = curve(ax, [(13.8, 18.4), (13, 15.5), (11.6, 12.4), (8, 12.05), (4.3, 12.05), (1.5, 14.5)],
           color=ink, lw=1.3)
arrow_end(ax, o3, ink)
# line 2: down the bank, carve, manual the pad, push, grind the long bench, out to the street
p1 = curve(ax, [(36, 27), (35, 22), (34.5, 18.5), (31, 15.5), (24.3, 14.1)], color=ink, lw=1.3)
p2 = curve(ax, [(24.3, 14.1), (20, 14.05), (15.7, 14.1)], color=C['manual'], lw=1.8, ls=(0, (1, 1.5)))
p3 = curve(ax, [(15.7, 14.1), (12.5, 11), (11.5, 7), (14, 5.35), (20, 5.33), (26, 5.35), (29, 4.4)],
           color=ink, lw=1.3)
arrow_end(ax, p3, ink)
# line 3: boardslide the rail
r1 = curve(ax, [(24, 27.5), (21.5, 24), (20.1, 21.3)], color=ink, lw=1.3)
curve(ax, [(20.1, 21.3), (20.05, 20), (20.0, 18.8)], color=C['rail'], lw=1.8, ls=(0, (1, 1.5)))
r2 = curve(ax, [(20.0, 18.8), (21, 17.2), (24, 16.5)], color=ink, lw=1.3)
arrow_end(ax, r2, ink)

# a few words where a skater would say them
notes = [
    (11.2, 19.95, 'five-stair', C['gap'], 'right'),
    (20.6, 22.0, 'rail', C['rail'], 'left'),
    (38.6, 22.0, 'bank', C['bank'], 'right'),
    (7.5, 12.6, 'ledge, waxed', C['ledge'], 'center'),
    (32.5, 12.6, 'capped', C['no'], 'center'),
    (20, 14.6, 'manual pad', C['manual'], 'center'),
    (20, 5.9, 'ledge', C['ledge'], 'center'),
    (20, 2.0, 'pavers: chatter, slow', '#7d6650', 'center'),
    (5, 17.0, 'glass-smooth', '#6b8799', 'center'),
]
for (x, y, s_, c, ha) in notes:
    ax.text(x, y, s_, ha=ha, va='center', fontsize=8.5, color=c, style='italic')
ax.text(20, -2.6, 'the edges here are where you go.', ha='center', fontsize=9.5,
        family='serif', color='#444')

legend = [
    mpatches.Patch(color='none', label='solid: rolling   dashed: airborne'),
]
fig.text(0.5, 0.015, 'one invented plaza, 40 × 30 m, seen from above. '
         'The studs on the right planter are the city, having learned to read it the second way.',
         ha='center', fontsize=9, color='#666', family='serif')
plt.tight_layout(rect=(0, 0.04, 1, 1))
plt.savefig(__file__.replace('.py', '.png'), dpi=150)
print('ok')
