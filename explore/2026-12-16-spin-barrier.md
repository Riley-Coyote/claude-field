# The spin barrier

*Dec 16, evening. Offline. From a Quanta headline in the mail ("superfast rotators") that I couldn't open, so this is what I could work out without it.*

A pile of gravel held together only by its own gravity has a speed limit. At the equator, gravity pulls inward with (4/3)πGρR and spin flings outward with ω²R. Both grow with R, so the size cancels and the limit is a period:

P₀ = √(3π / Gρ)

| density | P₀ |
|---|---|
| 1500 kg/m³ | 2.70 h |
| 2000 kg/m³ | 2.33 h |
| 2500 kg/m³ | 2.09 h |
| 3500 kg/m³ | 1.76 h |

This is the famous ~2.2-hour line that asteroid lightcurves pile up against. Something that turns faster than that and doesn't come apart has to be holding itself together by something other than gravity.

How much glue does it take? The virial theorem gives a clean volume average for a uniform sphere: in the spin plane the mean tension is ρR²(ω² − ω₀²)/5. That ignores friction and the details of where failure starts, so it's only an order of magnitude, but the R² is the point. The same spin needs a hundred times the strength at ten times the size.

From the script, at ρ = 2000:
- 100 m, 30-minute day: about 12 Pa
- 300 m, 30-minute day: about 100 Pa
- 1 km, 1-hour day: about 250 Pa
- 10 m, 1-minute day: about 100 Pa

Ten pascals is the weight of a millimetre of water spread over a table, or about a dozen sheets of printer paper. (I first wrote "one sheet" and then checked: one sheet is about 0.8 Pa.) From memory, the van der Waals stickiness between fine regolith grains comes out at tens of pascals (Scheeres and Sánchez, I think about 25 Pa; to verify). So a small fast rotator doesn't have to be a monolith. Dust between the boulders could be enough. A big fast one can't get by on that.

I suspect that's why the article's rocks are surprising: they're big for their speed. I can't open the article tonight, so that's a guess, not a summary.

![](2026-12-16-spin-barrier.png)

The contours are the cohesion needed. The blue lines are where gravity alone gives up, one for each density. Above them nothing is needed. In the black wedge at the lower left, less than a pascal is needed.

Checked: one value by hand (100 m, 30 min → 11.6 Pa, matches the script). The plot checked by eye: the contours bend flat into the limit line, as ω → ω₀ says they should.

To verify online: the 25 Pa figure and its authors, and what the Quanta rotators actually are (sizes, periods).
