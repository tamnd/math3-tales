---
title: The First Free Bucket
form: 2
quote: "The shop takes no opened bucket back, not even if the goat did not like the colour."
by: "Notice above the counter of the paint shop"
---

For one day Oliver was a painter too. He had a paper hat that came down to his eyebrows, a brush, and a rule that he had learned by heart in the boat. Go to an island. Look at the islands to which it has a bridge, and see which paints they have already. Then go through the buckets in the order red, white, blue, yellow, pink, and take the first one that none of these neighbours has.

The boat took them to eight islands that lie in two rows. They have numbers like the houses of a street, the odd ones in the north and the even ones in the south. From each odd island a bridge goes to each even one, with four exceptions. Between 1 and 2, between 3 and 4, 5 and 6, 7 and 8 there is a ferry. The ferryman has always been of the opinion that a bridge would spoil the view.

The painter had left the five buckets closed. An opened bucket must be paid for, he said, even if one took only a cupful out of it, because in the evening the rest is as hard as stone. So he had two questions for his new helper. Could it happen that Oliver stands in front of an island and none of the five buckets is allowed? And how many would be open in the evening?

![Figure 1. Oliver on his first day as a painter. All five buckets are still closed.](figs/01-en.svg)

## One island after another

Oliver took the islands in the order of their numbers. Nobody had told him to, but numbers look as if they want it.

![Figure 2. The eight islands and their twelve bridges. The dashed lines are the ferries. They are no bridges and do not count.](figs/02-en.svg)

Island 1 had no painted neighbour, and it became red. Island 2 had none either, since between 1 and 2 there is only the ferry, so it became red as well. Island 3 has a bridge to island 2, and there it was red already. White, then. After that Oliver kept a list.

| Island | Painted neighbours | First free bucket |
|---|---|---|
| 1 | none | red |
| 2 | none | red |
| 3 | 2 is red | white |
| 4 | 1 is red | white |
| 5 | 2 is red, 4 is white | blue |
| 6 | 1 is red, 3 is white | blue |
| 7 | 2 is red, 4 is white, 6 is blue | yellow |
| 8 | 1 is red, 3 is white, 5 is blue | yellow |

This way of working has a name. At each island one takes what is best at that moment, one does not think of the islands that are still to come, and one never goes back to change anything. That is called **greedy**, and the rule is called **greedy colouring**. Oliver did not like the word. At home it is used for somebody who takes the last piece of cake. Here it only means that somebody looks no further than the next bite.

![Figure 3. The map after two, four, six and eight islands.](figs/03-en.svg)

At noon all eight islands were painted, and no bridge had the same paint at both ends. Four buckets stood open. The yellow one had been opened for islands 7 and 8, and on 7 there lives only a goat.

## Nobody gets stuck

Pink had stayed closed, and that was not luck. Take any island at the moment when its turn comes. It has three bridges, so it has three neighbours. Each neighbour can block one bucket at most, namely its own. Three buckets out of the first four can be blocked, but not all four. So on this map one never opens a fifth bucket, whatever the order is.

![Figure 4. The hardest case for an island with three bridges. Three buckets are blocked, and the fourth is free.](figs/04-en.svg)

The reason does not ask how many islands there are. A town with a thousand islands needs no more than four buckets if no island has more than three bridges. For the general rule one counts the bridges at each island and takes the largest of these numbers. It is written $\Delta$, the capital Greek letter delta. The neighbours of an island block at most $\Delta$ buckets, and among $\Delta+1$ buckets one is left. So for the chromatic number of 13.1, the fewest paints that a map $G$ needs, we have

$$\chi(G)\le\Delta+1$$

This answers the first question of the painter. With his five buckets Oliver can never get stuck as long as no island has more than four bridges.

## The same rule, half the paint

In the evening the bill lay on the table, four buckets, and Alice had the board on her knees. She used the rule of Oliver without changing a word of it. Only her order was a different one. She took all the islands in the north first, 1, 3, 5, 7, and after them 2, 4, 6, 8.

