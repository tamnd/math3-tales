---
title: The Last Drop
form: 2
quote: "My twos have no tail."
by: "The clerk of the archive, over a page that was perfectly correct"
---

Cocoa is not ink, but it covers the same amount of paper. The clerk of the archive had gone to lunch, under his third hat, the private one. Alice and Oliver were to watch the pen for him. Oliver watched it with a full cup. When he had put the cup up again, the first page of the book How Fast was brown from day 0 to day 4. Then somebody rang at the front desk. It was a messenger from the lock, and he was in a hurry. "The flow at the end of the second day, please," he said.

It had been on that page. The clerk would be away for an hour. The book How Much lay in the other room, dry and clean. But no flow is written in it, only the water that has gone by.

Can one read in How Much what is no longer written in How Fast?

## Across the corridor

Alice took the wet book under her arm and carried it across the corridor to the west room. In all the years of the archive nobody had done this. Professor Abel had held only copies against his window. Now the two books themselves lay side by side.

The dry page shows the curve of the last tale. Up to the time $x$ the amount $F(x)=x+\frac{x^2}4$ has gone by, in million cubic metres, as long as $x$ is not more than 4.

Oliver looked for day 2 and found 3 million. He divided: 3 million in 2 days, and so the flow was 1.5. The messenger already had his pencil ready when Alice asked what the river had been doing on the first morning. It had been slow. The flow had grown for two days, and 1.5 is the mean of the slow hours and the fast ones. The messenger did not want the mean. He wanted the end of the second day, and the water of the first morning had long gone to the sea.

![Figure 1. The page of How Much. The dashed line climbs at 1.5 a day, the mean of the first two days. The dark line climbs as the curve itself does at day 2.](figs/01-en.svg)

So we ask only the last water. Which part of the amount came just around day 2? Take the time $h$ after day 2. The water that goes by in it is $F(2+h)-F(2)$. For a tenth of a day this is $3.2025-3$, that is 0.2025 million. Divided by the tenth, this gives 2.025 million a day.

| Time $h$ after day 2 (days) | Water in this time | Divided by $h$ |
|---:|---:|---:|
| 1 | 2.25 | 2.25 |
| 0.5 | 1.0625 | 2.125 |
| 0.1 | 0.2025 | 2.025 |
| 0.01 | 0.020025 | 2.0025 |

The last column goes to 2. From the other side it does the same: the last tenth of a day before day 2 gives 1.975. We know this from Chapter 7. A change divided by its time, for shorter and shorter times, leads to the **derivative** $F'(2)$, and on the curve it is the slope at that place. The derivative of How Much at day 2 is 2, and 2 is what had stood in How Fast. The messenger wrote it down and ran.

What had just happened has a name. It is the first part of the **fundamental theorem of calculus**: the integral function of $f$ grows, at each place where $f$ is continuous, at the rate that $f$ has there.

## Why it had to be 2

A table can lead somewhere by accident. So let us look at the last strip itself.

![Figure 2. The strip after day 2, half a day wide, drawn large. The water in it lies between two rectangles: one with the lowest flow, 2, and one with the highest, 2.25.](figs/02-en.svg)

In the half day after day 2 the flow was at least 2 and at most 2.25. So the water in the strip is at least $2\cdot0.5$ and at most $2.25\cdot0.5$. We divide by the width 0.5, and the width drops out. The quotient lies between 2 and 2.25. The table says 2.125.

It is the same with each width. The water divided by $h$ is caught between the lowest and the highest flow of the strip. If the strip gets thinner, these two come together, because near day 2 the flow is near 2. You name an error, say 0.01. The flow is $1+\frac t2$, so it changes by half of the time that passes. I answer with 0.02 days, about half an hour, because in this time the flow changes by $\frac{0.02}2=0.01$. So for strips no wider than that, to the right or to the left of day 2, the quotient misses 2 by at most 0.01.

This is the whole reason, and it needs no straight line. It only needs that the flow near a place is near the flow at this place. That is what **continuous** means.

::: {.verse}
**How Much Explains Itself**

| "The days gone by have made me large,"
|     The old How Much would say.
| "How fast I grow, I ask the drop
|     That passes here today.
|
| "It may be large, it may be small,
|     I take it as it flows,
| And when How Fast writes two, then two
|     Is how my total grows."
:::

