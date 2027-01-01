---
title: The Last Parcel Has One Number
form: 2
quote: "A speaking likeness. It says that somebody pulled the cat."
by: "The porter, before the drawing of Euclid"
---

The first customer of the great press was a drawing of Euclid. It went in at the front, a small neat cat on squared paper, and it came out at the back as a large cat that leaned as if it were running for a train. Euclid himself sat beside the press. He looked at the drawing for some time and then washed one ear.

On Wednesday the count had reached this press. It makes large sheets out of small ones, and the book must say how large. The porter knew only one way to find out. He had measured each sheet before it went in and again when it came out, one by one, since spring. There were $212$ of them, in two columns, and today they were to be counted once more by two people.

Oliver read the first four lines and put down his chalk. He said that one sheet would have been enough. The porter looked at his $212$ lines and asked how one sheet could know what happens to all the others. And to a cat?

![Figure 1. The drawing before and after the press. Each square of the paper becomes the same leaning sheet.](figs/01-en.svg)

## Four lines of the book

Inside the press sits a plate, $\begin{pmatrix}2&1\\1&3\end{pmatrix}$. An edge with the numbers $(x,y)$ comes out as $(2x+y,\ x+3y)$. So the edge $e_1=(1,0)$ becomes $(2,1)$, and $e_2=(0,1)$ becomes $(1,3)$. These are the two columns of the plate, and they are also the two edges of the copper sheet from Monday, which had the signed area $5$. The press had made that one too. On Monday the edges were the rows of a table, and now they are the columns. For the determinant this makes no difference: if the rows of a table become its columns, the number stays the same.

A sheet goes in with two edges, and both go through the plate. Here are the four lines that Oliver had read. The areas come from the rule in the cover of the book.

| Edges before | Area | Edges after | Area |
|---|---:|---|---:|
| $(1,0)$ and $(0,1)$ | 1 | $(2,1)$ and $(1,3)$ | 5 |
| $(2,0)$ and $(0,1)$ | 2 | $(4,2)$ and $(1,3)$ | 10 |
| $(3,0)$ and $(1,2)$ | 6 | $(6,3)$ and $(4,7)$ | 30 |
| $(0,2)$ and $(1,1)$ | −2 | $(2,6)$ and $(3,4)$ | −10 |

The edges fare differently. $(1,0)$ becomes a little more than twice as long and $(0,1)$ more than three times. But each sheet becomes five times as large, whatever its slope, and the sign goes along.

![Figure 2. The four sheets of the book before and after the press. The shapes have little in common, but each area is multiplied by 5.](figs/02-en.svg)

::: {.verse}
**Two Hundred and Twelve**

| From March to June, by candle light,
|     He measured what went through:
| For one came five, and he was right,
|     And ten came out for two.
|
| So far, so good. But who can say
|     That number ninety-four
| Will not come out some other day
|     As six times, or as four?
:::

## Why one sheet is enough

Even $212$ lines do not say why it must be so. The reason lies on the last place of yesterday's rack. In the plane one can choose two of two edges in one way only. So the label of each sheet is a single number: every sheet is that number times $e_1\wedge e_2$.

Call the press $T$. From the edges $u$ and $v$ it makes the sheet $Tu\wedge Tv$, and this is again a rule for two edges. It is fair to each of them, because the press is linear and the wedge is fair. If somebody puts in the same edge twice, the same edge comes out twice, and the wedge is $0$. So the rule is alternating, and from Tuesday we know what this means: it can read the label, in a linear way. The label is one number, and a linear rule from one number to one number can only multiply. By what? One tile tells it.

$$Te_1\wedge Te_2=(2e_1+e_2)\wedge(e_1+3e_2)=(6-1)\,e_1\wedge e_2=5\,e_1\wedge e_2$$

So the sheet with the label $6$ goes to $6\cdot5=30$, and number ninety-four goes to five times whatever it was. The factor is the **determinant** of the press, $\det T=5$. In Chapter 7 of A1 the determinant was a number that one calculates from a table. Here it is a thing that the press does: it is the number by which $T$ multiplies the last parcel, the one that uses all edges.

And the cat, who has no edges at all? One can cover him with small tiles, and each tile grows by the same factor. The smaller the tiles, the better they fit the ears. That nothing goes wrong at the rim we take on trust here. A course on integrals proves it. So the new cat has five times the area of the old one.

The number does not depend on who laid the floor. Suppose somebody lays slanted tiles with the edges $(1,1)$ and $(0,1)$. In these tiles the press has a plate with other entries, since $T(1,1)=(3,4)=3\,(1,1)+1\,(0,1)$ and $T(0,1)=(1,3)=1\,(1,1)+2\,(0,1)$. It reads $\begin{pmatrix}3&1\\1&2\end{pmatrix}$, and $3\cdot2-1\cdot1$ is again $5$. We calculated with the tile $e_1\wedge e_2$ because it is the easiest. But the question is how many times as large a sheet becomes, and every tile gives the same answer to that.

