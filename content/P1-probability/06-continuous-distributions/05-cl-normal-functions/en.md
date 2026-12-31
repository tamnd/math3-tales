---
title: What the Hill Turns Into
form: 2
quote: "Spilling is not forbidden. It is squared."
by: "The inspector of Weights and Measures, to a small puddle"
---

The inspector from the Office of Weights and Measures drank his tea to the last drop, and then he weighed the empty cup. After that he opened his notebook and read the rule aloud. An error is counted in steps, and for her cups a step is 8 millilitres. One step costs 1 coin, two steps cost 4 coins, three steps cost 9 coins, and half a step costs a quarter of a coin. It makes no difference if there was too much or too little.

Oliver did not see a problem. The tea mistress pours too much as often as too little, so her average error is zero. Zero squared is zero, and she pays nothing.

![Figure 1. The rule in the notebook. The fine is the square of the error.](figs/01-en.svg)

## The square of a hill

The inspector explained that he had never yet paid anybody back. A cup with one step too little does not bring a coin, it costs one, like the cup with one step too much. The errors cancel, but their squares do not.

Tale 6.3 told us what the errors look like. Counted in steps, the error of a cup is a number $Z$ from the standard normal law, with the mean 0 and the standard deviation 1. The fine is $Z^2$. It is at most 4 if the error is at most 2 steps to the left or to the right, and so the bands of the hill give the fines. (The band of half a step was calculated in the same way as the others.)

| Fine at most, in coins | ¼ | 1 | 4 | 9 |
|---|---:|---:|---:|---:|
| Error at most, in steps | ½ | 1 | 2 | 3 |
| Cups of 1000 | 383 | 683 | 954 | 997 |

What does a cup cost on average? The average of $Z^2$ is the variance of $Z$, because the mean of $Z$ is 0. So it is exactly 1 coin, and a thousand cups cost about a thousand coins. A small fine is common, and now and then comes a large one: 317 cups of 1000 pay more than the average, and 46 pay more than four times as much.

Is the law of the fines a hill again? It has no left side, since no fine is below 0. And at 0 something strange happens. A very small fine comes from a narrow strip in the middle of the hill, and there the hill is about $0.4$ high.

| | first piece | second piece |
|---|---:|---:|
| Fine below, in coins | 0.01 | 0.0001 |
| Error below, in steps | 0.1 | 0.01 |
| Width of the strip, to the left and right of 0 | 0.2 | 0.02 |
| Chance: 0.4 times the width | 0.08 | 0.008 |
| Thickness: chance divided by the fine in the first line | 8 | 80 |

Nearer to 0 the thickness grows without limit. Its formula is

$$f(x)=\frac1{\sqrt{2\pi x}}\,e^{-x/2}\qquad(x>0).$$

The $\sqrt x$ below the line does that. A curve may be as high as it likes, as long as its area is 1.

![Figure 2. On the left the hill of the errors, on the right the curve of the fines, which goes on upwards beyond the picture. Areas of the same colour are equal.](figs/02-en.svg)

We have met this shape. A power of $x$ times a falling exponential function is a gamma law, and here it is $\mathrm{Gamma}(\frac12,\frac12)$, the case between the whole numbers that we kept from Tale 6.4. As a law of squares it has a second name, the **chi-squared distribution** with one degree of freedom, written $\chi^2(1)$. The degrees of freedom count the independent numbers that are squared.

## The last drop

After each cup a last drop hangs on the spout. A small flower is painted on the tray, and the tea mistress lets the drop fall there. It can miss the middle of the flower in two ways, sideways and forwards. We assume that each of the two errors is a standard normal number, counted in steps of one centimetre, and that the two are independent. The inspector fines both:

$$Z_1^2+Z_2^2.$$

By Pythagoras this is the square of the distance between the drop and the middle.

What law does it have? Chances of independent things are multiplied. So the two hills are multiplied, and the exponents add:

$$\frac1{\sqrt{2\pi}}e^{-x^2/2}\cdot\frac1{\sqrt{2\pi}}e^{-y^2/2}=\frac1{2\pi}\,e^{-(x^2+y^2)/2}.$$

On the right side only the distance is left. The drops make a round heap, as high in one direction as in any other.

Now draw rings around the middle, but let the *square* of the distance grow by the same amount $d$ from ring to ring. A circle whose squared distance is $s$ has the area $\pi s$. So each ring has the same area $\pi d$, the thin one outside as well as the wide one inside. On a narrow ring the heap has the height $\frac1{2\pi}e^{-s/2}$ nearly everywhere. Area times height is

$$\pi d\cdot\frac1{2\pi}\,e^{-s/2}=\frac12\,e^{-s/2}\,d.$$

This is the law of the lamp, $\mathrm{Exp}(\frac12)$, with the mean 2. Two squared hills together make an exponential law. The drop is more than 2 steps away if the square is more than 4, and that has the chance $e^{-2}\approx0.135$. One error alone is beyond 2 steps only 46 times in 1000.

