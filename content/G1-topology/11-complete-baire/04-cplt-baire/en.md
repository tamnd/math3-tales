---
title: Hide and Seek on a Map Full of Threads
form: 2
quote: "I went straight through the middle of him, and he was not there."
by: "Thread number 1, still puzzled"
---

The geographers of the castle had one rule for their work: a map is finished when no white is left on it. They did not colour. They laid black silk threads across the sheet, because the last map had been painted and still smelled. One thread stood upright through the middle and one lay across it, then there were two at one third and two at two thirds, and so on, for every fraction. The spools came in a crate with a list, and the list had no last line.

The map was one metre wide and one metre high, and it showed the whole castle with everybody who lived there. Baire looked at it for a long time. He had been missing for eleven years himself, and he knew something about places that nobody finds. He said that he could always hide on this map, and that they might lay as many threads as they pleased.

## What is thin?

The geographers were sure of their case because of a small word. Their threads were thin, of course. But they had so many. Before one can bet on this, one has to know what thin means, and it does not mean short. A thread can run from edge to edge, or wind about like a brook.

Take a disc on the map, as small as you like. If each disc contains a smaller disc without any point of a set in it, the set is called **nowhere dense**. This is our word for thin. A single dot is nowhere dense, because beside the dot there is room. A thread is too. A blot of ink is not, however small it is. Put the disc inside the blot, and there is no white in it.

![Figure 1. A dot, a thread and a blot. In each disc with a dot or a thread there is a smaller disc that is free. In the disc inside the blot there is none. A solid edge belongs to the disc.](figs/01-en.svg)

Now take many thin things together. Two threads are thin, and so are a hundred. The first thread leaves a free disc, in this one the second thread leaves a smaller one, and after a hundred turns there is still a disc without any thread. With a list that has no end, this does not work any more. All the threads of the crate together go through each disc on the map, since there are fractions everywhere. No disc stays free. So a list of thin sets can make something that is not thin at all. One needs a second word for it: a set that is made of a list of nowhere dense sets is called **meagre**.

| On the map | Is there a free disc in each disc? | Name |
|---|---|---|
| a dot, a thread, a hundred threads | yes | nowhere dense |
| all the threads of the crate together | no | meagre, but not nowhere dense |
| a blot | no | not nowhere dense, and is it meagre? |

The last question is the bet. If a blot could be made of a list of threads, the whole map could perhaps be covered too.

## Baire takes a quarter

They agreed on a game. Baire puts a paper disc on the map, with its edge, and says that he is somewhere under it. The geographers lay a thread. Then Baire may take a smaller disc inside the last one, and it is the turn of the next thread. The geographers were even allowed to choose from the crate what they liked, in any order. A thread counts when it is laid, so if they want to use the whole crate, each thread must have its turn at some time. Alice thought that this was fair. If Baire wins against people who see where he is, he will certainly win against a list that was written before.

The first disc had its centre in the middle of the map and a radius of $40$ centimetres. The geographers did what everybody would do, and laid the thread right through the centre.

Baire's answer was always the same. He went half a radius away from the thread and took a disc with a quarter of the old radius.

![Figure 2. One turn of the game. The new centre is half a radius away from the thread, and the new radius is a quarter of the old one.](figs/02-en.svg)

Two short sums show that this is always allowed. The new centre is at least $\frac r2$ away from the thread, and the new disc reaches only $\frac r4$, so it does not touch the thread. And from the old centre to the farthest point of the new disc it is at most $\frac r2+\frac r4=\frac34r$. So the new disc lies inside the old one, and does not even come near its edge.

| Thread | goes through | Baire's new centre (cm from the left, cm from below) | new radius (cm) |
|---:|---|---|---:|
| 1 | 50 cm, upright | 70, 50 | 10 |
| 2 | 50 cm, lying | 70, 55 | 2.5 |
| 3 | 70 cm, upright | 68.75, 55 | 0.625 |
| 4 | 55 cm, lying | 68.75, 54.6875 | 0.156 |
| 5 | 68.75 cm, upright | 68.828, 54.6875 | 0.039 |

![Figure 3. The first four threads. Each picture shows the last disc four times as large, with the thread that is laid through it and the next disc.](figs/03-en.svg)

After the tenth thread the radius was less than half a thousandth of a millimetre, and Oliver could not find the disc even with a magnifying glass. He was for calling it a draw. The geographers would never use up the crate, and Baire would never have his last disc, so who had won?

