---
title: Rings around the Stone
form: 2
quote: "I never spread rumours. I only pass them on."
by: "The keeper of Net Isle"
---

The professor had caught nothing, and that was the truth until it reached the first bridge.

He had stood on Fish Isle for a whole day with his rod, and at the end his basket held a sandwich. The keeper of Fish Isle saw it. He told his neighbours next door, and he was an honest man. But a story that goes over a bridge does not like to arrive with empty hands. On the first bridge the fish that had never been there became one foot long, and on each further bridge it grew by another foot.

![Figure 1. The fish on its way from Fish Isle to Mill Isle. It grows by one foot on each bridge.](figs/01-en.svg)

In the Archipelago each island keeps to an old custom. It believes the first version that it hears, and it passes that one on at once, over all its bridges. Whoever comes later with another version is told that one is already well informed. Every bridge takes the same time, about as long as a cup of tea.

In the morning Alice and Oliver went out to collect the versions. At the bakery on Moss Isle the fish was two feet long. On Goat Isle it was three. On Mill Isle the miller spread out his arms, found that they were too short for four feet, and called his wife to help. Oliver was indignant about so many lies. Alice was not. She had noticed that the lies were very well made. **The length of the fish says how many bridges the news has crossed.** So one may ask: what is the number on each island, and is it really the smallest possible one?

## The news goes in waves

If a stone falls into a pond, a wave runs outward from it, and the near reeds move before the far ones. The news from Fish Isle went in the same way. First it came to the islands that have a bridge to Fish: Net, Salt, Bell and Kite. All four heard "one foot". After the next cup of tea their neighbours had it, as far as they knew nothing yet, and so on. Let us call the islands that hear the news at the same moment a **wave**.

![Figure 2. The same map as in tale 10.1, drawn by the length of the fish. Each column is one wave.](figs/02-en.svg)

| Length of the fish | Islands |
|---:|---|
| 0 | Fish |
| 1 | Bell, Kite, Net, Salt |
| 2 | Shell, Moss, Boat |
| 3 | Goat, Lamp |
| 4 | Mill |

The smallest number of bridges between two islands is called their **distance**. A long bridge counts as much as a short one. From Fish to Mill it is four.

At Boat Isle the news arrived twice at the same moment, once from Net and once from Salt, and both times the fish was two feet long. So there was no quarrel. But could an island first hear a long fish and only later a shorter one? Then the first version would be wrong, and the custom would be a bad one.

## The waiting list

Alice wished to find the numbers with a pencil, and with a pencil one can only do one thing at a time. So she made a waiting list. At the top stood Fish with the number $0$.

The rule is this. **Take the first island off the list. Look at its neighbours. Each one that has no number yet gets the number of this island plus one, and goes to the end of the list.** An empty list means that the work is done. Several new neighbours join in the order of the alphabet.

| Taken off | New, with its number | Waiting afterwards |
|---|---|---|
| Fish | Bell 1, Kite 1, Net 1, Salt 1 | Bell, Kite, Net, Salt |
| Bell | Shell 2 | Kite, Net, Salt, Shell |
| Kite | Moss 2 | Net, Salt, Shell, Moss |
| Net | Boat 2 | Salt, Shell, Moss, Boat |
| Salt | nobody | Shell, Moss, Boat |
| Shell | nobody | Moss, Boat |
| Moss | Goat 3, Lamp 3 | Boat, Goat, Lamp |
| Boat | nobody | Goat, Lamp |
| Goat | Mill 4 | Lamp, Mill |
| Lamp | nobody | Mill |
| Mill | nobody | empty |

It is important that an island gets its number when it *joins* the list, and not only when its turn comes. In the fourth row Net puts Boat on the list. In the fifth row Salt also has a bridge to Boat, but Boat has a number already, so it does not join a second time. Each island is taken off once, so eleven rows are enough.

![Figure 3. The waiting list at the start and after each of the first three rows. One leaves at the front, the new ones come in at the back.](figs/03-en.svg)

This method is called **breadth-first search**: first it finishes everything near, and then it goes further. The waiting list is a **queue**, as at the baker's: the first one to come is the first one to be served.

## Why the first version is the right one

