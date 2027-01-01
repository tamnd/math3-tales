---
title: Two Bells Are Easier Than One
form: 2
quote: "Evening. Measured the doorstep. Either it has grown by a millimetre, or I am tired."
by: "The measurer of the ice, in the book for the evenings"
---

For eleven years the measurer had measured her doorstep every evening, to stay in practice. In this time the doorstep had not changed its length. The numbers in the book had. On most evenings they were a little too large or too small, on some evenings more, and hardly ever by as much as two millimetres. She had drawn a dot for each evening over the mistake of that evening, and the dots had made a hill with the shape of a bell.

The edge of the hill was so smooth that she had written a formula beside it. Over the mistake $x$, in millimetres, it has the height $e^{-x^2}$. (That mistakes like to pile up in this shape is an experience, and the theory of chance explains it. Here we believe her.)

![Figure 1. The hill of the evenings and the bell that goes round it. Here each dot stands for fifty evenings. The coloured ones lie within one millimetre.](figs/01-en.svg)

On the last day of the visit she asked a plain question. In how many of her $4000$ evenings had she been right within one millimetre? Oliver opened the book and began to count. Alice said that there was no need to count. The dots fill the bell evenly. So the share of the dots that lie between $-1$ and $1$ is the same as the share of the area that lies there. One needs two areas. But how large is the whole area?

## The basket

An area under a curve is found with a function that has this curve as its slope. Alice tried $-\frac{e^{-x^2}}{2x}$. Its slope is

$$e^{-x^2}+\frac{e^{-x^2}}{2x^2}$$

The first part was right and the second was too much. She tried to repair it, and the repair needed a repair. By three o'clock the paper basket was full, and Euclid sat on it like a lid.

It was not her fault. For this bell there is no such function that can be written with powers, roots, $e$, logarithms and the functions of angles. This has been proved, and we take it on trust. (Functions that one can write in this way are called elementary.) What made her angry was that only a trifle was missing. For $x\,e^{-x^2}$, with one small $x$ in front, the function is known at once. It is $-\frac12e^{-x^2}$.

![Figure 2. The bell, and the bell times x. For the second curve the area up to each x is known, for the first one no such formula exists.](figs/02-en.svg)

Without a formula one can still add strips. Alice took strips with the width $1$ and read the height in the middle of each:

| Middle of the strip | 0 | 1 and −1 | 2 and −2 | 3 and −3 |
|---|---:|---:|---:|---:|
| Height | 1 | 0.3679 | 0.0183 | 0.0001 |
| Together | 1 | 0.7358 | 0.0366 | 0.0002 |

That makes $1.7726$. Much thinner strips give $1.7725$. The bell reaches to both sides without an end, but its feet are so flat that they weigh next to nothing. So the area is about $1.7725$. But which number is this? Alice looked at it for a long time. Then she multiplied it by itself.

$$1.7725^2\approx3.1418$$

She knew a number that begins like that. But what has a doorstep to do with circles?

## Company for the bell

"It looks lonely," said Oliver, who had reached the fourth year and did not look up. "Give it a second one."

He meant it kindly, and it was the solution. Let one bell stand over the numbers $x$ and another one over the numbers $y$, and multiply their heights. Powers of the same number are multiplied by adding the exponents:

$$e^{-x^2}\cdot e^{-y^2}=e^{-(x^2+y^2)}$$

And $x^2+y^2$ is $r^2$, the squared distance from the middle. Two bells at a right angle make one heap of snow, and the heap is round. It is the heap beside the door, which seemed to have no edge. We have met it before, on the endless floor of Chapter 10.

How much snow is in it? One can calculate this in two ways. The first way is slices. Cut the heap along a line on which $y$ stays the same. On this line $e^{-y^2}$ is a fixed number, so the slice is again a bell, only lower:

| Cut at $y$ | 0 | 0.5 | 1 | 1.5 | 2 |
|---|---:|---:|---:|---:|---:|
| Height against the first bell | 1 | 0.78 | 0.37 | 0.11 | 0.02 |
| Area of the slice | 1.77 | 1.38 | 0.65 | 0.19 | 0.03 |

![Figure 3. The heap in slices, and its floor from above with the lines of the cuts. Each slice is the first bell, made lower.](figs/03-en.svg)

Call the unknown area $J$. The slice at $y$ has the area $J\cdot e^{-y^2}$. Adding all slices means adding the heights $e^{-y^2}$ along $y$, and this gives $J$ once more. So the heap holds $J\cdot J$.

## The letter that was missing

The second way is rings. On a ring with the radius $r$ the snow has everywhere the height $e^{-r^2}$, and a ring carries the factor $r$, as on the afternoon of the cake. So the snow over the disc with the radius $R$ is

$$2\pi\int_0^Re^{-r^2}\,r\,dr$$

There it stands, the small letter in front that the single bell did not have. It comes from the area of the rings. Now the function is known, $-\frac12e^{-r^2}$, and the sum is

