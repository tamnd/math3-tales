---
title: The Pattern in the Roots
form: 2
quote: "I have been open since the wedding, and no, thank you, I am not cold."
by: "The lid of the chest"
---

The chest had belonged to Urradom's grandmother, and in sixty years nobody had managed to close it. It was full of scarves. The grandmother had knitted one for each number that she measured. Each floor of the tower became a stripe, with as many rows as the number on the floor says, and blue and orange took turns. But the tower of $\sqrt2$ has no lowest floor. So its scarf has no last stripe, and the old lady had been a conscientious knitter.

Oliver wanted to see the end of such a scarf all the same. He took the one with the label $\sqrt{14}$ and pulled. When the table was full, he let it down out of the window. It went across the yard, past the shed and over the garden wall, and from outside one could hear him count: three, one, two, one, six, one, two, one, six. After an hour he came back, because it was time for supper.

"It goes on like that," he said. Alice looked out of the window, where the scarf lay over the wall. "You have been as far as the wall," she said. "How do you know what it does behind it?"

## Seven labels

She was right to ask. Nobody can look through a list without an end. But first they took a few more scarves out of the chest and wrote down what they saw.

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

(The labels $4$ and $9$ are missing. Their roots are whole numbers. A scarf with two rows is a pot holder, and it hangs in the kitchen.)

All seven repeat. Is this a law? Alice typed $\sqrt{14}$ into a calculator with ten digits and went down floor by floor. For thirteen floors below the roof all was well: $1,2,1,6,1,2,1,6,1,2,1,6,1$. Then the calculator showed a $6$, where a $2$ should have come. Had the scarf made a mistake, or the calculator? On each floor one divides by a small rest, and thus the small error in the tenth digit grows until it is larger than the floor itself. Digits do not get one over the wall. One has to calculate without any digits.

## A number that turns up again

Let us measure $\sqrt{14}$ and leave the root sign where it is. The root lies between $3$ and $4$, so the whole part is $3$ and the rest is $\sqrt{14}-3$. Now $1$ must be divided by this rest. A drawing helps. Take a square of area $14$ and cut off a square of $3$ by $3$. An angle of area $5$ is left. One can cut it once and lay it out as a strip that is $\sqrt{14}-3$ wide and $\sqrt{14}+3$ long.

![Figure 2. What is left of the square is the strip. Its width times its length is 14 less 9.](figs/02-en.svg)

So $(\sqrt{14}-3)(\sqrt{14}+3)=5$, and this gives

$$\frac1{\sqrt{14}-3}=\frac{\sqrt{14}+3}5\approx1.348.$$

This number arrives on the first floor. Let us call it the visitor of that floor. Its whole part is $1$, and the rest is $\frac{\sqrt{14}+3}5-1=\frac{\sqrt{14}-2}5$. We turn it over in the same way. This time $(\sqrt{14}-2)(\sqrt{14}+2)=10$, and the next visitor is $\frac{5(\sqrt{14}+2)}{10}=\frac{\sqrt{14}+2}2$. And so on:

| Floor | Visitor | About | Whole part | Rest |
|---:|---|---:|---:|---|
| $0$ | $\sqrt{14}$ | $3.742$ | $3$ | $\sqrt{14}-3$ |
| $1$ | $\frac{\sqrt{14}+3}5$ | $1.348$ | $1$ | $\frac{\sqrt{14}-2}5$ |
| $2$ | $\frac{\sqrt{14}+2}2$ | $2.871$ | $2$ | $\frac{\sqrt{14}-2}2$ |
| $3$ | $\frac{\sqrt{14}+2}5$ | $1.148$ | $1$ | $\frac{\sqrt{14}-3}5$ |
| $4$ | $\sqrt{14}+3$ | $6.742$ | $6$ | $\sqrt{14}-3$ |

Look at the last rest. It is $\sqrt{14}-3$, the rest from the roof, and not nearly so but exactly so. Hence the visitor of floor $5$ is the visitor of floor $1$, and everything that happened after floor $1$ must happen once more, and after that once more. Behind the garden wall the scarf has no choice. One writes this with a line over the part that repeats:

$$\sqrt{14}=[3;\overline{1,2,1,6}].$$

On floor one million there is a $6$, by the way. Nobody has to go down there to see it.

## Four chairs

That was one scarf. Could it be that with another number the rests are always new, for ever? Look at the visitors once more. All of them look like $\frac{\sqrt{14}+P}Q$ with two whole numbers $P$ and $Q$. Think of a chair for each such pair, and the visitor sits down on the chair with his numbers. The whole secret is that there are few chairs.

*The numbers stay whole.* From the visitor $\frac{\sqrt{14}+P}Q$ take away the whole part $a$. The rest is $\frac{\sqrt{14}-P'}Q$ with $P'=aQ-P$. Turned over, it has $P'$ on top and

$$Q'=\frac{14-P'^2}Q$$

below. Does this division come out even? Our $Q$ divides $14-P^2$, for it was made in this way one floor above. And $P'$ is $-P$ plus a multiple of $Q$, so $14-P'^2$ differs from $14-P^2$ only by a multiple of $Q$. It comes out even.

