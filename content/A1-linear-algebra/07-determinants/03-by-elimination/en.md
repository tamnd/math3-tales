---
title: Measuring by Making Simple
form: 2
quote: "We have eaten nothing. Kindly ask the young gentleman who has been tidying up the numbers."
by: "The mice of the grain store, in writing"
---

The grain store had been designed by a man who disliked right angles, and the builder had not dared to ask him why. No wall stood upright. The door had to be opened uphill. A ball that was laid on the floor went off by itself, and nobody had seen it since. The owner wanted to know only one thing. When the harvest came, how many carts of grain would go in?

One cart fills one cubic metre. So the surveyor needed the volume, and for this he climbed into the lowest corner. Three edges begin there. He wrote each one down as three numbers: how far it goes east, how far north and how far up.

![Figure 1. The grain store and the three edges that begin at its lowest corner.](figs/01-en.svg)

Written under each other, the three edges make a matrix, and the volume is the size of its **determinant**:

$$A=\begin{pmatrix}2&1&1\\4&3&3\\2&2&4\end{pmatrix},\qquad \det A=\ ?$$

This time the edges are the rows and not the columns. The number is the same for both lists. Tale 7.4 gives the reason, and here we only use that rows are easy to calculate with.

## First a field

Oliver looked for a formula for leaning boxes with nine numbers in it. Alice had begun on the back of the paper with something smaller, a field with the edges $(2,1)$ and $(1,3)$. Neither edge lies along the paper, so its area cannot be read off.

She did not measure the field. She pushed it. If the far edge of a field slides along its other edge, the height does not change, and so the area does not change. In numbers, a push adds a multiple of one row to another row. She took half of the first row away from the second:

$$(1,3)-\tfrac12\,(2,1)=(0,\,2.5)$$

Now the second edge stands upright. Then she pushed the first edge along the second, until it lay flat, and it became $(2,0)$.

![Figure 2. Two pushes turn the field into a rectangle. The area is 5 all the time.](figs/02-en.svg)

The field had become a rectangle, $2$ long and $2.5$ high, with the area $5$. A push changes the shape and never the area, so $5$ was the area of the crooked field too. This was the whole plan: do not measure the difficult thing. Change it, in steps that leave the volume alone, until it is an easy thing.

## The staircase

The store has three edges, but a push works there as well. If one edge slides in a direction of the other two, the roof stays at the same height over the floor, and the volume stays the same. We look for pushes that make zeros below the diagonal. This is **elimination**, the method that solved systems of equations in tale 2.2.

![Figure 3. Three pushes. Each one makes a zero, and the volume is the same in all four matrices.](figs/03-en.svg)

The last matrix has only zeros below its diagonal. The numbers $2$, $1$ and $2$ go down through it like a staircase. Such a matrix is called **triangular**, and its determinant needs no more work. It is the product of the stairs:

$$\det A=2\times1\times2=4$$

But the matrix still has some ones in its upper corner. Why may we forget them? Because they could be pushed away too. The last row is $(0,0,2)$. Take half of it away from each of the other rows. They become $(2,1,0)$ and $(0,1,0)$, and only the last column has changed. Then take the second row away from the first, which becomes $(2,0,0)$. What is left is an upright box with the edges $2$, $1$ and $2$.

![Figure 4. The crooked store and the upright box that it can be pushed into. Both hold 4 carts.](figs/04-en.svg)

In the picture the store looks much larger than the box. It is longer, but it is also as thin as a hedge: between its two widest walls there is only about a third of a metre. A drawing shows the length at once and hides the thinness, and this is a good reason to trust the numbers.

The last pushes change no stair, so nobody has to do them. It is enough to know that somebody could.

And if a stair is $0$? Then the product is $0$, and the store is flat. Look at the rows $(2,1,1)$, $(0,0,3)$ and $(0,0,2)$, where the middle stair is missing. The last two edges both go straight up, so they lie on one line. Three edges with only two directions lie in one plane, and not a single grain goes in.

## Half the grain is gone

The owner came to hear the result, and Oliver wished to show him a neat page. In the third row of the store he saw $(2,2,4)$. All three numbers were even, which seemed to him a waste of ink. He wrote $(1,1,2)$ instead and began again, very carefully, and at the end he read out the volume. It was $2$.

An hour before, it had been $4$. The owner went white. Two men were sent to look for mice.

![Figure 5. One edge is half as long, so the store holds half as much.](figs/05-en.svg)

