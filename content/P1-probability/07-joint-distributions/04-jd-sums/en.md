---
title: Two Winds Added
form: 2
quote: "I have held a lantern, a wet coat and a ham. Never all three. Please do not try."
by: "The hook in the harbour wall"
---

The hook in the harbour wall is older than the harbour master. Below it hangs a small plate with the words *3 kilograms*. On the day of the feast two kites are to be tied to it, the red one, which stands in the sea wind, and the blue one, which stands higher up in the hill wind.

The date is printed, and nobody can order the winds. If the town gets its wish, the hill is calm on that day and the blue kite only hangs there. But the hook must be ready for any day in May.

How it feels about 4 kilograms is not known. One could try it out, but only once, and there is only one such hook.

The kite maker had let each kite pull at her scales on many days, the red one in the sea wind and the blue one in the hill wind. She rounded to whole kilograms.

| Pull | 0 kg | 1 kg | 2 kg | 3 kg |
|---|---:|---:|---:|---:|
| **Red kite** | 0.1 | 0.2 | 0.4 | 0.3 |
| **Blue kite** | 0.5 | 0.3 | 0.2 | 0 |

Oliver was quick. The red one pulls 2 most often, and the blue one 0. So both together pull 2 most often, he said, and the hook has a kilogram to spare. Is that how one adds two winds?

![Figure 1. Two kites, two winds, one hook. On the plate stands what it can bear.](figs/01-en.svg)

## A walk along the diagonals

Call the pull of the red kite $X$ and the pull of the blue one $Y$. As in the last tale, the two winds take no notice of each other, and it is a May without thunderstorms. So $X$ and $Y$ are independent, and each cell of their table is a product. The hook feels only one number, the **sum** $S=X+Y$.

What must happen so that the hook feels exactly 3 kilograms? There are three ways: 3 and 0, or 2 and 1, or 1 and 2. Their chances are $0.3\cdot0.5=0.15$, then $0.4\cdot0.3=0.12$, and $0.2\cdot0.2=0.04$. Two of them cannot happen on the same day, so one adds: $0.31$.

![Figure 2. All cells with the same sum lie on a diagonal. The marked one belongs to 3 kilograms.](figs/02-en.svg)

In the table these three cells lie on a slanted line. Each value of the sum has a slanted line of its own, and one walks along it and adds.

| Sum | Red and blue | Chance |
|---:|---|---:|
| 0 | 0 and 0 | 0.05 |
| 1 | 1 and 0, 0 and 1 | 0.10 + 0.03 = 0.13 |
| 2 | 2 and 0, 1 and 1, 0 and 2 | 0.20 + 0.06 + 0.02 = 0.28 |
| 3 | 3 and 0, 2 and 1, 1 and 2 | 0.15 + 0.12 + 0.04 = 0.31 |
| 4 | 3 and 1, 2 and 2 | 0.09 + 0.08 = 0.17 |
| 5 | 3 and 2 | 0.06 |

The most likely sum is 3. Oliver's own cell, 2 and 0, is the best single cell of the whole table with its $0.20$. But the hook feels each pair with the sum 3 in the same way, and the whole diagonal for 3 has more on it.

The hook is asked for more than it can bear if the sum is 4 or 5. That is $0.17+0.06=0.23$, nearly one May day in four. The mean says nothing about this danger. It is $1.9+0.7=2.6$ kilograms, and with that the hook is content.

## Two strips of paper

The kite maker did not want to draw a table for each pair of kites. So she wrote the law of the red kite on one strip of paper and the law of the blue one on another, but backwards. Then she laid the second strip under the first, so that it could slide.

![Figure 3. The strip of the blue kite runs backwards. In this place all pairs stand under each other that add up to 3.](figs/03-en.svg)

If the 0 of the blue strip is under the 3 of the red one, then its 1 is under the 2 and its 2 is under the 1. Each pair that stands together adds up to 3. Multiply what stands together, and add. For the sum 4 push the lower strip one step to the right. For the sum 2 push it one step to the left.

Write $p(j)$ for the chance that the red kite pulls $j$, and $q(j)$ for the chance that the blue one does. Then for each $k$

$$P(S=k)=\sum_jp(j)\,q(k-j).$$

The red kite takes $j$, and the blue one must bring what is missing, $k-j$. If it cannot pull that much, or if it would have to push, then its chance is 0. This way to make one law from two is the **convolution** of $p$ and $q$. One writes $p*q$ and says "p star q".

::: {.verse}
**The Hook**

