---
title: A Cart Full of Discs
form: 2
quote: "How many round tiles for one square floor? All of them, madam."
by: "The builder, sending in his estimate"
---

The floor was to be square, and all the tiles on the cart were round. Margaret had ordered it for her summer house. The builder, a small man with a large apron, saw nothing wrong with this. He unloaded his cart and hummed.

Oliver walked round him with the concern of somebody who has understood a mistake before the others. Round tiles leave gaps. In the corners one can see it best: no round tile ever filled a corner. He was thinking of Henry too, who was still sitting at home with his sheet of paper and the districts round the number $0$. Who could make a floor, let alone a list, from pieces that do not fit?

Alice lifted a tile from the heap and looked at the sky through it. These were Topolian tiles. They were as thin as paper, so one could lay them over each other. They came in all sizes. And they had no edge: the rim of a tile did not belong to it. How can one build a square from round things, without cutting, and without a gap?

## Point to a place

The floor was a square without its edge, too. "Point to a place that will stay bare," said the builder, "and I will see if I have a tile."

Oliver pointed into a corner, as near to the tip as he could. It was still a place inside the square, so there was some room round it. The builder found a tile that was small enough, laid it round the place, and it did not stick out. Oliver pointed nearer to the tip. The next tile was smaller. There was no place in the whole square that Oliver could have pointed to in vain.

![Figure 1. The square floor with 1 and with 9 round tiles, and one corner under a magnifying glass. Each tile leaves a gap at the tip, and the next one is smaller.](figs/01-en.svg)

One must be fair to Oliver. With one tile, $79$ parts in a hundred of the floor are covered, and with $9$ tiles $93$. No round tile in the square reaches quite to the tip of a corner. So if one counts a hundred tiles or a thousand, one of them is the nearest to the tip, and beyond it there is a gap. But the builder does not count. He lays *all* tiles that fit into the square, and together they are the square. Each place is on some tile, and no tile sticks out.

The same can be done with a round floor, a star, or two floors at once. **A set is a district if each of its points lies on a tile that stays inside the set.** The point need not be in the middle of the tile. Or, which is the same: a district is a union of tiles. So nobody needs a list of all districts, said Alice, who saw at once whom this would help. Henry can hand over the box of tiles together with this one rule. The box is called a **basis** of the topology, and one often calls it $\mathcal B$.

::: {.verse}
**The Builder at Work**

| My tiles are round, the floor is square,
|     I neither cut nor bend.
| Point to a spot that still is bare:
|     A smaller tile, my friend!
|
| The corner? Choose what place you please,
|     There still is room for one.
| I lay them, creeping on my knees,
|     And never shall be done.
:::

## Which boxes are good boxes?

Oliver wished to have a box of his own, and began to collect lids. The builder shook his head. Not every heap of lids makes a town. If the districts are the unions of the tiles, then the three laws have to come out, and one can see what each of them wants from the box.

The union of districts gives no trouble. Each point brings along the tile that it had. The empty district is the union of no tiles. But the whole town must be a district, so **each point must lie on some tile.** That is the first demand.

The overlap of two districts is the hard one. Take a point $x$ in both. In the first district there is a tile round $x$, and in the second one there is another. In the overlap there must be a tile round $x$ as well, for otherwise the overlap is no district. So this is the second demand: **if a point lies on two tiles, there is a tile round this point that lies in the overlap of the two.**

With round tiles this works. The overlap of two discs has the shape of a lens, and there is no lens in the box. Nobody asks for one. It is enough that each point of the lens has some room there, and so a small round tile. Sometimes even that is too much work. If the smaller of the two tiles lies in the larger one, the smaller one will do.

![Figure 2. Two round tiles that cross. The overlap is not a tile, but round each of its points there is a tile inside.](figs/02-en.svg)

In a finite town one can see best what happens if the second demand fails. Alice drew the houses A, B and C and made two tiles, $\{A,B\}$ and $\{B,C\}$. Each house lies on one. The unions are $\varnothing$, $\{A,B\}$, $\{B,C\}$ and $\{A,B,C\}$, and that is the list for which the shopkeeper sent Oliver back to his ticket: $\{B\}$ is missing. With a third tile $\{B\}$ the box is good.

And why had the tiles no edge? Oliver would have found a proper edge more solid. Let us lay tiles on the road, the piece from $0$ to $1$ and the piece from $1$ to $2$, each with both ends. They share the point $1$ and nothing else. Round $1$ there is no tile that lies in this overlap, for each tile has some length. So the second demand fails, all because of one point at the edge.

![Figure 3. Two pieces with both ends share only the point 1, and no tile fits in there. Two pieces without ends share nothing, or room enough.](figs/03-en.svg)

## Square tiles, and a register that is long enough

The builder had a second box, with square tiles. Oliver supposed that these would make another country, one with corners. But look at a round tile and a point on it. Round the point there is a square tile that lies in the round one. So each round tile is a union of square ones, and each set that can be made of round tiles can be made of square ones. And the other way round, the floor has just shown that each square tile is a union of round ones. So the two boxes give one and the same list of districts.

