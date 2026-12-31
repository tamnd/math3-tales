---
title: The Smooth Models and the Cliff
form: 2
quote: "One cannot pour a cliff. I have poured four, and I am still sweeping."
by: "Vessolm, model maker, with a broom"
---

Vessolm the model maker wore two aprons, one over the other, so that the plaster on the outer one would not spoil the plaster on the inner one. In her yard stood long boards on trestles, and on the boards lay valleys. A school had ordered the newest. It was to be one metre long, with a flat floor, and at its right end a cliff one metre high.

Wet plaster does not stand up as a cliff. It comes down and covers the shoes. So Vessolm began with something easy, a ramp. It rose evenly from height 0 at the left end to height 1 at the right end. And every evening she went along the whole board with a scraper and followed one rule: *at each place leave as large a part of the height as the place says.* At 0.5 metres from the left end she left a half of what was there, at 0.9 metres nine tenths of it. At the end, at 1 metre, she left all of it.

On day 1 the height at the place $x$ is $x$. On day 2 it is $x\cdot x$, on day 3 it is $x^3$, and on day $n$ it is $x^n$. Places and heights are in metres.

![Figure 1. The model on four days. Each curve starts at height 0 and ends at height 1.](figs/01-en.svg)

Alice pulled her finger along one model after the other. There was no edge in any of them, and no jump. Oliver found this bad news for the school. "They are all smooth," he said. "So the finished one will be smooth too."

It sounds right. What is true of each model should be true of the last one. But there is no last one. Vessolm goes on scraping, tomorrow and the day after, and never puts the scraper away. If we want to speak of the *finished* model, we must first say what that is.

## One pin, one place

Alice stuck a pin into the board at 0.9 metres. She did not look at the rest of the valley at all. At the pin there is one number each evening, the height there: 0.9, then 0.81, then about 0.73, and so on. That is a sequence of numbers, and for sequences we know since Chapter 2 what it means to have a limit. She put in three more pins.

| Day | Height at 0.5 | at 0.9 | at 0.99 | at 1 |
|---:|---:|---:|---:|---:|
| 1 | 0.500 | 0.900 | 0.990 | 1.000 |
| 5 | 0.031 | 0.590 | 0.951 | 1.000 |
| 20 | 0.000 | 0.122 | 0.818 | 1.000 |
| 100 | 0.000 | 0.000 | 0.366 | 1.000 |
| 500 | 0.000 | 0.000 | 0.007 | 1.000 |

The numbers are rounded. A height of 0.000 is still a very thin layer of plaster. At the first three pins the heights seem to go to 0. A table only makes us suspect this, so let us look for the reason.

Stay at 0.9. After seven evenings the height is about 0.48, and that is less than a half. The next seven evenings do the same to what is left: they make it less than a half of a half. After 70 evenings it has been halved more than ten times, so less than a thousandth of a metre is left. Whatever small height you name, some number of halvings gets below it.

At 0.99 a halving is slow. It takes 69 evenings, but it comes. Does it come at each place before the end? Let $x$ be such a place. The heights there only sink, and they never get below 0, so they have a limit $L$ (Chapter 3). One more evening multiplies all heights at this place by $x$. Then the limit is multiplied by $x$ too (Chapter 2) and becomes $xL$. But it is the same sequence, only one day further on, and its limit is still $L$. So $xL=L$, and since $x$ is less than 1, this is possible only for $L=0$. In the end every place before the end sinks as low as you like.

![Figure 2. Three pins, each with its own list of heights. The pin at 0.99 needs far longer than the pin at 0.9.](figs/02-en.svg)

Now we can say what the finished model is. Go to a place, wait there, and see to which height its list settles. Write down this height. Then go to the next place. If this works at each place, we say that the models **converge pointwise**, which means point by point, and the function made of all these limits is the **pointwise limit**. It does not lie on any trestle. It is a plan in which each place has its height.

## The torn plan

For the school the plan looks like this. At each place before the end the height is 0, and at the end it is 1. So there *is* a cliff in the finished valley, one metre high, although there was none in any of the models.

