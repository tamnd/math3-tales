---
title: The Ring and the Pentagram
form: 2
quote: "It was a ring when I lay down on it. What it is now is not my business."
by: "The cat Euclid, as the map clerk understood him"
---

For each new map the map clerk paid one silver coin, and Oliver had brought two maps. One was a ring of five dots. The other was the pentagram that the ring leaves out, with the same five dots. (It has five points, and no dot in the middle, so it is not a star in the sense of Chapter 9.4.) He put them side by side on the counter and held out his hand.

The map clerk laid down one coin. She kept the second between two fingers and looked from one map to the other. "The notice says *new*," she said. "Is this one new?" The people of the town had brought her many maps in thirty years, and some had brought the same one four times, once upside down and once with flowers.

Oliver pointed at the paper. A ring is round and a pentagram has points, and a child can tell them apart. But an earlier rule of the room was against him. A graph is dots and lines, and the drawing does not matter. So when are two graphs the same, if one may not look at them?

## Pins that move, threads that stay

![Figure 1. The two maps on the counter. The dots stand at the same places, and the lines are different.](figs/01-en.svg)

The map clerk fetched a wooden plate with many holes, five pins and five rubber threads. Oliver set up his ring. Pin $1$ was tied to $2$, $2$ to $3$, $3$ to $4$, $4$ to $5$ and $5$ to $1$. Now everybody could pull out pins and put them into other holes. There was one rule: no thread may be untied.

What can happen to a map under this rule? A thread gets longer or shorter and crosses other threads. But whoever was tied together stays tied together, and whoever was not is still not. Can the ring be made to look like the pentagram in this way? Try it, with a pencil or with five coins, before you go on.

![Figure 2. Four pictures of one plate. Pins 2 and 3 change places, then 3 and 5, then 4 and 5. No thread was untied.](figs/02-en.svg)

It can. On the last plate the threads of the ring lie like the pentagram.

::: {.verse}
**The Ring Dressed Up**

| The ring put on a pointed dress
|     And asked for one more coin.
| The clerk, who does not like to guess,
|     Said: "Show me whom you join."
|
| It named its neighbours, one by one,
|     And each had two, no more.
| The threads led round, and they were done
|     Where they had been before.
:::

## A list instead of a look

A plate cannot be sent in a letter, but a list can. Each dot of the ring gets a dot of the pentagram as its partner, and no partner is used twice. The last plate shows how. Lay it on the pentagram of Figure 1. Pin $2$ now stands where the pentagram has its dot $3$, so $3$ is the partner of $2$. Pin $3$ stands where the pentagram has its dot $5$. Such a pairing is written with a letter, here $f$, and one writes $f(2)=3$ and $f(3)=5$.

| Dot of the ring | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| Its partner in the pentagram | $1$ | $3$ | $5$ | $2$ | $4$ |

Now one goes through the lines of the ring and looks where they land.

| Line of the ring | $12$ | $23$ | $34$ | $45$ | $51$ |
|---|---|---|---|---|---|
| Its partners in the pentagram | $13$ | $35$ | $52$ | $24$ | $41$ |

The pentagram has the lines $13,24,35,14,25$, and these are the five that stand in the table. So each line lands on a line. And the five gaps of the ring, the pairs without a line? The five dots of the pentagram make ten pairs as well. The lines have used up five of them, so the gaps land on the five that are left, and these are the gaps of the pentagram.

This is what "the same" means for graphs. Two graphs are **isomorphic** if there is a pairing of their dots for which two dots are joined in the first graph exactly when their partners are joined in the second. The word is Greek and means "of the same form". One writes $G\cong H$, and the pairing itself is called an **isomorphism**.

The second coin went back into the drawer.

## Why both directions

Oliver looked for a hole in the rule, because it had cost him a coin. "Exactly when" sounded like too much. Is it not enough that each line lands on a line?

Take the complete plate with five pins and all ten threads. Pair the ring with it in any way you like. Each line of the ring lands on a line, for there is a line everywhere. But dots $1$ and $3$ are not joined in the ring, and their partners are joined. By Oliver's rule the ring and the complete plate would be the same map, five threads and ten. So a gap must land on a gap too.

