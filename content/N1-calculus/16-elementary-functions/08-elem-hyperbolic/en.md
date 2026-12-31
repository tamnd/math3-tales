---
title: The Chain between Two Hooks
form: 2
quote: "I have hung in better bathrooms than this one."
by: "The chain"
---

The chain came at nine, in a barrow, and at half past nine it hung on its two hooks and did not follow the line on the wall.

Oliver blamed the chain. The line was a clean parabola: its lowest point lay 1 metre above the floor, and it ended exactly in the hooks, 2 metres to the left and 2 metres to the right of the middle. The chain began in the same two hooks and had the same lowest point. In between it hung lower than the paint. Alice stood on a chair and measured both.

| Metres from the middle | The paint | The chain |
|---:|---:|---:|
| 0 | 1.00 | 1.00 |
| 0.5 | 1.17 | 1.13 |
| 1 | 1.69 | 1.54 |
| 1.5 | 2.55 | 2.35 |
| 2 | 3.76 | 3.76 |

![Figure 1. The parabola that was painted first (dashed), and the chain that came later. Both have the same hooks and the same lowest point.](figs/01-en.svg)

The gap is 15 centimetres at one place and 20 at another. No link was stuck, and they shook the chain twice. It came back to the same heights each time. So it follows some rule, but the rule is not a square.

## The first tap, forward and backward

The number 1.54 seemed familiar to Alice. When tanks 3 and 4 quarrelled, Oliver had once put the chain on the wrong way, and then nobody took anything away. In that case tank 3 at minute 1 would stand at

$$
1+\frac12+\frac1{24}+\frac1{720}+\cdots=1.5431 .
$$

These are the even pipes of the first tap, and all of them fill. How do we get only the even pipes, without closing the odd ones by hand? The plumber asked for the first tap at minute $x$ and also at minute $-x$, which is $x$ minutes before the start. In $e^{-x}$ each odd pipe has a minus. If we add both, the odd pipes cancel and the even pipes come twice. So we take half:

$$
\cosh x=\frac{e^x+e^{-x}}2=1+\frac{x^2}{2}+\frac{x^4}{24}+\cdots
$$

This is the **hyperbolic cosine**. If we subtract, the odd pipes are left, and we get the **hyperbolic sine**:

$$
\sinh x=\frac{e^x-e^{-x}}2=x+\frac{x^3}{6}+\frac{x^5}{120}+\cdots
$$

| $x$ | $e^x$ | $e^{-x}$ | $\cosh x$ | $\sinh x$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 0 |
| 0.5 | 1.6487 | 0.6065 | 1.1276 | 0.5211 |
| 1 | 2.7183 | 0.3679 | 1.5431 | 1.1752 |
| 1.5 | 4.4817 | 0.2231 | 2.3524 | 2.1293 |
| 2 | 7.3891 | 0.1353 | 3.7622 | 3.6269 |

The fourth column is the chain, at each place that Alice had measured. It also explains why the chain looks the same to the left and to the right, which the first tap does not do: whoever exchanges $x$ and $-x$ only exchanges the two parts of the sum.

![Figure 2. The first tap forward, the first tap backward, and halfway between them the hyperbolic cosine.](figs/02-en.svg)

Five measurements that fit are not a proof, however. That each free chain hangs in this curve, only drawn larger or smaller, we take on trust here. One can at least see where the reason sits, and for that we need the slopes.

## What each link carries

The slope of $e^{-x}$ is $-e^{-x}$, by the chain rule of Chapter 7. So if we take the slope of the sum, we get the difference, and the slope of the difference is the sum:

$$
\cosh'=\sinh,\qquad \sinh'=\cosh .
$$

There is no minus sign anywhere. With cosine and sine there was one, and it brought the water back again and again.

Now look at a link of the chain. At the lowest point the chain is level, and nothing hangs below it. Higher up, a link has to carry all the chain between itself and the lowest point, and it stands steeper the more it carries. On our chain the rule is simple. A link that carries 1 metre of chain has the slope 1, and a link that carries 2 metres has the slope 2. (This too is on trust: the forces belong to physics, and the length of a curve to N2. On a larger chain the numbers are different.) The slope of $\cosh$ at $x$ is $\sinh x$. So one metre from the middle the slope is 1.1752, and that link carries 1.1752 metres of chain.

![Figure 3. One metre from the middle, the slope of the chain is as large as the length of the piece from the lowest point to there.](figs/03-en.svg)

