---
title: Wick by Wick
form: 2
quote: "From mark zero to mark one I climb one span. In all these years nobody has asked me."
by: "Wick number one, in its first conversation"
---

Alice held the lath against the wall until it touched the curve of light at mark $0.5$ and lay below it everywhere else. The lower end came down to the floor exactly at mark $0$. So on the way from mark $0$ to mark $0.5$ the lath climbs $2$ spans, and that is $4$ spans for a full $1$ on the line of marks. The slope of the curve at mark $0.5$ is $4$.

Next to her the lamp keeper turned a wick up and down. "I have endlessly many of these," he said, "and I know each one by its first name. Can you not ask them?"

## The answers of the wicks

It was the first lamp again, with the label $1$ on each wick, and its curve is $\frac1{1-x}$. When only wick $n$ burns, one sees the curve $x^n$ on the wall, and its slope at mark $x$ is $nx^{n-1}$. This is the old rule for powers: $x^3$ has the slope $3x^2$. So one can ask each wick for its slope at mark $0.5$. The keeper let one wick burn at a time, and Alice wrote down the answers.

| Wick | Its curve | Its slope | At mark 0.5 | Sum so far |
|---:|---|---|---:|---:|
| 0 | $1$ | $0$ | 0 | 0 |
| 1 | $x$ | $1$ | 1 | 1 |
| 2 | $x^2$ | $2x$ | 1 | 2 |
| 3 | $x^3$ | $3x^2$ | 3/4 | 2.75 |
| 4 | $x^4$ | $4x^3$ | 1/2 | 3.25 |
| 5 | $x^5$ | $5x^4$ | 5/16 | 3.56 |

After wick $10$ the sum is $3.98$, and after wick $20$ it is $4.0000$. The wicks and the lath agree. It seems that one may take the slope wick by wick.

![Figure 1. The lath touches the curve at mark 0.5 and meets the floor at mark 0. It climbs 2 spans in half a mark.](figs/01-en.svg)

![Figure 2. Four wicks, each one alone on the wall. The short line shows the slope at mark 0.5. Wick 0 is left out: its line is flat.](figs/02-en.svg)

Six rows and a good ending are no proof. For a sum with a last part the rule is old: the slope of a sum is the sum of the slopes. For an endless sum it can fail.

Take the wave $\sin x$. It begins at mark $0$ with the slope $1$. The wave $\frac{\sin(nx)}n$ is $n$ times as low and runs $n$ times as fast, so at mark $0$ it has the slope $1$ too. Now build a sum. Its first share is wave $1$, and each later share is the difference between the next wave and the one before. Then the height after $n$ shares is wave $n$. It is at most $\frac1n$ of a span high, so the sum is a flat line with the slope $0$. But at mark $0$ the first share has the slope $1$ and each later one has the slope $1-1=0$. The slopes of the shares add up to $1$, and the sum has the slope $0$.

![Figure 3. The waves 1, 3 and 9. Each one is the height of the sum after so many shares. They get lower and lower, and at mark 0 each of them starts with the slope 1.](figs/03-en.svg)

A small error in the height can therefore hide a large error in the slope. With areas this cannot happen.

## First the area

Tie a rope at mark $r$ inside the ring, as in the last tale, and light so many wicks that nobody behind the rope misses more than a hair. How wrong is then the area between the floor and the curve, from mark $0$ to a mark $x$ behind the rope? The part that is missing lies in a strip that is at most a hair high and at most $r$ long. So its area is at most a hair times $r$.

Take $11$ wicks and the marks from $0$ to $0.5$. At most $\frac1{1024}$ of a span is missing in the height, and so at most $\frac1{2048}$ in the area. A thinner hair makes it as small as we like.

But for a finite number of wicks the area of the sum is the sum of the areas. The area under $c_nx^n$ from mark $0$ to mark $x$ is $c_n\frac{x^{n+1}}{n+1}$, for this is the curve that starts at $0$ and has the slope $c_nx^n$. So with all wicks the area is

$$c_0x+c_1\frac{x^2}2+c_2\frac{x^3}3+c_3\frac{x^4}4+\cdots$$

One may take the area wick by wick. (To the left of mark $0$ the same strip is there, and only the sign of the areas follows the rule for walking backwards.)

![Figure 4. The area under the curve from mark 0 to mark 0.5, in layers. Each wick adds its own layer, and the thin rest at the top is what the later wicks still bring.](figs/04-en.svg)

## Then the slope, through the area

Now comes the trick. Write the slopes of the wicks as a new lamp:

$$g(x)=c_1+2c_2x+3c_3x^2+4c_4x^3+\cdots$$

