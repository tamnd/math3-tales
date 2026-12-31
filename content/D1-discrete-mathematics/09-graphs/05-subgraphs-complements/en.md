---
title: The Map of the Missing Bridges
form: 2
quote: "I have never built a bridge in my life, and I need a whole shelf for it."
by: "The author of the thickest book in the map room"
---

The thickest book in the map room was about bridges that are not there. It lay on a table of its own, because the shelf had given way. "The harbour has a hundred islands and a hundred and fifty bridges," the map clerk explained. "The bridges fit on two pages. My great-aunt wrote down the others."

Every pair of islands without a bridge had an entry in it, and there were $4800$ entries. For a hundred islands have $100\cdot99/2=4950$ pairs, and only $150$ of them have a bridge. The great-aunt had worked on it for thirty years, and she had written the last entry on her ninetieth birthday.

This morning two notes lay on top of the book. The first said: Cattisk will be painted and is closed until Friday, please send a map without it. The second came from the ferrymen. By an old rule of the harbour a ferry may run between two islands only if there is no bridge between them, and the ferrymen asked for a map of the ferries that are allowed. Oliver took the first note and Alice took the second. What may one take out of a map? And can one draw what is not there?

## Bridges that end in the water

The two notes were about the five outer islands. As always in this chapter, an island is a dot and a bridge is a line, and it does not matter where the dots are drawn. The dots are $a,b,c,d,e$, for Allisk, Borrisk, Cattisk, Dunnisk and Emmisk. The lines are $ab,ac,bc,cd,de$.

Oliver rubbed out Cattisk. He did it thoroughly, and then he hung the map up to dry.

