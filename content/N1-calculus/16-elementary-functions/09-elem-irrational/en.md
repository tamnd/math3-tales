---
title: The Two Numbers without a Fraction
form: 2
quote: "The right drawer is surely the next one."
by: "The cabinet, to everybody who walks past"
---

In drawer 71 Oliver found a brass fitting that was almost right.

The order said: one fitting of length $e$ and one of length $\pi$, in decimetres. In drawer 7 of the tall cabinet lie the pieces of 1 seventh, 2 sevenths, 3 sevenths and so on, in drawer 71 the same with seventy-firsts. From each drawer he had taken the piece that came nearest and measured it with the plumber's finest ruler. These were his best ones:

| Drawer | Nearest to $e$ | Error | Drawer | Nearest to $\pi$ | Error |
|---:|---:|---:|---:|---:|---:|
| 7 | $\frac{19}7$ | 0.0040 too short | 7 | $\frac{22}7$ | 0.0013 too long |
| 32 | $\frac{87}{32}$ | 0.0005 too long | 106 | $\frac{333}{106}$ | 0.00008 too short |
| 71 | $\frac{193}{71}$ | 0.00003 too long | 113 | $\frac{355}{113}$ | 0.0000003 too long |

For a real pipe drawer 113 is more than good enough. But the order had the word *exactly* on it, underlined twice.

![Figure 1. The cabinet. In drawer q lie the lengths with denominator q. The best pieces come nearer and nearer to e, and none of them fits.](figs/01-en.svg)

"So I go on to drawer 114," said Oliver. Alice held him by the sleeve. A number that lies in one of the drawers is called **rational**, a number that lies in none is called **irrational**. If $e$ is irrational, then Oliver can walk along the cabinet until he is an old man, and all that he can ever report is "not yet". From open drawers alone one never learns that all the others are wrong too. One would have to say something about a drawer without opening it.

## Drawer 6, closed

Let us take a drawer that nobody has looked into, say number 6, and suppose that $e$ lies there. Then $e=\frac p6$ with a whole number $p$. We multiply by $6!=720$, and $720\,e=120\,p$ is a whole number.

But we know $e$ from the first tap, too. Multiply each pipe by 720:

| Pipe | $\frac1{0!}$ | $\frac1{1!}$ | $\frac1{2!}$ | $\frac1{3!}$ | $\frac1{4!}$ | $\frac1{5!}$ | $\frac1{6!}$ | the rest |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| times 720 | 720 | 720 | 360 | 120 | 30 | 6 | 1 | $R$ |

Up to pipe number 6 everything is whole, together 1957. So $R=720\,e-1957$ would have to be a whole number as well. How large is it? The rest begins with pipe number 7:

$$
R=\frac17+\frac1{7\cdot8}+\frac1{7\cdot8\cdot9}+\cdots<\frac17+\frac1{7^2}+\frac1{7^3}+\cdots=\frac16 .
$$

The last step is the sum of a geometric series from Chapter 4. All the pieces are positive. So $R$ would be a whole number, greater than 0 and smaller than $\frac16$. There is no such number. Drawer 6 does not contain $e$, and we have not touched its handle.

![Figure 2. If e lay in drawer 6, a whole number would have to stand in the small orange piece between 0 and 1/6.](figs/02-en.svg)

Did we use anything special about the 6? For drawer $q$ we multiply by $q!$. The pipes up to number $q$ become whole, and the rest is greater than 0 and smaller than $\frac1q$. That is the same impossible place, for 7, for 71 and for each drawer that anybody will ever build. One argument has shut them all: *$e$ is irrational.*

Oliver sat down on the floor. He said that he had seldom been so glad about a proof.

::: {.verse}
**Drawer after Drawer**

| I looked in seven, found it near,
| In thirty-two it almost fit,
| In seventy-one I gave a cheer
| And measured, and was wrong a bit.
|
| I might have walked my whole life long
| From drawer to drawer, from shelf to shelf.
| One whole number, placed all wrong,
| Has sent me home to rest myself.
:::

## A ring between two rows

And $\pi$? First we should know it with some certainty, and not from a table that somebody has printed. For small times the soap is lower than the time that has passed, and the mark on the post is higher:

$$
\sin x<x<\tan x\qquad\text{for }0<x<\tfrac\pi2 .
$$

At 0 all three are 0. The slope of $x-\sin x$ is $1-\cos x$, and that of $\tan x-x$ is $\tan^2x$. Both are positive on this stretch, so both differences grow. Now put $x=\frac\pi n$ and multiply by $n$:

$$
n\sin\frac\pi n<\pi<n\tan\frac\pi n .
$$