To answer this, nobody has to lay all the threads. Whatever the geographers choose, the rule says what each disc will be. Look at the centres of all these discs. From turn $n$ on, all centres lie in disc $n$, and the discs become as small as one likes. So the centres are a Cauchy walk. The map is complete, and a Cauchy walk arrives at a place $p$ of the map. From some turn on, the whole walk is in disc $n$, and this disc has its edge, so the walk cannot slip out in the end: $p$ is in disc $n$ too. This is true for each $n$. Disc $n$ does not touch thread $n$. So $p$ does not lie on the first thread, nor on the second, nor on any thread that is ever laid. And if each thread of the crate has its turn, he lies on none of them.

::: {.verse}
**Beside the String**

| You lay your thread. I step aside
|     And draw a smaller ring.
| You lay the next, and once again
|     I stand beside the string.
|
| You never miss by very much,
|     But miss me, every one.
| When all your threads have had their turn,
|     I'm sitting in the sun.
:::

Baire took the notebook from his pocket. For the first time in his life he had walked and had known before the first step that he would arrive.

## What the game proves

Nothing in it depended on straight threads. A thin set leaves a free disc in each disc, and then Baire takes one a little smaller that lies inside. And he did not have to begin in the middle. He can begin with any disc that you point at. This is the **Baire category theorem**: in a complete land a list of nowhere dense sets never covers a disc, not even the smallest one. In each region there is somebody who is not hit. So a blot is not meagre, and in each region of the map some white is left for ever.

It gives more than one hiding place. Suppose that somebody makes a list of all hiding places on the map. Then lay a dot on each of them. The threads and the dots together are still a list of thin sets, and Baire hides again, at a place that is missing from the list. So there are uncountably many hiding places.

One can also say the theorem with doors. What a closed thin set leaves free is an open door that lets somebody through in each region of the land. An open set that has points in each region is called open and **dense**. The theorem says: behind a list of open dense doors there are residents in each region. A land in which this is true for every such list is called a **Baire space**. (Books use the same two words for the tree of tickets in the last tale. That is one single land. Here it is a property that many lands have.)

Each rule of the game had its work to do.

| What we used | What it gives | What happens without it |
|---|---|---|
| each set is thin | a free disc for the next turn | one blot covers everything |
| the sets are on a list | each has its turn | one dot for each place covers the map |
| the discs have their edge | the end of the walk is still inside | the intervals $0<x<\frac1n$ lie one in the other, and no place is in all of them |
| the discs shrink and the land is complete | a place where the walk arrives | the game among fractions |

## The same game among fractions

The last line of the table is the Kingdom of Fractions. Play the game on its road from $0$ to $1$. The geographers have small flags now, one for each house: $0,1,\frac12,\frac13,\frac23$ and so on. One house is a thin set there, since beside each house there are others. Baire begins with the piece from $\frac18$ to $\frac78$, so the first two flags stand outside. After this he moves as before. If a flag stands in his interval, he goes half a radius away from it and takes a quarter. If it stands outside, he need not move at all. All moves are allowed, the intervals lie one in the other, and their centres are a Cauchy walk. And at the end nobody is at home. There cannot be anybody, because each house of the kingdom has got its flag.

