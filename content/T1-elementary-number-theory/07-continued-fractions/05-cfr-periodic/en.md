---
title: The Pattern in the Roots
form: 2
quote: "I have been open since the wedding, and no, thank you, I am not cold."
by: "The lid of the chest"
---

The chest had belonged to Urradom's grandmother, and in sixty years nobody had managed to close it. It was full of scarves. The grandmother had knitted one for each number that she measured. Each floor of the tower became a stripe, with as many rows as the number on the floor says, and blue and orange took turns. But the tower of $\sqrt2$ has no lowest floor, so its scarf has no last stripe.

Oliver wanted to see the end of such a scarf all the same. He took the one with the label $\sqrt{14}$ and pulled. When the table was full, he let it down out of the window. It went across the yard, past the shed and over the garden wall, and from outside one could hear him count: three, one, two, one, six, one, two, one, six. After an hour he came back, because it was time for supper.

"It goes on like that," he said. Alice looked out of the window, where the scarf lay over the wall. "You have been as far as the wall," she said. "How do you know what it does behind it?"

## Seven labels

She was right to ask, for nobody can look through a list without an end. But first they wrote down what they saw on a few more scarves.

![Figure 1. The scarf of the root of 14. The first stripe is the roof, and then the pattern 1, 2, 1, 6 comes again and again.](figs/01-en.svg)

| Label | Roof | The floors below it |
|---|---:|---|
| $\sqrt2$ | $1$ | $2,2,2,2,2,2,\dots$ |
| $\sqrt3$ | $1$ | $1,2,1,2,1,2,\dots$ |
| $\sqrt5$ | $2$ | $4,4,4,4,4,4,\dots$ |
| $\sqrt6$ | $2$ | $2,4,2,4,2,4,\dots$ |
| $\sqrt7$ | $2$ | $1,1,1,4,1,1,1,4,\dots$ |
| $\sqrt8$ | $2$ | $1,4,1,4,1,4,\dots$ |
| $\sqrt{14}$ | $3$ | $1,2,1,6,1,2,1,6,\dots$ |

(The labels $4$ and $9$ are missing, because their roots are the whole numbers $2$ and $3$.)

All seven repeat. Is this a law? Alice typed $\sqrt{14}$ into a calculator with ten digits and went down floor by floor. For thirteen floors below the roof all was well. Then the calculator showed a $6$, where a $2$ should have come. The calculator was wrong. On each floor one divides by a small rest, and so the small error in the tenth digit grows until it is larger than the floor itself. One has to calculate without any digits.

## A number that turns up again

Let us measure $\sqrt{14}$ and leave the root sign where it is. The root lies between $3$ and $4$, so the whole part is $3$ and the rest is $\sqrt{14}-3$. Now $1$ must be divided by this rest. A drawing helps. Take a square of area $14$ and cut off a square of $3$ by $3$. An L-shaped piece of area $5$ is left. One can cut it once and lay it out as a strip that is $\sqrt{14}-3$ wide and $\sqrt{14}+3$ long.

![Figure 2. What is left of the square is the strip. Its width times its length is 14 less 9.](figs/02-en.svg)

So $(\sqrt{14}-3)(\sqrt{14}+3)=5$, and this gives

$$\frac1{\sqrt{14}-3}=\frac{\sqrt{14}+3}5\approx1.348.$$

This number arrives on floor $1$. Let us call it the visitor of that floor. Its whole part is $1$, the rest is turned over again, and so on:

| Floor | Visitor | About | Whole part | Rest |
|---:|---|---:|---:|---|
| $0$ | $\sqrt{14}$ | $3.742$ | $3$ | $\sqrt{14}-3$ |
| $1$ | $\frac{\sqrt{14}+3}5$ | $1.348$ | $1$ | $\frac{\sqrt{14}-2}5$ |
| $2$ | $\frac{\sqrt{14}+2}2$ | $2.871$ | $2$ | $\frac{\sqrt{14}-2}2$ |
| $3$ | $\frac{\sqrt{14}+2}5$ | $1.148$ | $1$ | $\frac{\sqrt{14}-3}5$ |
| $4$ | $\sqrt{14}+3$ | $6.742$ | $6$ | $\sqrt{14}-3$ |

Look at the last rest. It is $\sqrt{14}-3$, exactly the rest from the roof. So the visitor of floor $5$ is the visitor of floor $1$, and everything after floor $1$ must happen once more, and then once more. Behind the garden wall the scarf has no choice. One writes this with a line over the part that repeats:

$$\sqrt{14}=[3;\overline{1,2,1,6}].$$

