---
title: The Address That Never Ended
form: 2
quote: "One pair of slippers, please, to the following address, which is continued on the next sheet."
by: "The old lady in the palace, sheet 412 of her order"
---

The old lady had been writing her address since Monday, and on Thursday she had still not come to the stamp. She only wanted to order a pair of slippers.

She lived in the palace in the snow valley, in the north of Topolia. One corridor runs through this palace, with a row of oak doors: 1, 2, 3, and so on. It has no last door. And the people there do not live as people live elsewhere, one in this room and one in that. Each resident has a place in every room, and is at home in all of them at once.

| Door | What is behind it | The old lady's place |
|---:|---|---|
| 1 | a string from 0 to 1, with both ends | $\frac12$, in the middle |
| 2 | the edge of a round table | three o'clock |
| 3 | a chair and a bed, and nothing between them | the bed |
| 4 | the skin of a great ball | the very top |
| 5 | one more string from 0 to 1 | the end 0 |

So her address is $x=(\frac12,\text{three o'clock},\text{bed},\text{top},0,\dots)$, and the three dots at the end were what kept her busy. If one entry is changed, it is the address of somebody else.

![Figure 1. One resident has one place behind each door. All these places together are her address.](figs/01-en.svg)

All possible addresses together are called the **product** of the rooms. If $X_i$ is the room behind door $i$, the product is written $\prod_i X_i$. An address takes one place $x_i$ out of each room $X_i$. (The doors need no numbers. There are palaces with a door for each point of a line, and no corridor is long enough for them. All that follows is true there as well.)

In the hall stood Bernard, the old librarian of Topolia, with his leather suitcase. With him had come Oliver, who likes a rule to be exact, and Alice, who likes to find out where it breaks. The residents wished to spend the rest of the winter by the sea. They saw no reason to leave their palace behind, and so they had sent for him.

Bernard's suitcase holds only worlds that are **compact**. Whenever such a world is covered with open rugs, however many there are, a finite number of these rugs already covers it. Not every room passes this test. Take a string that has lost its end $0$. One rug covers all of it above $\frac12$, the next all of it above $\frac13$, the next all of it above $\frac14$, and so on for ever. Together they cover the string, but any finite number of them leaves a bare piece beside the lost end.

In the palace Bernard had tested every room, and each one was compact, so each would go into the suitcase by itself. But what had to go in was the set of all addresses. Does that go in too?

## A postman with cold fingers

Before anybody lays out a rug, one has to know what an open set of the palace is. For this the palace has a law, and it goes back to the postman.

In a single room there is no difficulty. A set is open if around each of its places everything that is near enough belongs to it too, for example the part of the string between $0.4$ and $0.6$ without the two edges. The part below $\frac12$ is open as well, although it contains the end $0$, because on the other side of the end there is no string. The bed behind door 3 is an open set by itself, because there is nothing next to it.

But who lives near the old lady? The postman can read three lines of an address, or thirty, and for a good tip he reads a thousand. Then his fingers get cold and he puts his gloves on again. So a district of the palace looks like this: *at door 1 between $0.4$ and $0.6$, at door 3 on the bed, at door 7 in the upper half of the ball there, and at all other doors anywhere.*

![Figure 2. A district names an open set behind finitely many doors. Dashed edges do not belong to the set. Behind the other doors everything is allowed.](figs/02-en.svg)

This is the exact rule. A district names an open set $U_i\subseteq X_i$ behind finitely many doors $i$, and behind all others it takes the whole room. An open set of the palace is a district, or any number of districts put together. This law is called the **product topology**.

Oliver said that this was no district, it was half the palace. In a way he was right. A gentleman who agrees with the old lady at doors 1, 3 and 7, and at no other door in the world, is counted as her neighbour. Oliver took a pencil and drew a second plan. It had the same doors and the same residents, but on this plan a district may name an open set behind every door at once. This is the **box topology**. It seemed to him much more exact, and he could not see what anybody might have against it.

::: {.verse}
**The Postman**

| The postman read line one, line two,
|     He read line three, line four.
| The address ran along the hall
|     And on from door to door.
|
| He read line five, he blew his nose,
|     He read as far as seven.
| "At all the rest, live where you like.
|     My tea is at eleven."
:::

## Five rugs, or no end of rugs

To compare the two plans, Bernard chose the smallest rooms that he knew. Behind each door there is nothing but a lamp, and it is dark or burning, $0$ or $1$. A resident is now a row of zeros and ones without an end, such as $0110010\dots$ Each room has only two places, so each room is compact.

Now the rugs. On rug 1 stand all residents whose first burning lamp is behind door 1. On rug 2 stand those whose first burning lamp is behind door 2, and so on, one rug for each door. To find out whether you belong on rug 5, one reads five lines of your address. So all these rugs are open on both plans.

Only one resident is left with bare feet. It is the one in whose rooms no lamp ever burns, $0000\dots$ Let us call him the sleeper. He needs a rug of his own, and here the two plans go different ways.

On the postman's plan, a rug for the sleeper has to contain a whole district round him, for example: *doors 1 to 4 are dark, and at all other doors anything.* But then he is not alone on it. Everybody whose first lamp comes after door 4 stands there too. So rug 5 can go back to the cupboard, and rug 6, and rug 7, and all the others.

| Rug | Who stands on it | An example |
|---|---|---|
| 1 | a lamp behind door 1 | $1011\dots$ |
| 2 | dark, then a lamp | $0110\dots$ |
| 3 | dark, dark, then a lamp | $0010\dots$ |
| 4 | three times dark, then a lamp | $0001\dots$ |
| the sleeper's | doors 1 to 4 are dark | $0000\,1\dots$ and $0000\,0\dots$ |

Five rugs are left, and they cover everybody. If the postman had read a thousand lines before he put on his gloves, it would be $1001$ rugs. That is a great heap of rugs, but it is finite, because he does stop reading.

![Figure 3. The postman's plan. The sleeper's rug takes in everybody whose first four lamps are dark, so the rugs from 5 on are not needed.](figs/03-en.svg)

On Oliver's plan, one may say: *door 1 is dark, and door 2, and door 3, and every other door.* That is one district, and nobody stands in it but the sleeper. Now try to do without rug 100. Everybody whose first lamp is behind door 100 is then on the cold floor, since no other rug has them. It is the same with each rug. Not one can go, and so infinitely many are needed.

![Figure 4. Oliver's plan. The sleeper has a rug to himself, and each of the other rugs is needed for ever.](figs/04-en.svg)

So the second palace does not go into the suitcase, although each room does. With the first palace we have tried one cover only, and compact means that *every* cover has to pass the test. It does. This is **Tychonoff's theorem**: a product of compact rooms, with the product topology, is compact, whether it has two doors or infinitely many. Why no cover at all can break it is a story of its own, and it comes next.

## What a more exact law breaks

It is strange that the coarser law should be the better one. But every additional open set is one more rug that somebody can spread, and so one more way to need infinitely many. The product topology has just enough open sets to look into each room, and no more.

There is a second reason for it. Imagine somebody who takes a walk in a palace with a string behind each door. At the time $t$ this person is at the mark $t$ behind all doors at once: $(t,t,t,\dots)$. In each room this is a quiet walk from $0$ to $1$, with no jump. On the postman's plan the whole walk has no jump either, because each district asks about finitely many rooms, and in each of them there is no jump.

On Oliver's plan, take the district *at door $n$ below $\frac1n$, for each $n$.* At the time $0$ the walker is in it. At the time $0.3$ the walker is not, because $0.3$ is not below $\frac14$, and door 4 says no. At the time $0.01$ it is door 100 that says no. However short the time $t$ is, there are doors $n$ so far along the corridor that $\frac1n$ is not above $t$, and they say no. So nobody can name even a moment after the start in which the walker is still in the neighbourhood of the start. This is a tear, though nothing tears in any room.

![Figure 5. At the time 0.3 the walker is at 0.3 behind each door. The district allows less and less, and from door 4 on the walker is outside.](figs/05-en.svg)

| | The postman's plan | Oliver's plan |
|---|---|---|
| Name | product topology | box topology |
| A district names an open set behind | finitely many doors | as many doors as it likes |
| A walk without a jump in each room | has no jump in the palace | can tear |
| Compact rooms | make a compact palace | can make a palace that is not compact |
| If the palace has only finitely many doors | the two plans are the same | the two plans are the same |

One trap is left, and Alice walked into it. She took a palace with a string behind each door, and wanted the residents who keep off both ends in every room. Is this an open set? In each single room it is one. But ask the postman. He reads the address up to some line, and behind the next door his district allows any place, also the end $0$. So no district fits into Alice's set, and on his plan it is not open. On Oliver's plan it is.

## Why nobody can pack it door by door

Oliver proposed to pack the palace little by little. Two compact rooms make a compact product, as Chapter 5 has shown with tubes. A tube is the set of all addresses whose entry at door 1 is near one chosen place. Finitely many rugs cover such a tube, and finitely many tubes are enough for the whole first room. So put rooms 1 and 2 together and count them as one. Put room 3 to it, then room 4, and go on.

This is quite right, and it gives the theorem for a thousand doors and for a million. But at no step has one packed infinitely many. And if one begins at the other end and says that the palace is room 1 together with the rest, then the rest is a corridor that begins at door 2 and has no last door. It is as long as before, and it asks the same question as before.

![Figure 6. Take one door away, and what is left has the same length as the whole. Step by step one never gets to the end.](figs/06-en.svg)

In one case only the packing is no work. If there is no place at all behind a single door, then nobody can fill in that line, nobody has a complete address, and the whole palace is empty.

## The road so far

![Figure 7. From one long address to the theorem.](figs/07-en.svg)

The word on which it all hangs is "finitely", and it stands in the postman's law. A district asks about finitely many doors, and so a rug that covers one resident covers a great crowd with him. Why this makes a compact palace out of any compact rooms is for the next tale to show.

::: {.verse}
**Two Plans**

| A palace with rooms that go on without end
|     Can go into Bernard's old case,
| If you ask, when you look for the home of a friend,
|     At a few of the doors of the place.
|
| But if you may ask about each single door,
|     Then each has a rug of his own.
| Take one rug away, and there stands on the floor
|     A resident, cold and alone.
:::

That evening the speaking tube in the hall began to rattle, and a voice wished them a good evening. Somebody was at home who stood in no list. How do you find a resident whose address nobody has ever read to the end?

## The mathematical secret

> **Product.** For spaces $X_i$ with $i$ in an index set $I$ of any size, $\prod_{i\in I}X_i$ is the set of all families $x=(x_i)_{i\in I}$ with $x_i\in X_i$.
>
> **Product topology.** The basic open sets are the sets $\prod_i U_i$ in which each $U_i$ is open in $X_i$ and $U_i=X_i$ for all but finitely many $i$. In the **box topology** the last condition is left out. For a finite $I$ the two topologies are the same.
>
> **Tychonoff's theorem.** If each $X_i$ is compact, then $\prod_{i\in I}X_i$ with the product topology is compact.
>
> **The box topology fails.** The product of infinitely many copies of $\{0,1\}$ with the box topology is infinite and discrete, so it is not compact.

The sign $\prod$ is a large Greek P, for "product", and $i\in I$ says that $i$ runs through the index set $I$, the set of all doors. A family is an address: one entry for each door. "All but finitely many" means that there may be exceptions, but only so many that one could count them to the end. A space is discrete if each single point is an open set. That a finite product of compact spaces is compact is proved with the tubes of the story. For infinitely many factors one needs a new proof.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Product | An old lady with a place in every room | Put many worlds together into one |
| Product topology | A postman who stops reading | Say who is a neighbour, with finitely many questions |
| Tychonoff's theorem | Five rugs, and a cupboard full of spare ones | Compactness for products of any size |
| Box topology | A rug for the sleeper and nobody else | It warns us: more open sets can spoil a space |
| Finite products | A corridor that stays as long as it was | It shows why step by step is not enough |

## Think about it

1. The postman reads only door 4 of the sleeper's address, and finds it dark. The sleeper's rug is then *door 4 is dark, all else anything.* Which of the other rugs are still needed?
2. Behind one door of a palace hangs a string without its two ends, which is not compact. Behind all other doors there are lamps. Can the palace be compact?
3. Is the set of the residents who have a burning lamp behind at least one door open on the postman's plan? Is it closed, that is, do all the others together form an open set?

::: {.answers}
**Answers.** 1. Everybody with a lamp behind door 4 needs another rug. Their first lamp is behind door 1, 2, 3 or 4, so rugs 1 to 4 are needed and the rest is not. That makes five again.

2. No. Take a cover of the bad room without a finite part that is enough, and make of each patch the rug *at the bad door in this patch, elsewhere anything.* Finitely many of these rugs leave a place in the bad room bare, and so they leave some residents bare.

3. It is open: it is rug 1, rug 2, rug 3 and so on, all put together. It is not closed, because the one who is left over is the sleeper, and no district round him is free of lamps.
:::

## History notes

**A definition that a great man did not trust.** Andrey Tychonoff was a student in Moscow when he found this topology for products, and by 1926 he had it. Pavel Aleksandrov, a great topologist himself, told later with what mistrust he had received it. He asked how a topology could be of any use if its neighbourhoods are so enormous that only a finite number of coordinates tells them apart from the whole space. It is the objection that Oliver makes here. But Tychonoff had chosen well, and he could go on and prove that every product of compact spaces is compact. He had these results before he took his degree in 1927, and his paper on them was printed in the *Mathematische Annalen* in 1930.

*Source: MacTutor History of Mathematics, "Andrey Nikolayevich Tikhonov". Encyclopedia of Mathematics, "Tikhonov theorem".*
