---
title: Four Rooms for One Machine
form: 2
quote: "There are three of us, and between us we have one idea."
by: "The third lever, in confidence"
---

Three levers, two dials, and no instructions. That was what stood on the table in the college when the last board of the crate had been taken away. Professor Abel looked for the instructions in the straw, did not find them, and was delighted.

The college council was less easy to please. An inspector would come on Friday, with a form. On the form it said that each dial had been seen to point to 1, and beside this there was a small square for a tick. So Oliver was asked to set the machine to 1 and 1 beforehand.

He sat down to it after breakfast. He pushed the first lever one notch, and the needles went to 1 and 2. He tried the second one, and they went to 2 and 4. By teatime he had filled three pages with settings, and there was no 1 and 1 among them. Why do the three levers of a machine move its two dials along one line only?

## What can come out

The lid has a table of numbers with two rows and three columns.

$$A=\begin{pmatrix}1&2&3\\2&4&6\end{pmatrix}$$

Each column belongs to a lever, and each row to a dial. The first column says what one notch of the first lever does: it moves the first needle by 1 and the second by 2. The levers also go backwards, and the dials have numbers below zero.

![Figure 1. The machine. One notch of a lever adds the numbers of its column to the two dials.](figs/01-en.svg)

If the levers stand at $x_1$, $x_2$ and $x_3$ notches, the dials show the sum of all that the levers have done. This is the product of the table with the list, and it is written $A\mathbf x$:

$$A\mathbf x=x_1\begin{pmatrix}1\\2\end{pmatrix}+x_2\begin{pmatrix}2\\4\end{pmatrix}+x_3\begin{pmatrix}3\\6\end{pmatrix}=(x_1+2x_2+3x_3)\begin{pmatrix}1\\2\end{pmatrix}$$

So a table of numbers takes a list and uses it as weights for its columns. Here the three columns all lie in the direction $(1,2)$, and three keys in one direction can do no more than one key. The second dial always shows twice as much as the first. The pair $(1,1)$ is not on this line, and no amount of patience will bring it there.

![Figure 2. All that the two dials can show together. The orange points are readings of the machine. The ring is at 1 and 1.](figs/02-en.svg)

All that can come out of $A$ is the **column space**, written $C(A)$. It is a space inside the space of all pairs, and its dimension is called the **rank** of $A$. Our machine has rank $1$, although it has three levers and two dials.

## What the dials never notice

In the afternoon Oliver found a setting that seemed even worse. He pushed the second lever one notch ahead and the first one two notches back. The levers had moved, he had felt them move, and both needles lay at 0. He reported that the machine was broken.

It was not broken. The second lever had brought $(2,4)$, and the first had taken $2\cdot(1,2)$ away again. The setting is $(-2,1,0)$, and it is one of many. The settings $\mathbf x$ with $A\mathbf x=\mathbf 0$ form the **null space** $N(A)$. Here they are the solutions of $x_1+2x_2+3x_3=0$. We may choose $x_2$ and $x_3$ as we like, and then $x_1$ is fixed. The choices $1,0$ and $0,1$ give the basis $(-2,1,0)$ and $(-3,0,1)$, so the null space has dimension $2$.

::: {.verse}
**The Needles Stay in Bed**

| Push Lever Two one notch ahead
|     And Lever One back two.
| The needles yawn and stay in bed,
|     For nothing comes of you.
|
| Push Lever Three one notch ahead
|     And Lever One back three.
| "We feel no change," the needles said,
|     "And nothing's what you see."
|
| So mix the two, push weak or strong,
|     As often as you care.
| The needles sleep the whole day long,
|     And never know you're there.
:::

This matters to everybody who sees only the dials. The reading $(6,12)$ comes from the setting $(1,1,1)$, but also from $(6,0,0)$ and from $(0,3,0)$. Two settings give the same reading just when their difference is in the null space, because the difference of the readings is then $\mathbf 0$. Only if the null space has nothing in it but $\mathbf 0$ can one tell from the dials how the levers stand.

## What the machine listens to

Professor Abel now read the lid along the rows instead of down the columns. The first dial calculates $1x_1+2x_2+3x_3$, and the second does the same and doubles it. So the machine does not hear the three numbers of a setting one by one. It hears only this one mixture of them. The combinations of the rows are the **row space** of $A$. Its vectors are the columns of the transpose, the table with rows and columns exchanged, so it is written $C(A^{\mathsf T})$. Here it is the line through $(1,2,3)$.

A row times a setting, place by place and added up, is what a dial shows. This is the dot product of Chapter 1, and its value is $0$ when two arrows stand at a right angle. The arrows $(2,1)$ and $(-1,2)$ do, and $2\cdot(-1)+1\cdot2=0$. If a setting is in the null space, all dials show $0$. So the null space holds just the vectors that are perpendicular to all rows. For instance $1\cdot(-2)+2\cdot1+3\cdot0=0$.

