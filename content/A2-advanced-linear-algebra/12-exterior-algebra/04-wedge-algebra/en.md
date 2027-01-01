---
title: Wrapped One into Another
form: 2
quote: "The string has arrived in good condition. Kindly send the parcel."
by: "A customer of the parcel room"
---

On Thursday Oliver tied the porter to the table, and for once it was a calculation. Each thread stood for one edge of a parcel, and he was counting how often the threads cross. He had begun with six pins and three threads. Then he wanted more of both, and the porter's coat has nine buttons.

It had started with two order slips. The first asked for edge $2$, with the sheet $13$ behind it. The second asked for the sheet $13$, with edge $2$ behind it. Since Monday the porter has had a rule on the wall: change the two, and the sign has turned. So he wrote the first parcel with a plus and the second with a minus, and added them up. The sum was $0$. Both customers would receive nothing, and he had already begun to write them a letter about it.

Oliver thought that this was sad but correct. Things that change places turn the sign, he said, and here an edge and a sheet have changed places. Alice looked at the two slips for a long time. Are they two different parcels, or one parcel that was written down twice?

![Figure 1. The two slips on the table, and the porter on the threads. Nobody knows yet which sign stands between the slips.](figs/01-en.svg)

## A parcel is a row of edges

First one has to say what it means to put two parcels together. Write down the edges of the first, and behind them the edges of the second, and wedge them all.

$$(v_1\wedge\cdots\wedge v_k)\wedge(w_1\wedge\cdots\wedge w_l)=v_1\wedge\cdots\wedge v_k\wedge w_1\wedge\cdots\wedge w_l$$

This is the **wedge product** of two parcels. A parcel with $k$ edges and one with $l$ edges give one with $k+l$. For sums of parcels one takes the sums apart, as with single edges. Brackets do not matter: if three parcels are packed, one may first tie the first two together or first the last two, and in the end the same edges stand in the same row.

But one sheet has many pairs of edges. For example, $e_1\wedge(e_3+e_1)$ is the same sheet as $e_1\wedge e_3$, because $e_1\wedge e_1=0$. Does the product depend on the pair? Put $e_2$ in front:

$$e_2\wedge e_1\wedge(e_3+e_1)=e_2\wedge e_1\wedge e_3+e_2\wedge e_1\wedge e_1=e_2\wedge e_1\wedge e_3$$

Nothing has changed, and it is always so. Keep the first parcel fixed. Then the long row is a rule for the edges of the second. It is fair to each of them, and it gives $0$ for equal ones. Since Tuesday we know that such a rule needs only the label. For the edges of the first parcel the same reason holds.

So the first slip says $e_2\wedge e_1\wedge e_3$, and the second says $e_1\wedge e_3\wedge e_2$. These are two orders of the same three edges, and from Monday we know what an order is worth. Each exchange of two neighbours turns the sign. We only have to count exchanges.

## Threads that cross

Alice counted with pins. She stuck three pins into the table in the order of the first slip, $2,1,3$. Below them she stuck three more in the order of the second slip, $1,3,2$. Then she joined $1$ with $1$, $2$ with $2$ and $3$ with $3$. The thread of edge $2$ crosses the two others. Each crossing is one exchange of two neighbours, so there are two exchanges. The sign turns twice and is what it was.

$$e_2\wedge(e_1\wedge e_3)=(e_1\wedge e_3)\wedge e_2$$

![Figure 2. The threads of the two slips. The edge must pass both edges of the sheet, so there are two crossings.](figs/02-en.svg)

So both customers want the same parcel. Oliver's rule is right for two single edges, for there is one crossing. But an edge that passes a sheet passes two edges, and the second undoes what the first has done. An edge and a sheet may change places for free.

Oliver did not wish to believe this for one case only, and that was when he needed the buttons. If a parcel with $k$ edges changes places with one of $l$ edges, then each thread of the first crosses each thread of the second once. This makes $k\cdot l$ crossings, and the sign is $(-1)^{kl}$.

