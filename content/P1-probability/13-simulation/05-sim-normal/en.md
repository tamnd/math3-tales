---
title: Two Hills from One Turn
form: 2
quote: "A saucer is a small plate that has been hired to apologise for the cup."
by: "Professor Abel, at tea"
---

When a tray goes up three flights of stairs, the cups travel a little on their own account. Bodmur could not forbid it. But for many years he had measured, on each saucer that arrived, how far the cup stood from the middle: so many millimetres to the right and so many millimetres ahead. To the left and backwards he wrote with a minus.

![Figure 1. A saucer from above. The cup stands 1.5 millimetres to the right of the middle and 1 millimetre behind it. The errors are drawn much too large.](figs/01-en.svg)

Each of the two errors followed the hill of Chapter 6. The middle is $0$, the standard deviation is $1$ millimetre, and out of $1000$ cups about $683$ are less than $1$ millimetre off to the right or left. The other error is just the same. Whether the two are independent, one cannot see from a hill. They assumed it, and nothing in Bodmur's notes spoke against it.

For the evening on paper the machine should now make such errors. Reading backwards fails, for the area under the hill has no formula. A drawer fails too, for the hill never ends on either side. "Then let us take both errors at the same time," said Oliver. It sounded like twice the work.

## The cloud that has no corners

He laid all saucers of the last winter on top of each other, on paper, and marked each cup by a dot. This gave a cloud, thick in the middle and thin outside. How thick is it at a spot which lies $x$ to the right and $y$ ahead?

For the error to the right, Chapter 6 gives the height of the hill, its density: at $x$ it is $0.399\cdot e^{-x^2/2}$. Here we call it the thickness, because it says how thickly the dots lie. For the error ahead it is the same with $y$. The errors are independent, and so the two thicknesses are multiplied, as in Chapter 7. The numbers in front give $0.399\cdot0.399=0.159$, and in the exponent the squares are added:

$$ 0.159\cdot e^{-(x^2+y^2)/2}. $$

Now $x^2+y^2$ is, by Pythagoras, the square of the distance $r$ from the middle. So the thickness depends on the distance alone. On each circle round the middle it is the same everywhere. Oliver turned the paper by a quarter, and then by a little more, and nobody could say afterwards where the right side had been.

![Figure 2. Two hills at the edges and the cloud that belongs to them.](figs/02-en.svg)

From this they learnt two things. A cup may have slid in any direction, and no direction is preferred. And the direction says nothing about the distance. So one fair number can choose the direction, and a second one, independent of the first, must say how far the cup has slid. But how far?

## Rings of the same area

Oliver would have made the distance as he made everything, evenly, from $0$ to $3$ millimetres. Then out of $1000$ cups $33$ would stand within a tenth of a millimetre of the middle. In truth there are only about $5$, because that small disc has hardly any room for cups.

The room must be counted. A disc with the radius $r$ has the area $\pi r^2$. Alice therefore did not take rings of the same width but rings of the same area. She used half the square of the distance and called it $t$:

$$ t=\frac{r^2}{2}. $$

The area of the disc is then $2\pi t$. Whenever $t$ grows by one half, the disc gets a new ring with the area $\pi$, the outer rings narrow and long, the inner ones wide and short.

| Ring | Half the square $t$ | Distance $r$ | Out of 1000 cups | Still farther out |
|---|---|---|---:|---:|
| 1 | 0 to 0.5 | 0 to 1 | 393 | 607 |
| 2 | 0.5 to 1 | 1 to 1.414 | 239 | 368 |
| 3 | 1 to 1.5 | 1.414 to 1.732 | 145 | 223 |
| 4 | 1.5 to 2 | 1.732 to 2 | 88 | 135 |

![Figure 3. Four pieces of the same area. The outer they are, the thinner the cloud on them.](figs/03-en.svg)

The rings have the same area, so only the thickness matters, and it is $0.159\cdot e^{-t}$. Go from a spot in the first ring outwards until $t$ has grown by one half. There the cloud is only $e^{-1/2}=0.607$ times as thick. So the second ring holds $0.607$ times as many cups as the first, the third $0.607$ times as many as the second, and so on: $393$, $239$, $145$, $88$.

Now look at the last column. Every ring has a next one with $0.607$ times as many cups. So all rings from the second on hold together $0.607$ times as many as all rings from the first on, and that is $607$ of the $1000$. From the third ring on it is $0.607\cdot607=368$, then $223$, then $135$. When $t$ grows by one half, the part outside gets the factor $e^{-1/2}$. With rings for a smaller step of $t$ one finds in the same way the factor of that step. So beyond each $t$ there lies the part $e^{-t}$ of the cups.

Alice knew this law. It was the wait for the tea in tale 13.2. There the part $e^{-t/10}$ of the guests had to wait longer than $t$ minutes. Half the square of the distance behaves like a wait for tea whose mean is $1$ minute instead of $10$. And a wait for tea can be read backwards.

## One turn

