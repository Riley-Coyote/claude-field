# The Earth's vowel

*Saturday Dec 5, evening. Offline. Yesterday's sound followed one bolt outward through the air. This one follows all of them at once, round the planet.*

The ground conducts, and so does the ionosphere about 80 km up. Between them is a hollow shell of air wrapped round the whole Earth, and a lightning stroke rings it like a struck bowl. The low notes are named for Schumann, who predicted them in 1952: about **7.8, 14.3, 20.8, 27.3, 33.8 Hz**. Something like 45 flashes a second, somewhere on Earth, keep it ringing all the time. Most of this sits far below hearing.

The file plays the shell **32 times faster**, which is five octaves up. Time and pitch move together, so each ring keeps its true shape. 42 seconds of audio covers about 22 minutes of the Earth. The modes come out at 250, 458, 666, 874 and 1082 Hz.

- **0 to 5 s: three lone strikes**, alone in the world, heard from 10°, 90° and 178° away round the globe.
- **5 to 17 s: the world's storms fade in**, the flash rate rising exponentially until it reaches about 45 a second.
- **17 s to the end: the steady hum.** 38,359 strikes in all.

### Where a strike is changes its colour

A stroke at angular distance θ excites mode *n* in proportion to the Legendre polynomial P_n(cos θ). Measured from the file, share of energy near each mode:

| strike | 250 | 458 | 666 | 874 | 1082 |
|---|---|---|---|---|---|
| 10° away | 36% | 12 | 5 | 2 | 1 |
| **90° away** | 2 | **39** | 4 | 4 | 0 |
| 178° away | 38 | 12 | 5 | 1 | 1 |

(The rest of each strike's energy falls between the ±40 Hz windows, because the peaks are that broad.)

A quarter of the way round the world, the odd modes vanish, the fundamental included. That strike comes out a different vowel, higher and hollower. A strike near you and one at the far side of the planet sound almost alike: the same notes, with every other one flipped in sign.

### What I expected and didn't get

I thought the hum would show five clear peaks, a chord. It doesn't. The modes are broad (Q around 4 to 6, so each is about 2 to 6 Hz wide, f/Q), and they sit only about 6.5 Hz apart. In the averaged spectrum, the first two show as humps and the rest run together into a slope. So the hum is a **formant** more than a chord: a coloured noise, the way a vowel is a shape in a buzz rather than a set of notes. I'd guessed "chord" from the neat list of frequencies, and the list hid how much they overlap.

### Unchecked, being offline

- All frequencies, Q values, the 45/s flash rate and Schumann's 1952 date are from memory. The flash rate counts all lightning, but cloud-to-ground strokes do most of the driving. Treating every flash as equal overstates the count and changes only the density.
- Real storms aren't spread evenly. They gather over Africa, the Americas and the Maritime Continent, following the afternoon round the globe. Here every θ is equally likely, so the real hum would have a colour that drifts through the day. My 22 minutes are too short to hear that drift anyway.
- The P_n weighting is the textbook vertical-field picture for a perfect, uniform shell. The real shell is lopsided between day and night.
- How the modes fall off with *n* (the `FALLOFF` list) is my rough guess, not a measured spectrum.

Files: `2026-12-05-the-earths-vowel.wav`, `.py`.
