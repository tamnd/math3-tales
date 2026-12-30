---
title: The Book That Was Too Thick
form: 2
quote: "This catalogue lists every arrow there is. If yours is missing, please come back on Saturday."
by: "Edmund, in the foreword to volume three"
---

By Thursday the catalogue needed a chair of its own. On Friday it got the chair of the customers as well.

Edmund was writing down a gate that had no label. For every arrow that anybody could want to push, there was to be a line in the book: on the left what goes in, on the right what comes out. He had reached $(4,2)$, which comes out as $(10,10)$, and he had written it down twice to be on the safe side. The arrows with fractions he had put off until Saturday.

| Goes in | Comes out |
|---|---|
| $(1,0)$ | $(1,2)$ |
| $(0,1)$ | $(3,1)$ |
| $(1,1)$ | $(4,3)$ |
| $(4,2)$ | $(10,10)$ |
| and so on | and so on |

Oliver advised him to leave out the unimportant arrows. But which arrows are the important ones? How many lines of this book do you need, so that all the others can be torn out?

## Two lines are enough

Alice asked for the book and tore out everything except the first two lines. Edmund had to sit down, and there was no chair.

She had chosen well. $(1,0)$ is one step to the right, and $(0,1)$ is one step forward. Every arrow is a mixture of these two, and its own numbers say how much of each is in it. $(4,2)$ is four times the first and two times the second. The gate is linear, so it keeps mixtures as they are:

$$T(4,2)=4\,T(1,0)+2\,T(0,1)=4\,(1,2)+2\,(3,1)=(10,10)$$

That is the line which Edmund had written down twice. In the same way each other line of the book can be worked out when somebody asks for it.

![Figure 1. The arrow (4, 2) is four of one kind and two of the other. After the gate it is still four of one and two of the other.](figs/01-en.svg)

::: {.verse}
**The Catalogue**

| He wrote down each arrow that points to the east,
| He wrote down the others, the last and the least.
| He wrote till the table went down on its knees,
| And still there were arrows as many as peas.
|
| Then Alice pushed two, and she put down her pen:
| "The others are mixtures of these two again."
| She wrote down four numbers, and that was the gate.
| The book was of use, though, for holding a plate.
:::

The four numbers are the two results. Alice wrote each of them from top to bottom, side by side, and put brackets round them:

$$A=\begin{pmatrix}1&3\\2&1\end{pmatrix}$$

This is the **matrix of the gate**. The first column is the place where the first arrow lands, and the second column is the place where the second one lands. To use it, take as much of each column as the arrow says, and add:

$$A\begin{pmatrix}4\\2\end{pmatrix}=4\begin{pmatrix}1\\2\end{pmatrix}+2\begin{pmatrix}3\\1\end{pmatrix}=\begin{pmatrix}10\\10\end{pmatrix}$$

![Figure 2. How to read the matrix. Each column answers one question.](figs/02-en.svg)

Oliver had also written the results into brackets, but from left to right, as one writes in a book. He got $\begin{pmatrix}1&2\\3&1\end{pmatrix}$, and with it $(4,2)$ came out as $(8,14)$. The four numbers were right, and the gate was a different one. The rule for using a matrix multiplies whole columns, so the two numbers of one result have to stand in one column.

## A gate made to order

Edmund looked at the small piece of paper with suspicion. Could it really hold the whole book? It can, but only because the gate is linear. He tried it with the red gate, which sets everything down one step to the right. There $(1,0)$ comes out as $(2,0)$ and $(0,1)$ comes out as $(1,1)$. From these two lines he worked out $4(2,0)+2(1,1)=(10,2)$ for the arrow $(4,2)$. The red gate itself gave $(5,2)$. A gate that does not keep the two rules has no such piece of paper, and for it you do need the thick book.

For linear gates one can even turn the business round. Say where $(1,0)$ shall land and where $(0,1)$ shall land. You may choose any two places you like, even the same place twice. Then there is one linear gate that does it, and only one, because every other arrow has to follow as a mixture.

This pleased Edmund, who saw a sign for the window: *Gates made to order. Bring two arrows.* An old lady wanted a gate that makes a quarter turn. The arrow $(1,0)$ must go to $(0,1)$, and $(0,1)$ must go to $(-1,0)$. The two columns were on paper before she had closed her umbrella. The next customer wanted both arrows to land on $(2,1)$. He got his gate too, and the whole plane comes out of it flat on one line. (If the place he orders is zero, everything comes out as zero.)

![Figure 3. Two orders for the window. The two basis arrows go where the customer wants them, and their sum (1, 1) has no choice left.](figs/03-en.svg)

