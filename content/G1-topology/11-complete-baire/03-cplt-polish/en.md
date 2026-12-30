---
title: The Ticket without an End
form: 2
quote: "Visitors may go up as far as they like. The closing time is posted on the top floor."
by: "Notice at the foot of the library stairs"
---

The librarian had gone up the stairs in the morning to fetch a book, and since the stairs had no end, nobody expected her back before tea. Visitors had to help themselves.

The library was the only part of the castle that somebody had finished. It had one shelf for each resident, and the residents were all the irrational numbers between $0$ and $1$. Baire, Alice and Oliver had come with a simple wish. They wanted to find one resident. But nobody can write a list of all of them, and no door is wide enough for a plate with infinitely many digits.

## Two things that a good library needs

On the desk lay the rules of the house, and there were two of them.

First, a library needs a **catalogue**: a list of places of the land, such that near each place, as near as you like, there is one from the list. The catalogue need not name every place. For the real line one can take the fractions, and they fit on a list. For the irrational numbers one takes irrational ones, for example $\sqrt{\frac12}$ multiplied by each fraction except $0$, because such a product is never a fraction itself. A land with such a catalogue is called **separable**.

Second, whoever follows the signs must arrive. There must be a complete ruler that agrees with the open sets of the land. The last tale gave the irrational numbers such a ruler, the bill of the porters.

A land that keeps both rules is called a **Polish space**. The name comes from Poland, and the reason for it stands at the end of this tale.

| Land | Catalogue | Complete ruler | Polish? |
|---|---|---|---|
| all real numbers | the fractions | the ordinary one | yes |
| the irrational numbers | $\sqrt{\frac12}$ times each fraction except $0$ | the bill | yes |
| the fractions | they are a list themselves | nobody has found one | the next tale decides |
| all real numbers, but a law says that any two are $1$ kilometre apart | none | this one | no |

The last line shows why the first rule is there. In that land nobody has a near neighbour, so each house would have to be in the catalogue itself, and there are too many of them.

## The tree of tickets

Behind the desk the stairs began. On each floor there were doors with the numbers $1,2,3$ and so on, without a last one. Behind each door there were stairs to the next floor, and there again doors $1,2,3$ and so on. A visitor pulled a ticket from a roll. On it stood a number for each floor, and the ticket did not stop either: $3,1,4,1,5,\ldots$ means door $3$, then door $1$, then door $4$, and so on for ever. Such a ticket is a point of this land. We call the land the tree of tickets, and in books it has the sign $\mathcal N$.

![Figure 1. Two tickets in the tree. They go through doors 3 and 1 together and part on the third floor, so their distance is 1/4.](figs/01-en.svg)

When are two tickets near to each other? When their owners can walk together for a long time. If they go through the same doors on the first $n$ floors, and part on the next one, their distance is $\frac1{2^n}$.

| One ticket | The other ticket | Floors together | Distance |
|---|---|---:|---:|
| 1, 1, 1, 1, ... | 2, 1, 1, 1, ... | 0 | 1 |
| 1, 1, 1, 1, ... | 900, 1, 1, 1, ... | 0 | 1 |
| 3, 1, 4, 1, ... | 3, 1, 5, 1, ... | 2 | 1/4 |
| nine times 2, then 1, ... | nine times 2, then 7, ... | 9 | 1/512 |

The second line needs some getting used to. Door $900$ is a long way down the corridor, but in this land it is no farther from door $1$ than door $2$ is. Only the first floor on which two people part counts.

All the tickets with the same beginning make a **room**, for example the room of all tickets that begin with $3,1$. A room is open, since whoever is within $\frac14$ of one of its tickets has the same beginning. It is also closed, because everybody outside has another beginning and keeps it. So a room has no edge at all, and we would not know whether to draw it dashed or solid.

::: {.verse}
**Forty Floors**

| A stranger climbed along with me
|     For forty floors, and then
| He took door six, and I took five.
|     We did not meet again.
|
| The longer two can climb like that,
|     The nearer they will be.
| Who takes another door at first
|     Is farthest off from me.
:::

Does the tree keep the rules of the library? A catalogue is the list of all tickets that have only the number $1$ from some floor on. There are only as many of them as there are finite lists of numbers, and these fit on one list. If you want to be near to some ticket, copy its first forty numbers and go on with $1$.

And everybody arrives. Take a Cauchy walk of tickets, such as

$$2,1,1,1,\ldots\qquad 2,2,1,1,\ldots\qquad 2,2,2,1,\ldots$$

From some stop on, all tickets are nearer to each other than $1$, so they agree on the first floor. From a later stop on they agree on the second floor too. Write down the number on which they agree at each floor. This is a ticket, here $2,2,2,2,\ldots$, and the walk arrives at it.

