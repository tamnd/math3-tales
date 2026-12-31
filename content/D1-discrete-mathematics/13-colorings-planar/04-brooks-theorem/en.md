---
title: One Colour Saved
form: 2
quote: "The yellow bucket has seen more of the islands than I have. It is a pity that nobody ever lets it out."
by: "The painter, to the woman in the paint shop"
---

The woman in the paint shop counts in a loud voice when she takes money and in a low one when she gives it back. At seven in the morning four buckets stood on her counter, red, white, blue and yellow, and the painter had just paid for all of them. A bucket that is still closed when he comes back she takes again, less one coin for the dusting. The yellow one had been dusted eleven times since the spring.

The job of this day was the quarter in which the painter lives himself. It has eight islands, and no island has more than three bridges. By the rule of 13.2 four buckets are enough for that, because three neighbours can block three buckets at most. Usually three buckets are enough as well, but the painter does not know this in the morning. If he stands in front of an island in the afternoon and all three are blocked, the shop is an hour away.

So he turned the yellow bucket round and round on the counter. Is there a way to know now, before the first stroke, that he can hand it back?

![Figure 1. The painter in the shop. The question is about the fourth bucket.](figs/01-en.svg)

## The island that came too late

"Take it with you," said Oliver. "Last time you needed it."

That was true. The painter had painted the same eight islands ten years ago, by the alphabet, and always with the first free bucket. The old list was still in his pocket. A red, C white, E blue, F red, G white, K blue, L red. Then only M was left. It has bridges to C, K and L, and there he found white, blue and red. The yellow bucket had to be opened for one single island.

![Figure 2. The quarter ten years ago, painted by the alphabet. The last island, M, has three different paints around it.](figs/02-en.svg)

Alice did not look at M. She looked at its neighbours. Three buckets can only be blocked if all three neighbours are painted already, and M had to wait until all of them were. Suppose one neighbour had still been bare. Then at most two buckets would have been blocked, and one of the three would have been free.

So this is what one would like to have: **when an island gets its turn, one of its neighbours is still bare.** Then nobody needs the yellow bucket. The trouble is the very last island, for it can have no bare neighbour. The last one must be an island that has fewer than three bridges anyway.

The painter lives on island A, and A has two bridges. He had wanted to end the day there in any case, because of the supper.

## From far to near

The rest is a matter of order. Alice wrote beside each island its distance from A, the smallest number of bridges on the way there, as in 13.3. The painter starts with the island that is farthest away. After that he takes the others from far to near, and A is the last. If two have the same distance, it does not matter which one comes first, and he takes them by the alphabet.

| Island and distance | Painted neighbours | Still bare | First free bucket |
|---|---|---|---|
| F, $4$ | none | G, K | red |
| G, $3$ | F red | K, L | white |
| K, $3$ | F red, G white | M | blue |
| L, $2$ | G white | E, M | red |
| M, $2$ | K blue, L red | C | white |
| C, $1$ | M white | A, E | red |
| E, $1$ | C red, L red | A | white |
| A, $0$ | C red, E white | none | blue |

In the third column there is always somebody, except in the last line. This is not luck. An island at distance $4$ has a neighbour at distance $3$, namely the next island on a shortest way home. This neighbour is nearer to A, so its turn comes later, and it is still bare. The same is true for each distance from $1$ on. Only A has no island that is nearer to A.

![Figure 3. The same islands from far to near. The small numbers are the distances from A. Three buckets are enough.](figs/03-en.svg)

The same works on other maps. Let $\Delta$ be the largest number of bridges at one island, as in 13.2. Suppose that the map is in one piece and that one island has fewer than $\Delta$ bridges. Paint from far to near, with this island at the end.

1. Each other island has at most $\Delta$ neighbours, and one of them is still bare. So at most $\Delta-1$ buckets are blocked.
2. The last island has at most $\Delta-1$ neighbours altogether. So at most $\Delta-1$ buckets are blocked there too.

Among $\Delta$ buckets one is always free. One paint is saved, and one knows it at the counter, before anything is painted.

![Figure 4. The two reasons. On the left there is a bare neighbour on the way home. On the right is the last island, which has only two bridges.](figs/04-en.svg)

::: {.verse}
**Home Comes Last**