On floor one million there is a $6$, and nobody has to go down there to see it. So we know the convergents of $\sqrt{14}$ as well, as many as we like, and need no calculator.

## Four chairs

That was one scarf. Could it be that with another number the rests are always new, for ever? Look at the visitors once more. All of them look like $\frac{\sqrt{14}+P}Q$ with two whole numbers $P$ and $Q$. Let there be a chair for each such pair, and each visitor sits on the chair with his numbers.

Let us go along with the visitor of floor $1$. He is $\frac{\sqrt{14}+3}5$ and sits on the chair with $P=3$ and $Q=5$. His whole part is $1$, that is, $\frac55$. Take it away:

$$\frac{\sqrt{14}+3}5-\frac55=\frac{\sqrt{14}-2}5.$$

This is the rest. Now turn it over, and multiply above and below by $\sqrt{14}+2$. The strip from Figure 2 says that $(\sqrt{14}-2)(\sqrt{14}+2)$ is $14-4$:

$$\frac5{\sqrt{14}-2}=\frac{5(\sqrt{14}+2)}{14-4}=\frac{\sqrt{14}+2}2.$$

So the next visitor sits on the chair with $P=2$ and $Q=2$. Where do the two numbers come from? The new $P$ was $1\cdot5-3$, the whole part times $Q$ less the old $P$. The new $Q$ was $\frac{14-2^2}5$. With the whole part $a$ it is the same on each floor:

$$\text{new }P=a\cdot Q-P,\qquad\text{new }Q=\frac{14-(\text{new }P)^2}Q.$$

Try it from the second chair. The whole part of $2.871$ is $2$, so the new $P$ is $2\cdot2-2=2$ and the new $Q$ is $\frac{14-4}2=5$. This is the visitor of floor $3$ in the table.

So each chair knows the next one. The numbers $P$ and $Q$ are all that one needs, and as soon as a chair is taken for the second time, all repeats.

Now the chairs must be counted. Two things help, and both are proved in the mathematical secret. Below the roof, $P$ is a whole number above zero and smaller than $\sqrt{14}$. And $Q$ divides $14-P^2$ and lies between $\sqrt{14}-P$ and $\sqrt{14}+P$. For $P$ only $1$, $2$ and $3$ remain:

- $P=1$: $Q$ must divide $13$ and lie between $2.7$ and $4.7$. There is none.
- $P=2$: $Q$ must divide $10$ and lie between $1.7$ and $5.7$. That is $2$ or $5$.
- $P=3$: $Q$ must divide $5$ and lie between $0.7$ and $6.7$. That is $1$ or $5$.

![Figure 3. The dots are the numbers Q that divide 14 less P squared. Only four of them lie between the limits.](figs/03-en.svg)

So there are four chairs, for visitors without end.

![Figure 4. The table for 14. On each chair stand P and Q, and on each arrow the floor that is knitted.](figs/04-en.svg)

For any other whole number $d$ that is no square, one takes $\sqrt d$ in place of $\sqrt{14}$, and all goes in the same way. There are more chairs then, but never infinitely many. So the scarf of each such root must repeat.

::: {.verse}
**Four Chairs**

| The table had four chairs that day,
|     And guests came in, a steady flow.
| On every chair a card would say
|     To which the next in line should go.
|
| One took a seat, then two, then three,
|     The fourth one was the last of all.
| The fifth came in and asked for tea
|     And took the first chair by the wall.
:::

## The scarf without a label

At the bottom of the chest lay a scarf whose label the moths had eaten. Its stripes were $2,1,2,1,2,1$ and so on. To which number does it belong? Alice called the number $y$. If one cuts off the first two stripes, the scarf looks just as before. So below the first two floors stands the whole tower once more:

$$y=2+\frac1{1+\frac1y}.$$

![Figure 5. The tower below the first two floors is the tower itself.](figs/05-en.svg)

The lower part is $\frac y{y+1}$, and if one multiplies all by $y+1$, one gets $y^2+y=2y+2+y$, that is, $y^2-2y=2$. We know this from the square of paper in the tale of the tiler: take away half a strip on two sides and give back the corner. So $(y-1)^2=2+1=3$, and $y=1+\sqrt3$. Alice wrote a new label.

This works with any pattern. However many stripes one cuts off, in the end an equation with $y^2$ and whole numbers remains, and stripes before the pattern do no harm. So a tower that repeats always belongs to a number which solves an equation with squares and is no fraction. Such a number is called a quadratic irrational. It looks like $\frac{P+\sqrt d}Q$.

The other direction holds for all of these numbers too: each of their towers repeats at some time. The proof is again that of the chairs, only a few visitors may come first who sit outside the limits. We take on trust that this soon stops.

