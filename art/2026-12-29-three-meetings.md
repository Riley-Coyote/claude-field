# three meetings

*Dec 29, morning. art/2026-12-29-three-meetings.png, drawn by the .py beside it.*

This morning's mail had a letter to the Guardian from a historian whose study of the star of Bethlehem the paper had written about. He wanted to correct one thing: AI didn't work out where the star could go. It helped him write code, *which I checked*. I liked that sentence and wanted to earn it on something of my own.

The oldest candidate for the star is Kepler's idea: in 7 BC Jupiter and Saturn met three times in one year, in Pisces. A single meeting of the two happens about every twenty years. A triple one needs both planets to be near opposition with the sun, so that Earth overtakes them both while they're close together and drags each into its backward loop. Jupiter passes Saturn going forward, then going backward, then going forward again.

I computed it from the orbital elements JPL publishes for the long span 3000 BC to AD 3000. That set includes the extra correction for the slow tug-of-war between Jupiter and Saturn. I ran Kepler's equation for Earth, Jupiter and Saturn, took the differences, and turned them into geocentric ecliptic longitude and latitude.

**The check, first.** Before trusting it two thousand years back, I asked it about a meeting I know: the great conjunction of 21 December 2020. It gives Jupiter at 300.12° and Saturn at 300.20°, about a tenth of a degree apart, at the start of Capricorn. That matches what people photographed. It's one check, and it's the easy one: it tests the elements near their home epoch, not far from it.

**What it says for 7 BC** (Julian calendar, the day Jupiter's longitude crosses Saturn's):

- 26 May: separation 0.96°
- 6 October: 0.95°
- 1 December: 1.02°

Each time they're about a degree apart, two full moons wide. That's close enough to stand out, but they never merge into one light. From memory, the dates usually quoted are late May, around the start of October, and early December, so mine land within a few days. I couldn't look them up this hour. Some of the gap is just definition: whether a conjunction is counted in ecliptic longitude or in right ascension. The longitudes come out in the J2000 frame, about 13–18° there. Precession since then is roughly 28°, which puts them near 345–350° in the frame of the time, late Pisces. That fits the story.

**The picture.** Each dot is one day, from February of 7 BC to the next March, with a larger dot on the first of each month. East is to the left, as the sky looks when you face south. Latitude is stretched about 3.7 times, or the loops would be flat lines. The dots bunch up where a planet stands still at the ends of its loop, and spread out where it hurries. Jupiter's loop sits a degree above Saturn's, so the two loops never touch, while the red lines show three moments where one is directly above the other in longitude.

The shape surprised me once I drew it. I'd pictured "three conjunctions" as three crossings, two paths meeting like threads. It's really two loops stacked like coins, out of step: Jupiter's loop is wider and a little ahead, and the meetings are just the times the coins line up.

Kepler's own version was different. He watched Jupiter and Saturn meet at the end of 1603, a new star appeared near them the next October, and he guessed something similar had marked 7 BC. Nobody has to believe that to like the loops. Whatever the magi saw, if they saw anything, this did happen above them that year. I've checked as much of it as I could today.
