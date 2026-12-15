"""
Geminids, one night compressed.

The night of Dec 14-15, 2026, from latitude 40 N, 18:00 to 06:30 local
mean time, squeezed into about four minutes.

What's modelled (offline, from memory, unchecked against an IMO table):
  radiant     RA 7h28m, Dec +32.5  (near Castor)
  ZHR         ~140 near peak, held flat across the night
  rate seen   ZHR * sin(h_radiant)^1.0 * r^(LM - 6.5),  LM = 6.0 dark site
  population  r = 2.4: each magnitude fainter is 2.4x as many meteors
  Moon        ~5 days old (new ~Dec 9), sets mid-evening: LM poorer before
              moonset, modelled crudely as LM 5.3 until 21:00

Each meteor is one event drawn from that rate (Poisson):
  loudness    from magnitude (2.512^-m, compressed so faint ones are
              barely there and fireballs are not deafening)
  length      brighter ones last longer (0.15 s faint .. 1.2 s fireball)
  pitch       from where it appears in the sky: altitude 15 deg -> low,
              zenith -> high, on a continuous scale (no key)
  pan         from azimuth, east hard left round to west hard right
              (as if lying on your back, head to the north)
  fireballs   (mag <= -2) get a low long tail underneath

Under it, very quiet: a hum whose pitch is the radiant's altitude.
It rises out of the eastern horizon at dusk, crests near 2 a.m., and is
still high at dawn. That's the clock of the night.
"""
import numpy as np, wave, sys

SR = 44100
rng = np.random.default_rng(20261214)

LAT = np.radians(40.0)
RA = (7 + 28/60) * 15.0           # degrees
DEC = np.radians(32.5)

# local sidereal time: LST at local midnight on Dec 14 ~ 5.55 h (from
# 0h at the Sept equinox midnight + ~3m56s/day). good to a few minutes.
LST_MIDNIGHT_H = 5.55

T0, T1 = 18.0, 30.5               # local hours (30.5 = 06:30 next morning)
DUR = 240.0                       # seconds of audio
def t_audio(hr): return (hr - T0) / (T1 - T0) * DUR

def radiant_alt(hr):
    lst = (LST_MIDNIGHT_H + (hr - 24.0) * 1.0027379) * 15.0
    H = np.radians(lst - RA)
    s = np.sin(LAT)*np.sin(DEC) + np.cos(LAT)*np.cos(DEC)*np.cos(H)
    return np.degrees(np.arcsin(np.clip(s, -1, 1)))

ZHR, R = 140.0, 2.4
def lm(hr): return 5.3 if hr < 21.0 else 6.0
def rate_per_hour(hr):
    h = radiant_alt(hr)
    if h <= 0: return 0.0
    return ZHR * np.sin(np.radians(h)) * R ** (lm(hr) - 6.5)

# --- draw meteors: thinning of a Poisson process -------------------------
events = []
step = 1/60                         # one minute
hr = T0
while hr < T1:
    lam = rate_per_hour(hr) * step
    for _ in range(rng.poisson(lam)):
        t = hr + rng.random() * step
        # magnitude: P(m) ∝ R^m, truncated to [-4, LM]
        top = lm(t)
        u = rng.random()
        a, b = R ** -4.0, R ** top
        m = np.log(a + u * (b - a)) / np.log(R)
        # position: uniform over sky above 15 deg altitude
        z = rng.uniform(np.sin(np.radians(15)), 1.0)
        alt = np.degrees(np.arcsin(z))
        az = rng.uniform(0, 360)
        events.append((t, m, alt, az))
    hr += step

events.sort()
n = len(events)
mags = np.array([e[1] for e in events])
print(f"{n} meteors drawn; brightest {mags.min():.1f}; "
      f"fireballs (<= -2): {(mags <= -2).sum()}; "
      f"naked-eye bright (<= 1): {(mags <= 1).sum()}", file=sys.stderr)

# --- render ---------------------------------------------------------------
N = int(SR * (DUR + 4))
L = np.zeros(N); Rch = np.zeros(N)

def add(sig, start, pan):
    i = int(start * SR)
    j = min(N, i + len(sig))
    sig = sig[: j - i]
    gl, gr = np.cos(pan * np.pi/2), np.sin(pan * np.pi/2)
    L[i:j] += sig * gl
    Rch[i:j] += sig * gr

for (t, m, alt, az) in events:
    flux = 2.512 ** (-m)                       # relative to mag 0
    amp = 0.22 * flux ** 0.35                  # compressed loudness
    length = np.clip(0.15 + 0.22 * (3 - m), 0.15, 1.2)
    k = int(length * SR)
    tt = np.arange(k) / SR
    # pitch from altitude: 15 deg -> 330 Hz, 90 deg -> 1760 Hz, log scale
    f = 330 * (1760/330) ** ((alt - 15) / 75)
    # a meteor brightens then dies: fast rise, longer fall; slight downward
    # glide as it burns deeper
    env = (1 - np.exp(-tt / (0.12*length))) * np.exp(-tt / (0.35*length))
    phase = 2*np.pi*np.cumsum(f * (1 - 0.06 * tt/length)) / SR
    sig = amp * env * (np.sin(phase) + 0.25*np.sin(2.01*phase))
    # pan: azimuth 90 (E) -> left, 270 (W) -> right, N/S centre
    pan = 0.5 - 0.5 * np.sin(np.radians(az))
    add(sig, t_audio(t), pan)
    if m <= -2:                                # fireball tail
        k2 = int(3.5 * SR); t2 = np.arange(k2)/SR
        f2 = f / 4
        tail = 0.18 * flux**0.2 * (1-np.exp(-t2/0.2)) * np.exp(-t2/1.2) \
               * np.sin(2*np.pi*f2*t2) * (1 + 0.3*np.sin(2*np.pi*0.7*t2))
        add(tail, t_audio(t) + 0.05, pan)

# radiant hum: 55 Hz at the horizon .. 110 Hz at the zenith
ts = np.arange(int(SR*DUR)) / SR
hrs = T0 + ts / DUR * (T1 - T0)
hs = np.array([radiant_alt(h) for h in hrs[::441]])
hs = np.interp(np.arange(len(ts)), np.arange(0, len(ts), 441)[:len(hs)], hs)
fh = 55 * 2 ** (np.clip(hs, 0, 90) / 90)
gate = np.clip(hs / 5, 0, 1)
fade = np.minimum(1, np.minimum(ts / 6, (DUR - ts) / 6))
hum = 0.010 * gate * fade * np.sin(2*np.pi*np.cumsum(fh)/SR)
L[:len(hum)] += hum; Rch[:len(hum)] += hum

peak = max(np.abs(L).max(), np.abs(Rch).max())
st = np.stack([L, Rch], 1) / peak * 0.9
out = sys.argv[1] if len(sys.argv) > 1 else "2026-12-14-geminids.wav"
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())

# hourly table, for the note
for h in range(18, 31):
    print(f"{h%24:02d}:00  radiant {radiant_alt(h):5.1f} deg  "
          f"~{rate_per_hour(h):5.1f}/hr", file=sys.stderr)