*The numbers stay small.* Each scarf has a back. The back of a visitor is the same number with $-\sqrt{14}$ in place of $\sqrt{14}$. Front and back go through the same calculation. At the roof the back is $-3.742$. One takes away at least $1$ and gets a number below $-1$, and turned over, this lies between $-1$ and $0$. On the next floor it is the same again. So from the first floor on, each front is above $1$, and each back is between $-1$ and $0$.

![Figure 3. The four visitors on a line. The fronts are above 1, the backs between −1 and 0.](figs/03-en.svg)

This leaves little room. The front plus the back is $\frac{2P}Q$, and the front minus the back is $\frac{2\sqrt{14}}Q$. Both are above zero, so $Q$ and $P$ are positive. The back is negative, so $P$ is smaller than $\sqrt{14}$. The front is above $1$, so $Q$ is smaller than $\sqrt{14}+P$. The back is above $-1$, so $Q$ is larger than $\sqrt{14}-P$. For $P$ only $1$, $2$ and $3$ remain:

- $P=1$: $Q$ must divide $13$ and lie between $2.7$ and $4.7$. There is none.
- $P=2$: $Q$ must divide $10$ and lie between $1.7$ and $5.7$. That is $2$ or $5$.
- $P=3$: $Q$ must divide $5$ and lie between $0.7$ and $6.7$. That is $1$ or $5$.

So there are four chairs, for visitors without end.

*Each chair knows the next one.* From $P$ and $Q$ alone one gets the whole part, the rest and the next pair. As soon as a chair is taken for the second time, all repeats.

![Figure 4. The table for 14. On each chair stand P and Q, and on each arrow the floor that is knitted.](figs/04-en.svg)

For any other whole number $d$ that is no square, the same three steps hold with $\sqrt d$ in place of $\sqrt{14}$. There $P$ is below $\sqrt d$ and $Q$ below $2\sqrt d$. So there are fewer than $2d$ chairs, and after at most that many floors the pattern is back. Some chairs can stay empty. More than all of them cannot be taken.

::: {.verse}
**Four Chairs**

| The table had four chairs that day,
|     And guests came in, each one in turn.
| Each chair had on its back the way
|     To which the next one must adjourn.
|
| One took a seat, then two, then three,
|     The fourth one filled the table. Then
| The fifth came in and asked for tea
|     And took the first one's chair again.
:::

## The scarf without a label

At the bottom of the chest lay a scarf whose label the moths had eaten. Its stripes were $2,1,2,1,2,1$ and so on. To which number does it belong? Alice called the number $y$. If one cuts off the first two stripes, the scarf looks just as before. So below the first two floors stands the whole tower once more:

$$y=2+\frac1{1+\frac1y}.$$

![Figure 5. The tower below the first two floors is the tower itself.](figs/05-en.svg)

The lower part is $\frac y{y+1}$, and if one multiplies all by $y+1$, one gets $y^2+y=2y+2+y$, that is, $y^2=2y+2$. The solution above zero is $y=1+\sqrt3$. Alice wrote a new label.

This works with any pattern. However many stripes one cuts off, $y$ stands above and below in a fraction with whole numbers, and if one clears it away, an equation with $y^2$ remains. If there are other stripes before the pattern, it does not matter, for they too only calculate with whole numbers. So a tower that repeats always belongs to a number which solves an equation with squares and is no fraction. Such a number is called a quadratic irrational. It looks like $\frac{P+\sqrt d}Q$.

The other direction holds for all of these numbers too: each of their towers repeats at some time. The proof is that of the chairs, only the back may wander about for a few floors before it falls into the place between $-1$ and $0$. We take on trust that it always gets there.

## Forwards and backwards

Now look at the scarves of the roots with an eye for beauty. What do the patterns have in common?

| Root | Roof | Pattern | Length |
|---|---:|---|---:|
| $\sqrt{13}$ | $3$ | $1,1,1,1,6$ | $5$ |
| $\sqrt{14}$ | $3$ | $1,2,1,6$ | $4$ |
| $\sqrt{19}$ | $4$ | $2,1,3,1,2,8$ | $6$ |
| $\sqrt{61}$ | $7$ | $1,4,3,1,2,2,1,3,4,1,14$ | $11$ |
| $\sqrt{62}$ | $7$ | $1,6,1,14$ | $4$ |
| $\sqrt{63}$ | $7$ | $1,14$ | $2$ |

Each pattern begins just below the roof. Its last number is twice the roof. And what stands before it reads the same forwards and backwards. Only the length jumps as it likes: $61$ needs eleven stripes, and $63$ two.

![Figure 6. The pattern of the root of 61 as a ring of beads. The left half is the mirror image of the right half.](figs/06-en.svg)

The mirror comes from two small rules. From one chair to the next we had $P+P'=aQ$ and $QQ'=d-P'^2$. If one walks round the table backwards, $P$ and $P'$ change places, and $Q$ and $Q'$ as well, and both rules say the same as before. The whole part $a$ stays the same too, since $\frac{\sqrt d+P'}Q$ is $a$ plus a bit less than $1$ (the back without its minus sign). So the way back obeys the same rules as the way there.

