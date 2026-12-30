---
title: The Postman Who Wanted Every Way
form: 2
quote: "Dear Thomas, we do not mind how many ways there are. We should only like one of them to end here before supper."
by: "The people of the castle, to the postman"
---

On Monday Thomas the postman went to the castle through the wood, and on Tuesday he went over the bridge. On Wednesday Alice and Oliver found him on the village square at noon. He was still standing there with the letters for the castle, because he had promised himself a new way every day, and both ways were used. The people at the castle had begun to look out of the windows.

He had drawn a map for the children on the back of an envelope. There were four places on it and five roads. One can go straight to the wood or to the bridge, and from each of them straight to the castle, and there is also a road between the wood and the bridge. "So why must I always take two?" he said. "I could take three roads. Or ten." In how many ways can he get to the castle with three roads, with four, with ten? And can one know this without walking them all?

![Figure 1. The map of Thomas. A is the square, B the wood, C the bridge and D the castle.](figs/01-en.svg)

## The map without a picture

Oliver wanted to begin drawing at once. Alice first made a table out of the map. She wrote the places at the side and at the top, a 1 where a road leads straight from the one to the other, and a 0 where there is none.

| From \ to | A, square | B, wood | C, bridge | D, castle |
|---|---:|---:|---:|---:|
| A, square | 0 | 1 | 1 | 0 |
| B, wood | 1 | 0 | 1 | 1 |
| C, bridge | 1 | 1 | 0 | 1 |
| D, castle | 0 | 1 | 1 | 0 |

A net of places and roads like this is called a **graph**, and the table is its **adjacency matrix**. (Adjacent means lying next to each other.) We call it $M$. The first row tells what one sees from the square: a road to the wood, a road to the bridge, nothing else. If you add up a row, you get the number of roads that begin there. Because one can walk each road in both directions, the table is its own mirror image in the main diagonal, which means that $M$ is symmetric.

One could do without the envelope now, for everything that we need is in the table. It does not say that the wood is dark or that the bridge is long. It only says what is joined to what.

## Thomas forgets a letter

On Thursday Thomas took three roads, wood, bridge, castle. On Friday he took bridge, wood, castle. Then there was trouble, because on Saturday he had just reached the wood when he noticed that a letter was still lying on the well in the square. He went back for it, came to the wood a second time and went on to the castle. He was very pleased. That was four roads, and he had never gone this way before.

Oliver said that this was no new way, because Thomas had been in the wood twice. Does it count or does it not? That depends on what one wants to count, and so one needs two words. A **walk** is any row of roads in which each road begins where the last one ended. It may use a place or a road again. Thomas's walk on Saturday was A, B, A, B, D. A **path** may not come to any place twice. From A to D there are only four paths, the ones that Thomas had walked from Monday to Friday. In this tale we count walks, and the number of roads in a walk is called its **length**. If a road is used twice, it counts twice.

![Figure 2. On the left the path A, B, C, D. On the right the walk of Saturday, A, B, A, B, D. The road between A and B is used three times.](figs/02-en.svg)

::: {.verse}
**What Thomas Did That Week**

| On Monday I went by the wood, through the trees.
| On Tuesday I went by the bridge, in the breeze.
| On Wednesday I looked for a way that was new,
| And stood in the square, because there were but two.
|
| On Thursday the wood and the bridge, one by one,
| On Friday the bridge, then the wood in the sun.
| On Saturday morning I turned round and ran
| For a letter, and thus a new system began.
:::

## Oliver runs out of paper

How many walks of length four lead to the castle? Oliver wanted to write them all down. He began with A, B, A, B, D, found eight, then nine, and then the third one again. He had filled the envelope, the back of a bill and his left sleeve, and he could not say whether he was finished. That is the trouble with lists. When nobody finds another one, it does not mean that there is no other one.

Professor Abel had been sitting on the edge of the well, and he proposed to look only at the last road. The castle can be reached only from the wood or from the bridge. So whoever comes to the castle after three roads stood in the wood or on the bridge after two. With two roads one comes to the wood in one way, A, C, B, and to the bridge in one way, A, B, C. Each of these two walks goes on to the castle in one way, and there are no others. So there are $1+1=2$ walks of length three, and Thomas knows them both, from Friday and from Thursday.

## Who stood where, one road before

Now the same question for all four places and not only for two. After two roads Thomas can also be back on the square, in two ways, or already at the castle, in two ways. In the order A, B, C, D the walks of length two make the row $(2,1,1,2)$. From where does a road lead to the castle? The last column of $M$ says it, $(0,1,1,0)$. Multiply the numbers that belong to the same place, and add:

$$2\cdot0+1\cdot1+1\cdot1+2\cdot0=2$$

