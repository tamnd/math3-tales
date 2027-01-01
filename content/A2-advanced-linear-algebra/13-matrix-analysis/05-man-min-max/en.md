---
title: The Highest Point on the Rim
form: 2
quote: "Please do not wake the instrument."
by: "A card, leaning against a cat"
---

Nobody had asked the cat. Euclid is black, belongs to no department of the Dark Works, and had gone into the hall with the echo because there was an old drum in it, as wide as a small table and warm from the lamp.

The drum has lost its skin. Only the rim is left, and it goes up and down like the edge of a hat on which somebody has sat. Old Professor Abel said that it was made so on purpose. For each direction from the middle, the rim has the height that a certain plate prescribes. Alice, who likes to know why, asked for the plate. Oliver, who likes to be first, asked for a tape.

## A height for each direction

A plate is a matrix. It takes a push, here a pair of numbers, and answers with another push:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

Take a push of length $1$, so an arrow from the middle of the drum to the rim. Let the plate answer it, and ask how much of the answer goes along with the push. This is the dot product of the push and the answer: multiply the first numbers, multiply the second numbers, add. For the push $(0.6,\,0.8)$ the answer is $(2,\,2.2)$, and $0.6\cdot2+0.8\cdot2.2=2.96$. So the rim has the height $2.96$ there, in feet above the floor. For $\mathbf x=(x,y)$ the height is

$$\mathbf x^{\mathsf T}A\,\mathbf x=2x^2+2xy+2y^2$$

Oliver measured at the four marks that a carpenter would choose: right, back, left and front. At $(1,0)$ he read $2$, at $(0,1)$ he read $2$, and on the other side $2$ and $2$ again. The rim is level, he said, and the height is the number on the diagonal. He wrote it on a card.

Then Euclid jumped up and walked round. Between the first mark and the second he had to climb, and then to come down again. Between the second and the third he went down lower than any mark, and up again. When he had been all the way round, he went back to the place exactly half way between right and back. There he turned round three times, lay down and slept.

![Figure 1. The rim of the drum, seen from the side. At the four marks it has the height 2. The cat lies at the height 3.](figs/01-en.svg)

| Push on the rim | Answer of the plate | Height |
|---|---|---:|
| $(1,\,0)$ | $(2,\,1)$ | 2 |
| $(0.6,\,0.8)$ | $(2,\,2.2)$ | 2.96 |
| $(0,\,1)$ | $(1,\,2)$ | 2 |
| $(-0.6,\,0.8)$ | $(-0.4,\,1)$ | 1.04 |
| $(-0.8,\,0.6)$ | $(-1,\,0.4)$ | 1.04 |

![Figure 2. The height all the way round, over the angle of the push. The dots are the rows of the table.](figs/02-en.svg)

Two things in the picture want a reason. Why is the highest point at $45$ degrees, where nobody had looked? And why is it exactly $3$, and the lowest exactly $1$?

## The rim is an average

The plate has two pushes that it does not turn. It makes $(3,3)$ of $(1,1)$ and $(1,-1)$ of $(1,-1)$. So these are eigenvectors, with the eigenvalues $3$ and $1$. And they stand at a right angle. That is no accident. The plate is symmetric, which means that row $i$ and column $i$ hold the same numbers in the same order. For each symmetric plate with real numbers there are eigenvectors at right angles that serve as axes. This is the spectral theorem of Chapter 9.

So let us measure each push along these two axes. A push of length $1$ has a part $a$ along the first and a part $b$ along the second, and $a^2+b^2=1$ by Pythagoras. The plate makes the first part $3$ times as large and leaves the second as it is. The axes are at right angles, so nothing mixes in the dot product, and the height is

$$3a^2+1b^2\qquad\text{with}\quad a^2+b^2=1$$