## The whole page

If this works at day 2, it works at each other place of the brown page. We take any time $x$ in the first four days and a short time $h$. Until $x+h$ the amount is $x+h+\frac{(x+h)^2}4$, and $(x+h)^2$ is $x^2+2xh+h^2$. Take away the amount until $x$, which is $x+\frac{x^2}4$. The water of the strip remains:

$$F(x+h)-F(x)=h+\frac{2xh+h^2}4$$

Divided by $h$ this is $1+\frac x2+\frac h4$. When $h$ goes to 0, there remains

$$F'(x)=1+\frac x2$$

This is the page that the cocoa had covered. Oliver took a clean sheet, a ruler and the clerk's pen, and wrote it all down again.

![Figure 3. Above, the page of How Much. From a dot the tangent goes one day to the right, and it climbs by the slope. Below, the page of How Fast that Oliver wrote again. The slope above is the height below.](figs/03-en.svg)

| End of day | How Much | Slope there | Written again in How Fast |
|---:|---:|---:|---:|
| 0 (start) | 0 | 1 | 1 |
| 1 | 1.25 | 1.5 | 1.5 |
| 2 | 3 | 2 | 2 |
| 3 | 5.25 | 2.5 | 2.5 |
| 4 | 8 | 3 | 3 |

For the end of day 4 this page has only the water before. The water after it stands on the next page, which was dry, and there the slope at day 4 comes out as 3 too.

## What How Much cannot say

Would it work on every page? They tried the last one, where the water turned back at day 8. Before day 8 the slope goes to 1, and after it the slope is $-1$. The curve has a corner there, and a corner has no derivative. How Much still says what How Fast wrote just before and just after. It cannot say what the pen wrote at the instant of the jump.

![Figure 4. How Much around day 8. From the left the slope is 1, from the right it is minus 1. At the corner there are two answers.](figs/04-en.svg)

There is a mistake that How Much does not even notice. In his hurry Oliver had written the 2.5 at the end of day 3 without its point. For one instant, on paper, the river flowed at 25. Alice worked out what this changes in How Much. One instant has the width 0, and 0 times 25 is 0. So nothing changes, and the slope at day 3 is 2.5, whatever the ink says. Oliver put the point in.

![Figure 5. One wrong entry, at one instant. How Fast shows a dot at 25. This is far above the sheet, so the line to it is broken. How Much is the same curve as before.](figs/05-en.svg)

## The road so far

![Figure 6. From the last strip to the slope. At the end the road forks, and what How Much can say depends on How Fast at that place.](figs/06-en.svg)

::: {.verse}
**Two Exceptions**

| "When How Fast jumps," said old How Much,
|     "My curve is bent instead.
| One slope is for the drop behind,
|     And one for that ahead.
|
| "And if one entry, only one,
|     Is wrong by any sum,
| I never know, for in no time
|     No water here can come."
:::

The clerk came back from lunch and changed his hat. He went through the clean page from top to bottom, and he found every number right. Then he took out his glasses and went through it a second time. It was correct, he said, but it was not his. His twos have no tail. Oliver looked at his shoes, and there was cocoa on them too.

The clerk was not angry. But the total of the whole of March was due, and he put a box of pencils before Oliver, thirty-one of them, one for each day of strips. Oliver sharpened the first one slowly and looked across the corridor. Perhaps the dry book knew something about sums as well.

## The mathematical secret

> **First part of the fundamental theorem of calculus.** Let $f$ be integrable on $[a,b]$ and $\displaystyle F(x)=\int_a^x f(t)\,dt$. If $f$ is continuous at the place $c$ in $[a,b]$, then $F$ is differentiable at $c$, and $F'(c)=f(c)$. At the ends $a$ and $b$ this means the derivative from one side.
>
> **For a continuous function.** If $f$ is continuous on $[a,b]$, then $F'(x)=f(x)$ for each $x$ in $[a,b]$. So each continuous function is the derivative of a function, its own integral function.
>
> **Other ends.** If $f$ is continuous, then the integral from $x$ to $b$ has the derivative $-f(x)$. If the upper end is $u(x)$ and $u$ is differentiable, then the integral from $a$ to $u(x)$ has the derivative $f(u(x))\cdot u'(x)$.

