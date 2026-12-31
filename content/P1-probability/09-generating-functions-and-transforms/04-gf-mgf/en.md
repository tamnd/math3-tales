---
title: One Curve with All Means
form: 2
quote: "Please ring only once. We heard you the first time, and we are looking for the door."
by: "Notice beside the bell of the archive"
---

The bell of the archive rang on average once in three hours, and as it seemed, never while anybody waited for it. On Wednesday afternoon three people waited for it. The family book of the Quinces lay on the table, closed and ready, with Oliver's ribbon as a bookmark, and somebody was to fetch it.

The archivist knew the waiting time well. It has the law of the lamp that does not get old (chapter 6): however long one has waited, the rest still takes three hours on average. So he unwrapped a sandwich. Oliver, who cannot sit still, wanted to hang the waiting time on the last free hanger. It would show the mean and the spread at once.

But the pegs on a hanger have the numbers $0$, $1$, $2$ and so on. A wait can take $2.5$ hours, or $2.51$. Where does one hang such a value?

![Figure 1. Waiting for the bell. The book is ready, and the sandwich is not yet finished.](figs/01-en.svg)

## A rail in place of the pegs

Oliver first tried something smaller. The clock on the wall is wrong each morning, and not always by a whole number of minutes:

| The clock is wrong by (minutes) | $-1$ | $0.5$ | $2$ |
|---|---:|---:|---:|
| Chance | 0.3 | 0.5 | 0.2 |

Let $X$ be this error. A minus says that the clock is slow. Alice took the pegs off the hanger and put a smooth rail in their place, with clips that can sit at each point, also to the left of $0$. The factor at the point $x$ is $s^x$, as before. This makes sense for each positive $s$:

$$0.3\,s^{-1}+0.5\,s^{0.5}+0.2\,s^2$$

![Figure 2. The hanger with a rail. A clip can sit at each point.](figs/02-en.svg)

One thing is still a nuisance. In tale 9.1 the slope at $1$ gave the mean, but the second slope gave the mean of $X(X-1)$, and one had to repair it. The reason is that the derivative of $s^x$ is $x\,s^{x-1}$. The exponent changes, and next time another factor comes down.

There is a function that does not change when one takes its slope: the exponential function. So we write $s$ as $e^t$, with a new number $t$. Then $s^x$ becomes $e^{tx}$, and its derivative with respect to $t$ is $x\,e^{tx}$. Exactly one factor $x$ comes down, and the rest stays as it was. The place $s=1$ is now $t=0$, because $e^0=1$.

$$M(t)=0.3\,e^{-t}+0.5\,e^{0.5t}+0.2\,e^{2t}$$

At $t=0$ all exponentials are $1$. The first slope there is $0.3\cdot(-1)+0.5\cdot0.5+0.2\cdot2=0.35$, the mean. On average the clock is about a third of a minute fast. For the second slope the same factors come down once more: $0.3\cdot1+0.5\cdot0.25+0.2\cdot4=1.225$. This is the mean of $X^2$, without any repair. The third slope is the mean of $X^3$, and so on.

The means of $X$, $X^2$, $X^3$ and all further powers are called the **moments** of $X$. So the function that makes them has the name **moment generating function**:

$$M(t)=\text{the mean of }e^{tX}$$

## Oliver hangs 180 tickets

Back to the bell. Oliver divided three hours into minutes and wrote a ticket for each of them. On it he wanted to put the chance that the bell rings exactly at that moment, and not a hair earlier or later. For minute $1$ this chance is $0$. For minute $2$ it is $0$ too. After $180$ tickets he added them up, and the sum was $0$.

A waiting time has no steps, and each exact moment has the chance $0$. What it has is a thickness (chapter 3). For a mean of three hours, the thickness at $x$ hours is $\frac13e^{-x/3}$. The chance of a short piece of time is thickness times length, a thin strip of area. So we do here for each strip what we did for a ticket: multiply it by the factor $e^{tx}$ of its place, then add up. A sum over thinner and thinner strips is an integral, and it is an area:

$$M(t)=\int_0^\infty e^{tx}\cdot\tfrac13e^{-x/3}\,dx=\tfrac13\int_0^\infty e^{-\left(\frac13-t\right)x}\,dx$$

The area under $e^{-cx}$ from $0$ on is $\frac1c$ for each positive $c$ (chapter 6). Here $c=\frac13-t$, and the factor $\frac13$ still stands in front:

$$M(t)=\frac{\frac13}{\frac13-t}=\frac1{1-3t}\qquad\text{for }t<\tfrac13$$

(In the last step, top and bottom are multiplied by $3$.) For example, $M\left(\frac16\right)=2$. The factor $e^{x/6}$ makes the area twice as large.

![Figure 3. Blue: the thickness of the wait. The area under it is 1. Orange: the same after the factor for t = 1/6. The whole area under the orange curve is 2.](figs/03-en.svg)

