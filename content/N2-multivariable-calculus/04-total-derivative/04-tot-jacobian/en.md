---
title: The Crooked Little Square
form: 2
quote: "A square is a square wherever you go, and anyone who says otherwise has been pulled."
by: "Label in the box of a rubber tablecloth"
---

The lady had brought the table with her. It had come up on the mule, and it was round.

Two feet from the middle to the edge, it measured, and she wished to have a cloth for it without a fold. Edmund had just the thing. From the lowest drawer he pulled a long strip of thin rubber, printed with little squares of a tenth of a foot. The strip was $2$ feet wide and $2\pi$ feet long, which is about $6.28$. He sold it by the square, each square at the same price. One laid the left edge of the strip upon the middle of the table, all of it upon this one point, and led the strip once round, until its two ends met. The rubber did the rest.

The cloth lay without a fold. The lady looked at it, counted the squares that she had paid for, and grew red. Near the edge of the table the squares were fat. Near the middle they were thin as eyelashes. And not one of them was still a square.

"They were square when I sold them," said Edmund. What happens to a little square if one pulls the cloth on which it is printed?

## Where each thread lies

Alice laid a second strip flat on the counter, to have something to compare. On the strip each place has two numbers: $r$ says how many feet it lies to the right of the left edge, and $\theta$ says how many feet it lies above the lower end. The letter $\theta$ is a Greek one, and is read "theta".

On the table the same place is found in this way. One starts in the middle and looks to the right, turns against the clock by the angle $\theta$, and goes $r$ feet outward. The angle is measured by the way that one goes on a circle of radius $1$, so a whole turn is $2\pi$, and this is the length of the strip. So the upright threads of the strip became rings, and the level threads became rays. The place on the table again has two numbers, $x$ feet to the right of the middle and $y$ feet up on the page. By the meaning of cosine and sine they are

$$x=r\cos\theta\qquad y=r\sin\theta$$

![Figure 1. The strip on the counter and the cloth on the table. Only each fifth thread is drawn, so the large squares have a side of half a foot, and at the upper end the last row is cut through. The coloured square on the left is the coloured crooked piece on the right. P, its lower left corner, is the place with r = 1.5 and θ = 0.6.](figs/01-en.svg)

Here a place goes to a place, and that is new. On the mountain $x$ and $y$ went in, and one number came out, the height. Now $r$ and $\theta$ go in, and $x$ and $y$ come out.

Two numbers are no reason for alarm. Each of them belongs to a place on the strip, as the height belongs to a place on the mountain, so each gets a board of its own.

## Four numbers at one place

Alice put a pin through the strip at the place P with $r=1.5$ and $\theta=0.6$. On the table it lies at $x=1.5\cdot\cos0.6$, which is about $1.238$, and at $y=1.5\cdot\sin0.6$, which is about $0.847$. Then she asked what a small step on the strip becomes on the table.

Let the step go to the right, so that only $r$ moves. Then $\cos\theta$ and $\sin\theta$ stand still, and they stay as factors. The slopes of $x$ and $y$ are $\cos0.6$ and $\sin0.6$, or about $0.825$ and $0.565$. Let the step go up, so that only $\theta$ moves. The derivative of the cosine is minus the sine, and that of the sine is the cosine, so the slopes are $-1.5\cdot\sin0.6$ and $1.5\cdot\cos0.6$, or about $-0.847$ and $1.238$.

These are four partial derivatives. One writes them in rows and columns, so that each has its place:

$$J=\begin{pmatrix}0.825&-0.847\\0.565&1.238\end{pmatrix}$$

**The table of all partial derivatives at one place is called the Jacobian matrix of the map at this place.** Each row belongs to one number that comes out. Each column belongs to one step that goes in.

![Figure 2. How to read the four numbers at P. Down a column one reads where a step goes. Along a row one reads how one number of the table changes.](figs/02-en.svg)

From A1, the volume on arrows and matrices, we know what a matrix does with a step that goes $h$ to the right and $k$ up: it takes $h$ times the first column and $k$ times the second, and adds them. This is the law of Oliver once more, for two numbers at the same time. But a law is true only where a board fits. So Alice took the ruler and compared, as at the stake. The gap is now the distance between the place where the thread lies and the place that the four numbers foretell.

| Step on the strip | True step on the table | Step of the four numbers | Gap | Gap divided by distance |
|---|---|---|---:|---:|
| (0.1, 0) | (0.0825, 0.0565) | (0.0825, 0.0565) | 0 | 0 |
| (0, 0.1) | (−0.0907, 0.1194) | (−0.0847, 0.1238) | 0.0075 | 0.075 |
| (0.1, 0.1) | (−0.0143, 0.1838) | (−0.0022, 0.1803) | 0.0126 | 0.089 |
| (0.01, 0.01) | (−0.00033, 0.01807) | (−0.00022, 0.01803) | 0.000125 | 0.0088 |

