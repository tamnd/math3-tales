---
title: The Mould in Two Halves
form: 2
quote: "Lost: the upper half of a matrix. The finder may keep it, for we have a mirror."
by: "Lost-property book of the pottery"
---

Oliver was allowed to make a jug, and he made it exactly as Frederick does, except for one thing. Frederick owns a mould for each kind of jug. It is a hollow block of plaster in two halves. You press clay into both, close them, and when you open them again, there stands a jug.

So Oliver carved the left half on Monday, with half a mouth at one end of the seam and half a handle at the other. On Tuesday he carved the right half. He measured the first one with compasses and copied it to a hair. On Wednesday they opened the mould. The two halves were exactly the same, and that was what was wrong with them. Both had their open side on the right. To close the mould, he had to give one of them half a turn, and then its handle was where the other one had its mouth. So half a mouth met half a handle, at both ends.

![Figure 1. Two jugs from above. For his jug Oliver made the same half twice. In the jug of Frederick the right half is the mirror image of the left one.](figs/01-en.svg)

::: {.verse}
**The Jug of Oliver**

| On Monday I made half a jug,
|     And it was neat and thrifty.
| On Tuesday I made that again,
|     Which makes it fifty-fifty.
|
| But where one half would like to pour,
|     The other has a handle.
| I've turned it round, I've turned it back
|     And burned up half a candle.
|
| The halves are just alike, you see,
|     And each is like its double.
| Two left-hand gloves, we must agree,
|     Are not a pair, but trouble.
:::

Frederick took one of his own jugs from the shelf and laid a finger on the seam. It ran through the middle of the handle and through the middle of the mouth. For the second half he never copies the first one. He puts it in front of a mirror, and copies what he sees there.

That was how he wanted to cast a matrix too. A bowl has a matrix $A=R^{\mathsf T}R$, a half and its mirror image. But where do you get the half?

## A half with nothing on one side

There are many such halves. The bowl $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ had one with three rows, and you could make others. Alice wanted the one with the least work in it. A matrix has a natural seam, the diagonal. So she asked for a half $L$ that has numbers only on the seam and below it, and zeros above. Such a matrix is called **lower triangular**. Its mirror image $L^{\mathsf T}$ has its numbers above the seam. The same half twice, $L$ times $L$, would not do: above the seam it has only zeros again. Will that be enough? She tried it with two rows, and put letters where she did not know the numbers:

$$\begin{pmatrix}4&2\\2&3\end{pmatrix}=\begin{pmatrix}a&0\\b&c\end{pmatrix}\begin{pmatrix}a&b\\0&c\end{pmatrix}$$

Multiply out the right side, place by place. At the top left you get $a\cdot a$, and this must be $4$. So $a=2$. Below it you get $b\cdot a$, and this must be $2$. So $b=1$. At the bottom right you get $b\cdot b+c\cdot c$, and this must be $3$. The $1$ is already there, $2$ is missing, and $c=\sqrt2\approx1.41$.

![Figure 2. The matrix and its two halves. The zeros are the empty side of each half, and the diagonal is the seam.](figs/02-en.svg)

Each equation had only one unknown number in it, thanks to the zeros. If you go through the places in the right order, everything else in the equation is known already. The top right place gives $a\cdot b=2$, the same as the bottom left one. It asks for nothing new, because the matrix is symmetric.

At $a\cdot a=4$ you could also take $-2$. We agree that the numbers on the diagonal of $L$ are positive, and then there is no choice at any step. This is the **Cholesky factorization** $A=LL^{\mathsf T}$. It is the $A=R^{\mathsf T}R$ of the bowls, with $R=L^{\mathsf T}$.

## Three rows

For a larger matrix you work down one column after the other. The columns of $L^{\mathsf T}$ are the rows of $L$. So each number of $A$ is the dot product of two rows of $L$. You take away what the finished columns already give, and then you take a root on the diagonal, or divide below it. Alice did it for

$$A=\begin{pmatrix}4&2&2\\2&5&3\\2&3&6\end{pmatrix}$$

| Step | Place in $A$ | What is known already | What is left | New number in $L$ |
|---|---|---|---|---|
| 1 | row 1, column 1: $4$ | $0$ | $4$ | $\sqrt4=2$ |
| 2 | row 2, column 1: $2$ | $0$ | $2$ | $2/2=1$ |
| 3 | row 3, column 1: $2$ | $0$ | $2$ | $2/2=1$ |
| 4 | row 2, column 2: $5$ | $1\cdot1$ | $4$ | $\sqrt4=2$ |
| 5 | row 3, column 2: $3$ | $1\cdot1$ | $2$ | $2/2=1$ |
| 6 | row 3, column 3: $6$ | $1\cdot1+1\cdot1$ | $4$ | $\sqrt4=2$ |

![Figure 3. The half grows column by column. The numbers in the grey circles show the order of the six steps.](figs/03-en.svg)

You can check the result. Row $3$ times row $2$ of $L$ is $1\cdot1+1\cdot2+2\cdot0=3$, as it should be. And a row times itself must give the number on the diagonal of $A$: $4$, then $1+4=5$, then $1+1+4=6$. This has a useful consequence. No number in the third row can ever be larger than $\sqrt6$. In ordinary elimination the numbers can grow very large if you divide by a small one, and then you must exchange rows to keep the errors small. Here they cannot grow, and no exchange is necessary.