| Change of places | Crossings | Sign |
|---|---:|:---:|
| edge and edge | $1\cdot1=1$ | − |
| edge and sheet | $1\cdot2=2$ | + |
| sheet and sheet | $2\cdot2=4$ | + |
| edge and box | $1\cdot3=3$ | − |
| sheet and box | $2\cdot3=6$ | + |
| box and box | $3\cdot3=9$ | − |

The last row was the one with the porter. It had taken nine crossings, two rounds of the table and one leg of the chair. The sign turns only if both numbers are odd. A sheet has two edges, so it passes everything without a change.

![Figure 3. Sheet against sheet, and box against box. Count the crossings: four, and nine.](figs/03-en.svg)

::: {.verse}
**Oliver's Threads**

| One thread that has to pass by one
|     Will cross it, and the sign is turned.
| One thread that passes two has done
|     It twice, and nothing's lost or earned.
|
| But three past three is nine, all told,
|     And nine is odd, the sign must go.
| The porter, tied and getting cold,
|     Said he had thought it would be so.
:::

The threads do one more thing. The rack from Tuesday wants the numbers of the edges in rising order. Write $e_{24}$ for $e_2\wedge e_4$, and so on. What is $e_{24}\wedge e_{13}$? In the row $2,4,1,3$ three times a larger number stands before a smaller one: $2$ before $1$, $4$ before $1$, and $4$ before $3$. If one sorts, exactly these pairs must cross. So $e_{24}\wedge e_{13}=-e_{1234}$. And both slips of this morning belong into the place $123$ with a minus: $1$ stands behind $2$ in one, and $2$ behind $3$ in the other. If two parcels share an edge, there is nothing to sort. The same edge comes twice, and the product is $0$.

## A parcel with itself

What happens if somebody wraps a parcel into a second one of the same kind? With an edge it is $0$, that was our wish on Monday. For any mixture $\alpha$ of parcels with an odd number of edges, the crossings give the answer. If $\alpha$ and $\alpha$ change places, the sign must turn, but nobody can see a difference. So $\alpha\wedge\alpha=-\alpha\wedge\alpha$, twice the product is $0$, and the product is $0$. (On the clock with two hours, where $1+1=0$, this last step is not allowed. The product is $0$ there too, but one must look at the pieces. A kind with itself shares its edges and gives $0$, and two different kinds meet twice, with opposite signs.)

With sheets the reason fails, because their sign does not turn. One single sheet $u\wedge v$ does give $0$ with itself, since each edge comes twice. But take the sum of two sheets that have no edge in common, $\omega=e_{12}+e_{34}$. Four pieces come out:

| $\wedge$ | $e_{12}$ | $e_{34}$ |
|---|---|---|
| $e_{12}$ | $0$ | $e_{1234}$ |
| $e_{34}$ | $e_{34}\wedge e_{12}=e_{1234}$ | $0$ |

$$\omega\wedge\omega=2\,e_{1234}$$

If $1+1$ is not $0$, this is not $0$, and so $\omega$ cannot be one single sheet, however one looks for its edges. (On the clock with two hours the square is $0$ and says nothing. The test of tomorrow works there too.) The porter kept such a sum on the shelf with the heading *Sheets*. Alice put a question mark behind the heading.

## The whole store is one algebra

Until now each shelf was a space of its own, and one added sheets to sheets only. Now a product leads from shelf to shelf, and it is practical to have all of them in one. In space the store has $1+3+3+1=8$ kinds, and its vectors are mixtures of all of them, for example $2+e_1-3e_{12}$. This looks as if one added a number, a stick and a carpet. But it is only a list with eight places, and nobody asks a shopping list whether one may add eggs and candles.

