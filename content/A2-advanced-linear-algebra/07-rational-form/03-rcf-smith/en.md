---
title: Tidying with Recipes
form: 2
quote: "A tidy desk is a desk whose drawers one must not open."
by: "A head clerk, standing in front of the drawers"
---

"Nothing that you cannot undo," said the pattern maker, and handed Oliver the sponge. On the slate behind her bench stood a table of four numbers, $2$ and $4$ in the first row, $6$ and $8$ in the second. She wanted it tidied. A tidy table has zeros everywhere, except down the diagonal. Oliver looked at the sponge, looked at the table, and wiped the whole slate clean. Zeros everywhere, he said, and in no time. The pattern maker asked him to bring back the old numbers. He could not remember them.

So she wrote them up again and kept the sponge. What is left of a table when one has tidied it as far as one can and has lost nothing?

## Three moves with a way back

She allowed three moves. One may exchange two rows. One may change the sign of a row. And one may add a whole multiple of one row to another. The same three hold for columns. Each of them has a way back of the same kind.

| Move | Way back |
|---|---|
| Exchange two rows | Exchange them again |
| Change the sign of a row | Change it again |
| Add $5$ times row 1 to row 2 | Subtract $5$ times row 1 from row 2 |

May one halve a row, if all its numbers are even? The way back would be doubling. But if doubling were a move, one could double the row $3,5$ of some other table, and for that there is no way back in whole numbers. So neither of the two is allowed.

Oliver began. The $6$ is three times the $2$ above it, so he subtracted three times row 1 from row 2. Then the $4$ is two times the $2$ beside it, so he subtracted two times column 1 from column 2:

$$\begin{pmatrix}2&4\\6&8\end{pmatrix}\to\begin{pmatrix}2&4\\0&-4\end{pmatrix}\to\begin{pmatrix}2&0\\0&-4\end{pmatrix}$$

With a change of sign, $2$ and $4$ are left. And nothing was lost: with two times column 1 added to column 2 again, and then three times row 1 to row 2, the old slate is back.

![Figure 1. Two moves clear the slate, and the same two moves backwards bring everything back.](figs/01-en.svg)

## Tidy enough?

The next table had $2$ and $3$ on the diagonal and zeros beside them. Oliver put down the chalk. This one had been tidied before he came, he said.

The pattern maker turned the chalk round and gave it back to him. A table with zeros can still have something to hide. In a really tidy one, each number on the diagonal divides the next one, and $2$ does not divide $3$. So he had to make a mess first and add row 2 to row 1:

$$\begin{gathered}\begin{pmatrix}2&0\\0&3\end{pmatrix}\to\begin{pmatrix}2&3\\0&3\end{pmatrix}\to\begin{pmatrix}2&1\\0&3\end{pmatrix}\\[4pt]\to\begin{pmatrix}1&2\\3&0\end{pmatrix}\to\begin{pmatrix}1&2\\0&-6\end{pmatrix}\to\begin{pmatrix}1&0\\0&-6\end{pmatrix}\end{gathered}$$

After the mess, he subtracted column 1 from column 2, and a $1$ appeared. He exchanged the columns to bring it into the corner, and with a $1$ in the corner the rest can be cleared. What is left is $1$ and $6$.

![Figure 2. The number in the corner gets smaller, from 2 to 1. Then it divides everything.](figs/02-en.svg)

This is a way that works for each table. Bring the smallest number that is not $0$ into the corner. Divide the others in its row and its column by it, and subtract the multiples. If a remainder is left, it is smaller than the number in the corner and takes its place. If the corner does not divide some number further inside, add that row to the first one and go on. The number in the corner gets smaller each time, and whole numbers above $0$ cannot do that for ever. When it divides everything, one goes on with the smaller table that is left.

A diagonal in which each number divides the next is called the **Smith normal form** of the table.

## Back to back

Two people tidy one desk, and afterwards there are two different desks. Oliver was sure that it is the same with tables. So the pattern maker gave the same table to him and to Alice, sat them back to back, and told them not to peep.

| Alice | | Oliver | |
|---|---|---|---|
| start | $2,6 \,/\, 4,2$ | start | $2,6 \,/\, 4,2$ |
| row 2 minus 2 times row 1 | $2,6 \,/\, 0,-10$ | exchange columns | $6,2 \,/\, 2,4$ |
| column 2 minus 3 times column 1 | $2,0 \,/\, 0,-10$ | row 1 minus 3 times row 2 | $0,-10 \,/\, 2,4$ |
| | | exchange rows | $2,4 \,/\, 0,-10$ |
| | | column 2 minus 2 times column 1 | $2,0 \,/\, 0,-10$ |

