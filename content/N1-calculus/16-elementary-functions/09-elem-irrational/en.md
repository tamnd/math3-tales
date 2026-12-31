---
title: The Two Numbers without a Fraction
form: 2
quote: "The right drawer is surely the next one."
by: "The cabinet, to everybody who walks past"
---

In drawer 71 Oliver found a brass fitting that was almost right.

The order said: one fitting of length $e$ and one of length $\pi$, in decimetres. In drawer 7 of the tall cabinet lie the pieces of 1 seventh, 2 sevenths, 3 sevenths and so on, in drawer 71 the same with seventy-firsts. From each drawer he had taken the piece that came nearest and had worked out by how much it was wrong. These were his best ones:

| Drawer | Nearest to $e$ | Error | Drawer | Nearest to $\pi$ | Error |
|---:|---:|---:|---:|---:|---:|
| 7 | $\frac{19}7$ | too small by 0.0040 | 7 | $\frac{22}7$ | too large by 0.0013 |
| 32 | $\frac{87}{32}$ | too large by 0.0005 | 106 | $\frac{333}{106}$ | too small by 0.00008 |
| 71 | $\frac{193}{71}$ | too large by 0.00003 | 113 | $\frac{355}{113}$ | too large by 0.0000003 |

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
| But one whole number, standing wrong,
| Has sent me home to rest myself.
:::

## A ring between two polygons

"And $\pi$?" asked Oliver from the floor. "Is it perhaps $\frac{22}7$ after all?" To answer him, we need bounds for $\pi$ that are certain, and not a table that somebody has printed. During the first quarter turn the height of the soap is less than the number of minutes, and the mark on the post is higher than this number:

$$
\sin x<x<\tan x\qquad\text{for }0<x<\tfrac\pi2 .
$$

At 0 all three are 0. The slope of $x-\sin x$ is $1-\cos x$, and that of $\tan x-x$ is $\tan^2x$. Both are positive on this stretch, so both differences grow. Now put $x=\frac\pi n$ and multiply by $n$:

$$
n\sin\frac\pi n<\pi<n\tan\frac\pi n .
$$

In the picture $\pi$ is half of a brass ring of radius 1. Inside it lie $n$ straight pieces that form a regular polygon, outside it $n$ others, and the two numbers are half the way around these two polygons. (That the length of a round ring is between them is on trust until N2. The inequality does not need it.) For $n=6$ the sine is $\frac12$, and from $n$ to $2n$ one gets by square roots alone, as the secret shows.

| $n$ | $n\sin\frac\pi n$ | $n\tan\frac\pi n$ | Gap |
|---:|---:|---:|---:|
| 6 | 3.0000 | 3.4641 | 0.4641 |
| 12 | 3.1058 | 3.2154 | 0.1096 |
| 24 | 3.1326 | 3.1597 | 0.0270 |
| 48 | 3.1394 | 3.1461 | 0.0067 |
| 96 | 3.1410 | 3.1427 | 0.0017 |

![Figure 3. The ring between six pieces inside and six pieces outside. With twelve pieces there is hardly any room left.](figs/03-en.svg)

The gap shrinks to about a quarter with each doubling. The last row already proves something: $\frac{22}7=3.14286$ is greater than 3.14272, so $\frac{22}7$ is *not* $\pi$. But $\frac{355}{113}$ still sits in the gap, and if we make the gap smaller, some other fraction will sit in it. A trap of this kind closes one drawer after the other, and never all of them.

## The last drawer

Could we do it with factorials, as for $e$? If we multiply the slow sum of the evening with the coins by a factorial, the rest becomes enormous. The trick needs a sum that shrinks faster than the factorial grows, and we have no such sum for $\pi$.

But the idea still works. We need a number that would have to be whole if $\pi$ lay in a drawer, and that is nevertheless between 0 and 1. With the string on the post $\pi$ came out of an area, so we look among the areas. Suppose $\pi=\frac ab$. Then $a-bx$ is 0 at $x=\pi$, and $x$ is 0 at the other end. For each $n$ we take the area from 0 to $\pi$ under a curve that lies on the axis at both ends and has a factorial below the line:

$$
\frac{x^n(a-bx)^n}{n!}\,\sin x .
$$

For $n=1$ we can find it as in Chapter 11, with a function that has this curve as its slope. Such a function is

$$
(a-2bx)\sin x-\bigl(x(a-bx)+2b\bigr)\cos x .
$$

At $\pi$ it is $2b$ and at 0 it is $-2b$, because everything else is 0 there. So the area is $4b$, a whole number. For $n=2$ one gets $24b^2-2a^2$, whole again. And so it goes on: if $\pi$ were $\frac ab$, each of these areas would be whole. The secret shows it for every $n$, here we accept it.

"And how large are they really?" Oliver asked. They are positive, because the curves lie above the axis. We begin with drawer 1. There $b=1$, and for $a$ we put in the true $\pi$:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| area for drawer 1 | 4 | 4.26 | 3.13 | 1.76 | 0.80 | 0.31 |

If $\pi$ lay in drawer 1, all these numbers would be whole. But at $n=5$ the area is greater than 0 and smaller than 1. Drawer 1 is closed.

![Figure 4. The curves for drawer 1, with b = 1 and a = π, for n = 1, 2, 4 and 6. At first they rise, and then the factorial presses them down.](figs/04-en.svg)

For drawer 7 we take $b=7$ and $a=7\pi$, again with the true $\pi$. (With 22 instead of $7\pi$ one gets whole numbers, but $\frac{22}7$ is not $\pi$.) Now the areas grow to more than a million. But in going from one $n$ to the next we multiply the curve by $x(a-bx)$, which is never more than a certain fixed number, and we divide by $n$. In the end $n$ is larger than this number, and the areas shrink. At $n=44$ the area is below 1. For another drawer one may have to go further, but there is always such an $n$. So *$\pi$ is irrational.*

![Figure 5. The area for drawer 7 on a scale on which each step is a thousandfold. At n = 44 it falls below 1, and the drawer is closed.](figs/05-en.svg)

The plumber looked up the page with the debt. She always saws a coin into equal parts, and a finite number of such pieces is always a fraction. So nobody can ever pay exactly $\pi$ coins in this way. She crossed out her question mark, wrote "never" beside it, struck out the debt, and gave Oliver a receipt for what he had paid.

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

**From $n$ to $2n$.** The rules for adding give $\sin3x=3\sin x-4\sin^3x$. Three times $\frac\pi6$ is a quarter turn, so $s=\sin\frac\pi6$ fulfils $3s-4s^3=1$, or $(2s-1)^2(s+1)=0$. As $s$ is positive, $s=\frac12$. After that the same rules give:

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
| $n\sin\frac\pi n<\pi<n\tan\frac\pi n$ | A ring between two polygons | Digits of $\pi$ that are certain |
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

**Ninety-six sides.** Archimedes calculated with polygons inside and outside the circle up to $n=96$, without sines and without decimal numbers. His result was that $\pi$ lies between $3\frac{10}{71}$ and $3\frac17$. He did not claim that $\frac{22}7$ is $\pi$. Irrational numbers can still be tame: $\sqrt2$ solves the equation $x^2=2$. Ferdinand von Lindemann proved in 1882 that $\pi$ is not of this sort. It solves no equation that is made only from powers of $x$ and whole numbers.

*Source: J. J. O'Connor and E. F. Robertson, "A history of Pi" and "Ferdinand von Lindemann", MacTutor History of Mathematics, University of St Andrews.*
