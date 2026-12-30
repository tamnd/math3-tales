---
title: The Workshop in the Last Kitchen
form: 2
---

The house at $1.41421\ldots$ turned out to have a kitchen with a large table, and tea that had been kept warm for eleven years. While Baire was explaining to his hosts why he was late, the others looked for things to try. They found paper, scissors, a needle, a reel of thread and a cup. Everything on this page can be done with them.

## The laboratory

### 1. Six threads and one place to hide

This is the game of tale 11.4, and you are Baire. The geographers lay a thread across a disc of the map, with a radius of $40$ centimetres. You answer with a smaller disc inside. No point of it may lie on the thread, not even a point of its edge, and it must not touch the dashed edge of the old disc. Then the next thread comes, laid across your new disc. The centre of the new disc is half a radius from the old centre. You choose the direction and the size.

::: {.play #six-threads}
![](figs/01-en.svg)

**Can you get past six threads without being caught?** Say first which of the two sizes you would take, and why.

On paper it goes like this. Draw a circle with a radius of $8$ cm. Lay a real thread across it, and draw a new circle with its centre $4$ cm from the old one. If it is safe, call it the old circle, turn the thread as you like, and go on. A radius of $8$, $2$ and $\frac12$ cm is as far as a pencil will go.
:::

This is the list of all six threads. Read it after your game.

| Thread | How it lies | Safe with 1/4 | Safe with 1/2 |
|---:|---|---|---|
| 1 | upright, through the centre | left, right | nothing |
| 2 | flat, through the centre | up, down | nothing |
| 3 | slanting, through the centre | all four | nothing |
| 4 | upright, half a radius to the right | left, up, down | nothing |
| 5 | slanting, above the centre on the right | left, down | nothing |
| 6 | flat, a quarter of a radius below | up | nothing |

The disc of half the size is too greedy. Its centre is half a radius from the old centre, and half a radius more takes it exactly to the old edge. The small one has room on this side. For each straight thread, at least one of the four directions is safe with it. The third thread is the friendly one: it runs between the directions, and wherever you go, you are more than a quarter of a radius away.

After six threads your disc has the radius $40/4^6\approx0.0098$ cm. It is a speck, but the geographers have gained nothing, because on their next map it is a disc like the first. The game goes on for ever, and the plane is complete. So the centres arrive at a place that is on none of the threads.

### 2. A dial on a cup

Lay a sheet of paper across the table, the long side towards you. Along the upper edge draw a straight road and mark posts on it, $0$ at the left end and then every $3$ cm, up to post $9$. Prick a needle into the paper $3$ cm below post $0$ and tie a thread to it. Now draw a quarter of a circle with the radius $3$ cm around the needle, from post $0$ to the right. A cup of the right size helps. This is your dial.

Pull the thread straight from the needle to post $1$, and mark where it crosses the dial. Do the same for the other posts. Before you begin, guess how much room will be left on the dial behind post $9$, for all the posts of the endless road that no longer fit on your table.

![Figure 1. The thread from the needle to the posts. Behind the mark of post 9 there are still infinitely many posts to come.](figs/02-en.svg)

| Post | 1 | 2 | 3 | 5 | 9 | 100 |
|---|---:|---:|---:|---:|---:|---:|
| angle | 45° | 63.4° | 71.6° | 78.7° | 83.7° | 89.4° |
| room left on the dial | 23.6 mm | 13.9 mm | 9.7 mm | 5.9 mm | 3.3 mm | 0.3 mm |

The whole dial is $47$ mm long. The first post takes half of it, and all posts from $9$ on, a road without an end, have to share the last $3.3$ mm. On the dial the walk $1,2,3,\ldots$ is a Cauchy walk. Its end is the mark at $90^\circ$, where the thread runs along beside the road and meets no house. If you add this one point to the dial and one at the other end, the road is complete with the ruler of the dial, but it is another land, since it has two more places.

### 3. Cut the ticket of a sheet of paper

Take a sheet of A4 paper, $297$ by $210$ millimetres. Cut off the largest square that you can get. From the rest, again cut the largest square, as many times as it goes, and then go on with the new rest. Count the squares of each size. This is the ticket machine of tale 11.3, made of scissors.

The makers of this paper wanted a sheet that keeps its shape when it is cut in half, and for this the long side must be $\sqrt2$ times the short one. So here is a question before you cut: will the scissors ever finish?

![Figure 2. The squares in a sheet of A4 paper. The four smallest are too small for a number.](figs/03-en.svg)

| Side of the square | 210 mm | 87 mm | 36 mm | 15 mm | 6 mm | 3 mm |
|---|---:|---:|---:|---:|---:|---:|
| How many | 1 | 2 | 2 | 2 | 2 | 2 |

They finish, at least in arithmetic. $297/210$ is the fraction $\frac{99}{70}$, and the ticket of a fraction stops. Its number is $1$ and then $2,2,2,2,2$. The house in whose kitchen we are has the ticket $2,2,2,\ldots$ without an end, after the whole kilometre. The sheet has the same first six numbers, and so it comes near to the shape that its makers wanted. On a sheet $210$ mm wide it is wrong by less than two hundredths of a millimetre. With real scissors you will lose count at the squares of $6$ mm or before. That is your hand and not the number.

## Puzzles

1. The walk $1,\ 6,\ 31,\ 156,\ 781,\ldots$ adds $5$, then $25$, then $125$, and so on. On the usual chart it runs away for ever. Is it a Cauchy walk on the chart for $5$? If so, does it arrive in the Kingdom of Fractions? Multiply each stop by $4$ and add $1$.
2. Measure the way from $\frac12$ to $\frac1{10}$ with the climbing ruler of tale 11.1.
3. Oliver wants a list of open doors on the road $\mathbb R$ that lets in exactly the places from $0$ to $1$, both ends included. Then he wants one that lets in only the two places $0$ and $1$. Help him.
4. Which place between $0$ and $1$ has the ticket $3,7$? And which one has the ticket $1,1,1,\ldots$ without an end?
5. Which of these sets on the road are nowhere dense, and which are meagre: the whole numbers, all fractions whose lower number is at most $100$, all fractions, the piece from $0$ to $0.001$?
6. Can a list of straight lines cover the whole plane? Can one cover it with lines if the lines need not form a list?
7. The whole numbers with the usual ruler are complete, because a Cauchy walk stays in one house in the end. And they are a list of points. Oliver says that this contradicts Baire's theorem. Does it?
8. How many uniform structures are there on three houses?
9. The machine $\sqrt x$ works on the road from $0$ to $1$ with both ends. At $0$ its graph is as steep as a wall. Is it uniformly continuous? Use that $|\sqrt x-\sqrt y|^2\le|x-y|$.

::: {.answers}
**Answers.**

1. Yes, from stop to stop the difference has one more factor $5$. Four times a stop plus $1$ is $5,25,125,625,3125,\ldots$, and on this chart that comes near to $0$. So the walk comes near to the house $x$ with $4x+1=0$. It arrives at $-\frac14$.
2. The pole at $\frac12$ has the height $4$, the one at $\frac1{10}$ the height $1/0.09\approx11.11$. The way is $0.4+7.11=7.51$ kilometres.
3. Door $n$ lets in all places from $-\frac1n$ to $1+\frac1n$, without these ends. For the second wish, door $n$ lets in who is nearer than $\frac1n$ to $0$ or to $1$. Both sets are closed, and each closed set of a metric space has such a list.
4. The first is $1/(3+\frac17)=\frac7{22}$. For the second, taking away the first number gives the same ticket again, so $\frac1x=1+x$, and $x=\frac{\sqrt5-1}2\approx0.618$.
5. The whole numbers and the fractions with lower numbers up to $100$ are nowhere dense, because in each interval there is a smaller one without them. They are also meagre. The set of all fractions is meagre and not nowhere dense. The small piece is neither: it contains an interval, and the road is complete.
6. No. Each line is nowhere dense, the plane is complete, and so a list of lines leaves places over in each disc. Without a list it is possible: take all upright lines.
7. No. In this land the house $5$ is an open set by itself, since no other house is nearer than $1$. So a single point is not nowhere dense here. The theorem speaks of lists of nowhere dense sets.
8. Five, as many as there are ways to put three houses into blocks: all together, all alone, or two together and one alone in three ways.
9. Yes. If the results shall be nearer than $\varepsilon$, it is enough that the places are nearer than $\varepsilon^2$, wherever they are. One strip works for the whole road, wall or not.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Will the walk arrive? | If it is a Cauchy walk and the land is complete | Steps that become shorter are not enough |
| To what does completeness belong? | To the ruler, or to the strips | The open sets do not know it |
| What does the shape know? | Whether there is some complete ruler: completely metrizable | One bad ruler proves nothing |
| Which parts of a complete land have a complete ruler? | The $G_\delta$ sets, with a list of open doors | The fractions are not one |
| Which lands have a catalogue and a complete ruler? | The Polish spaces. Each one that is not empty is an image of the tree of tickets | The tree is complete and not compact |
| Can a list of thin sets fill a land? | No, if the land is complete, or locally compact and Hausdorff | Thin does not mean short |
| What is left without a ruler? | Strips along the diagonal: uniform spaces | The third rule needs a half for each strip |

::: {.verse}
**The Guest Who Got There**

| He walked towards a house of air
|     With steps that shrank and shrank.
| The fractions stood both here and there.
|     The place he sought was blank.
|
| So then the post made him a door.
|     The walk was its address.
| He's drinking tea, and asks for more.
|     The road was long, I guess.
|
| But ask, before you leave the gate,
|     Which ruler you must use.
| For on the dial you'll walk till late
|     And only spoil your shoes.
:::

## The next door

On the kitchen wall hung a card from a certain Mr Ascoli, who kept a library. It did not lend books, he wrote, but machines, the kind that turns a number into a number, and he had more of them than he could put in order. Baire was asked to look at a row in which something had gone wrong.

The first machine of the row gives back the number $x$ that one puts in. The second gives $x^2$, the third $x^3$, and so on, always for $x$ from $0$ to $1$. Oliver wrote down what they do.

| $x$ | machine 1 | machine 10 | machine 100 | machine 1000 |
|---:|---:|---:|---:|---:|
| 0.5 | 0.5 | 0.001 | 0.000 | 0.000 |
| 0.9 | 0.9 | 0.349 | 0.000 | 0.000 |
| 0.99 | 0.99 | 0.904 | 0.366 | 0.000 |
| 1 | 1 | 1 | 1 | 1 |

Look along a row of the table. At each place the results are a walk, and each of these walks arrives. For $x=1$ it arrives at $1$, and for all others at $0$, even if one has to wait a long time beside the $1$. So the row of machines leads to a last machine. It says $0$ for every number except $1$, and there it says $1$.

![Figure 3. Machines 1, 2, 5, 20 and 100. In the end there is only a point at the height 1 and the floor.](figs/04-en.svg)

None of the machines has a jump. One can draw each graph without lifting the pencil. And no place has lost its walk. Alice held the card against the window, as if the answer might be on the back. If each machine in a row is smooth, why can the last one have a jump?
