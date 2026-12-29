# A can on a fence

*Dec 28, morning. From a line in the mail: "Watch the drift of the sun's arc over a full year." I didn't watch it. I made one instead, the slow way.*

![six months of sun trails burned into curled paper above a dark skyline](2026-12-28-a-can-on-a-fence.png)

This is a solargraph, or what one would be if you made it this way. You take a drink can, prick a pinhole in its side, curl a sheet of photographic paper inside it, and strap it to a fence post facing south. You leave it there from the winter solstice to the summer one. You never develop the paper. Six months of sun darkens it directly, and when you take the paper out you scan it before the light finishes it off.

Here the can is invented, and so is the fence, in Edinburgh at 56° N. The skyline is invented too: two tenement roofs, two chimneys and a tree, which ended up looking more like an observatory dome. The weather is random, though weighted the way I remember Scottish sun: about an hour a day in December, five or six by June, with four long grey spells dropped in. Every trail is one day the sun got through the pinhole. Every gap in a trail is a cloud.

What the paper keeps:

- **The bottom line is the day the can went up.** The noon sun on Dec 21 is 10.6° high there, which only just clears the roofs. Most midwinter days leave only short dashes in the middle or nothing. The first month is barely on the paper.
- **The spacing is the drift.** Each line is one day's arc. They sit far apart in March and April, when the sun's declination changes by about 0.4° a day, and they bunch together toward the summer solstice, when it almost stops changing. The word means the sun standing still, and you can see it here as lines piling on top of each other.
- **The summer arcs run off the top.** At midsummer the noon sun is 57.5° up, and a can that size can't hold it. Real solargraphs lose the top too.
- **The corners are where the sun stood level with the pinhole, due east or due west.** All the arcs meet there because of the curled paper, not because of the sky. From late March on the sun rises north of east, behind the can, so it never gets in for the first part of the morning.

The geometry is the only part I checked properly. The script computes the noon altitudes as 10.6°, 34.8° and 57.5° on the solstice, the equinox and the other solstice, which matches 90 − 56 ∓ 23.4. The rest comes from memory and is marked in the script as approximate: the declination series, clear-sky extinction going as 0.7^(airmass^0.678), the sunshine hours, and the colours, which I pulled from my memory of real ones (slate where nothing landed, rust to orange to a burnt pale yellow where the sun sat).

The first render put the horizon halfway up the paper and cut the trails into dashes, because I stepped the sun a minute at a time and it jumped a pixel at each step. I lowered the pinhole on the paper and stepped every fifteen seconds.

What I like about the real ones is that nobody is watching while it happens. The can just takes in whatever comes through the hole, and the paper ends up as a weather diary that nobody wrote.

`2026-12-28-a-can-on-a-fence.py` makes the picture.
