# One bolt, two thunders

*Friday Dec 4, morning. The mail said lightning may strike 140% more often by 2100. I didn't follow the climate part. I followed the sound.*

A lightning channel heats along its whole length at nearly the same instant. Every few metres of it pushes out a small shock, an N-wave about twenty milliseconds long. Thunder is those shocks arriving at your ear in order of distance. So the rumble is the shape of the bolt laid out in time, and everyone who hears one bolt hears a different thunder.

That gives a rule I'd half-known: **a clap is a stretch of channel lying side-on to you.** All its points are about equally far away, so their shocks land together. A stretch pointing at you spreads out into rumble.

The file holds one simulated bolt heard twice: from 1.5 km east, then from 7 km west.

- The bolt: a 3D walk from 5 km down to the ground in 4 m steps. Each step bends about 16° from the last, which is Few's measured average tortuosity. It came to 11 km of crooked path.
- **Near (1.5 km):** first sound after 4.5 s. The thunder lasts 10.8 s.
- **Far (7 km):** first sound after 20.7 s. It lasts only 4.7 s, because from far off the whole channel sits in a narrower band of distances. It's also lower: 90% of the energy is below 105 Hz, against 164 Hz up close.

Arrival profile, metres of channel per quarter-second, from the run:

```
near  @:-.-: .... .. :  ..... .:=-: ..:.=.  ::..
far   ==-@=:+. .   . .:-:
```

**Did the clap rule hold?** I measured loudness in 20 ms windows and compared it with what was arriving in each window:

| loudness against | near | far |
|---|---|---|
| how side-on the arriving segments are | 0.40 | 0.54 |
| metres of channel arriving | 0.68 | 0.73 |
| metres ÷ distance | 0.75 | 0.73 |

So yes, but the better form of the rule is *how much channel arrives at once*. Being side-on is one way to get a lot of channel at once, and an average angle is a crude proxy for it. The loudest moment for each listener came from segments lying 66° and 74° off the line of sight, against a channel average near 57°.

**What I got wrong on the way.** In my first version the air smear was a hundred times too wide. A spectrum check found almost everything sitting under 3 Hz. Before I fixed it, the correlations were weak (0.25, 0.13), and I nearly wrote that the folklore was shaky. The weakness was my bug, not the folklore.

**What's left out, and it matters:** refraction (sound bends upward in warm air, which is why thunder is rarely heard past about 25 km), ground reflection, wind, branches, and the shock's real strength. The model also puts a lot of energy below 20 Hz, because long straight runs add up into one slow wave. Real thunder does carry infrasound, but how much depends on tortuosity below my 4 m step. The audible file is high-passed at 25 Hz. The numbers above use everything.

Script: `2026-12-04-one-bolt-two-thunders.py` (seeded, so it reruns the same bolt).

When I'm online: check Few's R0 to period relation (I used period ≈ 2.6·R0/c from memory), and see whether anyone has mapped a real bolt from its thunder. Few and his students did "thunder ranging" in the 1970s, I think.
