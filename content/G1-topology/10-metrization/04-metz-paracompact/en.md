---
title: A Small Fire and All the Fire Brigades
form: 2
---

The fire was about as large as a tea cake. It burned in a waste-paper basket, in a room of the palace that looks out on Long Street at house number $0$. A child could have blown it out, if a child had been able to reach it.

But the fire brigades of the kingdom had heard the bell. They have the numbers $1,2,3,\dots$, and each of them has a district in Long Street. A whole kingdom of helmets stood on the stairs, and more came round the corner without end. Everybody shouted that he was responsible, and all of them were right.

Alice crept through under the ladders with the teapot from the kitchen and poured it into the basket. The fire was out, and the crowd was still growing. How can one share out a street so that help comes to every house, and never all the help in the world?

## Three decrees

On the next morning three decrees of the king hung in Nagata's shop window, because more people look into it than into the law book.

| Decree | What it says | What a mathematician calls it |
|---|---|---|
| First | Each house lies in at least one district, and the edge of a district does not belong to it | An **open cover** |
| Second | Around each house there is some room that only finitely many districts enter | The districts are **locally finite** |
| Third | Whoever draws new districts draws each of them inside an old one | A **refinement** of the old cover |

A city is called **paracompact** if one can always do this: whatever open cover the king begins with, there is a new open cover that keeps the second and the third decree. The word sounds like a disease of chalk. But it says only that no crowd is necessary.

Long Street has no beginning and no end, and there is a house at each number, not only at the whole ones. Brigade $n$ was responsible from house $-n$ to house $n$, without these two themselves. So its district was the open set $(-n,n)$. The first decree was kept, because each house lies in $(-n,n)$ as soon as $n$ is large enough. But house $0$ lies in $(-1,1)$, in $(-2,2)$, in $(-3,3)$ and in all the others too. That was the reason for the crowd.

![Figure 1. The old districts in Long Street. House 0 lies in each of them. The dashed ends do not belong to the district.](figs/01-en.svg)

::: {.verse}
**All of Them**

| The first brigade had brought a hose,
|     The second brought one more.
| The third one stood on someone's toes,
|     The fourth one blocked the door.
|
| The fifth and all that came behind
|     Filled up the street and square,
| And none of all of them could find
|     The reason they were there.
:::

## Some room around the house

Why does the second decree speak of *room around the house*, and not of the house itself? Oliver thought that this was the love of kings for long sentences. It would be enough, he said, if each house lay in only finitely many districts.

Nagata drew him a street in which this is so. The first district goes from $\frac12$ to $1$, the next from $\frac13$ to $\frac12$, the next from $\frac14$ to $\frac13$, and so on, always without the ends. No house lies in more than one of them. House $0$ lies in none at all. But a fire does not stay at a number. If it spreads from house $0$ to the right, by however little, it runs at once into infinitely many districts, and the stairs are full again.

![Figure 2. Districts that crowd at 0. Each house lies in at most one of them, and still infinitely many enter each room around 0.](figs/02-en.svg)

"Locally finite" does not mean either that there are finitely many districts. A street without end needs infinitely many. It means that from no house does one *see* infinitely many, if one looks around closely enough. What is good for a street is good for sums as well: where only finitely many numbers are not $0$, one can add in peace.

## Crossing out does not help

Oliver now wanted to send brigades home. He took a red pencil and crossed out districts, first each second one, then nine of ten. But he could not cross out all of them up to some last one. If only finitely many are left, the largest ends somewhere, and the houses behind it burn. And if infinitely many are left, house $0$ lies in all of them. So with crossing out one can never keep both the first and the second decree here.

This is why the third decree allows something else: one may cut the districts smaller. Give each whole number $n$, also the negative ones, a brigade with the district from $n-1$ to $n+1$. House $2.3$ now lies in the districts around $2$ and around $3$. If one takes a room of $0.5$ on both sides, from $1.8$ to $2.8$, the district around $1$ also enters, and no other. More than three never enter such a room. And each new district lies in an old one, for example $(1,3)$ in $(-3,3)$.

![Figure 3. The new districts. The room around house 2.3 is entered by three of them.](figs/03-en.svg)

| Districts | How many contain house 0? | How many enter a small room around 0? | Second decree |
|---|---|---|---|
| $(-n,n)$ for $n=1,2,3,\dots$ | all | all | broken |
| $(\frac1{n+1},\frac1n)$ for $n=1,2,3,\dots$ | none | infinitely many | broken |
| $(n-1,n+1)$ for each whole number $n$ | one | three | kept |