One pairing that works is enough. For our ring one can choose the partner of dot $1$ freely, in $5$ ways. Say it is $1$. In the pentagram $1$ is joined to $3$ and $4$, so the partner of dot $2$ must be $3$ or $4$, and then the threads lead on by themselves. That is $5\cdot2=10$ pairings that work, out of $5\cdot4\cdot3\cdot2\cdot1=120$.

## Three plates

At noon a box arrived with three plates from three villages. Each had six pins and nine threads. The map clerk laid three coins ready. Would they need three, or two, or one?

![Figure 3. The three plates. Which two are the same map?](figs/03-en.svg)

| Plate | Its lines |
|---|---|
| First | $12,23,13,45,56,46,14,25,36$ |
| Second | $ux,uy,uz,vx,vy,vz,wx,wy,wz$ |
| Third | $12,23,34,45,56,16,14,25,36$ |

Oliver had learned his lesson. He did not look at the plates, he counted. Six dots, six dots, six dots. Nine lines, nine, nine. Each dot has degree $3$, on all three plates. Everything equal, so it is one map three times! He put two coins back into the drawer, very quickly, and was a little proud of it.

Stop here and look at the plates yourself. Was he right?

Alice was looking for dots that are all joined to one another. On the first plate $1,2,3$ are such a triangle, and $4,5,6$ are another one. On the second plate she found none, and there cannot be one. Its lines go only between $u,v,w$ and $x,y,z$. Of any three dots, two are in the same group, and these two are not joined.

A triangle is three dots with three lines. If one moves the pins, the threads go along and it is still a triangle. No moving of pins can make one or lose one. So the first plate and the second are two different maps, and one does not have to try a single one of the $6\cdot5\cdot4\cdot3\cdot2\cdot1=720$ pairings.

And the third plate? It has no triangle either, but this proves nothing yet. Alice looked at the numbers of its lines. In each line one number is odd and one is even. There are three odd dots and three even ones, so there are $3\cdot3=9$ such pairs, and the plate has nine lines. It has them all! So pair $1,3,5$ with $u,v,w$ and $2,4,6$ with $x,y,z$. Lines land on lines and gaps on gaps. The second plate and the third are the same map, $K_{3,3}$ from Chapter 9.4. The first is called the **prism**.

![Figure 4. The first plate and the third, after their pins were moved. The first has two triangles. The third stands in two rows, with the odd numbers on top, and it is the second plate.](figs/04-en.svg)

There were two maps, then, and two villages divided a coin. Oliver had put back one coin too many, and he had to ask for it.

## What equal numbers can say

A number or a property that is the same for all isomorphic graphs is called an **invariant**. The number of pins is one, and so are the number of threads and the list of degrees, for each pin takes its threads along.

| Invariant | First plate | Second plate | Third plate |
|---|---:|---:|---:|
| Dots | 6 | 6 | 6 |
| Lines | 9 | 9 | 9 |
| Degrees | all 3 | all 3 | all 3 |
| Triangles | 2 | 0 | 0 |

An invariant can only say no. If it differs, the maps are different. If it is equal, one knows nothing yet. For a yes one needs a pairing.

Chemists meet this every day. The formula $\mathrm{C_4H_{10}}$ says: four atoms of carbon, ten of hydrogen. A carbon atom has four lines and a hydrogen atom has one. There are two gases with this formula. Each has $14$ dots, $13$ lines, four times degree $4$ and ten times degree $1$. All these numbers agree. But in the first the four carbon atoms are a path, and in the other they are a star as in Chapter 9.4: one carbon atom is joined to the three others. That is an invariant too, because each pin takes its neighbours along, and it differs. They are two substances, butane and isobutane, and they behave differently.

![Figure 5. The two gases. Large dots are carbon, small dots are hydrogen. Only on the right is one carbon atom joined to three others.](figs/05-en.svg)

## The register

In the evening the map clerk opened her register, where each map stands once. How long can such a book get? With three dots called $1,2,3$ there are three pairs, and each is joined or not. That makes $2\cdot2\cdot2=8$ maps with names. Without names there are only $4$: no line, one line, two lines or three. For one line there are three maps with names, $12$, $13$ and $23$, but they turn into one another when one moves the pins. The same is true for two lines. So $1+3+3+1=8$ become $4$.

![Figure 6. The eight maps with the names 1, 2, 3. In each frame stand maps that turn into one another when the pins move.](figs/06-en.svg)