## Two presses in a row

Behind the first press stands an older one, $S$, with the plate $\begin{pmatrix}0&1\\2&0\end{pmatrix}$. The tile becomes the sheet with the edges $(0,2)$ and $(1,0)$, and its signed area is $0\cdot0-2\cdot1=-2$. So this press doubles each area and turns the sheet over. A cat would come out as in a mirror.

What do both do together, first $T$ and then $S$? The first multiplies the parcel by $5$, the second multiplies what it gets by $-2$.

$$\det(ST)=\det S\cdot\det T=-2\cdot5=-10$$

One can check it. The tile's edges go to $(2,1)$ and $(1,3)$, and then to $(1,4)$ and $(3,2)$. The rule gives $1\cdot2-4\cdot3=-10$. If the presses change places, the plate is another one, $\begin{pmatrix}2&2\\6&1\end{pmatrix}$, but the number is the same: $2-12=-10$. The order changes the plate, but not the factor.

![Figure 3. One tile goes through both presses. The second edge is green. The areas are 1, 5 and −10, and the last sheet has been turned over.](figs/03-en.svg)

In the corner stood a third press with a sack over it. Its plate is $\begin{pmatrix}1&2\\2&4\end{pmatrix}$. Both edges of the tile come out on one line, as $(1,2)$ and $(2,4)$, and the area is $0$. The porter used it once for a pillowcase and has had a very long string ever since. Such a press cannot be undone: the edge $(2,-1)$ comes out as $(0,0)$, and nobody can tell it from no edge at all. If the factor is not $0$, however, a sheet never becomes flat, so independent edges stay independent, and there is a way back. The press that undoes $T$ must bring $5$ tiles back to one. Its factor is $\frac15$, because both together change nothing, and that is the factor $1$.

| Press | Factor | What it does to a sheet | Way back |
|---|---:|---|---|
| $T$ | 5 | five times as large, not turned over | factor $\frac15$ |
| $S$ | −2 | twice as large, turned over | factor $-\frac12$ |
| $S$ after $T$ | −10 | ten times as large, turned over | factor $-\frac1{10}$ |
| under the sack | 0 | flat | none |

Even Number Eight, the machine at the bottom of the Works, can be judged in this way. She has eight dials, and what they show is a vector with eight numbers. If dial $1$ shows $1$ and the others show $0$, then one beat later all eight show $0$. So she sends this edge to $0$, each parcel with all eight edges is pressed flat, and her determinant is $0$.

::: {.verse}
**Notice at the Presses**

| The first one multiplies by five,
|     The next by minus two.
| Put in a sheet. It will arrive
|     Ten times as large, and you
|
| Will find it turned. The minus sign
|     Has put it on its head.
| A press with nought will take your nine
|     And give you nought instead.
:::

## One shelf before the last

For a parcel that does not use all edges, one number is not enough. In space there are three kinds of sheets, and a press may turn one kind into a mixture of the three. So it needs a table of $3$ by $3$, one column for each kind that goes in. Take the plate

$$M=\begin{pmatrix}1&2&0\\3&1&2\\0&1&1\end{pmatrix}.$$

What becomes of the sheet $13$? Its edges go to the first and the third column, $(1,3,0)$ and $(0,2,1)$, and we need the label of this new sheet. For the place $12$ one looks at the first two numbers only: $1\cdot2-3\cdot0=2$. For $13$ it is $1\cdot1-0\cdot0=1$, and for $23$ it is $3\cdot1-0\cdot2=3$. In this way small determinants fill the whole table.

| Out \ In | sheet 12 | sheet 13 | sheet 23 |
|---|---:|---:|---:|
| 12 | −5 | 2 | 4 |
| 13 | 1 | 1 | 2 |
| 23 | 3 | 3 | −1 |

This is the **compound matrix** of $M$ for two edges. For all three edges at once there is again one number, $\det M=-7$.

Two presses can stand in a row here too. The sheet $u\wedge v$ goes through $M$ and becomes $Mu\wedge Mv$. Then it goes through a press $N$ and becomes $NMu\wedge NMv$. The press with the plate $NM$ makes the same of it in one step. So the compound matrix of a product is the product of the two compound matrices.

![Figure 4. Two rows and two columns of the plate make one place of the table for sheets.](figs/04-en.svg)

The labels help when a flat tile travels from the floor into space and back. The press $B$ lifts it, and then the press $A$ puts it down again.

$$B=\begin{pmatrix}1&0\\1&1\\0&2\end{pmatrix},\qquad A=\begin{pmatrix}1&2&0\\0&1&3\end{pmatrix}$$

After $B$ the tile has the edges $(1,1,0)$ and $(0,1,2)$. As a sheet in space it has the label $1,2,2$.

On the floor there is only one kind of sheet, so the table of $A$ for sheets has only one row. Its places are $1\cdot1-2\cdot0=1$, $1\cdot3-0\cdot0=3$ and $2\cdot3-0\cdot1=6$. We know these three numbers from Tuesday: they are the label of the two rows of $A$. One row times one column gives the factor of the whole journey.

