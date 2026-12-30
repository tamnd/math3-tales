---
title: A Hundred Orders
form: 2
quote: "He slept through eleven orders. Kindly send your praise to me."
by: "Oliver's right hand"
---

Oliver had sharpened ten pencils, because there were a hundred slips on the mat and he liked to be ready. All of them were orders for Edmund. People had written how much tea, how much sugar and how many candles they wanted. But Edmund does not sell single things by post. He has three kinds of boxes, and for each slip he must know how many boxes of each kind to send.

| | Box for one | Picnic box | Box for long evenings |
|---|---:|---:|---:|
| Tea | 1 | 2 | 1 |
| Sugar | 2 | 5 | 3 |
| Candles | 1 | 5 | 6 |

The first slip said 7 tea, 17 sugar, 20 candles. So there were three equations with three unknown numbers, and Oliver solved them. The second slip said 3, 7 and 8, and he started again at the top. There were ninety-eight more, all for the same table. Is there no way to do the long part of this work only once?

## Two, one, three

Oliver worked by elimination, as he had learned it in Chapter 2. He took multiples of one row away from the rows below, until there were zeros in the corner at the lower left:

$$\begin{pmatrix}1&2&1\\2&5&3\\1&5&6\end{pmatrix}\to\begin{pmatrix}1&2&1\\0&1&1\\0&3&5\end{pmatrix}\to\begin{pmatrix}1&2&1\\0&1&1\\0&0&2\end{pmatrix}$$

First he took 2 times row 1 from row 2. Then he took 1 time row 1 from row 3. Then he took 3 times the new row 2 from the new row 3. On the first slip he thought about each step. On the fifth he did not need to think. On the tenth slip he fell asleep, and his hand went on writing.

Alice sat beside him and listened, because he was talking in his sleep. "Two," he said. "One. Three." And with the next slip again: "Two. One. Three."

![Figure 1. The three steps. The numbers 2, 1 and 3 come from the table of the boxes. The slip below is only pulled along.](figs/01-en.svg)

::: {.verse}
**What Oliver Said in His Sleep**

| "Take two times the first from the second," he said,
| With his cheek on the paper and ink on his head.
| "Take one from the third." And he snored. "And now three
| Of the second, the new one." He dreamed about tea.
|
| The slips were all different, the steps were the same.
| His hand did the work, and he wasn't to blame.
| He woke with a start at a quarter past four
| And found he had finished eleven slips more.
:::

When he was awake, he understood it himself: a hand can do this without a head only because it does the same thing each time. The steps are chosen so that zeros appear in the *table*, and the table is the same for all slips. The order stands at the side and is only pulled along.

## The card and the rest

Alice had written the three numbers on a card, each in the place where it had made a zero. The 2 had made the zero in row 2 and column 1, so she put it there, and so on. On the main diagonal she wrote ones. The card is called $L$. What is left of the table at the end is called $U$:

$$L=\begin{pmatrix}1&0&0\\2&1&0\\1&3&1\end{pmatrix}\qquad U=\begin{pmatrix}1&2&1\\0&1&1\\0&0&2\end{pmatrix}$$

$L$ has only zeros above its main diagonal, and $U$ has only zeros below. Such matrices are called **triangular**, lower triangular and upper triangular. L is for lower and U is for upper.

Oliver looked at the card and wanted to put a minus before each number, because all of them had been *taken away*. But the card is for giving back. Row 3 of the table had lost 1 time the first row and 3 times the second row of $U$, and its rest is the third row of $U$. So the old row is

$$1\cdot(1,2,1)+3\cdot(0,1,1)+1\cdot(0,0,2)=(1,5,6)$$

The numbers 1, 3, 1 are the third row of the card. The same is true for the other two rows. In a product the rows of the left matrix say how to mix the rows of the right one, so all this together is one short line:

$$A=LU$$

This is called the **LU factorization** of $A$. The card is no extra work. The numbers on it were needed for the elimination anyway. Alice only did not throw them away.

![Figure 2. The third row of the card says how much of each row of U one needs in order to get the third row of the table back.](figs/02-en.svg)

## Down the stairs and up the stairs

What does the card do for the next slip? We look for $\mathbf x$ with $LU\mathbf x=\mathbf b$, where $\mathbf b$ is the order. Give the unknown thing in the middle a name, $\mathbf c=U\mathbf x$. Then there are two questions instead of one. First $L\mathbf c=\mathbf b$, and then $U\mathbf x=\mathbf c$. We write $c_1$, $c_2$, $c_3$ for the three numbers of $\mathbf c$ from top to bottom, and the same with $\mathbf x$.

They are easy, because a triangle is a staircase. In the first row of $L\mathbf c=\mathbf b$ there is only one unknown number. In the second row there are two, but one of them is known by then. So we go down:

$$c_1=7,\qquad c_2=17-2\cdot7=3,\qquad c_3=20-1\cdot7-3\cdot3=4$$

In $U\mathbf x=\mathbf c$ the *last* row has only one unknown number, so now we go up:

