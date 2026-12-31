---
title: Paint the Bridges
form: 2
quote: "I know every bridge in this town with my feet. The lighthouse stairs I know with my nose."
by: "The postman"
---

The fog had stayed for three days. In the evening the postman stood at the painter's door with a bag full of letters and one wet slipper, and he had a proposal. If the bridges had colours, one could tell him the way to the lighthouse in four words: red, blue, red, white. He would not have to see any island. He would only have to see what is in front of his nose.

This works only if there is never any doubt. If two red bridges begin on an island, "red" is no help there. So two bridges that meet on an island must have different colours. Two bridges that do not meet may well look the same.

The way to the lighthouse goes over the outer islands, which are on none of our maps so far. Between them stand rocks in the water, and each bridge out there goes from an island to a rock. On the island with the fish market seven bridges begin, more than anywhere else out there, so the painter needs seven colours for these alone. The woman from the paint shop sold him the violet bucket after all, at the full price, and a green one with it. But there are many more islands and many more bridges. Are seven buckets enough for all of them, or will he need an eighth?

![Figure 1. Fog on an island. The postman wants to take the red bridge, and there is only one.](figs/01-en.svg)

## Another way to paint

Up to now the painter has painted islands, and two islands with a bridge between them had to be different. Now he paints the bridges. This is called an **edge colouring**, and the smallest number of buckets for it is written $\chi'$, with a small stroke, so that nobody confuses it with the $\chi$ of the islands.

The two numbers can be far apart. Oliver looked at small maps and wrote down both.

| Map | Buckets for the islands, $\chi$ | Buckets for the bridges, $\chi'$ |
|---|---|---|
| A market with seven end islands | $2$ | $7$ |
| Four islands, all joined | $4$ | $3$ |
| A ring of four | $2$ | $2$ |
| A ring of three | $3$ | $3$ |

In the first line all bridges meet on the market, and so no two may be alike. In the second line six bridges go in pairs. Two bridges that do not touch get the same colour, and there are three such pairs. Three buckets are also necessary, because on each island three bridges meet.

![Figure 2. Four islands, all joined. On the left the islands are painted, on the right the bridges.](figs/02-en.svg)

If the island with the most bridges has $\Delta$ of them, one needs at least $\Delta$ buckets. That is one half of the answer. The ring of three shows that $\Delta$ is not always enough. There each island has two bridges, but each bridge touches both of the others, and so one needs three.

And how many are enough in any case? Oliver knows his rule from 13.2, the first free bucket. A bridge has two ends. At each end there are at most $\Delta-1$ other bridges, so at most $2\Delta-2$ buckets are blocked, and $2\Delta-1$ are always enough. For the outer islands that makes $13$. "Thirteen!" said the painter, and sat down on the seventh bucket.

Far fewer are enough. In 1964 Vadim Vizing proved that **one never needs more than $\Delta+1$ buckets**, if there is at most one bridge between two islands. We take this on trust. So the outer islands need seven or eight, and only one bucket is still in doubt.

There is good news for the outer islands too. Each bridge there goes from an island to a rock. If one paints all islands red and all rocks white, each bridge has a red end and a white end. So two colours are enough there for islands and rocks. For such maps Dénes Kőnig proved in 1916 that $\Delta$ buckets are enough. This too we take on trust, but one can see it on the meadow. Paint the nine paths from the houses to the wells like this:

| | Well 1 | Well 2 | Well 3 |
|---|---|---|---|
| House A | red | white | blue |
| House C | white | blue | red |
| House E | blue | red | white |

In each row and in each column each colour comes once. So at each house and at each well three paths with three colours meet, and three buckets are enough. The outer islands need exactly seven. The postman went home happy.

## Eight teams and one week

On the next morning the harbour master of the rowing club stood in the doorway. The club had heard that somebody here can put things into groups. Eight teams want to row, each team once against each other one, and no team rows more than once a day. The boat for the judge is hired for one week. Are seven days enough?

Alice drew eight islands and joined them all. A race is a bridge between two teams. A day is a colour, because no two races of the same day may touch the same team. So the club asks for an edge colouring. Each team has seven races, which makes $8\cdot7:2=28$, since each race belongs to two teams. On one day there are at most four races. So one needs at least $28:4=7$ days, and with seven days each boat would be on the water every day.

Oliver began at once. Five days went well, each with four races.