| One pulled at two, and one at one,
|     The hook felt only three.
| It never asked how it was done,
|     Or who the two might be.
|
| So take each pair that makes a three,
|     And multiply, and add.
| The hook feels three, and cannot see
|     Which single pulls it had.
:::

## Flat and flat is a roof

There are also two very small kites, made by children. Each pulls somewhere between 0 and 1 kilogram, and no part of this interval is preferred. So the density of each is 1 from 0 to 1. Both hang on one hook, in separate winds. "Flat and flat is flat," said Oliver. "The sum is anything between 0 and 2, and the density is a half." Then the chance that both together pull at most half a kilogram would be $\frac12\cdot\frac12=\frac14$.

Draw the pair as a point $(x,y)$. By independence the thickness is $1\cdot1=1$ on the whole square, as on the field of the first tale. Where is the sum at most $\frac12$? In the corner below the line from $(0,\frac12)$ to $(\frac12,0)$. That is a small triangle with the area $\frac12\cdot\frac12\cdot\frac12=\frac18$. Oliver has twice too much.

![Figure 4. On the left the two pulls as a point in a square. The slanted lines are long in the middle and short at the corners, and so the density of the sum is a roof.](figs/04-en.svg)

A sum near 0 needs two small numbers. A sum near 1 can be made in many ways, from $0.1$ and $0.9$ as well as from $0.5$ and $0.5$. This is seen in the slanted lines $x+y=s$, which are the diagonals once more. Now there is one for every number $s$, so on each of them one adds with an integral:

$$g(s)=\int f_X(x)\,f_Y(s-x)\,dx.$$

This is the convolution of two densities, and its picture is again a strip that slides. In our case both factors are 1 or 0, so the integral is just the length of the piece of $x$ that is allowed. Take the sum $0.6$. The first pull may be anything from 0 to $0.6$, and the second one brings the rest. This piece has the length $0.6$, so $g(0.6)=0.6$. Now take the sum $1.4$. The second pull is at most 1, so the first one must be at least $0.4$. It may go from $0.4$ to 1, and this piece has the length $0.6$ again.

In general the length is $s$ for a sum $s$ up to 1. After that the piece goes from $s-1$ to 1, and its length is $2-s$. So the density goes up from 0 to 1 and down again. It is a **roof**.

## The same two kites in other winds

Now hang both small kites in the same wind, so close to each other that they always pull alike, $Y=X$. Then $S=2X$, and this is really flat between 0 and 2. Here Oliver is right with his $\frac14$.

Or let the one be strong just as the other is weak, $Y=1-X$. Then each of the two is still flat between 0 and 1, and the sum is always exactly 1. The hook has a dull day.

![Figure 5. Three ways to hang the same two kites. Each kite alone has the same law in all three, and the sum has three different ones.](figs/05-en.svg)

So with the sum it is as with the cells. The two laws at the edge are not enough, and the strips may slide only if the two numbers are independent. The mean does not mind. In all three cases it is $\frac12+\frac12=1$, as with the coins for height and pull.

## Gusts from two sides

Gusts come too, short ones that make the hook ring. From the sea there are 2 in an hour on the average and from the hill 3. In any single second a gust is rare, and no gust brings or stops another one, so in Chapter 5 they got the law of Poisson: the chance of exactly $j$ gusts from the sea is $e^{-2}\,\frac{2^j}{j!}$. The hook rings and does not know from which side. How often does it ring exactly twice in an hour?

Slide the strips. From the sea come 0, 1 or 2 gusts, and from the hill the rest:

$$\begin{aligned}&e^{-2}e^{-3}\Bigl(\tfrac{3^2}{2}+2\cdot3+\tfrac{2^2}{2}\Bigr)\\&\qquad=\tfrac{e^{-5}}{2}\,(9+12+4)=\tfrac{e^{-5}}{2}\cdot25.\end{aligned}$$

Now $25$ is $(2+3)^2$, and $9+12+4$ is this square multiplied out. So the chance of two gusts is $e^{-5}\,\frac{5^2}{2!}$. For three gusts there are four products, and they are the four parts of $(2+3)^3$ with a common factor. In the same way one gets $e^{-5}\,\frac{5^k}{k!}$ for $k$ gusts, by the binomial formula. So the hook hears a Poisson law with the mean 5, just as if there were one wind.

Most laws leave their family when one adds. Here are three that stay. In each line the two parts must be independent.

| First part | Second part | The sum |
|---|---|---|
| binomial, $n$ trials | binomial, $m$ trials, same chance | binomial, $n+m$ trials |
| Poisson, mean $\lambda$ | Poisson, mean $\mu$ | Poisson, mean $\lambda+\mu$ |
| normal, variance $a$ | normal, variance $b$ | normal, variance $a+b$ |

