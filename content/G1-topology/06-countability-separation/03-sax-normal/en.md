---
title: The Blacksmiths and the Astronomers
form: 2
quote: "We have nothing in common with the blacksmiths, and we should like a fence round it."
by: "The astronomers, to the postmaster"
---

The blacksmiths of Topolia begin work at six in the morning, the astronomers go to bed at six in the morning, and that is the whole trouble.

It had gone on for years, in writing. The brick that had come through the window of the post office was only the latest letter, sent without a stamp.

::: {.verse}
**A Correspondence**

| "Dear Smiths, we watch the stars all night
|     And go to bed at six.
| And then your hammers start to fall
|     Like forty tons of bricks."
|
| "Dear Stars, we go to bed at ten
|     And rise as fresh as bread.
| Your telescopes squeak all night long
|     Above the blacksmith's bed."
|
| So each has told the other one
|     To hush, or to begin
| A hedge so long, a hedge so thick
|     That nobody gets in.
:::

Edmund had been told to build the fence, because it was his window. Alice, Oliver and Professor Abel went with him, partly to help and partly to see what he would do with the brick.

In the last tale the council wrote down what such a fence is. Each of the two groups gets an open district. (On a map, a street or a clock, a district is open if everybody in it can take a small step to any side and is still inside.) The first district holds all the smiths, the second holds all the astronomers, and the two districts do not meet. A space is **normal** if it is $T_1$, so that each single point is closed, and if any two closed sets with no common point have such a fence. The question is in which towns one can count on it.

## Why only closed groups may apply

Oliver asked why a group must be closed. Surely two groups with nobody in common can be parted, closed or not?

Look at the clock instead of the map. The night belongs to the astronomers up to six, without the moment six itself. The day belongs to the smiths from six on, and it includes that moment. The two have no moment in common. But a district around the smiths must give the moment six some room on both sides, and just before six there is always some night.

![Figure 1. The night ends before 6, and the day begins at 6. Any open district around the day also holds a piece of the night. A dashed edge is open, a solid edge is closed.](figs/01-en.svg)

The night is not closed, because the moment six is in its closure and not in it. If a group comes that close to a point of its neighbours, no fence can keep them apart. Without closed groups this may happen. If both groups are closed, it cannot: each smith has some open district without astronomers, and each astronomer has one without smiths. Everybody has a hedge of his own. The work is to make one fence out of all these hedges.

## A fence of one width

The smiths live along a straight road that begins at the bridge and runs east for ever. The astronomers live along a canal. At the bridge the canal is $1$ mile north of the road, and it bends towards the road and never reaches it: $x$ miles along, the gap is $\frac1x$ miles. In numbers, the road is $y=0$ and the canal is $y=\frac1x$, both for $x\ge1$. Both are closed, and they have no common point.

Oliver had a ruler in his pocket. Topolia does not use rulers, but this one came from home, and he wanted to put it to good use. He proposed a strip of the same width along the road and along the canal, and he was ready to drive in the first post.

| Miles along the road | 1 | 10 | 100 | 1000 |
|---|---:|---:|---:|---:|
| Gap between road and canal | 1 | 0.1 | 0.01 | 0.001 |
| Room for two strips of width 0.04? | yes | yes | no | no |

If each strip is $0.04$ miles wide, the two need $0.08$ miles, and beyond mile $12.5$ they overlap. A thinner strip only moves the trouble further east. The two sets have distance $0$: there are smiths and astronomers as close together as you like, and yet no smith is an astronomer. "Closed and without a common point" does not mean "some distance apart".

![Figure 2. The road, the canal, and two strips of one width, each 0.04 miles. East of mile 12.5 they overlap. The picture begins at mile 5, and heights are drawn much larger than lengths.](figs/02-en.svg)

"Then don't measure the fence," said Alice. "Measure the house."

