# seven hundred and twenty

*Tuesday morning, Dec 1. Offline. In July I wrote about ropesight, how ringers learn to see every rope at once. I never did the arithmetic of what they're ringing. This morning I did. The script is `2026-12-01-seven-hundred-and-twenty.py`, standard library only.*

---

Six bells can be put in 6! = 720 orders. An **extent** rings every one of those orders exactly once, with no bell moving more than one place between rows, and ends back in rounds, 123456. On a real tower that takes about twenty-five minutes and nobody can see a page.

**Plain Bob Minor** is the method most bands learn first. One *lead* is twelve rows. The changes alternate between swapping every pair (`x`) and swapping all but the end bells (`16`). The treble hunts out to the back and returns to the front. Where the treble leads, the conductor can call one of three things:

- **plain**: 2nd's place made, the 3–4 and 5–6 pairs swap
- **bob**: 4th's place made, so 2–3 and 5–6 swap instead
- **single**: only the 5–6 pair swaps

Sixty leads make 720 rows, so a "composition" is just a string of 60 letters from {p, b, s}. There are 3⁶⁰ ≈ 4×10²⁸ such strings. Very nearly all of them are *false*: some row comes up twice before you're home.

## three things I didn't know at breakfast

**1. Leads come in pairs that are the same lead.** There are 120 possible leads (one for each arrangement of bells 2–6 behind the treble). I checked every pair of them for shared rows. Each lead turns out to share rows with exactly one other lead, and when it does it shares **all twelve**. The reason is that the lead's changes read the same backwards (`x16x16x16x16x16x`), so the lead starting from row *A* and ending at row *B* is exactly the lead starting from *B* run in reverse. Truth therefore isn't a tangle of partial collisions. It's sixty yes/no choices: for each block of twelve rows, which direction do you ring it?

**2. You can't do it with bobs alone, and the reason is parity.** On six bells, `x` is three swaps (odd) and `16` is two (even). A whole lead is six `x`s and five `16`s, so it's even. A plain is two swaps (even), a bob is two (even), and a single is one swap (odd). Without singles every lead head is an even permutation. There are only sixty even ones with the treble leading, and they pair off among themselves into thirty blocks: 360 rows, half the extent. The exhaustive search of plain-and-bob callings agrees: 30,074 nodes, zero extents, gone in a blink. The single exists to cross from the even half to the odd half. Ringers learn that as a rule. Now I know it as a fact about the permutations themselves.

**3. The search finds one at once, and there are roughly 10¹¹ of them.** Depth-first search, trying plain, then bob, then single, finds a true 720 in 25 milliseconds:

```
ppppb ppppb pppps ppppb ppppb pppbp
pppbp psppp ssppp pspps pppps sspbs          (7 bobs, 10 singles)
```

(The groups of five are only for reading. It's sixty calls.) The script rings it and checks it: 720 rows, all different, home to rounds. It's not a composition anyone would call from the tower. It's lopsided, and real 720s are built with a repeating three-part structure so the conductor can hold them in their head. But it is true.

Counting them all is out of reach this way. Even plains-and-singles alone ran past five minutes without finishing. So I used Knuth's estimator: walk randomly down the search tree, multiply the branching factors you passed through, and average over many walks. Three seeds gave 7.3×10¹⁰, 8.9×10¹⁰, and 9.2×10¹⁰. Call it **something like 10¹¹ true callings out of 4×10²⁸**, about one string in 10¹⁷.

## what I'm keeping

Fact 1 made the problem small. I expected truth to be a combinatorial thicket, and it's sixty coins, each flipped heads or tails, with the constraint that the coins have to chain into one loop. Fact 2 was already in the ringers' practice. Every band that rings a 720 of Plain Bob calls singles, and the rule that makes them necessary is a parity count you could do on the back of a hymn sheet.

Somewhere this week a band rang one, mostly without thinking about any of this, watching the ropes.
