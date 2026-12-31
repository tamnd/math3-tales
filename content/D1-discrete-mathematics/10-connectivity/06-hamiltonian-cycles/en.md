---
title: Twenty Islands, None Twice
form: 2
quote: "I never go to the same place twice. This makes it very hard to find my umbrella."
by: "A guest at supper"
---

Twenty cards lay on the table, and they all said the same: *Do come to supper. Do not come twice.*

The second sentence is good manners in the Archipelago. A guest who comes again shows that he did not get enough the first time. So the twenty islands had agreed on a supper with twenty courses, one on each island. Soup and coats were on island A, and there the four guests had to be back at the end of the evening to fetch the coats. In between they were to visit each other island exactly once. The order was left to them.

![Figure 1. The twenty islands with the letters from A to T. The thirty bridges are the lines. Three of them end at each island.](figs/01-en.svg)

## Yesterday's rule

"That won't work," said Oliver, before the first coat was on. He had the rule of the last tale in his head, and he had counted: three bridges at each island. Twenty islands, all odd, and more than two odd places are not allowed. He was already looking for writing paper to send their regrets.

Alice stopped him. The rule was right, but it answered another question.

| | The inspection | The supper |
|---|---|---|
| Used exactly once | each bridge | each island |
| May be left out | nothing, not even one bridge | bridges, as many as one likes |
| May be repeated | islands | nothing, but the end is the beginning |

A round trip over twenty islands has twenty bridges. The other ten nobody needs. At each island one comes in over one bridge and goes out over a second, and the third may lie there and rest. That three is odd disturbs nobody.

So the numbers of the bridges say nothing here. Four small maps show it. For two of them all numbers are even, so that a walk over all bridges leads home again, and for two they are not. And in both pairs there is one map with a round trip over all islands, and one without.

![Figure 2. Four small maps. The first line says whether one can cross each bridge once and come home, the second whether one can visit each island once and come home.](figs/02-en.svg)

| Map | Bridges at the islands | Each bridge once and home | Each island once and home |
|---|---|---|---|
| ring of four | 2, 2, 2, 2 | yes | yes |
| bow | 2, 2, 4, 2, 2 | yes | **no**, the middle comes twice |
| square with cross | 3, 3, 3, 3 | **no** | yes, round the outside |
| star | 1, 1, 1, 3 | no | no |

In this tale a round trip always means this: it visits each place exactly once and ends where it began. Its name is **Hamiltonian cycle**. A way that visits each place once, but does not come home, is a **Hamiltonian path**.

## Twenty courses and no coat

Alice put a finger on island A, as she had done in the sand. The finger went round the outside, over B, C, D and E, then along the next ring, N, O, F, G, H, I, J, K, L, M, and at last inside, S, R, Q, P, T. Twenty islands, none twice!

But T is in the very middle, and its three bridges lead to O, P and S. The coats hung on A. This was a Hamiltonian path and no cycle, and the evening would have ended in shirtsleeves.

![Figure 3. Two attempts. Left: all twenty islands, but no bridge from T to A. Right: a round trip that ends at A.](figs/03-en.svg)

What had been the mistake? That is the unpleasant part. No step looked wrong. In the last tale one could go on without thinking, and got stuck only at the right place. Here an early turn can spoil the end, and one does not notice it until the end.

So Alice went back step by step and tried other turns, and at last she had it:

*A, B, C, D, E, N, M, L, K, J, I, H, G, P, Q, R, S, T, O, F, A.*

**Whoever says "yes" has only to show the round trip.** The others can check it in two minutes. One reads the twenty letters and sees that none is missing and none stands there twice, and one finds each of the twenty bridges on the map.

## How long is the search?

With a finger and some luck it took ten minutes. Oliver wanted to know what happens without luck, if one simply tries everything.

From A there are three ways to go. At each later island one has come over one bridge, so at most two are left to choose from. There are nineteen steps, one with three choices and eighteen with two. That is at most $3\cdot2^{18}=786\,432$ ways. Many end earlier, because an island would come twice, but one has to try them in order to know this. A machine laughs at that. Then come ten islands more:

| Islands, with three bridges each | Ways to try, at most |
|---:|---:|
| 20 | 786 432 |
| 30 | 805 306 368 |
| 40 | 824 633 720 832 |
| 100 | a number with 30 digits |