This is an average of the two eigenvalues, in which $3$ has the weight $a^2$ and $1$ has the weight $b^2$. Take $(0.6,\,0.8)$. Its part along the first axis is the dot product with the arrow of length $1$ on this axis, $(1,1)$ divided by $\sqrt2$. This gives $a=\frac{0.6+0.8}{\sqrt2}$ and $a^2=\frac{1.96}2=0.98$. So $b^2=0.02$, and $3\cdot0.98+1\cdot0.02=2.96$, as on the tape.

![Figure 3. The drum from above. The new axes go through the highest and the lowest points, and the push (0.6, 0.8) has its parts along them.](figs/03-en.svg)

An average is never above the largest number in it and never below the least. It reaches the $3$ only if all the weight lies there, so only at the eigenvector. The height at a push is called the **Rayleigh quotient**. For a push of another length one divides $\mathbf x^{\mathsf T}A\mathbf x$ by $\mathbf x^{\mathsf T}\mathbf x$. For each symmetric plate its largest value is the largest eigenvalue, and its least value is the least one. The cat had measured an eigenvalue and gone to sleep on it.

This is useful at once. Each single push gives a number that the largest eigenvalue cannot be below. With $(0.6,\,0.8)$ one knows $2.96\le\lambda_1$ without any equation. And one can climb: take the answer of the plate as the next push. From $(1,0)$ with the height $2$ one comes to $(2,1)$, and its height is $\frac{2\cdot4+2\cdot2+2\cdot1}{5}=2.8$. The next push is $(5,4)$, with the height $\frac{122}{41}$, about $2.98$. Each step makes the part along the first axis $3$ times as large and leaves the other. For a plate with a million rows one climbs in such a way and does not write down a polynomial.

Without symmetry all this fails. The plate with the rows $0$, $1$ and $0$, $0$ has the height $xy$, which is $\frac12$ at $45$ degrees. Yet its only eigenvalue is $0$. All its eigenvectors lie on one line, so there are no axes to take an average along.

## The one in the middle

Alice asked for a plate with three dials, and the professor wrote one down:

$$B=\begin{pmatrix}2&1&0\\1&2&1\\0&1&2\end{pmatrix}$$

Its eigenvalues are $2+\sqrt2$, $2$ and $2-\sqrt2$, so about $3.41$, $2$ and $0.59$. The pushes of length $1$ now form a sphere, and each point of it has a height. The highest is $3.41$ and the lowest $0.59$, by the same average. But how does one see the $2$? It is neither the highest nor the lowest of anything.

It is, if one plays a game. Cut the sphere with a plane through the middle. This gives a circle, a rim such as Euclid had. Somebody who wishes you no good picks the lowest point on it. You may choose the plane. How high can you make his lowest point?

| Plane through the middle | Lowest height | Highest height |
|---|---:|---:|
| First and second dial only | 1 | 3 |
| First and third dial only | 2 | 2 |
| The eigenvectors of $3.41$ and $2$ | 2 | 3.41 |
| The eigenvectors of $2$ and $0.59$ | 0.59 | 2 |

The best that you can reach is $2$. In two of the rows you have it, and no plane gives more. For look at the plane in the last row. On its circle the heights are averages of $2$ and $0.59$, so nowhere above $2$. And two planes through the middle of a ball always meet, at least in a line. So your plane, whatever it is, has a point on that circle too, and there the height is at most $2$.

![Figure 4. Two planes through the middle cut a sphere in two circles. The circles always meet, here at the two dots.](figs/04-en.svg)

The other way round it is the same. If you pick the highest point and your opponent the plane, he cannot press it below $2$. So the middle eigenvalue is the largest of all lowest heights, and it is also the smallest of all highest heights. This is the **theorem of Courant and Fischer**, and it holds for each size of a symmetric plate.

With four dials, for the second eigenvalue, you again choose a plane. The eigenvectors number $2$, $3$ and $4$ span a space of dimension $3$, and there no height is above $\lambda_2$. In a space of dimension $4$ a plane and this space have a common line, because $2+3$ is more than $4$. For the $k$-th eigenvalue of $n$ one chooses a subspace of dimension $k$. It meets the space of the eigenvectors number $k$ to $n$, because $k+(n-k+1)$ is more than $n$.

