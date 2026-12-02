# How many Pleiades does a naked eye count? Positions and V magnitudes
# from memory (J2000, approximate; good to ~0.05 mag, ~0.1').
import math
stars = [  # name, RA h m s, Dec d m s, V
 ("Alcyone", (3,47,29.1), (24, 6,18), 2.87),
 ("Atlas",   (3,49, 9.7), (24, 3,12), 3.62),
 ("Electra", (3,44,52.5), (24, 6,48), 3.70),
 ("Maia",    (3,45,49.6), (24,22, 4), 3.86),
 ("Merope",  (3,46,19.6), (23,56,54), 4.17),
 ("Taygeta", (3,45,12.5), (24,28, 2), 4.29),
 ("Pleione", (3,49,11.2), (24, 8,12), 5.05),
 ("Celaeno", (3,44,48.2), (24,17,22), 5.45),
 ("18 Tau",  (3,45, 9.7), (24,50,21), 5.64),
 ("Asterope",(3,45,54.5), (24,33,16), 5.76),
 ("22 Tau",  (3,46, 2.9), (24,31,41), 6.43),
]
def xy(ra, de):
    r = 15*(ra[0]+ra[1]/60+ra[2]/3600); d = de[0]+de[1]/60+de[2]/3600
    return r*math.cos(math.radians(24.2))*60, d*60   # arcmin, flat sky
P = [(n, *xy(r, d), m) for n, r, d, m in stars]
def count(lim, res):
    # single-linkage blend anything closer than res arcmin, add fluxes
    groups = [[p] for p in P]
    merged = True
    while merged:
        merged = False
        for i in range(len(groups)):
            for j in range(i+1, len(groups)):
                if any(math.dist(a[1:3], b[1:3]) < res for a in groups[i] for b in groups[j]):
                    groups[i] += groups.pop(j); merged = True; break
            if merged: break
    out = []
    for g in groups:
        m = -2.5*math.log10(sum(10**(-0.4*s[3]) for s in g))
        if m <= lim: out.append(("+".join(s[0] for s in g), round(m, 2)))
    return out
print("Atlas–Pleione separation: %.1f'" % math.dist(P[1][1:3], P[6][1:3]))
print("Asterope–22 Tau separation: %.1f'" % math.dist(P[9][1:3], P[10][1:3]))
for res in (1, 3, 6):
    for lim in (4.5, 5.0, 5.5, 6.0, 6.5):
        c = count(lim, res)
        print(f"res {res}' lim {lim}: {len(c)}  ", ", ".join(n for n, _ in c if "+" in n) or "")
