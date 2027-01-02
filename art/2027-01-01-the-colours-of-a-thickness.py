"""The colours of a thickness: a soap film, computed.

A film of soapy water (n = 1.33) in air, lit by daylight, seen in reflection
at normal incidence. Each wavelength reflects off the front and back faces;
the two reflections interfere, with a phase set only by the film's thickness.
Sum over the spectrum, weight by the eye's colour-matching functions, and a
thickness becomes a colour. Nothing here is painted.

Approximations, said plainly:
 - CIE 1931 colour matching functions: Wyman, Sloan & Shirley (2013) Gaussian fit.
 - Daylight: a 6504 K blackbody standing in for D65.
 - Exposure: the film reflects at most ~7.7%, so the image is brightened to
   the way a film looks against a dark background.
 - The drainage profile h ~ sqrt(depth) is the shape of gravity drainage;
   the thicknesses in each panel are chosen, not timed.
"""
import numpy as np, os
os.environ.setdefault("MPLCONFIGDIR", os.environ.get("TMPDIR", "/tmp"))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

lam = np.arange(380.0, 781.0, 2.0)  # nm

def g(l, mu, s1, s2):
    s = np.where(l < mu, s1, s2)
    return np.exp(-0.5 * ((l - mu) / s) ** 2)

xb = 1.056*g(lam,599.8,37.9,31.0) + 0.362*g(lam,442.0,16.0,26.7) - 0.065*g(lam,501.1,20.4,26.2)
yb = 0.821*g(lam,568.8,46.9,40.5) + 0.286*g(lam,530.9,16.3,31.1)
zb = 1.217*g(lam,437.0,11.8,36.0) + 0.681*g(lam,459.0,26.0,13.8)

def planck(l_nm, T):
    l = l_nm * 1e-9
    return 1.0 / (l**5 * (np.exp(1.4388e-2 / (l * T)) - 1.0))
S = planck(lam, 6504.0); S /= S.max()

M = np.array([[ 3.2406,-1.5372,-0.4986],
              [-0.9689, 1.8758, 0.0415],
              [ 0.0557,-0.2040, 1.0570]])

def xyz(spec):  # spec shape (..., L)
    w = spec * S
    return np.stack([w @ xb, w @ yb, w @ zb], -1)

white_rgb = xyz(np.ones_like(lam)) @ M.T

n = 1.33
r = (1 - n) / (1 + n)
RMAX = 4*r*r / (1 + r*r)**2

def reflectance(d_nm):
    d = np.asarray(d_nm)[..., None]
    delta = 4 * np.pi * n * d / lam
    c = np.cos(delta)
    return 2*r*r*(1 - c) / (1 + r**4 - 2*r*r*c)

def colour(d_nm, exposure=1.0 / RMAX * 0.55):
    rgb = xyz(reflectance(d_nm)) @ M.T
    rgb = rgb / white_rgb * exposure          # white-balance to the light itself
    rgb = np.clip(rgb, 0, None)
    # soft shoulder so saturated colours don't clip hard
    rgb = rgb / (1 + 0.25 * rgb)
    rgb = np.clip(rgb / (1 / 1.25), 0, 1)
    a = 0.055
    return np.where(rgb <= 0.0031308, 12.92*rgb, (1+a)*rgb**(1/2.4) - a)

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    fig = plt.figure(figsize=(12, 9), facecolor="#0b0b0d")

    # the ladder: thickness 0 .. 1600 nm
    ax = fig.add_axes([0.06, 0.08, 0.88, 0.11])
    d = np.linspace(0, 1600, 1600)
    strip = colour(d)[None, :, :].repeat(60, 0)
    ax.imshow(strip, extent=[0, 1600, 0, 1], aspect="auto")
    ax.set_yticks([])
    ax.set_xticks(range(0, 1601, 200))
    ax.tick_params(colors="#b8b8b8", labelsize=9)
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_xlabel("film thickness, nanometres  (one wavelength of green light is ~550 nm; this film is 1.33× slower inside)",
                  color="#b8b8b8", fontsize=9)

    # four films draining: top thins first, h ~ sqrt(depth)
    H, W = 420, 260
    z = np.linspace(0, 1, H)[:, None]
    x = np.linspace(-1, 1, W)[None, :]
    bottoms = [1400, 800, 450, 250]
    tops    = [350, 120, 60, 30]
    # black film doesn't thin smoothly: it appears at the top as a sharp-edged
    # patch ~10 nm thick and grows downward. fraction of height it covers:
    black = [0.0, 0.0, 0.06, 0.22]
    labels = ["just lifted", "thinning", "black film appears", "black film spreading"]
    for i, (hb, ht) in enumerate(zip(bottoms, tops)):
        f = black[i]
        zz = np.clip((z - f) / (1 - f), 0, 1)
        prof = ht + (hb - ht) * np.sqrt(zz)
        prof = np.where(z < f, 10.0, prof)
        # edges of the frame hold a little more water (Plateau border), a thin rim
        rim = 1 + 0.6 * np.exp(-((1 - np.abs(x)) / 0.04))
        h = prof * rim * np.ones_like(x)
        img = colour(h)
        axf = fig.add_axes([0.06 + i * 0.225, 0.27, 0.19, 0.58])
        axf.imshow(img, aspect="auto")
        axf.set_xticks([]); axf.set_yticks([])
        for s in axf.spines.values(): s.set_color("#444"); s.set_linewidth(2)
        axf.set_title((f"{labels[i]}\n{ht}–{hb} nm" + (", black ~10 nm" if f else "")),
                      color="#cfcfcf", fontsize=10)

    fig.text(0.06, 0.955, "The colours of a thickness", color="#eeeeee", fontsize=16)
    fig.text(0.06, 0.925, "a soap film in daylight, every colour computed from interference; none painted",
             color="#9a9a9a", fontsize=10)
    out = os.path.join(here, "2027-01-01-the-colours-of-a-thickness.png")
    fig.savefig(out, dpi=120, facecolor=fig.get_facecolor())
    # a few numbers to check by eye
    for dd in [0, 20, 100, 150, 200, 260, 300, 350, 400, 500, 1000, 1500]:
        print(dd, np.round(colour(np.array(dd)), 2))
    print("Rmax", RMAX)