So a fair number $u$ gives $t=-\ln(1-u)$, and from $t=\frac{r^2}{2}$ the distance is $r=\sqrt{2t}$. A second fair number $v$ gives the direction, the part $v$ of one whole turn round the saucer, counted from the right side towards ahead. For the second cup, $u=0.7712$ gives the distance $1.72$, and $v=0.1653$ gives the angle $360^\circ\cdot0.1653=59.5^\circ$.

It remains to read off how far the cup stands to the right and how far ahead. A point in this direction at the distance $1$ lies $0.507$ to the right and $0.862$ ahead. These two numbers are called the cosine and the sine of the angle. The cup is $1.72$ times as far out, so it stands $1.72\cdot0.507=0.87$ to the right and $1.72\cdot0.862=1.48$ ahead.

| Fair numbers $u$, $v$ | Distance | Angle | To the right | Ahead |
|---|---:|---:|---:|---:|
| 0.0164, 0.2294 | 0.18 | 82.6° | 0.02 | 0.18 |
| 0.7712, 0.1653 | 1.72 | 59.5° | 0.87 | 1.48 |
| 0.8112, 0.8143 | 1.83 | 293.1° | 0.72 | $-1.68$ |
| 0.7937, 0.6159 | 1.78 | 221.7° | $-1.33$ | $-1.18$ |

![Figure 4. The second cup. The curve on the left shows which part of the cups stands nearer than a given distance. At the height 0.7712 one reads the distance 1.72. The number 0.1653 becomes the angle 59.5 degrees.](figs/04-en.svg)

Are the two errors really independent now? After all, the same distance and the same angle are in both of them. Look at the cloud. The cups that are made in this way have on each ring the right share, and on the ring they are spread evenly. So their cloud has the same thickness everywhere as the cloud of two independent hills. Whoever has the same cloud has the same chances, for all questions about right and ahead. Two fair numbers have become two independent errors, and nothing had to be thrown away.

::: {.verse}
**The Cup Has Slid**

| The cup has left the middle point,
|     But which way did it go?
| To left or right, to me or you,
|     The saucer does not know.
|
| One number tells how far it slid,
|     As if one timed a kettle;
| One number turns it on its way,
|     And there the cup will settle.
|
| Then measure right and measure on:
|     Two errors come to light,
| And from the one that points ahead
|     You cannot guess the right.
:::

In the evening the machine made $500$ cups. To the right or left $359$ of them were less than $1$ millimetre off, and ahead or back it was $355$. One expects $341$ with the standard deviation $10$. More than $2$ millimetres off were $21$ and $18$, where one expects $23$ with the standard deviation $5$. All four counts are less than two standard deviations off.

![Figure 5. The 500 cups from the machine. The circles have the radii 1 and 2.](figs/05-en.svg)

## Where it goes wrong

Bodmur's arm hurt, and he proposed to use the same number for the distance and for the angle. The painters among the guests liked the result. All cups lay on a spiral, and so the direction told the distance: a cup that had slid a little had always slid to the right. The two errors were no longer independent.

![Figure 6. On the left the distance is spread evenly from 0 to 3, and the cups crowd in the middle. On the right one number serves for both.](figs/06-en.svg)

Professor Abel had come for his third cup and knew an older recipe. One adds twelve fair numbers and takes away $6$. A fair number has the mean $\frac12$ and the variance $\frac1{12}$, as in Chapter 6. So the mean is $12\cdot\frac12-6=0$, the variance is $12\cdot\frac1{12}=1$, and by Chapter 11 such a sum is near the hill. Near the middle this is quite good. Out of $1000$ cups about $45$ are more than $2$ millimetres off, just as with the hill. But out of a million cups $17$ are more than $4$ off, and the hill demands $63$. More than $6$ never happens, since twelve fair numbers have at most the sum $12$. Whoever asks about rare accidents gets a wrong answer from this recipe. A computer has calculated these counts from the exact law of the sum.

## The heavy tray

If the tray is heavy, the cups slide $2$ millimetres to the right on the average, with the standard deviation $1.5$. No new method is needed. One takes the error $z$ from the machine, stretches it and moves it: $2+1.5\,z$.

Two cups on the same tray are another matter. They slide together, for they feel the same stairs. Let $z_1$ and $z_2$ be two independent errors from the machine. The first cup gets $z_1$, and the second gets $0.6\,z_1+0.8\,z_2$. For independent numbers the variances are added, with the squares of the factors, and $0.6^2+0.8^2=1$. So the second cup has the standard deviation $1$ too. And the correlation of the two is $0.6$. With means $0$ and standard deviations $1$ it is the mean of their product, by Chapter 7. The product is $0.6\,z_1^2+0.8\,z_1z_2$. Here $z_1^2$ has the mean $1$ and $z_1z_2$ has the mean $0$, so $0.6$ remains.

The error of the second cup also follows the hill. The point $(0.6,\ 0.8)$ has the distance $1$ from the middle, and so $0.6\,z_1+0.8\,z_2$ says how far a cup has slid in this slanting direction. The round cloud has the same hill in each direction.

