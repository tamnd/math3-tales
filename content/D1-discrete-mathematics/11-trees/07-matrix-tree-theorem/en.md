---
title: The Machine That Counts Trees
form: 2
quote: "I ask for one number, and they bring me forty-nine of them on wheels."
by: "The mayor of Eld, when the machine came in"
---

It cost nothing to say, so the mayors had said it: each net that can hang under the eleven bridges shall shine for one evening, so that no bridge feels forgotten. Dallisk, who would have to hang the cables, asked only for how many evenings she should pack her supper.

Oliver counted. He drew each net on a card, piled up the cards, and there were 139. To be safe he did it again with new cards, and there were 151. The third pile had 144. A net that has been forgotten leaves no gap in a pile, and a net that has been drawn twice looks perfectly honest. So now he had three numbers, and he did not know if even one of them was right.

The telegrams of tale 11.6 could not help him. They count the nets if a cable may hang between any two islands, and here it may hang only under a bridge. The bridges go from Arn to Bor, Arn to Dun, Bor to Cal, Bor to Dun, Bor to Eld, Cal to Eld, Cal to Fyr, Cal to Gor, Dun to Eld, Eld to Fyr and Fyr to Gor. This list is the graph, and the drawing does not matter.

![Figure 1. The seven islands and the eleven bridges. Beside each island stands the number of its bridges.](figs/01-en.svg)

Then Professor Abel had his machine brought over on a barrow. It is a wooden frame with seven rows of seven wheels, and each wheel shows a number. It has a crank on the side. "It does not want to see any cards," he said. "It wants the map as a table."

## The map becomes a table

We try it first where we know the answer. Take only Arn, Bor, Dun and Eld with the five bridges between them. A net needs three cables. In tale 11.3 we chose three bridges out of five in ten ways, and two of these choices close a ring. So there are $8$ nets, and the machine ought to say eight.

Each island gets a row and a column. Where its own row and its own column meet, we write how many bridges it has. In all other places stands $-1$ if there is a bridge between the two islands, and $0$ if there is none.

| | Arn | Bor | Dun | Eld |
|---|---:|---:|---:|---:|
| **Arn** | 2 | -1 | -1 | 0 |
| **Bor** | -1 | 3 | -1 | -1 |
| **Dun** | -1 | -1 | 3 | -1 |
| **Eld** | 0 | -1 | -1 | 2 |

This table is called the **Laplace matrix** of the graph. In A1, tale 9.3, it told how water flows between basins, and here it will count. Each row adds up to zero, because each bridge of an island is counted once in the number of its bridges and once as $-1$.

To each square table belongs one number, its **determinant**. We know it from A1, Chapter 7, and from there we take three rules without proving them again. *One may add a multiple of one row to another row, and the determinant stays the same. If there are only zeros below the first number of the first column, the determinant is this first number times the determinant of what is left without the first row and the first column. If a whole row is zero, the determinant is zero.* For two rows $\begin{pmatrix}a&b\\c&d\end{pmatrix}$ it is $ad-bc$.

Oliver set all sixteen wheels, Alice turned the crank, and the machine showed 0.

It could not do anything else. The table says the same across and down, so each column adds up to zero as well. If one adds all the other rows to the last one, the last row is all zeros. This happens with every map. The whole table has nothing to say about nets.

## One island goes

But the last row was not needed anyway, for it follows from the others. So we strike out one island, for example Eld, with its row *and* its column. Is everything about Eld lost then? No. The row of Bor still says 3, but only two bridges are left in it. The third one must go to the island that is missing.

![Figure 2. Left the four islands. Right their table, with the row and the column of Eld struck out.](figs/02-en.svg)

Now Alice turned slowly, so that one could follow with a pencil. Half of the first row was added to the second and to the third row.

$$\begin{pmatrix}2&-1&-1\\-1&3&-1\\-1&-1&3\end{pmatrix}\ \to\ \begin{pmatrix}2&-1&-1\\0&\frac52&-\frac32\\0&-\frac32&\frac52\end{pmatrix}$$

Below the 2 there are only zeros. So the determinant is

$$2\cdot\left(\frac52\cdot\frac52-\frac32\cdot\frac32\right)=2\cdot\left(\frac{25}4-\frac94\right)=2\cdot 4=8.$$

Eight! And eight came out again when they struck out Arn, Bor or Dun in the place of Eld. That made them curious, and they gave the machine more small maps.

![Figure 3. Five small maps. Below each one stands the determinant after one island has been struck out.](figs/03-en.svg)

| Map | Table without one island | Determinant | Nets |
|---|---|---:|---|
| Ring of three | 2, 2 and all else $-1$ | 3 | one of three cables is missing |
| Ring of four | 2, 2, 2 | 4 | one of four cables is missing |
| Five bridges | 2, 3, 3 | 8 | ten choices less two rings |
| All six bridges | 3, 3, 3 | 16 | as in tale 11.6 |
| Two separate pairs | 1, 1, 1 | 0 | none, the map is in two parts |

