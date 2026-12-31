---
title: Red and White, or Not at All
form: 2
quote: "The town built this bridge in one night. The town asks you not to say why."
by: "Sign on a new bridge"
---

With two buckets the painter walked straight for the first time in forty years, one in the left hand and one in the right. The left one was red, and the right one was white. The town hall wanted the next nine islands in these two colours and in no others.

At the café on the first island he put the map on the table. The islands have letters, A, C, E, F, G, K, L, M and N. Oliver asked what had become of B and D. They went down in the great storm, said the painter, and nobody wanted to paint all the signs again.

It is a map with ten bridges, and it looks harmless. But the painter had learned something from the last job. A paint that is right today can be in the way tomorrow. He did not want to notice on the eighth island that the third one was wrong. Can one know before the first stroke whether red and white are enough?

![Figure 1. The nine islands and their ten bridges. The café is on island A.](figs/01-en.svg)

## Nothing is free

They began at the café, and island A became red. Then Alice noticed that this had been the last decision of the day. C and E have a bridge to A, so they had to be white. F and G have a bridge to E, and N has one to C, so these three had to be red. K hangs on F and L hangs on G, so both had to be white, and M behind K had to be red. With five buckets one always has a choice. With two buckets each painted island gives orders to its neighbours.

She wrote beside each island how many bridges one needs from the café to get there, if one goes the shortest way. This number is called the **distance** from A. It counts bridges, and it does not matter how long they are.

| Distance from the café | Islands | Paint |
|---|---|---|
| $0$ | A | red |
| $1$ | C, E | white |
| $2$ | F, G, N | red |
| $3$ | K, L | white |
| $4$ | M | red |

So the rule is short: red if the distance is even, white if it is odd. A colouring with two colours is called a **two-colouring**. Whoever starts with a white café gets the same picture with the two paints exchanged, and there is no third one.

![Figure 2. The same map with the distances from the café. Even distances are red, odd ones are white. No bridge has the same paint at both ends.](figs/02-en.svg)

But not every bridge had helped to decide something. L was white because of G, and the bridge from L to N had not been asked at all. It could have joined two white islands. Alice checked it, and all the others, and everything was in order: L is white and N is red. Was that luck?

## Round and back again

The danger is in the places where one comes back to a painted island, and that happens on a ring. A **ring** is a walk over three or more islands that visits none of them twice and ends with a bridge back to the first one. So the painter thought about a ring alone. Going round he paints red, white, red, white. All goes well until the last island. It is a neighbour of the one before it, and it is also a neighbour of the first one, which is red.

| Islands in the ring | Going round | The last one stands between | Fewest paints |
|---|---|---|---|
| $3$ | red, white, ? | white and red | $3$ |
| $4$ | red, white, red, ? | red and red | $2$ |
| $5$ | red, white, red, white, ? | white and red | $3$ |
| $6$ | red, white, red, white, red, ? | red and red | $2$ |

If the number of islands is even, the last island but one is red, and white closes the ring. If the number is odd, the last island but one is white, and the last one can be neither. As before, each step was forced, so no other painting can help. A third paint for the last island solves it.

![Figure 3. A ring of six closes. In a ring of five the last island has a white neighbour and a red one.](figs/03-en.svg)

An odd ring needs three paints, and a large one is no better than a small one. A ring with 101 islands fails in the same way as a triangle. And if such a ring lies anywhere in a map, two paints are not enough for this map, because the ring alone is already too much for them. On the nine islands there are rings, for example A, C, F, E with four islands, and A, C, N, L, G, E with six. Each of them is even.

::: {.verse}
**The Last of the Ring**

| Red and white, and red and white,
| Four and six will come out right.
| Red and white, and red once more:
| Five is worse than six and four.
|
| There the last one turns its head,
| Left is white and right is red.
| Neither paint will do the trick.
| Take a third, and take it quick.
:::

## The bridge of one night

The next morning all was painted, and there was a new bridge. The town had built it in the night, from K to L, because the baker on K and the baker's mother on L had made peace. K is white, and L is white.

"Then we paint L red," said the painter.

But L has a red neighbour, G. So G must become white, then E must become red, then A white, C red, F white, and K red. He had gone all round the map, and K was red and L was red, and the bridge between them had the same paint at both ends as before.

"There is no two-colouring," said Alice, "and I can show you why with one finger."

K and L have the same distance from the café, namely three. From both of them she went back to the café on a shortest way, one bridge at a time. From K she went to F, then to E, then to A. From L she went to G, then to E, then to A. Other shortest ways, over C or N, would have done as well. The two ways meet for the first time at E. Two bridges from K to E, two bridges from L to E, and the new bridge from K to L make a ring. It has $2+2+1=5$ bridges, and just as many islands. That is an odd ring, E, F, K, L, G, and for an odd ring there is no hope.

![Figure 4. The two shortest ways back from K and from L meet at E. With the new bridge they close a ring of five.](figs/04-en.svg)

No three islands of this map are all joined, so the quick test of 13.1 only says "at least two". The five islands of the ring are what makes the map too hard for two paints.

## Why it always ends in one of two ways

What happened at K and L happens on each map in one piece, which means that one can walk over the bridges from each island to each other one. Paint by the distance from some island, red for even and white for odd, and then look at all the bridges. If none has the same paint at both ends, the painting is good. Suppose now that one bridge has the same paint at both ends.