![Figure 5. The heights on four circles, from the lowest to the highest. Each bar reaches the line at 2 from above or from below, and none misses it.](figs/05-en.svg)

## Oliver is right

What is this good for? The theorem does not mention the eigenvectors. It speaks of heights only, and heights are easy to compare.

Oliver had found his voice again. In tale 13.4 a grain of a thousandth fell on a stair and moved its eigenvalues by a tenth. He had said that a little dust does no harm. Now he said it again, about a symmetric plate, if the dust is symmetric too. This time he is right, and here is the reason.

Add the dust $E$ to the plate $A$. Then the heights add up: the new rim is the old rim plus the heights of $E$. The heights of $E$ are averages of its own eigenvalues. If none of these is larger in size than $e$, no point of the rim moves by more than $e$. Then no lowest point of a circle moves by more than $e$, nor does the highest of these lowest points. So no eigenvalue does. This is **Weyl's inequality**.

Try $0.1$ in both corners. The dust has the eigenvalues $0.1$ and $-0.1$, and the plate becomes $2$, $1.1$ and $1.1$, $2$. Its eigenvalues are $3.1$ and $0.9$. They moved by exactly a tenth, and a tenth was allowed. One must take the size of the dust as a plate, though. If $0.1$ falls on all four places, the dust has the eigenvalue $0.2$, and the $3$ becomes $3.2$.

## When a dial is covered

Another comparison costs nothing now. Cover the third dial of $B$: its number is always $0$, and its answer is not read. What is left is the plate $A$ of the drum, with the eigenvalues $3$ and $1$. Cover one more dial, and a plate with the single number $2$ is left.

![Figure 6. The eigenvalues with three, two and one dial. Each row stands in the gaps of the row above.](figs/06-en.svg)

The numbers of each row lie between those of the row above: $3.41\ge3\ge2\ge1\ge0.59$. The circle of the pushes with the third number $0$ is one of the circles on the sphere, the first row of the table. Its highest point cannot be above the highest of the sphere, and it is not below $2$, because no highest point of a circle is. In the same way its lowest point lies between $0.59$ and $2$. This is **Cauchy interlacing**, and it holds for each symmetric plate if one deletes a row and the column with the same number.

## The road so far

![Figure 7. From a cat to all eigenvalues of a symmetric plate.](figs/07-en.svg)

::: {.verse}
**The Measurement**

| "It's two," they read, and three times more
|     The tape said it was two.
| The cat, who did not trust the score,
|     Went round, as cats will do.
|
| He found a place that suited him
|     And turned three times around,
| Then gave his answer on the rim
|     By sleeping, safe and sound.
:::

Oliver crossed out what he had written on the card and wrote something politer. Alice looked at the place where the cat was asleep. It was the direction $(1,1)$, with both numbers positive. The lowest point was at $(1,-1)$, with a minus sign. And in the plate itself there is no minus sign at all. Is that a coincidence, or does a plate without minus signs promise something?

## The mathematical secret

> **Rayleigh quotient.** For a real symmetric $n\times n$ matrix $A$ and $\mathbf x\ne\mathbf 0$, let $R_A(\mathbf x)=\frac{\mathbf x^{\mathsf T}A\mathbf x}{\mathbf x^{\mathsf T}\mathbf x}$. It is a weighted average of the eigenvalues $\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_n$.
>
> **Courant and Fischer.** Here $S$ runs over all subspaces of the given dimension, and $\mathbf x$ over all vectors of $S$ that are not $\mathbf 0$:
> $$\lambda_k=\max_{\dim S=k}\ \min_{\mathbf x\in S}R_A(\mathbf x)=\min_{\dim S=n-k+1}\ \max_{\mathbf x\in S}R_A(\mathbf x)$$
>
> **Weyl.** If $E$ is symmetric too, then $\lvert\lambda_k(A+E)-\lambda_k(A)\rvert\le\lVert E\rVert_2$ for each $k$.
>
> **Cauchy interlacing.** Let $B$ be real, symmetric and of size $n\times n$, and let $A$ be $B$ without row $i$ and column $i$. Then
> $$\lambda_1(B)\ge\lambda_1(A)\ge\lambda_2(B)\ge\cdots\ge\lambda_{n-1}(A)\ge\lambda_n(B)$$

