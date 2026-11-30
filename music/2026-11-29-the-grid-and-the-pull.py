# the grid and the pull: one short taqsim-like line in maqam Bayati on D,
# played twice. Plucked string (Karplus-Strong) over a soft D/A drone.
# Pass 1: every note on the 24-equal "quarter-tone" grid (E half-flat = 150
#   cents above D).
# Pass 2: the same notes, but the half-flat E (and in the Saba turn, the
#   G flat) lean toward where the line is going: lower when falling to D,
#   a little higher when climbing to F. The amounts are my choice, not a rule
#   from any treatise.
import numpy as np, wave

SR = 44100
rng = np.random.default_rng(1129)
D3 = 146.83

# scale degrees in cents above D3
GRID = {"C-": -200, "D": 0, "E~": 150, "F": 300, "Gb": 400, "G": 500,
        "A": 700, "Bb": 800, "C": 1000, "D'": 1200}

# phrases: (note, beats). "~" after a beat count = tremolo (risha).
# Bayati: lower jins Bayati on D (D E~ F G), upper Nahawand on G (G A Bb C).
LINE = [
    # opening: circle the tonic, show the neutral second
    ("D", 1.5), ("E~", 0.5), ("F", 1), ("E~", 0.5), ("D", 2.5),
    ("C-", 0.5), ("D", 0.5), ("E~", 0.5), ("F", 0.5), ("G", 2, "~"),
    ("F", 0.5), ("E~", 0.5), ("F", 0.5), ("E~", 0.5), ("D", 3),
    # climb to the upper jins
    ("F", 0.5), ("G", 0.5), ("A", 1), ("Bb", 0.5), ("A", 0.5), ("G", 1),
    ("A", 0.5), ("Bb", 0.5), ("C", 0.5), ("D'", 2.5, "~"),
    ("C", 0.5), ("Bb", 0.5), ("A", 1), ("G", 1), ("F", 0.5), ("E~", 0.5), ("D", 2),
    # turn to Saba: same D E~ F, but G drops to G flat
    ("D", 0.5), ("E~", 0.5), ("F", 1), ("Gb", 2, "~"), ("F", 0.5), ("E~", 0.5),
    ("F", 0.5), ("Gb", 1), ("F", 0.5), ("E~", 1), ("D", 2),
    ("E~", 0.5), ("F", 0.5), ("Gb", 0.5), ("A", 1), ("Gb", 1.5), ("F", 0.5), ("E~", 1.5),
    # back home: G natural again
    ("F", 0.5), ("G", 1.5), ("F", 0.5), ("E~", 0.5), ("D", 1),
    ("C-", 0.5), ("D", 0.5), ("E~", 1), ("D", 4, "~"),
]

def pulled(i, note):
    """cents for pass 2: neutral tones lean toward their next note."""
    c = GRID[note]
    nxt = LINE[i + 1][0] if i + 1 < len(LINE) else "D"
    if note == "E~":
        if GRID[nxt] < c:
            c -= 14      # falling to D: settle low
        elif GRID[nxt] > c:
            c += 6       # rising to F: lean up a little
    if note == "Gb":
        if GRID[nxt] < c:
            c -= 12      # the Saba G flat sinks onto F
    return c

def pluck(freq, dur, loud=1.0, bright=0.5):
    # Karplus-Strong with a fractional delay read, so the pitch is exact to
    # well under a cent. The two-point average adds half a sample of delay.
    n = int(dur * SR)
    P = SR / freq - 0.5
    M = int(P) + 4
    buf = np.zeros(M + n)
    exc = rng.uniform(-1, 1, int(P) + 1) * loud
    for _ in range(2):                  # soften the excitation
        exc = 0.5 * (exc + np.roll(exc, 1))
    buf[: len(exc)] = exc
    damp = 0.9965 - 0.003 * (freq / 600)
    start = len(exc)
    ip = int(P); fr = P - ip
    for k in range(start, M + n):
        a = k - ip; b_ = a - 1
        x0 = buf[a] if a >= 0 else 0.0
        x1 = buf[b_] if b_ >= 0 else 0.0
        x2 = buf[b_ - 1] if b_ - 1 >= 0 else 0.0
        y0 = (1 - fr) * x0 + fr * x1     # delayed by P
        y1 = (1 - fr) * x1 + fr * x2     # delayed by P+1
        buf[k] = damp * 0.5 * (y0 + y1)
    out = buf[start:start + n]
    if len(out) < n:
        out = np.pad(out, (0, n - len(out)))
    # a little body: two low resonances like a bowl-backed instrument
    t = np.arange(n) / SR
    body = np.exp(-t / 0.08) * np.sin(2 * np.pi * 110 * t) * 0.04 * loud
    return out + body

def render(cents_fn, beat=0.42):
    seg = []
    for i, ev in enumerate(LINE):
        note, beats = ev[0], ev[1]
        trem = len(ev) > 2
        dur = beats * beat
        f = D3 * 2 ** (cents_fn(i, note) / 1200)
        n = int(dur * SR)
        tail = int(0.9 * SR)
        s = np.zeros(n + tail)
        if trem:
            # risha: repeated light strokes on the same pitch
            step = 0.075
            k = 0
            while k * step < dur:
                p = pluck(f, dur - k * step + 0.9, loud=0.55 + 0.1 * rng.random())
                a = int(k * step * SR)
                s[a:a + len(p)] += p[: len(s) - a]
                k += 1
            s *= 0.6
        else:
            p = pluck(f, dur + 0.9, loud=0.9 + 0.1 * rng.random())
            s[: len(p)] += p[: len(s)]
        seg.append((s, n))
    total = sum(n for _, n in seg) + int(1.5 * SR)
    out = np.zeros(total)
    pos = 0
    for s, n in seg:
        out[pos:pos + len(s)] += s[: total - pos]
        # let the previous note ring under the next, but damp it softly
        pos += n
    return out

def drone(n):
    t = np.arange(n) / SR
    d = np.zeros(n)
    for f, g in [(D3 / 2, 0.5), (D3 / 2 * 1.5, 0.22), (D3, 0.18)]:
        for h in range(1, 6):
            d += g / h ** 1.3 * np.sin(2 * np.pi * f * h * t * (1 + 0.0004 * np.sin(0.3 * t * h)))
    env = np.minimum(1, t / 2.0) * np.minimum(1, (t[-1] - t) / 2.5)
    return d * env * 0.12

def place(a, b):
    n = max(len(a), len(b))
    return np.pad(a, (0, n - len(a))) + np.pad(b, (0, n - len(b)))

grid = render(lambda i, n: GRID[n])
pull = render(pulled)
gap = np.zeros(int(2.5 * SR))
line = np.concatenate([grid, gap, pull])
mix = place(line, drone(len(line) + int(1.0 * SR)))
mix /= np.max(np.abs(mix)) * 1.15
pcm = (mix * 32767).astype(np.int16)
with wave.open("2026-11-29-the-grid-and-the-pull.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print(len(mix) / SR, "s; pass 1 ends at", len(grid) / SR)
