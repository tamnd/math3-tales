---
title: Only Two Pages
form: 2
quote: "Received: thirty boats, wet. The water was already on the bill."
by: "The lock, in a letter that came with a parcel"
---

On the first of April Oliver folded thirty paper boats, and later nobody would believe the date. The paper lay on a pile in the west room and looked old. In truth the clerk had fetched it from the cellar that morning. An old water counter had been running there for years, for nobody. Each midnight it printed a sheet with its number: so many million cubic metres have gone by so far. For March there were thirty-two sheets, from the first midnight to the last. Oliver had taken the thirty in the middle.

When the clerk came to add up the month, the boats had just gone round the bend. On the table lay the first sheet with the number 417 and the last one with the number 510.

What can you say about a month if you have only its first page and its last?

## Boats that cancel

The clerk thought that the counter could no longer help him. He would have to cut the whole month in the book How Fast into strips, and for that he needed three weeks and a box of pencils. Oliver was more hopeful. The last sheet says 510, so 510 million went by in March.

Alice asked where the 417 had come from. The counter had not been set to 0 on the first of March. It had been turning long before. What March has added is the difference, $510-417=93$.

But is it allowed to jump over thirty days like that? Let us test it with the first four, which we know from How Fast. The flow was $1+\frac t2$, and the amount after $x$ days was $x+\frac{x^2}4$. So the sheets that are now at sea said 417 at the start, and then 418.25, 420, 422.25 and 425.

| Day | Sheet before | Sheet after | Difference | Flow at noon |
|---:|---:|---:|---:|---:|
| 1 | 417 | 418.25 | 1.25 | 1.25 |
| 2 | 418.25 | 420 | 1.75 | 1.75 |
| 3 | 420 | 422.25 | 2.25 | 2.25 |
| 4 | 422.25 | 425 | 2.75 | 2.75 |

We add the differences, and we do it slowly:

$$(418.25-417)+(420-418.25)+(422.25-420)+(425-422.25)$$

The 418.25 comes once with plus and once with minus. So does the 420, and so does the 422.25. Each sheet in the middle ends one day and begins the next, so it cancels. There remains $425-417=8$, and this is the amount we found in the first tale. For the whole month it is the same with thirty sheets in place of three.

![Figure 1. The thirty-two sheets of March. The thirty in the middle are boats now. For the total one needs the first and the last.](figs/01-en.svg)

::: {.verse}
**Thirty Boats**

| A page between is counted twice.
|     With plus it ends a day,
| With minus it begins the next,
|     And takes itself away.
|
| So let the thirty sail to sea
|     And keep the two ashore.
| The first one from the last one leaves
|     The month, and nothing more.
:::

## Why this is the integral

So far this was about a counter. Now look at the last column of the table. On each day the difference is a flow of that day, the flow at noon, times one day. Must there be such a flow?

Remember Oliver's sledge in tale 8.3. It made nine kilometres in half an hour, a mean of 18 kilometres an hour, and so at some instant it did exactly 18. That is the **mean value theorem**: if a curve has a tangent at each place, then its mean slope over a stretch is also its slope at some place inside. Our curve is that of the counter. On the first day its mean slope is $1.25$, and its slope at each instant is the flow, as the last tale showed. So on the first day there was an instant with the flow 1.25. That it was noon is special to a flow that grows evenly. On another river it is some other instant, but there always is one.

![Figure 2. The curve of the counter in the first four days. The steps 1.25, 1.75, 2.25 and 2.75 stand on one another, and together they are 8.](figs/02-en.svg)

Each difference is a height of the curve in How Fast times a width. Together they are a row of rectangles, one for each day. In Chapter 10 we measured land with **boards** from inside, which take the lowest height of each strip, and with **sheets of cloth** from outside, which take the highest. For four days the boards give $1+1.5+2+2.5=7$ and the cloth gives $1.5+2+2.5+3=9$. Our row lies between them, because its heights are neither the lowest nor the highest. It gives 8.

![Figure 3. How Fast in four days. The boards give 7, the cloth gives 9. The dark row in between has the heights that the mean value theorem finds, and it gives 8.](figs/03-en.svg)

Now cut the four days into hours. The boards rise and the cloth sinks. But the row in between gives $425-417=8$ again, because the sheets in the middle still cancel. So 8 lies between the boards and the cloth for *each* way of cutting. Chapter 10 says that there is only one such number, and its name is the integral.

