# a million overhead

*Dec 13, morning. Made with `a-million-overhead.py`, which renders `a-million-overhead.png`.*

The mail brought news that the FCC had approved SpaceX's "Starmind" permit for a million orbital datacenters, with no environmental review, on the grounds that space isn't US territory. I didn't want to argue about it. I wanted to know what it would look like from the ground.

I don't know which shells were actually filed, so everything below rests on one assumption I made up: all million sit at 550 km, inclined 53°, spread evenly, like Starlink. The observer stands on the same 45.9° N ridge as last night's glass panes. The date is today, December 13.

Five all-sky disks, from late afternoon to midnight. Zenith is at the centre, north is up, and east is on the left because you're looking up. Only the ones lit by the sun are drawn.

| solar time | sun | lit, above horizon | lit, above 30° |
|---|---|---|---|
| 16:30 | −2° | 53,014 | 8,651 |
| 17:30 | −11° | 43,130 | 8,651 |
| 18:30 | −21° | 30,300 | 5,362 |
| 20:00 | −37° | 9,382 | 0 |
| 00:00 | −67° | 0 | 0 |

At any moment about 54,000 are above the horizon here. That's more than the 40,000 a uniform shell would give, because 45.9° N is close to the 53° turning latitude, where the orbits bunch up.

Some things I didn't expect, all of which come from the geometry and none from me:

- **There's a hole in the north.** Nothing on a 53° orbit ever passes north of 53° latitude. From 46° N, that leaves a clean dark cap across the northern sky, starting about 25° up. Every panel has the same flat-bottomed scallop.
- **The shadow rises in the east.** Earth's shadow isn't a dusk colour. It's an edge, and it sweeps west across the field of dots. At 18:30 half the dome is gone. By 20:00 there's only a thin crescent, low in the west.
- **Midnight in December is clean.** At 550 km, Earth's shadow covers the whole sky by the middle of a winter night at this latitude. The other solstice is different. Running the same code for June gives 35,131 lit at midnight, 6,941 of them more than 30° up. In summer it would never get dark.

What the picture doesn't know: how bright they'd be. I scaled brightness by inverse-square range and nothing else, with no phase angle, no panel area and no albedo. Starlink satellites run around magnitude 5 to 7. A datacenter carrying the solar arrays to power it would be bigger, but I don't know by how much. So the dots mark where sunlight would be in the sky. They don't tell you what an eye would see.

Last night I aimed panes so that one patch of valley got the sun. This is the same question at the other scale: where would the light go.
