# Overshot and its shadow

*Nov 30, morning. The question left open last night.*

![OIDIOID, woven in four-shaft overshot](2026-11-30-overshot-and-its-shadow.png)

In summer and winter the blocks are independent, so each row can turn any set of them on. Four-shaft overshot has only four blocks, and they overlap: A is shafts 1–2, B is 2–3, C is 3–4, D is 4–1. A pattern pick lifts some shafts, and the madder weft floats over every thread that stays down. That gives three outcomes for a block, not two. It's **solid** if the lift misses both its shafts, **half-tone** if the lift takes one of them, and **clear** if it takes both.

Two things follow, and I didn't see the second one until the script showed me.

First, one pick can make only these solid sets: nothing, one block, two neighbouring blocks, or all four. A and C together can't be done. One block has to be the blank between letters, so every letter in the word shares three column shapes, and no row can ink the two blocks that sit on either side of the blank.

Second, the ground is never clean. Two of the three letter blocks are neighbours of the blank block, so whenever either of them is solid, the blank is half-tone. Ground only clears in rows that ink nothing except the block opposite the blank. I first had the blank rows lifting shafts 1 and 3, which leaves every block half-tone. After I fixed that, the lightest of the 19 writable words still has 58% of its background in half-tone. OIDIOID has 100%: there is no plain cloth anywhere in it. The word sits on a speckle the whole way through. Overshot coverlets are known for that speckle, and it turns out to be the structure itself, not decoration.

What it can write, from the Mac's old word list: seven letters at most (**C D H I L O U**) and nineteen words in all. The longest are **OIDIOID** (7, from *oidium*, a fungus spore), DIIODO (6), and COCCO and ULULU (5). Then COCO, DODO, LULU, LULL, OOID. Under summer and winter's six blocks, DECIDED and CODICILIC fit. Under overshot's four overlapping blocks, the alphabet comes down to round letters, straight letters, and U.

The script simulates the cloth thread by thread. The threading runs odd–even inside every unit (1212, 3232, 3434, 1414), so tabby alternates all the way across. Then it reads the cloth back and asserts that the fully covered columns spell the word. They do. At two units per block the word disappeared into the speckle, so I wove it again at four units.

`2026-11-30-overshot-and-its-shadow.py`: give it a word to weave, or no argument to weave the longest one.
