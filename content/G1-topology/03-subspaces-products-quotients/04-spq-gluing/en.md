---
title: The Tailor Sews the Borders
form: 2
quote: "This is milestone 0. Your friend is at milestone 0 too. No, not here."
by: "The landlord of the blue inn"
---

The soup was cold by the time Möbius asked whether anybody still needed the bowls. He had already threaded a needle, so nobody liked to say yes.

There were two of them, one white and one blue. He turned the blue one upside down and set it on the white one, rim to rim, as Professor Abel had done. All that day he had glued one sheet to itself, and for that there was a rule: a set is open in the new world when all that it is made from is open on the sheet. But on which sheet was one to look now? There were two bowls. Before a tailor can sew two worlds together, they must be one world, and Oliver remarked that these two had stood on the same table all evening without becoming one.

## Side by side

It takes less than you would think. Take the points of both bowls, and sew nothing. Now you need the list of open sets, the neighbourhoods in which each resident has some room on all sides. An ant in the white bowl looks for its room in the white bowl. What happens in the blue one is no concern of the ant. So a set is open when its white part is open in the white bowl and its blue part is open in the blue bowl. The world with this list is called the **disjoint union** of $X$ and $Y$, and it is written $X\sqcup Y$.

![Figure 1. Two bowls side by side are one world. This open set has a part in each bowl, and each part is open in its own bowl.](figs/01-en.svg)

How far apart must the bowls stand? The rule does not ask. A crumb of bread may lie between them, or the sea. "Side by side" is only our picture for it.

With small worlds you can write the whole list. The small world from the ice cream shop has two points, $a$ and $b$, and three open sets: the empty one, $a$ alone, and both. Take a white copy of it and a blue copy with the names $a'$ and $b'$. Each open set on the white side may go with each one on the blue side.

| White part, blue part | empty | $a'$ | $a',b'$ |
|---|---|---|---|
| **empty** | empty | $a'$ | $a',b'$ |
| **$a$** | $a$ | $a,a'$ | $a,a',b'$ |
| **$a,b$** | $a,b$ | $a,b,a'$ | $a,b,a',b'$ |

Two points and two points make four, but three open sets and three open sets make nine. Look at the lower left corner of the table. The whole white copy is an open set, and so is the whole blue one. What remains when you take away an open set is closed. So the white copy is open and closed at the same time. A door cannot be that, but a set can. Here it only means that no ant on the rim of the white bowl leans against the blue one.

## Rim to rim

Now the needle can start. Each point of the blue rim is sewn to the point of the white rim on which it lies. The rule for quotients needed one world to look at, and here it is, the two bowls side by side. Half a pond in the white bowl and half a pond in the blue one, with their straight sides at the same piece of the rim, become one round pond on the seam. An ant that swims across it finds no trace of a needle in the list of open sets.

![Figure 2. Point on point, rim to rim. The two halves of a pond meet at the seam, and the two bowls are a sphere.](figs/02-en.svg)

The new world is the sphere $S^2$, the skin of a ball. (The small 2 says that it is a surface.) To see that nothing has gone wrong, press both bowls flat. Each one is now a round piece of cloth, and each of its points has a place $(x,y)$ with $x^2+y^2\le1$. Send the point of the blue cloth at $(x,y)$ up to the height $\sqrt{1-x^2-y^2}$, and the point of the white cloth at the same place down to $-\sqrt{1-x^2-y^2}$. At the place $(0.6,0)$ that gives the heights $0.8$ and $-0.8$, two points of the sphere, one above the other.

![Figure 3. A cut through the sphere. Over the place 0.6 the blue cloth goes up to 0.8 and the white cloth goes down to −0.8. On the rim both heights are 0.](figs/03-en.svg)

On the rim $x^2+y^2=1$, and the root is 0. So the two cloths send a sewn pair of points to one and the same place, just as the weather map gave one temperature to the officer. Such a map passes down to the sewn world. It is continuous there, it reaches the whole sphere, and no other two points meet. The way back is continuous too. For this we borrow once more from the chapter on compact spaces, because each cloth has the whole of its rim.

