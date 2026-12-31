---
title: Two Hills from One Turn
form: 2
quote: "A saucer is a small plate that has been hired to apologise for the cup."
by: "Professor Abel, at tea"
---

When a tray goes up three flights of stairs, the cups travel a little on their own account. Bodmur could not forbid it. But for many years he had measured, on each saucer that arrived, how far the cup stood from the middle: so many millimetres to the right and so many millimetres ahead. To the left and backwards he wrote with a minus.

![Figure 1. A saucer from above. The cup stands 1.5 millimetres to the right of the middle and 1 millimetre behind it.](figs/01-en.svg)

Each of the two errors followed the hill of Chapter 6. The middle is $0$, the usual deviation is $1$ millimetre, and out of $1000$ cups about $683$ are less than $1$ millimetre off to the right or left. The other error is just the same. Whether the two are independent, one cannot see from a hill. They assumed it, and nothing in Bodmur's notes spoke against it.

For the evening on paper the machine should now make such errors. Reading backwards fails, for the area under the hill has no formula. A drawer fails too, for the hill never ends on either side. "Then let us take both errors at the same time," said Oliver. It sounded like twice the work.

## The cloud that has no corners

He laid all saucers of the last winter on top of each other, on paper, and marked each cup by a dot. This gave a cloud, thick in the middle and thin outside. How thick is it at a spot which lies $x$ to the right and $y$ ahead?

The hill has the thickness $0.399\cdot e^{-x^2/2}$ to the right, and the same with $y$ ahead. Since the errors are independent, the two thicknesses are multiplied. That was in Chapter 7. The numbers in front give $0.399\cdot0.399=0.159$, and above, in the power, the squares are added:

$$ 0.159\cdot e^{-(x^2+y^2)/2}. $$

Now $x^2+y^2$ is, by Pythagoras, the square of the distance $r$ from the middle. So the thickness depends on the distance alone. On each circle round the middle it is the same everywhere. Oliver turned the paper by a quarter, and then by a little more, and nobody could say afterwards where the right side had been.

![Figure 2. Two hills at the edges and the cloud that belongs to them. The two single hills have sides, the cloud has none.](figs/02-en.svg)

From this they learnt two things. A cup may have slid in any direction, and no direction is preferred. And the direction says nothing about the distance. So one fair number can turn the cup, and a second one, independent of the first, must say how far it has slid. But how far?

## Rings of the same size

Oliver would have made the distance as he made everything, evenly, from $0$ to $3$ millimetres. Then out of $1000$ cups $33$ would stand within a tenth of a millimetre of the middle. In truth there are only about $5$, because that small disc has hardly any room for cups.

The room must be counted. A disc with the radius $r$ has the area $\pi r^2$. Alice therefore did not take rings of the same width but rings of the same area. She used half the square of the distance and called it $t$:

$$ t=\frac{r^2}{2}. $$

The area of the disc is then $2\pi t$. Whenever $t$ grows by one half, the disc gets a new ring with the area $\pi$, the outer rings narrow and long, the inner ones wide and short.

| Ring | Half the square $t$ | Distance $r$ | Out of 1000 cups |
|---|---|---|---:|
| 1 | 0 to 0.5 | 0 to 1 | 393 |
| 2 | 0.5 to 1 | 1 to 1.414 | 239 |
| 3 | 1 to 1.5 | 1.414 to 1.732 | 145 |
| 4 | 1.5 to 2 | 1.732 to 2 | 88 |
| all the rest | above 2 | above 2 | 135 |

![Figure 3. Four pieces of the same area. The outer they are, the thinner the cloud on them.](figs/03-en.svg)

If all rings are equally large, only the thickness still matters, and it is $0.159\cdot e^{-t}$. One ring further out it is smaller by the factor $e^{-1/2}=0.607$ at each corresponding place. So the ring holds $0.607$ times as many cups as the one before: from $393$ we come to $239$, then to $145$, then to $88$. What lies outside the first ring is therefore like the whole cloud, only with $0.607$ times as many cups. After each further ring again $0.607$ of the rest is outside. This holds for narrower rings too, with their own factor, and so beyond $t$ there is always the part $e^{-t}$.

