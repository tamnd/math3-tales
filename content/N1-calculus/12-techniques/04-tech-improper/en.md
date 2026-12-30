---
title: The Endless Well
form: 2
quote: "The deposit is one spoon. The rest we settle when you reach the bottom."
by: "Clause nine of a contract, small print"
---

A contract should have a last page. The one that Professor Abel unfolded had one, but the well in it had not. The Upper Village wished to own the deepest well in the world, and to be safe from competition it ordered one without a bottom. The well digger had read it, and he was not frightened. He gives a discount to people who stay with him: the deeper, the cheaper. The first metre was dug already. From there on, at the depth $x$ metres, the price was $\frac4{x^2}$ coins for one metre.

The Lower Village would not be left behind. It ordered a well without a bottom too, and it was proud of its own simple price: $\frac4x$ coins for a metre. In the first metres the two prices were not far apart, and both sink towards $0$.

The treasurer of the Upper Village wept, and the one of the Lower Village rubbed his hands. Endless digging costs endless money, said the first. Ours is hardly dearer than theirs, said the second. Both were wrong.

![Figure 1. The two prices for a metre. Both go to 0. The area under each curve is the bill.](figs/01-en.svg)

## First stop, then ask

What does "in all" mean, if the work never ends? Nobody can add up an endless bill. But one can stop at some depth $b$ and add up to there. That is an ordinary integral, and the top drawer opens it, because $\frac1{x^2}$ comes from $-\frac1x$:

$$\int_1^b\frac4{x^2}\,dx=4\Bigl(1-\frac1b\Bigr).$$

| Stop at $b$ metres | $2$ | $4$ | $10$ | $100$ | $1000$ |
|---|---:|---:|---:|---:|---:|
| Upper Village, coins | 2 | 3 | 3.6 | 3.96 | 3.996 |
| Lower Village, coins | 2.8 | 5.5 | 9.2 | 18.4 | 27.6 |

Look at the first line. The bill grows with each metre, and it comes as near to $4$ as one likes, but not to $4$ itself. "Within a hundredth of a coin?" asks the treasurer. From $400$ metres on. "Within a thousandth?" From $4000$. So $4$ is the limit of all the bills, and this limit is what one means by the price of the endless well:

$$\int_1^\infty\frac4{x^2}\,dx=\lim_{b\to\infty}\int_1^b\frac4{x^2}\,dx=4 .$$

The sign $\infty$ is no depth here. It says that $b$ is to grow without end. An integral like this is called **improper**. If the limit is a number, one says that it **converges**, and if there is none, that it **diverges**.

How can endless work have a finite price? Double the depth again and again. From $1$ to $2$ metres costs $2$ coins, from $2$ to $4$ costs $1$, from $4$ to $8$ a half, and each time it is half as much as before. If one lays these coins into a box for four coins, each new amount fills one half of the empty room.

## The proud neighbour

Now the second line. The tool for $\frac4x$ is $4\ln x$, so down to $b$ the Lower Village pays $4\ln b$. Double the depth here! From $1$ to $2$ it costs $4\ln2\approx2.77$ coins. From $2$ to $4$ it costs $4\ln4-4\ln2$, which is $2.77$ again, and from $4$ to $8$ too. The metres get cheaper, but each time there are twice as many of them, and that just makes up for it. No box is large enough.

It is slow, one must admit. With $100$ coins they reach $e^{25}$ metres, that is $72$ million kilometres, nearly half of the way to the sun. But the contract speaks of a well without a bottom, and one day each sum of money is passed. A price that goes to $0$ is not enough. It has to go to $0$ fast enough.

![Figure 2. Each step doubles the depth. In the Upper Village each step costs half of the one before. In the Lower Village each one costs the same.](figs/02-en.svg)

::: {.verse}
**Two Wells**

| Two coins, then one, and then a half:
|     The first well sinks for ever,
| And still its treasurer may laugh:
|     Five coins? He needs them never.
|
| The other takes near three, near three,
|     Each time the depth is double.
| No purse so large as that can be,
|     And there begins the trouble.
:::

## Where is the border?

Between $\frac1{x^2}$ and $\frac1x$ there must be a border. Take a price $\frac1{x^p}$, with any power $p$. If $p$ is not $1$, the drawer gives

$$\int_1^b\frac1{x^p}\,dx=\frac{b^{1-p}-1}{1-p}.$$

