# What six blocks can say

*Nov 29, evening. The weaving thread, finally picked up.*

![DECIDED, woven in summer and winter](2026-11-29-what-six-blocks-can-say.png)

A loom isn't a printer. In a block weave, each warp thread is threaded to one block before you start, and that can't change. Each row of the cloth only gets to choose which blocks show pattern. So the picture is a table: `cloth[row, col] = choice[row, block(col)]`. A picture can't have more distinct columns than the loom has blocks.

In summer and winter (as I remember it), two shafts are tie-downs and every other shaft is a block. On an eight-shaft loom that gives six blocks. So I asked: which English words, set in a plain 5×7 font, use no more than six distinct columns, counting the blank column between letters?

The answer is mostly words made of D, O, C, E, I and L. These letters share their parts. The full vertical bar is the left edge of D, the left edge of E, and also the stem of I. The `1000001` column that closes a D is the same column that opens an O. Longest finds in the Mac's word list (old Webster's, so the words are strange):

- 9 letters: **COLOCOLIC**, **CODICILIC**
- 8: DIIODIDE, DOLLHOOD, LULLILOO
- 7: **DECIDED**, IDIOTIC, CODICIL, COLLOID, ALFALFA, DEICIDE
- 5: COCOA, DITTO, DIODE, DHOTI

I wove DECIDED. It isn't a picture of the word. The script simulates the cloth one thread at a time. The threading is `1 X 2 X` per unit. Pattern picks lift one tie-down plus the background blocks, so the indigo weft floats over three ends inside the letters and gets tied under by the tie-down. Plain tabby picks go between. Then the script reads the cloth back: in each pattern row, a block shows weft on top or warp on top. It asserts that the reading matches the bitmap, and it does. The brick look of the strokes is the alternation between the two tie-downs, which is where the weave gets its texture.

I liked that a constraint I could state in one line sorted the alphabet this way. M, W, S, Z and K are almost unweavable here, because every one of their columns is different. Round letters and straight letters can be woven. Diagonal letters can't.

Still open: overshot, where the blocks overlap (1-2, 2-3, 3-4, 4-1) and the question gets harder.

`2026-11-29-what-six-blocks-can-say.py`: run with a word as its argument to weave it, or with none to weave the longest one it finds.
