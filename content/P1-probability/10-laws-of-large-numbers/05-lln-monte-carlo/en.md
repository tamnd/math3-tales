---
title: The Lake Measured with Rain
form: 2
quote: "I have measured the pond without getting wet. The deck was less fortunate."
by: "Oliver, in the logbook of the ferry"
---

In the register of the harbour office one line had been empty for sixty years. It said: "Lake in the yard. Shape: round. Surface, measured and not calculated: ______ square metres." The lake was a pond, but nobody liked to walk into it with a measuring tape.

That night the ferry was tied up at the harbour jetty, and the yard lay just beside it, behind a low wall. It is a square of stone, twenty metres long and twenty metres wide, and the pond in it touches all four sides. When the rain began, one could hear each drop. On stone it said tap. On water it said plop.

![Figure 1. The yard from above with 300 drops from a computer with a fixed start. The 228 blue ones fell into the pond.](figs/01-en.svg)

## Counting plops

Alice's question from the evening before was whether one can hear how large the pond is. She now put it like this. The yard has $20\cdot20=400$ square metres. If a drop falls on every place in the yard with equal chances, then it falls into the pond with a chance that is the pond's part of the yard:

$$p=\frac{\text{surface of the pond}}{400}$$

Write $1$ for a plop and $0$ for a tap. If the drops are independent, this is a coin with the chance $p$ of heads, and everything that the harbour clerk was promised for a coin holds for the rain. The share of plops settles down at $p$. If we multiply the share by 400, we get a number that settles down at the surface of the pond.

Oliver counted plops and Arthur counted taps until they fell asleep. What follows is from a computer that lets drops fall with the help of random numbers:

| Drops | 400 × share of plops | Off by less than, except once in twenty |
|---:|---:|---:|
| 100 | 308.0 | 54.3 |
| 1000 | 315.6 | 17.2 |
| 10,000 | 314.5 | 5.4 |
| 100,000 | 314.03 | 1.7 |
| 1,000,000 | 314.18 | 0.54 |

The last column is Hoeffding's promise from tale 10.3, turned round: for $n$ drops and one failure in twenty the share is off by less than $\sqrt{\frac{\ln40}{2n}}$, and this is multiplied by 400.

The pond is round, and so Professor Abel could check the answer. The radius is ten metres, so the surface is $\pi\cdot10\cdot10$, about $314.16$ square metres. The rain has never heard of the number $\pi$. It finds its digits all the same, since four times the share of plops settles down at $\pi$.

::: {.verse}
**Tap and Plop**

| The rain came down on yard and pond
|     And did not choose its place.
| On stones, and on the deep beyond,
|     It fell at equal pace.
|
| It said a tap, it said a plop,
|     It never gave a sum,
| And yet by counting drop for drop
|     The answer had to come.
|
| It told us three, it told us one,
|     The four took half the night.
| "The next," said Arthur, "will be done
|     When all my hair is white."
:::

## A hundred times the rain

Look at the last column of the table again. For each line further down there is ten times the rain, and the promise becomes only about three times as good. For one more decimal place one needs a hundred times the rain. That is the old price from tale 10.2, and the rain gives no discount.

![Figure 2. Three rains on the same pond. The band is the promise of the table. Each mark on the lower axis has ten times as many drops as the one before.](figs/02-en.svg)

If one counts one drop each second, ten thousand drops take less than three hours, and the answer is off by less than $5.4$ square metres, except once in twenty such rains. For $0.17$ square metres one needs ten million drops, and they take 116 days. For a round pond this is a foolish way to work. A tape for the radius does more in one minute.

So what is it good for? For a pond of any other shape. The rain needs no formula for the shore. It needs only somebody who can say for each drop: inside or outside.

## Heights instead of plops

Next to the pond the wind had blown up a small dune between two posts, two metres apart. At $x$ metres from the first post the dune is $e^{-x^2}$ metres high. That is $1$ metre at the first post and about $2$ centimetres at the second. How large is its side, the area between this line and the ground?

It is an area under a curve, an integral, and this one is famous for being stubborn: no formula made from the usual functions gives it. One could put a frame around it, two metres long and one metre high, and count the drops below the line. But a drop that says only "inside" or "outside" throws something away. Alice had a better use for it. Let a place $x$ between the posts be chosen by chance, and measure the **height** there. The mean of all heights, times the length, is the area. The side of the dune is as large as a rectangle of the same length and of the mean height.