Alice needed two moves, Oliver four, and both ended with $2$ and $10$. They could not have ended otherwise. Every number at the start can be divided by $2$. Whatever one adds or exchanges, that stays so, and because of the ways back nothing can creep in either. So the greatest common divisor of all the numbers is $2$ before each move and after it, and at the end it stands in the corner. The determinant does not change with these moves, except for its sign. At the start it is $2\cdot2-6\cdot4=-20$, so at the end the second number must be $20:2=10$.

![Figure 3. Two ways through the same mess. The divisor 2 and the size 20 of the determinant go along on each of them.](figs/03-en.svg)

For larger tables one takes the small determinants of each size in between, the minors, and their greatest common divisors do not change either. So the result belongs to the table and not to the person who tidies.

::: {.verse}
**Back to Back**

| She took two moves, and he took four,
| They never turned a head.
| "I have a two." "And what is more?"
| "A ten." "The same," she said.
|
| For what divides the lot of them
| Divides them till the end.
| You may go left, you may go right,
| It comes with you, my friend.
:::

## An order that delivers nothing

Now to the machines. For the machine with the plate $A$ the pattern maker writes another table on the slate, $xI-A$. In Chapter 5 it was a formula whose determinant one takes. Here it is a list of orders.

Take $A=\begin{pmatrix}2&0\\0&3\end{pmatrix}$, and let $x$ be one beat, as on the slips of 7.1. A beat doubles the arrow of dial 1. So $x-2$, applied to this arrow, delivers nothing. For dial 2 it is $x-3$. If $A$ has more in it, such as a machine that makes $(1,2)$ out of $(0,1)$, then the order for dial 2 reads: a beat, minus $2$ copies of itself, minus $1$ copy of the arrow of dial 1. So each column of $xI-A$ is an order that delivers nothing, and each row belongs to an arrow.

![Figure 4. The table xI − A read as slips. Rows are arrows, and each column is an order with an empty parcel.](figs/04-en.svg)

If two orders deliver nothing, so does their sum, and so does one of them after ten more beats. This is what a move on the columns does. A move on the rows takes other arrows as knocks. So one may tidy, and it stays a list of orders for the same machine. The moves are the old ones, with recipes in the place of whole numbers. The "smaller" remainder is now the one of lower degree. A row may be multiplied by a number that is not $0$, since one can divide by it again, but not by $x$.

The table for $2$ and $3$ goes the same way as the numbers $2$ and $3$ did:

$$\begin{gathered}\begin{pmatrix}x-2&0\\0&x-3\end{pmatrix}\to\begin{pmatrix}x-2&x-3\\0&x-3\end{pmatrix}\to\begin{pmatrix}x-2&-1\\0&x-3\end{pmatrix}\\[4pt]\to\begin{pmatrix}-1&x-2\\x-3&0\end{pmatrix}\to\begin{pmatrix}-1&0\\0&(x-2)(x-3)\end{pmatrix}\end{gathered}$$

In the last step two moves are made at once. After a change of sign, $1$ and $(x-2)(x-3)$ are left. And what does that say about the machine? The first order says that $1$ times the first knock is nothing. A knock that is nothing can be left out. The second says that one knock remains, with the recipe $(x-2)(x-3)$. One is enough, as Alice found in 7.2 with both hands. If one follows the rows, the tidying even names it: it is $(-1,1)$. Its first beat is $(-2,3)$, and these two reach the whole plane.

## Count what is not 1

For the machine that doubles both dials the table is $x-2$, $x-2$ on the diagonal. The first divides the second, so there is nothing to tidy, and no $1$ is left either. Two knocks. Oliver need not have tried it so often.

Now came the plate with nine numbers that had kept him awake. It has a stair of two steps for the number $2$, and one more step beside it. To save chalk we write $y$ for $x-2$.

$$\begin{pmatrix}y&-1&0\\0&y&0\\0&0&y\end{pmatrix}\to\begin{pmatrix}-1&y&0\\y&0&0\\0&0&y\end{pmatrix}\to\begin{pmatrix}-1&0&0\\0&y^2&0\\0&0&y\end{pmatrix}$$

Columns 1 and 2 change places, then the $-1$ in the corner clears its row and its column, and the clearing leaves $y^2$. Put in order, $1$, $x-2$ and $(x-2)^2$ remain. Each divides the next. Two of them are not $1$, so this machine needs two knocks.

![Figure 5. Three machines and what is left of their tables. The number of knocks is the number of entries that are not 1.](figs/05-en.svg)