(The second column gives only the numbers on the diagonal from the upper left to the lower right corner.)

::: {.verse}
**How to Fill the Wheels**

| The bridges of an isle go where
|     Its row and column meet.
| A minus one stands for each bridge,
|     And zeros fill the sheet.

| Strike out one island, row and all,
|     And column. What remains
| Will give the number of the nets
|     The map of isles contains.
:::

It fits five times. But five maps that fit are no reason. Why should a machine that only adds up rows know anything about cables?

## A bridge is closed, a bridge is pulled tight

Take one bridge at the struck island, for example the one from Bor to Eld, and ask each of the eight nets if it has a cable there.

*The nets without it.* We close the bridge. Then Arn, Bor and Dun form a ring, and Eld hangs on Dun alone. The ring must be open in one of three places. That makes $3$ nets.

*The nets with it.* In these nets Bor and Eld are always joined. So we may pull this cable tight, until the two islands bump into each other and are one island. Now there are three islands and four bridges, and two of the bridges go from Dun to the new island. A net needs two cables here. There are six ways to choose two bridges out of four, and only the two bridges side by side would close a ring. That makes $5$ nets. And each of them, with the tight cable added, is one of the nets that we are looking for.

![Figure 4. The eight nets are split. In the middle the bridge from Bor to Eld is closed, on the right it is pulled tight. Below each map stands its table without Eld.](figs/04-en.svg)

So $8=3+5$. Now look at what happens in the table. Eld is struck out. If the bridge is closed, a single number changes: the 3 of Bor becomes a 2. If the bridge is pulled tight, Bor sits on the struck island, so its row and its column are struck out as well. And for determinants there is a rule, also from A1, Chapter 7: *if a number on the diagonal is made smaller by 1, the determinant gets smaller by the determinant of the table without this row and this column.* Here it says

$$\det\begin{pmatrix}2&-1&-1\\-1&3&-1\\-1&-1&3\end{pmatrix}=\det\begin{pmatrix}2&-1&-1\\-1&2&-1\\-1&-1&3\end{pmatrix}+\det\begin{pmatrix}2&-1\\-1&3\end{pmatrix},$$

and this is again $8=3+5$. The nets and the determinant are split in the same way.

With each of the two smaller maps one can do it again, and again after that. (If there are $k$ bridges side by side between two islands, their table has $-k$. If a bridge leads from an island to itself after the pulling, no net can use it, and we forget it.) Each time the map has one bridge less or one island less, so it comes to an end. What does the end look like?

- Only two islands are left, with $k$ bridges between them. Then there are $k$ nets, and the table without one island is the single number $k$.
- There are more islands, but the struck island has no bridge any more. Then there is no net. And in the table no row has a bridge to the missing island, so each row adds up to zero, and the determinant is 0.

At the end the two numbers are equal, and on the way they are split and added in the same way. So they are equal for every map. We have never asked which island was struck out, so each one gives the same number. This is the **matrix-tree theorem**.

::: {.verse}
**Eight Is Three and Five**

| Ask every net about one bridge:
|     Does it hang there or not?
| Count those that don't, count those that do,
|     And you have got the lot.
:::

## Forty-nine wheels

Now the machine got the big map. Again they struck out Eld. The order of the six others is free, if the rows and the columns have the same order. Alice took Arn, Gor, Dun, Fyr, Bor, Cal, since that puts many zeros at the beginning. Four turns of the crank were enough:

| This row | times | was added to |
|---|---:|---|
| Arn | $\frac12$ | Dun and Bor |
| Gor | $\frac12$ | Fyr and Cal |
| Dun | $\frac35$ | Bor |
| Fyr | $\frac35$ | Cal |

![Figure 5. The table without Eld, before and after the four turns.](figs/05-en.svg)

In the first four columns there are now only zeros below the diagonal. So one takes the four numbers there, and then the small table of Bor and Cal:

$$\begin{gathered}2\cdot2\cdot\frac52\cdot\frac52=25,\qquad \frac{13}5\cdot\frac{13}5-1=\frac{169}{25}-\frac{25}{25}=\frac{144}{25},\\25\cdot\frac{144}{25}=144.\end{gathered}$$

There are $144$ nets, and the third pile was right. With this we can also keep a promise from tale 11.3. Six bridges out of eleven can be chosen in $462$ ways. Of these, $144$ are nets, and with the other $462-144=318$ somebody stays dark.

And the pile of cards? For our islands it was only a nuisance. For a thousand islands with a bridge between any two there are $1000^{998}$ nets, by the formula of Cayley, and nobody could draw them. The table has a thousand rows. To clear it takes about $1000^3$ small sums, and a computer can do that.