$$1\cdot1+3\cdot2+6\cdot2=19.$$

The product of the two plates gives the same: $AB=\begin{pmatrix}3&2\\1&7\end{pmatrix}$, and $21-2$ is $19$. In the other order, $A$ first presses a box from space flat on the floor, and then $B$ lifts what is left. This factor is $0$, because three edges on the floor are dependent.

![Figure 5. A tile goes from the floor into space and back. The two floors are drawn to the same scale. Label times label gives the factor 19.](figs/05-en.svg)

## The road so far

![Figure 6. From 212 lines to one number.](figs/06-en.svg)

The porter bore it well. He asked to have the first tile measured once more, wrote a $5$ on a label, and tied it to the press. The book with the $212$ lines is not lost. The long table in the parcel room has one leg that is too short, and it has not wobbled since.

On Thursday two orders lay on that table, and both were for the same parcel. It was to have three edges. One order wrapped a sheet around an edge, and the other wrapped an edge around a sheet. Edges change their sign when they change places. So do these two parcels differ, or are they one?

## The mathematical secret

> **The press on parcels:** each linear map $T$ on $V$ gives one linear map $\Lambda^kT$ on $\Lambda^kV$ with $\Lambda^kT(v_1\wedge\cdots\wedge v_k)=Tv_1\wedge\cdots\wedge Tv_k$. For two maps in a row, $\Lambda^k(ST)=\Lambda^kS\,\Lambda^kT$.
>
> **Determinant:** if $V$ has dimension $n$, then $\Lambda^nV$ has dimension $1$, and $\Lambda^nT$ multiplies by one number. This number is $\det T$. It needs no basis, and it is the determinant of the matrix of $T$ in every basis.
>
> **What follows:** $\det(ST)=\det S\,\det T$, and $T$ is invertible exactly if $\det T\neq0$.
>
> **Compound matrix:** the matrix of $\Lambda^kT$ has a small determinant at each place, made of $k$ rows and $k$ columns of the matrix of $T$.
>
> **Through a larger room:** if $A$ has $k$ rows and $B$ has $k$ columns, then $\det(AB)$ is the sum of the products of the $k$ by $k$ determinants of $A$ and $B$, one product for each choice of $k$ places in the middle.

This holds over every field and in finite dimension. The last rule is the formula of Cauchy and Binet. If the room in the middle has fewer than $k$ dimensions, there is nothing to choose, and the determinant is $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\det T$ | A press with one number on its label | Know the area of every sheet that comes out |
| No basis needed | Slanted tiles give 5 as well | The number belongs to the map |
| $\det(ST)$ | Two presses in a row | Multiply numbers in place of plates |
| $\det T=0$ | A pillowcase that became a string | See that there is no way back |
| Compound matrix | A table for whole sheets | Follow sheets where there are several kinds |

## Think about it

1. The press $T(x,y)=(x+y,\ 2y)$ gets one tile. What are the edges of the sheet that comes out, and what is $\det T$?
2. A press multiplies each edge in space by $2$. What does it do to an area, and what is its determinant?
3. For a press $P$ one has $P$ after $P$ $=$ $P$. Which numbers can $\det P$ be? Think of a shadow on the floor.

::: {.answers}
**Answers.** 1. $Te_1=(1,0)$ and $Te_2=(1,2)$, so $\det T=1\cdot2-0\cdot1=2$. 2. A sheet has two edges, so its area is multiplied by $4$. A box has three, so $\det=8$. The table for sheets is $4$ times the unit matrix. 3. With $d=\det P$ we get $d\cdot d=d$, so $d$ is $0$ or $1$. A shadow is flat, and its number is $0$. With the number $1$ there is a way back. Go it once on both sides of $P$ after $P$ $=$ $P$: on the left $P$ remains, and on the right nothing was done. So $1$ belongs only to the press that does nothing.
:::

## History notes

**What it does, and how to calculate it.** For a long time a determinant was a sum of products with signs, and one learned how to write it down. Karl Weierstrass used another way in his lectures, an axiomatic definition. This means that one names the properties which the number must have, and not how to calculate it. It was printed in 1903 in a note on determinant theory, after his death. In the same year the lectures of Kronecker on determinants came out, also after his death. With these two publications, the historians write, the modern theory of determinants was in place.

*Source: J. J. O'Connor and E. F. Robertson, "Matrices and determinants", MacTutor.*

**A volume that did not know its name.** In 1773 Joseph-Louis Lagrange wrote a paper on mechanics. In it he calculated the volume of a tetrahedron with one corner at $(0,0,0)$ from the coordinates of the other three corners. This is a sixth of the box with the same three edges, so his formula is a determinant of $3$ by $3$, and it is the first time that one appears as a volume. Lagrange himself saw no connection between this and the work of Laplace and Vandermonde, who studied determinants in the same years.

*Source: J. J. O'Connor and E. F. Robertson, "Matrices and determinants", MacTutor.*