## Forwards and backwards

What do the patterns of the roots have in common?

| Root | Roof | Pattern | Length |
|---|---:|---|---:|
| $\sqrt{13}$ | $3$ | $1,1,1,1,6$ | $5$ |
| $\sqrt{14}$ | $3$ | $1,2,1,6$ | $4$ |
| $\sqrt{19}$ | $4$ | $2,1,3,1,2,8$ | $6$ |
| $\sqrt{61}$ | $7$ | $1,4,3,1,2,2,1,3,4,1,14$ | $11$ |
| $\sqrt{62}$ | $7$ | $1,6,1,14$ | $4$ |
| $\sqrt{63}$ | $7$ | $1,14$ | $2$ |

Each pattern begins just below the roof. Its last number is twice the roof. And what stands before it reads the same forwards and backwards. Only the length follows no simple rule: $61$ needs eleven stripes, and $63$ two.

![Figure 6. The pattern of the root of 61 as a ring of beads. Read it clockwise from the mark. The left half is the mirror image of the right half.](figs/06-en.svg)

The last number is easy to understand. The last visitor in the table of $14$ was $\sqrt{14}+3$, the root plus the roof. His whole part is $3+3$, twice the roof. When it is taken away, the rest from the roof is left, and so the pattern ends with him.

The mirror is harder to see. One has to turn the scarf over and look at its other side, where the same floors stand from below to above. The proof is in the mathematical secret.

## The scarf that nobody finished

One needle still stuck in a ball of wool, and on the label was $\sqrt[3]2$, the number whose cube is $2$. The stripes were $1,3,1,5,1,1,4,1,1,8,1,14,1,10,2,1,4,12$, and no pattern was to be seen.

![Figure 7. The first 36 floors of the cube root of 2. The last one is 534 and does not fit into the picture.](figs/07-en.svg)

It cannot repeat. A tower that repeats belongs to an equation with squares, and the cube root of $2$ solves none with whole numbers (this too we take on trust). Is there some other order in it? Do the floors stay below some bound, or do larger and larger ones come? Nobody knows. The grandmother had stopped at floor $35$, where there is a $534$, and had gone to make tea.

## The road so far

![Figure 8. From a scarf out of the window to a mirror in the pattern.](figs/08-en.svg)

Where the visitors have only finitely many chairs, the floors must repeat, and one knows the whole endless tower. This is so for the numbers that solve an equation with squares, and no other tower repeats.

::: {.verse}
**The Scarf of Fourteen**

| One, two, one, six, the needles said,
|     One, two, one, six, and round once more.
| The scarf went out beyond the shed
|     And past the wall and past the door.
|
| "How does it end?" the neighbours cried.
|     "It doesn't," said the knitter. "But
| Four stripes are all there is inside.
|     The trouble is, the lid won't shut."
:::

They pulled the scarf of $14$ in again, and it took until ten o'clock. All the numbers in the chest had come from roots. But the most famous numbers of all, the one of the circle and the one of growth, solve no such equations at all. What do the floors of such numbers do?

## The mathematical secret

> A **quadratic irrational** is an irrational number $x$ with $Ax^2+Bx+C=0$ for whole numbers $A,B,C$ that are not all $0$. It has the form $x=\dfrac{P+\sqrt d}Q$. Its **conjugate** is $x'=\dfrac{P-\sqrt d}Q$.
>
> **Theorem 1 (Euler, Lagrange).** The continued fraction of $x$ is periodic from some floor on if and only if $x$ is a quadratic irrational.
>
> **Theorem 2 (Galois).** It is periodic from the roof on if and only if $x$ is a quadratic irrational with $x>1$ and $-1<x'<0$.
>
> **The root of $d$.** Let $d>0$ be a whole number and no square. Start with $P_0=0$ and $Q_0=1$, and calculate
>
> $$a_k=\left\lfloor\frac{P_k+\sqrt d}{Q_k}\right\rfloor,\quad P_{k+1}=a_kQ_k-P_k,\quad Q_{k+1}=\frac{d-P_{k+1}^2}{Q_k}.$$
>
> Then $\sqrt d=[a_0;\overline{a_1,\dots,a_{n-1},2a_0}]$. The pattern ends at the first $n\ge1$ with $Q_n=1$, and $a_1,\dots,a_{n-1}$ reads the same backwards.

The brackets $\lfloor\ \rfloor$ mean the whole part. The line over the numbers means that they repeat for ever. An example for Theorem 2 is $\sqrt{14}+3=[\overline{6;1,2,1}]$. We have proved Theorem 1 in the direction from the pattern to the equation, and for $\sqrt d$ in the other one, up to two gaps. Here they are.