On the list the islands with a 1 come first. While they are taken off, islands with a 2 join at the back. When the last island with a 1 is gone, only islands with a 2 are left, and while these are taken off, islands with a 3 join. So the numbers are given out in growing order, one wave after the other, just as the news travels. That is why the pencil finds the same numbers as the fish, although it can only do one island at a time.

From this follows the most important sentence of this tale: **no bridge jumps over a wave.** If an island with the number $k$ is taken off, then each neighbour without a number gets $k+1$. A neighbour that already has a number got it earlier. The numbers never go down on the way, so it has at most $k+1$ as well.

![Figure 4. Bridges lead to the next wave, to the wave before, or stay in their wave, like the one from Bell to Kite. The dashed bridge cannot exist: Goat would have been given a 2.](figs/04-en.svg)

Now take any walk from Fish to Mill. It starts at $0$ and has to come up to $4$, and with each bridge the number rises by at most one. So it needs at least four bridges. There is nothing shorter, and the same reason works for each island and each map. That four are enough we know from the fish.

One thing was needed for all this: each bridge takes the same time. Suppose that the bridge from Fish to Kite took five cups of tea. Then Kite would hear the news first by way of Bell, after two cups, and with two feet. The first version would be wrong, because Kite is only one bridge away from Fish. For bridges of different lengths one needs another method.

## Who told you?

Oliver was standing on Mill Isle and wanted to go to Fish Isle, where the sandwich was. He asked the miller for the shortest way. The miller did not know it. He only knew who had told him about the fish.

This is enough. Two people had told him at the same moment, the keepers of Goat and of Lamp, and he remembered Goat. The keeper of Goat had it from Moss, Moss from Kite, and Kite from Fish. The numbers go down by one each time, so this way has exactly four bridges, and nobody can do it with fewer.

![Figure 5. Each island points to one from which it heard the news first. The thick arrows are the way from Mill to Fish.](figs/05-en.svg)

So Alice wrote one name beside each island, "told by whom", ten names in all. With them she could send anybody to Fish Isle by a shortest way. Three of the thirteen bridges do not appear in it, because the way to Fish does not need them.

## Oliver corrects the rumour

Oliver now set out to tell everyone the truth. He ran from Fish to Net, from there on to Boat, and on to Salt, always to the next island where he had not been yet. Only when there was no new one did he turn back. In the evening he had been everywhere, and he had counted the bridges on the way that he took to each island.

![Figure 6. The run of Oliver. The numbers count his bridges from Fish. Salt has a bridge to Fish, and yet its number is three.](figs/06-en.svg)

| Island | Bell | Kite | Net | Salt | Shell | Moss | Boat | Goat | Lamp | Mill |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Distance | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 3 | 3 | 4 |
| Oliver | 1 | 2 | 1 | 3 | 2 | 3 | 2 | 4 | 6 | 5 |

He too had found everybody. But six of his numbers are too large, and Lamp has a six where a three would do. Alice's list serves the island that has waited longest. Oliver always went on from the newest one. His islands lay on a **pile**, like plates: first Fish, on it Net, then Boat, then Salt. Salt had no new neighbour, so he took it off the pile, then Boat, then Net, and at Fish he found Bell. Both methods reach every island that can be reached. Only the queue gives the distances.

## Which island is furthest from which?

Alice made the table once more for each of the eleven islands as the start. Three things turned out to be true every time. The distance is $0$ only from an island to itself. It is the same there and back. And a stop on the way never makes it shorter, for example:

$$d(\text{Boat},\text{Lamp})\le d(\text{Boat},\text{Fish})+d(\text{Fish},\text{Lamp})=2+3=5$$

Here $d$ stands for the distance. The reason is simple: the way by the stop is one of the ways, and the distance is the length of the shortest of all. In this case it is exactly five. From Bell to Kite by way of Fish one needs two, but there is a bridge, and the distance is one. This rule is called the **triangle inequality**.

![Figure 7. A stop on the way never makes it shorter: on the left it costs nothing, on the right it costs one bridge.](figs/07-en.svg)

The greatest distance on the map is six, from Boat to Mill. It is called the **diameter** of the map. A rumour that starts at Boat or at Mill needs six cups of tea to reach everyone.