All these numbers are rounded, and the gaps were calculated with more digits than one sees here. The first row is exact, because a level thread stays straight. In the last two rows the step becomes a tenth as long and the gap about a hundredth, so the last column goes to $0$ on this way. We shall trust for one more tale that this holds for all ways at once. The next tale brings the reason.

## The square under the glass

Now one can say what happened to the little square with the side $0.1$ whose lower left corner is P. On the table its lower edge has become a straight piece of a ray, and its left edge a piece of a ring. This is the crooked piece, coloured in Figure 3. The two columns make a second figure, the dashed one. If one draws them as arrows at P, each a tenth as long, they are two sides of a parallelogram. On this cloth the dashed figure is a rectangle, because rings and rays cross at right angles. On another cloth it might lean.

![Figure 3. The square with side 0.1 at P. Left: on the strip, with a step to the right and a step up. Right: on the table. The coloured piece is the true one, the dashed one is made of the two columns.](figs/03-en.svg)

The crooked piece and the straight one do not agree. But if one takes a smaller square and a stronger glass, they come together, just as the slope and the board did. That is what the matrix means: **for small steps from one place, the map does nearly the same as a matrix.**

![Figure 4. Three squares at P with the sides 0.5, 0.1 and 0.02, each drawn so large that it fills its glass. The smaller the square, the less one can tell the true piece from the dashed one.](figs/04-en.svg)

::: {.verse}
**Song of the Little Square**

| I was a square, correct and small,
|     With corners clean and neat.
| Then someone took the cloth and pulled,
|     And swept me off my feet.
|
| Now I am wider at the top,
|     My edges bend and lean.
| But cut me small, and look again:
|     No bend is to be seen.
:::

## The price of a square

There was still the matter of the money. How much table does one square cover?

A1 gave us a number for this. The determinant of a matrix says by which factor areas grow. For a matrix with two rows one multiplies along the diagonal, and then one takes away the product of the other two numbers. For the cloth at $(r,\theta)$ this is

$$\cos\theta\cdot r\cos\theta-(-r\sin\theta)\cdot\sin\theta=r\,(\cos^2\theta+\sin^2\theta)=r$$

So near P areas grow by the factor $1.5$. One can see why it must be $r$. A step to the right keeps its length. But an upright thread, which is $2\pi$ feet long, has to lie along a whole ring, and the ring at the distance $r$ has the length $2\pi r$. At $1$ foot it need not stretch. At the edge it must become twice as long, and at half a foot it shrinks to half.

Alice compared this with the true areas. The crooked piece reaches from $1.5$ to $1.6$. The whole ring there is a large disc without a small one, so its area is $\pi\cdot1.6^2-\pi\cdot1.5^2$. The piece takes the angle $0.1$ of the whole turn $2\pi$. So its area is

$$\frac{0.1}{2\pi}\cdot(\pi\cdot1.6^2-\pi\cdot1.5^2)=\frac12\cdot0.1\cdot(1.6^2-1.5^2)=0.0155$$

On the strip it was $0.01$.

| Square from r to r + 0.1 | Area on the strip | Area on the table | True factor | Determinant at r |
|---|---:|---:|---:|---:|
| from 0 | 0.01 | 0.0005 | 0.05 | 0 |
| from 0.5 | 0.01 | 0.0055 | 0.55 | 0.5 |
| from 1 | 0.01 | 0.0105 | 1.05 | 1 |
| from 1.5 | 0.01 | 0.0155 | 1.55 | 1.5 |
| from 1.9 | 0.01 | 0.0195 | 1.95 | 1.9 |

The true factor is always a little larger, because the square does not stay at $r$ but reaches a little outward. For a square with the side $0.01$ at P the factor is $1.505$. The determinant is the number to which these factors go when the square gets small.

At the left edge the determinant is $0$. There a step up moves nothing, since the whole edge lies on one point. Whoever stands on the middle of the table cannot say on which place of the edge he stands.

![Figure 5. Four squares of the same price, with the side 0.5, and their pieces on the table in the same scale. On the table the inner one covers a quarter of its printed area, and the outer one seven quarters of it.](figs/05-en.svg)

The lady got no money back. Alice had added up everything: the strip has $2\cdot2\pi=4\pi$ square feet, and the round table has $\pi\cdot2^2$, which is $4\pi$ too. What the squares of the edge had gained, those of the middle had lost.

## Matrices of other shapes

Edmund filled in some more of the new certificates.

| What goes in | What comes out | The place | The matrix there |
|---|---|---|---|
| a place on the mountain of 4.1 | its height | the hut | one row, $(300\;\;300)$ |
| the time $t$ of a mule | its place $(t,t^2)$ | $t=1$ | one column, $\begin{pmatrix}1\\2\end{pmatrix}$ |
| the sides $x,y,z$ of a parcel | its volume $xyz$ and its postal number $x^2+z$ | $(1,2,3)$ | $\begin{pmatrix}6&3&2\\2&0&1\end{pmatrix}$ |

