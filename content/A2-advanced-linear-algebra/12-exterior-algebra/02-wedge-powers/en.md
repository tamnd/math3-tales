---
title: Six Faces of a Box with Four Edges
form: 2
quote: "This side up. That side up as well. Of the third side we know nothing."
by: "A sticker on the lift"
---

The box stayed in the lift until noon, because whichever way they turned it, one of its edges was left over. An ordinary box has three edges at each corner, and it puts one to the left, one to the right and one up. This one had four, all independent, so none of them could be made out of the other three. There was a tag on it: *Box with four edges. For Number Eight. Please do not draw.*

The porter had no wish to draw it. He wished to put it away. The box had come in pieces, as sheets that are each laid on two of its edges, and in the parcel room each kind of sheet has a shelf of its own. So he asked for one thing only: how many shelves? Alice and Oliver sat down on the threshold of the lift. They could touch the four edges one after the other, but they never saw all of them at once.

How does one count the sheets of a thing that nobody can draw?

![Figure 1. The box in the lift. The picture shows only its tag, as the tag demands.](figs/01-en.svg)

## Choose two of four

Number the edges $1,2,3,4$. A sheet needs two of them. For the first edge there are $4$ choices, and for the second $3$ are left, which makes $4\cdot3=12$. But sheet $21$ is sheet $12$, handed in from the other side: on Monday this turned only the sign. So half of the twelve remain.

$$12,\quad13,\quad14,\quad23,\quad24,\quad34$$

Read them as one-two, one-three and so on. There are $6$ kinds. The porter was pleased. A box has six faces, he said, everybody knows that, and so this was a perfectly decent box after all.

![Figure 2. Four edges, drawn as four dots. Each line between two dots is one kind of sheet.](figs/02-en.svg)

It was a pity to correct him. The six faces of an ordinary box are only three kinds, and each kind is there twice, once at the front and once at the back. With three edges the pairs are $12$, $13$ and $23$. There the sheet $12$ lies once at the start of edge $3$ and once at its end. In the box with four edges it lies at the start or the end of edge $3$, and also at the start or the end of edge $4$. So it is there $2\cdot2=4$ times, and the box has $6\cdot4=24$ faces. But a shelf is for a kind, and $6$ shelves are enough.

## A name for a sheet

The sheet on the edges $e_1$ and $e_2$ needs a name that says which edges, and in which order. Professor Abel wrote $e_1\wedge e_2$ on the first shelf and read it aloud as "$e_1$ wedge $e_2$". The **wedge** looks like a small roof over nothing. It obeys the two wishes of Monday and no others. It is fair to each edge, which means linear in each of them, and it is $0$ for equal edges. So $e_2\wedge e_1=-e_1\wedge e_2$.

But most sheets do not lie on two of the edges. They lean. Take a sheet in ordinary space with

$$u=e_1+2e_2=(1,2,0),\qquad v=e_2+3e_3=(0,1,3).$$

Because the wedge is fair, one may take both sums apart. Four pieces come out, and one of them is a sheet with equal edges.

| $\wedge$ | $e_2$ | $3e_3$ |
|---|---|---|
| $e_1$ | $e_1\wedge e_2$ | $3\,e_1\wedge e_3$ |
| $2e_2$ | $2\,e_2\wedge e_2=0$ | $6\,e_2\wedge e_3$ |

$$u\wedge v=1\,e_1\wedge e_2+3\,e_1\wedge e_3+6\,e_2\wedge e_3$$

So the leaning sheet is a mixture of the three kinds, and three numbers describe it: $1,3,6$. This is its **label**. One can even see the three numbers. Hold the sheet in the corner of a room, where edge $3$ goes up and the edges $1$ and $2$ run along the walls. Let a lamp shine straight down. The shadow on the floor has the signed area $1$, because the light from above forgets the third coordinate: $u$ and $v$ become $(1,2)$ and $(0,1)$, and the rule in the cover of the porter's book gives $1\cdot1-2\cdot0=1$. Each wall needs a lamp of its own, which shines straight at it. For wall $13$ the light forgets the second coordinate, and the shadow has $3$. For wall $23$ it forgets the first, and the shadow has $6$.

![Figure 3. The sheet of (1, 2, 0) and (0, 1, 3) in the corner of a room, and its three shadows. Each shadow has its own lamp, which shines straight at the floor or the wall. The signed areas are the label.](figs/03-en.svg)

Labels can be added, number by number, and multiplied. So they are vectors, three numbers long. The space of all labels for sheets is the **second exterior power** of $V$, written $\Lambda^2V$. "Exterior" means "outer": a wedge is not $0$ only if each edge points out of the space of the others. For space $\Lambda^2V$ has dimension $3$, and there every label belongs to one sheet. For the four edges it has dimension $6$, and there some sums of sheets are not one sheet. We shall meet one on Friday.

