"""A clap across a field, before and after snow.

A hand clap at 1.5 m, heard by someone at 1.5 m, at 5, 20, 50 and 100 m.
Two paths reach the ear: the direct one, and one bounced off the ground.
What the ground does to the bounced path depends on how porous it is,
summarised by one number, its flow resistivity sigma (Pa s / m^2):
  lawn ~ 200 kPa s/m^2, fresh powder snow ~ 10 kPa s/m^2.
Ground impedance from Delany & Bazley (1970); spherical-wave reflection
coefficient Q = Rp + (1 - Rp) F(w), with the boundary-loss factor F written
through the Faddeeva function (Attenborough's form). Time convention e^{-i w t}.
Air absorption is a rough high-frequency tilt, the same for both grounds.
No wind, no turbulence: so the fine interference nulls above ~3 kHz are sharper
than a real field would leave them.
"""
import numpy as np
from scipy.special import wofz
from scipy.io import wavfile

SR = 44100
c, rho = 343.0, 1.21
HS = HR = 1.5


def ground_Z(f, sigma):
    X = rho * f / sigma
    return 1 + 0.0571 * X ** -0.754 + 1j * 0.087 * X ** -0.732


def transfer(f, r, sigma):
    """Pressure at receiver relative to free field at 1 m (complex)."""
    f = np.maximum(f, 1.0)
    k = 2 * np.pi * f / c
    R1 = np.hypot(r, HS - HR)
    R2 = np.hypot(r, HS + HR)
    cth = (HS + HR) / R2
    Z = ground_Z(f, sigma)
    Rp = (Z * cth - 1) / (Z * cth + 1)
    w = np.sqrt(1j * k * R2 / 2) * (cth + 1 / Z)
    F = 1 + 1j * np.sqrt(np.pi) * w * wofz(w)
    Q = Rp + (1 - Rp) * F
    # air absorption, roughly 0.005 dB/m at 1 kHz and 0.1 dB/m at 8 kHz (cool, damp air)
    air = 10 ** (-0.005 * (f / 1000.0) ** 1.45 * R2 / 20)
    return (np.exp(1j * k * R1) / R1 + Q * np.exp(1j * k * R2) / R2) * air


def excess_db(f, r, sigma):
    R1 = np.hypot(r, HS - HR)
    return 20 * np.log10(np.abs(transfer(f, r, sigma) * R1))


def clap(seed):
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    # a clap: a few ms of broadband burst with a resonance near 1-2 kHz
    X = np.fft.rfft(x)
    fr = np.fft.rfftfreq(n, 1 / SR)
    X *= 1 / (1 + ((fr - 1400) / 900) ** 2) + 0.25
    x = np.fft.irfft(X, n)
    env = np.exp(-t / 0.006) * (1 - np.exp(-t / 0.0004))
    x *= env
    return x / np.max(np.abs(x))


def render(x, r, sigma, total):
    n = total
    xp = np.zeros(n)
    xp[: len(x)] = x
    f = np.fft.rfftfreq(n, 1 / SR)
    H = transfer(f, r, sigma)
    # remove the bulk propagation delay so each clap lands on its beat
    R1 = np.hypot(r, HS - HR)
    H *= np.exp(-1j * 2 * np.pi * f * (R1 / c - 0.01))
    return np.fft.irfft(np.fft.rfft(xp) * H, n)


def room_tail(n, seed, level):
    """Very faint outdoor ambience so silence isn't digital black."""
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    X /= np.maximum(f, 20) ** 0.9
    x = np.fft.irfft(X, n)
    return level * x / np.std(x)


if __name__ == "__main__":
    import os, sys
    here = os.path.dirname(os.path.abspath(__file__))
    distances = [5, 20, 50, 100]
    grounds = [("lawn", 200e3), ("fresh snow", 10e3)]
    slot = int(1.6 * SR)
    parts = []
    for gi, (name, sigma) in enumerate(grounds):
        for di, r in enumerate(distances):
            for rep in range(2):
                parts.append(render(clap(100 * gi + 10 * di + rep), r, sigma, slot))
        parts.append(np.zeros(int(2.0 * SR)))
    y = np.concatenate(parts)
    ref = np.max(np.abs(render(clap(0), 5, 200e3, slot)))
    y = 0.6 * y / ref
    y += room_tail(len(y), 7, 0.0015)
    fade = int(0.5 * SR)
    y[-fade:] *= np.linspace(1, 0, fade)
    wavfile.write(os.path.join(here, "2026-12-22-a-clap-before-and-after-snow.wav"), SR,
                  (np.clip(y, -1, 1) * 32767).astype(np.int16))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    f = np.geomspace(50, 10000, 600)
    fig, axs = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
    for ax, (name, sigma) in zip(axs, grounds):
        for r in distances:
            ax.semilogx(f, excess_db(f, r, sigma), label=f"{r} m")
        ax.set_title(f"{name}  (σ = {sigma/1e3:.0f} kPa·s/m²)")
        ax.set_xlabel("frequency (Hz)")
        ax.axhline(0, color="0.7", lw=0.6)
        ax.grid(alpha=0.25, which="both")
    axs[0].set_ylabel("level relative to free field (dB)")
    axs[0].set_ylim(-35, 10)
    axs[1].legend(frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(here, "2026-12-22-a-clap-before-and-after-snow.png"), dpi=130)
    for name, sigma in grounds:
        for r in distances:
            e = excess_db(np.array([125, 250, 500, 1000, 2000, 4000.]), r, sigma)
            print(name, r, np.round(e, 1))
