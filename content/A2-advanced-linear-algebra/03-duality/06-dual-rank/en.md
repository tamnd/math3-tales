---
title: Counted from Behind
form: 2
quote: "Counted from the front: one. Counted from the back: one. The difference will be looked for in the morning."
by: "Evening report of the Dark Works"
---

"One!" called Oliver against the wall.

"One!" the wall called back.

He nodded. There is always an echo in the deep halls. He called "one" again to be on the safe side, and it came back again, in a much deeper voice. Only when he asked whether there was somebody there did the echo answer that it was working and would like to be left in peace.

The plate of a machine hangs in a hole in the wall, so that both sides can be seen. In front of it stood Oliver, who counts what the handles can do. Behind it stood the meter reader, who counts what the gauges bring home. Neither knew about the other. Both had to say how many independent things the same six numbers tell, and both had found one.

Was that luck?

## The same plate, counted twice

The machine has three handles $x,y,z$ and two pointers $p,q$. Its plate has a row for each pointer and a column for each handle:

$$A=\begin{pmatrix}1&2&1\\2&4&2\end{pmatrix},\qquad p=x+2y+z,\quad q=2x+4y+2z$$

Oliver reads columns. The column of a handle says where the pointers go when this handle moves one notch. The first handle takes them to $(1,2)$, the second to $(2,4)$, the third to $(1,2)$ again. All three pull in the same direction. So with one direction one has everything that the machine can reach. The number of independent columns is the **column rank**, and here it is 1.

The meter reader reads rows. In the last tale we saw that each row is a gauge that has come home from its pointer. The first pointer comes home as $x+2y+z$, the second as $2x+4y+2z$, and that is only twice the first. So he has one gauge that says something new. The number of independent rows is the **row rank**, and here it is 1 too.

![Figure 1. One plate, drawn twice, as each of them counts it. In front, Oliver sees three columns. Behind, the meter reader sees two rows.](figs/01-en.svg)

## It should not agree

"With a small plate that can happen," said Oliver through the hole. "But take one with three rows and a thousand columns. Then I win by a mile."

It sounds sensible. Columns and rows are different things. They have different lengths, and there are different numbers of them. So they tried larger plates, first without the thousand columns.

$$A_2=\begin{pmatrix}1&1&0\\0&1&1\end{pmatrix},\qquad A_3=\begin{pmatrix}1&0&2\\0&1&3\\1&1&5\end{pmatrix}$$

In $A_2$ the middle column is the sum of the two others, and that leaves 2. The two rows have nothing to do with each other, and that is also 2. In $A_3$ the last column is twice the first plus three times the second. The last row is simply the sum of the two others. So in $A_3$ one column falls away in front and one row behind, for quite different reasons.

| Plate | In front, columns | Behind, rows |
|---|---|---|
| $A$ | 3 columns, 1 independent | 2 rows, 1 independent |
| $A_2$ | 3 columns, 2 independent | 2 rows, 2 independent |
| $A_3$ | 3 columns, 2 independent | 3 rows, 2 independent |

And the plate with a thousand columns? Each column has only three numbers, so it lies in a space of dimension 3. More than three columns can never be independent there. Oliver took back his mile.

## Two subtractions

Why do they agree? One can prove it by changing the rows step by step until the plate has a simple form. But the lower belt gives the reason without a single step of this kind.

Let the machine $T$ have $m$ pointers, and let Oliver have counted $r$ independent columns. The mixtures of the columns are all places that the pointers can reach. So the image of $T$ has dimension $r$.

Now the gauges at the exit start on their way home. They form the dual space $W^{*}$, which has dimension $m$. Some of them come home as nothing. We know which ones: those that show 0 at all places which can be reached, that is, the annihilator of the image. By the rule of the room and its list, their dimension is $m$ less the size of the room, so $m-r$. This is the first subtraction.

For the second one we need a rule that holds for every linear map. What set out is as large as what was lost and what arrived together:

$$\dim W^{*}=\dim\ker T'+\dim\operatorname{im}T'$$

On the left stands $m$, and the lost part is $m-r$. So for the part that arrived there remains

$$\operatorname{rank}T'=m-(m-r)=r$$

What arrives behind the wall are exactly the mixtures of the rows. So the meter reader counts $r$, because $r$ is what Oliver counted. This number is called the **rank**, and one no longer needs to say which side one stands on.

![Figure 2. The gauges at the exit, plate by plate. What is lost on the way home and what arrives always make m together.](figs/02-en.svg)

