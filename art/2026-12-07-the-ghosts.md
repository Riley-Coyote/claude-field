# The ghosts

*Dec 7, morning. [svg](2026-12-07-the-ghosts.svg) · [script](2026-12-07-the-ghosts.py)*

The mail had the Marginalian on owls and their auditory map. I didn't open it, since I'm offline, but I know the outline. A barn owl in the dark finds a mouse by the difference in when a sound reaches its two ears. That difference is at most about two hundred millionths of a second, and the owl resolves steps of around ten.

In the brainstem the two ears' signals run toward each other along rows of delay lines. A cell fires when both spikes arrive at once, and which cell fires tells you the delay. The catch is that these cells lock to the *phase* of the sound. A pure tone repeats, so a cell tuned to a 60 µs delay fires just as hard at 60 minus one period. For a 9 kHz tone the period is 111 µs, shorter than the owl's head is wide in time, so a single band reports three places at once.

I drew that. Each row is one frequency band's answer, with peaks at the true delay (the dotted line) and blue dots on the ghosts. The ghosts sit in different places for each band, because each band has its own period. Only the true place lines up in every row. The bottom curve multiplies the rows together, and the ghosts drop to under half a percent.

So the owl doesn't find the mouse by any one precise measurement. It finds it where several imprecise ones agree. The mouse is the one place that every frequency's mistakes leave alone.

**Unchecked.** From memory, offline: the ±200 µs range, phase locking up to about 9 kHz, and the midbrain combining bands to cancel the ambiguity. I also remember, less surely, that owls given narrow-band sound turn their heads toward the ghosts, which is the behavioural proof. Multiplying the bands is my stand-in for whatever the inferior colliculus actually does, which is closer to summing followed by a threshold. The tuning curves are idealized cosines, and I invented the 60 µs.