We call it the *slope lamp*. For the first lamp its labels are $1,2,3,4,\ldots$. It is a lamp like all others, so we may take the area under its curve wick by wick. And what is the area of its shares from mark $0$ to mark $x$? Let $t$ stand for the marks between $0$ and $x$. Under $c_1$ the area is $c_1x$, under $2c_2t$ it is $c_2x^2$, under $3c_3t^2$ it is $c_3x^3$. These are the shares of the old lamp! Only $c_0$ is missing. So

$$\text{area under }g\text{ from }0\text{ to }x\;=\;f(x)-c_0.$$

The rest is the great theorem of an earlier chapter, the one that joins areas and slopes. If the right edge $x$ of an area moves, the area grows as fast as the curve is high at $x$. For this the curve must be continuous, and the curve of a lamp is: we saw it behind the rope. So the left side has the slope $g(x)$, and the right side has the slope of $f$. They are the same thing, so the slope of $f$ at $x$ is $g(x)$.

One hole is still open. Can the slope lamp be read in the same ring? Its labels are larger, for $n$ stands before each $c_n$. Take a mark $x$ in the ring and a rope at $r$ a little farther out. At the rope the shares of the old lamp are all below some bound $M$. At mark $x$ they are smaller by the factor $q^n$, where $q=\frac{|x|}r$ is less than $1$. So the slope of wick $n$, times $|x|$, is at most $M\,n\,q^n$. Now $n$ grows and $q^n$ shrinks. Who wins? Try $q=0.9$.

| Wick $n$ | 1 | 5 | 10 | 20 | 50 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| $n\cdot0.9^n$ | 0.90 | 2.95 | 3.49 | 2.43 | 0.26 | 0.003 |

From wick $n$ to the next one the bound changes by the factor $\frac{n+1}n\cdot0.9$. From wick $19$ on this is less than $0.95$, and then the bounds sink at least as fast as a geometric series. So their total is finite. For another $q$ below $1$ the same happens, only sooner or later. The slope lamp can be read in the whole ring.

It cannot be read farther out. To take areas never makes a ring smaller, for each share is only multiplied by $x$ and divided by $n+1$. And the area lamp of the slope lamp is the old lamp. So the lamp, its slope lamp and its area lamp all have the same $R$.

![Figure 5. From a lamp to its slopes and back to it through the areas.](figs/05-en.svg)

::: {.verse}
**Ask One Wick**

| Ask one wick, and it will say
|     How its own line goes.
| Add what all have said that way,
|     And the whole slope shows.
|
| Take the areas first of all,
|     Bands will hold them tight.
| Move their edge along the wall,
|     And the slope comes right.
:::

## The labels stand on the wall

The slope lamp is a lamp, so it has a slope lamp too, and this one has one again. The curve of a power series can be differentiated as often as one likes, and nowhere in the ring has it a corner.

And there is a present in it. Go to mark $0$. There each wick is silent except wick $0$, so the height is $c_0$. In the slope lamp each wick is silent at mark $0$ except the first, so the slope there is $c_1$. One slope lamp further we read $2c_2$, and then $3\cdot2\,c_3$.

| At mark 0 one measures | One finds | So the label is |
|---|---|---|
| the height | $c_0$ | the height |
| the slope | $c_1$ | the slope |
| the slope of the slope | $2c_2$ | the result, divided by $2$ |
| the third slope | $6c_3$ | the result, divided by $6$ |
| the slope number $n$ | $n!\,c_n$ | the result, divided by $n!$ |

So the curve gives away its labels. Two lamps above mark $0$ that make the same curve near this mark have the same label on each wick. This is useful in the other direction too: however one has found a series for a curve, by a trick or by hard work, it is the only one.

## An area that nobody could name

The keeper had a use for the areas at once. How large is the area under the curve $\frac1{1-x}$ from mark $0$ to mark $0.5$? No polynomial and no fraction of polynomials has the slope $\frac1{1-x}$ (this we take on trust), so the usual way through a known curve is closed. But the wicks know: the area of wick $n$ is $\frac1{(n+1)2^{n+1}}$, and the sum begins

$$\frac12+\frac18+\frac1{24}+\frac1{64}+\frac1{160}+\cdots$$

Ten wicks give $0.693065$. What is missing is $\frac1{11\cdot2^{11}}$ and smaller parts, each at most half of the one before, so together at most $\frac1{11\cdot2^{10}}$, less than $0.0001$. With twenty wicks the sum is $0.6931471$, and less than $0.00000005$ is missing. The next chapter gives this number a name, $\ln2$, the natural logarithm of $2$. That the two are the same we take on trust until then.

One thing the rule does not promise. The number $R$ stays the same, but the two marks at the edge can change.

