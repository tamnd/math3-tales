---
title: The Island without Open Sets
form: 2
---

The letter came from an island which had four houses, two lighthouses, and no open sets at all. The keeper of the lighthouses had written it. He had the houses in good order, he wrote, and the lamps too. But he could not tell any visitor whether a walk on the island was continuous, for nobody had ever written the list. Would the ladies and gentlemen be so kind as to send one, and if possible not a dear one?

They took the morning boat. Oliver was sick on the way, but by the time they landed he had the answer ready.

## Oliver's fourteen fences

The houses are called $p$, $q$, $r$ and $s$. With four points one can form $16$ sets, and Oliver simply declared all of them open. Then every map from the island to anywhere is continuous, for whatever inverse image one asks for, it is on the list. An open set is marked on the island by a fence. The empty set needs no fence, and round the whole island there is the sea, so $14$ fences remained. By noon they stood, and nobody could visit anybody any more. The keeper's sister, who lived in $s$, handed her soup out over the fence.

It is a fair answer, then, but a dear one, and it would have been the same for any island whatever. It says nothing about *this* one. Weyla asked what there was here that a list ought to respect. The keeper pointed up at his two lamps.

## What the lamps demand

The red light is seen from $p$ and $q$, the blue one from $q$ and $r$. From $s$ one sees neither. So each lamp is a map from the houses to a small space with two points, *seen* and *unseen*. Only the first of them is open by itself. For whoever sees a light goes on seeing it if he moves a very little. But whoever does not see it may stand exactly at the edge, and the smallest step may bring it into view.

![Figure 1. The island. A light that is seen is still seen a very small step further on, so its region is drawn with a dashed edge.](figs/01-en.svg)

If the red lamp is to be a continuous map, then the inverse image of *seen* must be open. This is $\{p,q\}$. In the same way the blue lamp demands $\{q,r\}$. The lamps ask for no more. But a list of open sets has rules of its own: with two sets it contains their common part and their union, and the empty set and the whole are always on it. The common part is $\{q\}$, and the union $\{p,q,r\}$.

| Set | Why it is on the list |
|---|---|
| $\{p,q\}$ and $\{q,r\}$ | the lamps demand it |
| $\{q\}$ | common part of the two |
| $\{p,q,r\}$ | the two together |
| $\varnothing$ and the whole island | on every list |

Now it is finished: whichever two of these six sets one takes, their common part and their union are among the six again. Every list for which both lamps are continuous must contain these six. There are $25$ such lists, and Oliver's is the longest of them. The shortest is this one. It is called the **initial topology** of the two maps, and one says that it is the *coarsest*. Coarse means few open sets, and *fine* means many. The two sets which the lamps demanded are a subbasis, for the rest is made out of them.

![Figure 2. Left the six open sets of the short list. Right all sixteen of the long one. A painted square is a house that belongs to the set.](figs/02-en.svg)

Ten fences were taken down again. Four were left, and the sister in $s$ had none of her own. That is as it should be. By the lamps one can tell $p$, $q$ and $r$ from one another, but whatever open set contains $s$ is the whole island. A house that sees nothing has no right to be a point apart.

::: {.verse}
**The Keeper's Song**

| My red lamp shines on house and hill,
|     My blue lamp on the bay.
| I need no fence, I write no bill,
|     The lamps say all I say.
|
| And if you see both blue and red,
|     You are the guest of q.
| And if you see the dark instead,
|     Then s has room for you.
:::

## The visitor with two postcards

Why go to such trouble for a *short* list? In the afternoon a visitor walked from $p$ over $q$ to $r$. He started at noon and arrived at three. A walk is a map $g$ from the time to the island. Was it continuous? One would have to test all six sets of the list. But the visitor said that he had sent two postcards on the way, one about the red light and one about the blue.

- "Red seen from noon until just before two."
- "Blue seen from just after one until three."

Both times are open pieces of the time from noon to three. At the ends nothing is missing, because before noon and after three there was no walk. So each postcard is a continuous map, from the time to *seen* and *unseen*. And this is already enough! For whatever set is on the list, it was built from the demands of the lamps by common parts and unions, and the time spent in it is built from the postcards in the same way. At $q$, for instance, he was when both postcards said *seen*: between one and two, without the ends.

![Figure 3. Two walks. The calm visitor has two postcards with open times. The hasty one has seen both lights at one o'clock and at two o'clock sharp.](figs/03-en.svg)

