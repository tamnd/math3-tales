---
title: A Door for Every Fraction
form: 2
---

Oliver had bought the doors at a sale, and nobody asked how many there were until the first cart stood in the yard. The delivery note began with door 1, door 2 and door 3. It had no last line.

They were for Baire. The traveller had lost his house, and what he needed, Oliver said, was a castle where one could decide who may come in. It was to stand on the road of all real numbers from $0$ to $1$, with both ends. This road is complete with its ordinary ruler, so nobody gets lost there. The castle has no walls. It has only its doors, one behind the other, and each door lets some guests through and sends the others away. Whoever comes through all the doors is a resident.

The carpenters kept one rule. Each door is an **open** set. If it lets a guest through, it also lets through everybody who stands near enough to him, on every side. How near is near enough may be different for each guest.

## Many open doors and one resident

For the first castle, Oliver chose doors around the middle of the road. Door $n$ lets through each guest who is nearer to $\frac12$ than $\frac1n$. Door $10$ is a gap of one fifth, and door $1000$ is a crack. The guest $\frac12$ himself walks through all of them without pulling in his coat. Any other guest has some distance from $\frac12$, and sooner or later $\frac1n$ is smaller than this distance. So the castle has exactly one resident.

![Figure 1. Doors around 1/2. Each one is open, which the dashed edges show. Only one guest comes through the whole list.](figs/01-en.svg)

This is odd. One guest alone is no open set, because he has no neighbours left. Each door was open, and the castle behind them is not. With five doors it could not happen. A resident has some room at each of the five, and the smallest of five rooms is a room that fits them all. A list without end need not have a smallest room. The rooms $1,\frac12,\frac13,\frac14,\ldots$ shrink to nothing.

What is left behind a list of open doors is called a **$G_\delta$ set**, and one says "G delta". The word "list" matters. If Oliver could have a door for every guest he does not like, he could build each castle that he can think of: the door against the guest $x$ lets everybody through except $x$. But the firm numbers its doors, and there are more real numbers than places on a numbered list. So it is a real question which castles one can have.

| Door $n$ lets through | Who lives in the castle |
|---|---|
| all who are nearer to $\frac12$ than $\frac1n$ | only $\frac12$ |
| all $x$ with $\frac12-\frac1n<x<\frac34$ | the guests from $\frac12$ to $\frac34$, with $\frac12$ and without $\frac34$ |
| all who are nearer than $\frac1n$ to a closed set $F$ | exactly $F$ |
| all except the fraction number $n$ | the irrational numbers |

The third line works in every land with a ruler. Take a closed set, such as a pond with its shore, and let door $n$ be the belt of all places nearer to it than $\frac1n$. A guest who is not in the closed set has some room around him without any point of the set, so one of the belts is too narrow for him.

![Figure 2. A closed set, drawn with a solid edge, and three of its belts, drawn with dashed edges. Behind all belts only the closed set is left.](figs/02-en.svg)

The fourth line was the one that made Baire look up. The fractions from $0$ to $1$ fit on a list: $0,\ 1,\ \frac12,\ \frac13,\ \frac23,\ \frac14,\ \frac34,\ \frac15$ and so on, always with the next larger number below the line. Each fraction gets one door that is closed to him alone. In the castle behind these doors live all the irrational numbers, and among them $\sqrt{\frac12}\approx0.7071$, which is exactly half of the way to the traveller's house. Door number $3$ is the one against $\frac12$, and its porter had time to write.

::: {.verse}
**The Porter of One Half**

| I keep the door against One Half
|     And wear a golden braid.
| There's only one I turn away,
|     And still I'm fully paid.
|
| He came at nine. I shook my head.
|     He bowed and went away.
| I've had no other guest to stop
|     Since nine o'clock that day.
|
| You think that one is not enough
|     To earn a man his bread?
| If I had slept, he would be in.
|     I never went to bed.
:::

## The bill of the porters

Is the castle of the irrational numbers complete? Along the ground it is not. The places $0.854$, $0.677$, $0.588$ and so on in the table below are irrational and come nearer and nearer to $\frac12$, and $\frac12$ is not at home. There is such a hole at each fraction. This was the question at the end of the last tale: can one ruler have enough lamp poles for all of them?

For one hole, or for the edge of any open part of a complete land, the trick is the old one. Let the pole at a place be as high as $1$ divided by the distance to the nearest place outside. We call this number the toll. The new ruler takes the way along the ground, and adds the difference of the two tolls. In a Cauchy walk of this ruler the tolls stay below some number $M$, so the walk keeps a distance of at least $\frac1M$ from the outside, and it arrives inside.

![Figure 3. An open meadow with a crooked ditch. The toll is 1 divided by the distance to the ditch. A walk to the ditch pays more at each stop.](figs/03-en.svg)

So Oliver told every porter to take a toll of his own. The porter of the fraction $q$ takes $\frac1{|x-q|}$ from a guest at the place $x$, and one adds up the differences for all the doors. This was the right idea, and the first bill was infinite. Near each guest there are fractions as near as one likes, and their porters ask for a thousand, a million, and more.

