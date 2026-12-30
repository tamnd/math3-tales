---
title: Two Readers on One Chair
form: 2
---

The whispering was about lamps. In the reading room of Topolia anybody may ask for a lamp of his own, and the light of such a lamp is an **open set**: whoever sits in it has a little light on all sides, and the edge itself is dark already. The gentleman on chair 2 was reading a ghost story and liked it gloomy. The lady on chair 5 was reading a cookery book and liked to see the pudding. Neither wanted to be disturbed by the other's light.

Alice held the end of Oliver's ruler. From chair 2 to chair 5 it was three metres, so each lamp was allowed to reach half of that, one metre and a half. The first lights the places from $0.5$ to $3.5$, the second the places from $3.5$ to $6.5$. The place $3.5$ lies on both edges, and so it lies in neither light. The two lights do not meet at all.

![Figure 1. Two readers, two lamps. Each lamp reaches half of the distance. A dashed edge does not belong to the light.](figs/01-en.svg)

Half of the distance always works. If two readers sat only one millimetre apart, each would get a lamp of half a millimetre. So on a line, in a plane or in a room any two different people can be left in peace by each other. A world in which this is possible for **any two different residents** is called a **Hausdorff** world: there is a lamp for the one and a lamp for the other, and the two lights have no point in common.

It sounds like good manners rather than mathematics. Surely two people who are different can be kept apart?

## What is in the cupboard

Hardly anybody in Topolia has a ruler. A world there comes with a list of open sets, and these are the only lamps in the cupboard. In a room with two chairs, $a$ and $b$, one can read the whole list.

| The room | The lamps in the cupboard | Can $a$ and $b$ be kept apart? |
|---|---|---|
| First | nothing, $\{a\}$, $\{b\}$, $\{a,b\}$ | yes: $\{a\}$ and $\{b\}$ do not meet |
| Second | nothing, $\{a\}$, $\{a,b\}$ | no: each lamp for $b$ also lights $a$ |
| Third | nothing, $\{a,b\}$ | no: there is one lamp, and it lights everybody |

The chairs are the same in all three rooms, and in the second and the third there is no peace. The two readers there are different people, but the world has no words, that is, no open sets, in which to say so fairly.

![Figure 2. Three rooms with the same two chairs and different lamps. Only in the first can the readers be kept apart.](figs/02-en.svg)

## The brothers Nought

One may think that this is a disease of small rooms. But the long bench of the reading room runs through the hall like an endless line, and on it sat the brothers Nought. They were twins. They did not sit side by side. Each of them sat at the place $0$.

You can build this bench yourself. Take a line, lift out the point $0$, and put two points in the empty place, one brother and the other. A lamp for the first brother lights him and a small piece of the bench on both sides of him, but not his twin. A lamp for the second does the same for the second. So each brother has a light of his own in which the other does not sit, and Bernard thought that the matter was settled.

It was not. Give one brother a lamp that reaches $\frac1{10}$ to each side and the other a lamp that reaches $\frac1{100}$. The place $\frac1{200}$ lies in both lights. Take shorter lamps, and a place still nearer lies in both. Whatever two lamps you choose, the lights meet on the bench beside the brothers. The brothers found this rather cosy.

![Figure 3. The twins at the place 0. Each lamp lights one twin only, and yet any two of the lights share the bench on both sides.](figs/03-en.svg)

Then there was the bookworm. It ate its way along the bench, was at the place $1$, then at $\frac12$, at $\frac13$, at $\frac14$ and so on. In a world without a ruler, to **arrive** at a point means this: whatever lamp you put over the point, from some step on the worm stays in its light. The first brother said that the worm had arrived at him. The second said the same. Both were right, and Bernard had to pay the damage twice.

In a Hausdorff world he would have paid once. There one gives the two brothers lamps whose lights do not meet. If the worm arrived at both, it would have to sit in both lights at the same time in the end, and there is no such place. So **in a Hausdorff world a sequence arrives at one point at most.**

::: {.verse}
**The Brothers Nought**

| "My place is nought," said brother one.
|     "And mine is nought," said he.
| "So if you come to visit him,
|     You must have come to me."
|
| The worm went by a half, a third,
|     A quarter and a bit,
| And knocked at last at nought's front door,
|     And both had answered it.
:::

## A rug that Bernard brings himself

What has all this to do with the suitcase? A world goes into it, as we know, if from each open cover a few rugs are already enough. Such a world is compact. Now cut a part out of a world that is packed. Does the part go in as well?

