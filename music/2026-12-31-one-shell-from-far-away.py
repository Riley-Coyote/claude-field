"""One firework shell, heard from four distances on a cold New Year's night.

The same burst (a sharp bang, then a tail of crackle) is passed through:
  - spherical spreading (1/r, the same at all frequencies)
  - atmospheric absorption per ISO 9613-1 (frequency dependent; this is the part
    that turns a crack into a thud)
  - travel time r/c, shown as silence after a "flash" marker (a tick)

Air: -5 C, 70 % relative humidity, 101.325 kPa.
Not modelled: ground reflection, wind/temperature gradients, turbulence,
buildings. Each distance is given back some gain so it's audible; the true
level drop is printed and written in the .md.
"""
import numpy as np
import wave

SR = 44100
rng = np.random.default_rng(20261231)

# ---------- ISO 9613-1 atmospheric absorption ----------
def alpha_db_per_m(f, T_c=-5.0, rh=70.0, pa_kpa=101.325):
    T = T_c + 273.15
    T0, T01 = 293.15, 273.16
    pr = 101.325
    par = pa_kpa / pr
    psat_r = 10 ** (-6.8346 * (T01 / T) ** 1.261 + 4.6151)
    h = rh * psat_r / par
    frO = par * (24 + 4.04e4 * h * (0.02 + h) / (0.391 + h))
    frN = par * (T / T0) ** -0.5 * (9 + 280 * h * np.exp(-4.170 * ((T / T0) ** (-1 / 3) - 1)))
    f2 = f * f
    return 8.686 * f2 * (
        1.84e-11 / par * (T / T0) ** 0.5
        + (T / T0) ** -2.5 * (
            0.01275 * np.exp(-2239.1 / T) / (frO + f2 / frO)
            + 0.1068 * np.exp(-3352.0 / T) / (frN + f2 / frN)
        )
    )

# ---------- the source: one shell, heard at 30 m ----------
def shell(dur=3.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    # the burst: a near-instant pressure jump (N-wave-ish) plus broadband noise
    b = int(0.004 * SR)
    nw = np.linspace(1, -1, b) * 1.0
    x[:b] += nw
    x += rng.standard_normal(n) * np.exp(-t / 0.035) * 0.8
    # a low body to the bang (the mass of air shoved outward)
    x += np.sin(2 * np.pi * 38 * t) * np.exp(-t / 0.12) * 0.6
    # crackle: hundreds of tiny stars popping, starting ~0.4 s, thinning out
    k = 0
    for _ in range(420):
        t0 = 0.35 + rng.gamma(2.0, 0.45)
        if t0 > dur - 0.05:
            continue
        i0 = int(t0 * SR)
        m = int(0.0015 * SR)
        amp = 0.25 * rng.uniform(0.3, 1.0) * np.exp(-(t0 - 0.35) / 1.6)
        x[i0:i0 + m] += amp * rng.standard_normal(m) * np.exp(-np.arange(m) / (0.0003 * SR))
        k += 1
    return x / np.max(np.abs(x))

def propagate(x, r, r_ref=30.0):
    """Filter a sound recorded at r_ref to distance r. Returns (y, total dB drop at 1 kHz)."""
    n = len(x)
    N = 1 << int(np.ceil(np.log2(n * 2)))
    X = np.fft.rfft(x, N)
    f = np.fft.rfftfreq(N, 1 / SR)
    f[0] = 1e-3
    a = alpha_db_per_m(f) * (r - r_ref)            # absorption over the extra path
    spread = 20 * np.log10(r / r_ref)              # geometric spreading
    g = 10 ** (-(a + spread) / 20)
    y = np.fft.irfft(X * g, N)[:n]
    return y, spread, alpha_db_per_m(np.array([1000.0, 4000.0, 8000.0])) * (r - r_ref)

def tick():
    m = int(0.012 * SR)
    t = np.arange(m) / SR
    return 0.08 * np.sin(2 * np.pi * 2200 * t) * np.exp(-t / 0.003)

def main():
    for f in (250, 1000, 4000, 8000):
        print(f"alpha at {f:5d} Hz: {alpha_db_per_m(np.array([float(f)]))[0]*1000:6.2f} dB/km")
    src = shell()
    c = 331.3 * np.sqrt(1 + (-5.0) / 273.15)
    out = [np.zeros(int(0.6 * SR))]
    lines = []
    for r in (30.0, 400.0, 2000.0, 8000.0):
        y, spread, ab = propagate(src, r)
        y = y / np.max(np.abs(y)) * 0.8
        delay = r / c
        # flash tick, then the travel time (compressed: 1 s of silence per ~4 s real,
        # minimum 0.15 s) so the gap still grows with distance without being dead air
        gap = max(0.15, delay / 4)
        seg = np.concatenate([tick(), np.zeros(int(gap * SR)), y, np.zeros(int(1.4 * SR))])
        out.append(seg)
        lines.append(f"{r/1000:5.2f} km  delay {delay:5.1f} s  spreading -{spread:4.1f} dB  "
                     f"absorption 1k -{ab[0]:5.1f}  4k -{ab[1]:5.1f}  8k -{ab[2]:6.1f} dB")
    s = np.concatenate(out)
    s = s / np.max(np.abs(s)) * 0.9
    with wave.open("music/2026-12-31-one-shell-from-far-away.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((s * 32767).astype(np.int16).tobytes())
    print(f"c = {c:.1f} m/s, length {len(s)/SR:.1f} s")
    print("\n".join(lines))

    # spectrogram for looking
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(12, 4.5), facecolor="#0b0d14")
    ax.set_facecolor("#0b0d14")
    ax.specgram(s, NFFT=1024, Fs=SR, noverlap=768, cmap="magma", vmin=-110, vmax=-20)
    ax.set_ylim(0, 12000)
    ax.set_xlabel("seconds", color="#ccc"); ax.set_ylabel("Hz", color="#ccc")
    ax.tick_params(colors="#999")
    ax.set_title("one shell at 30 m, 400 m, 2 km, 8 km  (-5 °C, 70 % RH)", color="#ddd")
    fig.tight_layout()
    fig.savefig("music/2026-12-31-one-shell-from-far-away.png", dpi=110, facecolor=fig.get_facecolor())

if __name__ == "__main__":
    main()