| Begin at the farthest, where nobody goes,
| And finish at home, with some paint on your nose.
| Wherever you stop in the course of the day,
| One neighbour is bare, and it lies on your way.
|
| A neighbour still bare blocks no bucket for you,
| So of three that you brought you can lose only two.
| And home, at the end, with two bridges, no more,
| Leaves one of your paints for the frame of the door.
:::

The yellow bucket stayed in the shop. The woman counted the money for it back into his hand in a low voice.

## When nobody can be the last

For the week after there were two smaller jobs. The first was four islands that are all joined to one another. Each has three bridges, so $\Delta$ is $3$, and no island has fewer. Nobody can be the last. And three buckets are indeed too few, because four islands that are all joined need four paints, as in 13.1. The second job was a ring of five. Each island has two bridges, and two buckets are not enough, because the ring is odd. In both jobs $\Delta$ buckets are too few.

![Figure 5. Two maps where all islands have the same number of bridges. The ring has two bridges at each island and needs three paints. The four islands have three bridges each and need four.](figs/05-en.svg)

From this Oliver made a rule. If all islands have the same number of bridges, the last bucket has to come along. Professor Abel, who had come for a tin of varnish, asked for a pencil and drew ten islands on the wrapping paper, a ring of five outside, a star of five inside, and a bridge from each point of the star to the ring. Each island has three bridges. Is this one more map for four buckets?

Alice tried to choose a last island. She took number 1, with its neighbours 2, 5 and 6. When its turn comes, all three are painted, and if they have three different paints, she is stuck.

"Then they must not be different," said Oliver. "Two and five have no bridge between them. Paint them both red, first of all. Two red neighbours block one bucket."

It is the trick of the eight islands of 13.2, where a whole row was red and blocked only the red bucket. Alice took it up. Islands 2 and 5 are red. The other eight are still in one piece, even if one may not cross 2 and 5. So she counted the bridges to island 1 once more, without 2 and 5.

| Bridges to island 1 | $3$ | $2$ | $1$ | $0$ |
|---|---|---|---|---|
| Islands | 3, 4, 7, 10 | 8, 9 | 6 | 1 |

In this order she painted, from left to right. Each island has a bare neighbour on the way to 1, and 1 itself has two red neighbours and one white one.

![Figure 6. The ten islands with three paints. Islands 2 and 5 were painted first, both red. After the colon stands the distance to island 1 without 2 and 5. Island 1 at the top has only two paints around it.](figs/06-en.svg)

Now one can also see what is wrong with the two small jobs. On the four islands each two neighbours are joined, so no two of them can be red together. On the ring of five one can paint the two neighbours of the last island red. But then these two cut the last island off. From the other two islands each way to it leads over a red one, so there is no order from far to near.

![Figure 7. The ring of five with two red neighbours of the last island. The two islands below have only each other, and one of them comes last there and finds both paints blocked.](figs/07-en.svg)

## Only two exceptions

For our ten islands this was a proof. Does something like it work on each map in one piece where all islands have the same number of bridges? In 1941 Leonard Brooks proved that it does, except for the maps that we have just seen. We take this harder part on trust.

**If a map in one piece is not an odd ring, and not a map where all islands are joined to all others, then $\Delta$ paints are enough.**

The conditions are easily misread, so the painter had them written on the lid of a bucket.

| Map | $\Delta$ | Fewest paints | What it shows |
|---|---|---|---|
| Ring of five | $2$ | $3$ | it is an odd ring |
| Four islands, all joined | $3$ | $4$ | all are joined to all |
| Triangle with one more island hanging on it | $3$ | $3$ | an odd ring inside a map does no harm |
| Triangle, and far away a row of four | $2$ | $3$ | the map must be in one piece |
| Ring of six | $2$ | $2$ | an even ring is no exception |
| The corners and edges of a cube | $3$ | $2$ | the fewest can still be smaller than $\Delta$ |

The fourth map shows why the piece matters. The row has two ends with only one bridge, so on the row two buckets are enough. But this does not help the triangle, which no bridge joins to the row. The triangle is an odd ring and needs three. For a map in several pieces one has to look at each piece alone.

