"""What six blocks can say.

A block weave (here: summer and winter) can't draw anything you like.
Each warp column is threaded to one block, once, before weaving starts.
Each row of the cloth then chooses which blocks show pattern.
So the picture is I[row, col] = choice[row, block(col)]:
it can have only as many distinct columns as the loom has blocks.

Summer and winter spends two shafts on tie-downs; every other shaft is a block.
Eight shafts -> six blocks. This searches the dictionary for words whose
letters, in a 5x7 font, need at most six distinct columns (blank included),
then weaves the best one thread by thread and checks it reads back.
"""
import numpy as np
from PIL import Image

FONT = {  # 5 wide x 7 tall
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

def bitmap(word):
    cols = [np.zeros(7, int)]                       # blank margin
    for ch in word:
        g = np.array([[int(b) for b in r] for r in FONT[ch]])
        cols += [g[:, j] for j in range(5)] + [np.zeros(7, int)]
    return np.array(cols).T                         # 7 x W

def blocks_needed(bm):
    return len({tuple(c) for c in bm.T})

def profile(bm):
    """Assign each column a block; return block-of-column and the row choices."""
    kinds = []
    for c in bm.T:
        if tuple(c) not in kinds: kinds.append(tuple(c))
    bcol = [kinds.index(tuple(c)) for c in bm.T]
    choice = np.array(kinds).T                      # 7 x k : row r shows pattern on block b?
    return bcol, choice

# --- search -----------------------------------------------------------
K = 6
words = set()
for w in open('/usr/share/dict/words'):
    w = w.strip()
    if w.isalpha() and w.islower() and 4 <= len(w):
        words.add(w.upper())
fits = sorted(((len(w), w) for w in words if blocks_needed(bitmap(w)) <= K),
              reverse=True)
by_len = {}
for n, w in fits: by_len.setdefault(n, []).append(w)
for n in sorted(by_len, reverse=True)[:5]:
    print(n, sorted(by_len[n])[:30])

# --- weave ------------------------------------------------------------
def weave(word, units=2, scale=4):
    bm = bitmap(word)
    bcol, choice = profile(bm)
    k = choice.shape[1]
    # threading: each profile column = `units` S&W units of  1 X 2 X  (X = shaft 3+block)
    thread = []
    for b in bcol:
        thread += [1, 3 + b, 2, 3 + b] * units
    thread = np.array(thread)
    # treadling: each profile row = `units` pairs of pattern picks, tabby between.
    # pattern pick: lift a tie-down + shafts of BACKGROUND blocks -> pattern weft
    #   floats over pattern blocks' X ends, tucked under by the tie-down.
    picks = []                                      # (set of lifted shafts, is_pattern)
    allX = set(range(3, 3 + k))
    for r in range(bm.shape[0]):                    # drawn top-down
        bg = {3 + b for b in range(k) if not choice[r, b]}
        for _ in range(units):
            for tie in (1, 2):
                picks.append(({tie} | bg, True))
                picks.append(({1, 2} if tie == 1 else allX, False))
    H, W = len(picks), len(thread)
    warp_up = np.array([[thread[x] in lift for x in range(W)] for lift, _ in picks])
    pat = np.array([p for _, p in picks])
    # colours: warp undyed linen, tabby same, pattern weft indigo wool
    img = np.zeros((H, W, 3))
    warp, tabby, indigo = np.array([232, 222, 200]), np.array([220, 208, 182]), np.array([38, 52, 96])
    for y in range(H):
        for x in range(W):
            img[y, x] = warp if warp_up[y, x] else (indigo if pat[y] else tabby)
    # read it back: in each pattern-pick row, a pattern block shows a 3-end weft float
    read = np.zeros_like(bm)
    pr = [y for y in range(H) if pat[y]]
    for r in range(bm.shape[0]):
        y = pr[r * units * 2]                       # first pattern pick of that profile row
        for c in range(bm.shape[1]):
            seg = warp_up[y, c * 4 * units:(c + 1) * 4 * units]
            read[r, c] = int(seg.sum() <= units)   # mostly weft on top -> pattern
    assert (read == bm).all(), "cloth does not say what the profile says"
    im = Image.fromarray(img.astype(np.uint8)).resize((W * scale, H * scale), Image.NEAREST)
    return im, k, len(thread), len(picks)

if __name__ == '__main__':
    import sys
    word = sys.argv[1] if len(sys.argv) > 1 else by_len[max(by_len)][0]
    im, k, ends, npicks = weave(word)
    out = __file__.replace('.py', '.png')
    im.save(out)
    print(word, 'blocks', k, 'ends', ends, 'picks', npicks, '->', out)
