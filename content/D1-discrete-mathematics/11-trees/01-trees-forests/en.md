---
title: One Cable Less Than Islands
form: 2
quote: "Seven people signed for me, and not one of them could say where I was to go."
by: "The seventh cable, still in its box"
---

The seven Outer Islands have seven mayors, and the mayors agree about nothing, which they have put in writing. Only on one point have they never quarrelled. If something is given out, each island gets one, and no island gets more.

So it was with the light. On the island of Fyr the tide turns a great wheel, the wheel makes electric light, and Fyr had been bright for a year. Now the six others wanted to be bright as well: Arn, Bor, Cal, Dun, Eld and Gor. Dallisk the ropemaker, a large calm woman who has never been seen to hurry, said that a cable is only a rope with something to do, and that she would make as many as they liked. A cable lies on the bed of the sea between two islands. The light runs through it in both directions, and on each island it goes on into every other cable that begins there.

Each mayor signed for one cable. Oliver, who kept the order book, added up the signatures, wrote *7 cables*, and drew a line under it with a ruler. It looked very fair.

## Six evenings

Dallisk laid one cable each evening. Alice made a map for it, with one dot for each island and one line for each cable. She did not trouble about the shape of the coast or the length of the way. Two islands that had a cable never got a second one beside it, for Dallisk said that one storm would take them both. Such a map is called a **graph**: a graph is dots and lines, and only one thing counts, namely which dots are joined. If you push the dots about on the paper, it is still the same graph.

![Figure 1. The six evenings. A letter is the first letter of an island. Yellow islands have light, grey islands are dark.](figs/01-en.svg)

On Monday the cable from Cal to Fyr went into the water, and Cal was bright. On Tuesday the mayor of Arn put on his good coat, for now it was his turn. The cable from Arn to Bor was laid, the mayor turned the switch, and nothing happened. "I have signed for it and I have got it," he said into the dark, "so where is it?" Arn now hung together with Bor, but Bor hung together with nothing else, and so there was no light for the cable to carry.

Alice therefore wrote down another number each evening. She counted the **parts** of the map. Two islands belong to the same part if one can get from one to the other along cables. An island without a cable is a part by itself, so on Sunday there had been seven parts.

| Evening | Cable | Parts | Islands with light |
|---|---|---:|---|
| Sunday | none | 7 | F |
| Monday | C to F | 6 | C, F |
| Tuesday | A to B | 5 | C, F |
| Wednesday | F to G | 4 | C, F, G |
| Thursday | D to E | 3 | C, F, G |
| Friday | B to E | 2 | C, F, G |
| Saturday | E to F | 1 | all seven |

On Saturday, at ten in the evening, one cable lit four islands at one stroke. The people of Arn, Bor, Dun and Eld stood at their doors and looked at their own hands. Everybody had light. And in the shed on Fyr there was still a box with a cable in it.

::: {.verse}
**The Week of the Mayors**

| On Monday one more lamp was lit,
|     On Tuesday there was none.
| On Wednesday Gor could read in bed,
|     On Thursday, still not one.
|
| On Friday Arn's proud mayor sulked.
|     On Saturday, at ten,
| One cable lit up four at once,
|     And no one sulked again.
:::

## Why six, and why not five

Was it luck that six were enough? And might a cleverer ropemaker have managed with five?

Look at the column with the parts. A cable has two ends. So it touches at most two parts, and it can make one part out of these two. It can never join three. That is why the number of parts falls by at most one for each cable. From seven parts down to one it has to fall six times, so nobody can light seven islands with fewer than six cables, however clever she is. The same holds for every number of islands. If there are $n$ of them, one needs at least $n-1$ cables.

Now for the box. Each of the seven mayors was sure that the cable in it was his. Oliver looked for a place where it would be of use, and he tried Arn and Dun on the map, because they lie side by side and have no cable between them. No new window would become bright, since there was no dark one left. But something else happened: one could now start on Arn, go to Bor, to Eld, to Dun, and come home to Arn, over four different cables and without visiting an island twice on the way. Such a round trip is called a **cycle**. We shall mostly say *ring*.

![Figure 2. The seventh cable between Arn and Dun closes a ring.](figs/02-en.svg)

It would have been the same anywhere else. A cable that is laid inside one part finds a way already there between its two ends, and together with this way it makes a ring. Let us call it a *spare* cable. A cable between two parts lowers the number of parts by one, and a spare cable leaves it as it is. So for every map of islands and cables

