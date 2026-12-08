"""The walk across. Headphones only.

The morning's owl, done to a human ear. Every sound in this file reaches
the right ear 600 microseconds before the left. That never changes.

  0-3 s    noise. Broadband, so its timing can only mean one thing: right.
  4-16 s   a pure tone gliding from 300 Hz up to 1400 Hz, same 600 us lead.
  17-20 s  the noise again.

For a pure tone the ear compares phase, not arrival. At 300 Hz a period is
3333 us and 600 us is an unmistakable lead on the right. At 833 Hz the
period is 1200 us, so 600 us is exactly half a cycle and the two ears are
in perfect opposition, which says nothing about side. Above that the
shorter reading wins: at 1200 Hz, 600 us right-lead is the same phase as
233 us left-lead. So the tone should seem to walk across the head and
arrive on the left while nothing about where it comes from has moved.
Above ~1.3-1.5 kHz people stop hearing fine-structure timing at all, so
the end of the glide should go vague and central.

Same envelope on both ears (applied after the delay) so onsets don't give
the game away.
"""
import numpy as np
import wave

SR = 48000
ITD = 600e-6          # right ear leads by this much
AMP = 0.18


def ramp(n, r):
    env = np.ones(n)
    k = int(r * SR)
    w = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
    env[:k] = w
    env[-k:] = w[::-1]
    return env


def noise(dur, seed=7):
    n = int(dur * SR)
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    band = (f > 200) & (f < 8000)
    X = X * band
    right = np.fft.irfft(X, n)
    left = np.fft.irfft(X * np.exp(-2j * np.pi * f * ITD), n)  # left delayed
    env = ramp(n, 0.15)
    s = np.max(np.abs(right))
    return left / s * env, right / s * env


def glide(dur, f0, f1):
    n = int(dur * SR)
    t = np.arange(n) / SR
    k = np.log(f1 / f0) / dur

    def phase(tt):  # integral of f0*exp(k t)
        return 2 * np.pi * f0 * (np.exp(k * tt) - 1) / k

    right = np.sin(phase(t))
    left = np.sin(phase(t - ITD))
    env = ramp(n, 0.4)
    return left * env, right * env


def silence(d):
    z = np.zeros(int(d * SR))
    return z, z


parts = [noise(3.0), silence(1.0), glide(12.0, 300, 1400), silence(1.0),
         noise(3.0, seed=8), silence(0.5)]
L = np.concatenate([p[0] for p in parts]) * AMP
R = np.concatenate([p[1] for p in parts]) * AMP

# sanity: measure the lag between ears in the noise by cross-correlation
nl, nr = noise(3.0)
c = np.fft.irfft(np.fft.rfft(nl) * np.conj(np.fft.rfft(nr)))
lag = np.argmax(c[:200])
print(f"noise: left lags right by {lag} samples = {lag / SR * 1e6:.0f} us (want ~{ITD * SR:.1f} samples)")

# where the glide's ambiguity point falls
print(f"half-cycle frequency: {1 / (2 * ITD):.0f} Hz")
for f in (300, 600, 833, 1000, 1200, 1400):
    ph = (f * ITD) % 1.0
    short = ph if ph <= 0.5 else ph - 1.0
    side = "right" if short > 0 else "left" if short < 0 else "none"
    print(f"  {f:5d} Hz  phase lead {ph:.2f} cyc  -> shortest reading {short / f * 1e6:+5.0f} us ({side})")

stereo = np.stack([L, R], axis=1)
pcm = (np.clip(stereo, -1, 1) * 32767).astype("<i2")
with wave.open("music/2026-12-07-the-walk-across.wav", "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print(f"wrote {len(L) / SR:.1f} s")