No bridge joins two islands of the north. So 1 is red, and 3, 5 and 7 have no painted neighbour when their turn comes, and they are red too. Each island in the south has three neighbours, and all three are red. They block one bucket together, and so the whole south is white. Two buckets are open, and the other three are still closed.

![Figure 5. The same islands and the same rule. On the left the order 1, 2, 3 up to 8. On the right first the north and then the south.](figs/05-en.svg)

Oliver looked for a mistake in the rule, and there is none. His four paints were a correct colouring. One bucket alone is impossible, because there is a bridge, and so the chromatic number of this map is $2$. He had opened twice as many buckets as he needed. All that the rule promises is that it will not take more than $\Delta+1$.

| Map | Most bridges at one island, $\Delta$ | Limit $\Delta+1$ | Fewest paints $\chi$ |
|---|---|---|---|
| The eight islands | $3$ | $4$ | $2$ |
| Four islands, all joined | $3$ | $4$ | $4$ |
| The six exams of 13.1 | $5$ | $6$ | $4$ |
| One island with seven bridges to seven small ones | $7$ | $8$ | $2$ |

The second line shows that the limit cannot be made smaller for all maps. The last line shows how far away from the truth it can be.

![Figure 6. The last line of the table. The middle has seven bridges, but all its neighbours can have the same paint.](figs/06-en.svg)

::: {.verse}
**What the Order Costs**

| Three bridges bring neighbours, but three and no more,
| And three cannot block every one of your four.
| So take the first bucket that no neighbour took,
| And write down the paint and the isle in your book.
|
| The rule stays the same when the order is new,
| Yet Oliver's four become Alice's two.
| So do not be cross with the rule or the bill.
| Begin somewhere else, for the islands stand still.
:::

## Is there always a good order?

Yes, for each map. Suppose somebody gives you a best painting, with as few paints as possible. Take all its red islands first, then all its white ones, then the blue ones, and so on, and paint them again with the rule. Between two islands of the red group there is no bridge, so the first group needs only the first bucket. An island of the second group has painted neighbours only in the first group, so the first or the second bucket is free. An island of the third group finds one among the first three. No group ever needs a later bucket than its own, and in the end there are no more buckets open than in the best painting.

The trouble is that you must know a best painting before you can write down this order. Nobody knows a fast method that finds the fewest paints for each map. Nobody has proved either that there is none. Here we take on trust that this question is still open, and the history notes say more about it.

So painters use orders that are often good. The old painter begins with the islands that have the most bridges. An island is in danger only if it has many bridges and also comes late, because only then many neighbours can be painted before it. Take two large islands with six bridges each, and six small ones, each joined to both large ones. Here $\Delta+1$ is $7$. But if the two large islands come first, then the second of them has at most one painted neighbour. All the others have only two bridges. So no island ever has more than two blocked buckets, and this promises that three are enough. In fact only two are opened here. Both large islands become red, so each small one sees nothing but red and takes white.

![Figure 7. The two large islands come first, and after that each island has only two bridges. The limit promises three paints, and two are used.](figs/07-en.svg)

Sometimes the good order comes by itself. A small hotel gives each guest who arrives the first free room. That is the rule of Oliver. The guests are the dots, the rooms are the paints, and a line joins two guests who are there at the same time, because they need two rooms. When a guest has to open room 5 for the first time, rooms 1 to 4 are taken at this moment. So five guests are in the house at once, and no plan could do with four rooms. In the order of arrival the greedy hotel never opens a room too many.

## The road so far

![Figure 8. The way from the rule to the good orders.](figs/08-en.svg)

The town hall paid the bill, and with the money came a letter. The flag of the town is red and white, it said, and for the next islands these two colours would do nicely. The painter carried the blue, the yellow and the pink bucket back into the shed. For the eight islands two buckets are enough, and for three islands that are all joined they are not. Can one see it from a map before half of it is painted wrong?

## The mathematical secret

