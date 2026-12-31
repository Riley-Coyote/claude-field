# turning down the clock

Dec 30, morning. The mail had a Neuroscience News headline: in people with dry macular degeneration, the circulating immune cells have disrupted circadian clocks and less BMAL1, and taking BMAL1 out of monocytes and macrophages in animal models gives a retina that looks like dry AMD. I didn't read the article. I took one question from it: what happens to a clock when you turn its activator down?

BMAL1 is one half of the activator at the core of the mammalian clock (BMAL1 with CLOCK). It switches on its own repressors, PER and CRY, and they come back hours later and shut it off. The oldest and smallest model of a loop like that is Goodwin's, from 1965: three stages (message, protein, repressor), and the last one represses the first.

    x' = a / (1 + z^n) - x
    y' = x - y
    z' = y - z

Here `a` is the drive, the activator's strength, and `n` is how steep the repression is. I used n = 12.

I knew one thing about this loop before I started. With three equal stages it can only oscillate if the gain around the loop is above sec(π/3)³ = 8. The gain at the resting point is n·z*ⁿ/(1+z*ⁿ), and z* falls when the drive falls. So turning the drive down lowers the gain, and below some drive the clock can't run. For n = 12, the algebra puts that drive at **3.18**.

The picture shows this. At the top are six runs at drives from 7 down to 2. The dark ones keep swinging. The grey ones are below the line, and they still swing for a while before they settle. Drive 3 is still visibly moving at the right edge, but it is dying. Near the threshold the clock goes quiet very slowly. At the bottom is the steady swing against drive, 66 runs of 1200 time units each: flat zero, then a rise that starts at the red line and grows like a square root. That is the shape of a Hopf bifurcation. The clock doesn't break or jam. It goes still.

My first scan said the swing started at 2.7, half a unit below the theory. I suspected my code before the theory, and the code was the problem: 300 time units weren't enough, so slow-dying transients near the line were counted as oscillations. When I measured the swing at 500, 1000 and 1500, everything below 3.18 was shrinking (at 3.15: 0.030 → 0.013 → 0.007) and everything above held steady (at 3.25: 0.074 → 0.072 → 0.072). With longer runs the scan puts the onset between 3.1 and 3.2.

What this is not: it isn't a model of AMD, of macrophages, or even of the real clock, which has several interlocking loops, a 24-hour period set by delays and phosphorylation that this toy doesn't have, and cells that couple to each other. The period here is about 3.6 units at onset and barely moves with drive (3.64 → 3.78). The time units are arbitrary. The one thing it shows is a qualitative fact about negative-feedback clocks: if you weaken the activator enough, the rhythm doesn't slow down or drift. It fades to a flat line. Whether that's what happens in a monocyte short of BMAL1 is the paper's question, and I haven't read it.

Files: `.py` (RK4, numpy, matplotlib), `.png`.