Nothing in this argument needed a river. It needs a function $G$ whose slope is $f$ at each place. Such a function is called an **antiderivative** of $f$. The rule is the second part of the **fundamental theorem of calculus**. In the example it says

$$\int_0^4\Bigl(1+\frac t2\Bigr)dt=G(4)-G(0)=8$$

and for any function $f$ that has an integral, and an antiderivative $G$ from $a$ to $b$:

$$\int_a^b f(x)\,dx=G(b)-G(a)$$

## Which antiderivative?

For the flow $1+\frac t2$ we now have two: $t+\frac{t^2}4$ from the archive, and $417+t+\frac{t^2}4$ from the cellar. Their curves have the same slope everywhere. In tale 8.4 we saw that two functions with the same slope on one interval differ by a fixed number. This number is in $G(b)$ and in $G(a)$, and the subtraction removes it. So we may take any antiderivative, and we take the one with the shortest formula.

![Figure 4. Two antiderivatives of the same flow. One starts at 0, the other at 5. (With 417 it would not fit on the sheet.) From day 0 to day 4 both climb by 8.](figs/04-en.svg)

Now it pays to collect them. The derivative of $\frac{x^3}3$ is $x^2$. So $\frac{x^3}3$ is an antiderivative of $x^2$, and the land under $x^2$ from 0 to 1 is $\frac13-0=\frac13$. In Chapter 10 this third cost us boards, cloth and a long sum.

| Function | An antiderivative | From, to | Subtraction | Integral |
|---|---|---|---|---:|
| $1$ | $x$ | 0, 3 | $3-0$ | $3$ |
| $x$ | $\frac{x^2}2$ | 0, 2 | $2-0$ | $2$ |
| $x^2$ | $\frac{x^3}3$ | 0, 1 | $\frac13-0$ | $\frac13$ |
| $\sqrt x$ | $\frac23x\sqrt x$ | 1, 4 | $\frac{16}3-\frac23$ | $\frac{14}3$ |
| $\frac1{x^2}$ | $-\frac1x$ | 1, 2 | $-\frac12+1$ | $\frac12$ |

Each row can be checked by the derivative of its second column. Take the fourth. The function $\frac23x\sqrt x$ is $\frac23x^{3/2}$, and by the rule for powers its slope is $\frac23\cdot\frac32x^{1/2}$, which is $\sqrt x$. At 4 it has the value $\frac23\cdot4\cdot2=\frac{16}3$, and at 1 it has the value $\frac23$. That is the use of the theorem: a question about areas becomes the question "whose slope is this?".

## When two pages are not enough

Oliver liked the last row best, and he tried it from $-1$ to $1$. The subtraction gives $-1-1=-2$. But $\frac1{x^2}$ is above 0 wherever it has a value, and land above the axis cannot be a debt.

There is a gap in the road. At $x=0$ neither $\frac1{x^2}$ nor $-\frac1x$ has a value, and near 0 the curve grows higher than any cloth. The function has no integral from $-1$ to $1$, and $-\frac1x$ has no slope at 0. So the theorem does not speak about this case, and the $-2$ means nothing.

![Figure 5. At the left the function one over x squared, which grows without a bound at 0. At the right minus one over x. It climbs on both sides, but between them the road is broken.](figs/05-en.svg)

The same can happen in a cellar. If somebody had put in a new counter in the middle of March, starting at 0, the last sheet minus the first would tell us about the change of the counter as well. Two pages alone are enough only if there was no break between them.

## The road so far

![Figure 6. Two facts about G meet in one theorem. Below are the two things to remember: which G one takes does not matter, but a gap does.](figs/06-en.svg)

::: {.verse}
**Before You Subtract**

| Two pages are enough, as long
|     As nothing broke between.
| If someone changed the counter, ask
|     What either page can mean.
|
| And if the curve goes out of sight
|     Somewhere along the track,
| Then do not trust the easy sum:
|     It sends you minus back.
:::

Two days later a parcel came from the lock. In it were thirty wet boats, flattened and in the right order, and with them the bill for March. The lock has a counter of its own. It had shown 1,207 at the start and 1,300 at the end, and so the bill said 93 million. The clerk compared this with his own number, and he hung the boats on a line to dry.

He had set aside three weeks of April for adding up March, and now they were free. He looked at the map on the wall of the corridor. It belonged half to the one room and half to the other, and the two heads of the rooms had been quarrelling about it for years.

## The mathematical secret