## A seam is a map

Möbius looked for something else to sew, and he found the hole in Oliver's sleeve. A round patch has a rim. But the sleeve is a cloth of its own, and the rim of the patch may come to lie anywhere on it. What must a tailor know before the first stitch? For each point of the rim, he must know the point of the sleeve on which it goes. That is a map.

So let $A$ be the part of $X$ that is sewn, and let $f:A\to Y$ be continuous. Put $X$ and $Y$ side by side and glue each point $a$ of $A$ to the point $f(a)$. The new world is written $X\cup_fY$. Take two rings, for example. Let $X$ be the first ring, let $A$ be one single point of it, and let $f$ send this point to a point of the second ring $Y$. One stitch, and $X\cup_fY$ is a figure eight. The seam is the map $f$, and nobody says that it must send different points to different points. The rim may be pulled together to a single point, or go round a ring twice.

| What is sewn on | The part $A$ | Where $f$ sends it | The new world |
|---|---|---|---|
| a round cloth | its rim | to the rim of a second cloth, point on point | the sphere |
| a ring | one point | to one point of a second ring | a figure eight |
| a round cloth | its rim | all of it to one single point | a bag with its string pulled tight, the sphere again |
| a round cloth | its rim | twice round a ring | the projective plane |
| a Möbius strip | its one edge | to the edge of a second Möbius strip | the Klein bottle |

Two spaces that are joined in one point are called a **wedge**, and the figure eight is the wedge $S^1\vee S^1$. The third line is the drawstring from the last tale. The fourth is the projective plane, which we met there as well: a rim that goes twice round a ring is back at its first place after half its way, so each point of the rim meets the point opposite. At the fifth line Oliver went quiet. He had used up a whole sheet on that bottle, and it can be made from two strips. Puzzle 3 shows why.

![Figure 4. The last four lines of the table. The blue part is sewn, and the arrow shows where it goes. At the lower left, two opposite points of the rim come to one point of the ring.](figs/04-en.svg)

There is one more pattern that no tailor would leave out. Lay a ring at each height of a string, and you have a tube, which is the product of a ring and a string. Pull a string along its upper rim until the rim is one point. You get a party hat. Any space $X$ can take the place of the ring: put a copy of $X$ at each height, and pull the uppermost copy together to one point. The result is called the **cone** $CX$. Put your hand on the hat and press it flat: it is a round cloth, with the tip in the middle. If you pull the lower rim together as well, you get a paper lantern, and that is once more a sphere.

![Figure 5. A tube, a hat and a lantern. The upper rim becomes one point, and then the lower rim does.](figs/05-en.svg)

## Two inns at milestone 0

Möbius had two copies of the map of the King's road, which runs straight through Topolia and has a milestone for each number. He sewed one copy on the other, each milestone to the same milestone. That should have given the same road again. But at milestone 0 there was an inn on each map, a blue one and an orange one, and he did not like to put a needle through an inn. So he sewed everything together except the two points 0.

![Figure 6. Above, two copies of the road, sewn at each point except at 0. Below, the new road. It has two inns at milestone 0.](figs/06-en.svg)

The children wanted to try the new road, and they agreed to meet at milestone 0 at three. Both were on time. Alice sat down at the window of the blue inn, and Oliver sat down at the window of the orange one. At four a man with a tray of cheese came along the road. Alice saw him at milestone 1, and at milestone $0.1$, and at $0.01$, which is almost at the door. Then she saw him from behind, at milestone $-0.01$, with one cheese less. Oliver had bought it.

::: {.verse}
**Three o'Clock at Milestone Nought**

| At milestone nought, at three o'clock,
|     They promised they would meet.
| She sat and listened for his knock,
|     He sat and watched the street.
|
| The man with cheese came down the lane,
|     She saw him near the door,
| And then she saw him go again,
|     With one less than before.
|
| The clock struck four, the clock struck five.
|     The cheese was cut for two.
| He wondered when she would arrive
|     And ate her half up too.
|
| At six they left by different doors
|     And stood there, toe to toe:
| Two inns there are, two roofs, two floors,
|     But just one road to go.
:::