The numbers 0 let through nobody who has no road, and the numbers 1 let through everybody who has one. But this is a row times a column, as in tale 3.2. The row $(2,1,1,2)$ itself comes about in the same way, out of the first row of $M$ and the four columns of $M$. And what is right for the square is right for the other three places. This is why one would multiply the table by itself.

Oliver did not think much of this. In row A and column D there is a 0, and no multiplication, he said, makes something out of 0. But a matrix is not multiplied entry by entry. One goes along a row of the first and down a column of the second:

$$M^2=\begin{pmatrix}2&1&1&2\\1&3&2&1\\1&2&3&1\\2&1&1&2\end{pmatrix}\qquad M^3=\begin{pmatrix}2&5&5&2\\5&4&5&5\\5&5&4&5\\2&5&5&2\end{pmatrix}$$

In row A and column D of $M^2$ this gives $0\cdot0+1\cdot1+1\cdot1+0\cdot0=2$. Something has come out of the 0 after all, and it is the two ways of Monday and Tuesday. In the same place of $M^3$ there is again a 2, and those are the ways of Thursday and Friday.

Each further multiplication adds one road, for each pair of places. $M$ itself counts the walks of length one, $M^2=M\cdot M$ those of length two, $M^3=M^2\cdot M$ those of length three, and so on. **The entry of $M^k$ in row $i$ and column $j$ is the number of walks of length $k$ from place $i$ to place $j$.**

![Figure 3. One road before the castle: 5 walks of length three lead to the wood and 5 to the bridge, and each dashed arrow stands for all five. So 10 walks of length four lead to the castle.](figs/03-en.svg)

For Thomas we need only the first row, and we can go on as long as we like. Under B we always write the sum of what stood under A, C and D in the line above. Under D we write the sum of B and C.

| Length | to A | to B | to C | to D, castle |
|---|---:|---:|---:|---:|
| 1 | 0 | 1 | 1 | 0 |
| 2 | 2 | 1 | 1 | 2 |
| 3 | 2 | 5 | 5 | 2 |
| 4 | 10 | 9 | 9 | 10 |
| 5 | 18 | 29 | 29 | 18 |

Whoever continues to the tenth line finds 2,330 under D. Thomas looked at his boots and said that three or four roads would do for the present.

Oliver looked for his tenth walk and found it, because now he knew that there was one. It was A, C, D, C, D, which comes to the castle, turns round and comes to it again. Thomas said that on such a day the castle would get its letters a little later.

![Figure 4. The number of walks from the square to the castle for each length.](figs/04-en.svg)

## What else the tables know

The numbers on the main diagonal of $M^2$ are 2, 3, 3, 2. They count the walks of length two from a place back to itself, and there is only one kind of way to do that: go out along a road and come back along the same one. So these are the numbers of roads at each place.

On the main diagonal of $M^3$ there are 2, 4, 4, 2. To be home again after three roads, one has to go round a triangle. From the square there are two such rounds, A, B, C, A and A, C, B, A, and they are the same triangle in two directions. Each triangle can also begin at any of its three corners, so it is counted $3\cdot2=6$ times in all. The sum is $2+4+4+2=12$, and a sixth of 12 is 2. There are two triangles on the map.

![Figure 5. The two triangles A, B, C and B, C, D. The green numbers count the walks that come home after three roads.](figs/05-en.svg)

The tables also know how far apart two different places are. By the **distance** we mean the smallest number of roads from one to the other. Take the tables $M$, $M^2$, $M^3$ in turn, and look at the same entry in each. In row A and column D, $M$ has a 0 and $M^2$ has a 2, so the castle is at distance 2. The first table that has no 0 there gives the distance. With four places one need not look further than $M^3$, because a shortest way comes to no place twice and so has three roads at most. If the 0 is still there, no way leads from the one place to the other.

One must be careful with a 0. Thomas has a sister who lives in a hamlet of two houses with one road between them. After one road he is at the other house, after two he is back, after three he is over there again. So for the other house the tables show 1, 0, 1, 0, 1, 0 for ever. A 0 in $M^k$ says only that there is no walk of *exactly* $k$ roads. It does not say that one cannot get there.

## The slide, and larger nets

In winter the children of the castle slide on tea trays from the castle down to the square. Up that way nobody can go. Alice wrote this road into the table, a 1 in row D and column A, and in row A and column D the 0 stayed. The table is no longer symmetric. With one-way roads one must remember that the row is *from* and the column is *to*. The counting stays right, because we asked only from where a road leads to the last place. Only the two rules about the main diagonal need roads that go both ways.

![Figure 6. The slide goes only down. In the table it is one entry and not two.](figs/06-en.svg)

