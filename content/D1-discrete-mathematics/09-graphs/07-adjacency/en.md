---
title: Two Ways to Keep a Map
form: 2
quote: "I was a map of a thousand islands. They have folded me, and now I am a tent."
by: "A large sheet of paper on the harbour wall"
---

The pigeons were to have the room under the roof, and the map room was to have the cupboard under the stairs. So the council had decided, by five votes to four. The map clerk went to look at her new room, and she could do this only from outside, for with her in it there was no place left to look at.

Drawings take up room. They had also lost her trust since the cat had slept on one. So no drawing would move, and what went into the cupboard had to be paper with writing on it, as little as possible. But people would still come to the window in the door and ask their questions. How does one write a map down so that it takes little room and answers quickly?

Oliver knew a way at once. Alice knew another. The map clerk gave them one hour and the five outer islands.

## The table and the cards

They all knew the map by heart. There are five dots, $a,b,c,d,e$, for Allisk, Borrisk, Cattisk, Dunnisk and Emmisk, and five lines, $ab,ac,bc,cd,de$. Where the dots stand does not matter, and so nobody wrote it down.

Oliver ruled a table. Each island got a row and a column. Into the cell in row $u$ and column $v$ he wrote $1$ if $u$ and $v$ are joined, and $0$ if they are not. This is the **adjacency matrix** of the graph. Adjacent means joined, and a matrix is a table of numbers. Its name is $A$, and $A_{ac}=1$ says: in row $a$ and column $c$ stands a $1$.

Alice took five cards. On each she wrote the name of an island and below it the islands that are joined to it. These are the **adjacency lists** of the graph, one list for each dot.

![Figure 1. One map, kept in two ways. On the left Oliver's table, on the right Alice's cards.](figs/01-en.svg)

You can check both without a drawing. No island is joined to itself, so $0$ stands in each cell from the top left corner to the bottom right one, on the **diagonal**. A bridge $ac$ is also a bridge $ca$, so the table is its own mirror image in this diagonal. One says that it is **symmetric**. If you add up a row, you get the degree of its island, for each $1$ in it is a neighbour. On the cards the degree is the number of names below the line.

Each bridge stands in the table twice, and it stands on two cards. So there are ten ones in the table and ten names on the cards, twice the number of lines. This is the handshake lemma of Chapter 9.3 in ink.

## Questions at the window

To see whose way was better, they fetched Professor Abel, who likes exact questions. He stood in front of the door and asked, and he counted how many cells or names each of them had to read.

He asked if there was a bridge between Borrisk and Dunnisk. Oliver put his finger on row $b$, column $d$, read $0$ and had finished. Alice took the card of $b$ and had to read all its names, $a$ and $c$, before she could say no.

Then he asked for all neighbours of Emmisk. Alice took the card of $e$ and read the only name on it. Oliver went along row $e$ through all five cells, for the next one might always be a $1$. So each of them had won once.

In the end they wrote down what each question costs if there are $n$ dots and $m$ lines.

| Question | Table | Cards |
|---|---|---|
| How much must be written? | $n^2$ cells | $n$ cards with $2m$ names |
| Are $u$ and $v$ joined? | $1$ cell | up to $\deg(u)$ names |
| Who are the neighbours of $u$? | $n$ cells | $\deg(u)$ names |
| Go through all lines | $n^2$ cells | $2m$ names on $n$ cards |

::: {.verse}
**At the Window**

| "Is there a bridge?" The table knows,
|     One cell, one look, and done.
| "Who lives next door?" The table goes
|     Through zeros, one by one.
|
| "Who lives next door?" The card is fast:
|     Its names are all you need.
| "Is there a bridge?" Down to the last,
|     If there is none, you read.
:::

"Then it is a draw," said Oliver. For five islands it is one.

## A thousand islands

The whole archipelago has a thousand islands and three thousand bridges. Oliver was allowed to go first. He made the cells as small as he could write, one centimetre wide and one centimetre high, and began to glue sheets together.

A thousand columns of one centimetre are ten metres. A thousand rows are ten metres as well. The table has $1000\cdot1000=1\,000\,000$ cells. By noon it had left the cupboard, by two it was going down the steps of the town hall, and at four it lay on the quay, and the harbour master sent a boy to ask what that was.