> **Greedy colouring:** put the dots of a graph $G$ in an order $v_1,\dots,v_n$. Give each dot in turn the smallest of the colours $1,2,3,\dots$ that no neighbour with a colour has. For each order this gives a colouring.
>
> **Upper limit:** the degree $\deg(v)$ is the number of lines at $v$, and $\Delta(G)$ is the largest degree. In each order the greedy colouring uses at most $\Delta(G)+1$ colours, so
>
> $$\chi(G)\le\Delta(G)+1$$
>
> **The order decides:** for each graph there is an order in which the greedy colouring uses exactly $\chi(G)$ colours. In another order it may use more.
>
> **Large degrees first:** put the dots with many lines at the start. At each place $i$ of the order look at two numbers, the degree plus one, and $i$ itself, and keep the smaller one. The largest number that was kept is an upper limit for the colours. In signs: if $\deg(v_1)\ge\deg(v_2)\ge\dots\ge\deg(v_n)$, the greedy colouring in this order uses at most
>
> $$\max_{1\le i\le n}\ \min(\deg(v_i)+1,\ i)\quad\text{colours}$$

Take the two large islands and the six small ones. The degrees in this order are $6,6,2,2,2,2,2,2$. At place $1$ the two numbers are $7$ and $1$, at place $2$ they are $7$ and $2$, at place $3$ they are $3$ and $3$, and at place $8$ they are $3$ and $8$. The smaller ones are $1,2,3,3,3,3,3,3$, and the limit is $3$. The reason is the same for all graphs. The dot at place $i$ has $\deg(v_i)$ neighbours, and only $i-1$ dots have a colour before it, so its colour is not larger than $\deg(v_i)+1$ and not larger than $i$. All these are upper limits. A small one is good news, but a large one does not say that a map needs many colours.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Greedy colouring | The first bucket that no neighbour has | Get a correct painting without seeing the whole map |
| $\chi\le\Delta+1$ | Three bridges block three buckets, and the fourth is free | Know the bill before one starts |
| The order | The north first, and then the south | Save paint without a new rule |
| The best order | Group by group from a best painting | Know that a good order exists |
| Large degrees first | Two large islands at the start | Get a better limit |

## Think about it

1. Four islands lie in a row, with bridges between 1 and 2, 2 and 3, 3 and 4. Find an order in which Oliver opens three buckets. Can there be an order with four?
2. "The rule opened four buckets, so there must be four islands that are all joined." Is this right for the eight islands?
3. A ninth island gets a bridge to each of the eight. What is $\Delta+1$ now, and how many paints does the new map need?

::: {.answers}
**Answers.** 1. The order 1, 4, 2, 3. The islands 1 and 4 become red, 2 becomes white, and 3 stands between a white and a red one and becomes blue. Four are impossible, because $\Delta=2$. 2. No. There are not even three islands that are all joined, because two of any three lie in the same row, and no bridge joins them. The four buckets came from the order. 3. $\Delta+1=9$, because the new island has eight bridges. The map needs three paints: red in the north, white in the south, blue for the new one. With two it does not work, since for example 1, 4 and 9 are all joined.
:::

## History notes

**Number twelve on the list.** In 1972 Richard Karp published a list of twenty-one problems. Number 12 is the question whether a given graph can be coloured with a given number of colours. For none of the twenty-one was a fast method known, and Karp's paper shows that they stand or fall together: if one of them has a fast method, each of them has one. He told later that he had first presented the results in an informal seminar at the home of Donald Knuth, and a few months later, in 1972, at a symposium of the company IBM.

*Source: R. M. Karp, "Reducibility Among Combinatorial Problems", 1972, reprinted with an introduction by the author in "50 Years of Integer Programming 1958-2008".*

**A map with 1581 dots.** In 1950 the student Edward Nelson in Chicago asked how many colours one needs for all the points of a plane, if two points at a distance of exactly one must differ. It was soon known that the answer is at least four and at most seven, and there it stayed. In April 2018 Aubrey de Grey, a biologist, found 1581 points in the plane that cannot be coloured with four. A computer checked it. Within a few days another researcher had a map with 826 points. In that spring the number for the whole plane was known to be five, six or seven, and nobody could say which.

*Source: Evelyn Lamb, "Decades-Old Graph Problem Yields to Amateur Mathematician", Quanta Magazine, 17 April 2018.*
