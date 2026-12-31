---
title: The Bench under the Stairs
form: 2
quote: "Whoever eats a corner of the building must say so before the measuring begins."
by: "Notice above the bowl of grapes"
---

The bench in the cupboard under the stairs is as wide as one person and a half. On it lie three wooden plates with pins, a bowl of grapes, a box of toothpicks and a jar of coins. The map clerk is out, and the cat has been told to keep off the plates. A map here is what it was in the whole chapter: dots, and lines between them, and it does not matter where the dots stand. Sit down and use your hands.

## The laboratory

### 1. The pins that change places

On the bench a pattern is painted: six dots in a ring, and one more line from the top dot to the bottom one. The three plates have six pins and seven rubber threads each. Two pins at a time may change places, and their threads go with them. A plate is finished when all seven threads lie on the seven lines of the pattern.

::: {.play #moving-pins}
![Figure 1. The pattern, and the three plates as they begin.](figs/01-en.svg)

**Which of the three plates can never be finished?** Say your guess first, by looking at how the plates begin.

On paper it goes like this. Draw the pattern as large as a dinner plate. Write the numbers $1$ to $6$ on six coins and lay them on the dots, $1$ at the top and the others clockwise. Then choose one of the lists. A thread like $13$ is good if the coins $1$ and $3$ lie at the two ends of a line of the pattern. Count the good threads, let two coins change places, and count again.

| Plate | Its seven threads |
|---|---|
| I | $13,15,25,26,34,45,46$ |
| II | $12,14,16,23,24,35,56$ |
| III | $13,14,23,24,26,35,56$ |

On a screen, choose a plate and press two pins that shall change places. The good threads are counted for you.
:::

This is what comes out. Read it after your guess.

| Plate | Good threads at the start | Good threads at best | Exchanges needed for that |
|---|---:|---:|---:|
| I | 2 | 7 | 3 |
| II | 5 | **6** | 2 |
| III | 3 | 7 | 3 |

The plate that begins best is the one that is never finished. If you lay the pins of plate I clockwise from the top as $4,3,1,5,2,6$, or those of plate III as $2,4,1,3,5,6$, all seven threads are good. On plate II one thread is always left over. A computer has tried all $720$ places of its pins, but one look at the list gives the reason. The threads $12$, $14$ and $24$ form a triangle, and moving pins cannot open it. In the pattern there is no triangle: go round the ring and colour the dots red, white, red, white, and each of the seven lines has a red and a white end. Three dots that are all joined to each other would need three colours.

All three plates have six dots, seven lines and the degrees $3,3,2,2,2,2$. So those numbers say nothing here, and one has to look for something else, like the triangle.

### 2. A house of grapes

You need a bowl of grapes and a box of toothpicks. A grape is a dot, and a toothpick is a line. Build something in which **each grape holds exactly three toothpicks**, and no toothpick has a free end. For which numbers of grapes does it work? Try $4,5,6,7$ and $8$, and guess before you build.

![Figure 2. One corner of a house. Each grape is to hold three toothpicks.](figs/02-en.svg)

Read on after your guess. Each toothpick has two ends, and each end is in a grape. If there are $n$ grapes, there are $3n$ ends, and the number of toothpicks is half of that.

| Grapes | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|
| Ends | 12 | 15 | 18 | 21 | 24 |
| Toothpicks | 6 | none fits | 9 | none fits | 12 |

With five and with seven grapes one end is always left over, as the handshake lemma of Chapter 9.3 says. Four grapes make a pyramid, six a tent with three sides, and eight a cube. Any larger even number works too: put two equal rings above each other and join them by upright toothpicks.

Now take six grapes again, three green ones and three dark ones. Join each green one to each dark one. This is the map $K_{3,3}$ from Chapter 9.4, and each grape holds three toothpicks. Build it.

It cannot be built, and this time the reason is not a number. Hold the three dark grapes still. A green grape has the same distance from all three, one toothpick. If the three do not stand in one straight line, there is one point in their plane that has the same distance from all three. Put an upright line through this point. All places with equal distances to the three grapes lie on it. Go up along it, and the distance grows. Go down, and it grows too. So one toothpick fits in at most two places, one above and one below. (If the three stand in a straight line, there is no place at all.) The third green grape finds no room. If you take threads of different lengths, it works at once.

![Figure 3. The three dark grapes and the two places for a green one. The dashed line holds all points with equal distances to the three.](figs/03-en.svg)

So hands do find out something that no table says. The table knows who is joined to whom, and nothing about lengths. All toothpicks have the same length, and that is no question about a graph any more.

### 3. Heaps of coins

Lay out some heaps of coins. Each heap is an island, and its height says how many bridges the island has. Is there a map with these numbers, with at most one bridge between two islands? In Chapter 9.3 this was decided with cards. Here is the game with coins, and it builds the map as well.

Take the highest heap away. If it had $k$ coins, take one coin from each of $k$ other heaps, and write down a bridge to each of them. Then begin again with what is left. You have won if all coins are gone. You are stuck if there are fewer than $k$ other heaps with coins.

Which $k$ heaps should give the coin, the highest ones or the lowest ones? It seems friendly to clear the small heaps first. Try both with the heaps $2,2,1,1$.

Read on when you have played. If the lowest give, the two small heaps vanish, and a heap of two coins stands alone. If the highest give, everything comes out, and the bridges form a path of four islands. So the friendly way is stuck although a map exists. With the highest heaps the game never deceives you, and that is what Chapter 9.3 has shown.

![Figure 4. The same four heaps, twice. Above the highest heaps give, below the lowest ones. The number over an arrow says how many bridges are drawn in this step.](figs/04-en.svg)

Try these as well:

| Heaps | How it ends | What that means |
|---|---|---|
| $4,3,3,3,3$ | all coins gone | there is such a map |
| $5,5,3,2,2,1$ | stuck at $4,2,1,1,0$ | there is none |
| $3,3,3,3,3$ | one coin is left | there is none, as with the five grapes |

The second row can be seen without a game. Among six islands, one with five bridges is joined to all the others. There are two such islands, so each of the other four has at least two bridges, and none can have one.

## Puzzles

The first ones are quick. For the last one take a board and four pieces.

1. Look at the capital letters E, F, H, T, X and Y. Put a dot at each end of a stroke and at each place where strokes meet or turn. Then each letter is a graph. Which two letters are the same graph?
2. Mice have eaten a table of zeros and ones. It belonged to a simple graph with the dots $a,b,c,d,e$. Only the sums of the rows are left: $4,2,2,1,1$. Write the table again.
3. The diagonal of $A^2$ adds up to $14$. How many lines has the graph? For another simple graph somebody says that the diagonal of $A^3$ adds up to $10$. What do you think of that?
4. The ends of each line of a graph are to wear hats of different colours, and there are two colours. The graph is simple and has ten dots. How many lines can it have at most?
5. A ring of five dots has the shape of its own complement. There is one more kind of graph with five dots that can do this. Find it. Begin with a triangle.
6. Four dots are given, and three lines are to be drawn. How many kinds of graphs are there, if graphs of the same shape count as one kind? How many graphs with names on the dots belong to each kind?
7. Six people come to a dinner in three pairs, and one of the pairs is Alice and Oliver. Some people shake hands, but nobody does so with the person he came with, and no two people do it twice. Then Oliver asks the five others how many hands they have shaken. He hears five different numbers. How many hands has Alice shaken?
8. On a board with three rows of three squares stand two white knights at the top, on $1$ and $3$, and two black ones at the bottom, on $7$ and $9$. A knight goes two squares straight on and one to the side, to an empty square. Can white and black change places? How many moves does it take? And can the white ones reach $1$ and $9$ while the black ones stand on $3$ and $7$?

![Figure 5. The board of puzzle 8, and the two jumps from square 1.](figs/05-en.svg)

::: {.answers}
**Answers.**

1. T and Y. Both have one dot in the middle that is joined to three ends. The others have the degrees $3,2,2,1,1,1$ for E, $3,2,1,1,1$ for F, $3,3,1,1,1,1$ for H and $4,1,1,1,1$ for X. All of them differ.
2. Dot $a$ has degree $4$, so it is joined to all others. With that $d$ and $e$ are complete, and $b$ and $c$ need one more line each. It can only be $bc$. The rows are $01111$, $10100$, $11000$, $10000$, $10000$.
3. The diagonal of $A^2$ holds the degrees, and they add up to twice the number of lines. So there are $7$. The diagonal of $A^3$ adds up to six times the number of triangles. The number $10$ is not a multiple of $6$, so somebody has miscalculated.
4. It can have $25$. Each line goes from a red hat to a white one. With $5$ red and $5$ white hats there are at most $5\cdot5=25$ lines, with $4$ and $6$ at most $4\cdot6=24$, then $3\cdot7=21$, $2\cdot8=16$, $1\cdot9=9$ and $0\cdot10=0$. The graph $K_{5,5}$ has all $25$.
5. A triangle $1,2,3$ with one more dot at $1$ and another at $2$, so $12,13,23,14,25$. The missing lines are $15,24,34,35,45$. They make the triangle $3,4,5$, with $2$ hanging at $4$ and $1$ hanging at $5$.
6. Three kinds. A triangle with a dot alone: $4$ graphs, one for each lonely dot. A star: $4$ graphs, one for each middle. A path: $12$, for four names have $24$ orders, and each path is read from both ends. Together they are $20$, and that is the number of ways to choose three of the six pairs.
7. Two. Nobody can shake more than four hands, so the five numbers are $0,1,2,3,4$. The one with $4$ shook hands with all except the person he came with. So everybody else has at least $1$, and the one with $0$ is his partner. Let these two go home, and each of the others has one handshake less. If Oliver asked again now, he would hear $0,1,2$ from the other three. In the same way $2$ and $0$ are a pair, and they go too. Alice is left, with $0$ now and $2$ before.
8. Draw the graph of the jumps, as in Figure 6. It is a ring, $1,6,7,2,9,4,3,8$ and back to $1$, and the middle square $5$ stands alone. On a ring nobody can pass anybody, so the order round the ring stays white, black, black, white. That leaves one way to change places: each knight ends on the square opposite to its own on the ring, and this is four jumps away in both directions. So it takes at least $16$ moves. With $16$ it works, if all go round the same way and take turns. The last question has the answer no. On the ring the squares $1,7,9,3$ would then hold white, black, white, black. The two white ones would no longer be next to each other, and that order never arises.

![Figure 6. The ring of the jumps with the knights on it: at the start, after 16 moves, and in the order that never arises. The empty squares are pale.](figs/06-en.svg)
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What stays on the map? | Dots, and who is joined to whom | Lengths, places and names of streets are gone |
| How many lines are possible? | In a simple graph at most $n(n-1)/2$ | With two bridges between the same dots it is no simple graph |
| What do the degrees add up to? | Twice the number of lines | An even sum alone does not prove that there is a map |
| Which graphs should one know? | $K_n$, $K_{p,q}$, ring, path, star, cube | A ring needs at least three dots |
| What does the complement say? | It has the lines that are missing | The dots stay the same |
| Are two maps the same? | Yes, if a pairing takes lines to lines and gaps to gaps | Equal numbers do not prove it, one different number refutes it |
| How does one keep a map? | As a table or as lists of neighbours | Many dots with few lines: lists |

::: {.verse}
**What the Map Leaves Out**

| It has no miles, it has no north,
|     It has no sea, no shore.
| A line runs back, a line runs forth
|     Between two dots, no more.
|
| Count all the ends, and you will find
|     Two ends for every line.
| Move all the pins, and never mind:
|     It is the same design.
|
| And if you say two maps are one,
|     Then pair them dot by dot.
| If one count differs, you are done:
|     You know that they are not.
:::

## The next door

In the evening the map clerk came back, counted the grapes and said nothing. She put the plates on their shelf and wrote the last line into her register. Now the cupboard told how a map is drawn, counted, compared and kept.

The cat Euclid had slept enough. He jumped from the bench, went out by the window in the door and was gone. Alice took the map of the town, set her finger on the dot of the town hall and tried to guess his way. From there a line led to the next dot, and from that one another line. She could go round in a ring, she could come to the same dot three times, and she could run into a corner where only the way back was left.

The knights on their little board had shown it already: eight squares hang together, and the ninth cannot be reached at all. Could that happen with islands too? Suppose one bridge is closed tomorrow. Is there still a way home from everywhere? The map is finished. Where can one go on it?