::: {.verse}
**Who Ate the Grain?**

| The store held four good carts of grain.
|     By noon there were but two.
| They searched the roof, they searched the drain,
|     They asked the cats they knew.
|
| "A mouse!" cried one. "A hole!" cried one.
|     "The moon!" another said.
| Then Oliver put down his pen
|     And turned a little red.
|
| "I halved a row to make it neat.
|     I thought it would not mind."
| "Then write the two outside the door,
|     Where every man can find."
:::

A row is an edge of the store. If one edge becomes half as long, half of the volume is gone. This does not mean that the step is forbidden. It has a price, and the price must be written down. Oliver should have put the factor $2$ in front:

$$\det\begin{pmatrix}2&1&1\\4&3&3\\2&2&4\end{pmatrix}=2\det\begin{pmatrix}2&1&1\\4&3&3\\1&1&2\end{pmatrix}=2\times2=4$$

In a system of equations we may halve a row whenever we like, because the solutions stay the same. Here we do not look for solutions. We look for a volume, and only a push is free.

| Step | What happens to the determinant | Why |
|---|---|---|
| Add a multiple of one row to another row | It stays the same | The store is pushed, and its height stays |
| Exchange two rows | It changes its sign | The edges are named in the other order |
| Multiply a row by $c$ | It is multiplied by $c$ | One edge becomes $c$ times as long |

## The store that would not begin

The man who disliked right angles had built a second store. Its first edge went neither east nor west:

$$B=\begin{pmatrix}0&2&1\\1&1&1\\2&0&3\end{pmatrix}$$

The first stair is $0$. No multiple of the first row can make a zero under it, since $0$ times anything is $0$. Oliver was ready to say that this store was flat. But the zero is only in the wrong place. The second row begins with a $1$, so it may go first. This is the second step of the table, and its price is a minus sign.

![Figure 6. The first two rows change places and the sign turns. Then two pushes make the staircase.](figs/06-en.svg)

The stairs are $1$, $2$ and $2$. Their product is $4$, and with the price of the exchange we get $\det B=-4$. The store holds $4$ carts. The minus sign says only that the three edges were written down in a left-handed order, like the thumb, the first finger and the middle finger of a left hand.

Sometimes no exchange helps. If every number from the stair downwards is $0$, there is nothing that could go first. The rows from there on have one direction too few, like $(0,0,3)$ and $(0,0,2)$ before. So the store is flat after all, and the determinant is $0$.

## The race

One could also do without pushing. There is a formula that adds and subtracts products, as $ad-bc$ does for a field. For a store with three edges it has $6$ products. For $n$ edges it has $n!=1\times2\times\dots\times n$ of them. Professor Abel, who made the gates of the last two tales, had come to see the crooked stores, and he and Alice held a race on paper. Alice took the long formula and he took elimination. Every multiplication, division, addition and subtraction counted as one step. Six products of three numbers need $12$ multiplications, and $5$ more steps add them up. That is $17$. Our three pushes need $13$ steps and the product of the stairs needs $2$.

| Size of the matrix | Products in the long formula | Steps for the long formula | Steps for elimination |
|---:|---:|---:|---:|
| 3 | 6 | 17 | 15 |
| 5 | 120 | 599 | 74 |
| 10 | 3,628,800 | 36,287,999 | 624 |
| 20 | 2,432,902,008,176,640,000 | 48,658,040,163,532,799,999 | 5,149 |

![Figure 7. The steps of both methods. Each mark on the scale is a thousand times the one before it, and 10⁹ is a one with nine zeros.](figs/07-en.svg)

For the grain store it is nearly a draw. At size $5$ the long formula is far behind. At size $20$, a computer that does a thousand million steps in each second would need more than $1{,}500$ years for it. Elimination needs about $\tfrac23n^3$ steps for a large matrix, and here that is less than the time of a blink. For a matrix of numbers, computers today usually find the determinant in this way.

A computer must be careful with the answer, though. Take a machine that shortens each of $100$ directions to one tenth. Its determinant is $0.1^{100}$, a decimal with ninety-nine zeros after the point before the first other digit. It looks like zero, but nothing is flat, since we can make every direction ten times as long again. A small determinant does not mean that something is nearly flat. It can also mean that there are many directions, or that the unit is large: a garden has a small number in square kilometres. Only a determinant that is exactly $0$ says that there is no way back.

## The road so far

![Figure 8. From the edges to the volume. The exchange is only necessary when a stair is 0.](figs/08-en.svg)

