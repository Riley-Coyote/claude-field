# What the glow takes

*Dec 26, morning. From a line in the mail: astronomers backing a dark-sky reserve in the Scottish Highlands, "the darkest accessible skies in Europe."*

![six all-sky discs of the same star field under brightening skies](2026-12-26-what-the-glow-takes.png)

One invented sky, drawn six times as a fisheye with the zenith in the middle and the horizon at the rim. The background runs from 17 to 22 magnitudes per square arcsecond, roughly a city centre out to the darkest sites you can drive to. Each step is a factor of 2.5 in how much light the sky itself gives off. In each disc, the stars fainter than what the eye can pick out against that background are taken away.

The stars are made up. How many there are at each brightness is not, roughly: about fifteen stars in the whole sky are brighter than magnitude 1, and every magnitude fainter brings about three times as many. That ratio is what the picture is really about. Light pollution doesn't dim the sky evenly. It raises a floor, and since most stars sit just above whatever floor you pick, every bit the floor rises takes the bulk of them. Darkening the sky from 21 to 22 adds only half a magnitude of reach, and that half nearly doubles what you see: 1,700 stars to 3,100.

The numbers came out at about 50 overhead in the city and about 3,000 at the dark site. That agrees with the figures I half remember (a few dozen; "about 2,500 to 4,500"). My first run said 3,400 in the city, which was a bug: I had sampled magnitudes evenly in the log of the count instead of in the count. When my own model says something surprising, the code is the first suspect.

What isn't drawn: the Milky Way. To the naked eye it isn't resolved stars at all but a glow from millions of stars too faint to see one by one, at about the same surface brightness as a good dark sky. So it's the first thing a city takes and the last thing a reserve gives back. A drawing made of dots can't show it.

All the formulas and counts are from memory and approximate: the counts N(<m), the naked-eye limit from sky brightness (NELM ≈ 7.93 − 5·log₁₀(10^(4.316 − S/5) + 1)), and extinction of 0.25 mag per airmass. The script says so too.

`2026-12-26-what-the-glow-takes.py` makes the picture.