## When the mould breaks

Oliver wanted to see it go wrong, and he had a matrix ready: $\begin{pmatrix}1&2\\2&3\end{pmatrix}$. All its numbers are positive. The first steps are $\sqrt1=1$ and $2/1=2$. In the last place $3$ is wanted, but $2\cdot2=4$ is there already. What is left is $-1$, and it has no real root.

This is no accident of the method. If the numbers on the diagonal of $L$ are positive, then $LL^{\mathsf T}$ belongs to a bowl, by the third door. So a matrix that is not a bowl must break somewhere, and it does so at a root. The numbers under the roots are the pivots of the fifth door. Elimination on Oliver's matrix takes $2$ times the first row from the second, and $3$ becomes $3-2\cdot2=-1$. That is the same subtraction. If all of these numbers are positive, you have a bowl, and you have its half as well. For this reason, a computer that wants to know whether a matrix is positive definite does not look for eigenvalues. It begins with the half, and stops if a number under a root is not positive.

What if a $0$ stands there? The matrix $\begin{pmatrix}1&3\\3&9\end{pmatrix}$ leaves $9-3\cdot3=0$ in the last place. It is no bowl but a trough. It still has a half, $\begin{pmatrix}1&0\\3&0\end{pmatrix}$, but this half has a $0$ on the seam. In a larger matrix, the next step would have to divide by it.

## Two flights of stairs

What can you do with the half? You can solve equations. Take $A\mathbf x=\mathbf b$ with $\mathbf b=(8,10,11)$, which asks for the lowest point of a bowl in three variables. Now $A$ is $L$ times $L^{\mathsf T}$. So first find $\mathbf y$ with $L\mathbf y=\mathbf b$, and then $\mathbf x$ with $L^{\mathsf T}\mathbf x=\mathbf y$.

| Down with $L$ | | Up with $L^{\mathsf T}$ | |
|---|---|---|---|
| $2y_1=8$ | $y_1=4$ | $2x_3=2$ | $x_3=1$ |
| $y_1+2y_2=10$ | $y_2=3$ | $2x_2+x_3=3$ | $x_2=1$ |
| $y_1+y_2+2y_3=11$ | $y_3=2$ | $2x_1+x_2+x_3=4$ | $x_1=1$ |

![Figure 4. Down one flight of stairs and up the other. On each step only one number is new. The right flight begins at its lowest step.](figs/04-en.svg)

Again there is only one new number in each line, so nobody has to eliminate anything. If tomorrow another $\mathbf b$ arrives, the halves are still on the shelf, and only the stairs must be climbed again.

| Work for a matrix with $1000$ rows | Additions and multiplications |
|---|---|
| Ordinary elimination | about $667$ million |
| Cholesky | about $333$ million |
| The two flights of stairs, for each new $\mathbf b$ | about $2$ million |

Cholesky needs half of the work because it never touches the upper half of $A$. That is also its danger. Give it $\begin{pmatrix}4&9\\2&3\end{pmatrix}$, and it reads only the $4$, the $2$ and the $3$. It gives an answer, but the answer belongs to another matrix, the one with $2$ in both places. So check that your matrix is symmetric before you begin.

## The busy one goes last

Large matrices from real life are mostly empty. If a thousand springs hang in a net, each point touches only a few others, and all other places are $0$. It would be good if the half stayed empty too. That depends on the order.

Imagine eight people who write letters. One of them writes to everybody, and the others write only to him. Try it first with three people. In the first matrix the busy one stands first, in the second he stands last:

$$\begin{pmatrix}4&2&2\\2&5&0\\2&0&6\end{pmatrix}\qquad\begin{pmatrix}5&0&2\\0&6&2\\2&2&4\end{pmatrix}$$

In the first one, take the place with the $0$ in row $3$, column $2$. The first column of $L$ has a $1$ in both rows, so $0-1\cdot1=-1$ is left, and $L$ gets the number $-1/2$ there. In the second one, the $0$ stands in row $2$, column $1$. Nothing has to be taken away yet, and it stays $0$. With eight people, the first order fills $21$ empty places and the second fills none. The equations and their solution are the same in both orders.

![Figure 5. The same matrix in two orders, and its half below. Orange places were empty before. Put the busy one last, and there are none.](figs/05-en.svg)

For a net with a million points, a good order decides whether the half fits into the computer at all.

## Dots that lean

The half has one more use, and there are no equations in it. A computer can throw random numbers that know nothing of each other. But in the weather, for example, two neighbouring towns are often warm on the same day. How do you make random numbers that go together in the right way?

Take two independent random numbers $z_1$ and $z_2$. Their average is $0$, and we choose their size so that the average of $z_1^2$ and of $z_2^2$ is $1$. Then calculate $\mathbf x=L\mathbf z$. For the matrix of Figure 2 this means

$$x_1=2z_1\qquad\text{and}\qquad x_2=z_1+\sqrt2\,z_2$$