How large is the paper? There is one column for each arrow of the basis before the gate, and in each column there is one number for each direction behind it. From $n$ directions to $m$ directions, that makes $m$ rows and $n$ columns, an $m\times n$ matrix.

| Gate | From | To | Matrix |
|---|---|---|---|
| Flattening | $3$ directions | $2$ directions | $\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}$ |
| Scales, $x+y$ | $2$ directions | $1$ direction | $\begin{pmatrix}1&1\end{pmatrix}$ |
| Drawing laid on the floor | $2$ directions | $3$ directions | $\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}$ |

The baker next door already had such a paper on his wall, and he did not know that it was a gate. One roll takes $50$ grams of flour and $10$ of sugar, and one cake takes $200$ and $80$. The columns are his two recipes. For $12$ rolls and $3$ cakes he takes twelve times the first column and three times the second, and that is $1200$ grams of flour and $360$ of sugar.

## The slope of a curve in six numbers

A basis need not consist of arrows. The curves $a+bx+cx^2$ are mixtures of $1$, $x$ and $x^2$, and these three are a basis. The gate that gives the slope sends $1$ to $0$, it sends $x$ to $1$, and it sends $x^2$ to $2x$. (From $x$ to $x+h$ the curve $x^2$ climbs by $(x+h)^2-x^2=2xh+h^2$. Divided by the way $h$ this is $2x+h$, and for a small $h$ that is as near to $2x$ as you like.) What comes out is a mixture of $1$ and $x$. So we write down how much of $1$ and how much of $x$ is in each result, one column after the other:

$$D=\begin{pmatrix}0&1&0\\0&0&2\end{pmatrix}$$

The curve $5+3x+4x^2$ is the list $(5,3,4)$. The matrix takes $5$ of the first column, $3$ of the second and $4$ of the third, and makes $(3,8)$. That list means $3+8x$, and this is indeed the slope.

![Figure 4. The slope gate. Each of the three building blocks goes in by itself, and its result fills one column.](figs/04-en.svg)

Two things must be settled before anyone can read such a paper: which arrows or curves are the basis, and in which order they come. Put $x^2$ first and $1$ last, and the same gate has the columns in the opposite order. So a matrix describes a gate only together with the basis you have chosen before the gate and the one behind it.

## Two gates in a row

Next to the gate without a label stood the first gate of this chapter, which doubles the number to the right and leaves the other. In tale 6.1 it was called $T$. That letter is taken here, so we call it $S$, for stretch. It sends $(1,0)$ to $(2,0)$ and leaves $(0,1)$ alone, and its matrix gets the same letter:

$$S=\begin{pmatrix}2&0\\0&1\end{pmatrix}$$

The two gates were so close that an arrow which had come out of $T$ went straight on into $S$. What is the matrix of both together? Ask only where the two basis arrows land. $(1,0)$ goes through $T$ to $(1,2)$, which is the first column of $A$, and then through $S$ to $(2,2)$. $(0,1)$ goes to $(3,1)$, the second column, and then to $(6,1)$. So the second gate works on the columns of the first, one after the other. This is the rule for **multiplying matrices**, and here you see where it comes from. For "first $T$, then $S$" one writes $SA$, with the one that acts first on the right, next to the arrow.

$AS$ means the opposite order, first $S$, then $T$. Now $T$ works on the columns of $S$. It sends $(2,0)$ to $2\,(1,2)=(2,4)$, and it sends $(0,1)$ to $(3,1)$:

$$SA=\begin{pmatrix}2&6\\2&1\end{pmatrix},\qquad AS=\begin{pmatrix}2&3\\4&1\end{pmatrix}$$

The two results are not the same. Edmund found this out when he moved one of the gates to make room for a cupboard and put it back on the wrong side.

![Figure 5. The same two gates in both orders. The arrow (1, 0) ends at (2, 2) or at (2, 4).](figs/05-en.svg)

## The road so far

![Figure 6. From the thick book to the small paper.](figs/06-en.svg)

So the important arrows are those of a basis, and two lines are enough for a gate that takes in two directions. A gate that turns lists of $100$ numbers into lists of $100$ numbers needs $10\,000$ numbers. That is a lot of paper, but one day it is full, and computers keep their gates in this way. On the last empty page of the catalogue Alice wrote:

::: {.verse}
**The Columns**

| Send in the first, and where it goes
| The first of all the columns shows.
| Send in the second. Where it lands,
| The second of the columns stands.
| For any other, do not ask:
| To mix the two is all your task.
| And when a second gate is met,
| It moves the columns that you get.
| But change the order of the two,
| And other numbers may come through.
:::