$$\text{parts}=\text{islands}-\text{cables}+\text{spare cables}.$$

After the seventh cable this is $1=7-7+1$. And there is a ring on the map exactly when there is a spare cable. We have just seen one half of this. For the other half, take any ring and ask which of its cables was laid last. At that moment its two ends already hung together, along the rest of the ring. So it was a spare one.

## A tree without a trunk

A graph that hangs together, so that it is one part, and that has no ring, is called a **tree**. The six cables of that week are a tree. In mathematics a tree needs no trunk and no top. It has the name because its branches part and never grow together again, and in this it is stricter than some trees in the professor's garden. A single island without a cable is a tree too, the smallest one. (No island at all does not count as a tree. One has to draw the line somewhere.)

If there is no ring, but perhaps several parts, one speaks of a **forest**, and each of its parts is a tree. A forest has no spare cables, so our rule becomes shorter. With $n$ islands, $m$ cables and $c$ parts:

$$c=n-m\qquad\text{and for a tree, where }c=1,\qquad m=n-1.$$

This is worth more than it seems, for one can count parts without a map. In the drawer of the harbour office lies a report about some islands farther out: *twenty islands, seventeen cables, no ring anywhere.* Alice had never seen these islands, and yet she could say that they fall into $20-17=3$ parts.

![Figure 3. One of the many forests with 20 islands and 17 cables. However one draws it without a ring, it has three parts.](figs/03-en.svg)

Oliver was delighted and made a rule of his own. *Count the islands, count the cables, and if there is one cable less, everybody has light.* There was no need to go and look. The next day Alice gave him a map with seven islands and six cables, and he said, without looking, that it was bright everywhere.

![Figure 4. Seven islands, six cables, and four islands in the dark.](figs/04-en.svg)

One of the six cables was a spare one. It had closed a ring on the left, and it was missing between Eld and Fyr. The rule says it too: $7-6+1=2$ parts. So the number alone proves nothing. But put three signs side by side: *one part*, *no ring*, *one cable less than islands*. As soon as you know two of them, the rule $c=n-m+\text{spare}$ gives you the third. In the last two lines of the table $m=n-1$ is known, and that is the same as $n-m=1$.

| You know | The rule says | So you also have |
|---|---|---|
| One part, no ring | $1=n-m+0$, so $n-m=1$ | $m=n-1$ |
| One part, $m=n-1$ | $1=1+\text{spare}$, so $\text{spare}=0$ | no ring |
| No ring, $m=n-1$ | $c=1+0$, so $c=1$ | one part |

## One way, and no other

Alice sent a finger for a walk on the map of Saturday, from Arn to Gor. It went by Bor, Eld and Fyr. She looked for a second way that visits no island twice, and there was none.

There cannot be one in a tree. Suppose that there were two different ways from one island to another. They start together, and at some island they part. Both have the same goal, so sooner or later they meet again. Follow the one way from the parting to the first island that also lies on the other. Between the parting and this meeting the two pieces make a ring, and a tree has no ring. At least one way there is, because a tree hangs together. So **between any two islands of a tree there is exactly one way** that visits no island twice. And it also goes backwards: if a map has exactly one way between each two islands, it hangs together, and it has no ring, because on a ring there would be two ways round.

![Figure 5. Left: two ways that part at P and meet again at Q make a ring. Right: in the tree of Saturday there is one way from A to G.](figs/05-en.svg)

This has two consequences, and for the mayors they were the important part. If you cut a cable of a tree, its two ends lose their only way to each other, and the tree falls into two parts. And if you lay a cable between two islands that have none, you close a ring. So one cable less, and the tree falls apart. One cable more, and it is no longer without a ring.

Both signs also work backwards. If a net hangs together and falls apart with each cable that is cut, no cable lies on a ring, so there is no ring. And if there is no ring, but each new cable would close one, then every two islands hang together already, so there is only one part. In both cases the net is a tree.

![Figure 6. The cable from B to E breaks. Without the seventh cable, two islands are dark. With it, none.](figs/06-en.svg)

"Then every storm that breaks a cable makes somebody dark," said the mayor of Bor, who thinks about storms even in June. He was right. On a tree there is no way round. If the seventh cable lay between Arn and Dun, any one cable of its ring could break, and nobody would lose the light. That is all it can do. If a second cable of the ring breaks before the first is mended, somebody is dark. If the cable from Eld to Fyr breaks, the ring is of no use, and four islands are dark. So the seventh cable makes the net dearer and a little safer, and mathematics does not say whether an island should want it.