![Figure 2. The table of the thousand islands on the quay, ten metres wide and ten metres long. Each square drawn here is one metre wide and holds 10 000 cells.](figs/02-en.svg)

And what stood in it? Each of the $3000$ bridges gives two ones, which makes $6000$ ones. The other $994\,000$ cells held a zero. Alice wrote the same $6000$ names on a thousand cards, six on each on average. They went into a shoe box.

Most large maps are like that. An island has a few bridges, however many islands there are. If a graph has far fewer lines than pairs, it is called **sparse**, and then one takes the cards. Computers do the same with roads and with circles of friends.

But there are maps for which Oliver is right. In the map of the ferries from Chapter 9.5, two islands are joined exactly when there is no bridge between them. A thousand islands have $1000\cdot999/2=499\,500$ pairs, so there are $499\,500-3000=496\,500$ ferry lines. On cards that would be $993\,000$ names, nearly as many as the table has cells, and a name takes more ink than a digit. A graph in which nearly all pairs are joined is called **dense**, and for it the table is the better way. (Or one keeps the bridges and answers each question the other way round.)

![Figure 3. Two tables for twenty islands. A dark cell is a one. The left map has few bridges. The right one has a line for each pair that the left one lacks.](figs/03-en.svg)

So one must know the map, and one must know what will be asked, before one chooses.

## What the zeros are good for

At the end Professor Abel asked something that stood neither in the table nor on the cards. There is no bridge from $a$ to $d$. In how many ways can one go from $a$ to $d$ with exactly two bridges?

The island in the middle must be a neighbour of both. Oliver put row $a$ and row $d$ under each other and looked for columns with a $1$ in both. If one multiplies the two numbers in each column, one gets $1$ exactly there, and $0$ everywhere else. Then one adds up.

| Column | $a$ | $b$ | $c$ | $d$ | $e$ | Sum |
|---|---:|---:|---:|---:|---:|---:|
| Row $a$ | 0 | 1 | 1 | 0 | 0 | |
| Row $d$ | 0 | 0 | 1 | 0 | 1 | |
| Product | 0 | 0 | 1 | 0 | 0 | 1 |

One way, over Cattisk. The sum $1$ goes into row $a$, column $d$ of a new table. Oliver did the same for every pair of rows, and also for each row with itself. In the volume on linear algebra the new table is the product of the matrix with itself, so it is called the square of $A$, written $A^2$.

![Figure 4. The table A and its square. The marked rows a and d of A give the marked cell in row a, column d of the square.](figs/04-en.svg)

On the diagonal of $A^2$ stand $2,2,3,2,1$, the degrees. That must be so: from $a$ to $a$ over two bridges means out and back again, and one can do this over each bridge at $a$. (Here a way may use a bridge twice.)

If one multiplies by $A$ once more, one gets $A^3$, and it counts the ways over three bridges. Here is one of its cells, row $a$, column $a$: three bridges out and home again. Row $a$ of $A^2$ says in how many ways one reaches each island with two bridges. Row $a$ of $A$ says from which islands a third bridge leads home to $a$.

| Column | $a$ | $b$ | $c$ | $d$ | $e$ | Sum |
|---|---:|---:|---:|---:|---:|---:|
| Row $a$ of $A^2$ | 2 | 1 | 1 | 1 | 0 | |
| Row $a$ of $A$ | 0 | 1 | 1 | 0 | 0 | |
| Product | 0 | 1 | 1 | 0 | 0 | 2 |

These are the two ways $a,c,b,a$ and $a,b,c,a$. No bridge leads from an island to itself, so three bridges that lead home always pass three different islands. That is a triangle, and one can go round it in two directions.

![Figure 5. The two ways from a over three bridges and back to a. Both go round the same triangle.](figs/05-en.svg)

On the whole diagonal of $A^3$ stand $2,2,2,0,0$, with the sum $6$. Each triangle is counted at its three corners and in two directions, six times in all, so this map has $6/6=1$ triangle. For the first plate of Chapter 9.6, the prism, the same sum is $12$, and for the other two it is $0$.

## Another order of the names

One thing had to be tried before they packed. Oliver wrote the same table again, but he began with Emmisk and went back to Allisk.

![Figure 6. The same map with the names in another order. The ones stand at other places.](figs/06-en.svg)

