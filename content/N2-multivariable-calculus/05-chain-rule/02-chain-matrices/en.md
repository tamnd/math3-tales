---
title: Row Times Column on a Cable
form: 2
quote: "I moved one handle a little. Since then I have been apologising to everything else in the room."
by: "Visitors' book of the engine house"
---

The bell in the engine house rings at ten, but it has never looked at a clock.

It hung above the first dial of a machine, the dial for the pull in the rope, and it rang as long as this dial showed 10 or more. Now the dial showed exactly 10. Beside it stood a second dial, for the speed of the rope, and this one showed 7 and had to stay at 7, because two cabins were on their way. In front there were two handles, and behind the handles two toothed wheels. The keeper of the cable put some wool into her ears. Oliver pulled his second jumper over the bell, and it went on ringing, only woollier. Alice put her hand on a handle and took it away again, since each handle turned both wheels, and each wheel moved both dials.

How must one turn the two handles so that the first dial goes down and the second does not move?

![Figure 1. Two handles, two wheels, two dials, and a bell that rings at 10. The jumper does not help.](figs/01-en.svg)

## Eight ways through one machine

Each handle has a scale. The first one stands at $x=1$, the second one at $y=2$. Behind them wheel 1 shows $u=x+y^2$, here $1+4=5$. Wheel 2 shows $v=xy$, here $1\cdot2=2$. The first dial shows $p=uv$, here $5\cdot2=10$, and the second one shows $q=u+v$, here $5+2=7$.

There are two handles, two wheels and two dials. From one handle to one dial there are two ways, one through each wheel, so the whole machine has $2\cdot2\cdot2=8$ ways. Each piece of a way has a slope, and we take all of them here, with the handles at 1 and 2.

If $x$ grows by a small piece, $u$ grows by the same piece and $v$ by $y=2$ times as much. If $y$ grows by a small piece, $u$ grows by $2y=4$ times as much, and $v$ grows by $x=1$ times as much, which is the same piece again. Behind the wheels it is the same game. The slopes of $p=uv$ are $v=2$ for the first wheel and $u=5$ for the second. The slopes of $q=u+v$ are 1 and 1.

![Figure 2. The machine from above. On each line stands how many times as much the thing on the right moves. Two ways lead from the first handle to the first dial.](figs/02-en.svg)

Along one way the numbers are multiplied, and the ways are added, as in the cabin of 5.1:

| From | To | Through wheel 1 | Through wheel 2 | Together |
|---|---|---:|---:|---:|
| handle 1 | dial 1 | $1\cdot2=2$ | $2\cdot5=10$ | 12 |
| handle 2 | dial 1 | $4\cdot2=8$ | $1\cdot5=5$ | 13 |
| handle 1 | dial 2 | $1\cdot1=1$ | $2\cdot1=2$ | 3 |
| handle 2 | dial 2 | $4\cdot1=4$ | $1\cdot1=1$ | 5 |

Alice tested the first row. She turned handle 1 from 1 to 1.01. The wheels went to $5.01$ and $2.02$, and the first dial went to $5.01\cdot2.02=10.1202$. The promise was $12\cdot0.01=0.12$ more. The true change is only $0.0002$ larger.

## The order in the tables

The keeper wanted to write this shorter. She made one table of slopes for the wheels and one for the dials. Each row belongs to a thing that moves along, and each column to a thing that gives the push. Such a table is a Jacobian matrix (Chapter 4).

$$\begin{gathered}J_1=\begin{bmatrix}1&4\\2&1\end{bmatrix}\quad\text{wheels, moved by handles}\\[4pt]J_2=\begin{bmatrix}2&5\\1&1\end{bmatrix}\quad\text{dials, moved by wheels}\end{gathered}$$

In letters, before one puts in the numbers of a place, the tables are

$$J_1=\begin{bmatrix}1&2y\\y&x\end{bmatrix},\qquad J_2=\begin{bmatrix}v&u\\1&1\end{bmatrix}.$$

The first one asks for the numbers of the handles, the second one for the numbers of the wheels.

Now look for the 12. It was $2\cdot1+5\cdot2$. The numbers 2 and 5 are the first row of $J_2$, dial 1. The numbers 1 and 2 are the first column of $J_1$, handle 1. Row times column: this is how matrices are multiplied in A1. All eight ways stand in one product.

$$J_2\,J_1=\begin{bmatrix}2&5\\1&1\end{bmatrix}\begin{bmatrix}1&4\\2&1\end{bmatrix}=\begin{bmatrix}12&13\\3&5\end{bmatrix}$$

![Figure 3. The row of dial 1 meets the column of handle 1. Each pair of cells is one way through a wheel.](figs/03-en.svg)

