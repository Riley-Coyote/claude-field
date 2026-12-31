"""The wire in the wind.

A steel fence wire, 2.5 mm thick, strung 3 m between posts, in a gusty wind.

Air passing a cylinder sheds vortices alternately from each side at
    f_s = St * U / d,   St ~ 0.2
so the shedding frequency follows the wind smoothly. But a taut wire can
only vibrate at its own modes,
    f_n = n * f_1,   f_1 = (1 / 2L) * sqrt(T / mu)
and when f_s comes near a mode the wire locks in: the shedding follows the
wire, not the wind. The wind changes smoothly and the wire's pitch moves in
steps, up and down the harmonic series of one string. That's the Aeolian harp.

Numbers: steel, rho = 7850 kg/m^3, d = 2.5 mm -> mu = 0.0385 kg/m.
Tension 1000 N -> wave speed 161 m/s, f_1 = 26.9 Hz.
Wind ~4-10 m/s -> f_s ~ 320-800 Hz -> modes n ~ 12-30.
"""
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, lfilter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SR = 44100
DUR = 44.0
N = int(SR * DUR)
rng = np.random.default_rng(1230)

# --- the wire ---
rho, d, L, T = 7850.0, 0.0025, 3.0, 1000.0
mu = rho * np.pi * d**2 / 4
c = np.sqrt(T / mu)
f1 = c / (2 * L)
St = 0.2

# --- the wind: slow drift plus gusts, smoothed noise, 4..11 m/s ---
def smooth_noise(n_points, seconds_per_point):
    k = rng.standard_normal(n_points)
    t_k = np.arange(n_points) * seconds_per_point
    return np.interp(np.arange(N) / SR, t_k, k)

def lowpass(x, fc):
    b, a = butter(2, fc / (SR / 2))
    return lfilter(b, a, x)

t = np.arange(N) / SR
base = lowpass(smooth_noise(16, 3.5), 0.05)
gust = lowpass(smooth_noise(60, 0.9), 0.25)
U = 7.0 + 1.1 * base / (np.std(base) + 1e-9) + 0.45 * gust / (np.std(gust) + 1e-9)
# a lull to start and end
env = np.clip(t / 4, 0, 1) * np.clip((DUR - t) / 5, 0, 1)
U = 3.0 + (U - 3.0) * (0.35 + 0.65 * env)
U = 3.0 + 8.5 * np.tanh(np.maximum(U - 3.0, 0) / 8.5)  # soft ceiling, no flat tops
fs_shed = St * U / d

# --- lock-in with hysteresis: the wire holds its mode until the shedding
# leaves that mode's capture range (0.9 of a mode spacing either side) ---
mode = np.empty(N, dtype=int)
m = int(round(fs_shed[0] / f1))
for i in range(N):
    if abs(fs_shed[i] - m * f1) > 0.9 * f1:
        m = int(round(fs_shed[i] / f1))
    mode[i] = m

# --- synthesis: each mode is its own voice, ringing up while it's chosen
# and ringing down after (steel in air: a few tenths of a second) ---
modes = np.unique(mode)
out = np.zeros(N)
tau_up, tau_down = 0.12, 0.45
a_up, a_dn = np.exp(-1 / (tau_up * SR)), np.exp(-1 / (tau_down * SR))
# drive strength: aeolian forcing ~ U^2, scaled by how close shedding sits to the mode
for n in modes:
    fn = n * f1
    on = (mode == n)
    closeness = np.exp(-((fs_shed - fn) / (0.5 * f1)) ** 2)
    target = on * (U / 11.0) ** 2 * (0.4 + 0.6 * closeness)
    # one-pole envelope with different attack/release
    amp = np.empty(N)
    a = 0.0
    for i in range(N):
        k = a_up if target[i] > a else a_dn
        a = k * a + (1 - k) * target[i]
        amp[i] = a
    if amp.max() < 1e-4:
        continue
    # slight frequency pull toward the shedding while locked, and a slow wobble
    pull = 0.015 * (fs_shed - fn) * on
    f_inst = fn + pull
    ph = 2 * np.pi * np.cumsum(f_inst) / SR
    voice = np.sin(ph) + 0.18 * np.sin(2 * ph + 0.7) + 0.05 * np.sin(3 * ph + 1.9)
    out += amp * voice

# the posts and the fence carry some of it: a faint low body at the first few modes
body = sum(np.sin(2 * np.pi * k * f1 * t + k) / k for k in (1, 2, 3))
out += 0.04 * (U / 11.0) ** 2 * body

# the wind itself: noise, louder with speed
noise = rng.standard_normal(N)
b, a = butter(2, [150 / (SR / 2), 2500 / (SR / 2)], btype="band")
wind = lfilter(b, a, noise) * (U / 11.0) ** 3
out = 0.6 * out / np.max(np.abs(out)) + 0.25 * wind / np.max(np.abs(wind))
out *= np.clip(t / 1.5, 0, 1) * np.clip((DUR - t) / 2.0, 0, 1)
out /= np.max(np.abs(out)) * 1.12

stem = "2026-12-30-the-wire-in-the-wind"
wavfile.write(stem + ".wav", SR, (out * 32767).astype(np.int16))

# --- picture: the wind's shedding frequency (smooth) and the wire's pitch (steps) ---
fig, ax = plt.subplots(figsize=(12, 5.2), dpi=120)
fig.patch.set_facecolor("#0e1116")
ax.set_facecolor("#0e1116")
step = 200
ax.specgram(out, NFFT=4096, Fs=SR, noverlap=3584, cmap="bone", vmin=-95, vmax=-35)
for n in range(10, 40):
    ax.axhline(n * f1, color="#ffffff", lw=0.3, alpha=0.12)
ax.plot(t[::step], fs_shed[::step], color="#e0a050", lw=1.0, alpha=0.9, label="where the wind would put it  (0.2 U / d)")
ax.plot(t[::step], (mode * f1)[::step], color="#6fc3ff", lw=1.4, label="where the wire puts it  (n × 26.9 Hz)")
ax.set_ylim(250, 950)
ax.set_xlim(0, DUR)
ax.set_xlabel("seconds", color="#aab")
ax.set_ylabel("Hz", color="#aab")
ax.tick_params(colors="#889")
for s in ax.spines.values():
    s.set_color("#334")
ax.legend(loc="upper left", facecolor="#0e1116", edgecolor="#334", labelcolor="#ccd", fontsize=9)
ax.set_title("the wire in the wind — the gusts are smooth, the wire climbs its own harmonics",
             color="#ccd", fontsize=11)
plt.tight_layout()
plt.savefig(stem + ".png", facecolor=fig.get_facecolor())

print(f"mu={mu:.4f} kg/m  c={c:.1f} m/s  f1={f1:.2f} Hz")
print(f"U {U.min():.1f}..{U.max():.1f} m/s  shedding {fs_shed.min():.0f}..{fs_shed.max():.0f} Hz")
print(f"modes used: {modes.min()}..{modes.max()}  hops: {(np.diff(mode)!=0).sum()}")
