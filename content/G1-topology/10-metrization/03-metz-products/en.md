---
title: Midnight in the Palace
form: 2
quote: "My table is four yawns long, and on Monday mornings three. I should like to see a metre do that."
by: "The palace cook"
---

Bernard's note had three pages, and the third was only an apology for the second. As librarian he looked after a palace with the rooms $1,2,3,\dots$ and no last one. In each room hung a ruler that fitted this room and no other. In the drawing room they measured in metres, in the corridor in cat lengths, and in the kitchen in yawns, because the cook had never owned anything longer.

This had gone well for years. Then the king asked how much the palace had changed since last night. Bernard went round with the rulers, and in each room he got an answer, and no two answers were made of the same stuff. Now he wished for one ruler for the whole palace, and one number for one night. The messenger, he wrote, was told to wait for it.

The messenger sat down on the step. How can one number say how far apart two nights are, if the nights differ in infinitely many rooms?

## What is one place in a palace?

Oliver wanted to know from which door to which door he should measure. Alice read page one again. Nobody had asked about doors. The king did not ask how far it is from the kitchen to the attic, he asked how far it is from yesterday to today.

So let one thing stand in each room, and at midnight one writes down where it stands: the candlestick in room $1$, the slipper in room $2$, the teapot in room $3$, and so on. This long note is one *state* of the palace. It has one place from each room,

$$x=(x_1,x_2,x_3,\dots).$$

If the rooms are called $X_1,X_2,X_3,\dots$, then all possible states together make a new city. It is called the **product** and written $\prod_nX_n$. One point of the product is a whole midnight.

![Figure 1. Two midnights in the first five rooms. The ring shows the first night, the dot the second.](figs/01-en.svg)

Oliver was for adding. The candlestick had moved by $3$ metres, the slipper by $0.4$ cat lengths, the teapot not at all, the globe in the map room by $0.8$ paces and the broom in the attic by $2.5$ broom lengths. This makes $6.7$. Then he saw the sixth room, and the seventh. If something moves by one step in each room, the bill is $1+1+1+\cdots$, and nobody can pay it. A distance has to be a number.

From the ruler made of paintings he had learned a trick: each room gets half the weight of the room before. Alone this does not help. If the thing in room $n$ is moved by $4^n$ steps, room $1$ still adds $\frac12\cdot4=2$, room $2$ adds $\frac14\cdot16=4$, room $3$ adds $\frac18\cdot64=8$, and the bill grows faster than ever.

## The ruler that is one step long

For such customers Nagata kept a short ruler. Up to $1$ it says what every ruler says. Whatever is farther, it calls $1$. In signs, one takes $\min(d,1)$, the smaller of the two numbers $d$ and $1$. It turns $0.4$ into $0.4$ and $3$ into $1$, and $400$ also into $1$.

One should think that such a ruler damages a room. After all, it cannot tell $3$ metres from $400$. But open sets do not ask for large distances. A set is open if around each of its places a ball stays inside, and any small ball will do. Balls with a radius of at most $1$ are exactly the same for the long ruler and for the short one. So the short ruler has the same open sets as the long one, and it still fits its room.

It also keeps the promise about detours. If one part of the detour has been cut to $1$, then the detour already counts $1$ or more, and no distance is greater. If no part has been cut, the old promise is enough.

![Figure 2. The short ruler. Up to 1 it agrees with the long one, and after that it always says 1.](figs/02-en.svg)

Now the two tricks go together. First each room gets a short ruler, then it gets its weight $\frac12,\frac14,\frac18,\dots$:

$$D(x,y)=\tfrac12\min(d_1(x_1,y_1),1)+\tfrac14\min(d_2(x_2,y_2),1)+\tfrac18\min(d_3(x_3,y_3),1)+\cdots$$

Here $d_n$ is the ruler of room $n$, and the bill for the two nights looks like this:

| Room | Thing | Moved by | Cut at 1 | Weight | Part of the bill |
|---|---|---:|---:|---:|---:|
| 1, drawing room | candlestick | 3 | 1 | 1/2 | 0.5 |
| 2, corridor | slipper | 0.4 | 0.4 | 1/4 | 0.1 |
| 3, kitchen | teapot | 0 | 0 | 1/8 | 0 |
| 4, map room | globe | 0.8 | 0.8 | 1/16 | 0.05 |
| 5, attic | broom | 2.5 | 1 | 1/32 | 0.03125 |

These five rooms make $0.68125$. All rooms after the fifth can add no more than $\frac1{64}+\frac1{128}+\cdots=\frac1{32}$. So from one midnight to the next the palace changed by at least $0.681$ and at most $0.713$. No night, however wild, can cost more than $1$.

![Figure 3. The bill. The pale bar is the most that a room can count, the dark part is what it counted.](figs/03-en.svg)

## The hand that nobody missed

On page two Bernard wrote about the clock in the hall, and it was this page for which he later apologised. The clock had infinitely many dials with one hand on each, and for the time each hand counted half as much as the one before. Its hand number $40$ had been standing still for forty years. Professor Abel had found this out on the only afternoon on which somebody counted. No train had been missed, and no soup had been cold.

::: {.verse}
**The Fortieth Hand**

| The fortieth hand of the palace clock
|     Stood still for forty years.
| It never went tick, it never went tock,
|     And the news reached nobody's ears.
|
| "The first hand is worth," said the watchman, "a half,
|     The next one a quarter in weight.
| The fortieth weighs like the sound of a laugh,
|     And no one has ever been late."
:::

![Figure 4. The clock in the hall. Each hand has half the weight of the one before. Hand number 40 may point where it likes.](figs/04-en.svg)

Hand number $40$ has the weight $\frac1{2^{40}}$, and this is less than $0.000\,000\,000\,001$. Whoever changes this one hand does not move the clock by more than that. If two states agree in the first $N$ rooms, their distance is at most $\frac1{2^N}$, whatever happens in all the others.

In daily life "near" would mean that nothing at all has changed much. In a palace it means less: the first few rooms have hardly changed. In the farthest attic somebody may have turned everything upside down.

Is this only a fault of Nagata's ruler? No, the palace itself means the same by "near". It had its open sets before any ruler came. One makes demands in *finitely many* rooms, for example "the slipper moves by less than $0.1$, and the globe by less than $1$". All states that meet these demands make an open set, and what happens in the other rooms does not matter. All other open sets are put together from such sets. So whoever stands in an open set can name demands in finitely many rooms, and all states that meet them are in the open set too. There are two tests again, and the ruler passes both.

*First test: make demands in some rooms. Is there a ball in which all states meet them?* Let us demand that the slipper in room $2$ moves by less than $0.1$. This room has the weight $\frac14$, so take the ball with radius $\frac14\cdot0.1=0.025$. If the slipper moves by $0.1$ or more, this room alone costs $0.025$, and the state is not in the ball. If there are demands in five rooms, one takes the smallest of the five radii. With infinitely many demands there might be no smallest one, but the palace does not make infinitely many.

*Second test: take a ball. Are demands in some rooms enough to stay in it?* Take the radius $\frac14$. The rooms from the fourth on together weigh $\frac18$. So one demands less than $\frac18$ in each of the first three rooms, and lets the others do what they like. Then the bill stays below $\frac18+\frac18=\frac14$. (Around another state of the ball one uses the part of the radius that is left, as with the paintings.)

So the ruler fits. If each of the rooms $1,2,3,\dots$ has a ruler, the palace has one too.

## A lamp walks down the corridor

Oliver thought that the weights were a trick of bookkeeping. If one wants to avoid an infinite bill, he said, one can also forget the weights and take the largest of all cut distances. (If there is no largest one, as with $\frac12,\frac23,\frac34$ and so on, he takes the number to which they climb.) This is never more than $1$ either. Alice asked for a palace in which she could try it, the smallest one that is still infinite: in each room there is one lamp, and it is on or off.

One night all lamps are off. On the nights after that, exactly one lamp burns, on night $1$ the lamp in room $1$, on night $2$ the lamp in room $2$, and so on. The light walks down the corridor. How far is it from the dark palace?