![Figure 3. The plan of the finished model. The empty ring says that the floor comes as near to the end as one likes and leaves the end out. The last point stands alone at height 1.](figs/03-en.svg)

How did it get in? Put the pins closer and closer to the end, at 0.9999 and at 0.99999, and make the table in two ways. Go to the right *along a row*: the day stays the same, and the place moves to the end. The model of that day has no jump, so its heights come to 1. Go down *in a column*: the place stays the same, and the days go by. The heights come to 0.

| Day | at 0.9 | at 0.99 | at 0.9999 | the row goes to |
|---|---:|---:|---:|---:|
| 1 | 0.900 | 0.990 | 1.000 | 1 |
| 20 | 0.122 | 0.818 | 0.998 | 1 |
| 100 | 0.000 | 0.366 | 0.990 | 1 |
| the column goes to | 0 | 0 | 0 | ? |

![Figure 4. Two ways into the corner of the table. Along a row one comes to 1, down a column one comes to 0.](figs/04-en.svg)

In the corner where the question mark stands two answers meet. Let the place run to the end first, and only then the days: that gives 1. Let the days run first, and only then the place: that gives 0. In signs, with the inner limit taken first:

$$\begin{gathered}\lim_{n\to\infty}\Big(\lim_{x\to1}x^n\Big)=1,\\ \lim_{x\to1}\Big(\lim_{n\to\infty}x^n\Big)=0\quad(x<1).\end{gathered}$$

So it matters which of the two runs first. That a curve has no jump is a statement about the way along a row. But the finished model was made down the columns, and the two ways need not end at the same number.

::: {.verse}
**The Scraper**

| She left a half at half the way,
|     At nine tenths nine in ten,
| And when the end had come, next day
|     She did the same again.
|
| Each valley had a gentle rise,
|     No jump was anywhere.
| But in the plan, to our surprise,
|     A cliff was standing there.
:::

## A cliff with a top

The school was not content. The top of this cliff is a single point, and no goat can stand on it. So Vessolm took a board of two metres, and the cliff was to stand in the middle.

With the old rule alone this goes wrong. At 1.1 metres the evening rule makes the height *larger*, by a tenth each time, and in eight evenings it more than doubles. The list at this pin has no limit, so at this place there is no finished model at all. Whether a pointwise limit exists depends on the places that one asks.

She helped herself with a fraction. On day $n$ the new model has the height

$$\frac{x^n}{1+x^n}$$

at the place $x$, from 0 to 2 metres. Before the first metre $x^n$ goes to 0, so the fraction goes to 0 too. At 1 it is $\frac12$ on every day. And beyond 1? There we divide top and bottom by $x^n$ and get $1/(1+\frac1{x^n})$. Now $\frac1x$ is less than 1, so its powers go to 0, as we have just seen, and the fraction goes to 1.

![Figure 5. The long board. The models get steeper in the middle. In the plan the floor has height 0, the top has height 1, and one point stands halfway.](figs/05-en.svg)

After 100 days the height at 0.9 metres is less than a tenth of a millimetre, and at 1.1 metres it is about 0.9999 metres. That is good enough for a goat of plaster. The school got the model of day 100. This model has no jump, the plan has one.

## What passes over to the limit

So the finished model does not get everything that its models had. Which things are safe? The limit was made at each place alone, out of numbers. So it keeps what one can check at one or two places at a time with "at least" or "at most", because limits of numbers keep that.

| Each model has this | Has the limit it too? | Why |
|---|---|---|
| No height is below 0 | Yes | A limit of numbers that are at least 0 is at least 0 |
| It never goes down to the right | Yes | Compare two places on each day, then pass to the limit |
| At 0.9 the height is *more* than 0 | Not surely | "More than" can become "equal" |
| No jump | Not surely | To see a jump one has to compare a place with all places near it, not with one or two |

A finished model also has a weight and a slope. Whether these pass over is asked in Tale 14.4, with scales.