Nobody needs a table for four places if he has a morning and an envelope. But not every net can be drawn. A country has thousands of stations, and there are more pages with links than anybody can look at. A table of that size is no pleasure to look at either, but a computer can multiply it.

| Places | A road from one to the other | An entry of $M^2$ tells |
|---|---|---|
| Stations | A train that goes straight there | In how many ways one can get there with one change |
| People | They know each other | How many friends two different people have in common |
| Pages | A link | In how many ways two clicks lead there |

## The road so far

![Figure 7. From the map to the tables that count.](figs/07-en.svg)

So one can know the number of walks without walking them. It is enough to ask, each time, where one could have stood one road before.

::: {.verse}
**One Road Before**

| Who knocks upon the castle door
| Stood in the wood one road before,
| Or on the bridge. There is no third.
| So ask the two and take their word.
| The wood says five. The bridge says five.
| Then there are ten ways to arrive.
| And wood and bridge, they did the same:
| They asked the place from which they came.
:::

With up to five roads Thomas has $2+2+10+18=32$ ways, enough for a month, and for the thirty-second day he has already bought new boots. That seemed to be all. But on the door of the red brick shed there was a note in the professor's writing: open next Saturday afternoon, bring paper, scissors and a biscuit, first you try and only then you ask. What can one find out about these machines with one's own hands?

## The mathematical secret

> A **graph** is a set of places, joined by roads. Number the places from $1$ to $n$. The **adjacency matrix** $M$ has the entry $1$ in row $i$ and column $j$ if a road leads straight from place $i$ to place $j$, and $0$ if not. If each road goes both ways, then $M$ is symmetric.
>
> A **walk** of length $k$ is a row of $k$ roads, each of which begins where the last one ended. A **path** is a walk that comes to no place twice.
>
> **Counting walks:** for $k=1,2,3,\dots$ the entry of $M^k$ in row $i$ and column $j$ is the number of walks of length $k$ from $i$ to $j$. The reason is that
>
> $$(M^{k+1})_{ij}=(M^k)_{i1}M_{1j}+(M^k)_{i2}M_{2j}+\dots+(M^k)_{in}M_{nj}$$
>
> adds up over all places from which the last road can lead to $j$.
>
> **If all roads go both ways and none leads from a place to itself:** the main diagonal of $M^2$ holds the number of roads at each place, and the sum of the main diagonal of $M^3$ is six times the number of triangles.

The two small letters behind a bracket are an address: $(M^k)_{ij}$ is the entry of $M^k$ in row $i$ and column $j$. In our map $i$ was the square, number 1, and $j$ was the castle, number 4. The dots stand for the places between.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Adjacency matrix $M$ | From at the side, to at the top | Work with a net that nobody can draw |
| Walk and path | Thomas goes back for a letter | Know what is counted |
| Entry of $M^k$ | The two places one road before the castle | Count without a list |
| Main diagonal of $M^2$ | Out along a road and back along it | Count the roads at each place |
| Main diagonal of $M^3$ | Round a triangle, home after three | Count triangles |
| First table without a 0 there | The castle appears in $M^2$ | Find the distance of two different places |
| Not symmetric | The slide on the tea tray | One-way roads, links, currents |

## Think about it

1. The bridge is being repaired on the side of the square, so the road between A and C is closed. Write the new table. How many walks of length two and of length three lead from the square to the castle?
2. Find the number of walks of length five from the square to the castle without multiplying whole matrices.
3. Somebody adds $M+M^2+M^3$. What does the entry in row A and column D of this sum count?

::: {.answers}
**Answers.** 1. $\begin{pmatrix}0&1&0&0\\1&0&1&1\\0&1&0&1\\0&1&1&0\end{pmatrix}$. One walk of length two, A, B, D, and one of length three, A, B, C, D. 2. One road before, Thomas stood in the wood or on the bridge. With four roads there are 9 walks to each of them. So there are $9+9=18$. 3. All walks from the square to the castle with one, two or three roads. It is $0+2+2=4$, the four ways from Monday to Friday without the day on which he stood still.
:::

## History notes

**A problem named after a postman.** What is the shortest round by which a postman uses each road at least once and is home again? This is another question about the same maps, and it has a name of its own, the Chinese postman problem. Kwan Mei-Ko had written about the best route for a postman, in a Chinese journal of mathematics, in 1962. Because of this article Alan Goldman, at the National Bureau of Standards of the United States, suggested the name to Jack Edmonds, who was working there. Edmonds liked how catchy it was, and kept it.

*Source: P. E. Black (ed.), Dictionary of Algorithms and Data Structures, "Chinese postman problem", National Institute of Standards and Technology.*