The second visitor was in a hurry. She was still in $q$ at two o'clock sharp and left it at the same moment. On her postcard stood "Red seen from noon until two, *and* at two". This piece is not open, for after two she no longer saw it. Hers was a torn walk, and one postcard is enough to show it.

So this is the rule, and it holds for every initial topology: *a map into the space is continuous exactly when each of its postcards is continuous*. The reason fits on a postcard too. What $g$ brings into $f^{-1}(V)$ is the same as what $f\circ g$ brings into $V$.

And Oliver's list? In it $\{p\}$ is open too. The calm visitor was in $p$ from noon until one, and at one as well. This is not open, and even this walk would have been torn. A list with more sets makes it easier to leave the space continuously, and harder to enter it. The short list lets in every guest whom the lamps let in.

## A board from a road

The keeper had a second wish. In the evenings he played a game on a board with three fields: $L$ for the coast road left of the bridge, $M$ for the bridge, $R$ for the road right of it. Think of the road as the line of all numbers. The bridge is so narrow that it is only the place $0$. The road is thus rolled up into three points. Which sets of fields shall be open?

This time the given map does not go out of the new space but *into* it, from the road to the board. Call it $k$. And now everything is reversed. Oliver, who had learned his lesson, proposed the shortest list, with $\varnothing$ and the whole board. With it $k$ is certainly continuous, and again this is an answer that says nothing. Here one must ask for the *longest* list that $k$ can bear. That is easily found. For each set of fields one looks at the road and asks whether the places that lead there form an open set.

| Set of fields | Places on the road | Open? |
|---|---|:-:|
| $\{L\}$ | all $x<0$ | yes |
| $\{R\}$ | all $x>0$ | yes |
| $\{L,R\}$ | all $x$ except $0$ | yes |
| $\{M\}$ | only $0$ | no |
| $\{L,M\}$ | all $x\le0$ | no |
| $\{M,R\}$ | all $x\ge0$ | no |

With $\varnothing$ and the whole board there are five open sets. That these obey the rules of a list we need not check, because inverse images respect unions and common parts. No set can be added, for $k$ would become torn. This list is called the **final topology** of the map $k$, and it is the *finest* for which $k$ is continuous.

![Figure 4. The road is rolled up into three fields. The bridge has no open set of its own, for its place on the road has no room.](figs/04-en.svg)

The field $M$ is a strange one. Whichever open set contains it contains everything. It lies next to $L$ and next to $R$, although nobody has drawn a line there. The road has told the board who is whose neighbour.

This list too has a test, for maps that go *out* of the board. The keeper wanted to hang a bell over some fields: whoever stands there hears it. For *heard* the same holds as for *seen*. If the bell is heard on $L$ only, then on the road it is heard at all $x<0$, which is an open set, and all is well. If it is heard on $M$ only, then on the road it is heard at $0$ and at no place beside it. This map is torn on the road, and so it is on the board. *A map out of the space is continuous exactly when it is continuous on each road that leads in.*

## Two architects in one person

::: {.verse}
**Few and Many**

| When roads lead out, keep the list small:
| Put down what they demand, that's all.
| When roads lead in, then write and write,
| Till one more line would spoil it quite.
|
| A list of all, a list of none,
| Is quickly made and quickly done.
| But if it knows no road, no light,
| It tells you nothing, day or night.
:::

Weyla drew both plans side by side on one sheet, for an architect may begin with the windows or with the roads. Alice noticed that she had seen both building plans before. In tale 2.2 a part $A$ of a space got a list by cutting, $U\cap A$. This is an initial topology: the only map given is the one that puts the part back in its place, and what it demands is just these sets. The wall of tale 2.4, with its open rectangles, is of the same kind. There two maps are given, the projection to the horizontal and the one to the vertical line, and each demands strips. The common part of an upright strip and a level strip is a rectangle. And whoever glues the ends of a strip together to make a ring has a map *into* the new thing, and takes the final topology.

| | Initial topology | Final topology |
|---|---|---|
| The given maps | go out of the new space | go into the new space |
| Too easy an answer | all sets are open | only $\varnothing$ and the whole |
| One takes | the coarsest list that will do | the finest list that will do |
| One tests with it | maps into the space | maps out of the space |
| Example | parts, the wall from two lines | gluing and rolling up |

![Figure 5. On the left the lamps lead out, and a visitor arrives. On the right the roads lead in, and a map leaves.](figs/05-en.svg)

## The road so far

![Figure 6. How a space gets a list from its maps.](figs/06-en.svg)

