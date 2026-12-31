---
title: The Net inside the Net
form: 2
quote: "They gave me a ribbon, a railing and a speech. Nobody mentioned a cable."
by: "The bridge from Cal to Gor"
---

All eleven bridges were opened on the same morning. Each had its own ribbon, but there was only one pair of scissors, so it took until evening.

These are the bridges between the seven islands: Arn to Bor, Arn to Dun, Bor to Cal, Bor to Dun, Bor to Eld, Cal to Eld, Cal to Fyr, Cal to Gor, Dun to Eld, Eld to Fyr and Fyr to Gor. From now on the cables that carry the light are to hang under the bridges, where no ice can reach them. No cable goes through the open sea any more. A cable may hang only where a bridge is.

Alice drew the map, a dot for each island and a line for each bridge. (In Chapter 10 the word *bridge* had another meaning: a line without which the graph falls apart. Here a bridge is simply something that one walks over.) The light works are on Fyr, as before. And as before, six cables are enough for seven islands if they form a tree, a net in one part and without a ring.

![Figure 1. The seven islands and the eleven bridges.](figs/01-en.svg)

But this time nobody may choose the lines freely. The question is whether there is such a net *inside* the bridges. A tree that uses only lines of a given graph, and that reaches all of its dots, is called a **spanning tree** of the graph. In our tale it is the net of cables inside the net of bridges.

## Five bridges get nothing

Oliver did it by subtraction. Eleven bridges, six cables: so five bridges get none. And because he wanted to be fair to all, he let a hat decide. Out of the hat came Arn to Dun, Bor to Cal, Bor to Dun, Cal to Gor and Fyr to Gor.

![Figure 2. Six cables under the bridges that were left. Gor is dark, and C, E, F form a ring.](figs/02-en.svg)

Six cables were hung, and Gor remained dark. Both bridges of Gor had been in the hat. Five cables would have been enough for the six other islands. So one of the six had to be a spare one: Cal, Eld and Fyr formed a ring.

So the right number of cables is not enough. There are $462$ ways to choose five bridges out of eleven, and in $318$ of them somebody stays dark. (Both numbers come from a machine that tried all of them. For the time being you must believe it. In tale 11.7 we shall find a way to get them with a pencil.) A hat is no good here. One needs a rule that says which bridge can do without.

## First way: open the rings

Dallisk began with too much. In her thoughts she hung a cable under each of the eleven bridges. So everybody had light, but there were rings. Then she looked for a ring and took *one* cable away from it.

May one do this? The two ends of this cable are still joined, along the rest of the ring. Whoever went over this cable before now walks the long way round it, and gets to the same places. So all islands still hang together. This works for a cable that lies on a ring, and only for such a one.

| Step | Ring that she saw | Cable that goes | Cables left |
|---:|---|---|---:|
| 1 | A, B, D | A to D | 10 |
| 2 | B, D, E | B to D | 9 |
| 3 | C, E, F | C to E | 8 |
| 4 | C, F, G | C to G | 7 |
| 5 | B, C, F, E | B to C | 6 |

![Figure 3. The eleven cables, and then five times one cable less. The orange cable is the next to go. At the end there is no ring.](figs/03-en.svg)

There cannot be a sixth step. Each step takes away a cable, so at some time it must end, and it ends only when there is no ring left. What is left then is in one part and has no ring, so it is a tree. It reaches all seven islands, for no island was ever lost. Dallisk was able to choose at each step, and with other choices she would have got another net. But she would always have made five steps, because every tree on seven islands has six cables.

::: {.verse}
**Which Cable May Go**

| Find one round trip upon the map,
|     Then let one cable go.
| Its ends still have the long way round,
|     And not one lamp burns low.
|
| Find one more ring, and do the same,
|     Until no ring is there.
| Then stop. For each one that is left
|     Is one you cannot spare.
:::

## Second way: let it grow

For the first way one must see rings, and for this one needs the map. Alice looked for a way that needs no map. She started on Fyr with the cables on a cart, and she made only one rule: *hang a cable under a bridge if it leads to an island that has no light yet.*

