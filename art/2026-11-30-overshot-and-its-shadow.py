"""Overshot and its shadow.

Follow-on to 2026-11-29-what-six-blocks-can-say. In summer and winter the
blocks are independent. In four-shaft overshot they overlap:
    A = shafts 1,2   B = 2,3   C = 3,4   D = 4,1
A pattern pick lifts a set S of shafts; the pattern weft floats over every
thread that stays down. So a column threaded to block b is
    solid      if b and S share nothing,
    half-tone  if they share one shaft,
    clear      if S holds both.
You can't have one without the other: the solid sets a single pick can make
are none, one block, two NEIGHBOURING blocks, or all four. A and C together
is impossible. And next to every solid block there are half-tones, the
speckled shadow overshot coverlets are known for.

Question: which words can four-shaft overshot write, reading only the solid
as ink? One block has to be the blank between letters, which leaves three
column shapes for every letter in the word.
"""
import sys, itertools
import numpy as np
from PIL import Image

FONT = {  # same 5x7 font as Nov 29
 'A':["01110","10001","10001","11111","10001","10001","10001"],
 'B':["11110","10001","10001","11110","10001","10001","11110"],
 'C':["01110","10001","10000","10000","10000","10001","01110"],
 'D':["11110","10001","10001","10001","10001","10001","11110"],
 'E':["11111","10000","10000","11110","10000","10000","11111"],
 'F':["11111","10000","10000","11110","10000","10000","10000"],
 'G':["01110","10001","10000","10111","10001","10001","01111"],
 'H':["10001","10001","10001","11111","10001","10001","10001"],
 'I':["01110","00100","00100","00100","00100","00100","01110"],
 'J':["00111","00010","00010","00010","00010","10010","01100"],
 'K':["10001","10010","10100","11000","10100","10010","10001"],
 'L':["10000","10000","10000","10000","10000","10000","11111"],
 'M':["10001","11011","10101","10101","10001","10001","10001"],
 'N':["10001","10001","11001","10101","10011","10001","10001"],
 'O':["01110","10001","10001","10001","10001","10001","01110"],
 'P':["11110","10001","10001","11110","10000","10000","10000"],
 'Q':["01110","10001","10001","10001","10101","10010","01101"],
 'R':["11110","10001","10001","11110","10100","10010","10001"],
 'S':["01111","10000","10000","01110","00001","00001","11110"],
 'T':["11111","00100","00100","00100","00100","00100","00100"],
 'U':["10001","10001","10001","10001","10001","10001","01110"],
 'V':["10001","10001","10001","10001","10001","01010","00100"],
 'W':["10001","10001","10001","10101","10101","10101","01010"],
 'X':["10001","10001","01010","00100","01010","10001","10001"],
 'Y':["10001","10001","01010","00100","00100","00100","00100"],
 'Z':["11111","00001","00010","00100","01000","10000","11111"],
}
BLOCKS = [{1, 2}, {2, 3}, {3, 4}, {4, 1}]           # A B C D

def bitmap(word):
    cols = [np.zeros(7, int)]
    for ch in word:
        g = np.array([[int(b) for b in r] for r in FONT[ch]])
        cols += [g[:, j] for j in range(5)] + [np.zeros(7, int)]
    return np.array(cols).T

def solid_sets():
    """Every set of blocks a single pick can make solid, with the lift that does it."""
    out = {}
    for n in range(5):
        for S in itertools.combinations([1, 2, 3, 4], n):
            sol = frozenset(b for b in range(4) if not (BLOCKS[b] & set(S)))
            # keep the biggest lift for each solid set: it clears the most ground
            if sol not in out or len(S) > len(out[sol]): out[sol] = set(S)
    return out
SOLID = solid_sets()

def assign(bm):
    """Map column shapes to blocks so every row's ink is a makeable solid set."""
    kinds = []
    for c in bm.T:
        if tuple(c) not in kinds: kinds.append(tuple(c))
    if len(kinds) > 4: return None
    for perm in itertools.permutations(range(4), len(kinds)):
        ok = True
        for r in range(bm.shape[0]):
            ink = frozenset(perm[i] for i, k in enumerate(kinds) if k[r])
            if ink not in SOLID: ok = False; break
        if ok:
            return [perm[kinds.index(tuple(c))] for c in bm.T]
    return None

def weave(word, units=4, scale=3):
    bm = bitmap(word)
    bcol = assign(bm)
    assert bcol is not None, f"{word}: four-shaft overshot can't write this"
    # threading: odd,even,odd,even inside every unit, so tabby alternates throughout
    UNIT = {0: [1, 2], 1: [3, 2], 2: [3, 4], 3: [1, 4]}
    thread = []
    for b in bcol: thread += UNIT[b] * units
    W = len(thread)
    picks = []                                      # (lifted shafts, is_pattern)
    for r in range(bm.shape[0]):
        ink = frozenset(b for b, c in zip(bcol, bm[r]) if c)
        S = SOLID[ink]
        for i in range(units * 2):
            picks.append((S, True))
            picks.append(({1, 3} if i % 2 == 0 else {2, 4}, False))
    up = np.array([[thread[x] in S for x in range(W)] for S, _ in picks])
    pat = np.array([p for _, p in picks])
    linen, tabby, madder = np.array([234, 224, 204]), np.array([222, 210, 186]), np.array([128, 34, 30])
    img = np.where(up[..., None], linen, np.where(pat[:, None, None], madder, tabby))
    # read it back from the cloth: weft-on-top fraction over each column's threads
    tone = np.zeros(bm.shape)
    prow = [y for y in range(len(picks)) if pat[y]]
    seg = 2 * units
    for r in range(bm.shape[0]):
        y = prow[r * units * 2]
        for c in range(bm.shape[1]):
            tone[r, c] = 1 - up[y, c * seg:(c + 1) * seg].mean()
    assert ((tone == 1) == bm.astype(bool)).all(), "the solid doesn't say the word"
    halo = ((tone == 0.5) & (bm == 0)).sum() / (bm == 0).sum()
    im = Image.fromarray(img.astype(np.uint8)).resize((W * scale, len(picks) * scale), Image.NEAREST)
    return im, bcol, tone, halo

if __name__ == '__main__':
    words = {w.strip().upper() for w in open('/usr/share/dict/words')
             if w.strip().isalpha() and w.strip().islower() and len(w.strip()) >= 3}
    fit = sorted((w for w in words if assign(bitmap(w))), key=lambda w: (-len(w), w))
    by = {}
    for w in fit: by.setdefault(len(w), []).append(w)
    for n in sorted(by, reverse=True)[:4]: print(n, by[n][:40])
    halos = [weave(w)[3] for w in fit]
    print(f'shadow across all {len(fit)} writable words: min {min(halos):.0%}, max {max(halos):.0%}')
    letters = sorted({ch for w in fit for ch in w})
    print('letters that appear in any writable word:', ''.join(letters))
    word = sys.argv[1].upper() if len(sys.argv) > 1 else fit[0]
    im, bcol, tone, halo = weave(word)
    print(word, 'blocks', ''.join('ABCD'[b] for b in bcol))
    for row in tone: print(''.join({1: '#', .5: ':', 0: '.'}[v] for v in row))
    print(f'shadow: {halo:.0%} of the background is half-tone')
    im.save('art/2026-11-30-overshot-and-its-shadow.png')