![Figure 1. Oliver's map. Three bridges lead to a place where there is no island.](figs/01-en.svg)

::: {.verse}
**The Three Bridges**

| He took the island from the chart
|     And left its bridges three.
| A carter drove his horse and cart
|     Politely out to sea.
|
| So when an island goes away,
|     Its bridges go as well.
| A bridge needs two good shores to stay,
|     As any horse can tell.
:::

A line is a pair of dots. If one dot of the pair is gone, there is no pair. So with $c$ the three lines $ac$, $bc$ and $cd$ had to go too, and what remains is $a,b,d,e$ with $ab$ and $de$. In the other direction there is no such duty. If only the bridge $cd$ is closed, Cattisk and Dunnisk stay where they are.

This gives a name. A **subgraph** of a graph $G$ has some of the dots of $G$ and some of its lines, and each line that stays keeps both its ends. One writes $H\subseteq G$, "$H$ is contained in $G$".

| What one takes | What one has | Subgraph? |
|---|---|---|
| Dots $a,b,d,e$, lines $ab,ac,bc,cd,de$ | Three lines that end in the water | No |
| Dots $a,b,d,e$, lines $ab,de$ | The map without Cattisk | Yes |
| All five dots, lines $ab,ac,bc,de$ | The bridge $cd$ is closed | Yes |
| Dots $a,b,c$, lines $ab,bc$ | Three islands, and $ac$ is left out | Yes |

![Figure 2. Three subgraphs of the same map. What was taken away is dashed and grey.](figs/02-en.svg)

Two kinds are used so often that they have names of their own. If all dots stay and only lines may go, the subgraph is called **spanning**. That is the map for closed bridges, as in the third row of the table. If one chooses the dots and then has to keep each line between them, the subgraph is called **induced**. That is the map for closed islands. If $S$ is the set of the dots that one keeps, one writes $G[S]$. The second row of the table is $G[\{a,b,d,e\}]$. The fourth row is neither of the two. It does not have all dots, for $d$ and $e$ are missing. And it does not have every line between its dots, for $ac$ is missing.

## Two inspectors

Among the old papers Oliver found a quarrel. Four islands $p,q,r,s$ in the north have a bridge between every two, six bridges in all. The town had sent two inspectors with the question: "Does this map contain a ring of four?" The first had written *yes*. The second had written *no*. Each had added a remark about the eyes of the other one.

![Figure 3. The four islands with six bridges. The first inspector drew the ring p, q, r, s in orange. The dashed grey lines are the bridges that he closed.](figs/03-en.svg)

The first inspector had the bridges in his care. He could close $pr$ and $qs$, and then the ring $p,q,r,s$ was left. The second had the islands in his care. He could close islands, but the bridges between open islands stayed open. With four open islands he always has six bridges, and with three he has three. He never gets a ring of four.

Both are right. The map contains a ring of four as a subgraph, and it does not contain one as an induced subgraph. In books, "contains" without another word mostly means the first. If it matters, one had better ask.

They also counted how many maps each of them can make. The first decides for each of the six bridges, open or closed, and that gives

$$2\cdot2\cdot2\cdot2\cdot2\cdot2=2^6=64$$

spanning subgraphs. The second decides for each of the four islands. That gives $2^4=16$, and he does not count the map on which everything is closed, so he has $15$. Each of his maps is again complete, that is, every two of its dots are joined.

## The other map

Meanwhile Alice had begun with the ferries. She was going to sail out with a notebook and ask on each island. "But we have the map," Oliver said. "It says where the bridges are, so it says where they are not." He was right, and for once nobody had to get wet.

Five dots have $5\cdot4/2=10$ pairs. Five of them have a bridge. The other five are $ad,ae,bd,be,ce$, and there the ferries may run. In Figure 4 the dots stand in a circle, so that no line hides another.

![Figure 4. On the left the bridges, on the right the ferries. Each pair stands on exactly one of the two maps.](figs/04-en.svg)

The graph on the right is the **complement** of the graph on the left. It has the same dots, and two dots are joined in it exactly when they are not joined in $G$. One writes $\overline G$ and says "G bar". The word means what fills up the rest.

| Island | Bridges to | Ferries to | Together |
|---|---|---|---:|
| $a$ | $b,c$ | $d,e$ | $2+2=4$ |
| $b$ | $a,c$ | $d,e$ | $2+2=4$ |
| $c$ | $a,b,d$ | $e$ | $3+1=4$ |
| $d$ | $c,e$ | $a,b$ | $2+2=4$ |
| $e$ | $d$ | $a,b,c$ | $1+3=4$ |

The last column is no accident. For each island there are four others, and each of them is reached either by a bridge or by a ferry, and not by both. With $n$ dots the two degrees add up to $n-1$. In the same way each pair belongs to exactly one of the maps. If $G$ has $m$ lines and $\overline G$ has $\overline m$ lines, then

$$m+\overline m=\frac{n(n-1)}2$$

And if one makes the complement of the complement? The pair $ab$ has a line in $G$, so it has none in $\overline G$, so it has one again in the complement of $\overline G$. For $ad$ it goes: none, one, none. The old map is back. The great-aunt's thick book and the two thin pages therefore say the same thing. This is useful: of two such maps one can keep the one with fewer lines.

## Friends become strangers

The islands $a,b,c$ are all joined to one another. Such a set of dots is called a **clique**, like a group of friends who always sit together. On the ferry map there is no line at all between $a$, $b$ and $c$. A set of dots without a line between them is called **independent**.

This is always so. If every pair in a set is joined in $G$, no pair in it is joined in $\overline G$, and the other way round. So one search does the work of two. The harbour master once needed a crew without quarrels. On his map a line joined two sailors who could not stand each other, and he looked for an independent set. His wife drew the complement, where a line joins two who get on, and looked for a clique. They found the same three men.

Take a graph with two sides, as in Chapter 9.4, that has all bridges between the sides. Its complement falls into two pieces. In Figure 5 two islands lie on one shore and three on the other, and all six bridges between the shores are there. So the ferries run only along the shores: one ferry on the first and three on the second.

![Figure 5. Every bridge from shore to shore is there, so the ferries stay on their own shore.](figs/05-en.svg)

Can a map look like its own complement? Then both have the same number of lines, and together they have all pairs. So $n(n-1)/2$ must be even. For six dots that is $15$, and it cannot be. For four dots it is $6$, three lines for each. Take a path with the lines $12,23,34$. The missing ones are $13,14,24$, and if you go from $3$ to $1$, to $4$ and to $2$, you walk along all of them. It is a path with four dots again.

![Figure 6. A path with four dots, and what it leaves out. The walk 3, 1, 4, 2 is a path too.](figs/06-en.svg)

## The road so far

![Figure 7. A graph and its complement share out all the pairs.](figs/07-en.svg)

The painters got their map, the ferrymen got theirs, and the thick book got a new shelf. In front, on the empty page, Alice wrote what she had learned from it.

::: {.verse}
**The Two Maps**

| One map shows where the bridges go,
|     The other where they fail.
| And where there is no bridge to show,
|     The ferries set their sail.
|
| Lay one upon the other now,
|     No pair is left alone.
| Each two are joined, and this is how:
|     By water or by stone.
:::

Oliver was still trying small maps, to see what they leave out. He drew a ring of five pins, $1,2,3,4,5$. The missing lines were $13,24,35,14,25$, and on the paper stood a star with five points, a **pentagram**. "A new map," he said, and reached for a new sheet. Alice counted. Five dots, five lines, two lines at each dot, on the ring and on the pentagram. Is it really a new one?

## The mathematical secret

> **Subgraph:** $H$ is a subgraph of $G$, written $H\subseteq G$, if all vertices and all edges of $H$ belong to $G$. As $H$ is a graph, each edge of $H$ has both its ends in $H$.
>
> **Spanning subgraph:** a subgraph that has all vertices of $G$.
>
> **Induced subgraph:** for a set $S$ of vertices, $G[S]$ has the vertices $S$ and all edges of $G$ with both ends in $S$.
>
> **Complement:** $\overline G$ has the same vertices as $G$. Two different vertices are joined in $\overline G$ exactly when they are not joined in $G$.
>
> **Two sums:** if $G$ has $n$ vertices, $m$ edges and $\overline G$ has $\overline m$ edges, then $m+\overline m=n(n-1)/2$. At each vertex the degrees in $G$ and in $\overline G$ add up to $n-1$.
>
> **Clique and independent set:** in a clique every two vertices are joined, in an independent set no two are. A clique of $G$ is an independent set of $\overline G$, and an independent set of $G$ is a clique of $\overline G$.

All graphs here are simple, as in Chapter 9.2: between two dots there is at most one line. With twin bridges the question "which lines are missing" would have no answer.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Subgraph | No bridge ends in the water | Cut a map without breaking it |
| Spanning | Closed bridges, open islands | Look for a cheaper net |
| Induced | Closed islands | Look at a group as it really is |
| Complement | The book of what is not there | Turn "not" into a line |
| Two sums | A bridge or a ferry | Check a complement without drawing it |
| Clique, independent set | Friends who become strangers | Find one by looking for the other |

## Think about it

1. A ring of six dots has six lines. How many lines has its complement, and what are the degrees there?
2. A graph can wear the hats of Chapter 9.4: each line has a red and a white end. You take a subgraph of it. Can that wear the hats too?
3. In a graph with $20$ dots each dot has degree $17$. Which of the two maps would you rather draw, and how many lines does it have?

::: {.answers}
**Answers.** 1. It has $15-6=9$ lines. In the ring each degree is $2$, so in the complement each is $5-2=3$. 2. Yes. Leave each hat on its dot. The lines that remain are lines of the old graph, and they still have a red and a white end. 3. The complement. There each degree is $19-17=2$, and by the handshake lemma it has $20\cdot2/2=20$ lines. The other map has $190-20=170$.
:::

## History notes

**How many are their own opposite?** A graph that has the shape of its complement is called self-complementary. In 1963 the mathematician R. C. Read published a paper about their number. If two graphs of the same shape count as one, there is one such graph with one dot, none with two or three, one with four, which is the path of this tale, and two with five. Six and seven dots give none, eight dots give $10$, nine give $36$ and twelve give $720$. The gaps come from the sum of this tale: for six and seven dots $n(n-1)/2$ is $15$ and $21$, and an odd number of lines cannot be shared equally.

*Source: The On-Line Encyclopedia of Integer Sequences, sequence A000171, which names R. C. Read, "On the number of self-complementary graphs and digraphs", Journal of the London Mathematical Society 38 (1963), read on 31 December 2026.*