$$2\pi\cdot\frac12\left(1-e^{-R^2}\right)=\pi\left(1-e^{-R^2}\right)$$

For $R=1$ this is $63.2$ per cent of $\pi$, for $R=2$ it is $98.2$, and for $R=3$ already $99.99$. For larger and larger discs it goes to $\pi$.

![Figure 4. The heap in rings. The percentages count from the middle: so much of the snow lies on the disc with the radius 1, 2 and 3.](figs/04-en.svg)

One gap is left. The slices, cut off at $a$ and $-a$, fill a square, and the rings fill a disc. But nowhere is the height below $0$, so more floor never means less snow. The disc with the radius $a$ lies in the square, and the square lies in the disc with the radius $a\sqrt2$. The snow over the square is therefore between

$$\pi\left(1-e^{-a^2}\right)\quad\text{and}\quad\pi\left(1-e^{-2a^2}\right)$$

Both go to $\pi$, so the snow over the square goes to $\pi$ as well.

![Figure 5. A square between two discs.](figs/05-en.svg)

So $J\cdot J=\pi$, and as an area is not negative, the whole bell has the area

$$J=\sqrt\pi\approx1.7725$$

::: {.verse}
**The Bell That Was Alone**

| A bell stood on the page alone,
| And Alice worked from ten to four.
| It kept its size a thing unknown,
| She crossed it out and tried once more.
|
| "It looks so lonely," Oliver said,
| And put a second by its side.
| They made one heap of snow instead,
| As round as any cake, and wide.
|
| They cut the heap up, ring by ring,
| The missing letter came for free,
| And two together told the thing
| That one kept under lock and key.
:::

The answer for the measurer was now short. For the piece from $-1$ to $1$ there is no such trick, and thin strips give $1.494$. Divided by $1.7725$ this is $0.843$, so about $3370$ of the $4000$ evenings. At this moment Oliver shut the book and announced $3381$. He had counted for six hours, and he looked at Alice's two lines as a tired walker looks at somebody who has come by train.

If one divides the bell by $\sqrt\pi$, its whole area is $1$, and each piece of area is directly a share. This is how the bell appears in the theory of chance. There such a bell is called a **normal distribution**.

## A heap that leans

With a third bell, or with $n$ of them, nothing new happens. The product has the height $e^{-(x_1^2+\dots+x_n^2)}$, and the slices give $J$ once for each letter, so the sum is $\sqrt\pi$ multiplied $n$ times with itself. But in practice two mistakes are rarely strangers to each other. The measurer also measured the width of the doorstep. If her tape slipped and the length became too large, the width often became too small. The dots of two such mistakes $x$ and $y$ make a heap that is long in one direction, for example with the height

$$e^{-(x^2+xy+y^2)}$$

Here the rings do not fit. But on the first day a leaning field became a straight one by new numbers, and this heap can be treated in the same way. Complete the square:

$$x^2+xy+y^2=\left(x+\tfrac12y\right)^2+\tfrac34y^2$$

Take $u=x+\frac12y$ and $v=\frac{\sqrt3}2y$. On the paper with $u$ and $v$ the heap is the round one and holds $\pi$. The table with the rows $(1,\frac12)$ and $(0,\frac{\sqrt3}2)$ has the determinant $\frac{\sqrt3}2$, so a piece of ground is *smaller* on paper, by this factor. On the way back to the ground one divides:

$$\frac{\pi}{\sqrt3/2}=\frac{2\pi}{\sqrt3}\approx3.63$$

![Figure 6. The leaning heap from above and its picture on the paper. Ovals become circles, and the ground is larger than the paper.](figs/06-en.svg)

One can read this number without completing the square. Write the expression as a table with the rows $(1,\frac12)$ and $(\frac12,1)$: the squares on the diagonal, and the one $xy$ shared between the two other places. Its determinant is $1\cdot1-\frac12\cdot\frac12=\frac34$, and this is $\left(\frac{\sqrt3}2\right)^2$. So one divides $\pi$ by the root of this determinant.

This works for each such expression that is above $0$ everywhere except in the middle. Our example shows why. The number before $x^2$ is the value at $(1,0)$, so it is above $0$, and one can complete the square. This first square, here $\left(x+\frac12y\right)^2$, is $0$ on the line $x=-\frac12y$, and there only the rest $\frac34y^2$ is left. As the expression is above $0$ there, the rest must be above $0$ too, and it has one letter less. With more letters one goes on in the same way, until all are squares.

The condition is needed. Oliver changed one number and wrote $x^2+3xy+y^2$. Walk along the line $y=-x$: there the expression is $x^2-3x^2+x^2=-x^2$. At $x=1$ the heap is $e^1\approx2.7$ high, at $x=2$ it is $e^4\approx54.6$, and at $x=3$ it is over eight thousand. That is no heap. Along $y=x$ the expression is $5x^2$ and the height sinks to $0$, but along $y=-x$ it grows without end, and the sum grows without end too.