Not every part does. The string with both ends is packed, and if you take away the ends, what is left stays out. But a **closed** part always goes in, that is, a part $C$ whose outside is open. The outside is then a rug itself, and this is the whole trick. A customer brings rugs that cover $C$. Bernard, who never brings a rug, brings one today, and it covers everything outside $C$. Now the whole world lies under rugs. The world is compact, so a few of them are enough. Then Bernard takes his own rug back. It never covered a point of $C$, so nobody in $C$ misses it, and the few other rugs cover $C$.

![Figure 4. The closed part C of the string is orange. Bernard's own rug covers what lies outside. When it goes, C is still covered.](figs/04-en.svg)

So **a closed part of a compact world is compact.** The large world has to be compact, for the endless line is closed in itself and is not compact at all.

## The smallest of a few lamps

Is it also true the other way round? If a part $K$ goes into the suitcase, is it closed? In a Hausdorff world, yes, and here the lamps come back.

Take the string $K=[0,1]$ and a reader $x$ who sits outside, at the place $1.2$. We have to find some room round $x$ that does not touch $K$. One sees it at once, but we want a reason that works without looking. Let $x$ quarrel with each point $y$ of the string separately. For each quarrel there is a pair of lamps whose lights do not meet, and we take half of the distance again.

| The point $y$ of the string | Half of the distance to $1.2$ | The lamp for $y$ lights | The lamp for $x$ lights |
|---|---|---|---|
| $0$ | $0.6$ | from $-0.6$ to $0.6$ | from $0.6$ to $1.8$ |
| $0.75$ | $0.225$ | from $0.525$ to $0.975$ | from $0.975$ to $1.425$ |
| $1$ | $0.1$ | from $0.9$ to $1.1$ | from $1.1$ to $1.3$ |

There are infinitely many points $y$, so there are infinitely many quarrels. But the lamps for the points $y$ are open sets that cover the string, and the string is compact. A few are enough, and in fact the three in the table cover it. Now look at the last column. The smallest of the three lamps for $x$ lights the places from $1.1$ to $1.3$. It lies inside the other two, so it meets none of the three lamps that cover $K$. This is the room round $x$. Each point outside has such room, so the outside is open and $K$ is closed.

![Figure 5. Three lamps cover the string. The smallest lamp of x meets none of them, and so it does not touch the string.](figs/05-en.svg)

If the string is not compact, the reason breaks at the word "smallest". Take away the end $0$ and let $x$ sit there. His quarrel with the point $\frac1{10}$ leaves him a lamp of $\frac1{20}$, the quarrel with $\frac1{100}$ a lamp of $\frac1{200}$. Of a few lamps one is the smallest. Of all these lamps none is the smallest, and no light remains.

And if the world is not Hausdorff, there are no pairs of lamps to begin with. In the second room with two chairs the part $\{a\}$ is compact, for it has only one point. It is not closed, because its outside $\{b\}$ is not among the lamps. So the words closed and compact do not mean the same, and each of the two theorems has its own condition.

## Rugs that travel backwards

A machine takes the points of one world and gives points of another. If it is **continuous**, open sets can be carried back: the points that the machine sends into an open set form an open set themselves. Now put a compact world $X$ into the machine. A customer brings rugs for what comes out. Bernard carries each of them back through the machine and lays them over $X$. A few are enough there, and the same few are enough on the other side. **What a continuous machine makes of a compact world is compact.**

![Figure 6. Four rugs cover what comes out. Carried back, they cover the string, and two of them are enough on both sides.](figs/06-en.svg)

This is worth more than it seems. Let the machine give a number for each place of the string, for example the temperature. The numbers that come out form a compact part of the line. So they do not run away without end, and the part is closed, so it contains its highest number. Hence there is a place on the string that is the warmest of all, and nobody has to measure infinitely many places to be sure of it. A string that has lost its end $0$ has no such luck. There the machine $\frac1x$ gives $10$, $100$, $1000$, and no highest number.

## The ring that would not open

At last Bernard bent the string into a ring. If the string has its beginning $0$ but has lost its end $1$, then each point of the ring comes from exactly one point of the string, and the bending is continuous. And yet string and ring are not the same world. On the ring the places $0.99$ and $0$ are neighbours, while on the string they lie at the two ends. On the way back the ring must be torn open.

Now take the string with both ends and tie them together, so that $0$ and $1$ are one point. Here the way back does no harm. One could check this by hand, but there is a theorem that does it for us: **if a compact world goes into a Hausdorff world by a continuous machine, one to one, so that no point is left over, then the way back is continuous too.** The two worlds are then the same for a topologist, or **homeomorphic**.

The reason uses everything of this evening. The way back is continuous if closed parts come out of the machine as closed parts. Take a closed part of the compact world. It is compact, by the rug that Bernard brings himself. What the machine makes of it is compact, because rugs can be carried back. And a compact part of a Hausdorff world is closed, by the smallest lamp.

| Into the machine | Out of it | Compact in front? | Hausdorff behind? | Way back continuous? |
|---|---|---|---|---|
| string with one end | ring | no | yes | no, the ring is torn |
| string, two ends tied together | ring | yes | yes | yes |
| first room with two chairs | second room | yes | no | no, $\{b\}$ is open in front and not behind |

![Figure 7. Above, the string with one end becomes a ring, and the way back tears it. Below, both ends are tied together, and nothing is torn.](figs/07-en.svg)

## The road so far

![Figure 8. From two lamps to a way back that needs no check.](figs/08-en.svg)

Compact means that a few are enough. Hausdorff means that two can be kept apart. Where both meet, each closed part can be packed and each packed part is closed, and one direction of a machine vouches for the other.

::: {.verse}
**Good Night, Reading Room**

| Now each has a lamp and a circle of light,
| And no two of the circles meet.
| The ghost has gone home at the end of the night,
| And the pudding is ready to eat.
|
| Of lamps without number not one is the least,
| And the dark comes as close as a hair.
| But a few are enough for a ghost and a feast,
| And the smallest leaves room for a chair.
:::

Two strings are packed by now, and a brass ring. The lady with the cookery book stood up, looked at the long wall of the reading room, which is a string wide and a string high, and asked what it would cost to take that home. Can one pack a whole wall?

## The mathematical secret

> **Hausdorff.** A space $X$ is Hausdorff if for any two different points $x$ and $y$ there are open sets $U$ and $V$ with $x\in U$, $y\in V$ and $U\cap V=\varnothing$. In a Hausdorff space a sequence has at most one limit.
>
> **Closed and compact.** A closed subset of a compact space is compact. A compact subset of a Hausdorff space is closed.
>
> **Images.** If $X$ is compact and $f:X\to Y$ is continuous, then $f(X)$ is compact. If the values are real numbers and $X$ is not empty, $f$ has a largest and a smallest value.
>
> **The way back.** A continuous bijection from a compact space to a Hausdorff space is a homeomorphism.

$U\cap V$ is what the two sets have in common, and $\varnothing$ is the empty set. A bijection meets each point of $Y$ exactly once. The bench of the twins is called the line with two origins.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Hausdorff | Two lamps whose lights do not meet | Be sure that a sequence has one limit at most |
| Line with two origins | One worm, two bills | Remember that different does not mean kept apart |
| Closed in compact | The extra rug that goes home again | Pack parts of a packed world |
| Compact in Hausdorff | The smallest of a few lamps | Find room outside |
| Continuous image | Rugs carried back | Know that a highest value exists |
| Way back | The ring with its ends tied | Check one direction instead of two |

## Think about it

1. A room has three chairs $a,b,c$ and the lamps nothing, $\{a\}$, $\{b,c\}$, $\{a,b,c\}$. Is it Hausdorff?
2. In the quarrel over the string $[0,1]$ the reader $x$ now sits at $1.5$. Are the lamps for $y=0$ and $y=1$ enough to cover the string, if each reaches half of the distance? If not, add one.
3. A continuous machine takes the points of a ring and gives numbers. Can its results be exactly the numbers between $0$ and $1$, without $0$ and $1$?

::: {.answers}
**Answers.** 1. No. Each lamp that lights $b$ also lights $c$. The reader $a$ has peace, but Hausdorff is asked of each pair. 2. No. The lamp for $0$ reaches $0.75$ and lights the places up to $0.75$, the lamp for $1$ reaches $0.25$ and begins at $0.75$. The point $0.75$ itself is dark. A third lamp for $y=0.7$ reaches $0.4$ and lights it. 3. No. The ring is compact, so the results form a compact set, and $(0,1)$ is not compact.
:::

## History notes

**The mathematician who had a hit in the theatre.** Felix Hausdorff was born in 1868 and would have liked to become a composer, but his parents talked him out of it. As a young lecturer in Leipzig he moved mostly among writers and artists. Under the name Paul Mongré he published literary and philosophical works, and in 1904 a farce. It was performed in 1912 with great success. Two years later came his book "Grundzüge der Mengenlehre", in which he built a theory of topological spaces. In January 1942 he and his wife and her sister, who were of Jewish families, were told that they would be interned. They took their own lives on 26 January.

*Source: J J O'Connor and E F Robertson, "Felix Hausdorff", MacTutor History of Mathematics Archive.*
