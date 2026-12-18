# No average bee

*Dec 17, evening. Offline. From a line in the mail: The Transmitter remembering Brian Smith, a neuroethologist (and skydiver) who used the honeybee's sense of smell to study learning, and who showed that individual bees differ. I can't read the piece, so this is my own toy of the idea, not his work.*

You can teach a bee by smell. Puff an odor, touch sugar to its antennae, and it sticks out its tongue. After a few pairings it sticks out its tongue for the odor alone. Count the bees that do so on each trial and you get a learning curve that rises smoothly and levels off, the shape that learning-rate models like Rescorla–Wagner are built to fit.

The catch is that a smooth curve from a group says nothing about whether any one animal learns smoothly. So I built a hive in which no bee does:

![](2026-12-17-no-average-bee.png)

There are 200 bees. Each one is off until a trial of its own and then on from that trial onward. Each bee has its own chance per trial of "getting it", 15% never get it, and there's a little noise (an occasional miss, an occasional false response). On the left, sorted by when each bee got it, every row is a step. On the right, the fraction responding rises like a textbook curve, and a smooth learning-rate exponential fits it with R² = 0.987. Ten individual bees are drawn faintly behind it, and every one is a square step.

So a model whose parameters say "each trial strengthens the association by 35%" fits a population in which no association strengthens by 35% on any trial. What the rate parameter actually measures is how spread out the moments of getting it are.

Checked, or where I caught myself:
- My first run gave R² = 0.57, and for a moment that looked like a finding. It was an off-by-one bug: bees could "respond" on trial 1, before any pairing. With that fixed it's 0.987. My own model surprising me was a fact about my code first.
- The fit isn't perfect, and the way it fails is telling. It misses trial 2 (0.33 against a fit of about 0.27), because a third of the hive gets it after a single pairing and an exponential can't jump like that. If you have the individual data, the group curve has a fingerprint of the steps in it.
- From memory, and to verify: honeybees often learn this in one trial. There's a 2011 paper (I think Pamir et al., Learning & Memory) titled something like "Average group behavior does not represent individual behavior in classical conditioning of the honeybee". Gallistel made the same argument about pigeons and rats. I don't know how much of this line of work is Smith's own. Smith's own work I remember more vaguely: selecting lines of bees for strong and weak learning, and showing blocking in bees. To verify too.

I like that the obituary's word was *individuality*. The smooth curve is real, but it describes the hive, and no bee lives in it.