All depends on $b^{1-p}$. If $p$ is larger than $1$, the exponent $1-p$ is negative, $b^{1-p}$ goes to $0$, and the price is $\frac1{p-1}$. If $p$ is smaller than $1$, it grows without end. And at $p=1$ stands the neighbour with his logarithm. So the border is at $1$, and the neighbour stands on the wrong side of it by a hair.

| Power $p$ | $2$ | $1.5$ | $1.1$ | $1.01$ | $1$ |
|---|---:|---:|---:|---:|---:|
| Price of the endless well | 1 | 2 | 10 | 100 | none |

## A chimney is a well that lies on its side

Can a thing also be endless in height? The next slip was for a chimney: $\frac1{\sqrt x}$, from $0$ to $1$. At $0$ this has no value, and near $0$ it goes up without end. Again one stops before the trouble, at a small $c$, and asks for the limit:

$$\int_c^1\frac1{\sqrt x}\,dx=2-2\sqrt c .$$

For $c=0.04$ this is $1.6$, for $c=0.0001$ it is $1.98$, and as $c$ goes to $0$ it goes to $2$. So this too has a price. The professor turned the paper by a quarter and looked at it from the side, and there was an old friend. The curve $y=\frac1{\sqrt x}$ is the same as $x=\frac1{y^2}$. Seen from the side, the chimney is a square with the area $1$ and on it the endless well with the price $\frac1{y^2}$, which also costs $1$.

Turning exchanges fast and slow. So near $0$ the border is the other way round: $\frac1{x^p}$ has a finite area from $0$ to $1$ if $p$ is smaller than $1$, and none if $p$ is $1$ or more. The price $\frac1x$ fails on both sides.

![Figure 3. The chimney, and the same region turned on its side. It is a square and an endless well.](figs/03-en.svg)

## A bill that nobody can work out

The third village wanted the price $e^{-x^2}$, from $1$ on. The top drawer has no formula for it, as we know. Must one refuse the order?

Not at all. From $1$ on, $x^2$ is at least $x$, so $e^{-x^2}$ is at most $e^{-x}$. This dearer well has a price: $\int_1^be^{-x}\,dx=e^{-1}-e^{-b}$, and the limit is $e^{-1}\approx0.368$. Now stop the cheaper one at any $b$. Its bill grows with $b$, because no metre costs less than nothing, and it never passes $0.368$. An amount that only grows and stays below a fixed number has a limit. That is a property of the real numbers from Chapter 3. So the price exists, though we have no formula for it. If one adds thin strips, one finds about $0.139$.

This **comparison** needs prices that are not negative. If a price changes its sign, look first at its size. For $\frac{\sin x}{x^2}$ the size is at most $\frac1{x^2}$, so the sizes have a finite area, and then the areas above and below the axis are finite each for themselves. One calls this **absolute convergence**.

![Figure 4. From 1 on the lower curve stays below the upper one. The upper area is finite, and so the lower one is finite too.](figs/04-en.svg)

## The bill of minus two

Oliver now wrote bills as fast as the slips came in. One said $\frac1{x^2}$, from $-1$ to $1$, with the ground at $0$. He took $-\frac1x$, put in both ends and got $-1-1=-2$. So the digger owed the village two coins, for the pleasure of digging. The digger searched his pockets. He was an honest man.

But $\frac1{x^2}$ is positive everywhere, and an area above the axis cannot be negative. Oliver had walked across the gap at $0$. One must stop on both sides of it and ask twice. From $c$ to $1$ the bill is $\frac1c-1$, which grows without end as $c$ goes to $0$. So this bill has no price at all.

Whoever has two open ends must ask twice, and each end must have its own limit. Take the price $x$ from far left to far right. From $-10$ to $10$ the sum is $0$, and also from $-b$ to $b$. But from $-10$ to $20$ it is $150$. The $0$ came only from walking to both sides at the same speed, and nobody has ordered that. For $\frac1{1+x^2}$ each side has the limit $\frac\pi2$, and so the whole line has the price $\pi$, however one walks.

![Figure 5. The curve 1/x² goes up without end on both sides of 0. The number −2 comes from a step across the gap.](figs/05-en.svg)

## The road so far

![Figure 6. Three kinds of endless, and two ways to an answer.](figs/06-en.svg)

::: {.verse}
**Small Print**