![Figure 3. Twelve places chosen by chance, and the heights there. The dashed rectangle has the mean of the twelve heights.](figs/03-en.svg)

| Places | Mean height times 2 |
|---:|---:|
| 10 | 0.8999 |
| 100 | 1.0039 |
| 1000 | 0.8987 |
| 10,000 | 0.8880 |
| 100,000 | 0.8855 |

The true value begins with $0.8821$. (Professor Abel found it with a hundred thin strips, as below.) The strong law says that the mean heights settle down there, because the heights are independent and have a mean. It does not say that each line is better than the one above, and the second line is worse than the first.

Is measuring better than counting? Both methods aim at the right number. But a plop is written as $0$ or $1$, and that is as far apart as one can be, while most heights lie somewhere between. The variance of one height is less than half as large as the variance of one plop: $0.119$ against $0.247$. So the heights need less than half the drops for the same stray.

![Figure 4. Each method was used 400 times with 1000 drops. Above, the results of counting. Below, the results of measuring, which lie closer together.](figs/04-en.svg)

This is the **Monte Carlo method**: write the wanted number as a mean, let chance choose the cases, and take the average.

## When a net is better, and when it is not

Professor Abel cut the same dune into ten strips of equal width, joined the tops with straight lines and added up the strips. He got $0.8818$. Ten strips had beaten a hundred thousand drops.

Along one line a net of equal steps is much better than the rain, if the curve is smooth. But not every case is one place on one line. A place on the line of the dune is one number. A place in the yard is two numbers: how far along the wall, and how far from it. We say that such a case has two **directions**. The clerk wanted a mean over all ways in which ten passengers can stand along a rail. Each case is then ten numbers, one for each passenger, so it has ten directions. A net with ten marks in each direction needs ten times as many points for each new direction:

| Directions | Points of a net, ten marks in each | Drops for 0.01, except once in twenty |
|---:|---:|---:|
| 1 | 10 | 18,445 |
| 2 | 100 | 18,445 |
| 3 | 1000 | 18,445 |
| 10 | 10,000,000,000 | 18,445 |

The last column is the clerk's number again. It holds for the mean of any values between $0$ and $1$, and it does not ask how many directions a case has. In Hoeffding's promise there are only the number of cases and the bounds. The net has an error too, and the table does not show it: it depends on how smooth the heights are. But with ten directions even this coarse net needs ten billion points, and the rain needs 18,445.

![Figure 5. Ten marks on a line and one hundred marks in a square. Beside them ten drops and one hundred drops. The net has to grow with each direction. The drops only have to be independent.](figs/05-en.svg)

## Rain that lies

In the second hour Oliver found that he had too many taps. The gutter of the harbour office was leaking. One drop in ten did not come from the sky but from the gutter, and it always fell on the stones along the wall.

What does the law do then? It keeps its promise. The share of plops settles down, and the band around it becomes narrow. But the chance of a plop is now $\frac9{10}$ of what it was, so 400 times the share settles down at $0.9\cdot314.16\approx282.7$. A million drops gave $282.7$ square metres. The surface is still $314.16$.

![Figure 6. Even rain and rain with a leaking gutter. Both settle down. More rain cannot repair the lower line.](figs/06-en.svg)

The band tells how much chance is left in the answer. It tells nothing about a rain that is uneven, and nothing about drops that are not independent. This has to be known from elsewhere, before one counts.

And the band needs bounds for the heights. If a line shoots up without end near one place, its heights may still have a mean, and then the averages settle down. But one rare drop near that place can throw the average far off, and no band of Hoeffding's kind can be drawn.

## The road so far

![Figure 7. From the wanted number to a number with a band. Above stands what the drops have to be, below what the band needs.](figs/07-en.svg)

::: {.verse}
**The Rain Gauge**

| Find first a mean that is the thing you need,
| Then let the rain fall evenly, like seed.
| Count what is in, or better, measure height,
| And write a band beside it, wide or slight.
| One decimal more? A hundred times the rain.
| Ten new directions? Still the same again.
| But if a gutter leaks upon the stone,
| The rain will find a number of its own.
:::