She meant this. Take any house $z$ in the land. Let $d(z,F)$ be its distance to the road $F$, and $d(z,G)$ its distance to the canal $G$. If the road is nearer, the house belongs to the smiths' side. If the canal is nearer, it belongs to the astronomers' side. For example, $10$ miles along, a house $0.02$ north of the road has the canal about $0.08$ away, so it goes to the smiths. A house at $0.07$ has the canal about $0.03$ away, so it goes to the astronomers.

$$U=\{z : d(z,F)<d(z,G)\},\qquad V=\{z : d(z,G)<d(z,F)\}$$

No house is in both, because no number is smaller and larger than another. Each smith is in $U$: his distance to the road is $0$, and his distance to the canal is more than $0$, because the canal is closed and so he has some room without any astronomer. And $U$ is open. If a house moves a little, each of the two distances changes by no more than the move, so a house that was nearer to the road stays nearer to it after a small enough move.

![Figure 3. Each house joins the side that is nearer. The border gets closer and closer to both, and it never touches either. The houses exactly on the border belong to nobody.](figs/03-en.svg)

The fence is as wide as the place allows, and nobody has to say how wide that is. So every space whose open sets come from a distance is normal. Edmund wrote it down and asked what he should do in towns without a ruler. He had many of those.

## Bernard's two folds

For this there was a letter from Bernard, the librarian. He looks after towns that are compact: whenever a family of open districts covers the town, finitely many of them already do. If the town is also Hausdorff, so that any two different points have districts that do not meet, he needs no ruler. He folds the problem twice.

First take one astronomer $y$ against all the smiths. For each smith $x$ there are two districts that do not meet, $U_x$ around him and $V_x$ around $y$. Do finitely many of the $U_x$ cover all the smiths? Compact speaks only of the whole town. So add one more district: everybody who is not a smith. It is open, because the smiths are closed. Now the whole town is covered, finitely many districts are enough, and the added one holds no smith and may go again. Join the few $U_x$ that are left. On the other side keep only the part that the matching $V_x$ have in common. It holds $y$, and it meets none of the few.

![Figure 4. The first fold. Three districts cover all the smiths, and the astronomer y keeps the part that is common to his three matching districts.](figs/04-en.svg)

Now every astronomer has a district and a fence of his own against all the smiths. The second fold is the same with the roles exchanged. Finitely many of these districts cover all the astronomers. Join them, and that is the astronomers' side of the fence. Each of the few came with a district around all the smiths. The common part of those is the smiths' side.

Finitely many: the whole trick hangs on that. A common part of three open districts is open. A common part of infinitely many may not be. The intervals $(-\frac1n,\frac1n)$ for $n=1,2,3$ and so on share the single point $0$, and a point on Long Street has no room at all. So compact and Hausdorff together give normal. Neither is enough alone. The suburb of the last tale is compact, and any two of its districts meet. The street of the trombone is Hausdorff, and it is not even regular.

## Two foremen take turns

Many towns are not compact. But some have the more modest property of the lamps: from any open cover one can keep a countable list. Such a town is called Lindelöf. Suppose it is also regular, which gives each smith a district whose closure touches no astronomer, and each astronomer one whose closure touches no smith. With the same added district as before, the smiths then have a list of districts $U_1,U_2,U_3,\ldots$ that covers all of them, and the astronomers have a list $V_1,V_2,V_3,\ldots$ The two lists overlap in many places, and they are too long for Bernard's folds.

So the lists were given to two foremen with garden shears, who take turns. In turn $n$ the smiths' foreman puts a hedge round $U_n$, after he has cut away the closures of $V_1$ to $V_n$. Then the astronomers' foreman puts one round $V_n$, after he has cut away the closures of $U_1$ to $U_n$.

![Figure 5. Two turns on a street. Above, the districts before the cuts, which overlap. Below, what is left of them. Each group is still covered, and nothing overlaps any more.](figs/05-en.svg)

