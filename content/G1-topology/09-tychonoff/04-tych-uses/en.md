---
title: A Floor Without a Last Tile
form: 2
quote: "The floor is right as far as tile 60, madam. We would ask you not to remember tile 1 too closely."
by: "The servants, on Wednesday morning"
---

The first to get something for all that money was the old lady, and what she got was a floor.

She had wanted one for years. The corridor was to have tiles in orange, blue and white, in two rows, laid like bricks, and no tile might touch another of its own colour. She had strict views about this. On such a floor tile 1 touches tiles 2 and 3, and these two touch each other as well. So two colours fail at the first three tiles. With three it can be done.

The servants laid it at night. On Monday morning the floor reached as far as tile 11, and there was no fault in it. But servants have their pride. In the next night they took everything up, began again at tile 1 with another colour, and reached tile 27. On Wednesday it was tile 60, and again not one tile had kept its colour. So the old lady had a longer floor each morning, and a right one each morning, and she never had *the* floor.

![Figure 1. The first tiles of three mornings. Each floor is right, and no floor continues the one before.](figs/01-en.svg)

::: {.verse}
**The Three Mornings**

| On Monday it was laid and right
|     As far as tile eleven.
| On Tuesday it was all begun
|     Again, to twenty-seven.
|
| On Wednesday it was longer yet,
|     And not a tile the same.
| Right floors would come, right floors would go.
|     The whole one never came.
:::

It does not help to lay right tiles here and there and hope for the best. Somebody had put down tile 1 in orange and tile 4 in blue. The two do not touch, and no rule was broken. But tiles 2 and 3 both touch tile 1 and tile 4, and so only white is left for them, and they touch each other. A piece of floor can be quite right and still be a dead end.

![Figure 2. Tiles 1 and 4 do not touch, and each is allowed. But for tiles 2 and 3 only one colour is left.](figs/02-en.svg)

For the corridor alone Oliver had an answer before breakfast. Lay orange, blue, white, and again orange, blue, white, and so on for ever. This is a rule, like the rule of the left shoe, and one sentence does it.

Unfortunately the old lady also had a ballroom. It has no walls. Its floor is made of broken pieces, no two of them alike, and it goes on in all directions, without a pattern and without a first piece. For each finite part of such a floor it is known that four colours are enough, so that no two pieces with a common edge have the same one. (This is the famous four colour theorem.) But are four enough for the whole ballroom? Here nobody has a rule, and the servants would only bring her a larger part each morning.

![Figure 3. A part of the ballroom. For each finite part four colours are enough. The small round piece touches three others that all touch each other, so three colours would not do.](figs/03-en.svg)

## A floor is an address

Bernard found out how to use his suitcase for this. One has to look at the floors as if they were residents.

Give each piece of the ballroom a door. Behind each door there are four places and nothing else: orange, blue, white and black. Whoever chooses a place behind each door has coloured the whole ballroom. So a coloured floor is an address, and all floors together, the right ones and the hideous ones, are a palace. Each room has only four places, so it is compact. By Tychonoff's theorem the palace is compact, whatever the number of doors. This step used the whole of Bernard's money. The rest is only looking.

Take a finite number of pieces and call this part $F$. Let $C_F$ be the set of all floors that have no fault *on* $F$. Nobody looks at the rest.

- $C_F$ is not empty. Colour the part $F$ in the right way, which is possible, and paint all the rest orange.
- $C_F$ is closed. If a floor has a fault on $F$, the postman finds it after finitely many lines, and all floors that agree with it in these lines have the same fault. So a whole district round this floor lies outside $C_F$, and what is outside is open.
- Any finitely many of these sets have a floor in common. For the parts $F$ and $G$, take both together. This is a larger part, but it is still finite, and a floor that is right on all of it lies in $C_F$ and in $C_G$. Three parts or a hundred go in the same way.

Now remember the pieces of string from $0$ to $1$, from $0$ to $\frac12$, from $0$ to $\frac13$, and the end $0$ that is in them all. In a compact world this is a law: if any finitely many of some closed sets have a common point, then all of them have one. So there is one floor that lies in $C_F$ for *every* finite part $F$.

Is it right everywhere? Take any two pieces with a common edge. These two are a finite part by themselves, and our floor has no fault on it, so they have different colours. So the whole floor is right.

![Figure 4. All floors are one palace. Any two of the closed sets overlap, because the part made of F and G together is still finite. (To be right on both together is a little harder than to be right on each, since an edge may run between F and G.) Compactness gives a floor that lies in all of them.](figs/04-en.svg)

This is the **theorem of de Bruijn and Erdős**. If each finite part of a map, or of any other network of things that must differ, can be coloured with $k$ colours, then the whole can be coloured with the same $k$ colours.

One can see in the corridor what the theorem does for us.

| Part $F$ of the corridor | Right colourings of $F$ | Of these, how many go on for ever? |
|---|---:|---:|
| tiles 1 and 2 | 6 | 6 |
| tiles 1 and 4 | 9 | 3 |
| tiles 1, 2, 3 and 4 | 6 | 6 |
| tiles 1 to 60 | 6 | 6 |