## One label for every gauge

Oliver found this a great effort for a few pieces of copper. Why not measure what one needs, and leave the sheet without a name?

The answer hangs on the wall of the Dark Works in the shape of gauges. One gauge asks how much of the floor a sheet darkens. Another asks how much draught it stops. A third one nobody has understood for years. All three answer with a sign, like the porter's book. And if a gauge is fair to each edge and shows $0$ for equal edges, then it is an alternating rule $f$, and it can take the sheet apart as we have done:

$$f(u,v)=1\cdot f(e_1,e_2)+3\cdot f(e_1,e_3)+6\cdot f(e_2,e_3).$$

The $1,3,6$ come from the sheet, and they are the same for each gauge. What belongs to the gauge are only its three values on the three kinds.

| Gauge | On $e_1\wedge e_2$ | On $e_1\wedge e_3$ | On $e_2\wedge e_3$ | It shows for the label 1, 3, 6 |
|---|---:|---:|---:|---|
| Floor in the dark | 1 | 0 | 0 | $1$ |
| Draught | 2 | 0 | 1 | $2\cdot1+1\cdot6=8$ |
| The third one | 0 | −1 | 1 | $-3+6=3$ |

![Figure 4. The label is written once. Each gauge multiplies it by its own three values and adds.](figs/04-en.svg)

So one measures the sheet once, writes the label, and may send the copper away. Every alternating rule that anybody will ever invent can read the label, and it does it in a linear way. This is what the exterior power is for: it turns rules with two edges, which are difficult, into linear rules with one label, which are the ordinary functionals of Chapter 3.

Now it is also certain that no shelf is there for nothing. The floor gauge shows $1$ for the first kind and $0$ for the other two. So the first kind cannot be mixed from the others, and each kind has such a gauge of its own.

## Oliver brings five sheets

In the afternoon Oliver went to the workshop and came back with five sheets under his arm. Each was made from two edges in the plane, and no two leaned alike. He asked the porter for five new shelves.

| Sheet | First edge | Second edge | Label |
|---:|---|---|---:|
| 1 | $(2,1)$ | $(1,3)$ | 5 |
| 2 | $(1,0)$ | $(0,1)$ | 1 |
| 3 | $(3,0)$ | $(1,2)$ | 6 |
| 4 | $(0,2)$ | $(1,1)$ | −2 |
| 5 | $(1,2)$ | $(2,4)$ | 0 |

In the plane there are only two edges to choose from, and one can choose two of two in one way. So the label of each sheet is a single number, and all five go on the same shelf. The fifth is no sheet at all but a wire, because its second edge is twice the first. The porter used it to hang up his hat.

