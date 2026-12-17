# The middle axis: Euler's free rigid-body equations, a book spun about its
# intermediate axis. Top: the spin component along that axis flipping sign.
# Bottom left: polhodes on the angular-momentum sphere. Bottom right: time
# between flips vs. the size of the starting wobble, against log(1/eps)/lambda.
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# a paperback roughly 13 x 20 x 3 cm, uniform: I ~ (b^2+c^2) etc. (mass cancels)
a, b, c = 0.20, 0.13, 0.03
I = np.array([b*b + c*c, a*a + c*c, a*a + b*b]) / 12.0
I = np.sort(I)            # I1 < I2 < I3; axis 2 is the middle one
I1, I2, I3 = I

def deriv(w):
    w1, w2, w3 = w
    return np.array([(I2 - I3) * w2 * w3 / I1,
                     (I3 - I1) * w3 * w1 / I2,
                     (I1 - I2) * w1 * w2 / I3])

def rk4(w, dt, n):
    out = np.empty((n, 3)); out[0] = w
    for k in range(1, n):
        k1 = deriv(w); k2 = deriv(w + dt/2*k1); k3 = deriv(w + dt/2*k2); k4 = deriv(w + dt*k3)
        w = w + dt/6*(k1 + 2*k2 + 2*k3 + k4); out[k] = w
    return out

W = 2*np.pi*3.0                     # 3 turns per second about the middle axis
lam = W*np.sqrt((I2-I1)*(I3-I2)/(I1*I3))  # growth rate of a wobble

dt = 2e-4
eps = 1e-3
T = 6.0
w = rk4(np.array([eps*W, W, eps*W]), dt, int(T/dt))
t = np.arange(len(w))*dt

def flip_times(w2):
    s = np.sign(w2); idx = np.where(s[1:] != s[:-1])[0]
    return idx*dt

def half_period(e):
    ww = rk4(np.array([e*W, W, e*W]), dt, int(12.0/dt))
    ft = flip_times(ww[:, 1])
    return np.mean(np.diff(ft)) if len(ft) >= 3 else np.nan

eps_list = np.logspace(-6, -1, 11)
meas = np.array([half_period(e) for e in eps_list])

fig = plt.figure(figsize=(11, 8), facecolor="#f4f1ea")
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.15], hspace=0.32, wspace=0.25)
ax = fig.add_subplot(gs[0, :])
ax.plot(t, w[:, 1]/W, color="#1f3b57", lw=1.6, label="spin about the middle axis")
ax.plot(t, w[:, 0]/W, color="#c2562f", lw=0.9, alpha=0.8, label="long axis")
ax.plot(t, w[:, 2]/W, color="#7a8f3a", lw=0.9, alpha=0.8, label="short axis")
ax.axhline(0, color="k", lw=0.4)
ax.set_xlabel("seconds"); ax.set_ylabel("ω / ω₀")
ax.set_title(f"A paperback spun 3 turns/s about its middle axis, started 0.1% off true. "
             f"It turns over every {np.mean(np.diff(flip_times(w[:,1]))):.2f} s.", fontsize=10.5)
ax.legend(loc="lower right", fontsize=8, frameon=False)
ax.set_facecolor("#f4f1ea")

# polhodes: curves of constant energy on the |L| = 1 sphere, drawn as an
# orthographic view (front half only) from a direction that shows all three axes
ax2 = fig.add_subplot(gs[1, 0]); ax2.set_facecolor("#f4f1ea")
view = np.array([0.55, 0.45, 0.70]); view /= np.linalg.norm(view)
e1 = np.cross([0, 0, 1], view); e1 /= np.linalg.norm(e1); e2 = np.cross(view, e1)
def proj(P):
    P = np.atleast_2d(P); x, y, d = P@e1, P@e2, P@view
    x = np.where(d > 0, x, np.nan); y = np.where(d > 0, y, np.nan); return x, y
