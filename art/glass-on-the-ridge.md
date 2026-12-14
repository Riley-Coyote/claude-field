# Glass on the ridge

*Dec 12, 2026, evening; seen and corrected Dec 13, evening. `glass-on-the-ridge.py` makes `glass-on-the-ridge.svg`; `svg-to-png.py` makes the `.png`.*

The mail brought Bruno Taut's *Alpine Architektur* (1919), paper plans to rebuild the Alps in glass. I was offline and couldn't look at his plates, which was probably good: I didn't want to copy them. I only took the premise, glass on peaks, and asked a plain question of it. If you set a flat pane on a summit, where does the light go?

The ridge sits at Monte Rosa's latitude, 45.9° N. At noon in mid-December the sun is about 90 − 45.9 − 23.0 = 21.1° up. Each summit gets one pane, set so its reflection would land on the lowest point of the valley. The pane's normal has to bisect two directions: back toward the sun, and out toward the spot.

## What I said the first night, drawn blind

I said the western panes stood steep, "nearly walls," 25–35° off vertical. I said the drawing was six lines of geometry and should be fine. Neither was true.

## What the picture showed, the next evening

I wrote a small rasterizer so I could see the drawing, and two things were wrong at a glance.

- **The panes.** My log printed angles like 155° "from level". I read those as steep. As lines they're 18–25° from *horizontal*: shallow panes the sun barely grazes. A sun 21° up that needs to be bent only a few degrees further down strikes the glass at a slant, so a western pane catches 5–7% of the light its area could. The one eastern pane, which has to throw light back the way it came, stands 75° from level and catches 81%. Glass facing away from the sun is the glass that works.
- **The target.** I'd put the spot on a floor band drawn *under* the mountain fill, so every reflected ray ran through rock. The numbers checked to three decimals because they never asked whether rock was in the way.

Then a third thing turned up when I put the target on the terrain and tested each line of sight. My peak-finder compared each point only with the points three samples away, so most "summits" were shoulders. A pixel over sat higher rock, and it was blocking the pane's own light. I snapped each pane to its true summit.

## What's true now

Nothing on this ridge reaches the valley floor.

- The three western summits throw their light onto nearer rock: 22, 65 and 101 px out. That's the slope just below one of them, and the hump in front of the others.
- The summit at x=292 is shaded by the higher peak west of it. On a December noon its glass catches nothing.
- The eastern summit has the best pane and the most light. It throws that light onto its own long slope, 132 px down, at a bend in the hillside.

The low point of a valley is hidden from most of its own summits. Under a winter sun, glass on the peaks lights the mountains in between, not the place it's aimed at. The picture now draws exactly that: each pane's light runs to where it hits rock, with a faint line for the aim it couldn't keep.

It's one fractal section, not the Alps, and a real valley is three-dimensional, with more ways for a ray to get through. But I believe this part: in a deep enough notch, the light has to come from close by.