The number 6 is $3\cdot2$. Tile 1 may have any of three colours and tile 2 one of the other two, and from then on each tile has only one colour left. Tiles 1 and 4 do not touch, and so they give $3\cdot3=9$. But a floor that goes on has the same colour on tile 4 as on tile 1, and only 3 of the 9 have that.

A floor that lies in $C_F$ for the tiles 1 and 4 may be a dead end. A floor that lies in all the sets $C_F$ at once cannot be one. The theorem does not tell us which floor it is. If you ask it for the colour of the piece below the piano, it says nothing. The old lady had hoped for a delivery, and what she got was a promise.

## Two ways to spoil it

*What can be done for each finite part can be done for the whole.* This sounds so good that one would like to use it everywhere. But it needs two things.

First, the rooms have to be compact. Alice was asked to name a whole number, with these rules: it is greater than 1, it is greater than 2, it is greater than 3, and so on without end. She can keep any ten of the rules, and any million. She cannot keep them all. There is only one door here, but behind it are all whole numbers, each with a patch to itself, and this room does not go into a suitcase.

Second, each rule may look at finitely many doors only. In the palace of lamps, let rule 0 say *somewhere a lamp burns*, and let rule $n$ say *door $n$ is dark*. If only finitely many of the rules are read out, one lamp behind a door that is not named keeps them all. The whole list cannot be kept. The rooms are compact, but rule 0 is a rule for somebody who reads infinitely many lines. The set of those who keep it is not closed. The sleeper, resident $0000\dots$, breaks the rule, and in every district round him there are people who keep it.

## The rule book

If both things are given, one can go far beyond tiles. Bernard had a book with infinitely many pages and a rule for the lamps on every page.

| Rule | In words | It looks at the doors |
|---|---|---|
| $x_1\ne x_2$ | one of the two burns, and only one | 1, 2 |
| $x_3=x_7$ | both burn or both are dark | 3, 7 |
| $x_5+x_8+x_{12}\ge1$ | at least one of the three burns | 5, 8, 12 |

Each rule looks at finitely many doors, so the residents who keep it are a closed set. Therefore: if any finitely many pages can be kept together, then somebody keeps the whole book. In logic this is called the **compactness theorem**, and now one sees where it has its name from. Turned round, it is even more useful. If nobody can keep the whole book, then finitely many of its pages already contradict each other. One never has to read infinitely many pages to find the quarrel.

The old lady wished to invite to tea the person who keeps the whole book. She was told that he lives in the palace, but that nobody could say behind which lamps. She had the table laid all the same.

![Figure 5. Twelve lamps that keep the first three rules of the book.](figs/05-en.svg)

## A palace in the pocket

Oliver wanted to see such a palace with his own eyes, and he found that he had one in his pocket. It was a piece of string, one metre long, and he used it to write down addresses in the palace of lamps.

He read the first line of an address. If the lamp is dark, keep the left third of the string, and if it burns, keep the right third. Then he read the second line and did the same with the piece that was left. The middle third is always thrown away.

| Lines that are read | The piece that is left |
|---|---|
| $0$ | $0$ to $\frac13$ |
| $0,1$ | $\frac29$ to $\frac13$ |
| $0,1,1$ | $\frac8{27}$ to $\frac13$ |
| $0,1,1,0$ | $\frac{24}{81}$ to $\frac{25}{81}$ |

The pieces shrink to one point, and so each address gets one point of the string. Different addresses get different points, since at the first line in which they differ one goes to the left third and the other to the right third, and after that they never meet again. The points that are used make up a famous thing, the **Cantor set**. And neighbours stay neighbours: two residents who agree in the first $n$ lines lie in the same piece, so their points are at most $\frac1{3^n}$ apart. So the palace of lamps, written $\{0,1\}^{\mathbb N}$, with the postman's law and the Cantor set on the string are the same space. For a compact palace and a Hausdorff string this is enough, since then the way back is continuous by itself (Chapter 5).

![Figure 6. The lamps 0, 1, 1, 0 lead to one of sixteen small pieces of the string.](figs/06-en.svg)

It also works with a string from $0$ to $1$ behind each door, and it needs only a little patience with the scissors. Shrink the room behind door 2 to one half, the room behind door 3 to one third, the room behind door $n$ to $\frac1n$. Now all that happens far down the corridor is tiny, and a ruler can overlook it as the postman does. Two residents who differ only from door 100 on are at most $\frac1{100}$ apart in every room. The palace of strings, written $[0,1]^{\mathbb N}$, has become the **Hilbert cube**, a compact body with one direction for each door. In both palaces the postman's law comes from a ruler. This is not so in every palace, and it will be a question for Chapter 10.

![Figure 7. The rooms of the Hilbert cube get shorter and shorter. From some door on they hardly matter for the distance.](figs/07-en.svg)

