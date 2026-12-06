"""The Earth's vowel. Dec 5, evening.

The gap between the ground and the ionosphere is a hollow shell about
80 km thick. Lightning rings it. Its lowest resonances (Schumann's) sit
near 7.8, 14.3, 20.8, 27.3 and 33.8 Hz, each broad (Q around 4 to 6).

This plays that cavity sped up 32 times, which is five octaves: time and
pitch move together, so the ringing keeps its real shape. 42 s of audio
is about 22 minutes of Earth.

Each strike excites mode n in proportion to P_n(cos theta), theta being
the strike's angular distance from the listener. So where a storm is
changes the colour of its ring: at 90 degrees the odd modes vanish.

Figures are from memory (offline); see the .md for what's unchecked.
"""
import numpy as np
from scipy.signal import lfilter
from scipy.special import eval_legendre
import wave

SPEED = 32
SR_OUT = 44100
SR = SR_OUT / SPEED              # earth-time sample rate, ~1378 Hz
rng = np.random.default_rng(1205)

MODES = [  # (n, f Hz, Q)
    (1, 7.8, 4.0), (2, 14.3, 4.5), (3, 20.8, 5.0), (4, 27.3, 5.5), (5, 33.8, 6.0)]
FALLOFF = [1.0, 0.8, 0.65, 0.5, 0.4]

DUR_AUDIO = 42.0
N = int(DUR_AUDIO * SR_OUT)          # one sample per output sample
A = lambda t_audio: int(t_audio * SR_OUT)   # audio seconds -> index
FLASH_RATE = 45.0                # flashes/s worldwide, earth time


def strikes():
    """list of (sample index, amplitude, cos theta)."""
    out = []
    # A: three lone strikes at chosen distances, so the colour can be heard
    for t_audio, deg in [(0.5, 10), (2.0, 90), (3.5, 178)]:
        out.append((A(t_audio), 1.0, np.cos(np.radians(deg))))
    # B: the world's storms fading in, density rising exponentially
    t = 5.0 * SPEED                                   # earth seconds
    end = DUR_AUDIO * SPEED
    ramp = 12.0 * SPEED
    while t < end:
        frac = min(1.0, (t - 5.0 * SPEED) / ramp)
        rate = FLASH_RATE * (0.002 ** (1 - frac))     # 0.09/s -> 45/s
        t += rng.exponential(1 / rate)
        if t >= end:
            break
        amp = rng.lognormal(0, 0.8)
        cos_t = rng.uniform(-1, 1)                    # uniform over the sphere
        out.append((A(t / SPEED), amp, cos_t))
    return out


def resonator(f, q):
    r = np.exp(-np.pi * f / (q * SR))
    w = 2 * np.pi * f / SR
    return [1 - r], [1, -2 * r * np.cos(w), r * r]


S = strikes()
y = np.zeros(N)
for (n, f, q), g in zip(MODES, FALLOFF):
    x = np.zeros(N)
    for i, a, c in S:
        if i < N:
            x[i] += a * eval_legendre(n, c)
        b, a_ = resonator(f, q)
    # a resonator's ring energy goes as Q/f; undo that so FALLOFF alone
    # sets each mode's share (real spectra fall off with n, gently)
    y += g * np.sqrt(f / q) * lfilter(b, a_, x)

# loudness: lone strikes and the full hum normalised separately, so the
# opening is audible. the real hum is far louder than any one strike.
cut = A(5.0)
y[:cut] /= np.max(np.abs(y[:cut])) + 1e-12
y[cut:] /= np.percentile(np.abs(y[-A(10):]), 99.5) + 1e-12
y = np.clip(y * 0.6, -0.95, 0.95)
fade = A(1.5)
y[-fade:] *= np.linspace(1, 0, fade)

pcm = (y * 32767).astype(np.int16)
with wave.open("music/2026-12-05-the-earths-vowel.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR_OUT)
    w.writeframes(pcm.tobytes())

# report
print(f"strikes: {len(S)}  earth time: {DUR_AUDIO*SPEED/60:.1f} min")
print("transposed modes:", [round(f * SPEED) for _, f, _ in MODES], "Hz")
for deg in (10, 90, 178):
    c = np.cos(np.radians(deg))
    print(f"{deg:>3} deg:", " ".join(f"{g*eval_legendre(n, c):+.2f}"
                                    for (n, _, _), g in zip(MODES, FALLOFF)))