Has anybody lost his place? No: only closures of the other side were cut away, and these never touched him. Can a piece of the one side meet a piece of the other? One of the two got its hedge after the other, and before that, the whole of the other was cut out of it. So nothing meets.

But why take turns at all? The foreman of the smiths wanted to cut away all the $V_n$ on the first morning and go home. He may not. What he cuts away must be closed, or his own district may stop being open, and infinitely many closed sets together need not be closed. The closed pieces $[\frac12,1],\ [\frac13,1],\ [\frac14,1]$ and so on make up all of $(0,1]$. Cut that out of $(-1,1)$, and what is left ends at the house $0$, which has lost all its room on the right.

So every regular Lindelöf space is normal. The slots $[a,b)$ from the clock of the post office are an example. No ruler fits them, but they are Lindelöf, and they are regular because the outside of a slot is a union of slots too: each slot is closed as well as open, a hedge that is its own closure.

## The queue at the counter

When they came back, there was a queue at Edmund's counter, and it was one of the long ones. It is **well-ordered**: whatever group of people you pick out of it, that group has a first person. It has more people than any list can hold (we believe that there are such queues), no ruler fits it, and it is neither compact nor Lindelöf.

What is open in a queue? Number $5$ alone is an open district, because number $4$ stands right in front of him and number $6$ right behind, with nobody in between. But behind all the numbers $1,2,3,\ldots$ stands a person, let us call him $\omega$, who has nobody right in front of him: between him and each number there are endlessly many others. An open district with $\omega$ in it must hold everybody from some number on. So the rule is: with each person, an open district also holds a stretch of the queue that ends at him, and the stretch may be this person alone if somebody stands right in front of him, or if he is the first of all. Behind him no room is needed, because there is always a next person.

There were smiths in this queue, and astronomers too, and each of the two groups was closed. Must Edmund send for the foremen? Alice only asked each of them to look towards the counter. As the astronomers are closed, each smith has a stretch without astronomers that ends at him. He spreads out his coat and claims all of it. Each astronomer does the same with a stretch that has no smiths.

![Figure 6. The queue, with the counter on the left. Each person claims a stretch that ends at him and is free of the other group. The astronomer ω has nobody right in front of him, so his stretch holds endlessly many places.](figs/06-en.svg)

Could a smith and an astronomer claim the same place? Say the smith stands further forward. Then the astronomer's stretch runs from the astronomer, without a gap, to a place that is not behind the smith. So it runs over the smith himself. But it was chosen without smiths. It was the shortest proof of the day: everybody had looked the same way.

## The road so far

Four sorts of towns now have a certain fence, and each for its own reason.

![Figure 7. Four ways up to the top step of the ladder, and the thing that does the work in each.](figs/07-en.svg)

| Town | What makes the fence | Where it would go wrong |
|---|---|---|
| With a ruler | Each house joins the nearer side | If a group is not closed, a neighbour of the other group may be at distance $0$ |
| Compact and Hausdorff | Two folds with finitely many districts | The common part of infinitely many need not be open |
| Regular and Lindelöf | Two foremen take turns | Cut away everything at once, and a district may lose its room |
| A well-ordered queue | Everybody looks towards the counter | In other queues, a stretch in front may not be all the room that one needs |

::: {.verse}
**The Fence**

| Do not tell the fence how wide.
|     Ask each house which side is near.
| Houses that cannot decide
|     Make the border. Keep it clear.
|
| If no ruler can be had,
|     Fold it twice, as Bernard may.
| If the list is long, be glad:
|     Clip by turns, and clip all day.
|
| If they stand in line instead,
|     Let them look ahead, no more.
| "That makes three," our Edmund said.
|     Alice counted. It was four.
:::

The fence along the road and the canal is still being built, since it has no east end. Edmund kept the brick and used it to weigh down the letters. Under it that evening lay one with the right street and the right number, and yet nobody at that house had ever heard of the man. The letter was forty years too early. What does an address look like that also says when?

## The mathematical secret