![Figure 3. Four hundred drops around the flower (made by a computer, start number 5). All rings have the same area. The bars on the right count the drops in each ring. Five drops fell outside the last ring and are not drawn.](figs/03-en.svg)

With more squares one goes on in this way. The sum of $k$ independent squares has the law $\chi^2(k)$, the chi-squared distribution with $k$ degrees of freedom. It is $\mathrm{Gamma}(\frac k2,\frac12)$, with the mean $k$ and the variance $2k$. For an even $k$ we can see it: the squares go in pairs, each pair is one wait of the lamp, and $\frac k2$ independent waits in a row are the gamma law of Tale 6.4. For an odd $k$ we take it on trust.

The word "independent" is needed. If the inspector writes the fine of one cup twice, he gets $2Z^2$, and this also has the mean 2. But it is at most half a coin for 383 cups of 1000, as the first table shows, and the sum of two independent fines is at most half a coin only with the chance $1-e^{-1/4}\approx0.221$.

::: {.verse}
**The Notebook**

| One cup was high, one cup was low,
|     Together they were fair.
| The notebook did not see it so
|     And wrote down square by square.
|
| A square has neither left nor right,
|     And no one pays you back.
| The many little fines are light,
|     The big ones fill the sack.
:::

## One error divided by another

The notebook had one more column. The inspector drew a line from the flower to the drop and wrote down how steep it was. That is the way up divided by the way across, here the error forwards divided by the error sideways, $Z_2/Z_1$. He had filled this column for years, he said, and he only wanted its average.

This number too comes from two hills, and it is as often below 0 as above. One expects one more hill. But the heap of drops is round, so each direction of the line is as likely as any other. Measure its angle $\theta$ from the sideways direction, between $-90°$ and $90°$. At $45°$ the ways up and across are equal, and the steepness is 1. In general it is $\tan\theta$. It lies between $-1$ and $1$ if the angle lies between $-45°$ and $45°$, and that is half of all directions. In the same way each chance in the table below is a share of the angles. Only the size counts there, without the sign.

| Size more than | 1 | 3 | 10 | 100 |
|---|---:|---:|---:|---:|
| Standard normal error, of 1000 | 317 | 3 | 0 | 0 |
| Steepness of the line, of 1000 | 500 | 205 | 63 | 6 |

![Figure 4. Half of all directions belong to a steepness between −1 and 1. On the right the curve of the steepness beside the hill.](figs/04-en.svg)

This law is the **Cauchy distribution**. Its density is $\frac1{\pi(1+x^2)}$. From afar it looks like a hill, but its ends sink much more slowly.

And its average? By the balance of Chapter 4 one multiplies each value by its chance. In the table 63 lines of 1000 are steeper than 10 and only 6 are steeper than 100. This goes on: ten times larger values are about ten times rarer. So the pieces from 10 to 100, from 100 to 1000, and so on, all bring nearly the same weight. (By an integral it is about $0.73$ for each of them.) There is no end to these pieces. The right side of the balance is infinitely heavy, and the left side too. Zero lies in the middle, but it is not the mean. For if one always counts ten times as far to the right as to the left, the right side stays heavier by $0.73$, however far one goes. Other ways of counting give other answers. So this law has no mean at all.

One can see it in the notebook. A computer let 100,000 drops fall, with the start number 54, and wrote down two averages on the way. The first is the average of the forward errors, for comparison.

| Drops so far | 10 | 100 | 1000 | 10,000 | 100,000 |
|---|---:|---:|---:|---:|---:|
| Average error forwards | −0.01 | 0.08 | −0.03 | −0.01 | 0.00 |
| Average steepness | −0.22 | 0.67 | −1.45 | 0.39 | 2.45 |

The errors settle down and the steepness does not. Drop number 61,470 lay almost exactly straight ahead or straight behind, with a steepness of 133,544, and this one drop lifted the average of all drops from 1.77 to 3.94. Another start gives other jumps. One thing we take on trust: the average of a hundred steepnesses has exactly the same law as a single one. The inspector had filled his column for years and knew as much as on the first evening.

He may ask for the median. It is 0, and half of the lines lie between −1 and 1. These two numbers exist, and they are enough to describe the law.

![Figure 5. The two averages over 100,000 drops. The blue line settles at 0. The orange line jumps up or down whenever a very steep line comes. From mark to mark on the lower axis there are ten times as many drops.](figs/05-en.svg)

## The hammer and the sugar

The last thing on the tray was sugar. It comes to town as a big loaf, and somebody breaks it with a hammer. Each blow leaves a part of a lump. If one blow leaves a half and the next a third, a sixth is left: the parts are multiplied. The logarithm turns a product into a sum, and Chapter 11 will say why many small accidents that are added make a hill. So let us assume that the logarithm of the weight follows the hill, and that a lump weighs $e^Z$ grams.

