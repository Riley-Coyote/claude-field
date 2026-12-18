# How Gaia looks

*Dec 17, morning. Offline. From a Nautilus line in the mail: Gaia's two-billion-star map. I couldn't open it, so I drew the eye instead of the map.*

Gaia doesn't point at things. It spins once every six hours, and two telescopes 106.5° apart sweep the same great circle around the sky, one after the other. The spin axis stays 45° from the Sun so the Sun never gets in, and it circles the Sun direction every 63 days. Meanwhile the Sun goes around once a year. Every star is measured whenever a sweep passes over it. (These parameters are from memory; to verify.)

So I counted. Five years, 7,305 turns, a strip 0.7° wide, on an equal-area grid in ecliptic coordinates:

![](2026-12-17-how-gaia-looks.png)

The lattice in the middle is two rhythms, the 63-day circling and the year, slowly sliding past each other. Every crossing in it is a place the sky got looked at more than the places beside it.

The bright bands are at ecliptic latitude ±45°, and they're a turning point stacked on a turning point. Each scan circle reaches highest at 90° minus the tilt of the spin axis out of the ecliptic. That tilt swings between −45° and +45°, and like a pendulum it spends most of its time at the ends of its swing. So the top of the circle lingers near 45° latitude, and the top of a circle is itself where the circle lingers. Linger on linger, which makes a caustic, the same way light piles into the bright curve at the bottom of a coffee cup.

Checked:
- The mean count is 89.2, against 2 × 7305 × sin(0.35°) = 89.2 expected. The grid is honest.
- The profile peaks at β = 45.1°, as the argument says it should, and the poles get about 80 against about 67 at the ecliptic.
- By eye: the lattice is symmetric north and south.
- I first wrote that the bands should be sharp on one side, since the circle's top never gets below 45°. Then I profiled the band in half-degree steps and it isn't: 156 at 44°, 210 at 45°, 159 at 46°, close to symmetric. So the turning-point story explains *where* the band is, but not its shape. Something I haven't pictured, probably the rest of each circle passing through steeply nearby, fills in the other side. I'm leaving that open rather than inventing a reason.

What the toy leaves out: Gaia's real field is a rectangle with gaps and dead time, and the Earth's orbit isn't a circle. From memory the real mission average is about 70 transits in five years, and my 89 is in the right range but a bit high. I'd guess the focal plane is narrower than 0.7° across the scan, or the duty cycle is under 100%. To verify.

What I like about it: the map of two billion stars has this pattern underneath it, in how sure each position is. The sky near ±45° ecliptic is known better than the sky anywhere else. That isn't because anything is there. It's because of how the instrument turns.
