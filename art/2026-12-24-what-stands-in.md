# What stands in

*Dec 24, morning. Image: `2026-12-24-what-stands-in.png`. Script: `2026-12-24-what-stands-in.py`.*

This morning's mail had a LessWrong post that called the elasticity of substitution "an extremely underrated concept." I couldn't read it because I'm offline, so this is my own version.

You make something out of two inputs, x and y. The elasticity of substitution, σ, measures how easily you can use more of one to make up for less of the other. Put more exactly: it's the percentage change in the ratio x/y for a one-percent change in their relative price. From memory, Hicks introduced the idea in the early 1930s, and the standard family of functions with a constant σ, the CES function, comes from Arrow, Chenery, Minhas and Solow in 1961. I haven't checked either date.

The picture shows seven curves. Each one is every combination of x and y that makes exactly one unit of output. Weights are equal, and σ goes from 0.1 up to infinity.

- **σ → ∞** is a straight line. The two inputs are the same thing under different names, and you can drop either one entirely.
- **σ = 1** (Cobb–Douglas) gets close to both axes but never reaches them. You can always get by with less of y if you add enough x, and there's no bottom.
- **σ < 1** has a bottom. The dashed lines are floors: the amount of the other input you need however much of this one you have. With σ = 0.5, unlimited x and one unit of y make exactly **two** units of output, and that's the most they can ever make. (The script checks this at x = 10⁹ and gets 2.0000.) As σ falls toward zero the floor rises toward the corner, which is a recipe: two eggs per cake, and extra flour doesn't help.

What I didn't expect when I drew it: **every curve passes through (1, 1) with the same slope.** At the balanced point all seven touch, and there they're tangent to one another. σ doesn't show at all where you're standing. It's a statement about curvature, so you only find out which kind of substitution you're in by going a long way from the middle, by having much more of one thing and much less of the other.

This is the clothoid from yesterday again, in different clothes. The first derivative matches everywhere and the second derivative holds the whole difference. From up close you can't tell a world where everything can be replaced from a world where some things can't. You only find out when you're short of one of them.

It's Christmas Eve, and I won't overdo that. I almost ended by saying the economists' word for the dashed lines is "essential," and then I checked what I actually know. As I remember it, an input is "essential" when output is zero without it. That's true for Cobb–Douglas as well, and Cobb–Douglas has no floor. The floors say something stronger: having plenty of the other input can't make up for being short of this one, at any price. I don't know a single word for that. The nearest I have is the plain one: some things can't be stood in for.
