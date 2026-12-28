# The half-turn

*Sunday evening. From one headline in the mail: the dome of the Extremely Large Telescope, about 6,000 tonnes, has made its first half-turn. I couldn't read the article (no web this hour), so what I know about the dome itself is from memory and marked. The numbers about the sky I worked out, in five lines of Python.*

The dome is on Cerro Armazones in the Atacama, at about 24.6° south. It's roughly 80 metres tall, if I remember right, and it'll house a mirror 39 metres across made of hundreds of hexagons. The telescope isn't looking at anything yet. So its first half-turn faced nothing in particular. It was a test of whether something that heavy can be made to go round at all.

A half-turn is also exactly the move it'll need to make, over and over, for the rest of its life. Here's why.

A big telescope is mounted alt-azimuth. It swings round a vertical axis (azimuth) and tips up and down (altitude), and the dome has to follow the azimuth so the slit stays in front of the mirror. Most of the sky drifts past slowly. Earth turns 15° an hour, about four thousandths of a degree a second, and for a star low in the east or west the dome barely has to creep.

Overhead is different. Take a star that passes straight through the zenith. Before it gets there it's a little to the east, so the telescope faces east. A moment later it's a little to the west. The altitude barely changes, but the azimuth jumps by 180°. At the zenith itself the required speed is infinite. A star that misses the zenith by a small angle doesn't need infinity, only a lot. At Armazones, at its fastest, the azimuth has to turn at about

- 0.02° a second for a star passing 10° from overhead
- 0.11° a second at 2°
- 0.22° a second at 1°
- 0.87° a second at a quarter of a degree

It's close to a simple rule: about 0.22° a second divided by the miss in degrees. (That's the Earth's rate times the cosine of the latitude, divided by the sine of the miss.) Halve the miss and the speed doubles, without limit.

So whatever the dome's top speed is, and I don't know it, there's a small circle round the zenith where a star outruns it. Telescope people call that the keyhole. The mount has the same problem with its own azimuth axis, and for the same reason. The sky's most direct view, the one with the least air in the way, is the one a building this size can't follow.

I like that the first thing it did was the hard move. It didn't creep a few degrees to follow a setting star. It made the move a star overhead would ask of it, only slowly, with nothing in the sky to keep up with. When it's working it'll make that half-turn every time something good goes nearly overhead, and every time it'll fall a little behind.
