---
title: Which Pair Made This Table?
form: 2
quote: "Found: one glove. It fits either hand, but neither of them well."
by: "A card in the window of a tram office"
---

A lost ticket may not be thrown away. Somewhere in the Works lie bolts and nuts that have been introduced to each other and are now waiting in vain. So next morning a notice hung on the counter: FOUND, ONE TICKET. THE OWNER WILL PLEASE DESCRIBE THE TWO BAGS. The ticket itself lay under the clerk's hand, where nobody could see it.

$$\begin{pmatrix}2&4\\3&6\end{pmatrix}$$

By noon four cards had come in, from four people who had never met.

| Card | Left bag | Right bag | The ticket of this pair |
|---:|---|---|---|
| 1 | $(2,3)$ | $(1,2)$ | $2,4$ over $3,6$ |
| 2 | $(4,6)$ | $(\tfrac12,1)$ | $2,4$ over $3,6$ |
| 3 | $(2,6)$ | $(1,2)$ | $2,4$ over $6,12$ |
| 4 | $(-2,-3)$ | $(-1,-2)$ | $2,4$ over $3,6$ |

Three of them had described the bags correctly, and each had described different bags. The clerk had foreseen thieves, but not this.

## The rows give it away

Alice was not surprised. A number may cross the counter, and cards 1, 2 and 4 differ only by a number that has crossed: a $2$ on card 2, a $-1$ on card 4. What she wanted to know was how one gets from the ticket to a pair without waiting for the post.

Each row of a ticket is the right bag, multiplied by one entry of the left bag. So the rows of a ticket are all multiples of one list. Here they are $(2,4)$ and $(3,6)$, which is $2$ times $(1,2)$ and $3$ times $(1,2)$. Put the list $(1,2)$ into the right bag and the numbers $2$ and $3$ into the left one, and there is card 1.

![Figure 1. The right bag stands above the table and the left bag beside it. Each row is the right bag times one number.](figs/01-en.svg)

The same thing can be seen without looking for the list. Take two rows and two columns. They meet in four squares, and one multiplies crosswise. For the lost ticket this gives $2\cdot6=12$ and $4\cdot3=12$. If a pair $\mathbf v$, $\mathbf w$ made the table, the two products must agree, because both consist of the same four numbers:

$$(v_1w_1)(v_2w_2)=(v_1w_2)(v_2w_1)$$

We call this the **cross check**. A larger table has many cross checks, one for each choice of two rows and two columns, and a ticket passes them all.

Does it work the other way round? If a table passes all its cross checks, is it a ticket? If all its squares are $0$, two empty bags will do. Otherwise there is a square that is not $0$. Say it is the $2$ in the corner of the lost ticket. Its row is $(2,4)$, so the entry on the right is $2$ times the entry on the left. The cross check says $2\cdot6=4\cdot3$. Divided by $2$, this is $6=2\cdot3$, so in the second row, too, the right entry is $2$ times the left one. In a larger table the same calculation works for each row and each column. All rows are multiples of the row that one started with, and that is a ticket.

## The ticket that no pair has made

In the afternoon a second lost ticket was handed in. It had been found under the scales.

$$\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

This time the clerk did not write a notice. The cross check gives $1\cdot1=1$ and $0\cdot0=0$. So no pair of bags in the world has this ticket, whatever its owner may say. It is the sum of two tickets, as we saw in tale 11.1: an iron bolt with a round nut, and a brass bolt with a square one.

But which two pairs were they? Oliver tried a few on squared paper, with half bolts and with bolts that are owed, and he found another two:

$$\tfrac12\begin{pmatrix}1&1\\1&1\end{pmatrix}+\tfrac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

The first table is the ticket of $(1,1)$ with $(1,1)$, the second one of $(1,-1)$ with $(1,-1)$. So here one cannot even say which pairs were added, not even up to a number that crosses. Only how many are needed is certain: one is not enough, and two are.

![Figure 2. Two sums with the same result. The table does not remember which pairs it was made of.](figs/02-en.svg)

## Six squares

How much room is there for tables? Let the left bag hold two kinds of bolts, and the right bag three kinds of nuts. Oliver laid the two lists side by side and counted $2+3=5$ numbers. But the clerk's table has two rows and three columns, and in the course of a day, when tickets are added, any six numbers may come to stand in it.

There are six tickets that come from one single bolt and one single nut. Each of them has a $1$ in one square and $0$ in the others. Each table is a sum of these six with numbers before them, and the numbers are simply the ones in the squares. So the six are a basis, and the space of tables has dimension $2\cdot3=6$.

![Figure 3. Above, the two bags side by side: five numbers. Below, the six tickets of single things: a basis with six members.](figs/03-en.svg)