The first line needs no computing: one does $n$ trials and then $m$ more. The third is taken on trust until the last tale of this chapter. The flat law does not stay, as we have seen.

## The road so far

![Figure 6. From two kites to one hook.](figs/06-en.svg)

The kite maker bought a hook for 5 kilograms. The old one stayed in the wall beside it and got a lantern.

Three times the small kites had hung there, in the same wind, in opposite winds and in separate winds. Each time the mean of the sum was 1, and one hook had a wild day and one a dull day. There ought to be a number for this, thought Alice, one that says how much two things go up together. Which number is it?

## The mathematical secret

> **Convolution:** if $X$ and $Y$ are discrete and independent and take whole numbers with the chances $p(k)$ and $q(k)$, then
>
> $$P(X+Y=k)=\sum_jp(j)\,q(k-j).$$
>
> If they are continuous and independent with densities $f_X$ and $f_Y$, then $X+Y$ has the density
>
> $$g(s)=\int f_X(x)\,f_Y(s-x)\,dx.$$
>
> **Families:** for independent $X$ and $Y$,
>
> - binomial $(n,p)$ and binomial $(m,p)$ give binomial $(n+m,p)$,
> - Poisson $\lambda$ and Poisson $\mu$ give Poisson $\lambda+\mu$,
> - normal $(\mu_1,\sigma_1^2)$ and normal $(\mu_2,\sigma_2^2)$ give normal $(\mu_1+\mu_2,\sigma_1^2+\sigma_2^2)$.

The sum runs over all whole $j$, and the integral over the whole line. The $p$ in the line of the binomial laws is the chance of one success and no law of a kite. The second formula comes from a table whose cells get smaller and smaller, so that the diagonals lie closer and closer together. That this works is shown with a change of the order of two integrals, in the volume on calculus with several variables (N2).

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum | The hook sees only diagonals | Get the law of $X+Y$ from the table |
| Convolution | Two strips, one of them backwards | Add without drawing the table |
| A roof | Two flat pulls | Remember that the middle has more ways |
| Same wind | $Y=X$, twice one number | See that the two laws alone are not enough |
| Poisson and Poisson | A hook that rings | Join two streams of rare things |

## Think about it

1. Suppose the red and the blue kite hang in one wind, and the blue one pulls most on the strongest days. So on the weakest five days of ten it pulls 0, on the next three 1, and on the strongest two 2. The red one pulls 0 on the weakest day of the ten, 1 on the next two, 2 on the next four and 3 on the last three. How likely is it now that the sum is more than 3?
2. Roll two dice, and draw the law of the sum. What does it have to do with the roof?
3. Two lamps burn one after the other. Each has the density $\lambda e^{-\lambda x}$ for its time, and they are independent. What is the density of the time of both together?

::: {.answers}
**Answers.** 1. On the third strongest day the sum is $3+1=4$, and on the two strongest days it is $3+2=5$. All other days have at most $2+1=3$. So the chance is $0.3$, and before it was $0.23$. 2. The chances of 2, 3, ..., 12 are $\frac1{36},\frac2{36}$, up to $\frac6{36}$ for 7, and down again to $\frac1{36}$. It is a roof with steps. 3. For $s\ge0$ one adds $\lambda e^{-\lambda x}\cdot\lambda e^{-\lambda(s-x)}$ over $x$ from 0 to $s$. The $x$ goes out of the product, $\lambda^2e^{-\lambda s}$ remains, and the length is $s$. So it is $\lambda^2s\,e^{-\lambda s}$, the waiting time for the second guest from Chapter 6.
:::

## History notes

**Six looks at a star.** In 1755 many people of note still trusted one careful observation as much as the mean of many. Thomas Simpson, a teacher of mathematics, wrote against this. He supposed that an observation can be wrong by $-5$ to $5$ seconds, with chances in the ratio $1:2:3:4:5:6:5:4:3:2:1$. This is the law of two dice, a roof with steps. Then he added six such errors. For a single observation the odds are 16 to 20 that it is wrong by at most one second. For the mean of six he found 788,814,800 to 299,576,368. So the chance grew from about 0.44 to about 0.72.

*Source: T. Simpson, "An Attempt to shew the Advantage arising by Taking the Mean of a Number of Observations, in practical Astronomy", Miscellaneous Tracts, 1757, pages 64 to 75, first printed in the Philosophical Transactions 49, 1755.*