![Figure 5. Oliver's five sheets, drawn from their edges. All of them are multiples of one tile, and one shelf is enough.](figs/05-en.svg)

## The whole rack

If two edges make a sheet, then three make a box, and four make the whole parcel. For $k$ edges one writes $\Lambda^kV$, the $k$-th exterior power, with one kind for each choice of $k$ edges. From four edges one can choose three in $4$ ways, because one only has to say which edge stays out. All four can be chosen in $1$ way. The number of ways to choose $k$ things out of $n$ is written $\binom nk$, so $\binom42=6$ and $\binom43=4$. A single edge gives $4$ kinds, and then there is the parcel without any edge, of which there is $1$ kind. It is a plain number.

| $k$ edges in the parcel | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| from 2 edges | 1 | 2 | 1 | | |
| from 3 edges | 1 | 3 | 3 | 1 | |
| from 4 edges | 1 | 4 | 6 | 4 | 1 |

Each number is the sum of the one above it and the one to the left of that. For the $6$: either edge $4$ stays out, and one takes two of the other three in $3$ ways, or it comes along, and one needs only one more edge, again in $3$ ways. The sum of a row is $2^n$, because each of the $n$ edges is asked once whether it comes or stays at home. For four edges this is $16$. And with more edges than dimensions the rack ends. Five edges in four dimensions are dependent, so their wedge is $0$, as with the three edges on the floor on Monday.

![Figure 6. The rack for a box with four edges. Each place has the numbers of the edges that it uses.](figs/06-en.svg)

The tag said that the box was meant for Number Eight, the machine with eight dials, one stair below the last stop of the lift. Out of eight edges one can choose two in $8\cdot7:2=28$ ways. So a sheet for Number Eight has a label with $28$ numbers, and its whole rack has $256$ places.

::: {.verse}
**The Rack**

| One place for parcels with no edge,
|     And four for those with one,
| Six for the sheets along the ledge,
|     Then four, then one, and done.
|
| I ask four edges, yes or no,
|     Each answer doubles all.
| From one to sixteen places grow
|     The shelves along my wall.
:::

## The road so far

![Figure 7. From a pair of edges to the rack.](figs/07-en.svg)

The porter built the rack before supper, and he looked only at the list, never at the box. When the last sheet was on its shelf, the lift was empty, and he hung the tag over the rack with some new lines on its back.

::: {.verse}
**On the Back of the Tag**

| I cannot draw it, nor can you,
|     It will not lie or stand.
| But take its edges two by two
|     And count the kinds by hand.
|
| Where no one sees, a list can go,
|     It needs no lamp, no door.
| It names six kinds, and so we know
|     There cannot be one more.
:::

At the bottom of the rack was the place $1234$, with room for one kind only. Oliver patted it on his way out. On Wednesday they were to count what came out of the great press next door. A press can pull a sheet, bend it over and make it larger. But what can it do to a thing of which there is only one kind?

## The mathematical secret

> **Exterior power:** $\Lambda^kV$ is the space of all sums of wedges $v_1\wedge\cdots\wedge v_k$ of $k$ vectors of $V$. The wedge is linear in each place, and it is $0$ if two of the vectors are equal.
>
> **What it does:** for each alternating $k$-linear map $f$ on $V$ there is exactly one linear map $g$ on $\Lambda^kV$ with $f(v_1,\ldots,v_k)=g(v_1\wedge\cdots\wedge v_k)$.
>
> **Basis:** if $e_1,\ldots,e_n$ is a basis of $V$, then the wedges $e_{i_1}\wedge\cdots\wedge e_{i_k}$ with $i_1<\cdots<i_k$ are a basis of $\Lambda^kV$. Its dimension is the number of choices $\binom nk$, and it is $0$ for $k>n$.
>
> **Coordinates:** the coordinate of $v_1\wedge\cdots\wedge v_k$ for one choice of $k$ columns is the determinant of these columns in the matrix with the rows $v_1,\ldots,v_k$.

These statements hold over every field, for finite dimension $n$. The numbers $\binom nk$ add up to $2^n$. Is there such a space at all? One may simply take the lists of the coordinates as its vectors. This works, but it needs a basis. One can also build the space without a basis, as a quotient (Chapter 2) of the tensor power of Chapter 11. There one counts each product $v_1\otimes\cdots\otimes v_k$ in which two of the vectors are equal as $0$, and with these products also all their sums.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\binom42=6$ kinds | Six lines between four dots | Count sheets that nobody can draw |
| $u\wedge v$ | A leaning sheet and its label 1, 3, 6 | Write a sheet as a mixture of kinds |
| Coordinates | Three shadows in the corner of a room | Calculate a label with small determinants |
| Exterior power | A rack with a shelf for each kind | Add sheets as vectors |
| One label, all gauges | A tag that every gauge can read | Make an alternating rule linear |
| $1,4,6,4,1$ | The whole rack | Know all sizes of parcels at once |

## Think about it

1. How many kinds of boxes, with three edges each, can one make from five edges? Do you have to write them all down?
2. What is the label of the sheet with the edges $(1,2,0)$ and $(1,3,3)$? Why did you know it before you calculated?
3. In space the rack has as many kinds of sheets as of single edges. What about space with $4$ dimensions? What would have to be true for it to be so?

::: {.answers}
**Answers.** 1. $10$. To choose three is to say which two stay out, and for two of five there are $5\cdot4:2=10$ ways. 2. It is again $1,3,6$. The second edge is $v+u$, and $u\wedge(v+u)=u\wedge v+u\wedge u=u\wedge v$. 3. With $4$ dimensions there are $4$ edges and $6$ sheets. The numbers $n$ and $\frac{n(n-1)}2$ are equal only for $n=3$ (or for $n=0$). So in space a sheet can be confused with an arrow, and nowhere else.
:::

## History notes

**He drew it all the same.** In 1880 Irving Stringham wrote his thesis at Johns Hopkins University about regular figures in $n$-dimensional space. Ludwig Schläfli had found the regular figures in four dimensions in 1852, and Stringham mostly found them again. But his paper was the first with pictures of four-dimensional figures. He described how to build one: take four tetrahedra which meet at one corner, bring their faces together two by two, and close the four faces that remain free with a fifth tetrahedron. The result has $5$ corners, $10$ edges, $10$ triangles and $5$ tetrahedra. These are the choices of one, two, three and four out of five.

*Source: J. J. O'Connor and E. F. Robertson, "Washington Irving Stringham", MacTutor.*

**Steps up to infinity.** Hermann Grassmann published his "Lineale Ausdehnungslehre", the linear theory of extension, in 1844. In it he builds up spaces step by step. The plane is a system of the second step. If one adds a third independent direction, one gets space, a system of the third step. In space, he wrote, one cannot go further than up to three independent directions, "while in the pure theory of extension their quantity can increase up to infinity". Möbius did not see what this was for and declined to write a review, and the book was largely ignored. The porter's box asks for the fourth step.

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Günter Grassmann", MacTutor.*