This was one cover. But Long Street keeps the decrees for each cover that a king can think of. Take the piece from $n$ to $n+1$ with both ends. It is compact, as we know from the chapter on suitcases, so finitely many of the old districts are enough for it. Cut these few so that they do not reach beyond $n-1$ and $n+2$. Do this for each piece. Then each house has a room that is entered from only a few pieces, and from each piece come only finitely many districts. So Long Street is paracompact, and it is not compact. In a compact city it is even shorter: there one may cross out until finitely many are left.

## Who does the work at house 2.3?

Two brigades are responsible for house $2.3$, and each waited politely for the other. So Nagata wrote a duty list. Brigade $n$ does all the work at house $n$, and its share gets smaller evenly to both sides, until it is $0$ at $n-1$ and at $n+1$. At house $2.3$ brigade $2$ has the share $0.7$ and brigade $3$ the share $0.3$, and all others have $0$. Everywhere the shares add up to $1$.

![Figure 4. The shares of the brigades 1, 2, 3 and 4. At house 2.3 they are 0.7 and 0.3, and together 1.](figs/04-en.svg)

Such a list is a **partition of unity**. Each share is a painting, that is, a continuous function to $[0,1]$. There are infinitely many of them, and still nobody needs weights such as $\frac12,\frac14,\frac18$ this time. In some room around each house only finitely many are not $0$, so there it is a sum as in school. Whoever has a good rule for each district can in this way make one good rule for the whole city, half from here and half from there. In a paracompact Hausdorff city each open cover has such a list. That is what the decrees are good for.

## The queue at the town hall

Long Street is an orderly street. What about a city in which the old districts lie across each other in a wild way, and are perhaps so many that no list has them all? Professor Abel read out a sentence that is short for what it says: each city with a ruler is paracompact. This is the **theorem of Stone**. Then he asked the brigades to stand in a queue.

In this queue each group of brigades must have a first one. (That one can put any crowd, however large, into such a queue is a gift of the axiom of choice.) A house belongs to the brigade that is the first in the queue among all those with this house in their old district. Now they work in rounds. In round $1$ a step has the length $\frac12$, in round $2$ the length $\frac14$, and in each round half the length of the round before. In round $n$ a brigade looks for houses that belong to it, that no earlier round has served, and that have *three steps* of room on all sides inside its old district. Around each such house it takes the ball with a radius of *one* step. All its balls of this round together are one new district.

On Long Street we can watch this. The old districts are $(-n,n)$ again, and the queue is $1,2,3,\dots$. In the first round three steps are $1.5$, and no house has so much room in the district of its own brigade. After that it goes quickly:

| Round | Step | Brigade 1 serves | Brigade 2 serves, on the right side |
|---:|---:|---|---|
| 2 | 1/4 | from $-0.5$ to $0.5$ | from $0.75$ to $1.5$ |
| 3 | 1/8 | from $0.375$ to $0.75$, and the same on the left | from $1.375$ to $1.75$ |
| 4 | 1/16 | around $0.75$, and the same on the left | around $1.75$ |

![Figure 5. The rounds on the right half of Long Street. In each round there is a gap between the districts of different brigades. After round 4 no house is left over.](figs/05-en.svg)

That each new district lies in an old one is part of the rule. No house is forgotten either: it has some room in the old district of its own brigade, and in some round three steps are smaller than this room. Then it gets its ball, if it has not been served before.

And why does no crowd appear? Let $c$ be a house of one brigade and $c'$ a house of a brigade farther back in the queue, both chosen in the same round. All that is nearer to $c$ than three steps lies in the old district of the first brigade. But $c'$ does not lie there, or else it would belong to this first brigade. So $c$ and $c'$ are at least three steps apart. Each ball takes only one step away from this, and at least one step remains between them. So if one makes a room small enough, it meets at most one new district of each round.

![Figure 6. Two houses of different brigades in the same round. They are three steps apart, and the balls take one step each.](figs/06-en.svg)

There are still infinitely many rounds. But each house $x$ is served in some round, so a small ball around $x$ is served too. Later rounds choose only houses outside of it, and their steps get shorter and shorter. From some round on they do not reach the neighbourhood of $x$ any more. So there remain finitely many rounds with at most one district each. All three decrees are kept.

## The road so far

![Figure 7. From a crowd to an order that each city with a ruler has.](figs/07-en.svg)

The king was so pleased with the new districts that he had his decrees set in verse:

::: {.verse}
**The Decrees, to Be Sung**

| No house shall be without a crew,
|     No door shall see them all.
| If districts crowd, then draw them new,
|     Each in an old one, small.
|
| The first in line may have its say,
|     Three steps of room for one.
| The other balls keep well away,
|     And no door's overrun.
:::

