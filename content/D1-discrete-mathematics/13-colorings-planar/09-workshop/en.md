---
title: The Bet in the Shed
form: 2
quote: "Please shut the door behind you, as soon as there is one again."
by: "Note on the painter's shed"
---

On Monday morning you stood in front of the shed with a clean brush in your hand. The door was still missing, because it is a footbridge now, and so one could see everything from outside. The painter had laid a board over two empty buckets. On it lay a map with eight islands, a roll of wrapping paper, and a bowl of dried peas that had been in water since the evening before.

"First the bet," he said. "Then the paper. The peas last, they have to get soft."

Alice and Oliver were sitting on the violet and the green bucket. Euclid was sitting next to the peas. All that they did that day is on this page, and you can do it too, on any table and without a drop of paint.

## The laboratory

### First experiment: how to paint badly

You need the two maps in Figure 1, copied on a large sheet, and five kinds of small things in place of the paints. Take beans for red, coins for white, buttons for blue, corks for yellow and paper clips for pink. The rule is the one that Oliver learned in 13.2. You choose the island, but you never choose the bucket. It is always the first one, in the order red, white, blue, yellow, pink, that no neighbour has.

Two buckets are enough for each of the two maps. This time you want to open as many as you can.

1. Warm up on the ring of six. Visit the islands in an order that opens a third bucket.
2. Then take the eight islands. The painter bets that you can open four.

Oliver took the eight islands by the alphabet, A, C, E, F, G, K, L, M. With M he had to open the blue bucket, and there it ended, with three. In 13.2 he had opened four without wanting to. Now that he wanted to, he could not.

Is it a matter of luck? Eight islands can be put in $40320$ orders, and a computer tried them all. Before you look at the table, guess how many of them open four buckets.

| Buckets opened | Orders for the ring of six | Orders for the eight islands |
|---:|---:|---:|
| 2 | 480 | 12810 |
| 3 | 240 | 26880 |
| 4 | 0 | 630 |

So only one order in $64$ wins the bet. If you walk about at random you will need patience. It is better to begin at the end, with a question. The fourth bucket is opened on some island. What must this island see around it at that moment? And what must its neighbours have seen before?