| Day | Races |
|---|---|
| 1 | 1-4, 2-5, 3-7, 6-8 |
| 2 | 1-5, 2-6, 3-8, 4-7 |
| 3 | 1-6, 2-7, 3-4, 5-8 |
| 4 | 1-7, 2-8, 3-5, 4-6 |
| 5 | 1-8, 2-4, 3-6, 5-7 |

There were eight races left for two days, and four fit into each day. It looked good. But team 1 still had to row against 2 and 3, and 2 against 3. Those are three races of which no two can be on the same day. So Oliver needed three more days and not two, and there he sat with an eight-day week.

![Figure 3. What Oliver has left after five days, a ring of three and a ring of five. Two colours do not do for an odd ring.](figs/03-en.svg)

Professor Abel looked at the drawing and asked only, "Which of the first five days would you like to have back?" One could not say. No single day was wrong. But the eight races that were left form two rings, and in a ring the sixth and the seventh day have to take turns. As with two paints in 13.3, that does not come out in an odd ring. Whether such rings are left at the end depends on all five days together, and Oliver had not looked at that.

## The cake plate

Alice fetched the cake plate from the kitchen, the one of glass that can be turned. She set seven cups on its edge at equal distances, for the teams 1 to 7, and the teapot in the middle. The teapot was team 8. Under the glass, on the table, lay four strips of paper that showed who rows against whom. The teapot rows against the cup at the top. The other six cups row straight across, in three pairs.

Then she turned the plate by one place. The strips stay where they are, and the cups move on. That is the next day.

| Day | Teapot | Straight across |
|---|---|---|
| 1 | 8-1 | 2-7, 3-6, 4-5 |
| 2 | 8-2 | 3-1, 4-7, 5-6 |
| 3 | 8-3 | 4-2, 5-1, 6-7 |
| 4 | 8-4 | 5-3, 6-2, 7-1 |
| 5 | 8-5 | 6-4, 7-3, 1-2 |
| 6 | 8-6 | 7-5, 1-4, 2-3 |
| 7 | 8-7 | 1-6, 2-5, 3-4 |

![Figure 4. The cake plate on the first and on the second day. The pairs across the plate stay in place, and the cups move by one place.](figs/04-en.svg)

Each day each team rows once, that can be seen from the strips. But does each pair meet? The teapot meets each cup, because each cup stands at the top once. For two cups count the steps from one to the other around the edge, the shorter way. There are $1$, $2$ or $3$ steps. For each of these numbers there are seven pairs, one for each cup from which one starts to count clockwise. Now look at the three strips on the first day. From 7 to 2 there are two steps, from 3 to 6 three, and from 4 to 5 one. So each distance has exactly one strip.

Take the strip with two steps. On the first day 7 and 2 lie on it, on the second day 1 and 3, on the third 2 and 4. Each day both cups are the next ones. The old pair comes back only when the plate has turned all the way round, after seven days. Until then seven different pairs have been there, and there are only seven with two steps. So each of them came exactly once. It is the same for the other two strips. These are $3\cdot7=21$ races, and with the seven of the teapot there are $28$.

The number of cups on the edge only has to be odd. So the plate works for each even number $n$ of teams, and it needs $n-1$ days.

::: {.verse}
**The Cake Plate**

| The teapot sits still in the middle all day,
| And seven good cups stand around on the tray.
| The cup at the top has the pot for a mate,
| The others have partners across, nice and straight.
|
| Then turn it one place, and the pairs are all new.
| Seven days, and the whole of the racing is through.
| No race has been doubled and none is forgot,
| And still there is some of the tea in the pot.
:::

## When one stays on the shore

And if the number of teams is odd? Take five. There are $5\cdot4:2=10$ races. On one day at most two are possible, because two races need four teams and the fifth one has nobody left. So one needs at least $10:2=5$ days, although no team has more than four races. Here $\Delta$ is four and the answer is five, just like the ring of three. The bucket that Vizing adds is sometimes necessary.

Five days are also enough. Put the five cups on the plate and leave the teapot in the cupboard. The cup at the top has a day off. In five days each one is at the top once.

![Figure 5. Five teams, five days. The team at the top rests, and the others row straight across.](figs/05-en.svg)

Many clubs in the world make their plans like this, for chess, for football and for table tennis. If one day a team falls ill and leaves, one takes it off the plate, and whoever would have met it has a day off.

## The road so far