Alice took the pencil and made two changes. No porter may write more than $1$ on the bill for the way from $x$ to $y$. And the porter of door $n$ gets only the part $\frac1{2^n}$ of what he writes. Then all porters together get at most $\frac12+\frac14+\frac18+\ldots=1$. If $q_n$ is the fraction number $n$, the new ruler is

$$\rho(x,y)=|x-y|+\sum_{n\ge1}\frac1{2^n}\min\left(\left|\frac1{|x-q_n|}-\frac1{|y-q_n|}\right|,\,1\right).$$

The sign $\min$ takes the smaller of two numbers. Here are two walks and what they cost.

| Walk to $\frac12$: stop | way of this step | whole bill | Walk to $\sqrt{\frac12}$: stop | way of this step | whole bill |
|---:|---:|---:|---:|---:|---:|
| 0.854 | | | 0.884 | | |
| 0.677 | 0.177 | 0.822 | 0.795 | 0.088 | 0.567 |
| 0.588 | 0.088 | 0.607 | 0.751 | 0.044 | 0.431 |
| 0.544 | 0.044 | 0.399 | 0.729 | 0.022 | 0.223 |
| 0.522 | 0.022 | 0.289 | 0.718 | 0.011 | 0.131 |
| 0.511 | 0.011 | 0.212 | 0.713 | 0.006 | 0.086 |

On the left, the toll at the door against $\frac12$ is about doubled by each step, and the difference is always greater than $1$. So this porter takes his full part, $\frac18=0.125$, every time. The bill of a step never falls below $0.125$, and nobody has promised this walk an end. On the right the bill goes to $0$.

![Figure 4. The bills of the two walks, step by step. On the left the door against 1/2 takes 0.125 each time. On the right it takes less and less.](figs/04-en.svg)

This is the whole proof, if one says it for each walk. First, no arrival is spoiled. If a walk comes near to an irrational place along the ground, the tolls at the first ten doors, or the first thousand, settle down, and all later doors together cost next to nothing. So the bill shrinks to $0$, and the new ruler has the same open sets. Second, no false promise is left. A Cauchy walk of the new ruler arrives on the ground at some real number $x$. Look at one door only. Its part of the bill becomes as small as we like, so its tolls settle down and do not grow without a limit, and so $x$ is not the fraction at this door. One can say this of each door. So $x$ is irrational, and the walk has arrived in the castle.

One ruler is enough for all the holes. We never used that the holes were fractions. The same bill works behind every list of open doors in a complete land.

## A ruler that builds doors

The other direction is a surprise. Suppose that a part of a land with a ruler also has a complete ruler of its own, with the same open sets. Nobody mentioned doors. We build them. Door $n$ lets a guest through if he has an open region around him, less than $\frac1n$ wide, in which any two residents are nearer to each other than $\frac1n$ with their own ruler. Every resident comes through. We also set up the belts around the part and its edge, so that only guests with residents as near as one likes are left.

Now let a stranger come through all the doors. Choose a resident in his region at door $1$, then one who is in his regions at doors $1$ and $2$, and so on. These residents make a Cauchy walk with their own ruler, and that ruler is complete, so the walk arrives at a resident. But it also arrives at the stranger, because the regions shrink around him. A walk has only one end. So the stranger was a resident all the time.

| In a complete land | |
|---|---|
| a list of open doors | gives a complete ruler: the bill |
| a complete ruler | gives a list of open doors: the small regions |

## Fractions only

Baire had been listening with his hat in his hand. In that case, he said, the ruler that he was looking for exists exactly if somebody can build a castle for fractions only. Oliver was already carrying the doors.

He took the list of the fractions. In door $n$ the first fraction gets an open interval that reaches $\frac1n$ to both sides, the second one gets half of this, the third one a quarter, and so on. No fraction is ever sent away. Together the intervals are at most $\frac2n+\frac1n+\frac1{2n}+\ldots=\frac4n$ long. So all the gaps of door $400$ together are no longer than a hundredth of the road, and later doors are as tight as one likes.

![Figure 5. Doors 2, 8 and 32 of the castle for fractions. Each door has an interval around every fraction, but most of them are too thin to be drawn.](figs/05-en.svg)

To test the castle, Alice called irrational guests by their names.

| Guest | Place | Sent away at door |
|---|---:|---:|
| $\sqrt{\frac12}$ | 0.7071 | 2 |
| $\frac{\sqrt5-1}2$ | 0.6180 | 3 |
| $\sqrt{\frac13}$ | 0.5774 | 4 |
| $\pi-3$ | 0.1416 | 8 |

Oliver painted a board with the words *Fractions only* and hung it over door $1$. Baire read it with great respect. Then he asked who had checked it for the guests whose names Alice did not know. Behind each single door there are still irrational guests, because every interval has some, however thin it is. The question is whether one of them fits through all the doors.

## The road so far

![Figure 6. Doors and rulers are the same story, told from two ends.](figs/06-en.svg)

The bill was nailed to the wall that the castle does not have, and Alice wrote under it:

::: {.verse}
**The Bill**