> A space is **normal** if it is $T_1$ and any two closed sets $F,G$ with $F\cap G=\varnothing$ lie in open sets $U\supseteq F$ and $V\supseteq G$ with $U\cap V=\varnothing$.
>
> **Theorem.** Each of these spaces is normal:
>
> 1. a compact Hausdorff space,
>
> 2. a regular Lindelöf space, so also a regular space with a countable basis,
>
> 3. a metric space, with $U=\{z:d(z,F)<d(z,G)\}$ and $V=\{z:d(z,G)<d(z,F)\}$,
>
> 4. a well-ordered set with its order topology, that is, with the open sets of the queue.
>
> For the lists in 2 one takes
>
> $$U_n'=U_n\setminus(\overline{V_1}\cup\cdots\cup\overline{V_n}),\qquad V_n'=V_n\setminus(\overline{U_1}\cup\cdots\cup\overline{U_n}).$$

How to read the signs: $F\cap G$ is the common part of $F$ and $G$, and $\varnothing$ is the empty set. $A\setminus B$ is what is left of $A$ when $B$ is cut out. $\cup$ joins sets. The bar makes the closure. $d(z,F)$ is the largest number that is not larger than any distance from $z$ to a point of $F$. The formulas in 3 are for two sets that are not empty. If one of them is empty, take the empty set and the whole space as the two districts.

The four sorts are different. The slots have no ruler and are not compact, and the queue at the counter belongs to none of the first three sorts.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Both sets must be closed | Six o'clock in the morning | See how a fence can fail |
| Distance $0$, no common point | The road and the canal | Not trust a fence of one width |
| Metric gives normal | Each house joins the nearer side | Make both districts with one rule |
| Compact and Hausdorff give normal | Bernard folds twice | Go from single points to whole sets |
| Regular and Lindelöf give normal | Two foremen with shears | Replace "finite" by "one after the other" |
| Well-ordered gives normal | Everybody looks towards the counter | Have normal spaces that no ruler fits |

## Think about it

1. On Long Street, let $F$ be the houses $2,3,4,\ldots$ and $G$ the houses $2+\frac12,\ 3+\frac13,\ 4+\frac14$ and so on. Is there a fence of one width? Is there a fence?
2. In Bernard's first fold, why does he not simply join all the districts $U_x$, one for each smith, and keep the common part of all the $V_x$?
3. The foreman of the smiths is hasty, and in turn $n$ he cuts away only the closures of $V_1$ to $V_{n-1}$. The other foreman works as before. Do their pieces meet now?

::: {.answers}
**Answers.** 1. The house $n$ and the house $n+\frac1n$ are only $\frac1n$ apart, so no width is small enough for all of them. But both groups are closed and have no common house, so each house of the street joins the nearer side, and that is a fence. 2. Each single $V_x$ is open, but the common part of infinitely many open districts may have no room around $y$. In a compact town he needs only finitely many of them. 3. No. Take his piece number $n$ and the other foreman's piece number $m$. If $m<n$, he has cut $V_m$ away himself. If $m\ge n$, the other foreman has cut away the closure of $U_n$. Somebody must cut in the case $m=n$, and one of the two is enough.
:::

## History notes

**Topology in a prisoners' camp.** Leopold Vietoris was badly wounded as a soldier in 1914. After that he served as a mountain guide for the Austrian army on the Italian front, and he thought about geometry there. In 1918 he had three months in Vienna and read Hausdorff's book on sets and spaces. In November he was captured, and in the nine months of his captivity he finished his doctoral thesis. It came out in 1921. In his work of the years around it he introduced the regular spaces, he was one of the first to define compact spaces, and he proved that they are normal, as we would say today. He died in 2002, a few weeks before his 111th birthday. What Bernard folds in this tale is the theorem of Vietoris.

*Source: J. J. O'Connor and E. F. Robertson, "Leopold Vietoris", MacTutor History of Mathematics.*