"Then give it something else to carry," Oliver said. He took wet towels from the laundry and hung them on the chain, one above each floor tile, eleven of them. The chain sank a little in the middle and rose at the sides, and with each towel it looked more like a parabola, though a slightly deeper one than his. He was half right after all. If the load is spread evenly along the floor, and the chain itself weighs almost nothing beside it, a link twice as far from the middle carries twice as much. So the slope grows like $x$, and a curve with such a slope is a parabola. The cables of a hanging bridge carry a heavy road in this way. When the towels were gone, the chain went back to $\cosh$.

::: {.verse}
**The Chain**

| You drew the road I had to take
| Before you asked what links must bear.
| I tried it once, for manners' sake,
| And then I sank a little there.
|
| The highest links hold all below,
| The lowest link is holding none.
| You want to know which way I go?
| Then ask the links, and ask each one.
:::

## One minus sign

Oliver wrote four names on a towel in two rows, cos and sin, cosh and sinh, and said that somebody had added a letter and nothing more. Near 0 he is right: there one can hardly tell the new pair from the old one. Far out to the right it is different. There $e^{-x}$ is almost nothing, and both new functions come close to half of the first tap. (To the left $\cosh$ rises in the same way, and $\sinh$ falls below every depth.) At $x=10$ each of them is about 11013.

![Figure 4. The two halves start like cosine and sine at 0. Far out to the right both come close to half of the first tap (dashed).](figs/04-en.svg)

For cosine and sine we also have $\cos^2x+\sin^2x=1$. What do the new ones do? Add them, and the odd pipes and the even pipes make the first tap again. Subtract them, and they make the first tap backward:

$$
\cosh x+\sinh x=e^x,\qquad \cosh x-\sinh x=e^{-x}.
$$

Multiply the two. On the right we get $e^0=1$, and on the left a difference of squares:

$$
\cosh^2x-\sinh^2x=1 .
$$

At $x=1$ this is $2.381-1.381$. The one minus sign changes the whole picture. The point $(\cos x,\sin x)$ runs around the circle and comes home after $2\pi$. The point $(\cosh x,\sinh x)$ runs along a curve that is called a **hyperbola**, and it never comes back. This is where the name of the two functions comes from.

![Figure 5. On the left the soap on its circle, on the right the point with cosh x and sinh x on the hyperbola. Both are drawn at x = 1.](figs/05-en.svg)

| | $\cos$ and $\sin$ | $\cosh$ and $\sinh$ |
|---|---|---|
| Made of | even and odd pipes with changing signs | even and odd pipes, all with plus |
| Slopes | $\cos'=-\sin$, $\sin'=\cos$ | $\cosh'=\sinh$, $\sinh'=\cosh$ |
| Squares | $\cos^2+\sin^2=1$ | $\cosh^2-\sinh^2=1$ |
| Size | always between $-1$ and $1$ | $\cosh x\ge1$, $\sinh$ takes each value |
| Rhythm | again after $2\pi$ | no value of $\sinh$ comes twice |

## A lamp at two metres

The plumber wanted to hang a lamp on the chain, exactly 2 metres above the floor. At which place? We look for $x$ with $\cosh x=2$, so $e^x+e^{-x}=4$. Two unknown numbers would be a nuisance, but they are only one: with $u=e^x$ the other is $\frac1u$. Multiply by $u$:

$$
u+\frac1u=4,\qquad u^2-4u+1=0,\qquad u=2\pm\sqrt3 .
$$

And from $u$ to $x$ we go back with the logarithm:

$$
x=\ln(2+\sqrt3)=1.317,\qquad x=\ln(2-\sqrt3)=-1.317 .
$$

There are two places, one on each side, as there should be on such a chain. The lamp got the one on the right. So the way back from $\cosh$ needs no new function, the logarithm is enough. Why the two families look so much alike, although one of them turns in a circle, is a story for the complex numbers.

![Figure 6. The chain is 2 metres high at two places. The lamp hangs at one of them.](figs/06-en.svg)

## The road so far

![Figure 7. The two halves of the first tap lead to three things that do not need each other: the slopes with the chain, the hyperbola, and the way back with a logarithm.](figs/07-en.svg)

The plumber painted over the parabola. In the evening she pushed a tall cabinet out of the store. It has drawers for brass fittings, and each drawer carries a number: in drawer 7 lie all the pieces whose length is a whole number of sevenths. There are always more drawers, however far you walk along it. She had an order for two fittings, one of length $e$ and one of length $\pi$. In which drawers should they look?

## The mathematical secret