| The first door takes a half at most,
|     A quarter goes to two,
| The third one gets an eighth of it,
|     And so the list goes through.
|
| The bill is never more than one,
|     However long the list,
| And no one gets into a hole
|     By hoping it is missed.
:::

Oliver lay awake and listened for steps. Did somebody walk about in there who was not a fraction? One would have to look for him, and he would have no fraction for an address. There were so many irrational guests that no list was long enough for them. How does one find one person among so many, if nobody can write a list of all of them? For this one needs a library.

## The mathematical secret

> Let $(X,d)$ be a metric space.
>
> **$G_\delta$ set:** a set $A=U_1\cap U_2\cap U_3\cap\ldots$ with open sets $U_n$. Each closed set $F$ is one: $F=\bigcap_n\{x:d(x,F)<\frac1n\}$.
>
> **One door:** if $X$ is complete and $U$ is open with complement $F\ne\varnothing$, then $d(x,y)+\left|\dfrac1{d(x,F)}-\dfrac1{d(y,F)}\right|$ is a complete metric on $U$ with the same open sets.
>
> **A list of doors (Alexandroff, Hausdorff):** if $X$ is complete, each $G_\delta$ set in $X$ is completely metrizable. With $g_n(x)=\dfrac1{d(x,X\setminus U_n)}$ a complete metric is $$d(x,y)+\sum_{n\ge1}2^{-n}\min(|g_n(x)-g_n(y)|,1).$$
>
> **The other direction:** if a part $Y$ of a metric space is completely metrizable, then $Y$ is a $G_\delta$ set.
>
> **Example:** the set of the irrational numbers is completely metrizable.

How to read the signs: $\bigcap_n$ means all points that are in every set of the list. $d(x,F)$ is the distance from $x$ to $F$, the greatest number that is not larger than the distance to any point of $F$. $X\setminus U_n$ is what lies outside door $n$. If a door lets everybody through, it takes no toll, and one leaves out its part of the sum.

If one looks at the guests who were sent away, one sees the opposite kind of set: a union of a list of closed sets, called an $F_\sigma$ set. The fractions are one, because each single point is closed. Whether they are also a $G_\delta$ set is the question over which Oliver lost his sleep, and tale 11.4 answers it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $G_\delta$ set | Who comes through a list of open doors | Sets that are nearly open |
| Rooms that shrink | Only 1/2 comes through | A warning: a list of open sets can leave a set that is not open |
| Belts | A pond and its belts | Each closed set of a metric land is a $G_\delta$ set |
| Toll | 1 divided by the distance to the ditch | Make an open part complete |
| Bill | Each porter gets at most $1/2^n$ | Put a whole list of tolls into one ruler |
| Small regions | A stranger who is a resident | Get doors from a complete ruler |

## Think about it

1. The meadow is the part of the real line to the right of $0$, and the ditch is all the rest. What is the distance of the places $\frac12$ and $\frac14$ with the ruler of one door? What is the distance of $2$ and $4$?
2. Build a list of open doors for the guests from $\frac14$ to $\frac34$, with both ends. Then change it so that $\frac12$ is sent away too.
3. A castle has the doors $U_1,U_2,\ldots$, another one has the doors $V_1,V_2,\ldots$ How do you get one list of doors for the guests who may live in both castles?

::: {.answers}
**Answers.** 1. The toll at $x$ is $\frac1x$. From $\frac12$ to $\frac14$ it is $\frac14+|2-4|=2.25$. From $2$ to $4$ it is $2+\left|\frac12-\frac14\right|=2.25$ too. 2. Door $n$ lets through all $x$ with $\frac14-\frac1n<x<\frac34+\frac1n$. Then put one more door in front that lets everybody through except $\frac12$, or take $\frac12$ out of each door. 3. Mix the lists: $U_1,V_1,U_2,V_2,\ldots$ Each door has its number, and whoever comes through all of them has come through both lists.
:::

## History notes

**Why the letters G and delta.** In his book of 1914, Felix Hausdorff writes $F$ for closed sets and says where the letter comes from: the French "ensemble fermé", which means closed set. For open sets he has the word "Gebiet", which means region, and he writes $G$. The small $\delta$ is the sign for the intersection of a list, in German "Durchschnitt", and $\sigma$ is the sign for its union, in German "Summe". On the next page he proves that in a metric space each closed set is what is left behind a list of open sets. His example is a disc with its edge, which is the intersection of open discs that are a little larger. Those are our belts around the pond.

*Source: F. Hausdorff, Grundzüge der Mengenlehre, Leipzig, 1914, pages 304 to 306.*

**A mathematician at the theatre.** The bill of the porters belongs to a theorem that is often called after Pavel Aleksandrov, who also spelled his name Alexandroff. He had his first important result in 1915, about sets that one gets from open sets by unions and intersections of lists, again and again. Then his teacher gave him the most famous open question about sets, and he did not solve it. He thought that he was not good enough for mathematics, left Moscow and produced plays in a theatre. Today we know that this question can be neither proved nor disproved. In 1920 he came back. So he had been sent away at a door through which nobody could go.

*Source: J. J. O'Connor and E. F. Robertson, "Pavel Sergeevich Aleksandrov", MacTutor History of Mathematics.*