The mayors voted on it. Four were for the box and three were for the ring. So the seventh cable stayed in its box, and it was entered in the books as the property of all seven, who are to look after it by turns.

## The road so far

![Figure 7. The way of this tale.](figs/07-en.svg)

::: {.verse}
**One Line Too Few**

| One piece, no ring: the name is tree,
|     With lines just one too few
| To match the dots. From dot to dot
|     There's one way, never two.
|
| So cut a line, and one part falls
|     Away into the night.
| Lay one line more, you get a ring,
|     And no new lamp burns bright.
:::

In October the cables have to come out of the sea again, before the ice comes and crushes them. Dallisk does not cut them. She winds them up one by one, and the islands that are still in the net must keep their light to the end. Is there always an island where she can begin?

## The mathematical secret

> A **graph** has vertices (dots) and edges (lines), and each edge joins two different vertices, with at most one edge for each pair. A graph is **connected** if there is a path between each two of its vertices. A **cycle** is a round trip over at least three vertices that visits no vertex twice and comes back to its start.
>
> A **forest** is a graph without a cycle. A **tree** is a connected graph with at least one vertex and without a cycle.
>
> A graph with $n$ vertices, $m$ edges and $c$ connected components has $m\ge n-c$, and $m=n-c$ exactly when it is a forest.
>
> For a graph with $n\ge1$ vertices these sentences say the same:
>
> 1. it is a tree,
> 2. between each two vertices there is exactly one path,
> 3. it is connected and $m=n-1$,
> 4. it has no cycle and $m=n-1$,
> 5. it is connected, and it falls apart as soon as any one edge is removed,
> 6. it has no cycle, and it gets one as soon as any one edge is added between two vertices that are not joined.

Read $m=n-c$ as "edges are vertices less parts". A vertex is an island, an edge is a cable, a component is a part, and a path is a way that visits no vertex twice.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A cable joins at most two parts | Six evenings from seven to one | Shows that fewer than $n-1$ cables are never enough |
| Parts = islands - cables + spare cables | The seventh cable in its box | Counts parts or rings without a map |
| Tree | A net in one piece without a ring | Holds everything together with as few cables as possible |
| Exactly one way | Two ways that part and meet make a ring | Says which islands go dark when a cable breaks |
| Two signs give the third | Oliver, who did not look | A quick test, and its trap |
| A ring guards its own cables, against one break | The mayor who thinks of storms | Says what the seventh cable is good for |

## Think about it

1. After one cable was laid on an evening, the number of parts was the same as before. What do you know about the map now, although you did not see it?
2. What if the seven islands had been joined in another order, or with other cables, and always without a ring? Could the light have been complete on Friday?
3. Fifty islands have $42$ cables, and there is no ring. How many more cables are needed at least before everybody hangs together, and why is this number also enough?

::: {.answers}
**Answers.**

1. The cable was a spare one. Both its ends lay in the same part already, so the map now has at least one ring.
2. No. Each evening lowers the number of parts by at most one. After five evenings there are at least two parts, whatever the order, and only one of them has the wheel.
3. There are $50-42=8$ parts. Each cable lowers the number by at most one, so at least seven are needed. Seven are enough, because as long as there are two parts, one can lay the next cable between them.
:::

## History notes

**The name.** The word "tree" is older in the garden, but in mathematics it has a date. In a paper of 1857 Arthur Cayley wanted to write down the results of operations that are done one after the other, and he found that he had no good notation for it. So he drew figures, called them trees, and named their pieces the root, the branches and the knots. He did not stop for a definition: the inspection of the figures, he wrote, "will at once show what is meant". Our dots are his knots, and in this tale we needed no root.

*Source: A. Cayley, "On the theory of the analytical forms called trees" (1857), in The Collected Mathematical Papers, vol. 3, pp. 242 and 243, archive.org, opened on 31 December 2026.*

**Before the name.** Ten years earlier, trees were already at work without being called so. In 1847 the physicist Gustav Kirchhoff studied electric currents in a net of wires, and in such a net the current can run round in rings. He looked at the smaller nets inside it that reach every point and have no ring. For them he gave a formula that says how many there are. The nets in his paper carried electricity, like the one of the seven mayors. The formula comes back in tale 11.7.

*Source: M. Kozdron, L. Richards and D. Stroock, "Determinants, their applications to Markov processes, and a random walk proof of Kirchhoff's matrix tree theorem", arXiv 1306.2059, page 1, opened on 31 December 2026.*