Call its ends $u$ and $v$. Whoever knows a way from the start to $u$ can go on over this one bridge to $v$. So $v$ is at most one step farther away than $u$, and in the same way $u$ is at most one step farther away than $v$. The two distances differ by at most $1$. But two even numbers never differ by exactly $1$, and two odd numbers do not either. So the two distances are equal. Go back from both ends on shortest ways, one bridge at a time, until the two ways meet for the first time. If there are several shortest ways, any one will do. Both ends start equally far away, and each bridge brings one closer by one. So up to the island where they meet both ways have the same number of bridges. Call it $k$. Together with the bad bridge there is a ring of

$$k+k+1=2k+1$$

bridges, and that is an odd number, whatever $k$ is. So the method always ends with a painting or with an odd ring.

**A graph has a two-colouring exactly when it has no odd ring.** If the map is in several pieces, one does the same in each piece.

![Figure 5. The two ends of the method. Either all bridges are in order, or the first bad bridge closes an odd ring.](figs/05-en.svg)

Both answers can be checked by somebody who was not there. For a painting one looks at each bridge. For a "no" one goes round the odd ring once and counts. With three paints or more nobody knows a short check for a "no" that works on each map. For the exams in 13.1 Alice had to find a reason of her own.

A map without any ring is called a tree, as in Chapter 11. It has no odd ring, so red and white are always enough, however many branches it has. And a chessboard is a two-colouring that you know already. A knight goes two squares ahead and one to the side. That is three steps, each step changes the colour of the square, and so after a jump the colour is always the other one. The knight can be back on its first square after 4 or 6 jumps, but never after 5.

## The road so far

![Figure 6. The way from the forced paints to the odd ring.](figs/06-en.svg)

Alice wrote the five letters E, F, K, L, G to the town hall and asked them to go round once. The answer came the same evening: a third bucket was allowed, for island L. The blue one was opened, and after that all eleven bridges were in order.

The painter was thinking about money. By the rule of 13.2 he takes one bucket more to each job than the largest number of bridges at an island, and usually the last one comes home closed. The paint shop takes closed buckets back. Can he leave that last bucket in the shop from the beginning?

## The mathematical secret

> **Two-colouring:** a colouring with two colours. A graph that has one is called **bipartite**: its dots can be divided into two groups, and each line goes from one group to the other.
>
> **Rings:** a ring with $n\ge3$ dots is written $C_n$. If $n$ is even, $\chi(C_n)=2$. If $n$ is odd, $\chi(C_n)=3$.
>
> **Theorem:** a graph has a two-colouring if and only if it has no ring with an odd number of dots.
>
> **The method:** in each piece choose a dot $r$, and let $d(v)$ be the distance from $r$ to $v$, the smallest number of lines on a way. Paint $v$ red if $d(v)$ is even and white if $d(v)$ is odd. If each line has two different paints, this is a two-colouring. If a line has the same paint at both ends, then the shortest ways back to $r$, up to the first dot where they meet, close an odd ring with it.

In one piece the first paint is the only choice, so there are exactly two two-colourings or none. The method is fast. It looks at each dot and at each line a small number of times. For larger numbers of colours no such fast method is known, as we heard in 13.2.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Forced paints | A painted island gives orders | Know that no other try is left |
| Distance, even or odd | Count the bridges from the café | Paint the whole map at once |
| Odd ring | The last island between white and red | Prove that two paints fail |
| Painting or odd ring | Two answers, and each can be checked | Never end with "I don't know" |
| Bipartite | A red group and a white group | See that each line goes across |
| Tree | A map without a ring | Two paints are enough |

## Think about it

1. The town thinks about one more bridge on the old map with ten bridges, from A to K. Would red and white still be enough? Decide it without painting anything again.
2. "We only had bad luck. We should have started at M, and with white." Why does this not help after the new bridge from K to L?
3. A cube has eight corners and twelve edges. Take the corners as islands and the edges as bridges. Are two paints enough?

::: {.answers}
**Answers.** 1. Yes. A has distance 0 and is red, K has distance 3 and is white. The new bridge has two different paints at its ends, and the others have not changed. 2. After the first paint everything is forced, whoever starts and with whatever paint. The odd ring E, F, K, L, G is on the map before anybody opens a bucket. 3. Yes. Start at a corner and count the edges to the others: one corner has distance 0, three have distance 1, three have distance 2, and the one opposite has distance 3. The distance says in how many of the three directions, length, width and height, a corner differs from the first one. An edge changes exactly one of them, so the distance grows or shrinks by one, and even becomes odd.
:::

## History notes

**The sentence about the even rings.** In a paper of 1916 Dénes Kőnig of Budapest wrote that a graph is bipartite exactly when each of its rings has an even number of lines. That is the rule of this tale in other words. Kőnig was the son of a well-known mathematician. In 1902 and 1905, before he had his doctorate, he published two books of mathematical games, and in 1936 the first textbook on graphs. When Paul Erdős was a first-year student, he sat in Kőnig's course on graph theory with two friends, and all three soon began to make guesses and to prove them. Kőnig died in Budapest in October 1944, when the Jews of the city were being persecuted.

*Source: B. Toft and R. Wilson, "A brief history of edge-colorings", Discrete Mathematics Letters 6, 2021; J. J. O'Connor and E. F. Robertson, "Dénes Kőnig", MacTutor.*