| A well with no end has a price
|     If all its bills draw near it.
| Two open ends are two, so twice
|     You have to ask, and hear it.
|
| And if you cannot work it out,
|     Then find a dearer brother:
| If his bill ends, you need not doubt
|     There's one too for the other.
:::

The Upper Village paid its four coins in advance and invited everybody to dinner. Over the soup its treasurer had an idea. He would rather pay by the metre, he said: for each whole metre one fixed price, the one at its upper end. A curve that changes at each point made him giddy. That is a staircase in place of a slide. Does it cost the same, and is it at least finite?

## The mathematical secret

> **Improper integral.** Let $f$ be continuous on $[a,\infty)$. Then
>
> $$\int_a^\infty f(x)\,dx=\lim_{b\to\infty}\int_a^bf(x)\,dx ,$$
>
> if this limit is a number. If $f$ is continuous on $(a,b]$ and not bounded near $a$, one takes the limit of $\int_c^bf(x)\,dx$ as $c$ goes to $a$ from the right. With several open ends each one has its own limit, and all of them must exist.
>
> **The powers.** $\int_1^\infty\frac{dx}{x^p}$ converges exactly for $p>1$, with the value $\frac1{p-1}$. $\int_0^1\frac{dx}{x^p}$ converges exactly for $p<1$, with the value $\frac1{1-p}$.
>
> **Comparison.** Let $f$ and $g$ be continuous with $0\le f(x)\le g(x)$. If $\int g$ converges, then $\int f$ converges. If $\int f$ diverges, then $\int g$ diverges.
>
> **Absolute convergence.** If $\int|f|$ converges, then $\int f$ converges. The converse is false.

The square bracket in $[a,\infty)$ says that $a$ belongs to the interval, and the round one that there is no last number. For the last rule look at $f+|f|$. It lies between $0$ and $2|f|$, so its integral converges by comparison, and $f$ is $f+|f|$ minus $|f|$. An example for the converse is $\frac{\sin x}x$ from $1$ on: its integral converges, and the one of its size does not. This is on trust here.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Improper integral | First stop at $b$, then let $b$ grow | A meaning for "in all" |
| $\frac1{x^2}$ | A box for four coins, half of the empty room each time | Endless work, finite price |
| $\frac1x$ | The same 2.77 coins for each doubling | Going to $0$ is not enough |
| $p$ against $1$ | A chimney is a well on its side | The border, and its mirror near $0$ |
| Comparison | A dearer well that has a price | An answer without a formula |
| Two ends | The bill of $-2$ | Ask at each gap separately |

## Think about it

1. What is the price of $\int_0^\infty e^{-3x}\,dx$? And of $\int_0^\infty xe^{-x}\,dx$? Use parts for the second one.
2. Has $\int_1^\infty\frac{dx}{x^2+5x}$ a price? You need not find it.
3. Must a price go to $0$ if the endless bill is finite? Put on each whole number $n\ge2$ a thin triangle of the height $n$ and the width $\frac2{n^3}$, and let the price be $0$ elsewhere.

::: {.answers}
**Answers.** 1. $\int_0^be^{-3x}\,dx=\frac{1-e^{-3b}}3$, so the price is $\frac13$. By parts $\int_0^bxe^{-x}\,dx=1-(b+1)e^{-b}$, and the limit is $1$. 2. Yes. From $1$ on it lies below $\frac1{x^2}$, which has the price $1$. 3. No. The triangle at $n$ has the area $\frac12\cdot n\cdot\frac2{n^3}=\frac1{n^2}$, and the sum of all these is finite. But the tops become higher and higher. If a price never rises, however, it must go to $0$.
:::

## History notes

**A trumpet that surprised its century.** In 1644 Evangelista Torricelli published a body of endless length. He took the curve $y=\frac1x$ from some place on, let it turn around the axis, and showed that the space inside is finite. That caused great interest and admiration, because it went against the intuition of the mathematicians of the time. He had no antiderivatives. He used Cavalieri's thin slices in a new form, with slices that are curved. Today it is one line: the circle at the place $x$ has the area $\frac\pi{x^2}$, and this is a price like that of the Upper Village, with $\pi$ in place of $4$. The endless body has the volume $\pi$ if it begins at $x=1$.

*Source: J. J. O'Connor and E. F. Robertson, "Evangelista Torricelli", MacTutor.*
