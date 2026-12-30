---
title: Seven Cups and No Breakfast
form: 2
quote: "I have nothing against topology. I only ask which of these towns I may drink from."
by: "Professor Abel, with a soup ladle"
---

Professor Abel owned seven cups, and until this morning he had counted on having his coffee from one of them. Now they stood in a row on the kitchen table, upside down, and on each was a number from $0$ to $6$. The cups, Alice explained, were houses. She had also found the scissors, a balloon and seven coins, and next to them lay the string from the station shop.

The professor looked at his seven houses, took the soup ladle from its hook and poured his coffee into that. It held more than a cup, he found, but one could not put it down.

So it can be done, all of it, at a kitchen table. There are three experiments, and for none of them does one have to fetch the ruler. It stood on the lawn and held the cat. Where a length is wanted, string and squared paper will do. Before each experiment, say aloud what you expect.

## The laboratory

### Eight scraps of paper

Three houses A, B and C have eight sets of houses: nobody, three single houses, three pairs, and the whole town. Cut a sheet of paper into eight scraps and write one set on each. The scraps that you push to the middle of the table are the list, and the three laws of the land say whether the list is a town. Nobody and the whole town must be there. For each two scraps in the middle, their union must be there, and their overlap too.

The smallest town has two districts, nobody and all. The largest has all eight. Can you build a town of each size in between?

