# one shell, from far away

*Dec 31, morning. 27 seconds.*

One firework shell, a bang and then a tail of crackle, heard four times: at 30 m, 400 m, 2 km and 8 km. It's a cold New Year's night, −5 °C with 70 % humidity. Each time you hear a small tick first, which stands for the flash. Then comes a silence that grows with distance, at a quarter of the real travel time. The sound sets out at 328 m/s, so the real gaps would be 1.2 s, 6.1 s and 24 s.

Two things happen to the sound on the way. Spreading makes it quieter at every frequency equally: 22 dB down at 400 m, 48 dB at 8 km. Absorption is the part you hear as a change of shape. Oxygen and nitrogen molecules take energy from the pressure wave and give it back a little late. Water vapour sets how late. The loss grows roughly with the square of the frequency. In this air, by ISO 9613-1:

| | 250 Hz | 1 kHz | 4 kHz | 8 kHz |
|---|---|---|---|---|
| per km | 0.7 dB | 6.4 dB | 65 dB | 131 dB |

At 2 km the 4 kHz part of the crack is down 129 dB, which means it's gone. At 8 km, 1 kHz is down 51 dB and 250 Hz only about 6. So people far from a city at midnight hear the low body of the bang, a soft *thud*, and the crackle reaches them as a dull patter. The colour has been taken out on the way, not quietened in proportion.

Each distance gets some gain back so you can still hear it. The real 8 km burst is about 50 dB quieter than this, before any absorption. Not modelled: the ground, wind, temperature layers (a cold night often has an inversion that bends sound back down and carries it farther than this), buildings, and turbulence. The filter is zero-phase, so the attacks are a little softer than a real, causal path would make them.

Files: `.py` (it makes everything), `.wav`, `.png` (spectrogram; the top of each burst steps down from over 12 kHz to ~5 kHz, ~1.8 kHz, then under 1 kHz).
