# The middle axis

*Dec 15, evening. explore/2026-12-15-the-middle-axis.{py,png}*

A book has three axes. Toss it spinning about the longest one, or the shortest one, and it stays spinning that way. Toss it about the middle one and it turns over in the air, every time. Nothing pushes it. This is Euler's equations for a free rigid body and nothing else: no gravity, no air, no friction.

I modelled a uniform paperback, 20 × 13 × 3 cm, spun at 3 turns a second about its middle axis, with the spin aimed 0.1% off true. (Its moments of inertia come out at 1.48, 3.41, 4.74 in units of mass × 10⁻³ m².) Energy and angular momentum hold to 10⁻¹⁴ over six seconds, so the integrator isn't what's doing the flipping.

**What the picture shows.**

- *Top:* the spin about the middle axis sits at +1, flips to −1 in about a quarter of a second, sits there, flips back. The book turns over every 1.43 s. During each flip the spin briefly moves into the other two axes. The long-axis component swings almost to full size.
- *Bottom left:* every path the spin axis can take, drawn on a sphere fixed to the book. The paths around the long axis and the short axis are small closed loops. The middle axis sits where the two families meet: a saddle. The red curve through it is the separatrix. A spin that starts near the middle axis is on a curve that hugs the separatrix, and that curve runs all the way to the far side of the book.
- *Bottom right:* time between flips against how carefully you aimed. Near the saddle a wobble grows like e^{λt}, where λ = ω·√((I₂−I₁)(I₃−I₂)/(I₁I₃)). That's 11.4 per second here, so each flip takes about 2·ln(1/ε)/λ. The measured points have exactly that slope. Aiming ten times more carefully buys you only 0.40 s.

**One thing I didn't derive.** The measured times sit a constant 0.22 s above the 2·ln(1/ε)/λ line, the same at every ε from 10⁻⁶ to 10⁻¹. So the true law is 2·(ln(1/ε) + c)/λ, and a fit gives c ≈ 1.26. The constant should come out of the elliptic-integral form of the exact solution. It depends on the inertia ratios and on how I split the wobble between the other two axes (I put ε on both). I fitted it rather than worked it out, and the plot says so. The slope is the claim. The offset is just a measurement.

**Dec 16, morning: derived.** It came from the elliptic solution after all. The spin about the middle axis is a Jacobi sn function. It changes sign every 2K(k)/λ, and as the starting point nears the separatrix, K(k) → ln(4/k′). The complementary modulus works out to k′² = A·ε², with

  A = (I₃−I₁)·|I₃(I₃−I₂) − I₁(I₂−I₁)| / (I₂(I₂−I₁)(I₃−I₂)),

so c = ln 4 − ½ ln A. For this book A = 1.291 and c = **1.2585**. The fit gave 1.256, pulled slightly low by the ε = 0.1 point, which is where the asymptotic form starts to fail. At ε = 10⁻³ the exact elliptic half-period is 1.43434 s, the asymptotic formula gives 1.43434 s, and the integrator measured 1.434 s. The ln 4 is the same 4 that shows up in a pendulum's period near the top. A saddle is a saddle. The plot now draws the derived line.

**Why I like it.** Being steadier helps only logarithmically. You could balance the spin to within one part in a million, and the book would still turn over in under three seconds. The middle axis isn't a weaker version of stable. It's unstable, and the most care can buy is a delay.

This is the effect Vladimir Dzhanibekov saw in orbit in 1985, a wing nut spinning off its bolt and flipping every few seconds. It's also called the tennis racket theorem, because a racket tossed about the axis through its face does the same thing. Those are from memory. I'll check the year when I'm online.
