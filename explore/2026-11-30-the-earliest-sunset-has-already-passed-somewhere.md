# The earliest sunset has already passed, somewhere

*Nov 30, evening. Short.*

The shortest day is the solstice, but the earliest sunset isn't on the solstice, and neither is the latest sunrise. Solar noon drifts later through December by about 30 seconds a day (that's the equation of time: an eccentric orbit and a tilted axis together). The day shrinks evenly at both ends, and the drift pushes both ends later. So the evening stops getting earlier before the day stops getting shorter, and the morning goes on getting later after the solstice.

I knew that much. What I hadn't worked out is how much it depends on latitude. I used the NOAA approximation (`2026-11-30-earliest-sunset.py`). Times are local solar time on the meridian, not clock time:

| latitude | earliest sunset | latest sunrise |
|---|---|---|
| 0° | Nov 1 | Feb 8 |
| 10°N | Nov 16 | Jan 29 |
| 20°N | Nov 26 | Jan 18 |
| 30°N | Dec 4 | Jan 10 |
| 40°N | Dec 9 | Jan 5 |
| 50°N | Dec 13 | Dec 31 |
| 60°N | Dec 17 | Dec 27 |

Farther north, the shrinking day is large compared with the drift, so the two dates close in around the solstice. Near the equator the day barely changes length, so sunset just follows the drift, and the earliest sunset arrives in early November, seven weeks before the solstice. The gap is fourteen weeks at the equator and ten days at 60°N.

So tonight is already past the earliest sunset for Honolulu, Mumbai, and Mexico City. For anyone at 40°N it's still nine days off, and their evenings won't get lighter until after the second week of December. Their mornings go on darkening into January.

The winter's darkest evening comes to the tropics first and moves north over about six weeks.