Alice knew this law. It was the wait for the tea, three evenings ago. There the part $e^{-t/10}$ of the guests had to wait longer than $t$ minutes. Half the square of the distance behaves like a wait for tea whose mean is $1$ minute instead of $10$. And a wait for tea can be read backwards.

## One turn

So a fair number $u$ gives $t=-\ln(1-u)$, and from $t=\frac{r^2}{2}$ the distance is $r=\sqrt{2t}$. A second fair number $v$ gives the direction, the part $v$ of a whole turn, counted from the right side towards ahead. Then one reads off how far the cup stands to the right and how far ahead. These are $r$ times the cosine and $r$ times the sine of the angle, for the two were made to say just this about a point on a circle.

| Fair numbers $u$, $v$ | Distance | Angle | To the right | Ahead |
|---|---:|---:|---:|---:|
| 0.0164, 0.2294 | 0.18 | 82.6° | 0.02 | 0.18 |
| 0.7712, 0.1653 | 1.72 | 59.5° | 0.87 | 1.48 |
| 0.8112, 0.8143 | 1.83 | 293.1° | 0.72 | $-1.68$ |
| 0.7937, 0.6159 | 1.78 | 221.7° | $-1.33$ | $-1.18$ |

![Figure 4. The second cup. The number 0.7712 becomes the distance 1.72, and the number 0.1653 becomes the angle 59.5 degrees.](figs/04-en.svg)

Are the two errors really independent now? After all, the same distance and the same angle are in both of them. The cloud decides it. The cups that are made in this way have on each ring the right share, and on the ring they are spread evenly. So their cloud has the same thickness everywhere as the cloud of two independent hills. Whoever has the same cloud has the same chances, for all questions about right and ahead. Two fair numbers have become two independent errors, and nothing had to be thrown away.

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

In the evening the machine made $500$ cups. To the right or left $359$ of them were less than $1$ millimetre off, and ahead or back it was $355$. One expects $341$, give or take about $10$. More than $2$ millimetres off were $21$ and $18$, where one expects $23$, give or take about $5$. All this lies within twice the usual deviation.

![Figure 5. The 500 cups from the machine. The circles have the radii 1 and 2.](figs/05-en.svg)

## Where it goes wrong

Bodmur's arm hurt, and he proposed to use the same number for the distance and for the angle. It was a great success with the painters among the guests. All cups lay on a spiral, for whoever slides a little then always slides to the right, and whoever slides far has always turned far.

![Figure 6. On the left the distance is spread evenly from 0 to 3, and the cups crowd in the middle. On the right one number serves for both.](figs/06-en.svg)

Professor Abel had come for his third cup and knew an older recipe. One adds twelve fair numbers and takes away $6$. The mean is $12\cdot\frac12-6=0$, the variance is $12\cdot\frac1{12}=1$, and by Chapter 11 such a sum is near the hill. Near the middle this is quite good. Out of $1000$ cups about $45$ are more than $2$ millimetres off, just as with the hill. But out of a million cups $17$ are more than $4$ off, and the hill demands $63$. More than $6$ never happens, since twelve fair numbers have at most the sum $12$. Whoever asks about rare accidents gets a wrong answer from this recipe. These counts were calculated elsewhere.

## The heavy tray

If the tray is heavy, the cups slide $2$ millimetres to the right on the average, with the usual deviation $1.5$. No new method is needed. One takes the error $z$ from the machine, stretches it and moves it: $2+1.5\,z$.

Two cups on the same tray are another matter. They slide together, for they feel the same stairs. Let $z_1$ and $z_2$ be two independent errors from the machine. The first cup gets $z_1$, and the second gets $0.6\,z_1+0.8\,z_2$. For independent numbers the variances are added, with the squares of the factors, and $0.6^2+0.8^2=1$. So the second cup has the usual deviation $1$ too. It has the first cup in it with the weight $0.6$, and just this is the correlation of the two, as in Chapter 7.