So the tree is a Polish space. But it does not fit into the suitcase of Chapter 5, it is not compact. In a compact land, finitely many sets out of any open cover are enough. Here the rooms behind the doors $1,2,3,\ldots$ of the first floor cover the tree, and if one leaves out a single one, some tickets are not covered. Each smaller room has the same trouble one floor higher. So no ticket has a compact region around it, and the tree is not locally compact either. It is different in a house with only two doors on each floor. That one is compact, and we know it as the Cantor set, which is left when one takes the middle third out of an interval, then out of the two pieces, and so on. Complete and compact are two different properties.

![Figure 2. On the left, floors with two doors: this tree is compact. On the right, floors with endless corridors: this one is complete and not compact.](figs/02-en.svg)

## Which ticket does a number get?

The tree would be only a pretty staircase if the residents did not live in it. A machine on the desk finds the ticket of a number $x$ between $0$ and $1$. It takes a strip of paper with the sides $1$ and $x$, and cuts off squares.

![Figure 3. The machine cuts off the largest squares. On the left a strip for 3/8: 2 squares, 1 square, 2 squares, and nothing is left. On the right a strip for √2 − 1: always 2 squares, and a strip of the same shape is left. The numbers in the squares count the squares of one size.](figs/03-en.svg)

First it cuts the largest squares that fit, and writes down how many there are. A smaller strip is left. From this one it cuts the largest squares again, writes down their number, and so on. In numbers: turn $x$ over, take the whole part of $\frac1x$, and go on with the rest.

The first who put his number into the machine was Baire. The machine takes only numbers between $0$ and $1$, and his house should be at $\sqrt2$. So he left out the whole kilometre and put in $x=\sqrt2-1\approx0.4142$. Then $\frac1x=\sqrt2+1=2+x$. So there are $2$ squares, and the rest is $x$ again. The machine says $2$, and $2$, and $2$, and it will never say anything else. For eleven years he had carried the number $1.41421\ldots$ with him, and nobody has ever found an order in these digits. Now he had an address without an end that one can say in one breath.

| Number | Place | Ticket |
|---|---:|---|
| $\sqrt2-1$ | 0.4142 | 2, 2, 2, 2, ... |
| $\sqrt{\frac12}$ | 0.7071 | 1, 2, 2, 2, ... |
| $\frac{\sqrt5-1}2$ | 0.6180 | 1, 1, 1, 1, ... |
| $\pi-3$ | 0.1416 | 7, 15, 1, 292, ... |
| $\frac38$ | 0.375 | 2, 1, 2, and stop |

Oliver took the ticket of $\frac38$, because it was the shortest, and ran up the stairs before anybody could read it to the end. He went in at door $2$, at door $1$ and at door $2$. After that there were no more stairs.

![Figure 4. The stairs for the fraction 3/8 have three floors and then stop.](figs/04-en.svg)

The machine had no paper left. $\frac38$ needs a strip of $8$ by $3$, and then there are strips of $3$ by $2$, of $2$ by $1$, and nothing. The sides are whole numbers and become smaller each time, so for a fraction this has to stop. And if a ticket stops, one can calculate back from its last number. For $2,1,2$ this gives $\frac12$, then $1/(1+\frac12)=\frac23$, then $1/(2+\frac23)=\frac38$, and the result is always a fraction. So the irrational numbers are exactly the numbers whose tickets have no end. On a cushion under the third floor sat Oliver, who had found this out by experiment.

::: {.verse}
**Three Eighths**

| He took the ticket of three eighths:
|     Door two, door one, door two.
| The stairs were over after that,
|     And Oliver fell through.
|
| A board hung there: "Take care! Each time
|     A fraction climbs a floor,
| The number underneath grows less,
|     And soon there is no more."
:::

Do near numbers get near tickets? All numbers between $\frac12$ and $1$ begin with $1$, all between $\frac13$ and $\frac12$ begin with $2$, and so on. Each of these intervals is divided in the same way for the second floor, and then again. So all numbers whose tickets have the same beginning, such as $2,1$, are the irrational numbers of one interval, and its two ends are fractions. This interval belongs to a room of the tree.

No door gets more than half of the interval that is divided on its floor, so the intervals of floor $k$ are at most $\frac1{2^k}$ long. If two tickets agree for a long time, the numbers are therefore near.

For the other direction, an irrational number never stands on an end of an interval, so whoever is near enough to it is in the same interval and has the same beginning of the ticket. And each ticket without an end belongs to exactly one number. So the irrational numbers between $0$ and $1$ and the tree of tickets have the same shape: they are homeomorphic.

![Figure 5. The intervals of the first floor, and below them the interval of door 2 in large, with its own doors.](figs/05-en.svg)

Now we also see why the rooms have no edge. The edges are at the fractions, and the fractions do not live here.

## A guidebook for every land

The librarian's guidebook, which was chained to the desk, claimed that the tickets are good for every Polish space, however strange it looks: whoever knows the tree can find each place in each of these lands. Its first page covers the land with a list of closed regions, each at most $1$ wide. Choose one of them. The page for this region covers it with a list of closed regions that are at most $\frac12$ wide, the next page goes to $\frac14$, and so on. A ticket says which region to choose on each page.

