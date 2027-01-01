---
title: Saturday at the Turning Shop
form: 2
quote: "Every tool goes back to its place after use. The mug is a tool. So was the tea."
by: "Notice on the door of the turning shop"
---

On Saturday the lathe has a day off. The belt hangs loose, two squares hang on the wall, and the turner has gone to buy tea. He left the door open, and under the lamp lie two rods tied at a right angle, a wooden cube and a pack of paper. Whoever comes in may try the things out.

## The laboratory

### 1. Two rods and four numbers

The plate of a machine depends on the rods that one measures with. Here both rods are turned together and stay at a right angle, and the four numbers of the plate change with them. The two numbers that are not on the diagonal are the corners. If both are $0$, the set-up is a good one and the tea lies still. Four plates can be tried:

$$\begin{pmatrix}2&1\\1&2\end{pmatrix}\qquad\begin{pmatrix}1&1\\0&2\end{pmatrix}\qquad\begin{pmatrix}1&1\\-1&3\end{pmatrix}\qquad\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

::: {.play #tied-rods}
![](figs/01-en.svg)

**For which of the four plates can both corners be made 0 at the same time?** Say your guess aloud, choose a plate, and turn the rods.

On paper it goes like this. Draw the rods $\mathbf q_1$ and $\mathbf q_2$ with the length $1$ at some angle. Calculate the answers $A\mathbf q_1$ and $A\mathbf q_2$. The upper corner is the inner product of $\mathbf q_1$ with $A\mathbf q_2$, and the lower corner is that of $\mathbf q_2$ with $A\mathbf q_1$. Turn the rods by $15$ degrees and do it again.
:::

This is what comes out. Read it after your guess.

| Plate | The upper corner is 0 at | The lower corner is 0 at | Upper minus lower |
|---|---|---|---:|
| $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | 45°, 135° | 45°, 135° | $0$ |
| $\begin{pmatrix}1&1\\0&2\end{pmatrix}$ | 90°, 135° | 0°, 45°, 180° | $1$ |
| $\begin{pmatrix}1&1\\-1&3\end{pmatrix}$ | 135° | 45° | $2$ |
| $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | never | never | $-2$ |

Only the first. The last column gives the reason. The difference of the two corners is the same at each angle, so both can be $0$ only if it is $0$ from the start, and then the plate is symmetric.

Why does the difference not change? Split the plate into a symmetric one and a multiple of the quarter turn, for instance

$$\begin{pmatrix}1&1\\0&2\end{pmatrix}=\begin{pmatrix}1&\tfrac12\\\tfrac12&2\end{pmatrix}-\tfrac12\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

The symmetric part has equal corners on all rods at right angles, so it adds nothing to the difference. And a quarter turn looks the same from each angle. Its part of the difference is $\frac12-\left(-\frac12\right)=1$, always.

Two more things stay the same while the rods turn: the sum of the diagonal, and the sum of the squares of all four numbers. And where the lower corner is $0$, the first rod lies on a line that the machine keeps. The second plate has two such lines, at $0$ and at $45$ degrees. They are not at a right angle, and that was the casting that wobbles.

The quarter turn has the chalk mark, and still its two corners are never $0$. They are $-1$ and $1$ at each angle. It needs rods with turning numbers, and one does not reach those by turning rods on a table.

### 2. A cube that is turned twice

You need a cube, for instance a die, a sugar cube or a cheese cut with care. Look at it from the front corner on the left, so that you see three faces. Write $A$ on the top, $B$ on the front and $C$ on the left side. One round has two moves. First tilt the cube away from you, so that the front comes up to the top. Then turn it by a quarter to the left on the table, against the hands of the clock if you look from above. Each move is a quarter turn. How many rounds does it take until the cube stands there as at the start?

![Figure 1. The cube from its front corner on the left, at the start and after one, two and three rounds.](figs/02-en.svg)

| | Top | Front | Left |
|---|---|---|---|
| Start | A | B | C |
| after 1 round | B | C | A |
| after 2 rounds | C | A | B |
| after 3 rounds | A | B | C |

One is tempted to say four, because of the quarters. But it is three. The corner at which the three faces meet has not moved from its place, and the faces go round it as cap, square and mug went round on their nails. One after the other, two quarter turns are a third of a turn, about the line through this corner and the opposite one. Each turn of space has such a line. Its three numbers have the size $1$ and the product $1$. If one of them is not real, its conjugate is there too, and the two have the product $1$, so the third is $1$. If all three are real, they are $1$ or $-1$, and with the product $1$ they cannot all be $-1$.

### 3. A circle on a pack of paper

You need a full pack of printing paper ($500$ sheets are about $5$ centimetres high), or a pile of cards of this height, a pencil and something round. Press the pile together and draw a circle on its side, as large as will fit, with its centre marked. Now push the pile aslant with a flat book, so that each sheet slides a little farther than the one below it. Stop when the top sheet has slid as far as the pile is high. This machine is the shear $\begin{pmatrix}1&1\\0&1\end{pmatrix}$. The circle has become an egg. How much longer is it than wide?

![Figure 2. The side of the pile before and after the push. The cross in the circle is the one whose arms come out at a right angle.](figs/03-en.svg)

Measure the longest and the shortest line through the centre. If the circle was $4$ centimetres wide, you find about $6.5$ and $2.5$. So the stretches are about $1.62$ and $0.62$, and the egg is about $2.6$ times as long as wide. The calculation agrees: the machine and then its partner give $\begin{pmatrix}1&1\\1&2\end{pmatrix}$, this has the numbers $2.618$ and $0.382$, and their roots are $1.618$ and $0.618$. The product of the two stretches is $1$, for no paper was added and none was taken away.

There is also a cross in this circle that is still a right angle in the egg. To find it, draw the two arms of the egg, push the pile upright again, and look where the arms have gone. In the circle the long arm stood at $58.3$ degrees, and in the egg it lies at $31.7$. So this machine has no mark and keeps only one line, and yet it is a stretch and then a turn, by about $26.6$ degrees to the right.

## Puzzles

The first ones are easy. For the last two take a chair.

1. Which of these four have the chalk mark? Which are self-adjoint, and which are unitary? $\begin{pmatrix}1&1\\-1&1\end{pmatrix}$, $\begin{pmatrix}1&1\\0&2\end{pmatrix}$, $\begin{pmatrix}0&i\\i&0\end{pmatrix}$, $\begin{pmatrix}2&1+i\\1-i&3\end{pmatrix}$.
2. The plate $\begin{pmatrix}1&2\\-2&5\end{pmatrix}$ keeps the line of $(1,1)$. Put the first rod there and the second at a right angle. What does the plate read now? Check it with the sum of the squares.
3. Which of these are positive? $\begin{pmatrix}1&2\\2&1\end{pmatrix}$, $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$, $\begin{pmatrix}1&i\\-i&1\end{pmatrix}$, $\begin{pmatrix}0&0\\0&-1\end{pmatrix}$.
4. A self-adjoint machine, used five times, does nothing at all to any push. What does it do when it is used once?
5. Three cups stand in a ring with $6$, $0$ and $0$ spoons of sugar. In each round every cup gets the mean of its two neighbours. Find a good set-up of the machine, or at least its numbers. How far is each cup from $2$ after ten rounds?
6. In the second experiment, do the two moves in the other order: first the quarter turn on the table, then the tilt. Which corners of the cube stay in their places now?
7. The machine $\begin{pmatrix}2&2\\-1&1\end{pmatrix}$ has no mark. Find a cross that goes in and comes out at a right angle, and the two stretches.
8. Which machines are positive and keep all lengths as well?
9. A machine with a mark has the numbers $1$, $i$ and $-1$ on the three rods of a good set-up. For which pushes of length $1$ does the gauge show $0$?

::: {.answers}
**Answers.**

1. All but the second. The third is unitary, and the fourth is self-adjoint. The first is neither, for it stretches by $\sqrt2$ and turns by $45$ degrees.
2. It reads $\begin{pmatrix}3&4\\0&3\end{pmatrix}$, and $1+4+4+25=34=9+16+9$. The difference of the corners was $4$ and is $4$.
3. The second, with the numbers $1$ and $3$, and the third, with $2$ and $0$. The first has the number $-1$, and so has the fourth.
4. Nothing. On its rods it has real numbers with the fifth power $1$, and the only one is $1$.
5. The number of the step is $z$ with $z^3=1$, and the machine has $\frac12(z+z^2)$. That is $1$ on $(1,1,1)$, and $-\frac12$ on everything at a right angle to it. The cups are at first $4$, $-2$ and $-2$ away from the mean $2$. After ten rounds this is multiplied by $\left(-\frac12\right)^{10}=\frac1{1024}$. So the first cup is $\frac4{1024}$ above $2$, about $0.004$, and the other two are $\frac2{1024}$ below, about $0.002$.
6. The one behind on the left at the top, and the one opposite, in front on the right at the bottom. The three rounds remain.
7. $(1,1)$ becomes $(4,0)$ and $(1,-1)$ becomes $(0,-2)$. The lengths grow from $\sqrt2$ to $4$ and from $\sqrt2$ to $2$, so the stretches are $2\sqrt2$ and $\sqrt2$.
8. Only the one that does nothing. Its numbers are $0$ or more, and they have the size $1$. So stretches and turns have only this one machine in common.
9. Let $a$, $b$ and $c$ be the squared lengths of the three pieces. They add up to $1$, and the gauge shows $a+ib-c$. It is $0$ only for $b=0$ and $a=c=\frac12$. So nothing may lie on the second rod, and the pieces on the other two are equally long.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What can one always have? | Rods at right angles on which the plate is upper triangular | If an eigenvalue is not real, one needs complex numbers |
| Which machines have a good set-up of kept lines? | The normal ones, $T^{*}T=TT^{*}$ | A sum of two normal machines need not be normal |
| And with real numbers only? | Self-adjoint: all lines. Normal: lines, and planes with a stretch and a turn | A quarter turn keeps no real line |
| Does one set-up suit a whole box? | Yes, if all are normal and each two commute | If numbers are equal, do not choose the rods too early |
| When has a machine a positive root? | When it is positive, and then there is exactly one | There can be many other roots |
| What is left for all the others? | $T=U\,P$, one cross in and another out | $U$ is unique only if nothing is pressed flat |

::: {.verse}
**How the Turner Asks**

| He asks no casting what it cost,
|     Nor where it learned to spin.
| Three knocks, and not a word is lost:
|     He lays his square within.
|
| If it can keep two lines for him
|     That meet as corners do,
| The tea lies quiet to the brim,
|     And he can drink it too.
|
| If not, he doesn't curse or shout,
|     Nor throw it on the stack.
| One square goes in, and one comes out:
|     One nail in front, one back.
:::

## The next door

The turner came back with the tea at five. He hung his cap on its nail, as every evening, and looked at what lay on the bench. It was the plate with $2$ and $1$ over $1$ and $2$, which had been there for the whole week. On it stood the gauge that shows the inner product of a push with its answer, and Alice was still reading numbers from it: $2$ for $(1,0)$, $6$ for $(1,1)$.

"You have switched the lathe off," said the turner. "Nothing goes through there any more."

Nothing did. The pushes lay on the bench, each in its place, and not one of them had moved. And still the plate gave a number for each of them. On the lathe a plate moves things. What if the same plate moves nothing and only measures?