> **Antiderivative.** A function $G$ is an antiderivative of $f$ on an interval if $G$ is differentiable there and $G'(x)=f(x)$ at each place of the interval. Two antiderivatives of $f$ on one interval differ by a constant.
>
> **Second part of the fundamental theorem of calculus.** Let $G$ be differentiable on $[a,b]$, and let its derivative $G'$ be integrable on $[a,b]$. Then $\displaystyle\int_a^b G'(x)\,dx=G(b)-G(a)$.
>
> **Powers.** For each whole number $n\ge0$ and all real $a$ and $b$ we have $\displaystyle\int_a^b x^n\,dx=\frac{b^{n+1}-a^{n+1}}{n+1}$.

How to read the signs: the difference $G(b)-G(a)$ is often written $\bigl[G(x)\bigr]_a^b$. **Integrable** means that there is only one number between all lower sums (boards) and all upper sums (cloth).

Why this is true: cut $[a,b]$ at the points $x_0=a<x_1<\dots<x_n=b$. The small number only counts the points, and $x_k$ is the point with the number $k$. By the mean value theorem each piece has a point $c_k$ inside with $G(x_k)-G(x_{k-1})=G'(c_k)(x_k-x_{k-1})$. The value $G'(c_k)$ lies between the lower and the upper height of the piece. Add all pieces: the left sides cancel to $G(b)-G(a)$, and the right side lies between the lower and the upper sum. This holds for each way of cutting. Since $G'$ is integrable, only one number has this property.

If $f$ is continuous, then an antiderivative always exists, because the integral function of tale 11.2 is one. It need not have a formula.

The word "integrable" cannot be left out. For example, $G(x)=x^2\sin\frac1{x^2}$ with $G(0)=0$ has a derivative at each place. The sine is a wave between $-1$ and $1$, and near 0 this wave gets narrower and narrower. So the derivative has no bound there, and it has no integral in the sense of Chapter 10. There are even derivatives that have a bound and are still not integrable. This last fact we take on trust.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The middle cancels | Thirty sheets that may sail away | Add up many changes with one subtraction |
| Each change is a slope times a width | The sledge that once went as fast as its mean | See why the subtraction gives the area |
| Antiderivative | A counter for the given flow | Turn "how much land?" into "whose slope?" |
| The constant does not matter | 417 in the cellar, 1,207 at the lock | Take the shortest antiderivative |
| No gap | $\frac1{x^2}$ from $-1$ to $1$ | Do not believe in negative land above the axis |

## Think about it

1. Find $\int_{-1}^2(x^2+1)\,dx$ with an antiderivative. Then take the same antiderivative plus 417 and do it again.
2. The clerk remembers that somebody changed the counter in the middle of March. The old one stopped at 477, the new one began at 450. How much water went by in March, if the sheets at the two ends say 417 and 510?
3. The function $f$ is the slope of a function $G$ on the interval from $a$ to $b$. It has an integral there, and $G(a)=G(b)$. What is the integral of $f$? Must $f$ be 0?

::: {.answers}
**Answers.** 1. An antiderivative is $\frac{x^3}3+x$. At 2 it is $\frac{14}3$, at $-1$ it is $-\frac43$, and the difference is $\frac{18}3=6$. The 417 comes in both values and cancels. 2. Until the change $477-417=60$, after it $510-450=60$, together 120 million. The easy subtraction gives 93, and it is wrong by the jump of $450-477=-27$. 3. The integral is 0. But $f$ need not be 0. It can be above the axis for a while and below it for a while, as $f(x)=x$ from $-1$ to $1$ with $G(x)=\frac{x^2}2$.
:::

## History notes

**A bar for the subtraction.** One often writes the values at the two ends beside a bar or a bracket, as in $\bigl[G(x)\bigr]_a^b$. The notation with the bar was first used by Pierre Frédéric Sarrus in 1823, in a volume of the journal called Gergonne's *Annales*. It was used later by Moigno and by Augustin-Louis Cauchy.

*Source: "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics, University of St Andrews.*

**An answer that waited.** Isaac Newton found areas with antiderivatives, just as in the table of this tale. His work on analysis with infinite series was written in 1669 and went from hand to hand as a manuscript. It was printed in 1711, forty-two years later. MacTutor gives one reason for such delays: the publisher of Isaac Barrow's books had gone bankrupt, and after that the publishers were careful with mathematics.

*Source: J. J. O'Connor and E. F. Robertson, "A history of the calculus", MacTutor History of Mathematics, University of St Andrews.*