> **Definition.** For each real $x$:
>
> $$
> \begin{aligned}
> \cosh x&=\frac{e^x+e^{-x}}2=\sum_{k=0}^\infty\frac{x^{2k}}{(2k)!},\\
> \sinh x&=\frac{e^x-e^{-x}}2=\sum_{k=0}^\infty\frac{x^{2k+1}}{(2k+1)!}.
> \end{aligned}
> $$
>
> **Rules.** $\cosh'=\sinh$, $\sinh'=\cosh$ and $\cosh^2x-\sinh^2x=1$. Also $\cosh x\ge1$, and $\sinh$ takes each real value exactly once.
>
> **The way back.** If $\sinh x=y$, then $x=\ln\left(y+\sqrt{y^2+1}\right)$.

How to read the signs: cosh is read "cosh", as it is written, and sinh is often read "shine". The h stands for hyperbolic. $\cosh^2x$ means $(\cosh x)^2$.

Why does $\sinh$ take each value exactly once? All terms of the sum for $\cosh$ are at least 0 and the first is 1, so $\cosh x\ge1$. This is the slope of $\sinh$, so $\sinh$ rises everywhere. For $x\ge0$ its sum gives $\sinh x\ge x$, and for $-x$ it gives the same with a minus. So it passes each height on both sides, and by Chapter 6 it leaves out none. For $\cosh$ this is different: it takes 2 twice and 0 never.

The way back for $\sinh$ goes as for the lamp: $u-\frac1u=2y$ gives $u^2-2yu-1=0$, so $u=y\pm\sqrt{y^2+1}$. The root with the minus is negative and cannot be $e^x$. So here only one place is left.

There are also rules for adding, and one proves them by multiplying out the powers of $e$:

$$
\begin{aligned}
\cosh(x+y)&=\cosh x\cosh y+\sinh x\sinh y,\\
\sinh(x+y)&=\sinh x\cosh y+\cosh x\sinh y.
\end{aligned}
$$

A chain that hangs flatter or deeper has the shape $a\cosh\frac xa$ with some $a>0$. Ours has $a=1$ metre.

## Alice's notebook

| Idea | Picture to remember | What it is good for |
|---|---|---|
| $\cosh x=\frac{e^x+e^{-x}}2$ | The first tap forward and backward | The even pipes alone |
| $\sinh x=\frac{e^x-e^{-x}}2$ | The odd pipes are left | The slope of the chain |
| Each hanging curve a parabola? | Paint above, chain below | Ask what the curve carries |
| $\cosh^2x-\sinh^2x=1$ | A curve that never comes back | A point on the hyperbola |
| $u=e^x$ | One unknown number for two | The way back with $\ln$ |

## Think about it

1. Calculate $\cosh(\ln2)$ and $\sinh(\ln2)$ exactly, and check the rule for the squares.
2. At which place does $\sinh$ have the value 1?
3. Where is the chain lower than the parabola? Compare the two between the hooks, and think what would happen beyond the hooks if both went on. (Divide "height minus 1" by $x^2$.)

::: {.answers}
**Answers.** 1. $e^{\ln2}=2$ and $e^{-\ln2}=\frac12$, so $\cosh(\ln2)=\frac54$ and $\sinh(\ln2)=\frac34$. The squares: $\frac{25}{16}-\frac9{16}=1$. 2. $\ln(1+\sqrt2)=0.8814$, and nowhere else. 3. For the parabola the quotient is always 0.6905. For the chain it is $\frac12+\frac{x^2}{24}+\frac{x^4}{720}+\cdots$, which grows with $x>0$. At the hooks both are equal. So between the hooks, except in the middle, the chain is lower, and beyond the hooks it would be higher.
:::

## History notes

**The curve of the chain.** Galileo claimed that a hanging chain has the shape of a parabola. Joachim Jungius showed that this is wrong; his result appeared in 1669. Which curve it is then, nobody could say for a long time. Jacob Bernoulli set the question as a challenge, and in 1691 three answers came: from Leibniz, from Huygens and from Jacob's own brother Johann. Huygens had already given the curve its name in a letter to Leibniz in 1690. He called it catenary, from the Latin word for a chain.

*Source: J. J. O'Connor and E. F. Robertson, "Catenary" and "Joachim Jungius", MacTutor History of Mathematics, University of St Andrews.*

**A man for rivers.** The Jesuit Vincenzo Riccati studied the hyperbolic functions in books that appeared between 1757 and 1767. He found their rules for adding, their derivatives and their connection with the exponential function. Often Johann Heinrich Lambert is named as the first, but he wrote about them only in 1770. Riccati also understood water. By order of the government he worked against floods on the Reno, the Po, the Adige and the Brenta. His work protected the land around Venice and Bologna.

*Source: J. J. O'Connor and E. F. Robertson, "Vincenzo Riccati", MacTutor History of Mathematics, University of St Andrews.*