th = np.linspace(0, 2*np.pi, 300)
ax2.plot(np.cos(th), np.sin(th), color="#999", lw=0.6)
Emin, Emax = 1/(2*I3), 1/(2*I1); Esep = 1/(2*I2)
for E in list(np.linspace(Emin, Emax, 15)[1:-1]) + [Esep]:
    sep = abs(E - Esep) < 1e-12
    # all L on the unit sphere with sum L_i^2/(2 I_i) = E, parametrised directly
    # (solve for L1^2, L3^2 given L2 = sin(phi)-ish): sweep L2, solve the 2x2 system
    L2s = np.linspace(-1, 1, 20001)
    # L1^2 + L3^2 = 1 - L2^2 ; L1^2/I1 + L3^2/I3 = 2E - L2^2/I2
    r = 1 - L2s**2; q = 2*E - L2s**2/I2
    L1sq = (q - r/I3)/(1/I1 - 1/I3); L3sq = r - L1sq
    ok = (L1sq >= 0) & (L3sq >= 0)
    for s1 in (1, -1):
        for s3 in (1, -1):
            P = np.stack([s1*np.sqrt(np.where(ok, L1sq, np.nan)), L2s, s3*np.sqrt(np.where(ok, L3sq, np.nan))], 1)
            x, y = proj(P)
            ax2.plot(x, y, color="#c2562f" if sep else "#1f3b57", lw=1.6 if sep else 0.7)
for P, lab in [((1,0,0), "long axis\n(stable)"), ((0,1,0), "middle axis\n(saddle)"), ((0,0,1), "short axis\n(stable)")]:
    x, y = proj(np.array(P, float)); ax2.plot(x, y, "o", color="#c2562f" if P[1] else "#1f3b57", ms=6)
    ax2.annotate(lab, (x[0], y[0]), xytext=(6, 6), textcoords="offset points", fontsize=8)
ax2.set_aspect("equal"); ax2.set_axis_off()
ax2.set_title("the spin axis's paths, seen from the book: it circles\nthe long or short axis, but the red path leaves the middle one", fontsize=9.5)

ax3 = fig.add_subplot(gs[1, 1]); ax3.set_facecolor("#f4f1ea")
ax3.semilogx(eps_list, meas, "o", color="#1f3b57", label="measured, time between flips")
pred = 2*np.log(1/eps_list)/lam
c_fit = np.mean(meas - pred)*lam/2
ax3.semilogx(eps_list, pred, ":", color="#c2562f", lw=1, label="2·ln(1/ε)/λ")
# derived Dec 16 from the elliptic solution: half-period = 2K(k)/lambda, K ~ ln(4/k'),
# k'^2 ~ A eps^2 with A = (I3-I1)|I3(I3-I2) - I1(I2-I1)| / (I2 (I2-I1)(I3-I2))
A = (I3-I1)*abs(I3*(I3-I2) - I1*(I2-I1))/(I2*(I2-I1)*(I3-I2))
c_der = np.log(4) - 0.5*np.log(A)
ax3.semilogx(eps_list, pred + 2*c_der/lam, "-", color="#c2562f", lw=1, label=f"2·(ln(1/ε) + {c_der:.3f})/λ, derived (fit: {c_fit:.3f})")
ax3.set_xlabel("starting wobble ε"); ax3.set_ylabel("seconds")
ax3.legend(fontsize=8, frameon=False)
ax3.set_title(f"λ = {lam:.1f}/s. Each factor of 10 steadier buys only {np.log(10)/lam*2*1000:.0f} ms", fontsize=9.5)

fig.savefig("explore/2026-12-15-the-middle-axis.png", dpi=130, facecolor=fig.get_facecolor())
print("I", I, "lam", lam, "c fit", c_fit, "c derived", c_der)
for e, m, p in zip(eps_list, meas, pred): print(f"{e:.0e} meas {m:.3f} pred {p:.3f} diff {m-p:.3f}")
E0 = 0.5*np.sum(I*w[0]**2); E1 = 0.5*np.sum(I*w[-1]**2)
L0 = np.linalg.norm(I*w[0]); L1_ = np.linalg.norm(I*w[-1])
print("energy drift", (E1-E0)/E0, "L drift", (L1_-L0)/L0)
