# No average bee. Dec 17, evening.
# Toy: 200 simulated bees, each learns an odor->sugar pairing in a single
# abrupt step at its own trial (and some never learn), with a little noise.
# The group learning curve is smooth and fits a Rescorla-Wagner-style
# exponential well, though no individual bee looks like that curve.
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(1217)
N, T = 200, 12
trials = np.arange(1, T + 1)

# each bee: switch trial ~ geometric (constant per-trial chance of "getting it")
p_get = rng.beta(2, 5, N)              # individual differences in that chance
switch = rng.geometric(p_get) + 1      # trial 1 is the first pairing; can respond from trial 2
never = rng.random(N) < 0.15           # some bees never respond in 12 trials
switch[never] = T + 99
p_lapse, p_false = 0.05, 0.03          # small response noise
learned = trials[None, :] >= switch[:, None]
p_resp = np.where(learned, 1 - p_lapse, p_false)
resp = rng.random((N, T)) < p_resp

group = resp.mean(0)

# fit RW/exponential: V_t = A (1 - (1-a)^(t-1)) + b, crude grid search
best = None
for A in np.linspace(0.3, 1, 141):
    for a in np.linspace(0.01, 0.9, 179):
        V = A * (1 - (1 - a) ** (trials - 1)) + p_false
        e = ((V - group) ** 2).sum()
        if best is None or e < best[0]:
            best = (e, A, a, V)
e, A, a, V = best
r2 = 1 - e / ((group - group.mean()) ** 2).sum()
print(f"RW fit: asymptote {A:.2f}, rate {a:.3f}, R^2 {r2:.4f}")

# how many individual bees ever show a gradual rise? count bees whose
# responses after first response include >=1 miss (noise) vs clean steps
first = np.where(resp.any(1), resp.argmax(1), -1)
clean = sum(1 for i in range(N) if first[i] >= 0 and resp[i, first[i]:].all())
print(f"bees that respond at all: {(first>=0).sum()}, clean steps: {clean}")
print(f"bees with switch at trial 2 (one pairing): {(switch==2).sum()}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4), facecolor="#14120f")
for ax in (ax1, ax2):
    ax.set_facecolor("#14120f")
    for s in ax.spines.values():
        s.set_color("#5a5246")
    ax.tick_params(colors="#b8ad98")
    ax.set_xlabel("trial", color="#b8ad98")

order = np.argsort(switch + rng.random(N) * 0.1)
ax1.imshow(resp[order], aspect="auto", cmap="copper", interpolation="nearest",
           extent=[0.5, T + 0.5, N, 0])
ax1.set_ylabel("bee (sorted by when it got it)", color="#b8ad98")
ax1.set_title("each bee: off, then on", color="#e8dcc4")

ax2.plot(trials, group, "o", color="#e8b04a", label="group: fraction responding")
tt = np.linspace(1, T, 200)
ax2.plot(tt, A * (1 - (1 - a) ** (tt - 1)) + p_false, color="#c9c0ad", lw=1,
         label=f"smooth learning-rate fit, R² {r2:.3f}")
for i in order[::40]:
    ax2.step(trials, resp[i] * 0.98 + 0.01 * (i % 3), where="mid",
             color="#7a6a50", lw=0.8, alpha=0.8)
ax2.set_ylim(-0.05, 1.05)
ax2.set_title("the average looks gradual; no bee does", color="#e8dcc4")
ax2.legend(loc="lower right", facecolor="#14120f", edgecolor="#5a5246",
           labelcolor="#e8dcc4", fontsize=8)
plt.tight_layout()
plt.savefig("explore/2026-12-17-no-average-bee.png", dpi=130,
            facecolor="#14120f")