Now look at the chair with $Q=1$. There $P$ has to be closer than $1$ below $\sqrt d$, so $P$ is the roof. Its visitor is $\sqrt d$ plus the roof, the whole part is twice the roof, and the rest is the same as at the roof. So this chair ends the pattern. If one starts from it forwards or backwards, one starts with the same numbers and the same rules, and so one meets the same floors. For $14$ the numbers $Q$ in turn are $1,5,2,5,1$.

## The scarf that nobody finished

One needle still stuck in a ball of wool, and on the label was $\sqrt[3]2$, the number whose cube is $2$. The stripes were $1,3,1,5,1,1,4,1,1,8,1,14,1,10,2,1,4,12$, and no pattern was to be seen.

![Figure 7. The first 36 floors of the cube root of 2. The last one is 534 and does not fit into the picture.](figs/07-en.svg)

It cannot repeat. A tower that repeats belongs to an equation with squares, and the cube root of $2$ solves none with whole numbers (this too we take on trust). There are no chairs with two numbers here. So is there some other order in it? Do the floors stay below some bound, or do larger and larger ones come? Nobody knows. The grandmother had stopped at floor $35$, where there is a $534$. It is said that she put down the needles, looked at the ball of wool and went to make tea.

## The road so far

![Figure 8. From a scarf out of the window to a mirror in the pattern.](figs/08-en.svg)

An endless tower can be known completely if its visitors have only finitely many chairs. This is so for the numbers that solve an equation with squares, and for no others.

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

They pulled the scarf of $14$ in again, and it took until ten o'clock. All the numbers in the chest had been roots of some kind. But the most famous numbers of all, the one of the circle and the one of growth, are no roots at all. What do the floors of such numbers do?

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

The brackets $\lfloor\ \rfloor$ mean the whole part. The line over the numbers means that they repeat for ever. The conjugate is the back of the scarf. An example for Theorem 2 is $\sqrt{14}+3=[\overline{6;1,2,1}]$. The number $\sqrt{14}$ is none, because its back is $-3.742$. We have proved Theorem 1 for the towers of $\sqrt d$ and in the direction from the pattern to the equation.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Calculate with the root sign | An angle becomes a strip: $(\sqrt{14}-3)(\sqrt{14}+3)=5$ | To know a rest exactly, where a calculator fails |
| Chairs | Four chairs for endless visitors | To see why the floors must repeat |
| The back of a number | The other side of the scarf, between $-1$ and $0$ | To see why there are few chairs |
| From the pattern to the number | The scarf without a label, $y=2+\frac1{1+\frac1y}$ | To find the number that belongs to a pattern |
| The mirror | A ring of beads with $14$ at the top | To check the pattern of a root |
| The cube root of $2$ | A needle that is still in the wool | To remember where our knowledge ends |

## Think about it

1. Find the pattern of $\sqrt7$ with the table of visitors. The first rest is $\sqrt7-2$, and $(\sqrt7-2)(\sqrt7+2)=3$.
2. Which number has the tower $[4;4,4,4,\dots]$?
3. Somebody says that $\sqrt{23}=[4;\overline{1,3,2,8}]$. How do you see at one glance that this is wrong?

::: {.answers}
**Answers.** 1. The visitors are $\frac{\sqrt7+2}3$, $\frac{\sqrt7+1}2$, $\frac{\sqrt7+1}3$ and $\sqrt7+2$, with whole parts $1,1,1,4$. The rest is then $\sqrt7-2$ again. So $\sqrt7=[2;\overline{1,1,1,4}]$. 2. From $y=4+\frac1y$ one gets $y^2=4y+1$, so $y=2+\sqrt5$. 3. Before the $8$ stand $1,3,2$, and backwards this is $2,3,1$. It would have to read the same. The right pattern is $1,3,1,8$.
:::

## History notes

**The first paper of a schoolboy.** In April $1829$ a paper on continued fractions appeared in the *Annales de mathématiques*. Its author, Évariste Galois, was seventeen years old and still at school. It was his first paper, and Theorem 2 comes from it, together with the observation that the back of the scarf shows the pattern in reverse. He died at the age of twenty. He became famous for something else, his theory of which equations can be solved with roots. But there too he looked at how the solutions of an equation can change places, as front and back do here.

*Source: J. J. O'Connor and E. F. Robertson, "Évariste Galois", MacTutor History of Mathematics Archive.*

**The needle in the wool.** The towers of the square roots have been understood since the eighteenth century. About those of cube roots little is known. In a paper of $2005$, Boris Adamczewski and Yann Bugeaud write that hardly anything is known about the size of the floors for such numbers. It is often conjectured that the floors have no bound, because computers have calculated many of them and they look like those of a number drawn by chance. The paper proves other things about these towers, but it leaves this question open. The scarf still waits for its knitter.

*Source: B. Adamczewski and Y. Bugeaud, "On the complexity of algebraic numbers II. Continued fractions", Acta Mathematica 195 (2005).*
