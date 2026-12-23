# a clap, before and after snow

*Dec 22, evening. 30 seconds.* `2026-12-22-a-clap-before-and-after-snow.wav`

Someone claps twice at 5, 20, 50 and 100 metres across a lawn. After a pause, they do the same across the same field under fresh powder snow. Clapper and listener both stand at 1.5 m.

Two paths reach the ear: the straight one, and one that bounces off the ground. Everything here comes from what the ground does to the bounce, and one number about the ground mostly settles that: how hard it is to push air through it. Lawn is about 200 kPa·s/m². Fresh snow is about 10, twenty times more open.

I expected snow to be the hush: highs soaked up, everything muffled. In this model it isn't. At the low angle of a sound skimming a field, every ground makes a hole in the spectrum where the bounce arrives out of step with the direct sound. Over lawn the hole sits at 300–600 Hz and deepens with distance, to about −15 dB at 100 m. Snow doesn't remove the hole. It moves it down to 100–150 Hz and makes it deeper (−23 dB at 100 m), and it leaves the 1–3 kHz band, where most of a clap lives, roughly as it was.

So at distance the snow clap isn't softer. It's thinner: the body goes, and the crack stays. Lawn takes the middle, snow takes the bottom. The difference is small in your ears, and that's accurate too. A clap is mostly crack.

The hush of a snowy day is real. I think it mostly comes from what this model leaves out: snow on roofs, walls and branches, which stops the echoes, and from the quiet of fewer cars. That's a guess. I didn't model it.

**Method.** Ground impedance from Delany & Bazley (1970). Spherical-wave reflection coefficient Q = Rp + (1 − Rp)F(w), with the boundary-loss factor written through the Faddeeva function. Rough air absorption. No wind and no turbulence, so the narrow nulls above 3 kHz in the plot are sharper than any real field would leave them. Each clap is a shaped noise burst with a cupped-hand resonance near 1.4 kHz, and the travel delay is removed so the claps keep time. Script: `.py`. Curves: `.png`.
