---
title: A Cupboard in a Cupboard
form: 2
quote: "The spare key is in the small cupboard. The small cupboard is in the large cupboard, which is locked."
by: "notice on a large cupboard"
---

The new cupboards had come, two for each machine. Oliver had already marked the places on the wall with chalk, side by side. One cupboard for the first rod, one for the second, and whatever a machine does with the rod in a cupboard, the answer goes back into the same cupboard. That is how one stores a machine that has been taken apart.

But the carrier had put the small cupboard into the large one, to save room on his cart, and driven away. Oliver found this untidy. Dunmirra found nothing about it at all. She was looking for the key.

"First the machine," she said. "Then we shall see which way they have to stand."

On the bench lay a machine with this plate:

$$\begin{bmatrix}3&1\\-1&1\end{bmatrix}$$

Can its two rods be stored side by side? And if not, does it help that one cupboard fits into the other?

## Only one line

Two cupboards side by side would be two lines that the machine keeps, each stretched by its own number. These numbers are the eigenvalues, the roots of the characteristic polynomial (A1, Chapter 8). Here it is

$$(x-3)(x-1)+1=x^2-4x+4=(x-2)^2$$

So 2 is the only number in question. Which marks are doubled? For $(x,y)$ the first row wants $3x+y=2x$, so $y=-x$, and the second row wants the same. That is one line, the one along $\mathbf v_1=(1,-1)$, and there is no other.

There is also a quick way to see that side by side is impossible. If both rods were doubled, every mark would be doubled, since every mark is made of the two rods. But $(1,0)$ goes to $(3,-1)$, and that is not $(2,0)$.

So Oliver's chalk marks are useless. We have one good rod $\mathbf v_1$, and for the second there is no cupboard of its own. Let us take the nearest one, $\mathbf v_2=(1,0)$, and measure its answer with the two rods:

$$(3,-1)=1\cdot\mathbf v_1+2\cdot\mathbf v_2$$

It is doubled as well, but it brings along something from the first cupboard. The plate for these rods is

$$\begin{bmatrix}2&1\\0&2\end{bmatrix}$$

![Figure 1. The rod v1 is doubled on its line. The rod v2 goes to twice itself and one v1 more, so it leaves its line.](figs/01-en.svg)

Now look again at what the carrier has done. The small cupboard holds $\mathbf v_1$. The large one holds $\mathbf v_2$ *and* the small one. What does $\mathbf v_2$ bring along? Something from the small cupboard. And where is that? In the large one. So the answer to everything in the large cupboard goes back into the large cupboard, and the answer to everything in the small one goes back into the small one. The carrier had solved it without a sum.