| Night | Lamp that burns | With weights | Largest difference |
|---:|---:|---:|---:|
| 1 | 1 | 1/2 | 1 |
| 2 | 2 | 1/4 | 1 |
| 3 | 3 | 1/8 | 1 |
| 4 | 4 | 1/16 | 1 |
| $n$ | $n$ | $1/2^n$ | 1 |

![Figure 5. The light walks away. For the ruler with weights the palace gets darker and darker, for the other one it stays at 1.](figs/05-en.svg)

The palace is on the side of the weights. Whatever rooms somebody names, as long as he names finitely many, one night the light has passed them all, and from then on they are dark for ever. So the nights come nearer and nearer to the dark palace. Oliver's ruler does not notice. For it each other state is at the distance $1$ from the dark one, so the ball with radius $1$ around the dark palace has nobody else in it, and this one state would be an open set. In the palace it is not one. Each open set around the dark palace contains all states that are dark in some finitely many rooms, and so it contains nights with a burning lamp. The ruler without weights belongs to a city with another list.

## One room for each point

Now Oliver had what he wanted for the box. He wrote *Cut at 1, then halve* on a card and put it in. A palace of any size, he said, could come.

Alice pointed at the shop window, where his school ruler lay. Along its edge there are points, all the points from $0$ to $1$, and not only those with a mark. She wished for a palace with one room for each of these points, and in each room one lamp.

Oliver looked for weights. Room $\frac12$ could have the weight $\frac12$. But a kilogram, as we saw with the paintings, can be shared by a numbered list of things and by no more, and the points of an edge do not fit on any numbered list, no more than the houses of Arrow Street. Some rooms would have the weight $0$, and in these the lamps could burn without being seen. So the recipe fails. But perhaps there is a completely different ruler, one that nobody has thought of?

Suppose there is one, and that it fits. Then take the balls around the dark palace with the radii $1,\frac12,\frac13$ and so on, and put one clerk at each of them. Each ball is an open set around the dark palace. So there are finitely many rooms with this property: every state that is dark in all of them lies in the ball. Clerk number $k$ has these rooms for his ball on a slip of paper. If they are dark, he lets the state in, and whatever the ruler looks like, he does not ask about any other room.

Now copy all the slips one after the other, first that of clerk $1$, then that of clerk $2$. This gives a numbered list of rooms. The points of the edge are too many for it, so there is a room that stands on no slip. In this room Alice lit the lamp.

![Figure 6. Each clerk has a slip with finitely many points of the edge. The orange lamp burns in a room that no clerk has on his slip.](figs/06-en.svg)

Clerk $1$ had no objection. Clerk $2$ had none, and no clerk after him either. So this state lies in each of the balls. Its distance from the dark palace is less than $1$, less than $\frac12$, less than each $\frac1k$, and so it is $0$. But one lamp burns, and two different states must not have the distance $0$. There is no ruler for this palace, neither with weights nor without. The card came out of the box again.

In another way this palace is in good order: it is **compact**. This says that whenever a family of open sets leaves no point out, one can keep finitely many of these sets that still leave no point out. By Tychonoff's theorem a palace with compact rooms is compact, whatever the number of rooms. So to be compact and to have a ruler are two properties:

| Palace | Compact? | Has it a ruler? |
|---|---|---|
| 10 rooms with one lamp each, 1024 states | yes | yes |
| Rooms $1,2,3,\dots$ with one lamp each | yes | yes |
| Rooms $1,2,3,\dots$, each a line without ends | no | yes |
| One room for each point of an edge, one lamp each | yes | no |

Rooms in which nothing can move do no harm, because they add $0$ to each bill. One may have as many of them as one likes. Only the rooms in which at least two states are possible must fit on a numbered list.

## The road so far

![Figure 7. From many rulers to one, and to the palace that has none.](figs/07-en.svg)

The messenger got a parcel with a short ruler and a list of weights, and under it Nagata wrote the rules of the house:

::: {.verse}
**Rules for a Palace**