Each ten islands more mean ten more choices between two, and so the number grows by the factor $2^{10}=1024$. Cleverer searches leave out a great deal of this. But a method that is fast on *every* map, as the counting of odd places was in the last tale, nobody knows. And nobody has proved that there is none. This we have to take on trust from the people who study such searches.

![Figure 4. Ten islands more make the search about a thousand times longer. The bars seem to grow only a little, because each step to the right means "times 1000".](figs/04-en.svg)

## How one says no

While they were eating the fish on island K, a boy brought one more card. In the next bay three fishing huts stand in the water, and two landings. From each hut a bridge leads to each landing, and there are no other bridges. The people there wanted a breakfast with five courses, home at the end and nobody twice.

This time Alice could say no, and she did not have to try all orders. She took away the two landings in her mind. What is left? Three huts, each alone in the water, three pieces.

But what is left of a round trip, if one takes two places out of it? A ring with two gaps falls into two pieces at most, and each piece still hangs together by its bridges. But no bridge joins two huts, so each piece can hold one hut at most. Two pieces, two huts: the third would stay without guests.

![Figure 5. Left: the two landings and the three huts. Middle: without the landings there are three pieces. Right: a ring without two places has only two pieces.](figs/05-en.svg)

**If one removes some places, and more pieces are left than one has removed places, then there is no round trip.** The bow from the table is such a case as well: remove the one island in the middle, and two pieces are left.

This is a good reason for a "no", but it is not always there. A well-known map is named after Julius Petersen: five islands in a ring outside, five inside that are joined like a five-pointed star, and from each outer island a bridge to the inner one beside it. Whatever one removes there, never more pieces are left than places are gone. And yet it has no round trip, as one finds by trying all ways. So if the test finds nothing, we know nothing.

## How one can promise a yes

At the cheese, on island R, the hostess asked how the islands ought to build, so that every guest finds a round trip, on whatever map. Professor Abel put down his fork, for to this there is an answer. **If there are $n$ islands, three or more, and each one has bridges to at least $n/2$ other islands, there is always a round trip.** Six islands with three bridges each, for example.

The reason is the longest one of this chapter. Whoever wants to believe the professor for today can go on at the cake on island F.

To see why, one lays a rope over the map, along bridges from island to island, and over no island twice. It shall be a rope that is as long as possible. On the six islands of the picture it has passed 1, 2, 3, 4, 5 and 6.

Look at the left end. All bridges from there lead to islands under the rope. If one led elsewhere, the rope could be made longer. The same holds for the right end. Now we put marks into the gaps between neighbours on the rope:

| End | Its bridges lead to | Mark goes | Marked gaps |
|---|---|---|---|
| left end, 1 | 2, 4, 5 | before the island | 1-2, 3-4, 4-5 |
| right end, 6 | 5, 3, 2 | behind the island | 5-6, 3-4, 2-3 |

These are six marks, but the rope has only five gaps. So some gap has two marks, here the one between 3 and 4. One end alone never marks a gap twice, because its bridges lead to different islands. So one mark comes from the left end and one from the right end. That means: there is a bridge from 1 to 4, and there is a bridge from 6 to 3. Now one cuts the rope in this gap and lays it anew, from 1 to 3 as before, from 3 over to 6, back to 4, and from 4 home to 1.

![Figure 6. Above: the rope with the marks. The gap between 3 and 4 has two. The marks 1-2 and 5-6 come from bridges on the rope itself. Below: the rope is cut there and becomes a ring.](figs/06-en.svg)

It works in the same way for $n$ islands. The two ends give at least half of $n$ marks each, together at least $n$. The rope covers at most $n$ islands, so it has at most $n-1$ gaps. One gap must have two marks, and the rope becomes a ring.

Could an island lie outside this ring? With so many bridges the whole map is in one piece, as we saw in tale 10.2. So some bridge would lead from the ring to an island outside. Then one could open the ring at that place and hang the new island on, and this rope would be longer than the longest one. That cannot be. So the ring visits all.

This promise asks a great deal: with twenty islands, ten bridges at each. The islands of this evening had only three each, and still there was a round trip. **The condition is enough, but it is not needed.** If it fails, one has to search again.