Nothing changes if the bags hold something else than lists. Let $\mathbf e_1,\mathbf e_2$ be a basis on the left and $\mathbf f_1,\mathbf f_2,\mathbf f_3$ a basis on the right. The rules of the counter take each pair apart into the six tickets $\mathbf e_i\otimes\mathbf f_j$. And none of the six can be missed. Take the rule that multiplies coordinate $2$ of the left bag by coordinate $3$ of the right bag. It is bilinear, so by the promise on the wall it is a linear rule on tables that answers with one number. In the Works such a rule is called a gauge, and this gauge reads just one square. On $\mathbf e_2\otimes\mathbf f_3$ it shows $1$, and on the other five it shows $0$. If $\mathbf e_2\otimes\mathbf f_3$ were a combination of the other five, the gauge would have to show $0$ there as well. In general, sizes $m$ and $n$ give size $mn$.

It works for endless shelves too. Let the left bag hold a polynomial in $x$ and the right bag a polynomial in $y$. The pairs $x^a\otimes y^b$ are a basis, one for each square of a table that never ends. Each order fills finitely many squares, and the order $2\,x\otimes y^3+x^2\otimes1$ is nothing else than the polynomial $2xy^3+x^2$ in two letters.

::: {.verse}
**Lost Property**

| I found a ticket on the floor
|     And thought of thieves and tricks.
| The upper row said two and four,
|     The lower, three and six.
|
| Three owners wrote, and each was right,
|     Though no two wrote the same.
| I cannot give it back tonight:
|     Whose is it? There's no name.
:::

## Taking off one pair at a time

The clerk keeps the sum of each day on one sheet. He is a tidy man, and he likes to know how few pairs could have made it. Yesterday's sheet had two rows and three columns:

$$\begin{pmatrix}2&4&6\\1&5&3\end{pmatrix}$$

It is no ticket, because $2\cdot5=10$ and $4\cdot1=4$. But perhaps it is a ticket and a remainder. Start at a square that is not $0$, here the $2$ in the corner. Its row, divided by this $2$, is $(1,2,3)$, and that goes into the right bag. Its column is $(2,1)$, and that goes into the left bag. The ticket of this pair has the same first row and the same first column as the sheet. Take it off:

$$\begin{pmatrix}2&4&6\\1&5&3\end{pmatrix}-\begin{pmatrix}2&4&6\\1&2&3\end{pmatrix}=\begin{pmatrix}0&0&0\\0&3&0\end{pmatrix}$$

The remainder is the ticket of $(0,1)$ with $(0,3,0)$. So two pairs are enough, and one is not.

![Figure 4. The sheet of the day, taken apart into two tickets.](figs/04-en.svg)

The smallest number of pairs is called the **tensor rank**. If a table is the sum of $r$ tickets, then each of its rows is a combination of the $r$ right bags. So the rows span a space of dimension at most $r$. The other way round, if the rows span a space of dimension $r$, choose $r$ lists as a basis there. Each row is a combination of these lists, and that is the same as a sum of $r$ tickets. The smallest number of pairs is the rank of the table, in the sense in which each plate has a rank.

This tells us something about the rank as well. "The smallest number of pairs" does not mention any coordinates. If somebody chooses another basis on the left or on the right, the numbers in the table change, but the rank does not.

## A third tray

On Fridays a third tray is put on the counter, for bolt, nut and washer. The order of the trays does not matter much: if left and right change places, the table is turned over, rows to columns. Nor does it matter whether the bolt meets the nut first and the washer later. A tray with two compartments gives two tables, one beside the other. But with three trays the table itself becomes a box, with numbers in layers.

Let there be two kinds of bolts, two kinds of nuts and two kinds of washers. That makes $2\cdot2\cdot2=8$ places. We look at the box that has a $1$ at three of them: bolt $2$ with nut $1$ and washer $1$, bolt $1$ with nut $2$ and washer $1$, and bolt $1$ with nut $1$ and washer $2$. So there is a $1$ where exactly one tray gives its second thing, and a $0$ at the other five places.

![Figure 5. Left, the box with three ones. The layer in front belongs to bolt 1, the layer behind to bolt 2. Right, a box made of two triples, as explained below.](figs/05-en.svg)

The box on the left is the sum of three triples, one for each $1$. Two are not enough; we take that on trust, and the proof can be found in books on tensors. But now look at what the clerk can do with two. He takes the triple in which each of the three bags is $(1,\tfrac1{10})$, subtracts the triple in which each bag is $(1,0)$, and multiplies everything by $10$. In the first triple the place of bolt $1$, nut $2$ and washer $1$ has the number $1\cdot\tfrac1{10}\cdot1$, and each second thing brings another factor $\tfrac1{10}$. The other triple has a single $1$, at the place of bolt $1$, nut $1$ and washer $1$. This makes:

| Second thing taken from | Places | Should be | Is |
|---|:---:|:---:|:---:|
| No tray | 1 | $0$ | $10\cdot(1-1)=0$ |
| One tray | 3 | $1$ | $10\cdot\tfrac1{10}=1$ |
| Two trays | 3 | $0$ | $10\cdot\tfrac1{100}=\tfrac1{10}$ |
| Three trays | 1 | $0$ | $10\cdot\tfrac1{1000}=\tfrac1{100}$ |

With $\tfrac1{1000}$ in place of $\tfrac1{10}$, and $1000$ in place of $10$, no place is wrong by more than $\tfrac1{1000}$. So two triples come as near to the box as one likes, and yet they never reach it.

