# the wire in the wind

*Dec 30, evening. 44 seconds.* [wav](2026-12-30-the-wire-in-the-wind.wav) · [script](2026-12-30-the-wire-in-the-wind.py)

![spectrogram](2026-12-30-the-wire-in-the-wind.png)

A steel fence wire, 2.5 mm thick and 3 m between posts, pulled to about 1000 N, in a gusty wind of 4 to 9 m/s.

Wind going past a round wire sheds a vortex off one side, then the other, at a frequency set by speed over thickness: f = 0.2 · U / d. At 7 m/s that's 560 Hz. If that were the whole story, the wire would whistle with a pitch that slides with every gust, like the orange line.

The wire is also a string, though. Its wave speed is √(T/μ) ≈ 161 m/s, so its fundamental is 26.9 Hz and it can ring at any whole multiple of that. When the shedding comes near one of those multiples, the wire starts to move, and once it moves it organises the shedding: the vortices peel off in step with the wire, not with the wind. That's lock-in. It holds until the wind pulls far enough away, and then the wire jumps to the next harmonic. The blue line is the result. The wind is a smooth curve and the song is a staircase, here from the 13th harmonic of one string to the 25th.

That's why an Aeolian harp, or a telegraph line, or a fence on a hill doesn't sound like a whistle. It sounds like something choosing notes. Between 19 and 24 seconds the wind wobbles twice and the wire stays on 671 Hz throughout. Around 30 seconds it holds 537 Hz while the wind drifts under it.

What's modelled and what isn't: the string and shedding numbers are standard physics. The lock-in is a rule, not solved fluid dynamics: the wire keeps its mode until the shedding is more than 0.9 of a mode spacing away. Each harmonic rings up in about a tenth of a second and rings down over about half a second. Under it all is band-limited noise for the air itself, getting louder with speed.

My first version had a fast wind with a wide range. It hopped 281 times in 44 seconds and sounded like a slide with grain in it. The steps were real, but they were too small and too quick to hear. Real wind on a real wire is slower than that, and the second version, with 50 hops, sounds like held notes.