In $A$ the gauge $2p-q$ is lost, for $2(x+2y+z)-(2x+4y+2z)=0$. In $A_3$, with a third pointer $s$, the gauge $p+q-s$ is lost, because the third row is the sum of the first two. And from $A_2$ all gauges come home.

::: {.verse}
**Through the Wall**

| You count the columns, I the rows,
| A wall is in between,
| And one side of it never shows
| What other eyes have seen.
|
| But when the evening comes, we call
| Our numbers through the stone,
| And each one hears, behind the wall,
| A number like his own.
:::

## Also on the clock

Nothing in these two subtractions asks which numbers stand on the plate. They may come from any field. The number itself can depend on the field, though. Look at this plate:

$$\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}$$

With ordinary numbers it has rank 3. But on the clock with two hours, where $1+1=0$, the first two rows add up to $(1\ \ 0\ \ 1)$, the third row. There the rank is 2. The columns do the same: with $1+1=0$ the first two add up to the third. Whoever changes the clock changes both counts together.

Only one thing must be finite, the number of dimensions. On the endless shelf the rule for lost gauges still holds, but a subtraction of endless numbers says nothing. Take the machine that changes nothing. In front its independent directions are the rods, and one can number them: 1, 2, 3 and so on. Behind the wall wait the gauges of the shelf, and so many of them are independent that no such numbering reaches them all. That is known, but we take it on trust here.

## Can it still be read afterwards?

A machine forgets some pushes. For $A_2$ these are $(1,-1,1)$ and its multiples, because $1-1=0$ and $-1+1=0$: the handles move, the pointers don't. The pushes which are forgotten form the kernel.

Now somebody comes along and wants to know $x-y$. He sees only the pointers of $A_2$. Can he find the number by mixing their readings? For the forgotten push both pointers show 0, and so does each mixture of them. But $x-y$ would have to show 2. So he can't. With $x-z$ it is different, for this is 0 at the forgotten push. And indeed $p-q=(x+y)-(y+z)=x-z$.

| Gauge | At the forgotten push $(1,-1,1)$ | A mixture of the rows? |
|---|---:|---|
| $x-y$ | 2 | no |
| $x+y$ | 0 | yes, the first row |
| $x-z$ | 0 | yes, first row less second row |

So there is a test. A gauge can be read at the exit exactly when it shows 0 at all pushes which the machine forgets:

$$\operatorname{im}T'=(\ker T)^0$$

We have just seen that each row and each mixture of rows is on this list. Is there anything else on it? No, and counting is enough to see it. With $n$ handles the kernel has dimension $n-r$, and its list has dimension $n-(n-r)=r$. The mixtures of the rows have dimension $r$ too. A space that lies inside another one of the same finite dimension fills it.

## Number Eight from both sides

Number Eight is a machine with eight dials, and one beat of it makes from the eight old numbers eight new ones. In mathematical words, it is a linear map from a space of dimension 8 to itself, used again and again. Its plate is larger than a door, but it is almost empty.

![Figure 3. The plate of Number Eight. The empty cells hold 0. Columns 1 and 4 are empty, and so are rows 3 and 4.](figs/03-en.svg)

Oliver, in front, finds the columns 1 and 4 empty. What dials 1 and 4 showed before is forgotten after one beat. The six other columns are independent, for no two of them have a number in the same row, except 7 and 8, and these two are not multiples of each other. So he calls six.

Behind the wall the meter reader waits for the gauges. Let $d_5$ stand for the number that the old dial 5 showed, and so on. The new dials 1 and 2 come home as $d_2$ and $d_3$. The new dials 3 and 4 come home as nothing, because after a beat both of them show 0 whatever has been before. Dials 5 and 6 come home as $-d_6$ and $d_5$, dials 7 and 8 as $-d_8$ and $d_7-d_8$. That is six as well.

They stayed there for four beats and called after each one. Both said 6, 5, 4, 4. After the second beat dial 2 shows 0 too, because it took over the 0 of dial 3, and after the third beat dial 1 as well. Dials 5 to 8 forget nothing, because one can always calculate their old numbers from the new ones, and so four remain for ever.

![Figure 4. The rank after 0, 1, 2, 3 and 4 beats, called from the front and from behind. After the third beat it stays at 4.](figs/04-en.svg)

## Forty gauges, two handles

The machine with the two handles from the first evening has forty gauges on the wall. If one writes them below each other, they make a plate with 40 rows and 2 columns. From two columns one can't get more than rank 2. So among the forty rows at most two are independent. Two well-chosen gauges say everything, and the 38 others are mixtures of them.