The keeper paid with a bag of sugar, since on the island there was no other money. The bag had a hole. So a thin white line ran from the island's landing stage to Weyla's kitchen, only interrupted by the sea, and when they unpacked there was just one lump left. Alice was still thinking of the visitor. He had gone from house to house, and for that the list had been enough. But there are walks that never end, step after step after step. Can the list also say where such a walk will arrive?

## The mathematical secret

> **Initial topology:** let $X$ be a set and let $f_i:X\to Y_i$ be maps into topological spaces. The initial topology on $X$ has the sets $f_i^{-1}(V)$ as a subbasis, for all $i$ and all open $V$ in $Y_i$. It is the coarsest topology for which all $f_i$ are continuous.
>
> **Maps into it:** a map $g:Z\to X$ is continuous if and only if each $f_i\circ g$ is continuous.
>
> **Final topology:** let $Y$ be a set and let $g_i:X_i\to Y$ be maps from topological spaces. In the final topology $V$ is open if and only if $g_i^{-1}(V)$ is open in $X_i$ for each $i$. It is the finest topology for which all $g_i$ are continuous.
>
> **Maps out of it:** a map $h:Y\to Z$ is continuous if and only if each $h\circ g_i$ is continuous.
>
> The reason is each time the same rule for two maps in a row:
>
> $$g^{-1}\bigl(f_i^{-1}(V)\bigr)=(f_i\circ g)^{-1}(V),\qquad g_i^{-1}\bigl(h^{-1}(W)\bigr)=(h\circ g_i)^{-1}(W).$$

How to read the signs: the small $i$ counts the given maps, and there may be infinitely many. On the island there are two, $f_1$ for the red and $f_2$ for the blue lamp, and $Y_1$ and $Y_2$ are the space with *seen* and *unseen*. The board has a single map $g_1=k$. One topology is coarser than another if each of its open sets is open in the other as well, and then the other is finer.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Initial topology | Two lamps and four houses | Give a list to a set with maps that go out |
| The coarsest one | Fourteen fences, then four | Demand no more than the maps do |
| Test for maps into it | Two postcards | Test a walk lamp by lamp |
| Final topology | The road, rolled up into a board | Give a list to a set with maps that come in |
| The finest one | Write until one more line would tear it | Throw away nothing that the maps can bear |
| Test for maps out of it | The bell over the board | Test on the roads and not on the new thing |

## Think about it

1. There is fog, and only the red lamp is burning. Which list does the island get now? Can one still tell $p$ from $q$ by it?
2. The coast road is cut at $0$ into two fields only, $A$ for all $x<0$ and $B$ for all $x\ge0$. Which sets of fields are open in the final topology?
3. On another island there is no lighthouse at all, and on another board no road arrives. Which list is the coarsest with which all given maps are continuous, and which list is the finest?

::: {.answers}
**Answers.** 1. The list is $\varnothing$, $\{p,q\}$ and the whole island. No open set contains one of $p$ and $q$ without the other, so one can no longer tell them apart, and just as little $r$ from $s$. 2. $\{A\}$ is open, for all $x<0$ form an open set. $\{B\}$ is not, for at $0$ there is no room on the left. With $\varnothing$ and the whole board there are three open sets. This is the same list as for *seen* and *unseen*. 3. If no map demands anything, the coarsest list has only $\varnothing$ and the whole island. If no road has to bear anything, the finest list has all sets.
:::

## History notes

**Enormous open sets.** How should one choose the open sets of a product of infinitely many spaces? By 1926 Andrey Tikhonov, who was still a student, had found the answer, and it is the initial topology of all the projections. His teacher Pavel Aleksandrov later recalled with what mistrust he had met this proposal. The open sets seemed to him far too large: each of them restricts only finitely many of the infinitely many coordinates. Could such a list catch anything of the product at all? It turned out to be just the right one. The lamps demand no more, and with the short list one can test maps into the product on their coordinates.

*Source: J. J. O'Connor and E. F. Robertson, "Andrei Nikolaevich Tikhonov", MacTutor.*

**A name.** The architect Weyla is invented. But a mathematician called Hermann Weyl did live, from 1885 to 1955. His book of 1913 on the idea of the Riemann surface brought together analysis, geometry and topology. A surface of this kind is fitted together out of small pieces of the plane. The final topology of this tale is the general rule for such fitting: the pieces decide what is open in the whole.

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Klaus Hugo Weyl", MacTutor.*