With this rule each cable brings exactly one new island. After six cables all seven islands are bright. A ring can never arise, because the last cable of a ring would lead to an island that already has light. And she cannot get stuck too early: as long as some island is dark, there is a bridge from a bright island to a dark one, since the bridges join all islands together.

In which order she walks is not laid down. In Chapter 10 we met two orders for looking through a graph. In the first one she visits all neighbours of Fyr, then their neighbours, and so on: this is breadth-first search. In the second she goes on as far as she can, and turns back only when nothing new is left: this is depth-first search. If she can choose, she takes the first island in the alphabet.

| Order | The cables, one after the other |
|---|---|
| All neighbours first | F to C, F to E, F to G, C to B, E to D, B to A |
| As far as possible first | F to C, C to B, B to A, A to D, D to E, then back over A and B to C, and C to G |

![Figure 4. Two nets that grew from F. Left, all neighbours first. Right, as far as possible first. The numbers show the order.](figs/04-en.svg)

Both are spanning trees, and they are different ones. In the left net each island is as few cables away from the wheel as the bridges allow, and this is so on every map: if all neighbours come first, the near islands are reached before the far ones. The right net gives no such promise. There the light for Eld goes all round by Cal, Bor, Arn and Dun, although Eld lies next door to Fyr.

So the question of the winter has an answer, and there are two ways to it: **if a graph hangs together, it has a spanning tree.** The other way round is easy. If it has one, then one can get from each dot to each other dot in the tree, so the graph hangs together. If there were an eighth island without a bridge, there would be no net for all eight. Then each part of the graph has its own tree, and together these trees are a **spanning forest**.

## Change one for one

In April, Dallisk hung the old net again: Arn to Bor, Bor to Eld, Dun to Eld, Eld to Fyr, Cal to Fyr, Fyr to Gor. In May the mast of a ship caught the cable under the bridge from Bor to Eld and carried it off. Arn and Bor were dark.

Must there be a new cable under the very same bridge? Without this cable the net is in two parts, Arn and Bor on one side and the five others on the other. Every cable that leads across from one side to the other joins them again. Four bridges lead across: Bor to Eld, but also Arn to Dun, Bor to Dun and Bor to Cal. Dallisk went at night and took the bridge that was nearest to her bed.

![Figure 5. The cable from B to E is lost. Each of the four orange bridges can join the two parts again.](figs/05-en.svg)

One can also turn this round, and then nobody is in the dark for a second. Suppose that the net is whole, and the bridge from Bor to Eld is to be painted. *First* Dallisk hangs one more cable, say from Arn to Dun. Now there is a ring, and only one. For a ring must use the new cable, as there was none before, and in the tree there is just one way from Arn to Dun, by Bor and Eld. So the ring is Arn, Bor, Eld, Dun. *Then* any one of its cables may be taken away, and Bor to Eld is one of them.

![Figure 6. The new cable from A to D closes one ring. Each of the four cables on the ring can go, but none of the others.](figs/06-en.svg)

This is the **exchange**: one more, one ring, and one less from this ring. The result is again a spanning tree.

## How many nets are there?

How many spanning trees a graph has is a question of its own. We count two of them as different if a bridge has a cable in one and none in the other.

If the graph is a tree, there is one, the graph itself. If it is one ring with $n$ islands, exactly one cable must be missing, and that can be any of the $n$. So there are $n$. Now take only the four islands Arn, Bor, Dun and Eld with the five bridges between them. A net needs three cables. The number of ways to choose three things out of five is written $\binom{5}{3}$. One can choose a first, a second and a third bridge in $5\cdot4\cdot3=60$ ways, but each choice of three bridges is then counted in $6$ orders, so $\binom{5}{3}=\frac{60}{6}=10$. (The $462$ from the beginning is a number of the same kind, $\binom{11}{5}$.) Three cables on four islands fail only if they close a ring, and with three cables this can only be a ring of three islands. There are two such rings: Arn, Bor, Dun and Bor, Dun, Eld. So there are $10-2=8$ nets.

![Figure 7. All ten choices of three bridges out of five. Two of them are rings, and they leave an island dark.](figs/07-en.svg)