![Figure 7. The two heights along the line y = −x. One sinks to 0, the other one climbs out of the picture.](figs/07-en.svg)

## The road so far

![Figure 8. How a second bell gave up the secret of the first.](figs/08-en.svg)

In the evening the basket was emptied into the stove, and the room became pleasantly warm with wrong attempts. The bags stood at the door. Tomorrow the path goes down into the valley, where nobody lets ice by the square metre. The measurer wrote the last number into her book and then looked at her two guests. Nets, rings, globes, crates, bells: how much of it can one still do with a kitchen table, a few coins and no glacier?

## The mathematical secret

> **The Gaussian integral.** The bell has the whole area
>
> $$\int_{-\infty}^{\infty}e^{-x^2}\,dx=\sqrt\pi$$
>
> In $n$ directions, with the whole of $\mathbb{R}^n$ as the floor, the integral of $e^{-(x_1^2+\dots+x_n^2)}$ is $\pi^{n/2}$.
>
> **Leaning bells.** Let $A$ be a symmetric matrix with $n$ rows and $n$ columns. Let $q(\mathbf{x})=\mathbf{x}\cdot A\mathbf{x}$ be larger than $0$ for each $\mathbf{x}\ne\mathbf{0}$. Then $A$ is called positive definite, and
>
> $$\int_{\mathbb{R}^n}e^{-q(\mathbf{x})}\,d\mathbf{x}=\frac{\pi^{n/2}}{\sqrt{\det A}}$$
>
> If $q(\mathbf{x})\le0$ for some $\mathbf{x}\ne\mathbf{0}$, the integral is infinite.

How to read the signs: the integral is named after Gauss, who is in the history notes. The sign $\infty$ says that the sum goes over the whole line, as the limit of longer and longer pieces. Such an integral is called improper. $\mathbb{R}^n$ is the set of all lists of $n$ real numbers, and $\mathbf{x}$ is such a list. In $q=x^2+xy+y^2$ the matrix $A$ has the rows $(1,\frac12)$ and $(\frac12,1)$, as in the tale.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Invite a second bell | Oliver, who does not look up | A product of two sums becomes a sum over the plane |
| The same heap in two ways | Slices and rings | $J\cdot J=\pi$ |
| The missing letter | The full paper basket | The factor $r$ makes the sum easy |
| A square between two discs | Figure 5 | Discs and squares give the same number |
| Completing the square | Ovals that become circles | To calculate a leaning heap |
| First test the exponent | The line $y=-x$ | Some expressions give no heap |

## Think about it

1. How much snow is under the heap with the height $e^{-(2x^2+3y^2)}$?
2. Another person measures less well, and her bell is $e^{-x^2/4}$. How large is its area? Use the first bell and a stretch.
3. What is the sum over the whole plane for the height $e^{-(x+y)^2}$? Look at the line $y=-x$ before you calculate.

::: {.answers}
**Answers.** 1. The matrix has $2$ and $3$ on the diagonal and $0$ elsewhere, so its determinant is $6$, and the snow is $\frac{\pi}{\sqrt6}\approx1.28$. One can also see it as the product of two bells with the areas $\sqrt{\frac\pi2}$ and $\sqrt{\frac\pi3}$. 2. With $x=2u$ the height is $e^{-u^2}$, and each piece of the line $x$ is twice as long as its piece of the line $u$. So the area is $2\sqrt\pi\approx3.54$. 3. On the line $y=-x$ the height is $1$ everywhere, and this ridge of equal height goes on without an end. The sum is infinite. The matrix has the determinant $1\cdot1-1\cdot1=0$, and the formula would divide by $0$.
:::

## History notes

**Which shape do mistakes have?** Today the answer is known, and one hardly sees how difficult the question was. In the 1770s Laplace proposed curves for the errors of measurements, and one of them had a sharp corner in the middle. Gauss looked for the lost asteroid Ceres with the method of least squares, in a work that he began in 1801. In 1809 this led him to the curve $\frac a{\sqrt\pi}e^{-a^2x^2}$. The number in front makes the whole area equal to $1$, because the area under $e^{-a^2x^2}$ is $\frac{\sqrt\pi}a$.

*Source: K. Conrad, "The Gaussian integral", University of Connecticut.*

**The proof with the second bell.** The area under the bell was first found by Laplace in 1774, and he did it in another way, from a formula of Euler. The proof with rings is the one that most people know today, and it is due to Poisson. It looks like a method that should help with many other areas. But in an article of 2010, which Conrad names, it is argued that it helps for no essentially different curve. It needs a curve for which the product of two copies depends only on the distance from the middle, and this leads back to bells, higher or lower, wider or narrower.

*Source: K. Conrad, "The Gaussian integral", University of Connecticut.*