::: {.play #first-bucket}
![Figure 1. The two maps of the painter. Each island is still bare.](figs/01-en.svg)

On paper: the ring has the bridges A-C, C-E, E-F, F-G, G-K and K-A. The eight islands have the seven bridges A-G, G-M, M-C, G-E, E-L, E-K and K-F. Write the order beside the map while you play, so that you can go back a step. An order for each map is at the end of this page.
:::

### Second experiment: the line that comes home

You need a pencil and wrapping paper. Put the pencil down, draw a line that is as wild as you like, and come back to the point where you started without lifting the pencil. The line may cross itself, but it must not run along itself, and it may pass through each point at most twice. Now the paper is cut into patches, and the paper all around is a patch too.

![Figure 2. Oliver's line. It crosses itself eight times.](figs/02-en.svg)

The patches are to be painted. Two patches with a stretch of the line between them must be different. If they only meet at a crossing, they may be alike. Guess two things before you begin. How many buckets does your drawing need? And can you know the number of patches if you count only the crossings?

| Line | Crossings | Patches | Buckets |
|---|---:|---:|---:|
| A plain ring | 0 | 2 | 2 |
| The figure 8 | 1 | 3 | 2 |
| A clover leaf with a field in the middle | 3 | 5 | 2 |
| Oliver's line | 8 | 10 | 2 |

"There are always two more patches than crossings," said Oliver, "and two buckets are always enough." He drew six more lines, each one worse than the last, and it was right each time. Alice wanted to know why.

For the patches the rule of 13.5 is enough. Take the crossings as islands and the stretches between them as bridges. Four ends of stretches meet at each crossing, and each stretch has two ends. So with $c$ crossings there are $2c$ stretches. One can walk along the line to everywhere, so the plan is in one piece, and with $f$ patches

$$c-2c+f=2,\qquad\text{so}\qquad f=c+2$$

(The plain ring has no crossing and so no island. There one simply counts, two.)

For the buckets she used the swap from 13.7. Follow the line with your finger. As soon as the finger comes to a point where it has been before, it has closed a ring that does not cross itself. Take this ring out. What is left is again a line that comes home, so do the same with it, until the line is used up. Now it is cut into rings, and each stretch belongs to exactly one of them.

Begin with a sheet on which every patch is white. Then take the rings one after the other, and for each ring swap red and white in everything that lies inside it.

![Figure 3. A line with one crossing consists of two rings. After the swap for each ring the painting is right.](figs/03-en.svg)

Look at any stretch of the line and at the two patches beside it. When the turn of its own ring comes, one of the two lies inside and the other outside, so just one of them changes. In all the other swaps both change or neither does. At the beginning they were alike, so at the end they are different. That holds for each stretch, and so two buckets are enough for each line that comes home, however wild it is.

![Figure 4. Oliver's line with two paints. On both sides of each stretch the letters are different.](figs/04-en.svg)

Now spoil it. Lift the pencil before you are home, so that an end of the line hangs free inside a patch. The same patch is then on both sides of the last stretch, and no paint in the world can make it different from itself. Or draw a point where three lines meet, as three countries do in an atlas. The three patches around it touch each other in pairs, and they need three buckets. A line that comes home has no such point, for whenever it goes in, it also goes out.

### Third experiment: peas and toothpicks

You need a bowl of dried peas that have been in water for a night, and a box of toothpicks. (Marshmallows are as good, if Oliver is not there.) Stick the peas on the ends of the toothpicks and build a solid that is closed all around and has no dents. There are two rules. Each side has the same number of sticks around it, and at each pea the same number of sticks meet.

How many kinds of such solids are there? The painter knew one, the cube. Oliver thought that there must be hundreds. Make your own guess, and then start with triangles.

With three sticks at each pea you are done after four peas. With four sticks at each pea it takes six peas, and with five sticks it takes twelve peas and half an hour. With six sticks at each pea something strange happens. The triangles lie flat on the table, and one can go on to the edge of the table without ever closing anything. It is the same with squares. Three at a pea make the cube, and four lie flat. With five-sided pieces three at a pea still work, but the thing has twenty peas and sags like an old tent. Pieces with six sides lie flat at once, like the honeycomb.

![Figure 5. What stood on the board at noon. The lighter sticks are at the back.](figs/05-en.svg)

| Sticks around a side | Sticks at a pea | Peas | Sticks | Sides |
|---:|---:|---:|---:|---:|
| 3 | 3 | 4 | 6 | 4 |
| 3 | 4 | 6 | 12 | 8 |
| 3 | 5 | 12 | 30 | 20 |
| 4 | 3 | 8 | 12 | 6 |
| 5 | 3 | 20 | 30 | 12 |

Take the sticks away from the peas in any line and add the sides, and you get $2$. It has to be so. Pull one side wide open, like the hole in the football of 13.5, and lay the solid flat on the table. Then it is a map without crossings, and the side that you opened is the sea.

And why is there no sixth line? Suppose that each side has $p$ sticks around it and that $q$ sticks meet at each pea. Each stick has two ends, and it lies at the edge of two sides. So with $e$ sticks one counts $2e$ at the peas and $2e$ around the sides, and there are $\frac{2e}q$ peas and $\frac{2e}p$ sides. The rule says

$$\frac{2e}q-e+\frac{2e}p=2,\qquad\text{so}\qquad\frac1p+\frac1q=\frac12+\frac1e$$

The two fractions together are more than one half. Both numbers are at least $3$. If both were $4$ or more, the fractions would make one half at most. So one of the numbers is $3$, and then the other is less than $6$, because $\frac13+\frac16$ is exactly one half. That leaves the five lines of the table. Six triangles at a pea are the case where one half comes out, and that is why they lie flat.

At last the peas get their paint. Dip them in the juice of red beets, in blue ink, in saffron for the yellow, and leave some of them white, but do not eat them afterwards. Two peas on the same stick must be different. Each of the solids can be laid flat, so by 13.7 five paints are enough for each of them. Which one needs the most? Alice looked at the solid with twelve peas. Each pea there has five neighbours, and these five stand in a ring. An odd ring needs three paints, and the pea in the middle needs a fourth.

![Figure 6. Two of the solids laid flat and painted, with six peas and with twelve. The letters are the paints.](figs/06-en.svg)

The solid with twelve peas needs four paints, and four do it. With three paints one can do the solid with six peas and also the large one with twenty. In the cube one goes from pea to pea around squares, always in even rings, and two are enough. The smallest one needs four, because its four peas are all joined.

In the afternoon one pea was missing from the solid with twenty. Euclid was washing his paws.

## Puzzles

1. Seven clubs want to meet in the back room of the café. They sit in a ring, and each club shares a member with the one before it and the one after it. No evening is long enough for two meetings of the same person. How many evenings are needed, if the room is large enough for three clubs at once?
2. One island has nine bridges, and they lead to nine small islands that have no other bridge. What does the limit $\Delta+1$ say? How many buckets does the rule of the first free bucket open in the worst order?
3. A garden has $5$ rows of $5$ square slabs. A snail wants to visit each slab exactly once, always go over an edge to the next slab, and end beside the slab where it began, so that it can crawl home. Can it do that? And in a garden with $4$ rows of $5$?
4. A map in one piece has twelve islands, and each has exactly four bridges. The painter has bought five buckets, just in case. Which one can he take back before he starts?
5. A plan in one piece without crossings has three bridges at each island. Each water, the sea included, has either four or six bridges around it. How many waters with four are there? (Nobody tells you how many islands there are.)
6. Eight islands, and each of them has a bridge to six others. Can one draw the map without a crossing?
7. Oliver draws five straight lines right across a sheet of paper, from edge to edge, as they come. How many paints do the patches need, if two patches with a stretch of line between them must be different?
8. Ten rowing teams, each against each, each team at most once a day. How many days does it take? Put nine cups on the plate and the teapot, team $10$, in the middle, with cup $1$ at the top. Who rows against team $4$ on the first day?
9. "With seven islands I could not have made that bet," says the painter. "Not on a map without a ring." Is he right?

::: {.answers}
**Answers.**

1. Three. The ring is odd, so two evenings fail. With three it works: red, white, red, white, red, white, blue. On no evening are there more than three clubs.
2. The limit says ten. The rule never opens more than two. A small island has only one neighbour, so at most one bucket is blocked, and it becomes red or white. The large island is red if it comes first. Otherwise the small ones before it had no painted neighbour and are all red, and it becomes white.
3. Paint the slabs red and white like a chessboard. Each step changes the paint. A round trip over $25$ slabs would be an odd ring, and a map with a two-colouring has none. So it cannot be done. With $4\cdot5=20$ slabs it works: up the first column, and back in long bends through the other rows.
4. The pink one. The map is no odd ring, since each island has four bridges. The islands are not all joined either, because then each of the twelve would have eleven bridges. So by the theorem of Brooks four buckets are enough.
5. Six, always. Let there be $v$ islands. Then there are $\frac{3v}2$ bridges and $2+\frac v2$ waters. With $a$ waters of four bridges and $b$ of six we have $4a+6b=3v$ and $a+b=2+\frac v2$. Six times the second line is $6a+6b=12+3v$. Take the first line away, and $2a=12$ is left. For the corners and edges of the cube $b$ is $0$.
6. No. There are $8\cdot6:2=24$ bridges, and without crossings at most $3\cdot8-6=18$ are possible.
7. Two. Draw the lines one after the other, and for each new line swap the two paints on one side of it. It is the same reason as for the line that comes home.
8. Nine days, for $45$ races with five on each day. The cups that row straight across are 2-9, 3-8, 4-7 and 5-6. So team $4$ rows against team $7$, and the teapot against team $1$.
9. He is right. Think back from the island that opens the yellow bucket. It has a red, a white and a blue neighbour. The white one had a red neighbour before. The blue one had a red one and a white one, and this white one had a red one again. If two of all these were the same island, there would be a ring in the map. So they are $1+1+2+4=8$ different islands.

*The painter's bet.* For the ring of six take for example the order A, F, G, C, E, K. A and F become red, G and C become white, and E stands between a white and a red one and opens the blue bucket. For the eight islands take the order A, C, F, L, M, K, E, G. The first four are the ends of the map, and they all become red. M and K each have a red neighbour and become white. E has a red one and a white one and becomes blue. And G sees red at A, white at M and blue at E. So it opens the yellow bucket, and the bet is won.
:::

## The notebook of the chapter

When it got too dark for peas, Alice wrote the whole chapter on the back of the wrapping paper.

| Tale | The question | What settles it | Take care |
|---|---|---|---|
| The exams | How few mornings? | A plan, and a reason why fewer fail | A plan alone proves only half |
| The first free bucket | Can one get stuck? | $\chi\le\Delta+1$, in any order | The order decides about the bill |
| Red and white | Are two enough? | Yes, if there is no odd ring | No triangle is not enough |
| One colour saved | Can the last bucket stay in the shop? | Paint from far to near, $\chi\le\Delta$ | Odd rings, and all joined to all |
| Islands, bridges, waters | How many waters? | $v-e+f=2$ | Count the sea, and only one piece |
| Houses and wells | Do nine paths fit? | $20$ sides needed, $18$ there | The limits forbid, they do not promise |
| Five buckets | Are five enough for all maps? | An island in the pocket, and a fence | That four are enough we took on trust |
| Paint the bridges | How many days for the races? | $\Delta$ or $\Delta+1$, and the cake plate | An odd number of teams needs one day more |

She drew a line under it and wrote what the tales have in common. *A plan shows that a number is enough. That a smaller one is too small needs a reason that holds for all plans at once.*

::: {.verse}
**What the Painter Asked**

| He never once told us which colour was best.
| He shut one more bucket and painted the rest.
| A plan with four buckets shows four are enough,
| And why three are too few is the difficult stuff.
|
| So look for a ring that is odd, or a wall,
| Or count all the sides, and compare, that is all.
| And if there's a reason no fewer will do,
| Then shut all the others, and paint the town new.
:::

## The next door

In the evening the milk boat brought six travellers whom the fog had kept on the outer islands, and Professor Abel invited them all to supper. Some of them had met before, and others had not. While the soup was getting warm, he drew six dots on what was left of the wrapping paper and asked the painter for two pencils. Between two people who had met before he drew a red line, and between two who had not he drew a dashed blue one.

"And which two lines must be different?" asked Oliver.

"None," said the professor. "This time nobody chooses the colours. The guests bring them along."

Oliver was sure that this would be a muddle. The professor put the pencils down beside the soup spoons. "With enough colours one can keep every pair in order," he said. "With two colours, does order come by itself?"

![Figure 7. The table for six, before the guests sit down. Most of the lines are still missing.](figs/07-en.svg)