Is the error of the second cup still a hill? The point $(0.6,\ 0.8)$ has the distance $1$ from the middle. So $0.6\,z_1+0.8\,z_2$ says how far a cup has slid in this slanting direction. But the cloud looks the same from every side, and in each direction one sees the same hill.

![Figure 7. The errors of 500 pairs of cups on the same tray. The cloud is slanting now, and its correlation is 0.58, near 0.6.](figs/07-en.svg)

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
> **Every other hill:** $\mu+\sigma z_1$ has the mean $\mu$ and the usual deviation $\sigma$.
>
> **A pair with the correlation $\rho$:** $z_1$ and $\rho z_1+\sqrt{1-\rho^2}\,z_2$.

Read $-2\ln(1-u)$ as "twice a wait for tea with the mean $1$", and this is the square of the distance. The letters $\mu$, $\sigma$ and $\rho$ stand for the mean, the usual deviation and the correlation, which must lie between $-1$ and $1$. The method is exact if the fair numbers are ideal. One step in our reason we took on trust from Chapter 7: that a thickness which is the same on each circle may be counted ring by ring. The rings also explain the odd number $0.159$. It is $\frac1{2\pi}$, because a ring has the area $2\pi$ times its step in $t$, and all cups together must give $1$. So the $0.399$ of the hill is $\frac1{\sqrt{2\pi}}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Round cloud | Nobody can say where right was | To separate direction and distance |
| Rings of the same area | Half the square of the distance | To find the wait for tea in it |
| Two for two | One number slides, one turns | To make two independent normal numbers |
| Twelve numbers less 6 | Never beyond 6 | A trap for rare accidents |
| Stretch, move and mix | The heavy tray | Each mean, spread and correlation |

## Think about it

1. The machine shows $u=0.8647$ and $v=0.25$. Where does the cup stand? You may use $-\ln(0.1353)=2$.
2. How many of $1000$ cups stand more than $3$ millimetres from the middle of the saucer? You may use $e^{-4.5}=0.011$. The hill alone gives fewer than $3$ of $1000$ for an error of more than $3$ to the right or left. Why is this no contradiction?
3. How does one make the errors of two cups with the correlation $0.8$? And how does one make an error with mean $5$ and usual deviation $2$ from $z=-0.5$?

::: {.answers}
**Answers.** 1. Here $1-u=0.1353$, so half the square of the distance is $2$, the square is $4$ and the distance is $2$. A quarter turn leads from the right side to ahead. The cup stands $0$ to the right and $2$ millimetres ahead. 2. Half the square is $\frac92=4.5$, so there are about $11$ cups. A cup can be far from the middle without being far to the right or left: it may have slid ahead, or a good way in both directions. 3. The first cup gets $z_1$ and the second $0.8\,z_1+0.6\,z_2$, since $\sqrt{1-0.8^2}=0.6$. The error is $5+2\cdot(-0.5)=4$.
:::

## History notes

**Two pages.** In June 1958 George Box and Mervin Muller published *A Note on the Generation of Random Normal Deviates*. The note takes up the pages 610 and 611 of its journal, and the method still carries their two names. Box had first studied chemistry. In the Second World War he had to judge experiments on the effects of poison gas for the British army. The results varied so much that he asked for a statistician. None was available, so he bought books and taught himself statistics. In 1957 he became director of a group for statistical methods at Princeton.

*Source: Record of the paper in The Annals of Mathematical Statistics 29 (2), 1958, crossref.org; MacTutor, George Edward Pelham Box, mathshistory.st-andrews.ac.uk.*

**A direction without a table.** For an angle one needs the cosine and the sine, and early machines were slow at that. John von Neumann described a way round it in 1951, and it uses the drawer of yesterday. One takes a point in a square and rejects it if it lies outside the quarter circle round one corner. For a point that is kept no direction is preferred, and the sine is one of its two sides divided by its distance from the corner. A toss decides the sign. The part that is kept is $\frac{\pi}{4}$, about $0.785$.

*Source: John von Neumann, Various Techniques Used in Connection with Random Digits, National Bureau of Standards, Applied Mathematics Series 12, 1951, pages 36 to 38, mcnp.lanl.gov.*