For $t\ge\frac13$ the factor grows at least as fast as the thickness falls. The strips no longer get lower, and the area is infinite. So the curve ends at $\frac13$.

## Slopes, and a way without slopes

Write $\frac1{1-3t}$ as $(1-3t)^{-1}$. Each time one takes the slope, the exponent comes down as a factor, and so does the $-3$ that stands before $t$. The first time this gives $(-1)\cdot(-3)=3$, the second time $(-2)\cdot(-3)=6$, the third time $(-3)\cdot(-3)=9$. So the slopes are $\frac3{(1-3t)^2}$, then $\frac{18}{(1-3t)^3}$, then $\frac{162}{(1-3t)^4}$. At $t=0$ we read $3$, $18$ and $162$. The mean is $3$ hours, as it should be. The variance is the mean of the square minus the square of the mean, $18-9=9$, so the standard deviation is $3$ hours too.

![Figure 4. The curve of the bell. Its slope at 0 is the mean, and it climbs without end near 1/3.](figs/04-en.svg)

There is a still quicker way. The exponential function is a series, $e^{tX}=1+tX+\frac{t^2X^2}2+\frac{t^3X^3}6+\dots$ Take the mean of each term:

$$M(t)=1+t\cdot\mathbb E[X]+\frac{t^2}2\cdot\mathbb E[X^2]+\frac{t^3}6\cdot\mathbb E[X^3]+\dots$$

Here $\mathbb E$ means "the mean of". That one may take the mean term by term in an endless series is not self-evident. It is allowed if $M(t)$ is finite in a piece around $0$, to the left and to the right. We take this on trust. The proof is in the Math 3.0 handbook, the textbook behind these tales, in section 9.4.

On the other side, $\frac1{1-3t}$ is a geometric series, $1+3t+9t^2+27t^3+81t^4+\dots$ Now compare, power by power:

| Power of $t$ | In $\frac1{1-3t}$ | In the series of means | So the mean is |
|---|---:|---:|---:|
| $t$ | 3 | $\mathbb E[X]$ | 3 |
| $t^2$ | 9 | $\frac12\mathbb E[X^2]$ | 18 |
| $t^3$ | 27 | $\frac16\mathbb E[X^3]$ | 162 |
| $t^4$ | 81 | $\frac1{24}\mathbb E[X^4]$ | 1,944 |

One short fraction holds all these means.

::: {.verse}
**The Sandwich**

| The archivist unwrapped his bread.
| "The bell will ring at once," he said.
| It did not ring. He ate one half.
| The clock looked down and seemed to laugh.
| He ate the rest. He shook the cloth.
| The bell hung still. He watched a moth.
| Then, broom in hand and crumbs all round,
| He heard at last the ringing sound.
:::

## The hill moves a little

Does it work for the hill as well, the curve of small errors from chapter 6? Take the hill with the mean $0$ and the standard deviation $1$. Its thickness is a constant times $e^{-x^2/2}$. We multiply by $e^{tx}$ and look at the exponent:

$$tx-\tfrac12x^2=\tfrac12t^2-\tfrac12(x-t)^2$$

You can check it by multiplying out the square on the right. The part $-\frac12(x-t)^2$ is the old hill, moved to the right by $t$. A move does not change an area, so this part gives the area $1$. The part $\frac12t^2$ does not contain $x$. It makes each strip higher by the same factor $e^{t^2/2}$. So the area becomes

$$M(t)=e^{t^2/2}=1+\frac{t^2}2+\frac{t^4}8+\dots$$

![Figure 5. The hill before and after the factor for t = 1. It has moved by 1, and the whole area under it is now about 1.65.](figs/05-en.svg)

There is no $t$ and no $t^3$, so the means of $X$ and $X^3$ are $0$. The mean of $X^2$ is $2\cdot\frac12=1$. And the mean of $X^4$ is $24\cdot\frac18=3$. The third moment is there to show whether a law leans to one side, and the fourth how heavy its tails are.

## Sums again, and a law that refuses

The rule of tale 9.2 stays: for independent $X$ and $Y$ the function of $X+Y$ is the product. The reason is the same, $e^{t(X+Y)}=e^{tX}\cdot e^{tY}$. The time until the second ring is the sum of two independent waits, so its function is $\frac1{(1-3t)^2}$. Its slope at $0$ is $2\cdot3=6$, six hours on average.

But not each law has such a curve. The town council needs at least one day for an answer, and the thickness at $x$ days is $\frac1{x^2}$ from there on. This is a proper law: the area from $1$ on is $1$. Now take a tiny $t$ such as $0.01$ and multiply by $e^{0.01x}$:

| Days $x$ | 10 | 100 | 1,000 | 2,000 | 3,000 |
|---|---:|---:|---:|---:|---:|
| $e^{0.01x}\cdot\frac1{x^2}$ | 0.011 | 0.0003 | 0.022 | 121 | 1,200,000 |