This space with its product is the **exterior algebra** $\Lambda V$. An algebra, in this sense, is a space in which one can also multiply, in a way that is fair to both sides. The parcel without edges, the number $1$, changes nothing when one multiplies by it. For $n$ edges the dimension is $2^n$, because each edge comes or stays at home.

![Figure 4. The whole multiplication table for three edges. Grey is 0. Orange means that the sign has turned.](figs/04-en.svg)

In the table one can see that a long parcel times a long parcel is mostly $0$, because there are not enough edges to go round. If the edges together are more than $n$, it is always $0$.

## One product, one answer

Why does anybody need this product? In the afternoon a crate came with three rods, and the slip said *One box*. The rods were $(1,1,0)$, $(0,1,1)$ and $(1,0,-1)$. Do they make a box, or do they lie flat in one plane? One could look for a combination that gives $0$. But one can also wrap them together, and look at the result.

The first two rods give $e_{12}+e_{13}+e_{23}$, by the rule in the cover for each pair of columns. The third rod is $e_1-e_3$. Behind the sheet, $e_1$ fits only to $e_{23}$, and it passes two edges, so we get $+e_{123}$. The piece $-e_3$ fits only to $e_{12}$, is already in its place, and gives $-e_{123}$. Together this is $0$. The rods lie flat, and there is no box. (The third is in fact the first minus the second.)

On Monday we saw that dependent edges give $0$. But if the product is $0$, are the edges surely dependent? Yes. Independent edges can be completed to a basis of the space. In this basis their wedge is one of the places on the rack, and a place on the rack is not $0$. So one product answers the question for good:

$$v_1,\ldots,v_k\ \text{independent}\quad\text{exactly if}\quad v_1\wedge\cdots\wedge v_k\neq0.$$

In numbers: $k$ rows are independent exactly if one of their $k$ by $k$ determinants is not $0$. This also finds the rank of a matrix, the largest number of independent rows. In the crate the determinant of all three rows is $0$. But the first two rows and the first two columns give $1\cdot1-1\cdot0=1$. So two of the rods are independent, and the rank is $2$.

A sheet can be asked about a single rod, too. Does the edge $w=(x,y,z)$ lie in the plane of Tuesday's sheet with the label $1,3,6$? It does if and only if $w$ and the sheet make no box. The product has three pieces, and in the middle one $e_2$ must pass $e_1$ to stand in its place:

$$w\wedge(e_{12}+3e_{13}+6e_{23})=(6x-3y+z)\,e_{123}$$

So the plane has the equation $6x-3y+z=0$, and it came straight out of the label. The rod $(1,3,3)$ gives $6-9+3=0$ and lies in the plane, as it should, for it is the diagonal $u+v$ of the sheet. The rod $(1,1,1)$ gives $4$ and sticks out.

![Figure 5. A rod in the plane of the sheet gives the number 0. A rod that sticks out makes a box, here with the volume 4. The dashed edges are behind.](figs/05-en.svg)

## The road so far

![Figure 6. From two slips to one test.](figs/06-en.svg)

Both customers got the same parcel. The letter to them remained in the porter's drawer, where there are others of its kind. Oliver wound up the thread, which took longer than the calculation.

::: {.verse}
**Three Rods**

| Three rods were sent, "A box," they wrote.
|     We wrapped them up in line.
| The answer was a single note,
|     A nought without a sign.
|
| One need not buy the nails and glue,
|     And need not even try:
| If nought is all that comes in view,
|     Then flat is how they lie.
:::

On Friday morning the lift stood open, and there was no parcel in it, only a label with six numbers: $1,0,0,0,0,1$. The porter put on his spectacles and went to look for the sheet that had lost it. Can one find a sheet again if one has nothing but its label?

## The mathematical secret