![Figure 6. Two pages of a guidebook. Regions cover the land, and smaller regions cover region 2. Here four are enough, but a list may be endless. The ticket 2, 3, ... leads into the shaded region.](figs/06-en.svg)

Here both rules of the library do their work. There is a list of regions on each page, because one can take regions around the places of the catalogue. And the regions of a ticket lie one in the other and shrink, so a walk through them is a Cauchy walk, and it arrives, since the ruler is complete. Two tickets that agree for a long time lead to places that are near to each other. And each place has a ticket: choose on each page a region in which it lies.

What the guidebook does not promise is that a place has only one ticket. Regions may overlap. We know this from decimal numbers, which are a guide with ten regions on each page: $0.5000\ldots$ and $0.4999\ldots$ lead to the same house. So we can say it like this: each Polish space that is not empty is the image of the tree under a continuous map.

## The road so far

![Figure 7. From the two rules to the tree, and from the tree to every Polish space.](figs/07-en.svg)

Baire copied his ticket into the notebook, on the last page, because the first ones were for arrivals. The librarian came down at half past four. She had not found the book, but she had found a map of the whole castle, and it looked terrible. Somebody had laid a thread on it through every fraction, one after the other, and was still at it. If threads are thin, but there is a list of them without an end, can they cover the whole map in the end? Or is there always a place where one can hide?

## The mathematical secret

> **Polish space:** a topological space that has a countable dense set (separable) and at least one complete metric for its topology (completely metrizable).
>
> **The tree $\mathcal N$:** its points are the sequences $x=(x_0,x_1,x_2,\ldots)$ of natural numbers. If $x\ne y$ and $n$ is the first index with $x_n\ne y_n$, then $d(x,y)=2^{-n}$. This metric is complete, $\mathcal N$ is a Polish space, and $\mathcal N$ is neither compact nor locally compact.
>
> **Continued fractions:** the map that sends $(a_1,a_2,a_3,\ldots)$ with whole numbers $a_i\ge1$ to $$\dfrac{1}{a_1+\dfrac{1}{a_2+\dfrac{1}{a_3+\cdots}}}$$ is a homeomorphism from the tree to the set of the irrational numbers between $0$ and $1$.
>
> **The guidebook:** each Polish space that is not empty is the image of $\mathcal N$ under a continuous map.

How to read the signs: a countable set is one that fits on a list, and it is dense if near each point, as near as one likes, there is one of its points. $x_0$ is the number for the first floor. Many books count the floors from $0$ and give the doors the numbers $0,1,2,\ldots$ This changes only the plates on the doors. The large fraction is the machine backwards: $a_1$ is the first number of squares, $a_2$ the second one.

The books often call $\mathcal N$ "the Baire space". In the next tale the words "a Baire space" mean something else, so we keep to the word tree. A closed part, an open part and each $G_\delta$ set of a Polish space is a Polish space again.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Separable | A catalogue that comes near to each place | Reach a large land with a list |
| Polish space | A library with a catalogue and safe arrival | The usual lands of analysis and probability |
| Tree $\mathcal N$ | Tickets, stairs, endless corridors | One model for many lands |
| Room | All tickets with the same beginning | A set that is open and closed |
| Continued fraction | Cut squares from a strip | An address for each irrational number |
| Ticket that stops | Oliver on his cushion | The fractions |
| Guidebook | Small regions in larger ones | Each Polish space is an image of the tree |

## Think about it

1. What is the distance of the tickets $1,2,3,1,1,1,\ldots$ and $1,2,4,1,1,1,\ldots$? How many tickets are nearer than $\frac14$ to the first one?
2. Find the ticket of $\frac5{13}$. Draw the strip if you like.
3. A number has the ticket $3,3,3,3,\ldots$ Show that $x=\frac1{3+x}$, and find $x$.

::: {.answers}
**Answers.** 1. They part on the third floor, so they are $2$ floors together and the distance is $\frac14$. The tickets that are nearer than $\frac14$ are all that begin with $1,2,3$, and there are infinitely many. 2. $\frac{13}5$ is $2$ and a rest of $\frac35$, $\frac53$ is $1$ and a rest of $\frac23$, $\frac32$ is $1$ and a rest of $\frac12$, and $\frac21$ is $2$ without a rest. The ticket is $2,1,1,2$. 3. After the first number, the rest of the ticket is the same ticket, so the rest is $x$ and $\frac1x=3+x$. This gives $x^2+3x=1$, and the positive solution is $x=\frac{\sqrt{13}-3}2\approx0.3028$.
:::

## History notes

**Half a joke.** The name "Polish space" is from 1949. Roger Godement, a member of the group of French mathematicians who signed their books with the name Nicolas Bourbaki, had read the book on topology by Kazimierz Kuratowski from Warsaw, and had seen how much of the subject came from Poland. So he proposed the word as an abbreviation. Later he called it a joke, and in fact not quite a joke. The group took it seriously and printed it in 1958, and since then it is the usual name.

*Source: L. Maligranda and M. Terepeta, "75 lat nazwy przestrzeń polska", Antiquitates Mathematicae 18, 2024.*