This is the **chain rule in matrices**: the table of the whole machine is the table of the second part times the table of the first part. The part that works first stands on the right, just as in A1 Chapter 3, where one machine stood behind another. The reason is the same too. By 5.1 the whole machine changes, up to a small mistake, as the two linear machines one after the other, and two linear machines in a row have the product as their matrix. In the other order one gets $J_1J_2=\begin{bmatrix}6&9\\5&11\end{bmatrix}$. This product would pass the numbers of the dials on to the handles. In our machine nothing runs from the dials to the handles, so these four numbers have no meaning here.

Oliver was sure that he had found a shorter way. The handles stand at 1 and 2, he said, so one reads both tables at 1 and 2. But the first row of the second table is $v$ and $u$, the numbers of the wheels, and he wrote $2,1$ in place of $2,5$. That gave $2\cdot1+1\cdot2=4$ for handle 1, and not 12. The dials do not see the handles. They are moved by the wheels, and the wheels stand at 5 and 2. The second table must be read where the first part has arrived.

![Figure 4. Each table is read at the numbers that go into its part: the first at (1, 2), the second at (5, 2).](figs/04-en.svg)

::: {.verse}
**The Engine House**

| Two handles turn two wheels around,
| Two dials stand in line,
| And from each handle to each dial
| Two ways you must combine.
|
| You take a row, a column too,
| You pair them wheel by wheel,
| And read the second table off
| At what the wheels reveal.
:::

## When the parts do not fit

On the wall hangs the oil pump. It has one handle, three wheels and two dials. Its first table has 3 rows and 1 column, its second one 2 rows and 3 columns. Can one still multiply?

$$\begin{bmatrix}1&0&2\\0&1&1\end{bmatrix}\begin{bmatrix}1\\2\\3\end{bmatrix}=\begin{bmatrix}1+0+6\\0+2+3\end{bmatrix}=\begin{bmatrix}7\\5\end{bmatrix}$$

One can, because each row has as many numbers as the column, one for each wheel. The product has 2 rows and 1 column, for two dials and one handle. The number of wheels is used up in the sums and does not appear in the answer. The other order, a row of 1 number against a column of 2, is not possible at all. So the sizes already warn of some mistakes, but not of all: in the big machine every size is 2, and the wrong order fits as well as the right one.

The cabin of 5.1 is a small machine of this kind. It has one handle, the clock, then two wheels, east and north, and one dial, the thermometer. A row with two slopes times a column with two speeds gives one number.

## What happens to a small square

Let both handles move a little at the same time. The places $(x,y)$ then fill a small square with sides of $0.01$. On the wheels the first side becomes $(0.01,\,0.02)$ and the second side $(0.04,\,0.01)$, so the square becomes a parallelogram. A1 Chapter 7 has the number for its area, the determinant: $1\cdot1-4\cdot2=-7$. The parallelogram is 7 times as large, and the minus sign says that it is turned over like a pancake. The second part has $2\cdot1-5\cdot1=-3$. So the piece at the dials should be $7\cdot3=21$ times as large as the square, and turned over twice, so that it lies as before. In fact, the determinant of the whole table is $12\cdot5-13\cdot3=60-39=21$.

![Figure 5. A small square of handle places, then the same places on the wheels and on the dials. The areas are 1, 7 and 21. From the orange side to the blue side one turns left, then right, then left again.](figs/05-en.svg)

The true pieces have slightly bent sides. Compared with the area of the square, this mistake becomes small when the square is small. Chapter 11 needs this number when it measures bent things.

## The bell

We still have to make the bell quiet. Let the handles move by $a$ and $b$. We want dial 1 to go down a little and dial 2 to stay. Let us take $0.21$, because with this number the answer comes out short:

$$12a+13b=-0.21,\qquad 3a+5b=0$$

In the second equation $3a$ and $5b$ must cancel. This happens for $a=-5$ and $b=3$, since $-15+15=0$, and for each multiple of this pair. With $a=-5k$ and $b=3k$ the first equation says $-60k+39k=-21k=-0.21$, so $k=0.01$. Handle 1 goes back by $0.05$, and handle 2 goes forward by $0.03$.

Alice turned them, and the keeper wrote down what she saw. The last row is what the tables promise.

| | Handles | Wheels | Dials |
|---|---|---|---|
| before | $(1,\,2)$ | $(5,\,2)$ | $(10,\,7)$ |
| after | $(0.95,\,2.03)$ | $(5.0709,\,1.9285)$ | about $(9.779,\,6.999)$ |
| promised change | $(-0.05,\,0.03)$ | $(0.07,\,-0.07)$ | $(-0.21,\,0)$ |

The first dial went down by about $0.221$ in place of $0.21$, and the second one by less than a thousandth. Under the jumper it became so quiet that the keeper took the wool out of her left ear to make sure.

![Figure 6. The map of the handles. On the orange line dial 1 shows 10, and above it the bell rings. On the blue line dial 2 shows 7. The step goes along the blue line.](figs/06-en.svg)

