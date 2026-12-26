"""Plain Bob Minor, a plain course, for Christmas morning.

Six bells, rung in the English way: not a tune but a walk through
permutations. Every row is a different order of the six bells, each bell
sounding exactly once per row. Bells may only move one place per row
(a heavy bell swinging full circle can be delayed or advanced by one
blow, no more), so the order changes by swapping adjacent pairs.

Place notation for a lead of Plain Bob Minor:  x 16 x 16 x 16 x 16 x 16 x 12
  x   : every pair swaps (12 34 56 -> 21 43 65)
  16  : bells in 1st and 6th place stay ("make places"), the middle pairs swap
  12  : at the lead end, 1st and 2nd stay, the others swap
Five leads of twelve rows bring the bells back to rounds: 60 rows, all
different. The script checks both.

Bells reuse the partials from yesterday's piece (the-note-the-bell-doesnt-have).
Tuned to the top six notes of a major scale, treble highest, tenor on D4.
Rhythm: open handstroke leading, i.e. an extra beat of silence before every
handstroke row, the way a tower actually sounds.
"""
import numpy as np, wave

SR = 44100
N = 6
BLOW = 0.27          # seconds between blows (a peal-speed six)
TENOR = 293.66       # D4 prime
# major scale degrees from tenor: 0 2 4 5 7 9 -> D E F# G A B ; treble = B4
BELL = [
    ("hum",        0.50, 0.55, 9.0),
    ("prime",      1.00, 0.45, 5.5),
    ("tierce",     1.20, 0.50, 4.0),
    ("quint",      1.50, 0.18, 2.6),
    ("nominal",    2.00, 0.70, 2.4),
    ("superquint", 3.00, 0.32, 1.3),
    ("octnom",     4.00, 0.22, 0.9),
    ("upper1",     5.03, 0.10, 0.55),
    ("upper2",     6.10, 0.07, 0.40),
]

# ---------- the method ----------
def apply(row, pn):
    row = list(row)
    keep = set() if pn == "x" else {int(c) - 1 for c in pn}
    i = 0
    while i < N:
        if i in keep:
            i += 1
        else:
            row[i], row[i + 1] = row[i + 1], row[i]
            i += 2
    return tuple(row)

LEAD = ["x", "16", "x", "16", "x", "16", "x", "16", "x", "16", "x", "12"]
rounds = tuple(range(1, N + 1))
rows = [rounds]
for lead in range(5):
    for pn in LEAD:
        rows.append(apply(rows[-1], pn))
assert rows[-1] == rounds, "did not come round"
assert len(set(rows[:-1])) == 60, "false: a row repeats"
for a, b in zip(rows, rows[1:]):
    assert all(abs(a.index(k) - b.index(k)) <= 1 for k in rounds)
print("true, 60 changes, comes round")

# ---------- the bells ----------
def strike(f0, dur, seed, size):
    rng = np.random.default_rng(seed)
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros_like(t)
    for name, r, a, tau in BELL:
        f = f0 * r
        if f > SR / 2.2:
            continue
        tau = tau * size ** 1.2           # smaller bells die sooner
        split = f * 0.0012 * (1 + rng.random())
        ph = rng.random() * 2 * np.pi
        out += a * np.exp(-t / tau) * 0.5 * (
            np.sin(2*np.pi*f*t + ph) + np.sin(2*np.pi*(f + split)*t + ph))
    n = int(0.010 * SR)
    out[:n] += rng.standard_normal(n) * np.exp(-np.arange(n) / (0.002*SR)) * 0.2
    return out * np.minimum(1, t / 0.0015)

semis = [9, 7, 5, 4, 2, 0]
f0s = [TENOR * 2 ** (s / 12) for s in semis]
sizes = [TENOR / f for f in f0s]           # 1.0 for the tenor, smaller above
templates = {b: [strike(f0s[b-1], 7.0, 10*b + v, sizes[b-1]) *
                 (0.55 + 0.45 * sizes[b-1]) for v in range(3)]
             for b in rounds}

# ---------- the touch ----------
touch = [rounds] * 6 + rows[1:] + [rounds] * 5   # rounds, the course, rounds
rng = np.random.default_rng(1225)
events, t = [], 1.0
for i, row in enumerate(touch):
    if i % 2 == 0 and i > 0:
        t += BLOW                       # handstroke gap
    for place, bell in enumerate(row):
        jitter = rng.normal(0, 0.012)   # ringers are people
        loud = 1 + rng.normal(0, 0.06)
        events.append((t + jitter, bell, loud))
        t += BLOW
total = t + 8
y = np.zeros(int(total * SR))
for when, bell, loud in events:
    s = templates[bell][rng.integers(3)] * loud
    k = int(when * SR)
    y[k:k + len(s)] += s[:len(y) - k]

# heard from the churchyard: a little distance, a little stone
a = 0.35  # one-pole lowpass
from scipy.signal import lfilter
y = lfilter([1 - a], [1, -a], y)
for d, g in [(0.043, 0.20), (0.067, 0.16), (0.109, 0.12), (0.173, 0.09), (0.251, 0.06)]:
    k = int(d * SR)
    y[k:] += g * y[:-k]
y /= np.max(np.abs(y)) * 1.12
fade = int(3 * SR)
y[-fade:] *= np.linspace(1, 0, fade)
with wave.open(__file__.replace(".py", ".wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((y * 32767).astype(np.int16).tobytes())
print(f"{len(y)/SR:.1f} s, {len(touch)} rows")

# ---------- the blue line ----------
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
course = rows
fig, ax = plt.subplots(figsize=(6.2, 16))
ax.set_xlim(-0.8, N - 0.2); ax.set_ylim(len(course) - 0.4, -0.8)
ax.axis("off")
paper, ink = "#f4efe4", "#3a352d"
fig.patch.set_facecolor(paper)
for r, row in enumerate(course):
    for p, b in enumerate(row):
        c = ink if b not in (1, 2) else paper
        ax.text(p, r, str(b), ha="center", va="center", fontsize=9,
                family="serif", color=c)
    if r % 12 == 0:
        ax.axhline(r + 0.5, color="#b9ae98", lw=0.6, xmin=0.05, xmax=0.95)
for bell, col, lw in [(1, "#b8452f", 1.4), (2, "#2f5d9c", 2.2)]:
    path = [row.index(bell) for row in course]
    ax.plot(path, range(len(course)), color=col, lw=lw, solid_capstyle="round")
ax.set_title("Plain Bob Minor, plain course\n"
             "treble (red) plain hunts; the 2 (blue) works through every place",
             fontsize=10, family="serif", color=ink)
plt.savefig(__file__.replace(".py", ".png"), dpi=130, facecolor=paper,
            bbox_inches="tight")