## The road so far

![Figure 7. The same words as in the last tale, and another question.](figs/07-en.svg)

On F, the twentieth island, there was cake, and Alice gave a toast, because somebody has to:

::: {.verse}
**A Toast at the Twentieth Table**

| One piece, two odd at most: you may
|     Cross every bridge, and that is all.
| To see each island in one day,
|     You try, and turn, and hit a wall.
|
| If someone shows a way, you see
|     In two short minutes that it's true.
| If no one does, then wait and see:
|     There may be one that no one knew.
|
| So here's to those who search and trace
|     And start again from A, unbowed,
| And here's to coats, that keep their place
|     While we go round, and sing aloud.
:::

From F it is one bridge to A, and there hung the coats, all four. In the pocket of her own Brennisk found a delivery note. Eleven new bridges had arrived for the new quarter, finished and painted, and each had a red end and a white end. A landing takes only one colour. How does one have to paint the landings, so that every bridge fits?

## The mathematical secret

> A **Hamiltonian cycle** of a graph is a cycle that contains every vertex. A **Hamiltonian path** is a path that contains every vertex.
>
> **To say no.** If a graph has a Hamiltonian cycle and one removes $k$ vertices, with $k$ at least $1$, then at most $k$ pieces are left. So more than $k$ pieces mean that there is no Hamiltonian cycle. At most $k$ pieces prove nothing.
>
> **Theorem of Dirac.** If a graph has $n\ge3$ vertices, and each vertex has at least $\dfrac n2$ neighbours, then it has a Hamiltonian cycle. The condition is enough, but it is not needed.

How to read the signs: $n$ is the number of the vertices, and $k$ the number of those that one takes away together with their edges. The line in $\dfrac n2$ means "divided by". For an odd number of vertices, for example $n=7$, each one needs at least $3.5$ neighbours, so four. Bridges between the same two islands count only once here, for what counts is the number of neighbours.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Hamiltonian cycle | Twenty courses and home to the coats | Each place exactly once |
| Not Euler's question | The third bridge may rest | To keep the two rules apart |
| Yes | Show the list of letters | Checked in two minutes |
| No | Two landings gone, three huts left | A reason in place of a long search |
| No fast method is known | Ten islands more, a thousand times longer | To know why the search takes so long |
| Dirac | Six marks in five gaps | A promise if there are many bridges |

## Think about it

1. Eight islands lie like the corners of a cube, and the edges are the bridges. Is there a round trip? Does the promise with the half hold here?
2. Three landings and four huts: each hut has a bridge to each landing, and there are no others. Is there a round trip?
3. Why can the $n/2$ in the promise not be made a little smaller? Look at the two landings and the three huts.

::: {.answers}
**Answers.** 1. Yes: go round three edges of the floor, up, round three edges of the ceiling, and down. The promise asks for four bridges at each of the eight islands, and there are only three, so it says nothing. 2. No. Without the three landings four pieces are left. 3. There $n=5$, and each place has at least two bridges. That is only a little less than $2.5$, and there is already no round trip.
:::

## History notes

**A game that hardly anybody bought.** In 1857 William Rowan Hamilton described a game at a meeting of the British Association in Dublin. It is played on the edges of a dodecahedron, a solid with twelve faces and twenty corners. The corners have letters that stand for towns, and one has to find a route that visits each town exactly once. The map of this tale is the same solid, pressed flat. The game was sold to a maker of chess sets for 25 pounds and patented in London in 1859. Very few copies were sold.

*Source: MacTutor, "Mathematical games and recreations"; W. W. Rouse Ball, Mathematical Recreations and Essays, Project Gutenberg 26839, on the Hamiltonian game.*

**A million for a method.** Whether there is a fast method for all such round trips belongs to one of the seven prize problems that the Clay Mathematics Institute named in the year 2000. It is called "P versus NP": is everything that can be checked quickly also quick to find? For a solution the institute offers a million dollars. Dirac's theorem with the half is from 1952.

*Source: Clay Mathematics Institute, "P vs NP"; G. A. Dirac, "Some Theorems on Abstract Graphs", Proceedings of the London Mathematical Society (3) 2 (1952), pages 69 to 81.*