![Figure 2. On the left Oliver's plan, where each rod needs a line of its own. On the right the way in which the carrier left them: V1 stands inside V2.](figs/02-en.svg)

::: {.verse}
**The Key**

| The key is in the smallest one,
|     Which stands inside the middle,
| Which stands inside the biggest one.
|     The biggest is the riddle.
|
| It has a lock, as cupboards do,
|     And we have pulled and prayed.
| The key is there. We know it is.
|     We saw how it was laid.
|
| So if you ever pack a thing
|     With other things around,
| Put in the key the last of all,
|     Where it can still be found.
:::

## Three cupboards

The second delivery was for a machine with three rods, and this time there were three cupboards, one inside the other.

$$\begin{bmatrix}1&1&0\\-1&3&0\\1&-1&2\end{bmatrix}$$

How does one find out what goes into which? One begins with the smallest. It needs a rod whose line the machine keeps. The third column says that $(0,0,1)$ goes to $(0,0,2)$, so this rod is $\mathbf v_1$.

Now we close the smallest cupboard and do not look into it any more. We have learned how to do that: two marks that differ only by a multiple of $\mathbf v_1$ count as one, they lie on the same slat. So the third number does not interest us now, and what remains is a smaller machine with the first two numbers:

$$\begin{bmatrix}1&1\\-1&3\end{bmatrix}$$

This one keeps a line too: $(1,1)$ goes to $(2,2)$. As a rod for the middle cupboard we take any mark on this slat, for example $\mathbf v_2=(1,1,0)$. On the last rod there is no condition except that it must point out of the middle cupboard. We take $\mathbf v_3=(1,0,0)$. Then we ask the large machine:

| Rod | Goes to | Measured with the rods | It needs |
|---|---|---|---|
| $\mathbf v_1=(0,0,1)$ | $(0,0,2)$ | $2\mathbf v_1$ | the smallest cupboard |
| $\mathbf v_2=(1,1,0)$ | $(2,2,0)$ | $2\mathbf v_2$ | the middle one |
| $\mathbf v_3=(1,0,0)$ | $(1,-1,1)$ | $\mathbf v_1-\mathbf v_2+2\mathbf v_3$ | the largest one |

The answer to $\mathbf v_2$ might have contained some $\mathbf v_1$ as well, and this would have been allowed. Nobody asked for the reverse. The plate for the three rods is

$$\begin{bmatrix}2&0&1\\0&2&-1\\0&0&2\end{bmatrix}$$

![Figure 3. One rod after the other. Each step finds a line, closes it, and goes on with the machine that is left.](figs/03-en.svg)

All numbers below the main diagonal are zeros. Such a plate is called *upper triangular*. The zeros say in numbers what the cupboards say in wood: the answer to rod number $j$ needs only the rods $1$ to $j$.

People have a name for such a chain of cupboards. They call it a **flag**: a point, a line through the point, a plane through the line, and so on until the whole space is reached. If one draws it, one sees why. There is the foot, the pole, and the cloth on the pole.

![Figure 4. The flag for the three rods: the point 0, the line of v1, the plane of v1 and v2, and the space around it.](figs/04-en.svg)

## What stands on the diagonal

A triangular plate is pleasant to read. With the block rule of the last tale the characteristic polynomial falls into one factor for each cupboard, $x-t$ for each number $t$ on the diagonal. Here all three are $x-2$. So on the diagonal stand the eigenvalues, each one as often as it is a root. The numbers above the diagonal depend on the choice of the rods. Had we taken $(2,0)$ as the second rod of the first machine, its answer would have been $(6,-2)$, that is $2\mathbf v_1$ and twice the rod itself, and the corner would have held a 2 instead of the 1. The diagonal would have been the same.

## The machine that keeps no line

The work was going well. Each time one finds a line, closes it, and goes on with a smaller machine. What could go wrong? Only one thing: at some step there might be no line.

Alice remembered such a machine. It was the quarter turn, with $(x,y)\mapsto(-y,x)$. Oliver tried it on the floor and walked where the arrow of his rod pointed. After four beats he had been in all four directions and stood where he had begun. None of his lines had stayed.

![Figure 5. The quarter turn. Each rod is tilted by a right angle, so no line of the plane stays where it is.](figs/05-en.svg)

Its polynomial is $x^2+1$, and no real number has the square $-1$. But the complex number $i$ has it. If the dials may show complex numbers, the machine keeps a line after all:

$$(1,-i)\ \mapsto\ (i,1)=i\cdot(1,-i)$$

Which numbers are allowed is a question of the field, as in Chapter 1. So the same plate may have cupboards with one field and none with another:

| Plate, row by row | Polynomial | Field | Triangular plate? |
|---|---|---|---|
| $3\ 1$, then $-1\ 1$ | $(x-2)^2$ | fractions | yes, with 2 and 2 |
| $0\ 2$, then $1\ 0$ | $x^2-2$ | fractions | no, no fraction has the square 2 |
| the same | $(x-\sqrt2)(x+\sqrt2)$ | real numbers | yes, with $\sqrt2$ and $-\sqrt2$ |
| $0\ {-1}$, then $1\ 0$ | $x^2+1$ | real numbers | no |
| the same | $(x-i)(x+i)$ | complex numbers | yes, with $i$ and $-i$ |

When does it go well to the end? Each closed line takes one factor $x-\lambda$ out of the polynomial. So if the polynomial is a product of such factors, the machine that is left always has one of them, and with it a line.

With complex numbers it never goes wrong. Every polynomial of degree at least 1 has a root there. This is the fundamental theorem of algebra. We take it on trust here, and the handbook gives the reason in S23, Chapter 11. A root is an eigenvalue, an eigenvalue has a line, and the machine that is left has a polynomial again.

## A cupboard for two

"But there are no complex numbers on our dials," said Oliver. "Why not build a cupboard for two rods at once?"

That was exactly right. For the crate machine of 4.3 the floor was such a cupboard: a plane that the machine keeps, though it keeps no line in it. With real numbers one never needs a larger one. To see why, take a complex root $a+bi$ with its vector and split the vector into its real part $\mathbf x$ and its imaginary part $\mathbf y$. The machine is real, so it treats the two parts separately. If one separates $T(\mathbf x+i\mathbf y)=(a+bi)(\mathbf x+i\mathbf y)$ in the same way, one gets

$$T\mathbf x=a\mathbf x-b\mathbf y,\qquad T\mathbf y=b\mathbf x+a\mathbf y$$

Both answers are made of $\mathbf x$ and $\mathbf y$ only. So the two together have a room. For the crates the root is $1+i$ and the vector is $(1,-i,0)$. Its parts are $(1,0,0)$ and $(0,-1,0)$, and they span the floor. We had crawled over it with chalk, and here it comes out of a root.

So every real machine can be stored in nested cupboards, if each step may bring one rod or two.

## The road so far

![Figure 6. How a machine gets its cupboards.](figs/06-en.svg)

The key was found in the evening, in the pocket of the carrier, who had come back for his gloves. The cupboards stayed one inside the other. Dunmirra had already turned to the next piece of paper, an order for a second machine to stand beside the first, on the same floor and for the same rods. Does it need its own cupboards? Or can two machines share one set?

## The mathematical secret

> Let $T$ be an operator on a space $V$ over $F$ with $1\le\dim V=n<\infty$.
>
> A **flag** is a chain $\{\mathbf 0\}=V_0\subset V_1\subset\cdots\subset V_n=V$ with $\dim V_j=j$. Every basis $\mathbf v_1,\dots,\mathbf v_n$ gives one, with $V_j$ the span of the first $j$ vectors.
>
> The matrix of $T$ in this basis is upper triangular if and only if every $V_j$ is invariant.
>
> **Triangularization.** There is such a basis if and only if the characteristic polynomial of $T$ is a product of factors $x-\lambda$ with all $\lambda$ in $F$. Over $\mathbb C$ there always is one. On the diagonal stand the eigenvalues, each as often as it is a root of the polynomial.
>
> **Real operators.** If $F=\mathbb R$, then $T$ has an invariant subspace of dimension 1 or 2.

The sign $\subset$ says that each space lies in the next. $V_j$ is cupboard number $j$ with all smaller ones in it. The letter $F$ stands for the field, the numbers that may appear on the dials.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Flag | Cupboards one inside the other | To store a machine that has too few lines |
| Upper triangular | A rod asks only the rods before it | To read a flag from the plate |
| One rod after the other | Find a line, close it, go on | To build a triangular plate |
| Diagonal | One eigenvalue for each cupboard | To read all eigenvalues at once |
| Field | The quarter turn needs $i$ | To know whether there is a line at each step |
| Dimension 1 or 2 | A cupboard for two rods | The substitute for real numbers |

## Think about it

1. A plate has the rows $4\ {-1}$ and $1\ 2$. Find the only line that this machine keeps, and a triangular plate.
2. The polished machine of 4.4, with the rows $2\ 1$ and $1\ 2$, has the lines along $(1,1)$ and $(1,-1)$. Begin with $(1,-1)$ and take $(0,1)$ as the second rod. What stands on the diagonal? What changes if one begins with $(1,1)$?
3. A triangular plate has the rows $5\ 7\ 9$, then $0\ {-1}\ 4$, then $0\ 0\ 5$. Find the eigenvalues, the determinant and the trace without a long calculation.

::: {.answers}
**Answers.** 1. The polynomial is $(x-4)(x-2)+1=(x-3)^2$. The line is along $(1,1)$, which goes to $(3,3)$. With $(1,0)$, which goes to $(4,1)=(1,1)+3\cdot(1,0)$, the plate has the rows $3\ 1$ and $0\ 3$. 2. $(1,-1)$ stays, and $(0,1)$ goes to $(1,2)=(1,-1)+3\cdot(0,1)$. On the diagonal stands 1, then 3. If one begins with $(1,1)$, it is 3, then 1. The order may be chosen. 3. The eigenvalues are 5, with multiplicity 2, and $-1$. The determinant is $5\cdot(-1)\cdot5=-25$, and the trace is $5-1+5=9$.
:::

## History notes

**Opera glasses.** Triangular form with a basis at right angles is named after Issai Schur, whose paper on the roots of linear substitutions appeared in the Mathematische Annalen in 1909. Later he taught in Berlin. About 400 students came to one of his lectures, and one who had to sit at the back used opera glasses to see the board. In 1935 he was dismissed, after the National Socialists had come to power.

*Source: J. J. O'Connor and E. F. Robertson, "Issai Schur", MacTutor, University of St Andrews.*

**A village under the lake.** Vera Kublanovskaya was born in Krokino, a fishing village on Lake Beloye in Russia. Her parents lived by fishing and farming. In the years 1960 to 1962 she published three papers about a method that brings a matrix nearer to triangular form in many small steps. John Francis in England worked on it in the same years. Under the name QR algorithm it became the most popular method for finding all eigenvalues of a full matrix. The village no longer exists: the level of the lake was raised.

*Source: J. J. O'Connor and E. F. Robertson, "Vera Nikolaevna Kublanovskaya", MacTutor, University of St Andrews.*