| Machine | What is left | Knocks |
|---|---|---|
| $2$ and $3$ | $1,\ (x-2)(x-3)$ | 1 |
| $2$ and $2$ | $x-2,\ x-2$ | 2 |
| stairs of 2 steps and 1 step for $2$ | $1,\ x-2,\ (x-2)^2$ | 2 |

That as many knocks are enough, one reads from the list. That fewer are never enough, we take on trust, and for one knock the reason follows in section 7.5.

There is one thing that this table does not forgive. In the machine that doubles both dials, let one $2$ be $2.001$. Then the two recipes have no common factor, a $1$ appears, and one knock is enough. So with measured or rounded numbers the count can jump because of the last digit. Tidying is for exact numbers.

## The road so far

![Figure 6. From a sponge to the number of knocks.](figs/06-en.svg)

::: {.verse}
**Only What You Can Undo**

| Exchange them, turn a sign, or add
| A multiple, that's all.
| What has no way to what you had
| Does not go on the wall.
|
| And when each one divides the next,
| Then lay the chalk away.
| A one is but an empty text,
| The others have their say.
:::

Alice and Oliver now have three ways to describe a machine: two recipes from Chapter 5, the minimal and the characteristic polynomial, and the list that is left on the slate. The pattern maker nodded towards the far end of the vault, where two plates hang on an iron door. They have both recipes in common. Are they one machine?

## The mathematical secret

> Let $M$ be a matrix whose entries are whole numbers, or polynomials with coefficients in a field $F$. Allowed are row and column operations that can be undone: exchange, addition of a multiple, and multiplication by $\pm1$, or for polynomials by a number of $F$ that is not $0$.
>
> **Theorem.** With these operations each $M$ becomes a diagonal matrix $\operatorname{diag}(d_1,d_2,\dots,d_r,0,\dots,0)$ in which each $d_i$ divides $d_{i+1}$. If the $d_i$ are positive, or have leading coefficient $1$, they are determined by $M$ alone. This is the **Smith normal form**.
>
> **Reason for the second part.** Let $D_j$ be the greatest common divisor of all $j\times j$ minors of $M$. The operations do not change it, and $d_1=D_1$, $\ d_j=D_j/D_{j-1}$.
>
> **For machines.** For an $n\times n$ matrix $A$ over $F$, the number of $d_i\neq1$ in the form of $xI-A$ is the least number of vectors from which the polynomials in $A$ reach all of $F^n$.

How to read the signs: $\operatorname{diag}$ lists the numbers on the diagonal, and everything else is $0$. A minor is the determinant of a part that one gets from $j$ rows and $j$ columns. $D_1$ is the greatest common divisor of the entries themselves. In the example with $2$ and $3$ we have $D_1=1$ and $D_2=6$, so $d_1=1$ and $d_2=6$. For $xI-A$ the last $D_n$ is the characteristic polynomial.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Moves that can be undone | No sponge | Nothing gets lost |
| Each divides the next | $2$ and $3$ become $1$ and $6$ | Only then is it tidy |
| Greatest common divisor | Back to back | The result does not depend on the way |
| $xI-A$ | A list of empty parcels | Bring a machine onto the slate |
| Entries that are not $1$ | The knocks that remain | Know it before you go to bed |

## Think about it

1. A diagonal has $4$ and $6$ on it. What will be left? Use the greatest common divisor and the determinant.
2. Why may one not multiply a row by $x$?
3. A machine has the numbers $5$, $5$ and $7$ on the diagonal and zeros elsewhere. How many knocks does it need?

::: {.answers}
**Answers.** 1. The greatest common divisor is $2$, the determinant is $24$. So $2$ and $24:2=12$ are left. 2. The way back would be to multiply by $\frac1x$, and that is no polynomial. 3. Two. The $5$ and the $7$ join into one knock with $(x-5)(x-7)$, and the second $5$ is left with $x-5$. The list is $1,\ x-5,\ (x-5)(x-7)$.
:::

## History notes

**A prize for an old answer.** In 1882 the Academy of Sciences in Paris offered its Grand Prix for a problem about sums of squares. Henry Smith in Oxford had solved it in a paper of 1867. He wrote to Charles Hermite, who saw what had happened and asked him to hand in a solution all the same, so that the Academy should not look foolish. Smith did, but he died before the prize was given. Two full prizes were awarded, one to him and one to Hermann Minkowski. The form of our tables is named after him. There, too, two people may arrive at one result without having looked at each other's slate.

*Source: MacTutor History of Mathematics, "Henry Smith".*