![Figure 6. From the bridges in the fog to the cake plate.](figs/06-en.svg)

On Sunday the last race was over, the fog was gone, and the painter washed his brushes, seven of them. Then he pressed one into your hand. In his notebook he has a map with eight islands for which two buckets are enough. He bets that you can paint it by the rule of the first free bucket so badly that you have to open four. In which order would you have to visit the islands?

## The mathematical secret

> **Edge colouring:** each line of a graph gets a colour, and two lines with a common dot get different colours. The least number of colours is $\chi'(G)$.
>
> **Limits:** let $\Delta$ be the largest degree, and at least $1$. Then $\chi'(G)\ge\Delta$, and the first free colour never needs more than $2\Delta-1$.
>
> **Theorem of Vizing (on trust):** if there is at most one line between two dots, then
>
> $$\Delta\le\chi'(G)\le\Delta+1$$
>
> **Theorem of Kőnig (on trust):** if $G$ is bipartite, which means that two colours are enough for its dots (13.3), then $\chi'(G)=\Delta$.
>
> **Each against each:** for even $n$ we have $\chi'(K_n)=n-1$, by the turning plate. For odd $n\ge3$ we have $\chi'(K_n)=n$, because one day has at most $\tfrac{n-1}2$ of the $\tfrac{n(n-1)}2$ races.

Why does each distance have exactly one strip, also for other even $n$? Take $n=8$ and count the steps over the top. The three strips have $2$, $4$ and $6$. But the edge has $7$ places, so the other way round $4$ becomes $3$, and $6$ becomes $1$. The shorter ways are $2$, $3$ and $1$. In general the steps over the top are $2,4,6,\dots,n-2$, all even, on an edge with $n-1$ places. Where the other way is shorter, its number of steps is odd, because $n-1$ is odd. So no distance comes twice, and each one from $1$ to $\tfrac{n-2}2$ comes once.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Paint bridges | A postman in the fog | Know each bridge by its colour where one stands |
| At least $\Delta$ | Seven bridges at the fish market | A lower limit at a glance |
| $\Delta$ or $\Delta+1$ | One bucket in doubt | Know the answer almost before one paints |
| A colour is a day | Boats that do not touch | Make plans for races, games and talks |
| Turn instead of trying | The cake plate | Each pair once, no day lost |
| Odd number | One team on the shore | One day more than each team has races |

## Think about it

1. Make a plan with the plate for four teams, three cups and a teapot. How many days does it take?
2. Suppose that there is another outer island with nine bridges, that none has more, and that each bridge still goes from an island to a rock. How many buckets do the bridges need now?
3. Nine teams, each against each, each team at most once a day. How many races are there, and how many days does one need?

::: {.answers}
**Answers.** 1. Three days: 4-1 and 2-3, then 4-2 and 3-1, then 4-3 and 1-2. That is also the painting of the six bridges in Figure 2. 2. Nine. At least nine because of this island, and nine are enough by the theorem of Kőnig. 3. There are $9\cdot8:2=36$ races. On one day at most four, because one team stays on the shore. So one needs at least $36:4=9$ days, and with nine cups on the plate nine are enough.
:::

## History notes

**Coloured wires.** In 1949 Claude Shannon wrote about a practical problem. In electrical units many wires meet at each point, and a fitter must not mix them up. So wires that end at the same point should have different colours. How many colours are needed at most, if several wires may also run between the same two points? Shannon found that if at most $m$ wires meet at a point, one never needs more than one and a half times $m$. In 1964 Vadim Vizing, writing in Russian, found the sharper answer for the case without double wires, $\Delta$ or $\Delta+1$. Ram Prakash Gupta found it as well, on his own.

*Source: B. Toft and R. Wilson, "A brief history of edge-colorings", Discrete Mathematics Letters 6 (2021), pp. 38-46.*

**Fifteen girls out for a walk.** Thomas Kirkman was a vicar in a parish in Lancashire for fifty-two years, and beside that he did mathematics. In 1850 he put a riddle into the "Lady's and Gentleman's Diary". Fifteen schoolgirls go for a walk on seven days, each day in five rows of three. No two of them may walk in the same row twice. That is the same kind of question as with the rowing teams, only with groups of three. It can be done, and the riddle became far better known than everything else that Kirkman discovered.

*Source: J. J. O'Connor and E. F. Robertson, "Thomas Penyngton Kirkman", MacTutor.*