They don't hang there for nothing. Gauge 7, say, must always show a certain mixture of the two chosen ones. If one day it doesn't, then one of the three is broken. Which one? One asks the other gauges. If all of them still fit the two chosen ones, then it is gauge 7.

The same fact helps to store large tables. A plate of rank 1 is one column times one row. Our first plate is $(1,2)$, written upright, times $(1\ \ 2\ \ 1)$. A table for 1,000 shops and 365 days has 365,000 numbers. If its rank is 1, then a column of 1,000 numbers and a row of 365 are enough, together 1,365. Real tables are only nearly of this kind. But often a few such pairs come close to them, and many programs use this to guess what is missing in a table.

![Figure 5. One column times one row makes the whole first plate: each cell is the number on its left times the number above it.](figs/05-en.svg)

## The road so far

![Figure 6. From an echo to a number that is the same from both sides.](figs/06-en.svg)

In the evening the report says *one* twice, and somebody has still been told to look for the difference in the morning. Oliver has offered to help. He wants to begin with the echo.

::: {.verse}
**Six Come Home**

| Eight questions waited at the end,
| And two came home with naught.
| The front had only six to send,
| And six is what we caught.
:::

On the way to the stairs the light went out, and they felt their way along a high wall with a curved upper edge. Somewhere above them hung lamps, but only three. How few places must one look at to know a whole curve?

## The mathematical secret

> **Rank of the dual map.** Let $V$ and $W$ have finite dimension, and let $T:V\to W$ be linear. Then $\operatorname{rank}T'=\operatorname{rank}T$, where the rank is the dimension of the image.
>
> **Image of the dual map.** For the same $T$, $\operatorname{im}T'=(\ker T)^0$. The equation is also true without the condition on the dimension.
>
> **Row rank and column rank.** For each matrix $A$ over a field $F$, the row space (all mixtures of the rows) and the column space (all mixtures of the columns) have the same dimension. It is the rank of $A$.
>
> **Test.** A row $a$ is a mixture of the rows of $A$ exactly when $ax=0$ for each column $x$ with $Ax=0$.

$\operatorname{rank}T$ is read "rank of T". For the matrix $A$ of $T$, the columns of $A$ describe the image of $T$, and the rows describe the image of $T'$. So the statement about rows and columns is the first statement, said about a table.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Column rank | Oliver in front of the wall | To count what the handles can reach |
| Row rank | The meter reader behind it | To count the independent gauges |
| $m-(m-r)=r$ | Lost gauges and gauges that come home | To see why both counts agree |
| $\operatorname{im}T'=(\ker T)^0$ | The forgotten push $(1,-1,1)$ | To test what can be read afterwards |
| Rank and field | The plate that has rank 3 or 2 | To remember which numbers are meant |
| Rank 1 | One column times one row | To store a table with few numbers |

## Think about it

1. A plate has 4 rows and 6 columns, and its kernel has dimension 3. What is its rank? How large is the space of the gauges that come home as nothing?
2. A machine has the rows $(1\ \ 0\ \ 1)$, $(0\ \ 1\ \ 2)$ and $(1\ \ 1\ \ 3)$. It forgets the push $(1,2,-1)$ and its multiples. Which of the gauges $3x+y+5z$ and $x+y+z$ can be read at the exit?
3. A machine reaches every place at its exit. Which gauges come home as nothing? What does this say about the rows?

::: {.answers}
**Answers.** 1. The rank is $6-3=3$. The exit has 4 dimensions, so $4-3=1$. 2. At the forgotten push $3x+y+5z$ shows $3+2-5=0$, so it can be read. It is three times the first row plus the second. The gauge $x+y+z$ shows $1+2-1=2$, so it can't. 3. Only the nailed gauge. So no mixture of the rows is 0, except the one with all amounts 0: the rows are independent.
:::

## History notes

**A rank that takes no side.** The word is due to Georg Frobenius. In 1879 he used the German word *Rang* in a paper on differential equations. He had no belts and no gauges. He looked at the small determinants which one can cut out of a table, and the rank is the size of the largest one that is not 0. In our first plate each determinant of two rows is 0, for example $1\cdot4-2\cdot2$, so its rank is 1. The definition does not have to choose a side, because a determinant stays the same when its table is tipped over. In English the word is found in a book by Bromwich of 1906, perhaps also a few years earlier.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter R.*
