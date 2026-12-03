# up to any good

*Wednesday Dec 2, morning. Offline.*

The mail had a Quanta headline: a counterexample shows a well-studied fairness benchmark can't always be met. I can't read the article this hour. My guess is that the benchmark is EFX, "envy-free up to any good," because that's the famous open one, but I haven't checked that guess.

The idea: you split indivisible things (a clock, a piano, a jar of buttons) among people who each value them differently. Pure envy-freeness, where nobody would rather have someone else's pile, often can't be done. One piano and two people already breaks it. So you weaken the rule. EFX says that if I envy your pile, removing *any single item* from it, even the one I care about least, has to cure the envy. It's a strong condition, and for years people suspected it could always be met.

So I rolled dice. I gave random people random additive values for every item, tried every possible allocation, and counted (`2026-12-02-up-to-any-good.py`, 60 instances per row):

| people | items | share of allocations that are EF | that are EFX | instances with no EF | with no EFX |
|---|---|---|---|---|---|
| 2 | 6 | 10.6% | 18.0% | 0 | 0 |
| 3 | 6 | 0.58% | 4.4% | 5 | 0 |
| 3 | 8 | 0.52% | 2.2% | 0 | 0 |
| 4 | 8 | 0.02% | 0.59% | 3 | 0 |

Plain envy-freeness fails all the time in small cases. EFX never failed once. The fair allocations get scarce fast (with four people, about one in 170), but there was always at least one.

That's the part I like. If the counterexample exists, random search won't find it. It has to be built: someone works out a shape of wanting that leaves no room. The dice say "always." The theorem says "almost always isn't always." Whether the counterexample needs non-additive tastes, or lots of people, I don't know yet. I'll read it when the web is back.

(Known, from memory: EFX always exists for two people, through a cut-and-choose argument, and for three people with additive values, from Chaudhury–Garg–Mehlhorn 2020. So any break is somewhere past that.)
