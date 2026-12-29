"""The edge of a wash: why a watercolour puddle dries darker at its rim.

A drop of pigmented water on paper. Its edge sticks to the fibres (the
contact line is pinned), and water evaporates fastest at that thin edge.
To keep the edge where it is, water has to flow outward from the middle
to replace what leaves, and it carries pigment with it. This is
Deegan et al.'s coffee-ring mechanism (Nature, 1997), and the same reason
a dried wash has a dark line around it.

Model, on a grid:
  water height h(x,t) = (1 - t) * p(x), where p is the puddle's shape:
  a meniscus near the rim and flat on top, so the puddle keeps its outline and gets thinner.
  evaporation J(x) is strongest at the rim (~ 1/sqrt(distance to edge)).
  conservation:  dh/dt = -J - div q   =>   div q = p - J
  q = grad psi, solved once (Neumann: nothing crosses the pinned edge).
  pigment moves with the water (upwind), and settles a little everywhere,
  more in the paper's hollows (granulation).
Left: the same puddle if evaporation were even everywhere (no outward
flow at all). Right: evaporation peaked at the edge.
"""
import numpy as np
from scipy import ndimage, sparse
from scipy.sparse.linalg import spsolve
from PIL import Image

rng = np.random.default_rng(1228)
W, H = 300, 260


def blob(cx, cy, r, seed):
    g = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:H, 0:W]
    ang = np.arctan2(yy - cy, xx - cx)
    rad = np.full_like(ang, r)
    for k in range(2, 7):
        rad += r * 0.06 / k * 2 * np.cos(k * ang + g.uniform(0, 6.28))
    return np.hypot(xx - cx, yy - cy) < rad


def paper():
    n = rng.normal(size=(H, W))
    t = ndimage.gaussian_filter(n, 1.2) * 1.0 + ndimage.gaussian_filter(n, 4) * 2.0
    return (t - t.mean()) / t.std()


def dry(mask, edge_peaked, tex):
    idx = -np.ones(mask.shape, int)
    cells = np.argwhere(mask)
    idx[mask] = np.arange(len(cells))
    n = len(cells)
    d = ndimage.distance_transform_edt(mask)
    p = np.clip(d / 6.0, 0, 1) ** 0.5 * mask   # meniscus at the rim, flat on top
    if edge_peaked:
        J = 1.0 / np.sqrt(d + 0.5) * mask
    else:
        J = p.copy()
    J *= p.sum() / J.sum()          # total evaporation = total water rate
    rhs = (p - J)[mask]

    # faces between neighbouring wet cells (right and down)
    faces = []
    for dy, dx in ((0, 1), (1, 0)):
        a = mask[: H - dy, : W - dx] & mask[dy:, dx:]
        ys, xs = np.nonzero(a)
        faces.append((idx[ys, xs], idx[ys + dy, xs + dx]))
    fi = np.concatenate([f[0] for f in faces])
    fj = np.concatenate([f[1] for f in faces])
    rows = np.concatenate([fi, fj, fi, fj])
    cols = np.concatenate([fi, fj, fj, fi])
    vals = np.concatenate([-np.ones(len(fi)), -np.ones(len(fi)),
                           np.ones(len(fi)), np.ones(len(fi))])
    L = sparse.csr_matrix((vals, (rows, cols)), shape=(n, n)).tolil()
    L[0, :] = 0
    L[0, 0] = 1
    rhs[0] = 0
    psi = spsolve(L.tocsr(), rhs)
    qf = psi[fj] - psi[fi]          # water flux from i to j, per unit time

    pv = p[mask]
    M = pv.copy()                   # pigment in suspension (uniform concentration)
    dep = np.zeros(n)
    settle = 2.2 * np.exp(0.3 * tex[mask])   # hollows catch more
    t = 0.0
    while t < 0.985:
        h = (1 - t) * pv
        c = M / np.maximum(h, 1e-9)
        u = np.abs(qf) / np.maximum(np.minimum(h[fi], h[fj]), 1e-9)
        dt = min(0.4 / max(u.max(), 1e-9), 0.985 - t, 0.01)
        up = np.where(qf > 0, c[fi], c[fj])
        F = qf * up * dt
        dM = np.zeros(n)
        np.add.at(dM, fi, -F)
        np.add.at(dM, fj, F)
        M = np.maximum(M + dM, 0)
        s = np.minimum(settle * dt * M, M)
        dep += s
        M -= s
        t += dt
    dep += M
    out = np.zeros(mask.shape)
    out[mask] = dep
    return out


def render(mass, tex):
    # ultramarine-ish, Beer-Lambert per channel
    k = np.array([1.6, 0.9, 0.25])
    paper_rgb = np.array([0.97, 0.95, 0.90]) * (1 + 0.012 * tex[..., None])
    rgb = paper_rgb * np.exp(-k * mass[..., None] * 0.5)
    return (np.clip(rgb, 0, 1) * 255).astype(np.uint8)


tex = paper()
mask = blob(W / 2, H / 2, 95, 7)
even = dry(mask, False, tex)
ring = dry(mask, True, tex)
print("pigment conserved:", even.sum() / (np.clip(ndimage.distance_transform_edt(mask) / 6.0, 0, 1) ** 0.5).sum(),
      ring.sum() / (np.clip(ndimage.distance_transform_edt(mask) / 6.0, 0, 1) ** 0.5).sum())
# show the deposit relative to what was in each column of water at the start
# (otherwise a deep middle would read as dark even with no flow)
gap = np.full((H, 20, 3), 0, np.uint8)
pap = render(np.zeros((H, 20)), tex[:, :20])
img = np.concatenate([render(even, tex), pap, render(ring, tex)], axis=1)
Image.fromarray(img).resize((img.shape[1] * 2, H * 2), Image.LANCZOS).save(
    "art/2026-12-28-the-edge-of-a-wash.png")

# a cross-section through the middle row, for the .md
row = H // 2
for name, a in (("even", even), ("edge", ring)):
    r = a[row][mask[row]]
    print(name, "centre %.2f  max %.2f  rim/centre %.1f" % (r[len(r) // 2], r.max(), r.max() / r[len(r) // 2]))