"Where have you been?" asked Alice. "At milestone 0," said Oliver, "since three." Both had told the truth. They had been at two different points. Why did it feel like one? Ask for the neighbourhoods. A neighbourhood of the blue inn holds the inn and a piece of road on both sides of it, as short as you like. For the orange inn it is the same. But the road is the same road.

| Alice's piece of road reaches to | Oliver's reaches to | Road that lies in both |
|---:|---:|---|
| $1$ | $1$ | from $-1$ to $1$, without the inns |
| $0.1$ | $1$ | from $-0.1$ to $0.1$, without the inns |
| $0.1$ | $0.01$ | from $-0.01$ to $0.01$, without the inns |

However short they make their pieces, the shorter one lies in both. On an ordinary line that cannot happen. Between two different milestones there is a third, so you can give each of them a piece of road that stops before the third. Here no two neighbourhoods keep the inns apart. A traveller who rests at the milestones $1,\frac12,\frac13,\frac14$ and so on comes to the blue inn and to the orange inn, since each neighbourhood of either one holds all of his later resting places. His one walk has two ends.

![Figure 7. Two windows. The blue piece of road and the orange piece have the dark part in common, however short they are.](figs/07-en.svg)

You cannot notice this in one inn alone. The blue inn with the whole road is a true copy of the line, and so is the orange one. The world is ordinary near each point, and it was sewn from two ordinary lines.

Look at the part $A$ of this seam. The road without milestone 0 is not closed. It comes as near to 0 as you like, and 0 is not in it. A tailor would say that the hem was not sewn. That is why $A$ has to be closed in the pattern $X\cup_fY$, as the rim of a cloth is, or a single point of a ring. A closed $A$ does not promise everything, since $X$ or $Y$ may already be odd worlds themselves. But it promises that both keep their shape: $Y$ lies in the new world as a closed part, the rest of $X$ lies there as an open part, and each of the two still has the open sets that it had before. We state this here and do not prove it.

## The road so far

![Figure 8. From two bowls to two inns.](figs/08-en.svg)

So what was one to look at, before two worlds are sewn together? At both, side by side. That evening Möbius closed the hole in the sleeve and hummed a song for the needle:

::: {.verse}
**What the Needle Says**

| In and out and in I go,
| Rim to rim and row by row.
| Where I've been, no ant will find
| Any seam I left behind.
|
| Sew a point upon a ring,
| Sew a rim to anything,
| Twice around, or on one spot:
| Tell me where, and there's my knot.
|
| But the edge of what you sew
| Must be sewn as well, you know.
| Leave one little point undone,
| And you'll have two inns, not one.
:::

By then his watch had stopped. He shook it and held it to his ear. Tomorrow they would have to go to the clockmaker, he said, who had a brass wheel in the window. You could turn it a little, and it looked the same as before. Alice thought about this on the stairs. If a wheel looks the same after a turn, has the turn done anything?

## The mathematical secret

> **Disjoint union:** $X\sqcup Y$ is a copy of $X$ and a copy of $Y$ without a common point. A set $W$ is open if and only if $W\cap X$ is open in $X$ and $W\cap Y$ is open in $Y$. A map from $X\sqcup Y$ is continuous if and only if it is continuous on $X$ and on $Y$.
>
> **Adjunction space:** let $A\subseteq X$ be closed and let $f:A\to Y$ be continuous. Then $X\cup_fY$ is the quotient of $X\sqcup Y$ in which each $a\in A$ is glued to $f(a)$.
>
> **Wedge:** $X\vee Y$ is the quotient of $X\sqcup Y$ in which one chosen point $x_0$ of $X$ and one chosen point $y_0$ of $Y$ are glued, and nothing else.
>
> **Cone:** $CX=(X\times[0,1])/(X\times\{1\})$. The cone on a circle is a disc.
>
> **Line with two origins:** two copies of $\mathbb R$, glued at each $x\ne0$. Each point has a neighbourhood that is a copy of $\mathbb R$. Each neighbourhood of one origin meets each neighbourhood of the other, and the points $\frac1n$ go to both.

