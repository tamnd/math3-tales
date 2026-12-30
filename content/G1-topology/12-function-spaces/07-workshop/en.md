---
title: The Workbench on the Train
form: 2
quote: "Press me flat wherever you like. I was just leaving."
by: "The wrinkle in the towel"
---

Inside the brown paper there was a workbench that fitted on two knees. It unfolded with a click just as the lamps went on and the tunnel swallowed the train. On it stood rows of brass machines, each as small as a thimble and each with a crank that one had to turn with a fingernail. Beside them lay a strip of glass, a tea towel and a pad of squared paper. Ascoli had written on the lid that nothing here could be broken, and that the visitors should please try. The cat Euclid slept on. So let us try.

## The laboratory

### 1. The glass strip

Each row on the little bench has a limit, and the strip of glass lies over the limit. It reaches $0.1$ above it and $0.1$ below it. A machine fits under the glass if all its answers lie there, for all inputs at once. There are four rows:

- the machines $\frac xn$, with inputs from $0$ to $1$;
- the powers $x^n$, with inputs from $0$ to $1$; at the input $1$ their limit is $1$, so there the glass lies round $1$;
- the same powers, with inputs only from $0$ to $0.9$;
- the mountain of Tale 12.4, with its top of height $1$ at $\frac1n$ and with the answer $0$ from $\frac2n$ on.

All of them come to rest at each single input. That alone does not bring a row under the glass.