The owner ordered sacks for four carts of grain. On the door of the store, beside a large painted $2$ that nobody wished to remove, Alice pinned the instructions:

::: {.verse}
**Down the Stairs**

| Write down the edges, row by row,
| And clear away what stands below.
| A push is free and moves no grain.
| Exchange two rows: the sign again.
| And if you halve a row, take care
| To keep the two outside somewhere.
| When only stairs are left to you,
| Begin on top and walk them through,
| And as you go down, multiply.
| A stair of nought? No room for rye.
:::

The professor had won the race with elimination, but he kept looking at the number $6$ in the table. Where do six products come from, and why exactly six? The answer, he said, was a matter of who sits where, and one should ask some guests to dinner.

## The mathematical secret

> **Triangular matrices.** If all entries below the diagonal of $U$ are $0$, then $\det U=u_{11}u_{22}\cdots u_{nn}$. The same is true if all entries above the diagonal are $0$.
>
> **Row steps.** If a multiple of one row is added to another row, the determinant stays the same. If two rows change places, it changes its sign. If one row is multiplied by $c$, it is multiplied by $c$.
>
> **Determinant by elimination.** Suppose that $s$ exchanges and any number of pushes change $A$ into a triangular matrix $U$. Then $\det A=(-1)^s\,u_{11}u_{22}\cdots u_{nn}$.
>
> **Cost.** For a large $n\times n$ matrix this takes about $\tfrac23n^3$ steps of calculation.

The number $u_{22}$ is the one in row $2$ and column $2$, and the numbers $u_{11},u_{22},\dots$ are the diagonal, our stairs. The sign $(-1)^s$ is $+1$ if the number $s$ of exchanges is even, and $-1$ if it is odd. If a column has only zeros from the stair downwards, that stair is $0$, and so is $\det A$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Push | The store leans less and holds the same | Make zeros without changing the volume |
| Triangular matrix | A staircase of numbers | Read the determinant as a product |
| Factor of a row | The painted 2 on the door | Keep what a tidy step takes away |
| Exchange | The second row goes first | Begin although the first stair is 0 |
| Elimination | A crooked store becomes a box | Measure large matrices in a short time |
| Small determinant | A hundred directions at one tenth | Do not take a small number for a flat store |

## Think about it

1. A matrix has the rows $(3,5,7)$, $(0,2,9)$ and $(0,0,4)$. What is its determinant, and how do the numbers $5$, $7$ and $9$ matter?
2. A store has the edges $(1,2,3)$, $(2,4,6)$ and $(5,1,1)$. Find its volume with one push.
3. Oliver finds the determinant of $\begin{pmatrix}1&2\\3&4\end{pmatrix}$. He first multiplies the second row by $2$, then makes a push, and gets $-4$. What did he forget, and what is the correct answer?

::: {.answers}
**Answers.** 1. It is $3\times2\times4=24$. The numbers $5$, $7$ and $9$ do not matter, because pushes can clear them without touching the stairs. 2. Take twice the first row away from the second, and the second row becomes $(0,0,0)$. An edge of length zero gives the volume $0$. The first two edges were on one line. 3. He forgot the price of the first step. His number is twice too large in size, and the determinant is $-4:2=-2$. Check: $1\times4-2\times3=-2$.
:::

## History notes

**Rods on a counting board.** The Chinese book *Nine Chapters on the Mathematical Art* has a chapter called "Calculation by Square Tables". It solves eighteen problems, with up to six equations for six unknown numbers. The numbers of each equation stand in a column. Multiples of one column are taken from another until only a triangle of numbers is left, and negative numbers are used on the way. The book uses the triangle to find unknown amounts and not a volume, but the steps are the steps of Alice.

*Source: J. J. O'Connor and E. F. Robertson, "Nine Chapters on the Mathematical Art", MacTutor.*

**The warning of the machines.** NumPy is a program library that many scientists use. Its handbook says that the determinant is computed with an $LU$ factorization, which is elimination with the steps written down. For the matrix with the rows $(1,2)$ and $(3,4)$ it shows the answer $-2.0$ and adds that the result may vary. A computer rounds its numbers, and different machines do not round in the same way. For very small and very large determinants it has a second command, which returns the sign and the logarithm of the size. So the hundred directions at one tenth do not become a false zero.

*Source: NumPy Manual, version 2.5, "numpy.linalg.det" and "numpy.linalg.slogdet".*
