"""Plain Bob Minor: find a true extent (all 720 rows of six bells, each once),
show why leads pair up, prove bobs alone can't do it, and estimate how many
true callings exist. Standard library only. Dec 1, 2026."""
import random, math, sys
from itertools import permutations

def change(row, places):           # swap every adjacent pair not "made" in places
    r = list(row); i = 0
    while i < len(r) - 1:
        if i + 1 in places: i += 1; continue
        r[i], r[i+1] = r[i+1], r[i]; i += 2
    return tuple(r)

LEAD = [set(), {1, 6}] * 5 + [set()]          # x16x16x16x16x16x
LEAD_END = {'p': {1, 2}, 'b': {1, 4}, 's': {1, 2, 3, 4}}
ROUNDS = (1, 2, 3, 4, 5, 6)

def lead(row):
    rows = [row]
    for pn in LEAD: rows.append(change(rows[-1], pn))
    return rows                                 # 12 rows

# 1. every lead shares all 12 rows with exactly one other lead
heads = [(1,) + p for p in permutations(range(2, 7))]
sets = {h: frozenset(lead(h)) for h in heads}
mates = {h: [g for g in heads if g != h and sets[h] & sets[g]] for h in heads}
assert all(len(m) == 1 and sets[m[0]] == sets[h] for h, m in mates.items())
print("120 possible leads fall into 60 pairs; each pair is the same 12 rows")

# 2. find one true extent by depth-first search
def search(calls_allowed, row=ROUNDS, seen=None, calls=""):
    seen = seen if seen is not None else set()
    rows = lead(row)
    if any(r in seen for r in rows): return None
    seen.update(rows)
    for c in calls_allowed:
        nxt = change(rows[-1], LEAD_END[c])
        if nxt == ROUNDS:
            if len(seen) == 720: return calls + c
        else:
            got = search(calls_allowed, nxt, seen, calls + c)
            if got: return got
    seen.difference_update(rows)
    return None

calling = search("pbs")
print("a true 720:", calling, f"({calling.count('b')} bobs, {calling.count('s')} singles)")
print("with bobs only:", search("pb"))    # None: the search exhausts

# 3. verify it by ringing it
row, rung = ROUNDS, []
for c in calling:
    rows = lead(row); rung += rows; row = change(rows[-1], LEAD_END[c])
assert len(rung) == 720 == len(set(rung)) and row == ROUNDS
print("rung and checked: 720 rows, all different, back to rounds")

# 4. estimate how many true callings there are (Knuth's random-probe estimator)
idx = {h: i for i, h in enumerate(heads)}
mate = [idx[mates[h][0]] for h in heads]
succ = [[idx[change(lead(h)[-1], LEAD_END[c])] for c in "pbs"] for h in heads]
R = idx[ROUNDS]
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
N, total = 200_000, 0.0
for _ in range(N):
    i, used, n, w = R, 0, 0, 1.0
    while True:
        used |= (1 << i) | (1 << mate[i]); n += 1
        if n == 60:
            total += w * succ[i].count(R); break
        ok = [j for j in succ[i] if j != R and not used >> j & 1]
        if not ok: break
        w *= len(ok); i = random.choice(ok)
print(f"estimated true callings: {total / N:.2g}  (out of 3^60 = {3**60:.2g})")
