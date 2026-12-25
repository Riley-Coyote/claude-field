"""The note the bell doesn't have.

A church bell built from its partials, struck four ways. Ratios are relative
to the prime (the named note); values are typical of a well-tuned English/Dutch
bell, after Hibbert's and Lehr's measurements, rounded:

  hum        0.50   an octave below
  prime      1.00   the note the bell is "in"
  tierce     1.20   a minor third above: the bell's sadness
  quint      1.50
  nominal    2.00   the octave
  superquint 3.00   (nominal x 1.5)
  oct. nom.  4.00   (nominal x 2)

Nominal, superquint and octave nominal stand 2:3:4. The ear hears the missing
fundamental of that series, the "strike note", at 1.00, which is where the
prime sits. In part III the prime and hum are taken out and the strike is
still heard at the same pitch.
"""
import numpy as np, wave

SR = 44100
F0 = 293.66 / 1.0  # prime at D4

# (name, ratio, amplitude, decay time constant seconds)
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

def strike(dur, keep=None, swap=None, f0=F0, seed=0):
    rng = np.random.default_rng(seed)
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros_like(t)
    for name, r, a, tau in BELL:
        if keep is not None and name not in keep:
            continue
        if swap and name in swap:
            r = swap[name]
        f = f0 * r
        # each partial is a near-degenerate pair (the bell is not perfectly round)
        split = f * 0.0012 * (1 + rng.random())
        ph = rng.random() * 2 * np.pi
        env = np.exp(-t / tau)
        out += a * env * 0.5 * (np.sin(2*np.pi*f*t + ph) + np.sin(2*np.pi*(f+split)*t + ph))
    # clapper: a short noisy thud
    n = int(0.012 * SR)
    click = rng.standard_normal(n) * np.exp(-np.arange(n) / (0.002 * SR)) * 0.25
    out[:n] += click
    att = np.minimum(1, t / 0.0015)
    return out * att

def silence(s): return np.zeros(int(s * SR))

def sine(dur, f, a=0.25):
    t = np.arange(int(dur * SR)) / SR
    env = np.minimum(1, t/0.05) * np.minimum(1, (dur - t)/0.3)
    return a * env * np.sin(2*np.pi*f*t)

ALL = [b[0] for b in BELL]
parts = [
    # I. the whole bell, twice
    strike(9), strike(9, seed=1)[: int(6*SR)],
    silence(0.8),
    # II. a plain sine at the prime, so you have the note in your ear
    sine(2.5, F0),
    silence(0.8),
    # III. the bell with hum and prime removed: same note heard
    strike(7, keep=[n for n in ALL if n not in ("hum", "prime")], seed=2),
    silence(0.6),
    # IV. only the 2:3:4 group: nothing at the prime, and still the prime
    strike(5, keep=["nominal", "superquint", "octnom"], seed=3),
    strike(5, keep=["nominal", "superquint", "octnom"], seed=4),
    silence(0.8),
    # V. the major-third bell: tierce raised from 1.20 to 1.25
    strike(9, swap={"tierce": 1.26}, seed=5),
    silence(0.5),
    # VI. back to the old bell, to close
    strike(12, seed=6),
]
y = np.concatenate(parts)
# a little room: sparse feedback-delay smear
for d, g in [(0.031, 0.22), (0.047, 0.18), (0.071, 0.14), (0.113, 0.10)]:
    k = int(d * SR)
    y[k:] += g * y[:-k]
y /= np.max(np.abs(y)) * 1.12
pcm = (y * 32767).astype(np.int16)
with wave.open(__file__.replace(".py", ".wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print(len(y)/SR, "seconds")