The way from wanted changes of the dials back to the handles has a table too. If one goes through the machine and then back, nothing has changed, so the product of the two tables is the table of a machine that leaves everything as it is, the identity matrix. Therefore the table of the way back is the inverse matrix. Here it exists, because the determinant 21 is not 0.

This needs two conditions. The way back must exist, and it must be differentiable itself. Chapter 8 shows when one may be sure of both near a place. And there are bad places. With the handles at $x=2$, $y=1$ the table of the wheels is $\begin{bmatrix}1&2\\1&2\end{bmatrix}$. Here both wheels get the same small push, whichever handle one turns. Its determinant is $1\cdot2-2\cdot1=0$, and no table can undo it.

## The road so far

![Figure 7. The steps of this tale.](figs/07-en.svg)

Oliver got his jumper back, and it smelled of oil. The keeper said that she could write down all her tables because she had built the machine herself and knew what hung on what. But what if somebody hands you a tangle of letters, where one thing depends on a second and a third, and those on two more, and you have to find all the ways first?

## The mathematical secret

> **Jacobian matrix of a composition.** If $f$ is differentiable at $\mathbf a$ and $g$ is differentiable at $f(\mathbf a)$, then
> $$J_{g\circ f}(\mathbf a)=J_g(f(\mathbf a))\,J_f(\mathbf a).$$
>
> **One entry.** Dial $i$, handle $j$, the sum over all wheels $k$:
> $$\frac{\partial(g_i\circ f)}{\partial x_j}(\mathbf a)=\sum_{k=1}^{m}\frac{\partial g_i}{\partial y_k}(f(\mathbf a))\,\frac{\partial f_k}{\partial x_j}(\mathbf a).$$
>
> **Determinants.** If all matrices are square, $\det J_{g\circ f}(\mathbf a)=\det J_g(f(\mathbf a))\cdot\det J_f(\mathbf a)$.
>
> **The way back.** If $f$ has an inverse $f^{-1}$ that is differentiable at $f(\mathbf a)$, then $J_{f^{-1}}(f(\mathbf a))=J_f(\mathbf a)^{-1}$.

Here $f$ is the part from the handles to the wheels, and $g$ the part from the wheels to the dials. The point $\mathbf a$ is the place of the handles, here $(1,2)$. $J_f(\mathbf a)$ is the table of slopes of $f$ at this place. The sign $\sum$ says: put $k=1$, then $k=2$, and so on up to the number $m$ of the wheels, and add. The letter $y_k$ in the box is the number on wheel $k$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One entry collects all ways | $12=2\cdot1+5\cdot2$, two wheels | Find what one handle does to one dial |
| Table of the whole | Second part times first part | Calculate all ways at once |
| The place of the second table | The dials see wheels, not handles | Avoid Oliver's 4 in place of 12 |
| Sizes | One handle, three wheels, two dials | See whether a product is possible |
| Determinants multiply | The pancake turned over twice | How much areas grow |
| Inverse matrix | A quiet bell and a dial that stays | Find which handles to turn |

## Think about it

1. The handles stand at $x=0$, $y=1$. Find both tables and the table of the whole machine.
2. Which determinant does the whole machine have there? Find it in two ways.
3. A machine has 3 handles, 2 wheels and 4 dials. What sizes do the three tables have?

::: {.answers}
**Answers.** 1. The wheels show $u=0+1=1$ and $v=0$. So $J_1=\begin{bmatrix}1&2\\1&0\end{bmatrix}$ and $J_2=\begin{bmatrix}0&1\\1&1\end{bmatrix}$, and the product $J_2J_1$ is $\begin{bmatrix}1&0\\2&2\end{bmatrix}$. 2. Directly $1\cdot2-0\cdot2=2$. With the parts, $(0\cdot1-1\cdot1)\cdot(1\cdot0-2\cdot1)=(-1)\cdot(-2)=2$. 3. The first table has 2 rows and 3 columns, the second one 4 rows and 2 columns, and the product has 4 rows and 3 columns.
:::

## History notes

**A name to save time.** The matrix of slopes has its name from Carl Gustav Jacob Jacobi, who wrote a long paper on its determinant in 1841. He called it a functional determinant. The short word came from James Joseph Sylvester. He used it in 1852, and in 1853 he explained that this is the differential determinant "which for greater brevity I call the Jacobian".

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (J)", entry "Jacobian", MacTutor History of Mathematics Archive.*

**A test for hidden ties.** Jacobi was not the first to use this determinant. It is already in a paper of Cauchy from 1815. In 1841 Jacobi proved what its zeros tell. If the functions are tied together, so that one can be calculated from the others, the determinant is 0 everywhere. For polynomials, like our $x+y^2$ and $xy$, the other direction is true as well: if they are independent, the determinant is not 0 everywhere. At one single place, as at our handles 2 and 1, it may still be 0.

*Source: J. J. O'Connor and E. F. Robertson, "Carl Gustav Jacob Jacobi", MacTutor History of Mathematics Archive.*