| Lamp with R = 1 | Shares | At mark 1 | At mark −1 |
|---|---|---|---|
| a lamp | $\frac{x^n}{n^2}$ | can be read | can be read |
| its slope lamp | $\frac{x^{n-1}}n$ | dark | can be read |
| the slope lamp of that | $\frac{(n-1)x^{n-2}}n$ | dark | dark |

With each slope the shares get larger and an edge can go dark. With each area they get smaller and an edge can become readable. Inside the ring nothing of this happens.

## The road so far

![Figure 6. The band gives the areas, and the areas give the slopes. The areas lead on to a number, and the slopes to the labels.](figs/06-en.svg)

The next morning a customer stood in the door with a roll of paper. On it he had drawn a curve, and he wished for a lamp that throws exactly this curve on the wall. Until now each lamp had come first and its curve second. "The labels we can read off at mark $0$," said Alice. "And if we hang them on the wicks," asked Oliver, "will the lamp make his curve again?"

## The mathematical secret

> Let $f(x)=\sum_{n\ge0}c_nx^n$ have the radius $R>0$. For $|x|<R$:
>
> $$f'(x)=\sum_{n\ge1}n\,c_n\,x^{n-1},\qquad\int_0^xf(t)\,dt=\sum_{n\ge0}\frac{c_n}{n+1}\,x^{n+1}$$
>
> Both series have the same radius $R$. So $f$ has derivatives of each order in the ring, and $c_n=\dfrac{f^{(n)}(0)}{n!}$. Two power series with the same sum near $0$ have the same coefficients.

$f'$ is the slope, $f^{(n)}$ is the slope taken $n$ times, and $\int_0^x$ is the area from mark $0$ to mark $x$, with a minus where the curve lies below the floor or where one walks to the left. The first series begins with $n=1$, because wick $0$ has no slope. The rule holds inside the ring. At $x=R$ and $x=-R$ each series must be tested by itself. For another series of functions one must look closer. It is enough that the series itself converges and that the series of its slopes converges uniformly. Here the rope gives both.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The area wick by wick | A strip that is a hair high | Areas that no known curve gives |
| The slope wick by wick | The area of the slope lamp is the old lamp | Differentiate like a polynomial |
| The same $R$ | $q^n$ shrinks faster than $n$ grows | No new search for the ring |
| The labels on the wall | At mark $0$ each lamp has only one speaking wick | One curve, one series |
| The waves | Lower and lower, and still steep | See why the rule needs a reason |
| The edge | Slopes can darken it, areas can light it | Test the ends each time again |

## Think about it

1. What is $1+2\cdot\frac13+3\cdot\frac19+4\cdot\frac1{27}+\cdots$? And what is $\frac12+\frac24+\frac38+\frac4{16}+\cdots$?
2. The first lamp makes $\frac1{1-x}$. Which lamp makes $\frac2{(1-x)^3}$, and what are its first four labels?
3. At mark $0$ a curve has the height $2$, the slope $-1$ and the second slope $6$. A lamp makes this curve. What stands on its first three labels?

::: {.answers}
**Answers.** 1. The first sum is the slope of $\frac1{1-x}$ at $\frac13$, and this is $\frac1{(2/3)^2}=\frac94$. The second is $\frac12$ times the slope at $\frac12$, so it is $\frac12\cdot4=2$. 2. Take the slope twice: $\frac1{(1-x)^2}$, and then $\frac2{(1-x)^3}$. Wick $n$ of the first lamp becomes $n(n-1)x^{n-2}$, so the labels are $2,6,12,20$. 3. $2$, $-1$ and $\frac62=3$.
:::

## History notes

**Ashamed of the figures.** In October 1676 Isaac Newton wrote a long letter to Henry Oldenburg. He told how he had calculated areas under a hyperbola with endless series when he was young, and from them logarithms. For the number of this tale the letter gives $0.6931471805597$. Only the last figure is wrong, it should be $9$. He was ashamed to say, he wrote, to how many places he had carried these calculations, having nothing else to do at that time, because he took too much delight in these inventions.

*Source: "Copy of a letter from Newton to Henry Oldenburg, dated 24 October 1676" (in Latin), The Newton Project.*

**A clock and a series.** The book that made Newton care less about his figures was by Nicolaus Mercator, who was born as Niklaus Kauffman. He had invented a pendulum clock for ships, and for this he was elected to the Royal Society in 1666. Two years later he published the series $x-\frac{x^2}2+\frac{x^3}3-\cdots$ for the logarithm of $1+x$. In 1682 he went to France to plan the waterworks of Versailles, but he fell out with the minister, and the project was not a success.

*Source: "Nicolaus Mercator", MacTutor, University of St Andrews.*