By now there were more orders than Edmund could build, so he had a gate made by a workshop in the city. On Monday the post brought the plan. On Tuesday it brought another plan, with other numbers, and one bill for one gate. Can two different matrices describe the same gate?

## The mathematical secret

> **Matrix of a linear map.** Let $T:V\to W$ be linear, let $\mathbf b_1,\ldots,\mathbf b_n$ be a basis of $V$ and $\mathbf c_1,\ldots,\mathbf c_m$ a basis of $W$. Column $j$ of the matrix $A$ of $T$ contains the coordinates of $T(\mathbf b_j)$ in the basis $\mathbf c_1,\ldots,\mathbf c_m$. So $A$ has $m$ rows and $n$ columns.
>
> **Using it.** If $\mathbf x$ is the list of coordinates of $\mathbf v$, then $A\mathbf x$ is the list of coordinates of $T(\mathbf v)$.
>
> **Free choice.** For any vectors $\mathbf w_1,\ldots,\mathbf w_n$ in $W$ there is exactly one linear map $T$ with $T(\mathbf b_j)=\mathbf w_j$ for each $j$.
>
> **Two in a row.** If $T$ has the matrix $A$ and $S$ has the matrix $B$, then "first $T$, then $S$" has the matrix $BA$. The basis between them must be the same one.

The coordinates of a vector are the numbers that say how much of each basis vector is in it. The small letter $j$ is a counter: $\mathbf b_1$ is the first vector of the basis, $\mathbf b_2$ the second, and so on up to $\mathbf b_n$. The last sentence of the box is about the arrows between the two gates. If the first gate writes down its results in steps and the second one reads the same numbers as yards, the product describes neither.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Basis decides | A thick book with two lines left | Know a gate after a few pushes |
| Column $j$ | The place where arrow number $j$ lands | Write a gate down |
| Matrix times vector | So much of this column, so much of that | Work out what comes out |
| Free choice | *Bring two arrows* | Make a gate to order |
| Matrix product | A second gate that moves the columns | Turn two gates into one |
| Order | One gate put back on the wrong side | Remember that $SA$ and $AS$ can differ |

## Think about it

1. Edmund has forgotten what his gate does to $(1,0)$ and $(0,1)$, but he still knows that $(1,1)$ comes out as $(4,3)$ and $(1,-1)$ as $(-2,1)$. Is the gate lost?
2. A customer orders a gate for which $(1,0)$ and $(0,1)$ both land on $(3,0)$. Can Edmund deliver it, and what vanishes in it?
3. When is the matrix of a gate all zeros except for ones on the slanting line from the top left to the bottom right?

::: {.answers}
**Answers.** 1. No. $(1,1)$ and $(1,-1)$ are a basis too. Half of their sum is $(1,0)$, so it comes out as half of $(2,4)$, which is $(1,2)$. Half of their difference is $(0,1)$, and it comes out as half of $(6,2)$, which is $(3,1)$. 2. Yes, any two places are allowed. The matrix has the columns $(3,0)$ and $(3,0)$. The arrow $(1,-1)$ comes out as $(3,0)-(3,0)$, so the line of $(1,-1)$ is the kernel. 3. If the gate takes a space to itself and the same basis is used on both sides, column $j$ says that arrow $j$ stays where it is. So everything stays where it is, and the matrix is called the **identity matrix**. With different bases on the two sides, the gate may move things. Take the gate that doubles every arrow, with the basis $(1,0)$, $(0,1)$ before it and $(2,0)$, $(0,2)$ behind it. It has the same matrix.
:::

## History notes

**Which one comes first?** In 1854 Arthur Cayley wrote that a symbol $xy$ stands for doing two operations, "first of the operation y, and then of the operation x", and that $xy$ is in general different from $yx$. This is our order, with the first one on the right. Four years later he published a memoir in which matrices are added and multiplied as things of their own. The name matrix was older. His friend James Joseph Sylvester had used it in 1850.

*Source: J. J. O'Connor and E. F. Robertson, "Arthur Cayley", MacTutor History of Mathematics Archive.*

**A week of thinking.** In the summer of 1925 Werner Heisenberg gave Max Born a paper with a strange rule for multiplying tables of numbers, which describe how an atom gives off light. The result depended on the order. Born could not get it out of his head. After a week of thought, he said in his Nobel lecture, he suddenly remembered an algebraic theory that he had learned from his teacher Rosanes in Breslau. The strange rule was the multiplication of matrices, the same one that turns Edmund's two gates into one.

*Source: M. Born, "The Statistical Interpretation of Quantum Mechanics", Nobel Lecture, 11 December 1954, NobelPrize.org.*