The ferry stops in the bay never heard about the fish, for no bridge leads out to them. One writes $\infty$ (infinity) for such a distance.

## The road so far

![Figure 8. From the rumour to the shortest way.](figs/08-en.svg)

In the evening Alice wrote down the life of the fish:

::: {.verse}
**The Fish That Grew**

| No fish at Fish. One foot at Kite.
|     At Moss the fish was two.
| At Goat it was three feet, and quite
|     The finest that they knew.
|
| At Mill they talked of nothing less
|     Than four, from head to tail.
| A few more bridges, I confess,
|     And it would be a whale.
|
| Now count the bridges, count the feet:
|     The number is the same.
| So any liar in the street
|     Can say how far it came.
:::

Brennisk had listened, but her eyes were on the map. The whole right side, Moss, Goat, Mill and Lamp, had heard the news over one single bridge, the one from Kite to Moss. "If that one breaks," she said, "nobody over there will hear anything any more." On which bridges does so much depend? And how does one find them where nobody has a map?

## The mathematical secret

> Let $G$ be a graph. The **distance** $d(u,v)$ is the length of a shortest walk from $u$ to $v$. If there is none, one writes $d(u,v)=\infty$.
>
> **Breadth-first search from $s$.** Give $s$ the number $0$ and put it on the queue. As long as the queue is not empty, take off the first vertex $u$. Each neighbour of $u$ without a number gets the number of $u$ plus $1$, remembers $u$, and goes to the end of the queue.
>
> **At the end the number of each vertex $v$ is $d(s,v)$.** Vertices without a number cannot be reached from $s$. From $v$ back along the remembered vertices runs a shortest path to $s$.
>
> **The rules of distance:** $d(u,v)=0$ only for $u=v$, $\ d(u,v)=d(v,u)$, and
>
> $$d(u,w)\le d(u,v)+d(v,w).$$
>
> The **diameter** of a connected graph is the greatest distance between two of its vertices.

How to read the signs: $s$ is the island where the news starts, and $d(u,v)$ is a number that belongs to two islands. The search looks at each island once and at each bridge from both ends. So with $n$ islands and $m$ bridges it takes about $n+2m$ small steps. For our map these are $11+26=37$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Distance | The length of the fish | To say how far apart two places are |
| Queue | The line at the baker's | To finish what is near before what is far |
| Wave | Water around a stone | All places with the same distance |
| No bridge jumps | One foot for each bridge | To know that there is nothing shorter |
| Told by whom | The miller remembers Goat | To find a shortest way back |
| Pile | Oliver goes on from the top plate | It finds everybody, but not the distance |
| Diameter | Six cups of tea from Boat to Mill | The worst case for news |

## Think about it

1. This time the rumour starts on Lamp Isle, because the cat did something there. Which islands hear "one foot", and how long is the fish on Boat Isle?
2. Two islands have a bridge between them. One lies at distance $5$ from Fish. Which distances can the other one have?
3. Somebody builds a new bridge from Salt to Moss. Which numbers in the table of the waves change?

::: {.answers}
**Answers.** 1. Moss and Mill hear "one foot". Then Goat and Kite hear "two feet", Fish and Bell three, Net, Salt and Shell four, and Boat five. 2. Only $4$, $5$ or $6$, because no bridge jumps over a wave, in either direction. 3. None. Salt has a 1 and Moss has a 2, so the bridge leads from one wave to the next. News that comes over it reaches Moss as "two feet" and at the same time as before.
:::

## History notes

**The robot that did not look for the shortest way.** Around 1950 Claude Shannon built a robot, "Theseus", that could find its way through a maze. Edward Moore told later how the method of our tale came out of it: "When this machine was used with a maze which had more than one solution, a visitor asked why it had not been built to always find the shortest path. Shannon and I each attempted to find economical methods of doing this by machine." Moore found his "Algorithm A", and he presented it in 1957. Somebody had asked a simple question at the right moment. Others were there earlier: the program of Konrad Zuse from 1945, in the note of the last tale, already goes through a graph in this way.

*Source: J. Erickson, "Algorithms", Chapter 8, historical note on breadth-first search.*