::: {.play #town-builder}
![](figs/01-en.svg)

**The town builder.** Fill the boxes from 2 to 8, each with a town that has so many districts. First bet: will all the boxes be full in the end? Then put sets on the list or take them off. The machine tells you whether the three laws hold, and if not, which set is missing and why. *On paper:* use the eight scraps. For each two scraps in the middle, look for their union and their overlap. If all are there, count the scraps and tick the size.
:::

Try for a while before you read on. How the bet ended is told after the cups, and until then the scraps may stay on the table.

### A balloon with four houses

The map in the shop was made of rubber, and so is a balloon. Lay it flat on the table. Draw four houses A, B, C and D on it with a felt pen, from the round end to the neck. Draw a dashed line round A and B for the garden, and one round C and D for the harbour. Measure with the string: lay it along the rubber, hold the place with your thumb, and compare it with squared paper. Then blow the balloon up, let somebody hold the neck shut, and measure again. On Alice's balloon it went like this.

| Question | Flat | Blown up |
|---|---:|---:|
| From A to B | 2 cm | 8 cm |
| From B to C | 3 cm | 6 cm |
| From C to D | 2 cm | 3 cm |
| Which house is nearer to B? | A | C |
| Who lives in the garden? | A and B | A and B |

Near the neck the rubber stretches less, so not even the order of the lengths has survived. Your numbers will be others. The last row will be the same.

![Figure 1. The balloon, flat and blown up. The distances grow by different amounts, and at B the nearer house changes. The dashed lines keep their houses.](figs/03-en.svg)

Now let the air out and fold the balloon until A lies on D. Oliver was sure that the garden and the harbour were now one district. They touch, after all. But they touch in the kitchen, and the list knows nothing about the kitchen. Until now the balloon was a town with four houses. From here on let each point of the rubber be a house, with somebody living in it. A set of these people is a district if each person in it has a small disc of rubber round them that lies wholly in the set. The discs round A are the same as before the fold, and the way from A to D on the rubber still leads past B and C. So the fold has not made one new district.

So what does change the list? Oliver wished to know whether A and B could be twenty centimetres apart, and blew once more. There was a bang. Professor Abel had just raised the ladle, and now there was coffee on the ceiling.

A person who now lives on the tear needed room all round before. On the far side there is no rubber any more, so room on the near side is enough. So there are sets that are districts now and were not districts before. The list is another one, and so is the place. This is why the shopkeeper at the station lets everybody bend and pull, but not tear.

![Figure 2. Left: folded, A lies on D, but on the rubber the way is as long as before. Right: at the tear, the orange half disc is a district, because the rubber ends there. Its solid edge, on the tear, belongs to it.](figs/04-en.svg)

### Seven cups and two stamps

Oliver's two stamps gave fourteen sheets, but he had needed a whole road for that, with all its fractions. Seven cups are enough. A town with finitely many houses is known when one knows the smallest district of each house, that is, its smallest tile.

| Cup | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|---|
| Smallest district | all seven | $\{1,2\}$ | $\{2\}$ | $\{3,4\}$ | $\{4\}$ | $\{5,6\}$ | $\{5,6\}$ |

A coin on a cup is a trumpeter. The stamp CLOSE lays a coin on each cup that is disturbed. A cup is disturbed if there is a coin in each district that the cup belongs to. For this it is enough to look at the smallest one. All the others contain it, and so they contain its coins. The stamp SWAP takes the coins away where there are some, and lays one on each cup that had none. Each pattern of coins is a sheet.

Take one coin on cup $1$ as an example. CLOSE lays a second coin on cup $0$, whose smallest district is the whole town. No other cup is disturbed. SWAP leaves coins on $2,3,4,5,6$. The next CLOSE lays coins on all seven cups, and the next SWAP takes them all away. From then on the full sheet and the empty sheet take turns for ever. If one begins with SWAP, there is one more new sheet, with coins on $0,2,3,4,5,6$. That makes six sheets, and fourteen are possible.

![Figure 3. All the sheets from one coin on cup 1. The circles are the cups from 0 to 6, and a filled one has a coin. The pale sheets have been there before.](figs/05-en.svg)

::: {.play #two-stamps}
![](figs/06-en.svg)

**Two stamps.** Lay the coins so that the two stamps give fourteen different sheets. Tap a cup to lay a coin or to take it away. With the button for one stamp you can watch what it does. The button "All sheets" stamps in turn, once beginning with CLOSE and once with SWAP, and counts the different sheets. *On paper:* seven cups and seven coins. After each stamp write down the numbers of the cups with a coin, and stop when a row of numbers comes again.
:::

Of the $128$ ways to lay the coins, only $8$ give fourteen. If you are stuck, think of Oliver's set. He had taken only the fractions from one piece of the road, some of the people there and not the others. Cups $5$ and $6$ are in exactly the same districts, and no district can tell them apart. So what happens if just one of them gets a coin?

And could the professor have had one cup back? With six cups, there are $209{,}527$ towns. A computer has tried each of them with each way to lay the coins, and it never found more than twelve sheets. All seven cups had to stay where they were.

### How the bet ended

Whoever tries long enough fills six boxes, and one stays empty. There is no town with seven districts. Suppose that just one set is missing. Which one could it be? Not nobody and not the whole town, by the first law. If a single house is missing, say $\{A\}$, then $\{A,B\}$ and $\{A,C\}$ are on the list, and their overlap is $\{A\}$. If a pair is missing, say $\{A,B\}$, then $\{A\}$ and $\{B\}$ are on the list, and their union is $\{A,B\}$. The laws always ask for the very scrap that one has taken away.

| Number of districts | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Number of towns with houses A, B, C | 1 | 6 | 9 | 6 | 6 | 0 | 1 |

![Figure 4. One town of each size. In each box a filled circle is a house, and each row is a set on the list. The box with seven stays empty.](figs/02-en.svg)

Together these are the $29$ towns that we counted on the first day. A town is not just any heap of sets. Whoever takes one scrap out of it, or lays one more into it, must ask the three laws again.

## Puzzles

1. In a town with the houses A, B and C the districts are $\varnothing$, $\{A\}$, $\{A,B\}$, $\{A,C\}$ and $\{A,B,C\}$. Who is disturbed if somebody plays the trumpet in A? And if somebody plays in B? Is $\{B,C\}$ closed?
2. In a town with ten houses each house is a district alone. How many districts are there? How many tiles does the smallest box of tiles have?
3. Nine towns with the houses A, B and C have exactly four districts. If one may change the names of the houses, only two of them remain. Find both. In which of them is there a set, other than $\varnothing$ and the whole town, that is open and closed?
4. On the road, take the set of all fractions. What is the interior of its closure? What is the closure of its interior?
5. Two islands: all numbers between $0$ and $1$, all numbers between $2$ and $3$, no ends, and nothing else in the world. A set is a district here if each resident has room on both sides. Find four sets that are open and closed.
6. The houses are $1,2,3$, and so on for ever. Somebody wishes for the districts $\{1,2\}$, $\{2,3\}$, $\{3,4\}$, and so on. Which houses are districts alone in the end? Where does the walk $2,2,2$, and so on for ever, arrive?
7. Alice and Oliver each go on a walk, and both walks converge to the point $p$. Now one zips them into one: Alice's step 1, Oliver's step 1, Alice's step 2, Oliver's step 2, and so on for ever. Does this walk converge to $p$, in each town?
8. Somebody builds a ruler for the road that always shows the square of the distance. From $0$ to $3$ it shows $9$. Which demand on a metric does it break? Can one still make the usual districts with its open balls?

::: {.answers}
**Answers.**

1. From A everybody is disturbed, for each district that is not empty has A in it. So $\{A\}$ is dense. From B only B is disturbed: A has the district $\{A\}$, and C has $\{A,C\}$. Yes, $\{B,C\}$ is closed, for the rest, $\{A\}$, is a district.
2. There are $1024$ districts, because each house is in or out, and $2$ multiplied by itself ten times is $1024$. The smallest box has $10$ tiles, one for each house.
3. One is the ladder $\varnothing$, $\{A\}$, $\{A,B\}$, $\{A,B,C\}$, the other is $\varnothing$, $\{A\}$, $\{B,C\}$, $\{A,B,C\}$. In the second one, $\{A\}$ and $\{B,C\}$ are open and closed, for each is the rest of the other. In the first one there is no such set.
4. The closure is the whole road, and its interior is the whole road again. The interior of the fractions is empty, and its closure is empty too. So it matters which comes first.
5. Nobody, everybody, the first island and the second island. Each island is open, and it is the rest of the other.
6. All houses but house $1$. House $2$ is the overlap of the first two wishes, house $3$ that of the next two, and so on. The smallest district with $1$ in it is $\{1,2\}$. So the walk $2,2,2$ arrives at $2$ and also at $1$.
7. Yes. Take a district with $p$ in it. Alice stays in it from some step on, and so does Oliver. From the later of the two steps on, both are in it, and so is the zipped walk.
8. It breaks the triangle inequality: from $0$ to $2$ it shows $4$, but by way of $1$ it is only $1+1=2$. And yet one can. Its ball with the string $r$ is the usual ball with the string $\sqrt r$, so it has the same tiles. The triangle inequality makes sure that open balls are districts. A ruler without it can still be lucky.

*The town builder:* one town for each box, besides $\varnothing$ and the whole town, is this. 2: nothing more. 3: $\{A\}$. 4: $\{A\}$, $\{B,C\}$. 5: $\{A\}$, $\{B\}$, $\{A,B\}$. 6: $\{A\}$, $\{B\}$, $\{A,B\}$, $\{B,C\}$. 7: impossible. 8: all the others.

*Two stamps:* one coin on $5$ or $6$, not on both. Then either $2$ and $3$, or $1$ and $4$. With cup $0$ you may do as you like. For example, coins on $2$, $3$ and $5$.
:::

## The notebook of the chapter

| Tale | The question | The answer in short | Take care |
|---|---|---|---|
| The Shop That Sold No Ruler | What is left if everything may be pulled? | The list of open sets, with three laws | Infinitely many overlaps can spoil it |
| The Gate That Was Open and Closed | Who is disturbed by a set? | The closure $\overline M$, the smallest closed set round $M$ | "Not open" does not mean "closed" |
| The Walk That Arrived Everywhere | When has a walk arrived? | In each neighbourhood, from some step on | There can be many limits |
| A Cart Full of Discs | How does one hand over an endless list? | A basis, and unions of its tiles | Two boxes of tiles can make the same list |
| Wishes Taken in Any Condition | What can one build from any heap? | Finite overlaps, then unions: a subbasis | The laws hold, but the town may be of no use |
| The Ruler in Oliver's Pocket | What does the ruler know? | Its open balls are a basis | Different rulers, same districts, and some towns have no ruler |

::: {.verse}
**A Week without a Ruler**

| They pulled the map. The miles all went,
| The roads grew long, the lanes grew bent,
| And yet the houses, great and small,
| Kept every district, fence and all.
|
| One walk arrived at every door
| That it had long gone past before.
| Three wishes made the districts nine,
| The cat sat close, but off the line.
|
| Our ruler stands upon the lawn
| With Euclid's string around it drawn,
| And if you ask how far we've been,
| We name the districts we have seen.
:::

## The next door

At noon the cups were still a town. Professor Abel had burnt his fingers on the ladle twice, and he saw that he would have to help himself. He fetched a lump of clay from the brook behind the garden and moulded an eighth cup, with a handle, for his own use only.

![Figure 5. The eighth cup, and a ring of clay.](figs/07-en.svg)

When he set it down among the others the clay was still soft, and Alice had learned at the station what one may do with soft things. She pressed the bottom up a little, and then a little more. "There is a ring in this cup," she said. The professor held his coffee ready and saw no ring. How can a clay cup become a ring, if nobody may tear the clay or glue it?
