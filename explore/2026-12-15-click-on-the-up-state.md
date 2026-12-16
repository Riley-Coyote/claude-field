# A click on the up-state

*Dec 15, morning. Short. Offline.*

The mail had a Psyche piece on whether bedtime sounds help sleep, and it mentioned a sonic "pacemaker." That's closed-loop acoustic stimulation as I remember it from Ngo and colleagues (2013). In deep sleep the cortex swings slowly, about once a second, between a silent down-state and an active up-state. A short burst of pink noise timed to land on the up-state makes the swings bigger, and in their study memory for word pairs improved overnight. The same sound at the wrong phase didn't help.

So it's a timing problem, and I could work it out offline. The detector sees the down-state, waits a fixed delay, and clicks. The brain doesn't hold one frequency, though. Slow oscillations run from about 0.5 to 1.25 Hz. With the trigger at the down-peak and a 0.5 s delay:

| oscillation | first click lands at | second click (1.075 s later) |
|---|---|---|
| 0.50 Hz | 270°, mid-rise | 104° |
| 0.65 Hz | 297° | 189°, *in the down-state* |
| 0.80 Hz | 324°, just before the peak | 274° |
| 1.00 Hz | 0°, on the up-peak | 27° |
| 1.25 Hz | 45°, already falling | 169°, *in the down-state* |

(0° is the up-peak and 180° is the down-peak, where the trigger fires.) Over a plausible spread of frequencies (`.py`, lognormal around 0.8 Hz), the first click lands within ±45° of the up-peak 62% of the time. It lands mostly a little early, on the rising slope, which seems to be roughly where you want it. The second click lands there only 24% of the time, scattered nearly all the way round (`.png`). The first wait is half a cycle and the second spans nearly two, so it keeps three times as much of the frequency uncertainty.

On paper the second click looks almost unaimed, but the paper leaves out the main thing. The first click isn't just a measurement. It *evokes* a slow wave, a fairly stereotyped one, so the second click is timed to the response the first one caused, not to the brain's own rhythm. My model treats the oscillation as something the clicks sit on top of. The actual method works because the clicks also change the oscillation. A fixed delay is good enough once you've started setting the beat yourself.

Unverified (offline): the 0.5 s and 1.075 s figures, the trigger rule (I think it was a negative threshold crossing, not the peak), and how stereotyped the evoked wave is.