How to read the signs: **differentiable** at $c$ means that the quotient $\frac{F(c+h)-F(c)}h$ has a limit when $h$ goes to 0, and this limit is $F'(c)$.

Why this is true: let $\varepsilon>0$ be an error. Because $f$ is continuous at $c$, there is a $\delta>0$ such that $f(t)$ differs from $f(c)$ by at most $\varepsilon$ for all $t$ in $[a,b]$ that are nearer to $c$ than $\delta$. For $0<h<\delta$ the strip from $c$ to $c+h$ then lies between $(f(c)-\varepsilon)h$ and $(f(c)+\varepsilon)h$. Divide by $h$: the quotient differs from $f(c)$ by at most $\varepsilon$. For $-\delta<h<0$ take the strip from $c+h$ to $c$. Its width is $-h$, and $F(c+h)-F(c)$ is minus its area. The two minus signs cancel, and the result is the same.

For the other ends: the integral from $x$ to $b$ is $F(b)-F(x)$, and the first term is a fixed number. The integral from $a$ to $u(x)$ is $F(u(x))$. The chain rule of Chapter 7 says that a function inside a function has the outer slope times the inner slope, and this gives the rule. For example, let the end be $2x$. When $x$ grows by $h$, the end moves on by $2h$, so the new strip is twice as wide. The amount grows at the rate $f(2x)\cdot2$.

The theorem also helps where no formula does. Take $f(t)=\sqrt{1+t^4}$. For its area from 0 to $x$ there is no formula made of the functions that we know. We take this on trust, because the proof is long. But we know how fast the area grows: at $x=1$ at the rate $\sqrt2$, about 1.41.

If $f$ is not continuous at $c$, then the theorem says nothing there. $F$ may have a corner, as at day 8. It may also have a derivative that is not $f(c)$, as at the wrong entry.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $F'(c)=f(c)$ | Only the last drop says how fast the total grows | Get How Fast back from How Much |
| The mean is not the rate | 1.5 for two days, 2 at the end of them | Do not divide the whole amount by the whole time |
| Caught between lowest and highest | A strip between two rectangles | See why it is true, for each continuous function |
| A jump makes a corner | The day on which the water turned | Know where there is no derivative |
| One wrong entry leaves no trace | 25 without its point | Not to expect too much from an integral |
| Without a formula | $\sqrt{1+t^4}$ | Know the rate even if the area has no formula |

## Think about it

1. A flow is $f(t)=t(4-t)$ from $t=0$ on. Where is the amount $F(x)=\int_0^x f(t)\,dt$ largest for $x$ from 0 to 6? You need not find $F$.
2. Let $G(x)=\int_0^{x^2}\bigl(1+\frac t2\bigr)dt$ for $x$ from 0 to 2. Find $G'(1)$ with the rule for other ends. Then work out $G(x)$ and check.
3. Oliver says: "If $F'(c)$ exists, then it is $f(c)$." Find a place in the tale where he is wrong.

::: {.answers}
**Answers.** 1. The rate of $F$ is $f$. It is above 0 between 0 and 4 and below 0 after 4. So $F$ climbs until 4 and goes down after it, and the largest amount is at $x=4$. 2. The end is $u(x)=x^2$ with $u'(x)=2x$. So $G'(x)=\bigl(1+\frac{x^2}2\bigr)2x=2x+x^3$, and $G'(1)=3$. Check: $G(x)=x^2+\frac{x^4}4$, and its derivative is $2x+x^3$. 3. The wrong entry: with $f(3)=25$ the derivative $F'(3)$ exists and is 2.5.
:::

## History notes

**Who saw it first?** Two operations, one for areas and one for tangents, had been studied separately for a long time. James Gregory's book *Geometriae pars universalis* appeared in Padua in 1668, and it contains the first known proof that the one is the inverse of the other. Isaac Barrow, whose geometrical lectures came out in 1670, knew this too, although he never stated the theorem in so many words. Isaac Newton had stated it in full in a tract of October 1666. Many mathematicians saw the tract, but it was not published at the time.

*Source: J. J. O'Connor and E. F. Robertson, "James Gregory" and "A history of the calculus", MacTutor History of Mathematics, University of St Andrews.*