In the morning the clerk filled in the line with ten thousand drops: "314, give or take 6, by rain." Then she asked what the shore of the whole bay looks like. She did not want its surface. She wanted the line itself.

Arthur turned his coin over in his hand. A line has a height at every place, and a coin has two sides. "Would you mind," he asked, "if I drew it from throws?"

## The mathematical secret

> **Monte Carlo.** Let $U_1,U_2,\dots$ be independent and uniform on $[a,b]$, and let $g$ be a function with a finite integral. Then almost surely
>
> $$\frac{b-a}n\sum_{i=1}^n g(U_i)\longrightarrow\int_a^b g(x)\,dx .$$
>
> **The band.** If $m\le g(x)\le M$ for all $x$, then for a number $n$ fixed in advance the left side is off by less than
>
> $$(b-a)(M-m)\sqrt{\frac{\ln(2/\delta)}{2n}}$$
>
> with a chance of at least $1-\delta$.

How to read the signs: "uniform on $[a,b]$" means that all places between $a$ and $b$ are equally likely. The integral $\int_a^b g(x)\,dx$ is the area under the line $g$ from $a$ to $b$, where parts below the axis count as negative. $\delta$, delta, is the chance of failure that one allows; in the story it is $\frac1{20}$. The numbers $m$ and $M$ are bounds for the heights.

Why is it true? The mean of $g(U)$ for one place $U$ is $\frac1{b-a}\int_a^b g(x)\,dx$, the mean height. The strong law does the rest, and the band is Hoeffding's inequality of tale 10.3. For the pond one takes places in the square and $g=1$ on the water, $g=0$ on the stone.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A chance is a surface | Tap and plop | Measure shapes without a formula |
| Mean height times length | The dune and the rectangle | Find an area under a curve |
| Measure instead of count | Two heaps of results, one narrower | Half the work for the same stray |
| A hundred times the rain | One more decimal place | Know the price |
| Any number of directions | The net grows, the rain does not | Problems with many unknowns |
| The leaking gutter | A narrow band around a wrong number | Check the source before counting |

## Think about it

1. In a yard of 100 square metres 250 of 1000 drops fall on a flower bed. What is your estimate for the bed? By how much may it be off, except once in twenty? (The table says $17.2$ for 1000 drops and 400 square metres.)
2. How can one find the area of the dune if the frame is two metres long and *two* metres high? Is it a good idea to take a larger frame than necessary?
3. A computer asks a list of random numbers for its drops, and the list begins again from the start after 1000 numbers. It lets a million drops fall. How good is the answer?

::: {.answers}
**Answers.** 1. About 25 square metres. The band is a quarter of that for 400 square metres, about $4.3$. 2. Count the share of drops below the line and multiply by the frame's surface, $4$. It is right in the long run, but fewer drops hit, the share is multiplied by a larger number, and the result strays more. 3. Only as good as from one round of the list. The later drops are copies and not independent cases, and a million of them know no more than the first round.
:::

## History notes

**A game of patience.** In 1946 the mathematician Stanisław Ulam was recovering from an illness and played solitaire. He wondered how large the chance is that a Canfield solitaire with 52 cards comes out. After much time spent on calculations he asked himself if it might be more practical to lay the cards out a hundred times and count the successes. He then thought of problems in physics, told John von Neumann about the idea, and they began to plan calculations with it on the first electronic computers. In 1949 Nicholas Metropolis and Ulam published a paper with the title "The Monte Carlo method".

*Source: R. Eckhardt, "Stan Ulam, John von Neumann, and the Monte Carlo Method", Los Alamos Science, Special Issue 1987; N. Metropolis and S. Ulam, Journal of the American Statistical Association 44 (1949).*

**A needle on the floor.** The number $\pi$ can also be found with a needle. In 1777 Georges-Louis Leclerc, Comte de Buffon, described an experiment with a floor of parallel boards. Someone throws a needle on it many times and counts how often it lies across a gap. If the needle is as long as a board is wide, the chance of this is $\frac2\pi$. In a paper of 1980 an author reports that 2000 throws gave him $3.1430$. That is closer than one may usually hope for with so few throws.

*Source: MacTutor History of Mathematics, "Georges Louis Leclerc Comte de Buffon".*