Both contain $z_1$, so they tend to be large together. And how much? The product $z_1z_2$ is $0$ on average, because the positive and the negative products cancel. So the average of $x_1^2=4z_1^2$ is $4$, that of $x_1x_2$ is $2$, and that of $x_2^2$ is $1+2=3$. These are exactly the numbers of $A$.

![Figure 6. Left: 200 pairs of independent random numbers. Right: the same pairs after the half has worked on them. The cloud leans to one side.](figs/06-en.svg)

You choose the table $A$, and its half makes numbers that fit it. This is how people try out a thousand possible winters, or a thousand bad days on the stock market, before one of them comes.

## The road so far

![Figure 7. From the bowl to its half, and three things that the half can do.](figs/07-en.svg)

So what comes closest to a root is a half that gives the matrix when it meets its mirror image. Every bowl has one, and you find it column by column.

::: {.verse}
**One Half Is Work**

| One half is work. The other half
| Comes from the mirror, with a laugh.
| So take the root, and then divide,
| And next, before a root is tried,
| Take off the squares along its line.
| If what is left is plus, that's fine.
| But if it's minus, or it's nought,
| Then save the plaster that you bought:
| No bowl will ever come of this.
| And if it's plus each time, then bliss:
| You have the half. Now, stair by stair,
| Go down, go up. The answer's there.
:::

Frederick kept Oliver's jug. It stands in the window, with half a mouth and half a handle at each end, and people ask for it. The next day he tried a new clay, and when he pulled at a round sheet of it, it did not stay round. It gave way in one direction more than in all others. He turned it, and pulled again, and could not find out which direction it was. The eigenvalues would tell, but must you find them all for this? Which direction does a machine like best?

## The mathematical secret

> **Cholesky factorization.** Let $A$ be a symmetric positive definite matrix of real numbers. Then there is exactly one lower triangular matrix $L$ with positive numbers on its diagonal and
> $$A=LL^{\mathsf T}$$
> The columns of $L$ are found one after the other, for $j=1,\dots,n$:
> $$\begin{gathered}\ell_{jj}=\sqrt{a_{jj}-\ell_{j1}^2-\dots-\ell_{j,j-1}^2}\\[6pt]\ell_{ij}=\dfrac{a_{ij}-\ell_{i1}\ell_{j1}-\dots-\ell_{i,j-1}\ell_{j,j-1}}{\ell_{jj}}\quad(i>j)\end{gathered}$$
> If $A$ is symmetric and not positive definite, then for some $j$ the number under the root is $0$ or negative.
>
> $A\mathbf x=\mathbf b$ is solved by $L\mathbf y=\mathbf b$ and then $L^{\mathsf T}\mathbf x=\mathbf y$.

$a_{ij}$ and $\ell_{ij}$ are the numbers in row $i$ and column $j$ of $A$ and of $L$. The two long formulas are the steps of the table: take away what is known, then take the root or divide. $L^{\mathsf T}$ is $L$ mirrored at its diagonal.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $A=LL^{\mathsf T}$ | A jug from one half and its mirror image | Find a half of a positive definite matrix |
| Lower triangular | Stairs with nothing above them | Have one new number in each line |
| Number under the root | A mould that holds or breaks | Test for a bowl |
| Two triangular systems | Down the stairs and up again | Solve for each new $\mathbf b$ quickly |
| The order of the rows | The busy one goes last | Keep the empty places empty |
| $\mathbf x=L\mathbf z$ | A round cloud that begins to lean | Make random numbers that go together |

## Think about it

1. Find the half of $\begin{pmatrix}9&3\\3&5\end{pmatrix}$, and solve $A\mathbf x=(12,8)$ with it.
2. What happens with $\begin{pmatrix}1&3\\3&9\end{pmatrix}$? What kind of surface is this?
3. Two people have calculated $L$ for the same matrix and got different results. Both say that $LL^{\mathsf T}=A$ is right. How can this be?

::: {.answers}
**Answers.** 1. $L=\begin{pmatrix}3&0\\1&2\end{pmatrix}$. Down: $3y_1=12$ gives $y_1=4$, and $4+2y_2=8$ gives $y_2=2$. Up: $2x_2=2$ gives $x_2=1$, and $3x_1+1=4$ gives $x_1=1$. 2. Under the second root stands $9-3\cdot3=0$. The form is $(x+3y)^2$, so it is a trough and not a bowl. 3. They have chosen different signs at a root. If you turn the sign of a whole column of $L$, the product stays the same. With positive numbers on the diagonal there is only one $L$.
:::

## History notes

**The officer with the simple method.** André-Louis Cholesky was a French officer who measured land. In 1905 he came to the map service of the army, which was looking for a simple, quick and exact way to fit a large net of triangles together with least squares. He invented one. In the winter of 1907 to 1908 he measured triangles in the snow on the mountains of Crete. He died of his wounds on 31 August 1918. A fellow officer, Commandant Benoit, published the method in 1924, and hardly anybody took notice. Only in 1948 did Fox, Huskey and Wilkinson examine it in a paper.

*Source: MacTutor, University of St Andrews, biography of André-Louis Cholesky.*
