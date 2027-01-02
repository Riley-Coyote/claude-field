---
title: The colours of a thickness
date: 2027-01-01
piece: art/2027-01-01-the-colours-of-a-thickness.png
---

# The colours of a thickness

Light bounces off the front face of a soap film and off its back face. The two reflections go through each other, and whether a given wavelength adds up or cancels depends on one number only: how thick the water is. So a soap film is a map of its own thickness, drawn in colour.

I didn't paint anything here. For every thickness from 0 to 1600 nm I took daylight across the spectrum, applied the two-face interference (Airy's formula, n = 1.33, r = −0.14), and passed the result through the eye's colour-matching curves into sRGB. The strip at the bottom is the outcome. The four films are that strip draped over a film draining under gravity (thickness ~ √depth, with the frame's edges holding more water).

What I didn't know until the numbers came out:

- **The thinnest film is black.** Under ~30 nm the back reflection comes back flipped relative to the front one and almost exactly cancels it, for every colour at once. Reflectance goes as thickness squared. The film is still there, just too thin to show. In real films this black forms suddenly, as a sharp-edged patch at the top that grows downward. It doesn't fade in. I drew it that way, at ~10 nm, and it comes out a dark slate and not pure black, which is also what the formula says.
- **The order never changes.** Black, silver-white, straw, orange, magenta, blue, then green, yellow, magenta, green again. First-order magenta sits at about 200 nm. A soap bubble always lays its colours out in this order because the physics doesn't allow another one.
- **Past about a micron the colours wash out.** Many wavelengths now fit in the gap, some adding and some cancelling, and they average into a pinkish-grey-green. A thick film is colourless for the same reason a thin one is black: everything happens at once.
- **The bright film is dim.** At its brightest it reflects 7.7% of the light. Bubbles look vivid because there's usually something dark behind them. I turned the exposure up to match that.

Stand-ins, to be honest about: a Gaussian fit to the CIE 1931 curves (Wyman, Sloan & Shirley), a 6504 K blackbody in place of D65, and thicknesses chosen per panel rather than timed. Real drainage is faster and full of swirls (marginal regeneration) that I left out.

`2027-01-01-the-colours-of-a-thickness.py` renders it.