This is how one compares any two boxes. **If each point of each round tile lies on a square tile that stays inside the round one, then all districts of the round box are districts of the square box too.** For the same list one has to ask the question twice, once in each direction.

![Figure 4. A square tile in a round one, and a round tile in a square one. Both boxes give the same districts.](figs/04-en.svg)

One can also throw tiles away. On the road, all pieces without ends are a good box. Those that are shorter than $1$ are enough, because the large ones are unions of short ones. And one can go further. Keep only the pieces with fractions at both ends. If $x$ lies on a piece from $a$ to $b$, there is a fraction between $a$ and $x$, and another one between $x$ and $b$. The piece between these two is in the small box, and it lies round $x$ and inside the old one. So nothing is lost.

This small box fits into a register, one tile on each line. Write each end as a fraction. First come the pieces in which no number above $1$ is needed for the top or the bottom of these fractions, that is from $-1$ to $0$, from $-1$ to $1$ and from $0$ to $1$. Then come the new ones with no number above $2$, such as the piece from $\frac12$ to $1$, and so on. Each time there are only finitely many. The districts themselves fit into no register, because there is already one of them for each number, all that lies to the right of it, and by Cantor's proof the numbers do not fit. But the tiles do, and that is good news for Henry.

A space with such a register of tiles is called **second countable**. It helps whenever there is too much of something. Suppose that somebody covers the whole road with districts, more than anybody can count. Go through the register, and for each tile that lies in one of his districts keep one such district. All the others can go home, and the road is still covered.

## How many towns are there?

There were $355$ lists for four houses on the shopkeeper's shelf. With tiles one can see how such a number is found. Take for each house the smallest district that it lies in, that is, the overlap of all its districts. In the lane behind the garden these were $\{A,B\}$ for A, $\{B\}$ for B, $\{B,C\}$ for C and $\{D\}$ for D. These four tiles make all ten districts of the lane. And every box for this town must have them, because a tile round A that lies in $\{A,B\}$ can only be $\{A,B\}$.

So to found a town means to give each house its smallest tile. Two rules are enough. The house lies on its own tile. And if B lies on the tile of A, then the tile of B lies in the tile of A, for the tile of A is then a district with B in it, and the tile of B is the smallest of these. With four houses there are $65{,}536$ lists. But for the tile of A one chooses only which of the other three houses come along. That is $8$ choices, and $8\cdot8\cdot8\cdot8=4096$ for all four.

| Houses | Lists | Choices of tiles | Towns |
|---:|---:|---:|---:|
| 1 | 4 | 1 | 1 |
| 2 | 16 | 4 | 4 |
| 3 | 256 | 64 | 29 |
| 4 | 65,536 | 4,096 | 355 |
| 5 | 4,294,967,296 | 1,048,576 | 6,942 |

Not all choices obey the second rule, and a machine has to sort them. With six houses $209{,}527$ towns are left, and with seven $9{,}535{,}241$. Nobody knows a simple formula for these numbers.

## The tiles with one edge

At the bottom of the cart lay a third box, and the builder did not like to speak of it. On these tiles the left end was on the tile and the right end was not: from $0$ to $1$ with $0$, from $2$ to $5$ with $2$, and so on. The box is good. Two such pieces that cross share again a piece of this kind, from the later beginning to the earlier end.

Now compare it with the ordinary box. The piece from $0$ to $1$ without ends is a union of the new tiles: take the one from $\frac12$ to $1$, the one from $\frac13$ to $1$, and so on. So all old districts are districts here too. But there are new ones. The piece from $0$ to $1$ with $0$ is a tile, and with the ordinary tiles it is no district, because $0$ has no room to the left. One says that the new topology is **finer** than the old one, and the old one is **coarser**. The road with these tiles is called the **Sorgenfrey line**.

One edge changes who arrives. The walk $\frac12,\frac13,\frac14$ and so on still converges to $0$. The walk $-\frac12,-\frac13,-\frac14$ and so on does not, for the tile from $0$ to $1$ is a district round $0$, and the walk never sets foot on it. To $0$ one can only come from the right, unless one is there already. A customer from the left had once been invited to dinner on such a floor, said the builder, and he was still on his way.

![Figure 5. A tile with its left end. The walk from the right gets onto it, the walk from the left never does.](figs/05-en.svg)

Such tiles suit all things that count from a certain moment on. A ticket from nine to ten is good at nine and no longer at ten. And whoever has a guess about all towns should try it on the Sorgenfrey line first, because much that is true on the usual road goes wrong there.

A finer list is one with more districts, and the size of the tiles has nothing to do with it. If one puts the lists of this week side by side, one finds a ladder and one list that stands beside it. The table says for some sets whether they are districts.

| The set | Cofinite | Usual | Sorgenfrey | Cocountable |
|---|---|---|---|---|
| $0$ to $1$ without ends | no | yes | yes | no |
| $0$ to $1$ with $0$, without $1$ | no | no | yes | no |
| all numbers without $0$ | yes | yes | yes | yes |
| all numbers without the fractions | no | no | no | yes |
| only $0$ | no | no | no | no |

In the fourth row the cocountable list says yes, because all fractions fit into one register, in the same order as the ends of the tiles.