Row space and null space have only $\mathbf 0$ in common. A vector $\mathbf x$ in both would be perpendicular to itself, so $x_1^2+x_2^2+x_3^2=0$. Squares are never negative, so all three numbers must be $0$. Now put a basis of the one beside a basis of the other. In a round trip of all these vectors, the part from the one space undoes the part from the other. So it lies in both, and it is $\mathbf 0$. The whole list is therefore independent. Here these are $1+2=3$ vectors in a space of dimension $3$, and then they are a basis of it. Each setting is therefore a sum of two parts, one that the machine hears and one that it does not:

$$(3,1,3)=(1,2,3)+(2,-1,0)$$

![Figure 3. A setting x in two parts. The part on the line is heard, the part in the plane is not. The line stands on the plane at a right angle.](figs/03-en.svg)

The dials show $(14,28)$ for the setting on the left, and $(14,28)$ for the first part alone.

## The inspector's book

On Friday the inspector came. He pushed the levers for an hour and wrote five readings in his book. Then he sneezed, dropped the book, and lost his place, and afterwards he was no longer sure that he had copied everything correctly. The levers had been moved long ago. Professor Abel asked to see the book, and took half a minute.

| Reading | First dial | Second dial | Second minus twice the first |
|---|---|---|---|
| 1 | $1$ | $2$ | $0$ |
| 2 | $4$ | $8$ | $0$ |
| 3 | $3$ | $7$ | $1$ |
| 4 | $-2$ | $-4$ | $0$ |
| 5 | $5$ | $10$ | $0$ |

The third reading cannot have come from this machine. To know it one does not need the levers, only the weights $-2$ and $1$ for the two dials. With these weights each column of $A$ gives $0$, and then each combination of the columns gives $0$ too. Such lists of weights form the fourth space, the **left null space**. A test $\mathbf y$ has $A^{\mathsf T}\mathbf y=\mathbf 0$, so the space is written $N(A^{\mathsf T})$. It is called "left" because one can also write the test on the left of the table.

A reading that passes the test can come from the machine, since its second number is twice the first, and all such pairs lie on our line. With more dials it is the same. The outputs lie in the space of all lists that pass, both spaces have the same dimension, and then they are one space. So a list is possible exactly when it passes all the tests. But a possible reading can still be a wrong one. If the inspector had written $3$ and $6$ in place of $4$ and $8$, no test would have noticed it. And because a test and a reading give $0$ together, the last two spaces are perpendicular to each other as well. In this way people test long tables of measurements that nobody can repeat.

And the form? The pair $(1,1)$ gives $1-2=-1$. Professor Abel wrote beside the small square that the machine was in order and the form was not.

## A larger machine

The college already owned a machine with four levers and three dials, and the porter wanted to know how much of it was of use.

$$B=\begin{pmatrix}1&3&0&2\\2&6&1&7\\1&3&2&8\end{pmatrix}$$

One would expect that three dials leave one free choice for four levers, since $4-3=1$. But the third row is twice the second minus three times the first, so the third dial says nothing that the first two have not said. Elimination shows it too. The second row minus twice the first is $(0,0,1,3)$, and the third minus the first is $(0,0,2,6)$, which is only twice as much. So two columns get a pivot, the first and the third, and these columns of $B$ are a basis of the column space. The other two levers can be chosen freely, and each free choice gives one vector of the null space. So its dimension is $4-2=2$.

| Space | Lives among | Dimension | For $A$ | For $B$ |
|---|---|---|---|---|
| Row space $C(A^{\mathsf T})$ | settings | $r$ | $1$ | $2$ |
| Null space $N(A)$ | settings | $n-r$ | $2$ | $2$ |
| Column space $C(A)$ | readings | $r$ | $1$ | $2$ |
| Left null space $N(A^{\mathsf T})$ | readings | $m-r$ | $1$ | $1$ |

Here $m$ is the number of rows, $n$ the number of columns and $r$ the rank. The last line is the second line for the transpose, which has $m$ columns and, as we shall see, the same rank. On each side the two dimensions add up to the whole, $n$ for the settings and $m$ for the readings.

![Figure 4. The rooms of both machines, drawn as wide as their dimensions. A short mark divides a room of width 2. The two blue rooms of one machine always have the same width.](figs/04-en.svg)

## Why the same number appears twice

The column space has dimension $r$ by definition. That the row space has the same dimension is a surprise, since rows and columns have different lengths and live in different spaces. The reason is a product of two tables, as in Chapter 3. Put the two pivot columns of $B$ side by side in a thin table $C$, and write in a flat table $R$ the recipes by which they make all four columns.