| Cut every ruler down to one,
|     Then halve from door to door.
| The bill for all the rooms is done
|     At one and never more.
|
| The first few rooms decide the case,
|     The far ones hardly weigh.
| But where no list can hold each place,
|     One lamp burns on all day.
:::

The king got his number and was content with it. But the farthest rooms were now so light that nobody went to look at them any more. In one of them, that same evening, a waste-paper basket began to smoke, and the palace called for help. It called rather loudly, and all the fire brigades of the kingdom heard it, infinitely many. How can so many helpers come so that there are only a few of them at each door?

## The mathematical secret

> **Countable products:** let $(X_n,d_n)$ be metric spaces for $n=1,2,3,\dots$. On $X=\prod_nX_n$ the rule $D(x,y)=\sum_{n=1}^\infty2^{-n}\min(d_n(x_n,y_n),1)$ is a metric, and it gives the product topology. So a countable product of metrizable spaces is metrizable.
>
> **The cut:** $\min(d,1)$ is a metric with the same open sets as $d$.
>
> **The far rooms:** if $x_n=y_n$ for each $n\le N$, then $D(x,y)\le2^{-N}$.
>
> **Too many rooms:** if $I$ is uncountable and each $X_i$ is a Hausdorff space with at least two points, then $\prod_{i\in I}X_i$ is not first countable at any point, so it is not metrizable. For example, $\{0,1\}^{[0,1]}$ is compact and Hausdorff, and not metrizable.

"Countable" says that the factors can be numbered, and "uncountable" that no list $1,2,3,\dots$ has them all. The letter $i$ is the name of a room and $I$ the set of all these names. The sign $\{0,1\}^{[0,1]}$ stands for Alice's palace: for each point of $[0,1]$ one lamp with the two states $0$ and $1$. A neighbourhood of a point is a set that contains an open set around the point. "First countable" says that each point has a numbered list of neighbourhoods so that each open set around the point contains one of them.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A point of a product | One midnight: one place in each room | See infinitely many things as one point |
| $\min(d,1)$ | A ruler that is one step long | Stop large distances and keep the open sets |
| $D=\sum2^{-n}\min(d_n,1)$ | A bill for all the rooms, never above 1 | Make one ruler out of a numbered list of rulers |
| The product topology | A demand in finitely many rooms | Test whether the ruler fits |
| The far rooms are light | Hand number 40 of the clock | Decide from the first rooms what is near |
| An uncountable product | A lamp in a room that is on no slip | Show that no ruler at all fits |

## Think about it

1. In the palace with one lamp in each of the rooms $1,2,3,\dots$, how far is the state in which only lamps $2$ and $3$ burn from the dark one? And how far is the state in which all lamps burn?
2. Bernard gives the kitchen, room $3$, the weight $\frac12$ and the drawing room $\frac18$, because he likes tea. Does the new ruler still fit the palace?
3. Two nights have a distance less than $\frac1{32}$ for the ruler $D$. What can you say about the candlestick in room $1$?

::: {.answers}
**Answers.** 1. $\frac14+\frac18=\frac38$ for the first state, and $\frac12+\frac14+\frac18+\cdots=1$ for the second. 2. Yes. The distances change, but each room still has a weight greater than $0$, and the far rooms together still get as light as one likes. The two tests ask for no more. 3. It moved by less than $\frac1{16}$ of a metre. Room $1$ alone costs half of its cut distance, and this half is less than $\frac1{32}$.
:::

## History notes

**An idea that a teacher did not trust.** By 1926 Andrei Tikhonov, whose name is also written Tychonoff, had found the topology of a product. He was a student in Moscow then. An open set makes demands in finitely many rooms and leaves all the others free. Pavel Aleksandrov remembered later that he had met this definition with mistrust. How could neighbourhoods so enormous, which differ from the whole space in only finitely many coordinates, say anything essential about the product? It was the right choice. With it Tikhonov could show that a product of any set of compact spaces is compact. The lamp that walks down the corridor shows the same thing in small. The far light goes out because the far rooms are free.

*Source: J. J. O'Connor and E. F. Robertson, "Andrei Nikolaevich Tikhonov", MacTutor.*