At first the tail falls, but then the exponential wins. The area is infinite, and so it is for each positive $t$, because an exponential function in the end grows faster than each power. To the right of $0$ there is no curve, so our way to read slopes at $0$ is closed. And this law has not even a finite mean that one could read. The bell and the hill have thin tails, and that is why it worked for them.

![Figure 6. The council's law after the factor for t = 0.01. For a long time the curve lies close to 0, and then it leaves the page.](figs/06-en.svg)

## The road so far

![Figure 7. From pegs to a rail, and from one curve to the means of all powers.](figs/07-en.svg)

At a quarter to six the bell rang. It was Clement Quince. He put the book under his arm, thanked everybody, and pushed the door of the cupboard shut with his foot. Something fell on the floor and rolled under the table. Alice picked it up. It was a screw.

She turned it between her fingers and thought of the curves. From the hanger of the umbrellas one could take back every ticket. From the curve of the bell we have so far read only means. If two things have the same curve, do they have the same law? And if they have the same law, are they the same things?

## The mathematical secret

> **Moment generating function:** $M_X(t)=\mathbb E\big[e^{tX}\big]$, for each $t$ for which this mean is finite. Always $M_X(0)=1$. For a count, $M_X(t)=G_X(e^t)$.
>
> **Moments:** if $M_X$ is finite in an interval around $0$, then all moments exist, and there
>
> $$M_X(t)=\sum_{j\ge0}\frac{\mathbb E[X^j]}{j!}\,t^j.$$
>
> So $M_X'(0)=\mathbb E[X]$, $M_X''(0)=\mathbb E[X^2]$, and the $j$-th derivative at $0$ is $\mathbb E[X^j]$.
>
> **Sums:** if $X$ and $Y$ are independent, then $M_{X+Y}(t)=M_X(t)\,M_Y(t)$ where both are finite.
>
> **Two examples:** the exponential law with the mean $a$ has $\dfrac1{1-at}$ for $t<\dfrac1a$. The normal law with the mean $0$ and the variance $1$ has $e^{t^2/2}$ for each $t$.

How to read the signs: $j!$ is $1\cdot2\cdots j$, and $0!=1$. The number $\mathbb E[X^j]$ is the moment of order $j$. The handbook calls the exponential law by its rate, which is $\frac1a$. An error $X$ with the mean $b$ and the standard deviation $c$ is $b+cZ$ with an error $Z$ of the plain hill. Its function is $e^{bt}\cdot e^{c^2t^2/2}$, because $e^{tX}=e^{bt}\cdot e^{(ct)Z}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $e^{tx}$ in place of $s^k$ | A rail with clips | Hang up each value, also $-1$ and $2.5$ |
| Slopes at $0$ | One factor $x$ comes down each time | Read the moments |
| Integral with a thickness | Thin strips, each with its factor | Do the same for laws without steps |
| Compare the series | The table with $3$, $9$, $27$, $81$ | Get all moments without integrals |
| The moved hill | A step to the right, and higher | Remember $e^{t^2/2}$ |
| Infinite function | The answer from the council | Know when there is nothing to read |

## Think about it

1. A fair coin gives $+1$ for heads and $-1$ for tails. Its function is $\frac12e^t+\frac12e^{-t}$. Find the first four moments. (You need no derivative if you look at the values.)
2. Oliver has a law with $M(t)=\frac1{(1-2t)^3}$ for $t<\frac12$. What is its mean? Which three independent waits have a sum with this function?
3. We have waited two hours for the bell. A colleague says: "Then it is only one more hour on average." Why does the archivist open his second sandwich?

::: {.answers}
**Answers.** 1. $X$ and $X^3$ are $1$ or $-1$ with equal chances, so their means are $0$. $X^2$ and $X^4$ are always $1$, so their means are $1$. The series $1+\frac{t^2}2+\frac{t^4}{24}+\dots$ says the same. 2. The slope is $\frac{6}{(1-2t)^4}$, at $0$ it is $6$. Three waits like the one for the bell, but with the mean $2$, have the product $\frac1{1-2t}\cdot\frac1{1-2t}\cdot\frac1{1-2t}$. 3. This law does not remember. After two hours the rest has the same law as a new wait, so it still takes three hours on average.
:::

## History notes

**A name that moved.** The name "moment generating function" came late. The oldest English use that Jeff Miller's collection of mathematical words gives is by R. A. Fisher in 1929, and he probably took it from V. Romanovsky, who had written *la fonction génératrice des moments* in 1925. Some papers of the 1930s used the name for a neighbour, the function with the imaginary number $i$ in the exponent, which exists for each law. That one is now called the characteristic function. Henri Poincaré had used the words *fonction caractéristique* in 1912, but for our function of today.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", pages C and M, MacTutor History of Mathematics, University of St Andrews.*