## The road so far

![Figure 6. The way of this tale.](figs/06-en.svg)

Dallisk wrote *144 evenings* into her book and added, without looking up, what she charges for one. The mayors read it. Then they found that the cheapest net had been very fair to everybody so far, and that it could stay where it was.

The machine went back on its barrow. In the workshop there are only peas, sticks and a map that nobody has seen before. How much of all this will you find again there, if nobody tells you the answer first?

## The mathematical secret

> Let $G$ be a graph with the vertices $1,\dots,n$, where $n\ge 2$. Its **Laplace matrix** is $L=D-A$. Here $D$ has the degrees of the vertices on the diagonal and zeros elsewhere, and $A$ is the adjacency matrix, with a 1 for two adjacent vertices and a 0 otherwise. So
> $$L_{vv}=\deg v,\qquad L_{uv}=-1\ \text{if } uv \text{ is an edge},\qquad L_{uv}=0\ \text{otherwise}.$$
> Each row of $L$ adds up to 0, so $\det L=0$.
>
> **Matrix-tree theorem.** Let $L_v$ be the matrix that is left if the row and the column of $v$ are struck out of $L$. Then for each vertex $v$
> $$\tau(G)=\det L_v,$$
> where $\tau(G)$ is the number of spanning trees of $G$.
>
> In particular, $\det L_v=0$ if and only if $G$ is not connected.
>
> **The reason.** For each edge $e$ we have $\tau(G)=\tau(G-e)+\tau(G/e)$. Here $G-e$ is the graph without $e$, and in $G/e$ the two ends of $e$ have become one vertex. The determinant is split in the same way.

Read $\tau(G)$ as "tau of $G$". $G/e$ can have several edges between the same two vertices. If there are $k$ of them, the matrix has $-k$ there. The word "tree" stands for the spanning trees, the nets of our story.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Laplace matrix | Seven rows of wheels | Turns a map into numbers |
| All rows | The machine shows 0 | One island is too many |
| Strike out one island | The row of Bor still knows three bridges | Its determinant counts the nets |
| Close or pull tight | Eight is three and five | The reason for the theorem |
| Clear the rows | Four turns of the crank | Counts without drawing |
| Zero | Two separate pairs | Tells that the map is in parts |

## Think about it

1. Arn, Bor and Dun lie in a row, with one bridge from Arn to Bor and one from Bor to Dun. What comes out if Bor is struck out, and what if Arn is? Why must it be so?
2. Why does one not take a simpler table that has only a 1 for each bridge and a 0 everywhere else? Try it on the row of the first question.
3. For a new map the machine shows 1. What does the map look like?

::: {.answers}
**Answers.**

1. Without Bor the table is $\begin{pmatrix}1&0\\0&1\end{pmatrix}$, and $1\cdot1-0=1$. Without Arn it is $\begin{pmatrix}2&-1\\-1&1\end{pmatrix}$, and $2\cdot1-1=1$. The map is a tree already, so it has only one net, itself.
2. If Bor is struck out, only zeros are left, for there is no bridge between Arn and Dun. The determinant is 0, but there is a net. The numbers on the diagonal are needed: they keep the bridges to the struck island.
3. There is exactly one net. So the map hangs together. It has no ring, for a ring can be opened in several places, and each place gives another net. The map is itself a tree.
:::

## History notes

**A student of electric wires.** Gustav Kirchhoff was born in Königsberg and studied there. In 1845 he found laws for the electric current in a network of wires that meet at nodes. With these laws one gets the currents from a system of equations. Two years later, in 1847, he published a paper on solving these equations, and it holds the formula that counts the spanning trees. Today the theorem is also called by his name.

*Source: MacTutor History of Mathematics, "Gustav Robert Kirchhoff", mathshistory.st-andrews.ac.uk/Biographies/Kirchhoff; Eric W. Weisstein, "Matrix Tree Theorem", mathworld.wolfram.com/MatrixTreeTheorem.html; M. J. Kozdron, L. M. Richards, D. W. Stroock, arxiv.org/abs/1306.2059, opened on 31 December 2026.*

**Chance chooses a tree.** In 1847, when Kirchhoff wrote, the algebra of matrices had hardly begun. In 1996 David Wilson came to the same trees from another side. He gave a method that chooses a spanning tree of a graph by chance, so that each one is equally likely, and it does not need to know how many there are. Michael Kozdron, Larissa Richards and Daniel Stroock have shown that one can go back from his method to the formula of Kirchhoff. If all trees are equally likely, their number is 1 divided by the chance of a single one.

*Source: M. J. Kozdron, L. M. Richards, D. W. Stroock, "Determinants, their applications to Markov processes, and a random walk proof of Kirchhoff's matrix tree theorem", arxiv.org/abs/1306.2059, opened on 31 December 2026.*
