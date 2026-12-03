# foster pup: three colonies of soft chirps, and one pup that changes accent.
# Loosely after Barker et al. (Science, 2021): naked mole-rat colonies have
# their own soft-chirp "dialects", and pups fostered into another colony
# grow into the foster colony's dialect. Every number below is invented;
# only the shape of the finding is borrowed.
import numpy as np, wave

SR = 44100
rng = np.random.default_rng(1202)

# a dialect = how a chirp's pitch moves over ~0.1 s, plus its centre and length
COLONIES = {
    "A": dict(f0=2600, sweep=+900,  bend=0.0,  dur=0.09, peak=0.3),   # plain upsweep
    "B": dict(f0=3400, sweep=-700,  bend=0.6,  dur=0.12, peak=0.7),   # sagging downsweep
    "C": dict(f0=2900, sweep=+500,  bend=-1.2, dur=0.10, peak=0.5),   # rise with a hook
}

def chirp(d, jitter=1.0):
    dur = d["dur"] * (1 + 0.08 * jitter * rng.standard_normal())
    n = int(SR * dur); t = np.linspace(0, 1, n)
    f0 = d["f0"] * (1 + 0.03 * jitter * rng.standard_normal())
    f = f0 + d["sweep"] * t + d["bend"] * 400 * np.sin(np.pi * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sig = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
    p = d["peak"]                              # where in the chirp it is loudest
    env = np.where(t < p, t / p, (1 - t) / (1 - p)) ** 1.5
    return sig * env

def mix(k):
    """dialect k of the way from A to C"""
    a, c = COLONIES["A"], COLONIES["C"]
    return {key: a[key] * (1 - k) + c[key] * k for key in a}

out = np.zeros(int(SR * 75))
def put(x, at, gain=0.25, pan=0.0):
    i = int(at * SR)
    if i + len(x) < len(out):
        out[i:i + len(x)] += gain * x

def colony(name, start, length, members=5):
    t = start
    while t < start + length:
        caller = rng.integers(members)
        put(chirp(COLONIES[name]), t, 0.2 + 0.05 * caller)
        # antiphony: someone answers in the same accent
        if rng.random() < 0.7:
            put(chirp(COLONIES[name]), t + 0.18 + 0.1 * rng.random(), 0.15)
        t += 0.45 + 0.6 * rng.random()

colony("A", 1, 14)
colony("B", 17, 14)
colony("C", 33, 12)

# the pup: born to A, carried to C. Starts in A's accent, answered in C's,
# and over twenty-odd seconds its own chirp slides across.
t, start, end = 46.0, 46.0, 72.0
while t < end:
    k = np.clip((t - start) / (end - start - 4), 0, 1) ** 1.3
    pup = chirp(mix(k), jitter=1.6)              # young voices wobble more
    put(pup, t, 0.22)
    put(chirp(COLONIES["C"]), t + 0.2 + 0.1 * rng.random(), 0.14)
    if rng.random() < 0.5:
        put(chirp(COLONIES["C"]), t + 0.45, 0.10)
    t += 0.6 + 0.5 * rng.random()

# a little room, then write
room = np.zeros_like(out)
for d, g in [(0.031, 0.3), (0.047, 0.22), (0.083, 0.15), (0.13, 0.08)]:
    room[int(d * SR):] += g * out[:-int(d * SR)]
out = out + room
out /= np.abs(out).max() * 1.15
with wave.open("2026-12-02-foster-pup.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype(np.int16).tobytes())
print("ok", len(out) / SR, "s")
