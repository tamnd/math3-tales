---
title: The Wall with Its Names
form: 2
quote: "They say that a hundredth of a litre does not matter. They never have to mop up."
by: "The bucket"
---

Eight names stood on the wall of the bath house, and under them stood an empty bucket. The plumber had put it there without a word. Professor Abel, who travels with Alice and Oliver, was making tea in the corner, on a small stove for heating irons.

You can do all of the following at home. You need two strips of paper, a ruler, a necklace, two nails and a calculator. If you have no patience for one experiment, take the next one. They do not depend on each other.

## The laboratory

### 1. How many pipes?

A customer orders a bucket from one of the endless taps: tap 1, tank 3 or tank 4, at a minute that he chooses. The bucket is right if it is within one hundredth of a litre of the true value. (If the pipes together have taken more than they have brought, the bucket gets a minus in the book.) The pipes are opened one after the other, beginning with the lowest number. Nobody tells you the true value. You see only what each pipe brings, and you decide when to stop.

First make a guess. Tap 1 at minute 10 gives about 22,026 litres, tank 4 at minute 10 gives a little more than half a litre with a minus. For which of the two does one have to go further?

::: {.play #enough-pipes}
![Figure 1. Tank 3 at minute 5, pipe by pipe. The odd pipes do not belong to this tank. One pipe brings 26 litres, the next takes 21.7 away, and in the end a little more than a quarter of a litre is left.](figs/01-en.svg)

**Stop as early as you can, with the bucket right to one hundredth.**

On a screen: choose a tap and a minute, open pipe after pipe, and then press "Stop here". On paper: take the table below for tank 3 at minute 5. Cover it with a sheet, uncover one row after the other, and say "stop" when you are certain. What did you look at in order to decide?
:::

| Pipe | It brings | In the bucket |
|---:|---:|---:|
| 0 | 1.0000 | 1.0000 |
| 2 | −12.5000 | −11.5000 |
| 4 | 26.0417 | 14.5417 |
| 6 | −21.7014 | −7.1597 |
| 8 | 9.6881 | 2.5284 |
| 10 | −2.6911 | −0.1627 |
| 12 | 0.5097 | 0.3469 |
| 14 | −0.0700 | 0.2769 |
| 16 | 0.0073 | 0.2842 |
| 18 | −0.0006 | 0.2836 |

All cases stand under the puzzles, with the reason.

### 2. A calculator from two strips of paper

Cut two equal strips of paper, a little longer than 23 centimetres. On both, make a mark at the left end and write 1 beside it. Then write the numbers 2 to 10 at these distances from the 1:

| Number | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Centimetres | 6.9 | 11.0 | 13.9 | 16.1 | 17.9 | 19.5 | 20.8 | 22.0 | 23.0 |

Now calculate $2\cdot3$. Lay the strips edge to edge, and push the lower one to the right until its 1 stands under the 2 of the upper one. Look at the 3 on the lower strip. Which number stands above it?

![Figure 2. The lower strip begins under the 2. Above its 3 stands the 6, and above its 4 stands the 8.](figs/02-en.svg)

Try $2\cdot4$, $3\cdot3$ and $2\cdot5$. Then divide: how do you find $8:4$? You will have noticed where the distances come from. The number $n$ stands at $10\ln n$ centimetres. To push one strip along the other is to add lengths, and with logarithms adding lengths means multiplying numbers: $6.9+11.0=17.9$. Engineers carried such rules in their pockets, made of wood, until there were pocket calculators.

One more question for the strips: the marks come closer and closer together. The step from 1 to 2 is as long as the step from 2 to 4 and from 4 to 8. Why?

### 3. The necklace and the parabola

Is a hanging chain really no parabola? You can measure it. Put two nails into a board or a cork wall, 20 centimetres apart and at the same height, with paper behind them. Hang up a thin necklace, so that there are about 36 centimetres between the nails. (Let the rest hang over.) Mark the lowest point, and measure how high the necklace is above it, straight above, at 5 centimetres from the middle and at the nails.

For a parabola the rule is simple: halfway out, it has climbed one *quarter* of the full height, because $\left(\frac12\right)^2=\frac14$. Divide your two heights. What do you get?

| Centimetres from the middle | Necklace, $5\cosh\frac x5-5$ | Parabola with the same nails |
|---:|---:|---:|
| 0 | 0 | 0 |
| 2.5 | 0.6 | 0.9 |
| 5 | 2.7 | 3.5 |
| 7.5 | 6.8 | 7.8 |
| 10 | 13.8 | 13.8 |

![Figure 3. The necklace on two nails, 20 centimetres apart, and the parabola (dashed) through the same three points. At the ring one measures.](figs/03-en.svg)

The necklace gives about 0.20 and not 0.25. Now take one nail out and move it until the two are 34 centimetres apart. The necklace hangs flat, and the quotient climbs to 0.244. For a flat chain one can hardly see the difference with a ruler, and only a deep one gives itself away.

## Puzzles

Numbers 1 to 3 repeat the tales. Numbers 4 to 6 need one idea. Numbers 7 and 8 are hard.

1. Four labels have fallen from the wall. "My slope is my own height." "I turn products into sums." "Whoever waits $2\pi$ minutes sees me again." "My slope at $x$ is $\frac1{1+x^2}$." To which names do they belong? One of the labels fits two names. (Tales 1, 2, 5 and 7.)
2. The foam doubles each hour. After how many hours is there a thousand times as much? (Tale 3.)
3. You know only $\ln2=0.693$ and $\ln3=1.099$. Which of the numbers from 4 to 10 can you put on the paper strip with these two? (Tale 2.)
4. Somebody orders $e^{-10}$ from tap 1. With the pipes one gets 1, −10, 50, −166.7 and so on, up to more than 2700 litres forward and backward, and in the end almost nothing. Find a way that needs no minus sign. (Tale 1.)
5. At which moments of the first ten minutes do tank 3 and tank 4 stand equally high? (Tales 6 and 7.)
6. Where is the soap after 100 minutes? How many full rounds has it swum, and in which quarter of the pool is it now? (Tale 6.)
7. Lay three equal squares side by side. From the lower left corner draw a line to the upper right corner of the first, of the second and of the third square. The three lines climb at three angles. Together they are exactly a right angle. Why? (Tale 7. The slopes are 1, $\frac12$ and $\frac13$.)
8. Which is larger, $e^\pi$ or $\pi^e$? Do not use a calculator for these two. Look at the function $\frac{\ln x}x$ and ask where it is largest. (Tales 2 and 3.)

::: {.answers}
**Answers.**

1. The first is $\exp$, the second is $\ln$ and the fourth is $\arctan$. The third fits $\sin$ and $\cos$. (It is true for $\tan$ as well, but there one has to wait only $\pi$ minutes.)
2. $2^x=1000$ gives $x=\frac{\ln1000}{\ln2}$, about 9.97 hours. So a little less than 10, because $2^{10}=1024$.
3. $\ln4=2\ln2=1.386$, $\ln6=1.792$, $\ln8=2.079$ and $\ln9=2.197$. For 5, 7 and 10 one needs a new measurement: they are no products of twos and threes.
4. $e^{-10}=\frac1{e^{10}}$. Open the pipes for $+10$, where nothing is taken away, and divide 1 by the result: $\frac1{22026}$, about 0.000045.
5. $\sin x=\cos x$ means $\tan x=1$. This is so at $\frac\pi4$, and then again after each half round: at 0.785, 3.927 and 7.069 minutes. The next time would be after 10.
6. $\frac{100}{2\pi}=15.9$, so it has swum 15 full rounds. After that 5.75 minutes are left, more than $\frac{3\pi}2=4.71$ and less than $2\pi$. So it is in the last quarter: on the right and below. ($\cos100=0.862$, $\sin100=-0.506$.)
7. The angles, measured as times on the circle, are $\arctan1$, $\arctan\frac12$ and $\arctan\frac13$. The last two together are $\frac\pi4$, as in tale 7, and the first is $\frac\pi4$ alone. Together this is $\frac\pi2$, a quarter turn.
8. The slope of $\frac{\ln x}x$ is $\frac{1-\ln x}{x^2}$. It is positive before $e$ and negative after it, so the function is largest at $e$, with the value $\frac1e$. Therefore $\frac{\ln\pi}\pi<\frac1e$, so $e\ln\pi<\pi$, and $\pi^e<e^\pi$. (22.46 against 23.14.)

*How many pipes?* The table shows the number of the last pipe that one has to open. With one pipe less the bucket is not right yet.

| | Minute 1 | Minute 2 | Minute 5 | Minute 10 |
|---|---:|---:|---:|---:|
| Tap 1 | 4 | 7 | 16 | 29 |
| Tank 3 | 4 | 6 | 14 | 28 |
| Tank 4 | 3 | 7 | 15 | 29 |

So the size of the result hardly matters. For 22,026 litres and for half a litre one has to go to pipe 29. What decides is when the pipes themselves become small, and this depends almost only on the minute: at minute 10 they grow up to pipe 10, and only then does the factorial begin to win. In tanks 3 and 4 the sign changes each time, and after the pipes have begun to shrink the error is at most as large as the next pipe. So one stops when the next pipe brings less than one hundredth. For tap 1 the rest contains more than the next pipe, and one should look one or two pipes further.

*The steps on the strip.* From 1 to 2, from 2 to 4 and from 4 to 8 one multiplies by 2 each time, so one adds $\ln2$ each time.
:::

## The notebook of the chapter

| Tale | The question | The idea | Take care |
|---|---|---|---|
| The label | A tap whose flow is its own level? | $e^x$ as an endless sum, $e^{x+y}=e^xe^y$ | $e$ is a result, nobody chose it |
| The way back | When are there $y$ litres? | $\ln$, also as the area under $\frac1t$ | Only for $y>0$ |
| Between the marks | What is $2^{\sqrt2}$? | $a^x=e^{x\ln a}$ | Only for $a>0$ |
| The race | Who wins in the end? | $e^x$ beats each power, $\ln$ loses to each | The lead can last for very long |
| The quarrel | Two tanks, each led by the other? | $\cos$ and $\sin$, distance always 1 | One minus sign does it all |
| The first zero | When is tank 3 empty? | $\frac\pi2$, and round again after $2\pi$ | The length of the arc was on trust |
| The coins | How does one get $\pi$ from odd numbers? | $\arctan$ as an area, a sum with a rest | True and slow |
| The chain | Is it a parabola? | $\cosh$ and $\sinh$, the two halves | The shape was on trust |
| The cabinet | In which drawer are $e$ and $\pi$? | A whole number between 0 and 1 | "Not found yet" proves nothing |

::: {.verse}
**On the Wall**

| Eight names are written on the wall,
| Behind each name the pipes go on.
| You want a bucket? Not them all:
| Stop when the rest is nearly gone.
|
| The foam has climbed, the soap has swum,
| The chain has hung the way it would.
| And if you lose a name, then come
| And ask the pipes. Their word is good.
:::

## The next door

The tea was much too hot. The professor put a thermometer into the cup and read the numbers aloud, minute by minute: 90 degrees, 86.6, 83.3. Oliver wanted to know when he could drink it. The professor did not know that. He could only say how the tea changes: in the first moment it loses 3.5 degrees a minute, and that is one twentieth of what it has more than the room. Later it will have less, and so it will also lose less.

![Figure 4. Three measurements of the tea, and the temperature of the room (dashed). What comes after minute 2 nobody has measured yet.](figs/04-en.svg)

Alice looked at the wall. For tap 1 they had known only how it changes, too, and out of that one line a whole function had come. The plumber took both pencils from behind her ears. If one knows only how a thing changes, does one know what it will be tomorrow?