> **Wedge product:** there is exactly one product of parcels that is linear in both factors and puts $v_1\wedge\cdots\wedge v_k$ and $w_1\wedge\cdots\wedge w_l$ together in one row. It is associative.
>
> **Change of places:** for $\alpha\in\Lambda^kV$ and $\beta\in\Lambda^lV$ one has $\beta\wedge\alpha=(-1)^{kl}\,\alpha\wedge\beta$. If $k$ is odd, then $\alpha\wedge\alpha=0$.
>
> **Basis parcels:** if $S$ and $T$ share an edge, then $e_S\wedge e_T=0$. If not, $e_S\wedge e_T=(-1)^m\,e_{S\cup T}$, where $m$ counts the pairs with $s$ in $S$, $t$ in $T$ and $s>t$.
>
> **Exterior algebra:** $\Lambda V=\Lambda^0V\oplus\Lambda^1V\oplus\cdots\oplus\Lambda^nV$ has dimension $2^n$.
>
> **Tests:** $v_1,\ldots,v_k$ are independent exactly if $v_1\wedge\cdots\wedge v_k\neq0$. In this case $w$ lies in their span exactly if $w\wedge v_1\wedge\cdots\wedge v_k=0$.

This holds over every field and in finite dimension. The sign $\oplus$ is the direct sum of Chapter 1: each vector of $\Lambda V$ is in one way a sum of one part from each shelf.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Wedge product | Two rows of edges, one behind the other | Make a large parcel out of small ones |
| $(-1)^{kl}$ | Threads that cross on the table | Know the sign when parcels change places |
| $\omega\wedge\omega\neq0$ | A sum of two sheets without a common edge | See that a sum is not one sheet |
| $\Lambda V$ | One store with $2^n$ kinds | Add and multiply all parcels |
| Wedge not $0$ | Three rods that make a box | Test independence with one product |
| $w\wedge\omega=0$ | A rod that lies in the plane | Get the equation of a plane from its label |

## Think about it

1. Write $(e_1+e_4)\wedge e_2\wedge e_3$ with the edges in rising order. How many threads cross?
2. How many kinds of parcels are there for five edges, and how many of them have an even number of edges? Which of them can change places with every other parcel for free?
3. Oliver says: a sheet times itself is $0$, so for each $\omega$ in $\Lambda^2V$ the square is $0$, because $\omega$ is made of sheets. Where is the mistake?

::: {.answers}
**Answers.** 1. $e_{123}+e_{234}$. In the second piece $4$ stands before $2$ and before $3$, so there are two crossings and no change of sign. 2. $2^5=32$ kinds, and half of them, $1+10+5=16$, are even. The even ones can pass everything for free, because $kl$ is even if $k$ is. One odd kind can do it too, the full parcel $e_{12345}$: it has every edge already, so its product with any other edge is $0$ in both orders. 3. In a square of a sum each sheet also meets the others. The squares vanish, but the mixed pieces stay, and each comes twice with the same sign.
:::

## History notes

**Fairy tales and algebra.** William Kingdon Clifford wrote a book of fairy stories for children, "The Little People". He enjoyed children's parties and thought up new ideas to amuse the guests. This he shared with Charles Dodgson, whom the readers of "Alice" call Lewis Carroll. In 1878 he published a paper with the title "Applications of Grassmann's extensive algebra". In it he introduced what are now called Clifford algebras. They generalise the exterior algebra of our tale. He died in the next year, at the age of $33$.

*Source: J. J. O'Connor and E. F. Robertson, "William Kingdon Clifford", MacTutor.*

**From the dust of oblivion.** In 1862 Hermann Grassmann published his theory of extension a second time, in a new form, because the book of 1844 had found almost no readers. In the foreword he wrote that the work might again remain unused "for another seventeen years or even longer", but that the time would come "when it will be brought forth from the dust of oblivion". The new book, too, failed to convince the mathematicians of his own time. He taught at a school in Stettin and studied Sanskrit, and in his lifetime he gained more recognition for the study of languages than for this algebra.

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Günter Grassmann" and "Grassmann: 1862 extract", MacTutor.*