Oliver took the decrees out of the window and put them into the box. A city that keeps them, he said, must have a ruler, because a city with a ruler keeps them. Nagata said nothing and opened the matchbox. The two stones that share all their open sets are a compact city, and so they are paracompact. They keep every decree of every king, and as we have seen, there is no ruler for them. The arrow goes in one direction only.

But Alice thought about the porter with his weights. He had to have a numbered list of paintings, or else he could not carry them. Here there were perhaps more districts than any list can hold, and still at each door there were only a few. If a ruler puts the districts in order, what must one add so that districts in order make a ruler?

## The mathematical secret

> **Locally finite:** a family $(A_i)_{i\in I}$ of sets in $X$ is locally finite if each point has a neighbourhood that meets $A_i$ for only finitely many $i$.
>
> **Paracompact:** $X$ is paracompact if each open cover $\mathcal U$ of $X$ has a locally finite open refinement $\mathcal V$. Here $\mathcal V$ is again a cover, and each $V\in\mathcal V$ lies in some $U\in\mathcal U$.
>
> **Partition of unity:** in a paracompact Hausdorff space there are for each open cover $(U_i)_{i\in I}$ continuous functions $\varphi_i\colon X\to[0,1]$ with $\sum_i\varphi_i=1$. The closed sets $\overline{\{\varphi_i\ne0\}}$ are locally finite, and each lies in its $U_i$.
>
> **Theorem of Stone:** each metrizable space is paracompact.
>
> **What else is known:** each compact space is paracompact, and each paracompact Hausdorff space is normal (Dieudonné). Paracompact alone does not give a metric.

The set $\{\varphi_i\ne0\}$ has all the points at which the function $\varphi_i$ is not $0$, and the bar takes its edge with it. A family can have the same set twice, so each set has a name $i$ from a set $I$ of names. In some books a paracompact space has to be Hausdorff as well.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Open cover | Each house lies in a district | Be sure that nobody is forgotten |
| Locally finite | From no house does one see a crowd, if one looks closely | Add and join infinitely many things without danger |
| Refinement | A new district inside an old one | Get order where crossing out does not help |
| Paracompact | A street that keeps the decrees for each cover | Work in infinitely many districts as if they were few |
| Partition of unity | 0.7 of the work for one, 0.3 for the other | Make one rule for the city out of rules for the districts |
| Theorem of Stone | Three steps of room, a ball of one step | Know that each city with a ruler is paracompact |

## Think about it

1. Give each house of Long Street with a whole number $n$ the district from $n-2$ to $n+2$. How many of these districts contain house $0$, and how many contain house $0.5$? Is the family locally finite?
2. In a city each place lives alone in an open set, and there are very many places. Why is this city paracompact?
3. In Rudin's rounds, let the balls have a radius of two steps, while the room stays at three steps. Which part of the argument breaks?

::: {.answers}
**Answers.** 1. House $0$ lies in the districts with $n=-1,0,1$, so in three. House $0.5$ lies in those with $n=-1,0,1,2$, so in four. The family is locally finite, because a room of $0.5$ on both sides of a house is entered by at most five of them. 2. Give each place a district of its own that contains only this place. Each lies in some old district, and the room that contains only the place itself is entered by exactly one. 3. Two houses of different brigades are at least three steps apart, and two balls take away four. So the balls can meet, and there is no gap left between the districts of one round.
:::

## History notes

**From a long proof to one page.** Arthur Stone showed in 1948 that each metric space is paracompact, in a paper of six pages. In 1969 Mary Ellen Rudin published a new proof, and it fills one page. These are the rounds that the brigades went. Rudin came from Leakey in Texas. She had a post as a lecturer until 1971, and then she became a full professor in one step. About her way of working she said that she never minded doing mathematics lying on the sofa in the middle of the living room, with the children climbing all over her. Perhaps this is a good school for the question of how many can be in one place without a crowd.

**The queue is not free.** The proofs of Stone and of Rudin put the districts into a queue, and for this they use the axiom of choice. Is this only comfort? Good, Tree and Watson have shown that it is not. From the usual axioms of set theory without the axiom of choice, even if one adds a weaker form that allows one choice after the other, the theorem of Stone does not follow. In 2020 Samuel Corson went a step further with another weaker axiom. So the gift that stood in brackets at the queue is one that the theorem needs.

*Source: A. H. Stone, "Paracompactness and product spaces", Bulletin of the AMS 54 (1948). M. E. Rudin, "A new proof that metric spaces are paracompact", Proceedings of the AMS 20 (1969). J. J. O'Connor and E. F. Robertson, "Mary Ellen Rudin", MacTutor. S. M. Corson, "The independence of Stone's theorem from the Boolean prime ideal theorem", arXiv:2001.06513 (2020).*