In the picture $\pi$ is half of a brass ring of radius 1. Inside it lies a row of $n$ straight pieces, outside it another row, and the two numbers are half the lengths of these rows. (That the length of a round ring is between them is on trust until N2. The inequality does not need it.) For $n=6$ the sine is $\frac12$, and from $n$ to $2n$ one gets by square roots alone, as the secret shows.

| $n$ | $n\sin\frac\pi n$ | $n\tan\frac\pi n$ | Gap |
|---:|---:|---:|---:|
| 6 | 3.0000 | 3.4641 | 0.4641 |
| 12 | 3.1058 | 3.2154 | 0.1096 |
| 24 | 3.1326 | 3.1597 | 0.0270 |
| 48 | 3.1394 | 3.1461 | 0.0067 |
| 96 | 3.1410 | 3.1427 | 0.0017 |

![Figure 3. The ring between a row of six pieces inside and a row of six pieces outside. With twelve pieces there is hardly any room left.](figs/03-en.svg)

The gap shrinks to about a quarter with each doubling. The last row already proves something: $\frac{22}7=3.14286$ is greater than 3.14272, so $\frac{22}7$ is *not* $\pi$. But $\frac{355}{113}$ still sits in the gap, and if we make the gap smaller, some other fraction will sit in it. A trap of this kind closes one drawer after the other. It never closes all of them.

## The last drawer

Could we do it with factorials, as for $e$? We multiply the slow sum of the evening with the coins by a factorial, and the rest does not become small at all. It becomes enormous. The trick needs a sum that shrinks faster than the factorial grows, and we have no such sum for $\pi$.

The idea can be saved, however. We need a number that would have to be whole if $\pi$ lay in a drawer, and that is nevertheless between 0 and 1. With the string on the post we found $\pi$ in an area, so let us look for such a number among the areas. Suppose $\pi=\frac ab$. For each $n$ we take the area from 0 to $\pi$ under

$$
\frac{x^n(a-bx)^n}{n!}\,\sin x .
$$

For $n=1$ this area is $4b$. For $n=2$ it is $24b^2-2a^2$. Both are whole numbers, and so it goes on: if $\pi$ were $\frac ab$, each of these areas would be whole. The reason is worked out in the secret, here we take it along. On the other hand the curve lies above the axis, so the area is positive. And how large is it? Below we have used the true curve, with $b=7$, as if drawer 7 were the right one:

| $n$ | 1 | 2 | 10 | 30 | 40 | 45 |
|---|---:|---:|---:|---:|---:|---:|
| area | 28 | 208.8 | 523,843 | 24,476 | 16.4 | 0.16 |

Already the 208.8 gives drawer 7 away, because it is not whole. But we want to close all drawers, and nobody can check the decimals for all of them. So look further to the right. The areas grow alarmingly at first. In going from one $n$ to the next we multiply by a number that has a ceiling and divide by $n$, and in the end $n!$ wins. At $n=45$ the area is 0.16. Once more a whole number would have to stand between 0 and 1! For another drawer one may have to go further, but there is always an $n$ at which the area has fallen below 1. So *$\pi$ is irrational.*

![Figure 4. The curves for n = 1, 2, 4, 6, drawn with b = 1. They rise at first, and then the factorial presses them down.](figs/04-en.svg)

The plumber looked up the page with the debt. With a saw one makes pieces of coins, and a finite number of such pieces is always a fraction. So nobody can ever pay $\pi$ coins exactly with them. She crossed out her question mark, wrote "never" beside it, and gave Oliver a receipt for what he had paid.

![Figure 5. The area for drawer 7 on a scale on which each step is a thousandfold. Where it falls below 1, the drawer is closed.](figs/05-en.svg)

## The road so far

![Figure 6. Two different ways lead to a whole number between 0 and 1. The ring gives good bounds for π, but it is not on the way to the proof.](figs/06-en.svg)

The two fittings had to be turned on the lathe, and they got a drawer of their own with no number on it. Then the plumber took the pencil for sums from behind her ear and wrote the names on the wall, now that she had seen the pipes behind each of them: exp and ln, sin and cos, tan and arctan, cosh and sinh. Below them stood an empty bucket. A tap with endless pipes is easy to draw. But if somebody wants a bucket that is right to one hundredth of a litre, how many of the pipes does one have to open?

## The mathematical secret

> **Theorem.** $e$ and $\pi$ are irrational: there are no whole numbers $a$ and $b>0$ with $e=\frac ab$ or $\pi=\frac ab$.
>
> **Bounds.** For $n\ge1$:
>
> $$
> \sum_{k=0}^n\frac1{k!}<e<\sum_{k=0}^n\frac1{k!}+\frac1{n!\,n}.
> $$
>
> For $n\ge3$: $\;n\sin\frac\pi n<\pi<n\tan\frac\pi n$.

How to read the signs: $n!$ is read "$n$ factorial" and is the product $1\cdot2\cdots n$, with $0!=1$. $f''$ is the slope of the slope of $f$, and $f^{(4)}$ is the fourth in this row.