How to read the signs: $\lambda_k(A)$ is the $k$-th eigenvalue of $A$ from above, and equal ones are counted one by one. "Max" over $S$ and "min" over $\mathbf x$ means: for each $S$ find the least value, then take the largest of these. $\lVert E\rVert_2$ is the norm that belongs to the length. For a symmetric $E$ it is the largest size of an eigenvalue.

Over the complex numbers all this holds for Hermitian matrices, those that stay the same if one exchanges rows and columns and takes conjugates. And for any real matrix $M$ the square of the length of $M\mathbf x$ is the height $\mathbf x^{\mathsf T}M^{\mathsf T}M\mathbf x$. So the longest answer to a push of length $1$ is the root of the largest eigenvalue of $M^{\mathsf T}M$, as tale 13.1 said.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rayleigh quotient | The height of a rim in each direction | Ask a plate for a number |
| Weighted average | The cat on the highest point | Find the largest and the least eigenvalue |
| Courant and Fischer | You choose the plane, your opponent the lowest point | Reach the eigenvalues in the middle |
| Weyl | Dust that lifts each point a little | Know that symmetric eigenvalues are steady |
| Interlacing | Each row in the gaps of the row above | Learn from a piece of the plate |
| No symmetry | Height $\frac12$, eigenvalue 0 | Know where all this ends |

## Think about it

1. The plate has the rows $1$, $2$ and $2$, $1$. Which heights do $(1,0)$ and $(0.6,\,0.8)$ give? What are the highest and the lowest one?
2. A symmetric plate with three dials has the eigenvalues $5$, $2$ and $-1$. One dial is covered. Where can the two new eigenvalues lie?
3. Show that no number on the diagonal of a symmetric plate is larger than its largest eigenvalue.

::: {.answers}
**Answers.** 1. At $(1,0)$ the height is $1$. At $(0.6,\,0.8)$ the answer of the plate is $(2.2,\,2)$, and the height is $1.32+1.6=2.92$. The eigenvectors are $(1,1)$ with $3$ and $(1,-1)$ with $-1$, so the highest is $3$ and the lowest $-1$. 2. The larger lies between $2$ and $5$, the smaller between $-1$ and $2$. 3. The number in place $i$ of the diagonal is the height at the push with $1$ on dial $i$ and $0$ elsewhere, and no height is above the largest eigenvalue.
:::

## History notes

**Two pages from a hotel.** In 1992 Noam Nisan and Mario Szegedy made a conjecture about the sensitivity of Boolean functions, the building blocks of computer circuits. It stayed open for nearly thirty years. In 2018 it occurred to Hao Huang to use the interlacing theorem of Cauchy. In June 2019 he sat in a hotel in Madrid, writing a proposal for a grant, and saw that he only had to change the signs of some numbers in his matrix. His proof takes two pages.

*Source: Erica Klarreich, "Decades-Old Computer Science Conjecture Solved in Two Pages", Quanta Magazine, 25 July 2019.*

**A book with two names.** Richard Courant worked on eigenvalues at Göttingen. In 1924 he published the "Methoden der mathematischen Physik", jointly with David Hilbert. Courant was the sole author of the text. Hilbert's share were his lecture notes, and by this time he took no more than a passing interest in the book that was being written under his name. Courant began a second volume the year after, with Friedrichs as his assistant.

*Source: J. J. O'Connor and E. F. Robertson, "Richard Courant", MacTutor History of Mathematics, University of St Andrews.*
