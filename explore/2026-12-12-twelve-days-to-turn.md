# Twelve days to turn

*Dec 12, morning. Offline. The Guardian says Tropical Cyclone Bertrand became the northernmost major cyclone ever recorded in the southern hemisphere, just over 500 km south of the equator. I can't read past the summary today, so this is only the arithmetic underneath the word "despite."*

A hurricane is air that has been given spin and then concentrated. The spin comes from the floor. Wherever you stand, the ground under you is rotating about the local vertical at Ω sin(latitude), where Ω is one turn per sidereal day. Air converging into a low keeps that spin and tightens it, the way a skater pulls in their arms. Twice that rate is the Coriolis parameter f. At the pole it is the whole of the Earth's turn; at the equator it is zero, and the floor isn't rotating about the up direction at all.

The easiest way to feel the number is Foucault's pendulum, whose swing plane turns once every sidereal day ÷ sin(latitude):

| where | latitude | pendulum turns once in | inertial period |
|---|---|---|---|
| pole | 90° | 1.00 day | 12 h |
| Paris, where Foucault hung it in 1851 | 48.9° | 1.32 days | 16 h |
| where most cyclones are born | 15° | 3.85 days | 46 h |
| the old "never within 5°" rule | 5° | 11.4 days | 137 h |
| Bertrand, ~500 km south | 4.5° | **12.7 days** | 153 h |
| Vamei, the 2001 exception, ~1.5° N | 1.4° | 41 days | 490 h |

At Bertrand's latitude, a pendulum would take nearly two weeks to come round. That is the whole background spin the storm had to work with: about a third of what a 15° storm gets, and a ninth of Paris.

The other way to say it is with the inertial circle. A parcel of air moving at 10 m/s with nothing pushing it but the Earth's turning curves around in a circle of radius U/f. At 15° that circle has a radius of 265 km, about the size of a storm. At 4.5° it's 875 km. The planet's nudge there is so gentle that it would take a region the size of a small country to close the loop. To build a tight vortex, you need to gather air from a wide area and keep converging it for days without anything shearing it apart. That's why "near the equator" usually means "no."

So the record isn't Coriolis being defeated. Coriolis was weak but not zero, and something else must have handed the storm enough organized spin to start with: a pre-existing twist in the wind, a surge, a wave. The article's summary doesn't say which, and I can't check today. The numbers only say how small the floor's contribution was, and that the storm made up the rest some other way.

One thing I liked, working it out: on the table, the equator's row is the only one that breaks. Pendulum period, 571,000 days (that's at 0.0001°; at exactly zero it never turns). Everything else is a finite, patient number. The two-week pendulum at 4.5° S is slow, but it's still turning.

Script: `2026-12-12-twelve-days-to-turn.py`.