How to read the signs: $\sqcup$ is a union in which the two parts are kept apart, even if they were made from the same points. $X\cup_fY$ is read "X glued to Y along f". A single point of the new world is a point $y$ of $Y$ together with all points of $A$ that $f$ sends to $y$, or it is a point of $X$ that is not in $A$. If $Y$ is one point, all of $A$ becomes one point, and we have the collapse $X/A$ again.

The hat is pressed flat by the map $(p,t)\mapsto(1-t)\,p$, where $p$ is a point of the ring and $t$ is the height from 0 to 1. At height 0 it gives the ring, and at height 1 it gives the middle point for every $p$. Only the points of the upper rim meet, and these are the points that the string has pulled together. The lantern is called the **suspension** of the ring.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Disjoint union $X\sqcup Y$ | Two bowls and a crumb | Make one world of two before you sew |
| Sewing rim to rim | A pond half in each bowl | Build a sphere from two discs |
| Adjunction $X\cup_fY$ | The patch on the sleeve | Say with a map where each point of the seam goes |
| Wedge | A figure eight | Join two spaces in one point |
| Cone | The party hat | Bring all points of a space together in a new point |
| Line with two origins | Two inns, one road | Remember that good spaces can be glued to an odd one |
| $A$ is closed | The hem | Keep both parts as they were |

## Think about it

1. Take two strings, each a copy of $[0,1]$. Sew an end of the first to an end of the second. What do you get? And what do you get if you sew the middle of the first to the middle of the second?
2. In the world with two inns, is the blue inn alone a closed set?
3. Lay out the sheet of the Klein bottle from the last tale: the arrows on the upper and lower sides are alike, and those on the left and right sides are opposite. Cut it along two level lines, at one quarter and at three quarters of its height. Which two pieces fall out of the finished bottle?

::: {.answers}
**Answers.** 1. End to end gives one longer string, a copy of $[-1,1]$. Middle to middle gives a cross with four arms. It is not a string, for near the sewn point there are four ways to go. 2. Yes. All the rest must be open, that is the road and the orange inn. The orange inn has a piece of road on both sides that does not hold the blue inn, and each point of the road has one too. 3. Two Möbius strips. The band in the middle has its left and right ends glued with opposite arrows. The upper and the lower band are sewn together along the upper and lower sides, and the ends of this wide band are also glued with opposite arrows. The cuts are the seam in the fifth line of our table.
:::

## History notes

**The bottle on the windowsill.** Klein described his bottle in 1882. In the words that Konrad Polthier quotes, one inverts a piece of a rubber tube and lets it pass through itself, "so that outside and inside meet". As a schoolboy Polthier got a glass one from a friend who made glass for physics lessons. He filled it half with red water and used it as a thermometer. In the first cold night the air in it shrank and more air was sucked in. When the morning warmed it up again, the red water ran over the windowsill. In a Klein bottle of glass no wall parts the inside from the outside, and the water had found the way.

*Source: Konrad Polthier, "Imaging maths: Inside the Klein bottle", Plus Magazine, 1 September 2003.*

**A name in two letters.** In 1949 Henry Whitehead gave a name to spaces that are built up piece by piece: CW complexes. The two letters stand for two conditions, "closure finiteness" and "weak topology". He was a man who talked mathematics best on a walk. When he inherited his mother's cattle, he and his wife bought a farm north of Oxford, and guests went over it with him and a dog that did not obey him much. The C asks that each piece, together with its rim, meets only a finite number of the other pieces. The W is an old friend of ours: a set is open in the whole when its part in each piece, with the rim, is open there, as with our two bowls.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter C, and "Henry Whitehead", MacTutor History of Mathematics.*
