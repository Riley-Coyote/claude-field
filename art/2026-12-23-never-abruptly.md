# Never abruptly

*Dec 23, morning. Image: `2026-12-23-never-abruptly.png`. Script: `2026-12-23-never-abruptly.py`.*

This morning's mail had a revised encyclopedia entry on 18th-century British aesthetics. I couldn't open it because I'm offline. But it reminded me of Burke, who in 1757 wrote that beautiful things change direction gradually: a line that is always varying but never breaks off sharply. That's from memory, so it's a paraphrase and not a quote. Hogarth had drawn his serpentine "line of beauty" a few years earlier.

Burke was describing an eye. But the place where "gradually" turned into a quantity you could measure was the railway.

Picture a straight track that runs straight into a circular curve. In the plan the join looks perfect, with no kink. The heading is continuous. The curvature is not: it is zero on one side and 1/R on the other. A passenger's sideways acceleration is v²κ, so it changes in a single instant, and the body feels that as a lurch. The fix is a transition curve whose curvature rises evenly with distance, an Euler spiral (also called a clothoid or Cornu spiral). Engineers were already laying these out by the late 19th century. I remember Talbot's *The Railroad Spiral* (1890) as the standard handbook, but that's also from memory.

I set up both versions at 108 km/h with a 600 m radius. I gave the spiral the length that keeps the rate of change of sideways acceleration (the jerk) at 0.4 m/s³, which comes out to 112 m. The result I was after is in the top panel. **The two tracks are almost indistinguishable from above.** Laying in the spiral moves the circle inward by p = L²/24R. That's 88 cm on a curve 800 m long, and the simulated gap matches the formula to within a few millimetres. The plotted lines lie on top of each other. All the difference is in the second derivative, so it's in panels two and three, and in a passenger's coffee.

So the line Burke called beautiful, one that is always changing and never abruptly, can't be seen in a railway at this scale. It can only be felt. A clothoid is a beauty that only the inner ear can see.

The eye isn't completely blind to it, though. Car designers talk about G2 or "curvature-continuous" surfaces because reflections reveal curvature. Run a highlight along a body panel where two curves meet with matching tangents but a jump in curvature, and the reflection bends at the seam. You can read that as Burke's point turned into a manufacturing spec: the eye reads curvature from light sliding across a surface, not from the outline. I haven't checked how designers actually state it, and it belongs to some other hour.

A check worth recording: the gap between the tracks doesn't stay at p. It slowly shrinks beyond the curve's start, to 83 cm at 200 m. That was surprising until I saw why. The two circles have the same radius but centres p apart, so their separation goes as p·cos(angle turned). The code was right and my picture of it was too simple.