The school was glad about it too. If one exam shares pupils with at most six others, and this holds for each of a hundred exams, then six mornings are enough, if there are enough rooms. An odd ring of exams would need only three mornings, so it does no harm here. The only exception would be seven exams where each two share a pupil. By 13.2 one would have had to keep a seventh morning free.

## The road so far

![Figure 8. The way from the fourth bucket to the theorem with two exceptions.](figs/08-en.svg)

When the painter came home, there was a letter under the door. On the new plan of the town the water is to be painted as well, one cup of blue for each stretch of water between the bridges. The plan itself would follow tomorrow. For today there were only two numbers in the letter: twenty islands and thirty bridges, no bridge crosses another one, and one can walk from everywhere to everywhere. "Twelve cups, then," said the painter, and went to bed. How could he know?

## The mathematical secret

> **Theorem of Brooks:** let $G$ be a connected graph, that is a graph in one piece, and let $\Delta$ be its largest degree. If $G$ is neither complete (all dots joined to all others) nor a ring with an odd number of dots, then
>
> $$\chi(G)\le\Delta$$
>
> **The case that we proved:** $G$ is connected, and some dot $r$ has $\deg(r)<\Delta$. Put the dots in an order in which the distance to $r$ never grows, with $r$ as the last one, and colour greedily. Each dot $v\ne r$ has a neighbour that comes later, so at most $\Delta-1$ colours are blocked. At $r$ at most $\deg(r)\le\Delta-1$ colours are blocked. So one of the colours $1,\dots,\Delta$ is free each time.
>
> **On trust:** the case where all dots have the same degree $\Delta$.
>
> **The two exceptions:** $\chi(K_n)=n=\Delta+1$ for the complete graph $K_n$, and $\chi(C_n)=3=\Delta+1$ for a ring with odd $n$.

The theorem does not give the fewest colours. It only makes the limit $\chi\le\Delta+1$ of 13.2 smaller by one. For the cube it says "at most three", and two are enough.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A bare neighbour | It blocks no bucket yet | At most $\Delta-1$ paints are blocked |
| From far to near | Begin at the farthest island, end at home | Each island still has a bare neighbour |
| A last island with few bridges | The painter's own door | The saving also works at the end |
| Two red neighbours | They block one bucket together | Help where all have the same number |
| Two exceptions | The ring of five, the four islands | Know when the spare bucket is needed |
| One piece | A triangle and a row far away | Look at each piece alone |

## Think about it

1. A row of eight islands with seven bridges is joined by one more bridge, from its end, to an island of a ring of seven. The map is in one piece. How many buckets does Brooks promise, and can one do with fewer?
2. "The four islands that are all joined need four paints. So each map that has these four islands in it needs four paints at least, and Brooks is wrong when $\Delta$ is $3$." What is right in this sentence, and what is not?
3. Paint the ring of six from far to near, with any island at the end and the first free bucket each time. How many buckets do you open? Why does the tale not promise two?

::: {.answers}
**Answers.** 1. The island where the row meets the ring has three bridges, so $\Delta=3$, and the map is neither a ring nor complete. Three buckets are promised. Two are too few, because the ring of seven is odd. 2. It is right that such a map needs four paints. But if $\Delta$ is $3$, each of the four islands has used up its three bridges inside the group, and no bridge leads out. So in one piece the four islands are the whole map, and that is the exception. 3. Call the last island 6 and number the ring 1 to 6, so that 3 is the farthest. The order is 3, then 2 and 4, then 1 and 5, then 6: red, white, white, red, red, white. That is two buckets. But all islands have two bridges here, so there is no last island with fewer than $\Delta$ bridges, and our proof says nothing about this map.
:::

## History notes

**The student with the misprint.** The theorem is by Leonard Brooks, who was born in 1916 and studied in Cambridge. He met his friend Cedric Smith on the first day, because a misprint in the timetable had sent both to a lecture that was much too advanced for them. With Arthur Stone and William Tutte they were soon four friends, and they published some of their work under the name of a lady whom they had invented, Blanche Descartes. The paper about the colours has four pages. It was received in November 1940, in the middle of the war, and printed in 1941. Later Brooks worked as an inspector of taxes in London.

*Source: M. Stiebitz, T. Schweser and B. Toft, "Brooks' Theorem", back matter with notes on the life of Brooks, TU Ilmenau; "Smith, C. A. B.", squaring.net.*