![Figure 5. The machine B as a product of a thin table and a flat one. In the middle both have the number 2.](figs/05-en.svg)

Read down the columns, this says that each column of $B$ is made of the two columns of $C$. The fourth is $2(1,2,1)+3(0,1,2)=(2,7,8)$, and the weights $2$ and $3$ stand in the fourth column of $R$. But the same product can be read along the rows. Then it says that each row of $B$ is made of the two rows of $R$. For example the third row of $C$ is $(1,2)$, and the third row of $B$ is $1\cdot(1,3,0,2)+2\cdot(0,0,1,3)=(1,3,2,8)$. So two rows are enough to span the row space, and its dimension is at most $2$, the number of columns that we needed.

This works for each table: the row space never has a larger dimension than the column space. Now turn the table over, so that rows become columns, and say the same thing again. The column space never has a larger dimension than the row space. So the two are equal.

## The road so far

![Figure 6. The four spaces and the questions that they answer.](figs/06-en.svg)

The porter has painted four signs and hung them on four doors in the corridor. He had been told that the rooms go on for ever, and he is the man who has to sweep them.

::: {.verse}
**Four Doors**

| Behind Door One is all it shows.
| Behind Door Two is what it throws
| Away, and neither needle knew.
| Behind Door Three is what gets through.
| Behind Door Four there hangs a test
| That sorts what can be from the rest.
| Go, measure One, and measure Three
| In any great machine you see.
| However long, however wide,
| One number serves for either side.
:::

The two rooms on the lever side touch only at $\mathbf 0$, and so their dimensions could simply be added. On the stairs of the college two ambassadors were waiting who were not so lucky. Their countries lie side by side, and a road runs through both of them. What happens when two spaces have a part in common?

## The mathematical secret

> **The four subspaces.** Let $A$ be a matrix with $m$ rows, $n$ columns and rank $r$.
>
> The **column space** $C(A)$ in $\mathbb R^m$ holds all $A\mathbf x$. Its dimension is $r$.
>
> The **null space** $N(A)$ in $\mathbb R^n$ holds all $\mathbf x$ with $A\mathbf x=\mathbf 0$. Its dimension is $n-r$.
>
> The **row space** $C(A^{\mathsf T})$ in $\mathbb R^n$ holds all combinations of the rows. Its dimension is $r$.
>
> The **left null space** $N(A^{\mathsf T})$ in $\mathbb R^m$ holds all $\mathbf y$ with $A^{\mathsf T}\mathbf y=\mathbf 0$. Its dimension is $m-r$.
>
> **Right angles.** Each vector of $N(A)$ is perpendicular to each vector of $C(A^{\mathsf T})$, and each vector of $N(A^{\mathsf T})$ to each vector of $C(A)$.
>
> **Theorem.** Row rank equals column rank.

Here $\mathbb R^m$ is the space of all lists of $m$ numbers, and $A^{\mathsf T}$ is the table $A$ with rows and columns exchanged. A letter $C$ in front of a table means "all that its columns can make", and an $N$ means "all that it turns into zero".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Column space | The line on which the two needles stay | See which outputs are possible |
| Null space | Levers move, needles sleep | See which settings look the same |
| Row space | The one number that the machine hears | Find the part of a setting that counts |
| Left null space | Second dial minus twice the first | Test a reading without the machine |
| Rank | The width that thin and flat table share | Get all four dimensions from one number |

## Think about it

1. A machine has $5$ dials, $7$ levers and rank $3$. What are the dimensions of its four spaces?
2. Find one vector, not $\mathbf 0$, in each of the four spaces of $\begin{pmatrix}1&1\\1&1\end{pmatrix}$.
3. Somebody sells a machine with $3$ levers and $5$ dials, and promises that the dials can be set to any five numbers. Would you buy it?

::: {.answers}
**Answers.** 1. Row space $3$, null space $7-3=4$, column space $3$, left null space $5-3=2$. 2. Column space $(1,1)$, null space $(1,-1)$, row space $(1,1)$, left null space $(1,-1)$. 3. No. Three columns span a space of dimension at most $3$, and all lists of five numbers have dimension $5$. There are at least two independent tests that the outputs always pass.
:::

## History notes

**Names from three pens.** The word "rank" came first in German. Georg Frobenius wrote *Rang* in 1879, in a paper on differential equations, and at that time he meant the rank of a determinant. In 1884 James Joseph Sylvester spoke in English of the "nullity" of a matrix, which is the dimension $n-r$ of our quiet room. In the same year Arthur Buchheim gave the room itself its name. He proved one of Sylvester's laws, took all the points that a matrix sends to zero, and wrote: "I call this α-point the null space of A." By an α-point he meant what we call a space of dimension α. So the needles had been asleep for a long time before somebody put up a sign on the door.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letters N and R.*