The ones stood somewhere else. Two tables can be different and still belong to the same map, just as two drawings can. A new order of the names is what moving the pins was in Chapter 9.6. What does not change is the invariants: ten ones, the same degrees, the same sum $6$. So on each table in the cupboard there is also written in which order the islands stand.

## The road so far

![Figure 7. What the table costs, and what its powers count.](figs/07-en.svg)

By evening everything was in its place. The box with the cards stood on the left, and on the right lay a few small tables for maps with many lines. Oliver's large sheet had become a roof for the fishermen's nets. On the inside of the door he pinned a verse.

::: {.verse}
**Out and Back**

| One bridge to go, one to come back:
|     The square has counted those.
| Three bridges home along the track:
|     A triangle must close.
|
| The table needs no drawing tricks,
|     It adds what it has found.
| Each triangle comes out as six:
|     Three corners, two ways round.
:::

There was even some room left over, as wide as a bench. The map clerk pushed a bench into it and put on it what she had not been able to write down: the plates with the pins, a bowl of grapes, a box of toothpicks and the jar with the silver coins. A map could now be kept, compared and asked. But all of that is done with a pencil. What do hands find out that no table says?

## The mathematical secret

> **Adjacency matrix:** for a simple graph with $n$ vertices it is the table $A$ with $n$ rows and $n$ columns, where $A_{uv}=1$ if $u$ and $v$ are joined, and $A_{uv}=0$ if they are not. It is symmetric, $A_{uv}=A_{vu}$, and its diagonal is $0$. The sum of row $v$ is $\deg(v)$.
>
> **Adjacency lists:** for each vertex a list of its neighbours. With $m$ edges the lists together have $2m$ entries.
>
> **Which one:** the matrix answers "are $u$ and $v$ joined?" with one look and always needs $n^2$ cells. The lists give the neighbours of a vertex at once and need only $2m$ entries. For a **sparse** graph, with far fewer edges than pairs, one takes the lists.
>
> **Powers:** $(A^2)_{uv}$ is the number of common neighbours of $u$ and $v$, and $(A^2)_{vv}=\deg(v)$. $(A^3)_{uv}$ is the number of ways from $u$ to $v$ over three edges, where edges may be used again. The diagonal of $A^3$ adds up to six times the number of triangles.

The cell $(A^2)_{uv}$ is found like this: multiply row $u$ and row $v$ of $A$ number by number and add up. In the volume on linear algebra one takes row $u$ and column $v$. Here this is the same, because $A$ is symmetric.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Adjacency matrix | A cell for each two islands | "Is there a bridge?" in one look |
| Adjacency lists | A shoe box with cards | Maps with few lines, walks from dot to dot |
| Symmetric, diagonal $0$ | The mirror in the table | Find a slip of the pen |
| Sparse and dense | Ten metres of zeros | Choose before one begins to write |
| $A^2$ | Two rows under each other | Count common neighbours |
| $A^3$ | Three bridges and home | Count triangles without a drawing |

## Think about it

1. A table has a $1$ in row $b$, column $e$, and a $0$ in row $e$, column $b$. What do you say to the person who wrote it?
2. A country has a million crossings and three million roads. How many cells does the table have, and how many names stand on the cards?
3. For a ring of four dots, $1,2,3,4$, what is $(A^2)_{13}$? What does the diagonal of $A^3$ add up to?

::: {.answers}
**Answers.** 1. There is a mistake in one of the two cells. The bridge $be$ is the bridge $eb$, so both cells must be equal. The table does not say which one is wrong. 2. The table has $1\,000\,000\cdot1\,000\,000$ cells, a one with twelve zeros. The cards have six million names. 3. Dots $1$ and $3$ have the common neighbours $2$ and $4$, so the number is $2$. The ring of four has no triangle, so the sum is $0$.
:::

## History notes

**People in a table.** In June 1949 the journal Psychometrika printed a paper by R. Duncan Luce and Albert D. Perry about groups of people. The question who has to do with whom had been drawn with dots and lines before, in a picture called a sociogram. The two authors wrote it as a table. They showed that chains of people and groups that hold closely together, which they called cliques, have simple relations to the powers of such a table. Their method, they wrote, is faster and more certain than methods with less system. The $A^3$ of this tale is such a power.

*Source: R. Duncan Luce and Albert D. Perry, "A method of matrix analysis of group structure", Psychometrika 14 (1949), pages 95 to 116, abstract in the Crossref register, read on 31 December 2026.*