The column of the mule is its velocity, as in Chapter 3. The first column of the parcel belongs to the side $x$. If $x$ grows from $1$ to $1.01$, the volume goes from $6$ to $6.06$, and the postal number from $4$ to $4.0201$: the growth is $6$ and about $2$ times the $0.01$.

For some maps the certificate needs no place. If $x$ and $y$ are only multiplied by fixed numbers and added, as in $(x,y)\mapsto(x+2y+5,\ 4x-1)$, then the derivatives are the same everywhere, here $(1\;\;2)$ and $(4\;\;0)$. For such a map the matrix is exact, for large steps too. The shift by $5$ and $-1$ leaves no trace in it.

Then Edmund reached for the plaster model of 4.2, and Alice held his sleeve. At its middle both slopes are $0$, so he could write down the matrix $(0\;\;0)$. But the model has a jump there, and no board fits. A Jacobian matrix is the derivative only if the gap passes the test.

## The road so far

![Figure 6. Partial derivatives fill the matrix. Only the test of the gap makes it the derivative.](figs/06-en.svg)

Edmund printed the new forms: one line for the place, and below it a pair of large empty brackets. Then he thought of the work. Four slopes were quickly found. But to test the gap on all ways, at each place of each cloth and each hill! He had one afternoon. When can one save oneself this test?

## The mathematical secret

> Let $\mathbf f$ take each place $\mathbf x=(x_1,\dots,x_n)$ near $\mathbf a$ to $m$ numbers $f_1,\dots,f_m$. If all partial derivatives exist at $\mathbf a$, the **Jacobian matrix** is
>
> $$J_{\mathbf f}(\mathbf a)=\begin{pmatrix}\frac{\partial f_1}{\partial x_1}&\cdots&\frac{\partial f_1}{\partial x_n}\\\vdots&&\vdots\\\frac{\partial f_m}{\partial x_1}&\cdots&\frac{\partial f_m}{\partial x_n}\end{pmatrix}$$
>
> with all derivatives taken at $\mathbf a$: one row for each number that comes out, one column for each variable that goes in.
>
> **If $\mathbf f$ is differentiable at $\mathbf a$, this matrix is its total derivative:** $D\mathbf f(\mathbf a)\mathbf h=J_{\mathbf f}(\mathbf a)\,\mathbf h$ for each step $\mathbf h$.
>
> For $m=n$ its determinant is the **Jacobian determinant**. For the rings and rays
>
> $$J(r,\theta)=\begin{pmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{pmatrix},\qquad\det J(r,\theta)=r$$

How to read the signs: $n$ is the number of variables that go in, and $m$ is the number of results. $\mathbf f$ is differentiable if the length of the gap, divided by the length of the step, goes to $0$ on all ways at once. That is the same as one fitting board for each $f_i$. Areas and volumes near $\mathbf a$ grow by about the size of the determinant without its sign. A minus sign would say that the cloth lies with its back side up. Some people use the word "Jacobian" for the matrix and some for the determinant, so one should ask.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Jacobian matrix | The form with the large brackets | Put all slopes at one place in order |
| A column | One small step on the strip, seen on the table | See where a step goes |
| A row | The board of one number that comes out | See what one number depends on |
| Jacobian determinant | Fat squares at the edge, thin ones in the middle | Know how areas change near a place |
| A matrix without a board | The plaster model with $(0\;\;0)$ | Test before you trust |

## Think about it

1. Find the Jacobian matrix of $(x,y)\mapsto(x+y,\ xy,\ e^x)$ at the place $(0,1)$. How many rows does it have?
2. A square with the side $0.15$ has its lower left corner at $r=1$, $\theta=0.6$. How large is its piece on the table, and what does the determinant foretell?
3. On the strip one goes up by $0.01$. How long is the step on the table, about, at $r=0.5$ and at $r=2$?

::: {.answers}
**Answers.** 1. Three rows, because three numbers come out: $(1\;\;1)$, $(y\;\;x)=(1\;\;0)$ and $(e^x\;\;0)=(1\;\;0)$. 2. The piece is $\frac12\cdot0.15\cdot(1.15^2-1)=0.0241875$. The determinant is $1$, so one expects $0.15^2=0.0225$. 3. The second column has the length $r$. So the step is about $0.005$ at $r=0.5$ and about $0.02$ at $r=2$.
:::

## History notes

**For greater brevity.** In 1841 Carl Gustav Jacob Jacobi published a long paper in Latin on the determinant that one can make of all the partial derivatives of several functions. Twelve years later James Joseph Sylvester needed the same thing. In the Philosophical Transactions of 1853 he wrote of "the differential determinant, so called by Jacobi, but which for greater brevity I call the Jacobian". His own paper was 142 pages long, so he had reasons to save words. The short name has stayed.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (J)", MacTutor, University of St Andrews.*