$$x_3=\tfrac42=2,\qquad x_2=3-1\cdot2=1,\qquad x_1=7-2\cdot1-1\cdot2=3$$

Three boxes for one, one picnic box, two boxes for long evenings. The first walk is just what Oliver's sleeping hand had done with the order at the side of the table. The second one is the end of each elimination. So the work has two parts. The steps with the table are done once, and the two walks are done for each slip.

![Figure 3. Down the stairs of L and up the stairs of U. Each step uses the numbers that were found on the steps before it.](figs/03-en.svg)

| Slip | Order $\mathbf b$ | After the way down, $\mathbf c$ | After the way up, the boxes $\mathbf x$ |
|---|---|---|---|
| First | $(7,17,20)$ | $(7,3,4)$ | $(3,1,2)$ |
| Second | $(3,7,8)$ | $(3,1,2)$ | $(2,0,1)$ |
| A lady at the lake | $(1,1,1)$ | $(1,-1,3)$ | $(\frac92,-\frac52,\frac32)$ |

The lady could not be helped. Nobody can send half a box, or take away two and a half picnics that have never been delivered. Edmund wrote her a polite letter.

## What it costs

With three boxes one does not save much. But engineers have tables with a thousand rows, and the same bridge must bear a hundred different loads. Let us count the steps, where a step is one addition, subtraction, multiplication or division.

In the elimination each of the $n$ columns must be cleared. For the first one we work on almost $n$ rows, and in each row on almost $n$ numbers, each with a multiplication and a subtraction. If it went on like this, there would be $2\cdot n\cdot n\cdot n$ steps. But the square of numbers that is left gets smaller with each column. Put these squares one on the other, and they do not make a cube but a pyramid, which has a third of its volume. So the cost is not $2n^3$ but about $\frac23n^3$.

The slip is much cheaper. A triangle has only about $\frac12n^2$ numbers, and each is used once, for a multiplication and a subtraction. Two triangles cost about $2n^2$.

| For $n=1000$ and 100 orders | Table | Slips | Together, in millions of steps |
|---|---|---|---:|
| Begin again each time | 100 times 667 million | 100 times 2 million | about 66,900 |
| Keep $L$ and $U$ | once 667 million | 100 times 2 million | about 870 |

![Figure 4. The cost for 100 orders. The long bar is more than 70 times as long as the short one.](figs/04-en.svg)

Why do we not find the inverse $A^{-1}$, the machine that runs the table backwards, and multiply each order by it? That works too. But the inverse has $n$ columns, and each of them is the answer to a set of equations of its own, as we saw in 3.3. So before the first order comes, one must solve $n$ slips more. Even if one leaves out all sums with zeros, the work grows to about $2n^3$ steps, three times as much as for $L$ and $U$ alone. After that each order costs about $2n^2$, the same as with the two triangles. It is cheaper to keep the triangles.

## When the corner is zero

Not each table lets us begin. In

$$\begin{pmatrix}0&1\\1&1\end{pmatrix}$$

there is a 0 in the corner. No multiple of 0 takes away the 1 below it. The number in the corner with which we clear a column is called the **pivot**, and a pivot must not be 0. There is no $LU$ for this table at all. The corner of $U$ would have to be 0, and the 1 below would have to be a multiple of 0, but each multiple of 0 is 0.

The repair is easy: write the rows in another order. If sugar stands before tea, the shop is still the same. The matrix that does this is the first tool from 3.4, the one that makes two rows change places. We call it $P$:

$$PA=\begin{pmatrix}0&1\\1&0\end{pmatrix}\begin{pmatrix}0&1\\1&1\end{pmatrix}=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

Now the pivot is 1, and here the triangle is even finished. In a larger table several rows may have to change places. Then $P$ keeps a record of all these changes, and we get $PA=LU$. But the numbers on each slip must change places too. Oliver forgot this once with a gentleman who wanted 3 tea and 10 sugar, and he solved the equations for 10 tea and 3 sugar. The answer was 10 boxes of one kind and minus 7 of the other, and Edmund had to write a second polite letter.

![Figure 5. The rows change places, in the table and on the slip.](figs/05-en.svg)

A pivot that is almost 0 is worse, because nothing stops us. Oliver's pocket calculator keeps only three digits of each number. For 9999 it writes 10,000, for 9998 it also writes 10,000, and for 0.9999 it writes 1. He tried it with these two equations, whose answer is very nearly $x=1$, $y=1$:

$$0.0001x+y=1,\qquad x+y=2$$

| | Pivot 0.0001 | Pivot 1, after the rows changed places |
|---|---|---|
| Take away | 10,000 times the first row | 0.0001 times the first row |
| The second row should be | $-9999y=-9998$ | $0.9999y=0.9998$ |
| The calculator keeps | $-10{,}000y=-10{,}000$ | $1y=1$ |
| It finds | $y=1$, $x=0$ | $y=1$, $x=1$ |

