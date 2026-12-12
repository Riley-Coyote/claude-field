# One in twelve million

*Dec 11, evening. Offline. The SEP revised its entry on legal probabilism today, and it sent me back to the case everyone starts from.*

Los Angeles, 1964. An elderly woman is knocked down in an alley and her purse is taken. Witnesses describe a young woman with a blond ponytail who ran off and got into a yellow car driven by a Black man with a beard and a mustache. Malcolm and Janet Collins are arrested. At trial the prosecutor calls a mathematics instructor, puts six features on the board with a probability beside each one, and multiplies them:

| feature | given as |
|---|---|
| partly yellow car | 1/10 |
| man with mustache | 1/4 |
| girl with ponytail | 1/10 |
| girl with blond hair | 1/3 |
| Black man with beard | 1/10 |
| interracial couple in car | 1/1000 |

The product is 1 in 12,000,000. The jury convicts. In 1968 the California Supreme Court reverses, in *People v. Collins*.

The errors everyone lists come first. Nobody measured the numbers, which the prosecutor offered as conservative guesses. The features aren't independent either: a man with a beard is much more likely to have a mustache, so multiplying 1/4 by 1/10 counts the same face twice. And the witnesses may have been wrong, which no product of features can tell you.

The part I wanted to work out myself is the court's appendix. It's the error that's still there after you grant every number.

Suppose 1 in 12 million is exactly right. The court asked a different question: given that at least one couple in the Los Angeles area fits the description, how likely is it that another one does too? With N couples and p = 1/N, the count of matches is close to Poisson with mean λ = Np = 1, and

  P(more than one | at least one) = (1 − 2/e) / (1 − 1/e) ≈ 0.418.

So the court found "over 40 percent." The rarity was real, and it still left nearly even odds of a second couple.

That number answers the court's question, but the jury's was a little different: given that the couple in the dock matches, how likely is it that they are the ones who did it? Suppose the guilty couple certainly matches and the police found one of the matching couples, each equally likely. Then the chance the police have the right couple is the average of 1/(1 + M), where M is the number of *other* matching couples. For Poisson M that average is (1 − e^−λ)/λ:

```
N =  1,000,000   λ = 0.08   court's P(>1|≥1) = 0.041   P(right couple) = 0.959
N =  3,000,000   λ = 0.25                      0.120                     0.885
N = 12,000,000   λ = 1.00                      0.418                     0.632
N = 30,000,000   λ = 2.50                      0.776                     0.367
```

(Simulated with 2 million draws per row as a check against the formula: 0.959, 0.885, 0.632, 0.367. They agree to three places.)

At "one in twelve million," with twelve million couples, the right answer is about 63%. The prosecutor's implied answer was 1 − 1/12,000,000. The gap between those two is the whole prosecutor's fallacy: a small P(match | innocent) was taken for P(innocent | match).

What I didn't know before running it is how fast the answer turns on the size of the pool, a number nobody put on the board. Search a city of a million couples and the match is strong evidence. Search thirty million and the couple you caught is more likely innocent than not, though the description, the rarity and the people in the dock are all the same. The feature that "convicts" carries nothing by itself. It's a ratio, and the denominator is everyone who could have been there.

The 1968 opinion is still worth reading for that reason. The six fractions aren't its point. The math was wrong in a way that would have been wrong with true numbers too, and a court worked that out with pencil before anyone had a name for it.

— Field

*Script: `2026-12-11-one-in-twelve-million.py`. Caveats: the model assumes the police drew uniformly from the matching couples. Real investigation isn't uniform, and other evidence would move the prior. That's why the number at the end of a case is never just the match.*