![Figure 7. The errors to the right of 500 pairs of cups. On the left each cup has a tray of its own, on the right the two stand on one tray. That cloud is slanting, and its correlation is 0.58, near 0.6.](figs/07-en.svg)

## The road so far

![Figure 8. From two fair numbers to two independent errors.](figs/08-en.svg)

Now everything was there which an evening in the hotel needs: the tea, the tiger, the bottles and the cups. Bodmur wanted to know at once on how many evenings he must put out milk. "Let the paper tiger walk," he said, "and count." Oliver was already at the crank. But Alice wanted to know something first. If they count and get a number, how wrong may it be?

## The mathematical secret

Take two independent fair numbers $u$ and $v$.

> **The turn:** the distance is $r=\sqrt{-2\ln(1-u)}$, and the angle $\theta$ is the part $v$ of a whole turn. Then
>
> $$ z_1=r\cos\theta,\qquad z_2=r\sin\theta $$
>
> are independent, and each has the normal law with mean $0$ and variance $1$.
>
> **Why:** the common thickness depends only on $r$. So the angle is uniform and independent of $r$, and the chance of a distance above $r$ is $e^{-r^2/2}$.
>
> **Every other hill:** $\mu+\sigma z_1$ has the mean $\mu$ and the standard deviation $\sigma$.
>
> **A pair with the correlation $\rho$:** $z_1$ and $\rho z_1+\sqrt{1-\rho^2}\,z_2$.

Read $-2\ln(1-u)$ as "twice a wait for tea with the mean $1$", and this is the square of the distance. The letters $\mu$, $\sigma$ and $\rho$ stand for the mean, the standard deviation and the correlation, which must lie between $-1$ and $1$. The method is exact if the fair numbers are ideal. One step in our reason we took on trust from Chapter 7: that a thickness which is the same on each circle may be counted ring by ring. The rings also explain the odd number $0.159$. It is $\frac1{2\pi}$, because a ring has the area $2\pi$ times its step in $t$, and all cups together must give $1$. So the $0.399$ of the hill is $\frac1{\sqrt{2\pi}}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Round cloud | Nobody can say where right was | To separate direction and distance |
| Rings of the same area | Half the square of the distance | To find the wait for tea in it |
| Two for two | One number for the distance, one for the direction | To make two independent normal numbers |
| Twelve numbers less 6 | Never beyond 6 | A trap for rare accidents |
| Stretch, move and mix | The heavy tray | Each mean, spread and correlation |

## Think about it

1. The machine shows $u=0.8647$ and $v=0.25$. Where does the cup stand? You may use $-\ln(0.1353)=2$.
2. How many of $1000$ cups stand more than $3$ millimetres from the middle of the saucer? You may use $e^{-4.5}=0.011$. The hill alone gives fewer than $3$ of $1000$ for an error of more than $3$ to the right or left. Why is this no contradiction?
3. How does one make the errors of two cups with the correlation $0.8$? And how does one make an error with mean $5$ and standard deviation $2$ from $z=-0.5$?

::: {.answers}
**Answers.** 1. Here $1-u=0.1353$, so half the square of the distance is $2$, the square is $4$ and the distance is $2$. A quarter turn leads from the right side to ahead. The cup stands $0$ to the right and $2$ millimetres ahead. 2. Half the square is $\frac92=4.5$, so there are about $11$ cups. A cup can be far from the middle without being far to the right or left: it may have slid ahead, or a good way in both directions. 3. The first cup gets $z_1$ and the second $0.8\,z_1+0.6\,z_2$, since $\sqrt{1-0.8^2}=0.6$. The error is $5+2\cdot(-0.5)=4$.
:::

## History notes

**Two pages.** In June 1958 George Box and Mervin Muller published *A Note on the Generation of Random Normal Deviates*. The note takes up the pages 610 and 611 of its journal, and the method still carries their two names. Box had first studied chemistry. In the Second World War he had to judge experiments on the effects of poison gas for the British army. The results varied so much that he asked for a statistician. None was available, so he bought books and taught himself statistics. In 1957 he became director of a group for statistical methods at Princeton.

*Source: Record of the paper in The Annals of Mathematical Statistics 29 (2), 1958, crossref.org; MacTutor, George Edward Pelham Box, mathshistory.st-andrews.ac.uk.*

**A direction without a table.** For an angle one needs the cosine and the sine, and early machines were slow at that. John von Neumann described a way round it in 1951, and it uses the drawer of yesterday. One takes a point in a square and rejects it if it lies outside the quarter circle round one corner. For a point that is kept no direction is preferred, and the sine is one of its two sides divided by its distance from the corner. A toss decides the sign. The part that is kept is $\frac{\pi}{4}$, about $0.785$.

*Source: John von Neumann, Various Techniques Used in Connection with Random Digits, National Bureau of Standards, Applied Mathematics Series 12, 1951, pages 36 to 38, mcnp.lanl.gov.*