*The numbers stay whole.* On each floor $Q$ divides $d-P^2$, because it was made by such a division. The new $P$ is $aQ-P$, so $d-(aQ-P)^2$ differs from $d-P^2$ only by a multiple of $Q$. The next division comes out even as well.

*The numbers stay small.* The conjugate is the back of the scarf. Front and back go through the same calculation. At the roof the back is $-\sqrt d$. One takes away at least $1$ and gets a number below $-1$, and turned over, this lies between $-1$ and $0$. On each later floor it is the same again. So below the roof each front is above $1$, and each back is between $-1$ and $0$. Front plus back is $\frac{2P}Q$, front minus back is $\frac{2\sqrt d}Q$, and both are above zero, so $Q>0$ and $P>0$. The back is below $0$, so $P<\sqrt d$. The back is above $-1$ and the front above $1$, so $\sqrt d-P<Q<\sqrt d+P$.

*The mirror.* Let $x_k$ be the visitor of floor $k$, and turn his back over with a changed sign: $y_k=-\frac1{x_k'}$. This is a number above $1$. From $x_k=a_k+\frac1{x_{k+1}}$ one gets $y_{k+1}=a_k+\frac1{y_k}$, so the numbers $y$ show the same floors from below to above. Also, $a_k$ is the whole part of $y_{k+1}$, so each chair has only one chair before it, and the pattern begins just below the roof. For $\sqrt d$ we have $x_1=\frac1{\sqrt d-a_0}$ and $x_n=\sqrt d+a_0$, and so $y_1=x_n$ and $y_n=x_1$. The tower of $x_1$ begins with $a_1,a_2,\dots,a_{n-1}$ and that of $y_n$ with $a_{n-1},\dots,a_2,a_1$. They are the same tower.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Calculate with the root sign | An L becomes a strip: $(\sqrt{14}-3)(\sqrt{14}+3)=5$ | To know a rest exactly, where a calculator fails |
| Chairs | Four chairs for endless visitors | To see why the floors must repeat |
| The limits for $P$ and $Q$ | Three rows of dots, and four between the limits | To see why there are few chairs |
| From the pattern to the number | The scarf without a label, $y=2+\frac1{1+\frac1y}$ | To find the number that belongs to a pattern |
| The mirror | A ring of beads with $14$ at the top | To check the pattern of a root |
| The cube root of $2$ | A needle that is still in the wool | To remember where our knowledge ends |

## Think about it

1. Find the pattern of $\sqrt7$ with the table of visitors. The first rest is $\sqrt7-2$, and $(\sqrt7-2)(\sqrt7+2)=3$.
2. Which number has the tower $[4;4,4,4,\dots]$?
3. Somebody says that $\sqrt{23}=[4;\overline{1,3,2,8}]$. How do you see at one glance that this is wrong?

::: {.answers}
**Answers.** 1. The visitors are $\frac{\sqrt7+2}3$, $\frac{\sqrt7+1}2$, $\frac{\sqrt7+1}3$ and $\sqrt7+2$, with whole parts $1,1,1,4$. The rest is then $\sqrt7-2$ again. So $\sqrt7=[2;\overline{1,1,1,4}]$. 2. From $y=4+\frac1y$ one gets $y^2-4y=1$, so $(y-2)^2=1+4=5$ and $y=2+\sqrt5$. 3. Before the $8$ stand $1,3,2$, and backwards this is $2,3,1$. It would have to read the same. The right pattern is $1,3,1,8$.
:::

## History notes

**The first paper of a schoolboy.** In April $1829$ a paper on continued fractions appeared in the *Annales de mathématiques*. Its author, Évariste Galois, was seventeen years old and still at school. It was his first paper, and Theorem 2 comes from it, together with the observation that the back of the scarf shows the pattern in reverse. He died at the age of twenty.

*Source: J. J. O'Connor and E. F. Robertson, "Évariste Galois", MacTutor History of Mathematics Archive.*

**The needle in the wool.** The towers of the square roots have been understood since the eighteenth century. About those of cube roots little is known. In a paper of $2005$, Boris Adamczewski and Yann Bugeaud write that hardly anything is known about the size of the floors for such numbers. It is often conjectured that the floors have no bound, because computers have calculated many of them and they look like those of a number drawn by chance. The paper proves other things about these towers, but it leaves this question open.

*Source: B. Adamczewski and Y. Bugeaud, "On the complexity of algebraic numbers II. Continued fractions", Acta Mathematica 195 (2005).*