After this one sees doors everywhere. A function gives one value to each input. So give each input a door, and the function is an address. In this way whole crowds of functions become parts of a palace, and Tychonoff's theorem speaks about them too.

| What one looks for | One door for each | Behind the door | What compactness gives |
|---|---|---|---|
| a coloured floor | piece | $k$ colours | one floor without a fault |
| a state of the lamps | lamp | dark, burning | somebody who keeps the whole book |
| a function with values from $0$ to $1$ | input | the string from $0$ to $1$ | one function that fits all conditions, if finitely many always can be met |

The conditions in the last line have to be closed ones, for example *at this input the value is at most $\frac12$.*

## The road so far

![Figure 8. From the three mornings to a palace of functions.](figs/08-en.svg)

::: {.verse}
**The Whole Book**

| Each rule looks only at a few,
|     Each room goes in the case,
| And every handful can be kept
|     By someone in the place.
|
| Then somebody is in the house,
|     Though no one tells you who,
| Who keeps page one, and keeps page ten,
|     And all the others too.
:::

So the old lady had her floor, the lamps had their rule book, and the palace was as good as packed. But past its gate runs the road, quite straight, without an end in the east and without an end in the west, and the residents did not want to leave it behind. A road without ends is not compact. What does one do with a road that does not fit into the suitcase?

## The mathematical secret

> **Cantor cube.** For any set $J$ the product $\{0,1\}^J$ is a compact Hausdorff space. For $J=\mathbb N$ it is homeomorphic to the Cantor set, by $h(a)=\sum_{k\ge0}\dfrac{2a_k}{3^{k+1}}$.
>
> **Theorem of de Bruijn and Erdős.** Let $G$ be a graph with any number of vertices, and let $k\ge1$. If each finite subgraph has a $k$-colouring, then $G$ has a $k$-colouring.
>
> **Proof.** In the compact space $\{1,\dots,k\}^V$ let $C_F$ be the set of the maps that are right on the finite set $F$ of vertices. Each $C_F$ is closed and not empty, and $C_{F\cup G}\subseteq C_F\cap C_G$. So all the $C_F$ have a common point.
>
> **Compactness theorem of logic.** If each finite part of a set of propositional formulas can be satisfied, then the whole set can be satisfied.

A graph is a set $V$ of points, called vertices, with some pairs of them joined by edges. Here a vertex is a tile, and an edge joins two tiles that touch. A finite subgraph is a finite part $F$: some of the vertices with edges between them. A $k$-colouring gives each vertex one of $k$ colours, and the two ends of an edge get different ones. Two spaces are homeomorphic if there is a continuous map from one to the other with a continuous way back. In the formula for $h$ the sign $\sum$ says that all the terms for $k=0,1,2,\dots$ are added. The lines of the address are counted from $0$ here, so $a_0$ is the first lamp. The lamps $0,1,1,0$ and then only dark ones give $\frac29+\frac2{27}=\frac{24}{81}$, as in the table. A propositional formula is a rule such as those in Bernard's book. It speaks about finitely many things that are true or false. The four colour theorem for finite maps was used without a proof.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Colouring as an address | A palace of floors, right ones and hideous ones | Turn a problem into a question about one compact space |
| De Bruijn and Erdős | Three right mornings and one whole floor | Go from all finite parts to the whole |
| Compactness of logic | A rule book in which no quarrel is infinite | Find a contradiction in finitely many pages |
| Cantor set | A palace of lamps on Oliver's string | See an infinite product with one's own eyes |
| Hilbert cube | A corridor of strings that get shorter | Measure distances in a palace with infinitely many doors |

## Think about it

1. In the corridor, tile 1 is orange and tile 2 is blue. What colours have tiles 3, 4 and 60 on a right floor with three colours?
2. A map has infinitely many countries, and three colours are not enough for it. What can you say about its finite parts?
3. Which piece of Oliver's string belongs to the lamps $1,0$? How far apart can two residents be who both begin with $1,0$?

::: {.answers}
**Answers.** 1. Tile 3 is white, and tile 4 is orange. Then the pattern of three goes on, so tiles 3, 6, 9 and also 60 are white.

2. There is a finite part for which three colours are not enough. Otherwise the theorem would give three colours for the whole.

3. The right third, and in it the left third: from $\frac23$ to $\frac79$. Two such residents are at most $\frac19$ apart.
:::

## History notes

**A proof that the authors did not print.** Nicolaas de Bruijn and Paul Erdős published their theorem in 1951, in a paper with the title "A colour problem for infinite graphs and a problem in the theory of relations". They say there that their own proof had been simplified by Szekeres, and that Rabson and A. Stone had later pointed out a simple proof based on Tychonoff's theorem. Then they write that they suppress these proofs, because in the meantime a theorem of Rado had appeared that contains theirs as a special case. So the proof with the palace is mentioned in half a sentence. They also say that they adopt the axiom of choice throughout the paper.

*Source: N. G. de Bruijn and P. Erdős, "A colour problem for infinite graphs and a problem in the theory of relations", Indagationes Mathematicae 13 (1951), pages 371 to 373.*