**From $n$ to $2n$.** The rules for adding times give $\sin3x=3\sin x-4\sin^3x$. Three times $\frac\pi6$ is a quarter turn, so $s=\sin\frac\pi6$ fulfils $3s-4s^3=1$, or $(2s-1)^2(s+1)=0$. As $s$ is positive, $s=\frac12$. After that the same rules give:

$$
\cos\frac x2=\sqrt{\frac{1+\cos x}2},\qquad \sin\frac x2=\frac{\sin x}{2\cos\frac x2}.
$$

**Why the areas are whole.** Suppose $\pi=\frac ab$ and write $f(x)=\frac{x^n(a-bx)^n}{n!}$.

1. If one multiplies out, $f(x)=\frac1{n!}(c_nx^n+\cdots+c_{2n}x^{2n})$ with whole numbers $c_k$. The $k$-th derivative at 0 is $\frac{k!}{n!}c_k$ for $n\le k\le2n$, and otherwise 0. So it is always whole. Because $f(\pi-x)=f(x)$, the derivatives at $\pi$ are whole too.
2. Put $F=f-f''+f^{(4)}-\cdots\pm f^{(2n)}$. Then $F''+F=f$, because all the rest cancels and the next derivative is 0.
3. The slope of $F'\sin-F\cos$ is $F''\sin+F\sin=f\sin$. So the area is

$$
\int_0^\pi f(x)\sin x\,dx=F(\pi)+F(0),
$$

a sum of whole numbers.

**Why they become small.** Between 0 and $\pi$ we have $0<x(a-bx)\le M$ with some number $M$. So the area is positive and at most $\frac{\pi M^n}{n!}$. From one $n$ to the next this bound is multiplied by $\frac M{n+1}$, and that is less than $\frac12$ as soon as $n+1>2M$. So it goes to 0 and falls below 1.

## Alice's notebook

| Idea | Picture to remember | What it is good for |
|---|---|---|
| Rational | A piece from a drawer | A quotient of whole numbers |
| "Not found yet" | Oliver on the way to drawer 114 | It proves nothing |
| Whole and between 0 and 1 | The place where nothing can stand | To close all drawers at once |
| $n\sin\frac\pi n<\pi<n\tan\frac\pi n$ | A ring between two rows | Digits of $\pi$ that are certain |
| $n!$ wins in the end | The curve that is pressed down | The proof for $\pi$ |

## Think about it

1. Show with the bounds for $n=6$ that $2.71805<e<2.71829$.
2. Can the argument for $e$ also be used for the number $1+\frac12+\frac14+\frac18+\cdots$, which is 2? Where does it break?
3. Is $e+1$ irrational? And $e-e$? What can one say about sums of two irrational numbers?

::: {.answers}
**Answers.** 1. The sum up to $\frac1{6!}$ is $\frac{1957}{720}=2.718055\ldots$, and $\frac1{720\cdot6}$ is less than 0.00024. Together this is less than 2.71829. 2. It has to break, because 2 lies in drawer 1. If we multiply by $2^n$, the first terms become whole, and the rest is exactly 1. That is a whole number at a place where one may stand. The terms do not shrink fast enough. 3. If $e+1=\frac pq$, then $e=\frac{p-q}q$ would be a fraction, so $e+1$ is irrational. But $e-e=0$ is rational. So a sum of two irrational numbers can be either.
:::

## History notes

**Strange clothes.** Leonhard Euler proved in 1737 that $e$ is irrational. For $\pi$ the first rigorous proof came some thirty years later, from Johann Heinrich Lambert in Berlin. He showed that $\tan x$ is irrational for each rational $x$ other than 0. Since $\tan\frac\pi4=1$, the number $\frac\pi4$ cannot be rational. King Frederick II had at first refused to give Lambert a place in his academy, because of his unusual appearance, his strange dress and his odd behaviour. He was admitted all the same, and there he read his paper on $\pi$.

*Source: J. J. O'Connor and E. F. Robertson, "Johann Heinrich Lambert", MacTutor History of Mathematics, University of St Andrews.*

**Ninety-six sides.** Archimedes calculated with the rows inside and outside the circle up to $n=96$, without sines and without decimal numbers. His result was that $\pi$ lies between $3\frac{10}{71}$ and $3\frac17$. He did not claim that $\frac{22}7$ is $\pi$. Irrational numbers can still be tame: $\sqrt2$ solves the equation $x^2=2$. Ferdinand von Lindemann proved in 1882 that $\pi$ is not of this sort. It solves no equation that is made only from powers of $x$ and whole numbers.

*Source: J. J. O'Connor and E. F. Robertson, "A history of Pi" and "Ferdinand von Lindemann", MacTutor History of Mathematics, University of St Andrews.*