There is a net inside a net in the walls of many offices too. Computers hang together there through boxes that are called switches. People lay more cables between the switches than are needed, so that one may break. But a message to all would run round and round in a ring of cables and never come to rest. So the switches agree with each other on a spanning tree. They use only its cables, and the others wait. If a cable breaks, one of those that wait comes in. That is Dallisk's repair at night, and nobody has to get up for it.

## The road so far

![Figure 8. The way of this tale.](figs/08-en.svg)

::: {.verse}
**The Exchange**

| Hang one more cable in the net:
|     One ring is what you see.
| Take any cable off that ring,
|     And once more there's a tree.
:::

The mayors had listened to all this with patience. Then the mayor of Dun put his hand up and asked what it would cost, for under a long bridge there hangs a long cable. All these nets give light. Which one is the cheapest?

## The mathematical secret

> A **spanning tree** of a graph $G$ is a tree that has all vertices of $G$ and whose edges are edges of $G$. A graph has a spanning tree exactly when it is connected.
>
> **Way one.** As long as a connected graph has a cycle, remove an edge of a cycle. The graph stays connected, and at the end a spanning tree is left. With $n$ vertices and $m$ edges this takes $m-n+1$ steps.
>
> **Way two.** Start at one vertex of a connected graph. As long as a vertex is not reached, add an edge from a reached vertex to one that is not reached. After $n-1$ edges this is a spanning tree. Breadth-first and depth-first search are two ways to do it.
>
> **Exchange.** Let $T$ be a spanning tree of $G$, and let $e$ be an edge of $G$ that is not in $T$. Then $T+e$ has exactly one cycle. For each edge $f$ on this cycle, $T+e-f$ is a spanning tree of $G$.
>
> The number of spanning trees of $G$ is written $\tau(G)$. A tree has $\tau=1$, and a cycle with $n$ vertices has $\tau=n$.
>
> A graph that is not connected has a **spanning forest**: one spanning tree in each component.

Read $T+e-f$ as "$T$ with the edge $e$ and without the edge $f$". The sign $\tau$ is the Greek letter tau, and it stands here for the number of trees.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Spanning tree | A net of cables under a net of bridges | Joins all dots of a given graph with as few lines as possible |
| Open a ring | Five cables go, and nobody is dark | Finds a spanning tree when one has the map |
| Let it grow | The cart with the cables, starting on Fyr | Finds one without a map |
| Repair across the gap | The mast in May, and four bridges | Any line between the two parts will do |
| Exchange | The bridge that is to be painted | Leads from one tree to another without darkness |
| Choose, then take away the rings | Ten choices, two of them wrong | Counts the spanning trees of a small graph |

## Think about it

1. A graph hangs together and has $10$ dots and $14$ lines. How many lines must one take away to get a spanning tree, and why does this number not depend on the choice?
2. Two triangles have one dot in common and nothing else. How many spanning trees does this graph have? Try to find a reason without drawing them all.
3. What does it mean for a bridge of the islands if *every* spanning tree needs it?

::: {.answers}
**Answers.**

1. Each tree on ten dots has nine lines. So $14-9=5$ lines go, whichever they are.
2. In each triangle exactly one line must be missing: if none is missing there is a ring, and if two are missing, a dot is cut off. The choice in one triangle does not disturb the other. So there are $3\cdot 3=9$ spanning trees.
3. Without this bridge there would be no net at all, so without it the islands would not hang together any more. The bridge lies on no ring. Such a line is just what was called a bridge in Chapter 10.
:::

## History notes

**The tree in the wires.** In 1980 the engineer Radia Perlman came to the Digital Equipment Corporation, and was given a problem about networks in which computers share information. She very quickly found a solution, the Spanning Tree Protocol. A network may have more connections than it needs. The protocol finds a spanning tree in it and switches off the links that are not part of the tree. So there is a single active path between each two points of the network, and the other links are still there as a reserve.

*Source: Lemelson-MIT Program, "Radia Perlman", lemelson.mit.edu/resources/radia-perlman, opened on 31 December 2026.*