| Dots | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Maps with names | 1 | 2 | 8 | 64 | 1024 |
| Without names | 1 | 2 | 4 | 11 | 34 |

The first row of numbers is $2^{n(n-1)/2}$, as each pair is joined or not. For the second row nobody has a formula as short as this, and here a computer went through all cases.

## The road so far

![Figure 7. A yes by a pairing, a no by an invariant, and a count.](figs/07-en.svg)

On the last page of the register, below all the maps, stands a rule in the clerk's own hand.

::: {.verse}
**What Does Not Move**

| You move the pins, now left, now right,
|     You turn the plate about.
| The threads are tied to them so tight
|     That none of them falls out.
|
| So count. If numbers do not meet,
|     The maps are not the same.
| If all agree, then keep your seat
|     And match them, name by name.
:::

Euclid had spent the afternoon on the plate with the ring. When he got up, the pins stood in a heap at one edge, and the threads lay across each other like noodles. Nobody could have told what it was by looking, and still it was the ring. The map clerk wanted to put it into her register, and she stopped with the pen in the air. If the drawing says nothing, what does one write down?

## The mathematical secret

> **Isomorphism:** an isomorphism from a graph $G$ to a graph $H$ is a pairing $f$ that gives each vertex of $G$ one vertex of $H$ and uses each vertex of $H$ exactly once, so that for every two different vertices $u,v$ of $G$: $u$ and $v$ are joined in $G$ exactly when $f(u)$ and $f(v)$ are joined in $H$. If there is one, the graphs are **isomorphic**, written $G\cong H$.
>
> **Invariant:** a number or a property that is the same for any two isomorphic graphs. The number of vertices, the number of edges, the list of degrees and the number of triangles are invariants.
>
> **To prove yes:** give a pairing and check all pairs. **To prove no:** find an invariant that differs. Equal invariants alone do not prove that two graphs are isomorphic.
>
> **How many graphs:** on $n$ vertices with fixed names there are $2^{n(n-1)/2}$ simple graphs. The number of kinds, where isomorphic graphs count as one, is $1,2,4,11,34$ for $n=1$ to $5$.

A pairing that uses everything on both sides exactly once is also called a **bijection**. If $G\cong H$ and $H\cong K$, then $G\cong K$, because one can go from partner to partner. And $G\cong H$ says the same as $H\cong G$: read the table from below.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Isomorphic | Pins move, threads stay | Say when two maps are one |
| The pairing | A table with partners | Prove a yes to a stranger |
| Both directions | The ring in the complete plate | See that gaps count too |
| Invariant | What the cat cannot change | Prove a no without 720 trials |
| Equal numbers | The coin paid back too early | Do not say yes too soon |
| With and without names | Eight maps become four | Know what one is counting |

## Think about it

1. A path with four dots and a star with four dots both have three lines. Are they isomorphic?
2. Four dots have the names $1,2,3,4$. How many graphs with exactly two lines are there, and how many kinds?
3. If two graphs are isomorphic, are their complements isomorphic too?

::: {.answers}
**Answers.** 1. No. The list of degrees is an invariant. The path has $2,2,1,1$, and the star has $3,1,1,1$. 2. There are $6$ pairs, and one chooses two of them: $6\cdot5/2=15$ graphs. There are two kinds: the two lines meet in a dot, or they do not. The second kind has $3$ graphs, $12$ with $34$, $13$ with $24$ and $14$ with $23$, so the first has $12$. 3. Yes, with the same pairing. It takes gaps to gaps, and the gaps are the lines of the complements.
:::

## History notes

**A method that was lost for three days.** Is there a method that decides quickly for all pairs of graphs whether they are the same? On 11 December 2015 László Babai of the University of Chicago put a paper on the net with a method that promised far more speed than any before it. On 4 January 2017 he wrote that Harald Helfgott had found a mistake, and he took back the claim about its speed. On 7 January he found a way to repair it, and on 9 January he announced that the claim stood again. Even so, nobody knows a method for all graphs whose time stays below a fixed power of the number $n$ of dots, such as $n^3$. With $n^3$, twice as many dots would cost eight times the time. The time that he can promise grows faster than any such power.

*Source: László Babai, "Graph Isomorphism update, January 9, 2017", people.cs.uchicago.edu, and arXiv:1512.03547, both read on 31 December 2026.*