In the middle column the number 10,000 was so large that the 1 and the 2 of the second row fell off the edge of the calculator, and with them all that this row had to say about $x$. So computer programs usually look down the column first and take the largest number, without its sign, as the pivot. Then no multiple is larger than 1. If the table has an inverse, there is always a number there that is not 0. Without one this column would have no pivot, and at the end some row would be left with nothing but zeros. Such a table has no inverse, as we saw in 3.4.

![Figure 6. The same question and the same calculator. The true answer is near (1, 1). With the tiny pivot the calculator is wrong by a whole unit.](figs/06-en.svg)

## The road so far

![Figure 7. From the slip to the card and to the two staircases.](figs/07-en.svg)

The long part of the work is done once and kept in two triangles. After that each slip needs one walk down and one walk up.

::: {.verse}
**Down and Up**

| Go down by L. The step on top
| Has one unknown. You find it. Stop,
| And take it with you. Down below
| It is a number that you know.
| Then climb by U. The lowest stair
| Has one unknown. You find it there,
| Each step gives one more number. Then
| You reach the top and rest your pen.
:::

At six o'clock all slips were done, and Oliver had used two of the ten pencils. On the back of the last slip there was something else, in the writing of Thomas the postman, who had carried all of them up the hill. He asked in how many ways one can walk from the village to the castle, because he would like to have a new one every day. There were no boxes in it and no prices. Can a matrix count ways?

## The mathematical secret

> A matrix is **lower triangular** if there are only zeros above its main diagonal, and **upper triangular** if there are only zeros below it.
>
> **LU factorization:** if the elimination of a square matrix $A$ never meets a zero pivot, then $A=LU$. $U$ is what the elimination leaves. $L$ has ones on the main diagonal, and in row $i$ and column $j$ below it the multiple of row $j$ that was taken from row $i$.
>
> **Solving:** $A\mathbf x=\mathbf b$ becomes $L\mathbf c=\mathbf b$, solved from the top down, and then $U\mathbf x=\mathbf c$, solved from the bottom up. This needs that no number on the main diagonal of $U$ is 0.
>
> **Cost:** about $\frac23n^3$ steps once for $L$ and $U$, and then about $2n^2$ for each new $\mathbf b$.
>
> **Row exchanges:** each invertible matrix has $PA=LU$, where $P$ only puts the rows in another order. Then one solves $LU\mathbf x=P\mathbf b$.

$\mathbf b$ is the order, $\mathbf x$ the answer, and $\mathbf c$ the result halfway. The letter $n$ is the number of rows. Steps are single operations with two numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The steps belong to $A$ | The sleeping hand: two, one, three | Do the long work once |
| $L$ | The card with all that was taken away | Give back, and repeat the steps for a new order |
| $U$ | What is left of the table | The way up |
| $L\mathbf c=\mathbf b$, $U\mathbf x=\mathbf c$ | Down the stairs and up the stairs | Solve with one unknown at a time |
| $\frac23n^3$ and $2n^2$ | One long bar and a hundred thin slices | See what pays |
| Pivot and $PA=LU$ | Sugar is written before tea | Avoid a corner that is 0 or almost 0 |

## Think about it

1. Find $L$ and $U$ for $\begin{pmatrix}2&3\\4&7\end{pmatrix}$, and solve the equations with $\mathbf b=(3,7)$.
2. In our $U$ the number at the lower right is 2. What would it mean if it were 0?
3. Edmund changes one number in the table of the boxes. Which of the hundred slips must be done again, and what about the card?

::: {.answers}
**Answers.** 1. Row 2 loses 2 times row 1. So $L=\begin{pmatrix}1&0\\2&1\end{pmatrix}$ and $U=\begin{pmatrix}2&3\\0&1\end{pmatrix}$. Down: $c_1=3$, $c_2=7-6=1$. Up: $x_2=1$, $x_1=\frac{3-3}2=0$. 2. The third row of $U$ would be all zeros, so $A$ would have no inverse. The first step up would ask for $0\cdot x_3=c_3$. For most orders there is no answer, and if $c_3=0$ there are infinitely many. 3. All of them, because each answer comes from the table. $U$ changes in any case. The card changes too if the number stands in the first or the second column. But the steps 2, 1 and 3 were made from these two columns alone. If the number stands in the last column, the card stays the same, and so does each walk down.
:::

## History notes

**Forty-one equations in a week.** Myrick Hascall Doolittle was a computer. That was a profession then. From 1873 to 1911 he calculated for the Coast and Geodetic Survey of the United States. In 1878 he reported that he had solved 41 equations in a week, with pencil and paper. In 1946 four mathematicians, among them Alan Turing, needed about two weeks for 18 equations with desk machines. Doolittle used each multiplier for a whole row of numbers, so he opened his printed tables of products only once for it. The numbers that he would need many times he copied into a table of their own. Alice did the same with her card.

*Source: J. F. Grcar, "How ordinary elimination became Gaussian elimination", arXiv 0907.2397.*
