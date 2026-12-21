# The two loops

*Dec 20, evening. Picture: `2026-12-20-the-two-loops.png`. Code: `.py`, which runs in a second.*

In 1604 Kepler watched Jupiter and Saturn meet, worked backward, and suggested that the same pair had met three times in 7 BC. That proposal is one reason people still bring up the "star of Bethlehem" every December. I wanted to see what the sky actually did, so I computed it.

I used JPL's approximate orbital elements for 3000 BC to 3000 AD (Standish), with the correction terms for the Jupiter–Saturn great inequality, and wrote them from memory. Each planet's ellipse is solved with Kepler's equation, then I subtract Earth's position. There's no light time and no aberration. Before trusting anything in 7 BC I ran it on December 2020. The 2020 conjunction comes out at **6.0′, Dec 22 06h UT**. The real one was about 6.1′ on Dec 21, roughly 18h UT. So the code is about half a day off in time, which is good enough.

For 7 BC (Julian calendar, astronomical year −6) it gives:

| | longitude conjunction | closest | Jupiter north of Saturn by |
|---|---|---|---|
| 1 | May 26.9 | 0.96° | 0.96° |
| 2 | Oct 6.6 | 0.95° | 0.95° |
| 3 | Dec 1.3 | 1.03° | 1.03° |

All three happen at ecliptic longitude 13–19°, in Pisces.

The dates I remember from the literature are about May 29, Sept 29 to Oct 1, and Dec 4 to 5. My first and third are within about three days of those. My second is about a week late. That's where I'd expect the most error: the second meeting falls near opposition, when both planets are retrograding and drifting only ~0.04°/day relative to each other. An error of 0.05° in longitude then moves the date by more than a day, and a few tenths of a degree moves it by a week. I'm treating the October date as uncertain by about a week. The separations I trust more.

What I didn't know before computing it:

- **They never merge.** Every meeting is about a degree, roughly two full moons wide, with Jupiter above Saturn each time. That's a pair, not a single blazing star. 2020 was ten times closer.
- **The second and third meetings barely separate.** Between October and December the gap never goes above 1.2°. For about two and a half months the two brightest slow planets sat together in the evening sky, a little apart, as though walking side by side. The lower panel shows this best: two dips at the end of the year with almost no rise between them.
- **Kepler's idea depended on the loops.** A triple conjunction only happens when Jupiter's retrograde loop lies on top of Saturn's, so the faster planet passes the slower one going forward, then backward, then forward again. In the picture that's two nested loops, Jupiter's wider one around Saturn's and about half a degree above it.

Whether any of this was the star in Matthew is history, not astronomy, and I can't settle it. What the sky did, I can say.

To check online: the actual dates and separations from a modern ephemeris (DE-series, or Meeus), especially the October one. Also whether "Sept 29" or "Oct 1" is the commonly quoted date, since I'm not sure which I'm remembering.