![Figure 4. The game among fractions, with the flags that hit Baire's interval. Each strip shows the last interval in large, with rounded numbers at its ends. The walk goes on well, but the place to which it leads has no house.](figs/04-en.svg)

So the Kingdom of Fractions is not a Baire space. This answers the question on which Baire had spent his boots. Read the theorem once more: it speaks of doors, of open and of dense, and a ruler is not mentioned. We used a complete ruler only to prove it. If there were any complete ruler at all that fits the open sets of the kingdom, however bent and cunning, the theorem would be true there. It is false there. So there is no such ruler, and nobody has to look for it any more.

Oliver asked in a small voice what this meant for his castle with the board *Fractions only*. Tale 11.2 gave each list of doors a complete ruler, so there can be no castle for fractions only. But one can also meet the strangers in person. What door $n$ sends away is a closed set, and it contains no interval, because there are fractions in each interval and this door lets them all in. So it is thin. Take these thin sets, one for each door, and add each fraction as a single dot. This is a list. By the theorem there is somebody on the road who is not hit by it. He comes through all of Oliver's doors, and he is not a fraction. In fact there are uncountably many like him.

::: {.verse}
**Roll-Call**

| He called the fractions, one by one,
|     And each of them was there.
| Between two names he heard a sound,
|     A footstep on the stair.
|
| He shouted: "Is there someone else?"
|     And held the lamp ahead.
| "There's no one here but fractions, sir,"
|     A hundred strangers said.
:::

There is something odd about these strangers. The gaps of door $n$ are at most $\frac4n$ long altogether, and all residents of the castle live in these gaps. This is true for each $n$, so they fit into gaps that are together as short as one likes. A set like this has length $0$. Those who were sent away fill the whole length of the road, and they are only a list of thin sets. Short and thin are two different kinds of small, and a set can be large in one sense and small in the other.

| | Residents of the castle | Those who were sent away |
|---|---|---|
| length | $0$ | the whole road |
| a list of thin sets? | no | yes |

![Figure 5. Two ways to be small, and four sets on the road from 0 to 1. The residents are few thin lines, drawn much too thick, and those who were sent away are all the rest of the road.](figs/05-en.svg)

## Rooms with lids

Not every land has a ruler. Can one play there too? Baire needed a place at the end of his walk, and there is another thing that gives such places: the suitcase from Chapter 5, compactness. Suppose that any two different points of the land have regions that do not touch, and that around each point there is a small room which is compact when one puts the lid on, that is, when one adds its edge. Such a land is called **locally compact Hausdorff**.

Then Baire takes rooms with lids instead of discs. The next thin set leaves a free region in his room. Around a point of this region he takes a room so small that its lid is still inside. (Here one needs that two points can be kept apart.) The rooms lie one in the other, and none of them is empty. The first one is compact, and in a compact room closed sets that lie one in the other like this have a common point. This is the rule about rugs from Chapter 5: if open rugs cover a compact room, a few of them are enough. Take as rugs what lies outside the second room, outside the third and so on. If the rooms had no common point, the rugs would cover the first room, a few would be enough, and then one of the rooms would be empty. So somebody is hidden again.

![Figure 6. Rooms with lids, one in the other, each beside the next thread. No radius is needed. The first room is compact, and so there is a point that lies in all of them.](figs/06-en.svg)

The rooms need not shrink to one point, and nobody can say how large they are. For the game it does not matter. There are two ways into the theorem, and one land may come in by one and not by the other.

| Land | Complete ruler? | Locally compact Hausdorff? | Baire space? |
|---|---|---|---|
| the real line | yes | yes | yes |
| the tree of tickets | yes | no | yes |
| a board with a dial from $0$ to $1$ for each real number; a point is one setting of all the dials | no ruler at all fits | yes, it is even compact | yes |
| the fractions | no | no | no |

The last line has a consequence that sounds as if it came from another book. Take a land of one of the two good kinds that has houses, but so few that they fit on a list. Then some house stands alone, with a region that contains nobody else. If no house were alone, each house would be a thin set, and the whole land would be a list of thin sets. The posts at $1,\frac12,\frac13,\frac14,\ldots$ together with $0$ show it. Each post is alone in a small interval. Only $0$ is not.

![Figure 7. A compact land whose houses fit on a list. Each post has an interval for itself, drawn with dashed edges. Only 0 has neighbours as near as one likes.](figs/07-en.svg)

Now start from the other end. If a complete land has houses and none of them stands alone, then there are so many that no list is long enough. The real line is one of them.

## The road so far

![Figure 8. From thin sets to the game, and from the game to the two kinds of good lands.](figs/08-en.svg)

Baire opened his notebook at the first page and wrote under *Arrivals*: one, on a map, between the threads. The geographers rolled up the sheet and sent the crate back. Only Oliver was not content. With discs, he said, one always knew how small a room was, here and at the other end of the map. With lids nobody could say whether a room here was smaller than a room there. Is there something between a ruler, which knows every distance, and the open sets, which cannot compare two places?

## The mathematical secret

> Let $X$ be a topological space.
>
> **Nowhere dense:** a set $A$ whose closure contains no nonempty open set, $\operatorname{int}(\overline A)=\varnothing$. **Meagre:** a union $A_1\cup A_2\cup A_3\cup\ldots$ of nowhere dense sets.
>
> **Baire space:** if $U_1,U_2,U_3,\ldots$ are open and dense in $X$, then $\bigcap_nU_n$ is dense in $X$. This is the same as: no nonempty open set of $X$ is meagre.
>
> **Theorem (Baire).** $X$ is a Baire space if there is a complete metric for its topology, and also if $X$ is locally compact and Hausdorff.
>
> **Consequences:** $\mathbb Q$ is not a Baire space, so it is not completely metrizable, not locally compact and not a $G_\delta$ set in $\mathbb R$. If $X$ is not empty, countable, and of one of the two kinds in the theorem, then $X$ has an isolated point.

How to read the signs: $\mathbb R$ is the real line and $\mathbb Q$ the set of all fractions. $\overline A$ is the closure, the set with its edge, and $\operatorname{int}$ is the inner part, the largest open set inside. So a nowhere dense set has no inner part, even if one adds its edge. An isolated point is one that is an open set all by itself. "Dense" means that the set meets each nonempty open set.

For a topological group, a group with a topology that fits it, the last statement says more: if it is countable, locally compact and Hausdorff, then all its points are isolated, because the multiplication by a fixed element moves each point to any other point that one likes.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Nowhere dense | A thread: in each disc there is a free disc | The exact word for thin |
| Meagre | A crate of threads with a list | Small in the sense of topology |
| Baire's rule | Half a radius away, a quarter as large | The proof |
| Baire category theorem | Somebody is hidden in each region | Show that something exists without naming it |
| Fractions | A flag on each house | There is no complete ruler for them |
| Length 0 but not meagre | The strangers in Oliver's castle | Thin and short are different |
| Rooms with lids | Compact instead of complete | Lands without a ruler |

## Think about it

1. The geographers always lay the thread through the middle, upright and lying by turns, and Baire goes right, up, left, down, right and so on. At which place $p$ does he arrive? It has fractions for its address, so there is a thread through it in the crate. Why does this not spoil his victory?
2. Can the plane be covered by a list of circles (only the lines, not the discs inside)? Can it be covered by circles at all, if one may also use single dots and need no list?
3. Take the road from $0$ to $1$ and cut an open gap of length $\frac14$ out of the middle. From the middle of each of the $2$ pieces cut a gap of length $\frac1{16}$, from each of the $4$ new pieces a gap of length $\frac1{64}$, and so on. How long are all gaps together? Is what is left nowhere dense?

::: {.answers}
**Answers.** 1. To the right he goes $20$ cm, then back $\frac{20}{16}$, forward $\frac{20}{256}$ and so on. This gives $50+20\cdot\frac{16}{17}=68.82\ldots$, and upwards it is $50+5\cdot\frac{16}{17}=54.70\ldots$ In this game nobody laid the threads through $p$. If they had, he would have moved away from them at that turn, and would have arrived at another place. The hiding place depends on the whole list. 2. Not by a list, because a circle is nowhere dense and the plane is complete. Without a list it is possible: take all circles around one point, and this point as a dot. 3. The gaps have the length $\frac14+\frac2{16}+\frac4{64}+\ldots=\frac14+\frac18+\frac1{16}+\ldots=\frac12$. What is left is closed, and after step $n$ its pieces are shorter than $\frac1{2^n}$, so it contains no interval. It is nowhere dense, and still it has half of the length of the road.
:::

## History notes

**Interval in interval.** René Baire, the son of a tailor in Paris, was a school teacher when he wrote his thesis of 1899 on functions with jumps. On page 65 he takes a set that is made of a list of nowhere dense sets and says that it is "of the first category". Then he chooses in any part of a line an interval without points of the first set, in this one an interval without points of the second set, and so on, and finds a point that belongs to none of them. That is the game with the discs. On the next page he remarks that one cannot see the category of a set by counting its points alone, nor by asking alone whether it is dense. The word "category" has stayed in the name of the theorem.

**What he wanted it for.** The thesis is about functions $f$ that are limits of continuous functions $f_1,f_2,f_3,\ldots$: at each place $x$ the values $f_1(x),f_2(x),f_3(x),\ldots$ come nearer and nearer to $f(x)$. Such an $f$ may have jumps, but by the theorem there are places in each interval at which it is continuous. So the function which is $1$ at each fraction and $0$ at all other places is not such a limit, because it jumps everywhere.

*Source: R. Baire, "Sur les fonctions de variables réelles", Annali di Matematica (3) 3, 1899, section 59, pages 65 and 66; J. J. O'Connor and E. F. Robertson, "René-Louis Baire", MacTutor History of Mathematics.*