::: {.play #machine-row}
![](figs/01-en.svg)

**Which of the four rows come under the glass, and from which machine on?** Say your guess aloud, choose a row, and turn up the number $n$. The orange dot is a single input that you can move.

On paper it goes like this. Draw a square of ten by ten small squares for each row, with the inputs to the right and the answers upwards. Draw the machines with $n=1$, $2$, $5$ and $10$. Then cut a strip of paper that is two small squares high, and lay its middle on the limit. What still looks out?
:::

This is what comes out. Read it after your guess.

| Row | Miss at the input 0.5 for n = 1, 2, 5, 10, 40 | Largest miss of machine n | Under the glass |
|---|---|---|---|
| $\frac xn$ | 0.5, 0.25, 0.1, 0.05, 0.0125 | $\frac1n$ | from machine 10 on |
| $x^n$ | 0.5, 0.25, 0.031, 0.001, almost 0 | none is the largest, they come as near to 1 as you like | never |
| $x^n$ up to 0.9 | the same | $0.9^n$ | from machine 22 on |
| mountain | 0.5, 1, 0, 0, 0 | 1 | never |

At the input $0.5$ machine $2$ of the mountain is the worst of all, because its top stands just there. From machine $4$ on the mountain does not miss there at all, and no other row can say that. And still it never comes under the glass. The powers are saved if one cuts the last tenth off their road. The inputs close to $1$ had held them up: the nearer an input is to $1$, the longer one waits until the answers there are small.

### 2. The wrinkle in the towel

You need a towel at least $65$ centimetres long, a table and two spoons. Spread the towel out flat. The spoons only mark two places and lie beside the towel, one at the left end and the other $45$ centimetres further on. Now make a wrinkle near the left spoon, about as high as your thumb is wide, $2$ centimetres, and push it to the right with the edge of your hand, $10$ centimetres each time. Watch one place first, for example the place $30$ centimetres from the left spoon. Then watch everything between the spoons.

![Figure 1. The towel from the side, after 1, 3 and 5 pushes. The spoons lie in front of it on the table. The wrinkle does not get smaller, it only goes away.](figs/02-en.svg)

| Pushes | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Height at the place 30 cm | 0 | 0 | 2 | 0 | 0 | 0 |
| Greatest height between the spoons | 2 | 2 | 2 | 2 | 0 | 0 |
| Greatest height on the whole towel | 2 | 2 | 2 | 2 | 2 | 2 |

Your towel has an end, and there the wrinkle drops over the edge of the table. Think of a towel without an end. Then each place becomes flat, and each stretch between two spoons becomes flat too, only later. The whole towel never does. These are the three inspectors of Tale 12.3. The first asks for single places, the second for compact stretches, the third for everything at once, and only the third will send your towel back.

### 3. Four words on the telephone

This one is for two people, squared paper and two pencils. Each of you marks a piece of paper that is four squares wide and eight squares high, and a starting corner in the middle of its left side. You draw a secret line from the starting corner to the right side, in one sweep. It may be as crooked as you like, but it obeys Ascoli's second rule in this strict form: it is never steeper than the diagonal of a square.

Now look at the four upright lines after the start. On each of them take the corner that is nearest to your line, and if two are equally near, the upper one. From one upright line to the next this corner goes one square up, stays level, or goes one square down, as in Tale 12.5. So there are only three words, "up", "level" and "down". Say one of them for each step, four in all, and nothing else. The other one draws a zigzag from them. How far apart can your line and the zigzag be?

![Figure 2. On the left a line that keeps the rule, and the zigzag from the words "up, up, level, down". On the right a line that breaks the rule. Its words are "level, level, level, level".](figs/03-en.svg)

Lay the two papers over each other and hold them against the window. The gap is never more than one square. On the upright lines it is at most half a square, because the nearest corner is never further away. In between, take a step in which the zigzag goes up. It goes up as steeply as the rule allows, so your line can only fall behind it or keep up. The gap therefore moves from its value at the first upright line to its value at the next, and stays within half a square. Going down is the same. If the zigzag stays level, your line can leave it by another half square and must then turn back.

There are $3\cdot3\cdot3\cdot3=81$ messages. So $81$ zigzags are near to all the infinitely many lines that keep the rule, and with smaller squares they are as near as one likes. This is the heart of Ascoli's theorem. Then play a second round in which steep lines are allowed. Now a line can shoot up between two upright lines and be back in time, and the telephone hears nothing of it.

## Puzzles

The first ones are easy. The last one is a small proof.

1. Write the capital letters C, I, O, T, X and Y with a thin pen and without little feet. Which of them are the same place, if one may bend but not tear or glue?
2. How far must one go in the row $\frac xn$, so that it misses its limit by no more than $0.02$, for all inputs from $0$ to $1$? For all from $0$ to $8$? And for the whole endless road?
3. Machine $n$ answers $0$ for inputs below $\frac12$ and $\frac1n$ from $\frac12$ on. So each machine has a jump. What is the limit, and does the row converge uniformly? Does this contradict the three planks of Tale 12.2?
4. Machine $n$ answers $1-nx$ as long as this is positive, and $0$ after that. The inputs run from $0$ to $1$. What is the limit? Show without any calculation that the row does not converge uniformly.
5. How many continuous machines take the inputs from $0$ to $1$ and answer only $0$ or $1$? How many are there if the inputs are only the fractions from $0$ to $1$?
6. Which of these families of machines on the inputs from $0$ to $1$ fit into Ascoli's suitcase, and which rule do the others break? (a) All $x+c$, with any number $c$. (b) All $cx$, with $c$ from $0$ to $1$. (c) The row $x$, $2x$, $3x$ and so on.
7. The machines $x^n(1-x)$ have inputs from $0$ to $1$. Show that machine $n$ never answers more than $\frac{1}{n+1}$. So this row converges uniformly, although $x^n$ alone does not. Hint: each of the $n+1$ parts of $1+x+x^2+\dots+x^n$ is at least $x^n$. What comes out if you multiply the whole sum by $1-x$?
8. Machine $n$ is $\left(x+\frac1n\right)^2$, for all inputs on the endless road. What is the limit? Is the convergence uniform on the whole road? Is it uniform on the stretch from $0$ to $10$?
9. The continuous machines $f_n$ converge uniformly to $f$, and the inputs $x_n$ go to $x$. Show that $f_n(x_n)$ goes to $f(x)$. Where does the reason fail for the rider on the mountain?

::: {.answers}
**Answers.**

1. C and I are the same place, and so are T and Y. The letters O and X have no partner. Take a point out: O always stays in one piece. From C and I at most two pieces remain. T and Y fall into three pieces at the fork, and X falls into four at the crossing.
2. At the input $x$ the miss is $\frac xn$, and it is largest at the greatest input. So one needs $n=50$ for the inputs up to $1$ and $n=400$ for those up to $8$. On the endless road no $n$ is enough, because the input $n$ is always missed by $1$.
3. The limit is the machine $0$, and the largest miss is $\frac1n$, so the row converges uniformly. There is no contradiction. The planks say that continuous machines have a continuous limit. They do not say what comes out of machines with a jump.
4. At $0$ the answer is always $1$, and at each other input it is $0$ in the end. So the limit has a jump at $0$. All the machines are continuous. If the row converged uniformly, the limit would be continuous too.
5. Only two: always $0$, and always $1$. The inputs from $0$ to $1$ are in one piece, and a continuous machine cannot give two answers to one piece if there is nothing between the answers. With the fractions there are infinitely many. Cut at any number that is not a fraction, for example at half the root of $2$, and answer $0$ below and $1$ above.
6. (a) breaks Rule 1, because at each input the answers have no bound. It keeps Rule 2, since all these machines rise equally fast. (b) keeps both and fits. (c) breaks both: at the input $1$ the answers are $1,2,3$ and so on, and near $0$ no stretch is short enough for all of them.
7. Each of the $n+1$ parts $1,x,\dots,x^n$ is at least $x^n$. So $(n+1)x^n(1-x)\le(1+x+\dots+x^n)(1-x)=1-x^{n+1}\le1$. The factor $1-x$ holds down just those inputs at which the powers are slow.
8. The limit is $x^2$, and the miss is $\frac{2x}{n}+\frac1{n^2}$. On the endless road it has no bound for any $n$, so the convergence is not uniform. On the stretch it is at most $\frac{20}{n}+\frac1{n^2}$, and that goes to $0$. For $n=100$ it is $0.2001$.
9. Go in two steps, from $f_n(x_n)$ to $f(x_n)$ and from there to $f(x)$. The first step is at most the largest miss of $f_n$, wherever $x_n$ is, and this goes to $0$. The second goes to $0$ because $f$ is continuous. For the rider the first step fails: at the input $\frac1n$ the mountain misses its limit by $1$ every time.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Can a function be a point? | Yes, a point of $Y^X$, and the continuous ones are the points of $C(X,Y)$ | Two machines with the same answers are one point |
| What is near, if one tests single inputs? | Pointwise convergence, the product topology | A limit of continuous machines can have a jump |
| What is near, if one tests all inputs at once? | Uniform convergence: the largest gap goes to $0$ | On an endless road few rows can do it |
| What is near, if one tests compact stretches? | The compact-open topology, with the gates $V(K,U)$ | Only stretches count, and the far end may still be wild |
| May the function and the input move together? | Yes, if $X$ is locally compact and Hausdorff and one tests with gates | With pointwise nearness the rider stays at the top |
| What is a machine with two slots? | A machine that delivers machines. If the first slot takes the time, it delivers a film, and this path among machines is a homotopy | For the way back the second slot needs the same condition |
| Which crowds can be packed? | Those that are bounded at each input and equicontinuous | Closed and bounded is not enough |

::: {.verse}
**The Little Bench**

| A row of thimbles made of brass
|     Went humming through the night.
| We held them to a strip of glass,
|     And two rows fitted right.
|
| The powers did not pass the test
|     Until we cut the end.
| The mountain, though we did our best,
|     Stood tall and would not bend.
|
| We smoothed a towel, place by place,
|     Each place was flat, and then
| The wrinkle showed its cheerful face
|     One hand's width on again.
|
| Four words went down the telephone
|     And drew a line for me.
| It ran as near beside your own
|     As two good friends may be.
:::

## The next door

The tunnel ended when the sky was already grey. Oliver pulled his ruler out from under the window, and the window fell shut for the last time. Then came the station with the clock that is always four minutes late, and the street, and the kitchen door.

On the frame of this door there are pencil marks. Oliver put his back against it, Alice laid the ruler flat on his head and made a new one. Since the spring he had grown two centimetres. He looked at the two marks for a long time, and then he wanted to know what Topolia would say about it. Alice walked round him once. He was in one piece. Nothing had been torn and nothing glued, and each point of him was still next to its old neighbours. For Topolia, she said, he had not changed at all.

![Figure 3. The kitchen door in the morning. The ruler sees two centimetres, and Topolia sees the same Oliver.](figs/04-en.svg)

That was the use of the ruler, and that was the use of leaving it in the pocket. In a place without a ruler one learns which things remain when lengths change. After such a summer one takes the ruler out again and knows better what one is asking it.

In the evening Alice emptied her pockets on the kitchen table. There was a piece of the paper band with only one side, a thimble that still hummed, and the rest of the ball of string. She tied the string into a ring round the leg of the table and pulled. As long as the table stood on the floor, it did not come off. She tied another one beside the leg, and this one came off at once. Between the two there was a difference that no line in the passport had asked about. She turned the string round the leg twice, and then three times, and began to count.

How does one count holes?