A flat table does not do this. If tables made of one pair come nearer and nearer to a table, their cross checks stay $0$ all the way, and so the table at the end passes them too. For tables made of $r$ pairs, take the determinants of all square pieces with $r+1$ rows and columns. They are $0$ exactly when the rank is at most $r$. A determinant is made of its entries by multiplying and adding only, so it is $0$ at the end as well.

For a flat table the rank is found by clearing rows. For boxes no quick method is known that always works. J. Håstad proved in 1990 that the question is NP-hard: a quick method for it would also give quick methods for many other famous problems, and nobody has found one for any of them. We take this on trust. The clerk serves three trays on Fridays only.

## The road so far

![Figure 6. The road of this tale.](figs/06-en.svg)

On Saturday two parcels came down from the department of dials, without any bags. In one parcel was a hand that is back at its place after four beats, and in the other a hand that is back after three. The note said "Please couple." The clerk looked at his two trays. What is the ticket of two machines?

## The mathematical secret

> Let $\mathbf e_1,\dots,\mathbf e_m$ be a basis of $V$ and $\mathbf f_1,\dots,\mathbf f_n$ a basis of $W$, over a field $F$.
>
> **Basis:** the $mn$ tensors $\mathbf e_i\otimes\mathbf f_j$ are a basis of $V\otimes W$. So $\dim(V\otimes W)=\dim V\cdot\dim W$. Infinite bases give a basis of $V\otimes W$ in the same way.
>
> **Tables:** each tensor $\sum t_{ij}\,\mathbf e_i\otimes\mathbf f_j$ is a table $(t_{ij})$, and $\mathbf v\otimes\mathbf w$ is the table $\mathbf v\mathbf w^{\mathsf T}$ of all products.
>
> **Tensor rank:** the least number of pure tensors whose sum is $t$. For two factors it is the rank of the table, in any two bases.
>
> **Cross checks:** a tensor $t\ne0$ is pure exactly when $t_{ij}t_{kl}=t_{il}t_{kj}$ for all rows $i,k$ and columns $j,l$.
>
> **Natural matches:** $V\otimes W\cong W\otimes V$, $(U\otimes V)\otimes W\cong U\otimes(V\otimes W)$, and $(V_1\oplus V_2)\otimes W\cong(V_1\otimes W)\oplus(V_2\otimes W)$.

How to read the signs: $\cong$ means that an isomorphism matches the two spaces, here the one that sends each pair to the same pair in the other order or grouping. In $\mathbf v\mathbf w^{\mathsf T}$ a column stands on the left and a row on the right, so that the product is a table and not a number. In the cross check for the lost ticket, $t_{11}t_{22}=t_{12}t_{21}$ says $2\cdot6=4\cdot3$. The sign $\oplus$ is the tray with two compartments.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rows of a ticket | All are multiples of one list | Find a pair |
| Cross check | Two rows, two columns, multiply crosswise | See at once that there is no pair |
| Basis | One square with a $1$ | Dimension $mn$, not $m+n$ |
| Tensor rank | Take off one pair after the other | The least number of pairs |
| No basis needed | "The smallest number of pairs" | Rank is the same in all coordinates |
| Three trays | The box on Friday | Know where the easy part ends |

## Think about it

1. Find a pair for the table with the rows $(3,1)$, $(6,2)$ and $(12,4)$.
2. Is the table with the rows $(1,1)$ and $(1,2)$ a ticket? If not, write it as a sum of two.
3. Three trays have room for $2$, $3$ and $4$ kinds of things. What is the dimension of the space of boxes?

::: {.answers}
**Answers.** 1. All rows are multiples of $(3,1)$, with the numbers $1,2,4$. So $(1,2,4)$ with $(3,1)$ is one pair. 2. No, because $1\cdot2=2$ and $1\cdot1=1$. One way is $(1,1)\otimes(1,1)+(0,1)\otimes(0,1)$. There are others. 3. There is one basis box for each choice of three things, so $2\cdot3\cdot4=24$.
:::

## History notes

**Five numbers and nine.** Gibbs called two vectors that are written side by side a dyad, and a sum of dyads a dyadic. In his printed notes for students he compares the two for vectors in space. A single dyad, he says, needs five independent scalars, and a dyadic needs nine. Our cross checks explain the two numbers. Two bags with three entries each hold six numbers, and one of them is lost, because a factor may cross the counter. A table of three by three has nine squares.

*Source: J. W. Gibbs, "Elements of Vector Analysis", Nos. 107 and 114, in The Scientific Papers of J. Willard Gibbs, vol. 2, 1906.*

**The clerk's question as a title.** In 1927 Frank L. Hitchcock published a paper with the title "The Expression of a Tensor or a Polyadic as a Sum of Products". A polyadic is what the clerk has on his counter on Fridays, with three trays or more. To write a tensor as a sum of products, and to ask how many products are needed, is the subject of our tale. The paper is still used: Crossref, a register in which publishers list their papers, counts more than a thousand later works that refer to it.

*Source: F. L. Hitchcock, Journal of Mathematics and Physics 6 (1927), 164-189, title and count of citations in the Crossref register.*