![Figure 6. Six topologies on the road. An arrow goes from the coarser list to the finer one. There is no arrow between the cocountable list and the usual one or Sorgenfrey's, because each side has a district that the other one lacks.](figs/06-en.svg)

At the bottom is the indiscrete topology, at the top the discrete one, in which even the last row says yes. The finer a list, the more its districts can tell apart, and the harder it is for a walk to arrive. Alice looked for a pair of lists in her notebook that stood side by side like the last two columns, and found one on three houses: $\varnothing,\{A\},\{A,B,C\}$ and $\varnothing,\{B\},\{A,B,C\}$. Neither has all that the other one has.

## The road so far

![Figure 7. From the cart to the ladder.](figs/07-en.svg)

In the evening the floor was finished, for in this country a builder may lay all his tiles at once. The builder loaded the boxes and drove off. He got as far as the bend.

::: {.verse}
**The Third Box**

| "The left edge on, the right edge off,"
|     The builder told his cart.
| The wheels replied with half a cough
|     And tried to come apart.
|
| A step, a crack, and all his store
|     Lay scattered in the lane.
| How does one ever make a floor
|     From scraps? He asked in vain.
:::

It was a sad heap. There were half tiles and strips, and long pieces that went on for ever on one side. They obeyed no demand, neither the first nor the second. Oliver picked up a few and held them together. What can one build from any heap of scraps?

## The mathematical secret

> **Basis:** a family $\mathcal B$ of subsets of $X$ is a basis of a topology if (1) each $x\in X$ lies in some $B\in\mathcal B$, and (2) for $x\in B_1\cap B_2$ with $B_1,B_2\in\mathcal B$ there is a $B_3\in\mathcal B$ with $x\in B_3\subseteq B_1\cap B_2$.
>
> **Its topology:** $U$ is open if for each $x\in U$ there is a $B\in\mathcal B$ with $x\in B\subseteq U$. These sets are exactly the unions of members of $\mathcal B$.
>
> **Comparing:** let $\mathcal B$ and $\mathcal B'$ be bases of $\mathcal T$ and $\mathcal T'$. Then $\mathcal T'$ is finer than $\mathcal T$, that is $\mathcal T\subseteq\mathcal T'$, exactly when for each $B\in\mathcal B$ and $x\in B$ there is a $B'\in\mathcal B'$ with $x\in B'\subseteq B$.
>
> **Examples:** open discs, or open squares, for the plane. Intervals $(a,b)$ with $a<b$ for the line, and those with rational $a,b$ are a countable basis. Intervals $[a,b)$ for the Sorgenfrey line $\mathbb R_\ell$, which is strictly finer. The sets $\{x\}$ for a discrete space.
>
> **Finite spaces:** the smallest open sets $U_x$ are a basis, and each basis has all of them in it.

The numbers from $a$ to $b$ are written $(a,b)$ without the ends and $[a,b)$ with $a$ only. A rational number is a fraction of whole numbers. $B_3$ may be one of the sets $B_1$ and $B_2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Basis | A cart with tiles, and one rule | To hand over a list that nobody can finish |
| Second demand | A small disc in a lens | So that the overlap of two districts is one |
| Two boxes, one topology | Round in square, square in round | To choose the tiles that one likes |
| Second countable | Fractions at both ends | To keep a register of districts from far too many |
| Smallest district $U_x$ | One tile for each house | To count finite towns |
| Finer | Tiles with one edge | To compare two lists on the same points |

## Think about it

1. On the road, are the pieces without ends whose length is exactly $1$ a good box? Look at the pieces from $0$ to $1$ and from $\frac12$ to $\frac32$.
2. Allow pieces with both ends, and in addition each single point as a tile, "from $a$ to $a$". Is the box good now? Which topology does it give?
3. A town with three houses has the smallest tiles $\{A\}$ for A, $\{A,B\}$ for B and $\{A,B,C\}$ for C. How many districts has it?

::: {.answers}
**Answers.** 1. No. The two pieces share the piece from $\frac12$ to $1$, and no tile of length $1$ fits into it. 2. Yes. If a point lies on two tiles, the point itself is a tile in the overlap. Then each point is a district, and so is each set, as a union of points. It is the discrete topology, and the longer pieces were not needed. 3. Four: $\varnothing$, $\{A\}$, $\{A,B\}$ and $\{A,B,C\}$. All unions of the tiles are again tiles, because each tile lies in the next one.
:::

## History notes

**Four million a second.** In 2002 Gunnar Brinkmann and Brendan McKay published a paper with the title "Posets on up to 16 Points". A poset is a set with an order in which not all things need to be comparable. A finite town in which no two houses have quite the same districts is the same as a poset. Their program listed more than four million different ones each second. From these lists they could work out the number of topologies on $17$ and on $18$ points. The last number has $36$ digits. A register of all these towns would be of no use to anybody. But each of them, like Margaret's lane, is handed over with one small tile for each house.

*Source: G. Brinkmann and B. D. McKay, "Posets on up to 16 Points", Order 19 (2002), and The On-Line Encyclopedia of Integer Sequences, A000798.*