| Number $Z$ | −2 | −1 | 0 | 1 | 2 |
|---|---:|---:|---:|---:|---:|
| Weight $e^Z$ in grams | 0.14 | 0.37 | 1 | 2.72 | 7.39 |

Half of the lumps have $Z$ below 0, so half of them weigh less than 1 gram. This is the median. But a step up adds $1.72$ grams, and a step down takes away only $0.63$. So the mean is higher, namely $e^{1/2}\approx1.65$ grams, and only 309 lumps of 1000 are heavier than the mean. Whoever gets the average lump has done better than most. This is the **log-normal distribution**: the logarithm of the number is normal.

![Figure 6. The weights of the sugar lumps. The median is at 1 gram, and the few heavy lumps, drawn as boxes, pull the mean to 1.65.](figs/06-en.svg)

## The road so far

![Figure 7. One hill, and what became of it.](figs/07-en.svg)

::: {.verse}
**The Steepest Line**

| I took the mean of ninety-nine.
|     It lay there, small and tame.
| Then up there stood a single line,
|     And nothing was the same.
|
| I put them in a row by size
|     And asked the middle one.
| The steepest line may reach the skies:
|     No harm to that is done.
:::

For her thousand cups the tea mistress owed about a thousand coins. She paid in tea. As she poured it by eye, there was an error in the payment, and the inspector wrote it down.

Then he turned one more page of her list, and there were no cups on it. A thousand guests stood there, each with the minutes that he had stayed. Which curve belongs to these?

## The mathematical secret

> Let $Z,Z_1,Z_2,\dots$ be independent standard normal numbers.
>
> **Chi-squared:** $Z_1^2+\dots+Z_k^2$ has the law $\chi^2(k)=\mathrm{Gamma}(\frac k2,\frac12)$, with the mean $k$ and the variance $2k$. For $k=2$ it is $\mathrm{Exp}(\frac12)$.
>
> **Cauchy:** $Z_2/Z_1$ has the density $\frac1{\pi(1+x^2)}$. Its median is 0, and it has no mean.
>
> **Log-normal:** $e^{\mu+\sigma Z}$ has the median $e^\mu$ and the mean $e^{\mu+\sigma^2/2}$.

The mean of $e^Z$ comes from a shifted hill. In $e^z\cdot e^{-z^2/2}$ the exponent is $z-\frac{z^2}2=\frac12-\frac{(z-1)^2}2$. So one has $e^{1/2}$ times a hill over 1, and the area of that hill is 1. The formula for the fine is found by length: a short piece $d$ of fines near $x$ belongs to two pieces of errors, near $\sqrt x$ and near $-\sqrt x$, and each has the length $\frac d{2\sqrt x}$. It also gives a present, for its area is 1 only if $\Gamma(\frac12)=\sqrt\pi$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Chi-squared, one square | The fine for a cup | Errors that must not cancel |
| Two squares | Rings of equal area around the flower | The square of a distance is the law of the lamp |
| $k$ squares | A row of cups that all pay | Add up squared errors |
| Cauchy distribution | How steep is the line to the drop? | A law without a mean, as a warning |
| Median in place of the mean | The middle line | Describe a law whose average does not settle |
| Log-normal distribution | Sugar under the hammer | Sizes that come from multiplying |

## Think about it

1. The tea mistress poured four cups, and their errors are independent. What are the mean and the variance of the whole fine?
2. What is the chance that the last drop lies more than one step from the middle of the flower?
3. On another day all errors were one step too high: $Z+1$ in the place of $Z$. What is the average fine now?

::: {.answers}
**Answers.** 1. The law is $\chi^2(4)$, so the mean is 4 coins and the variance is 8. 2. The square of the distance must be more than 1. The chance is $e^{-1/2}\approx0.61$. 3. $(Z+1)^2=Z^2+2Z+1$. The means are 1, 0 and 1, together 2 coins. The second coin comes from the shift. This law is not chi-squared, because the errors no longer have the mean 0.
:::

## History notes

**The student in the brewery.** William Gosset was a chemist, and from 1899 he worked in the Guinness brewery in Dublin. There he needed statistics for small samples. He published under the name "Student", and Student's t distribution, a relative of the laws of this tale, still carries it. He found it partly by calculation and partly with random numbers.

*Source: J. J. O'Connor and E. F. Robertson, "William Sealy Gosset", MacTutor History of Mathematics.*

**A law with the wrong name.** Siméon Denis Poisson wrote about the Cauchy distribution in 1824, long before Augustin Louis Cauchy used it in 1853. The curve itself is older still. Maria Agnesi described it in 1748, and Pierre de Fermat and Guido Grandi had studied it before her.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)", and "Witch of Agnesi", MacTutor History of Mathematics.*