::: {.verse}
**The Pin**

| I am a pin. I keep one place.
|     I tell you, day by day,
| How high the plaster is. The rest
|     Of it lies far away.
:::

## The road so far

![Figure 6. Each place goes its own way to its limit. Some things come through, and others can get lost.](figs/06-en.svg)

On the evening of day 100 Oliver sat beside the scraped board of one metre and calculated. From which day on is the height at a pin less than a tenth of a metre? At 0.5 it was day 4, at 0.9 day 22, and at 0.99 it will be day 230. Each place had its own answer. But the painter comes once, on one day, and he paints the whole valley. Is there *one* day from which on the model is near to the plan everywhere?

## The mathematical secret

> **Pointwise convergence.** Functions $f_1,f_2,f_3,\ldots$ on a set $D$ converge pointwise to $f$ if $\lim_{n\to\infty}f_n(x)=f(x)$ for each $x$ in $D$.
>
> **With a day $N$.** For each $x$ in $D$ and each $\varepsilon>0$ there is an $N$ such that $|f_n(x)-f(x)|<\varepsilon$ for all $n\ge N$. The $N$ may depend on $\varepsilon$ *and on* $x$.
>
> **What is kept.** If $f_n\ge0$ for all $n$, then $f\ge0$. If all $f_n$ are increasing, $f$ is increasing in the weak sense: $x<y$ gives $f(x)\le f(y)$.
>
> **What can be lost.** All $f_n$ can be continuous and $f$ not. On $[0,1]$ the functions $x^n$ converge pointwise to the function that is $0$ for $x<1$ and $1$ for $x=1$.

Read $f_n(x)$ as "the height on day $n$ at the place $x$". The set $D$ holds the places that are asked, for example the board from 0 to 1. The sign $\varepsilon$ (epsilon) says how near the height has to be, and $N$ is the day from which on it is as near as that. In the second box the place is named *before* the day. Whoever names the day already knows the place, and may give a slow place a late day.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pointwise limit | A pin in one place, and a list of heights | Say what the finished model is, although no day is the last |
| Two limits in two orders | The corner of the table with two answers | Find where a jump comes in |
| It depends on the places | At 1.1 metres the height grows without end | Ask first on which set the functions converge |
| "At least" is kept, "more than" is not | A layer of plaster that gets thin and is gone | Know what may pass to the limit |
| Continuity can be lost | The last point, alone at height 1 | Do not trust a limit only because its models were smooth |

## Think about it

1. On day $n$ a model of one metre has the height $x/n$ at the place $x$. What is the plan of the finished model, and does it have a jump?
2. What if one also asks the scraped models $x^n$ at the place $x=-1$? Is there a height for the plan?
3. All models of a series have at the place 0.3 a height of less than 2 metres. Oliver says: "Then the finished model is lower than 2 metres there." Is he right?

::: {.answers}
**Answers.** 1. At each place $x/n$ goes to 0, so the plan is flat, with height 0 everywhere and no jump. Losing continuity is possible, but it does not have to happen. 2. The heights would be $-1,1,-1,1$ and so on. This list does not settle, so there is no height for the plan at $-1$. 3. Not quite. The height in the plan is *at most* 2 metres. The heights could be 1.9, 1.99, 1.999 and so on, and then it is exactly 2 metres.
:::

## History notes

**A theorem that suffers exceptions.** In his course of 1821 Augustin-Louis Cauchy stated that a convergent series of continuous functions has a continuous sum. A series is a sum without an end, and the sums of its first terms play the part of our models. Read with today's words, this is false, and our cliff shows why. Niels Henrik Abel wrote in 1826 that the theorem "suffers exceptions". Cauchy was silent about it for a long time. In 1853 he gave a changed version, in which every sum of late terms has to become small "always", and he explained why an example like that of Abel does not contradict it. He did not mention Abel. What Cauchy meant in 1821 is still debated among historians.

*Source: M. G. Katz, "A two-track tour of Cauchy's Cours", arXiv 2107.00207, section 6.*
