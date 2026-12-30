---
title: The Workshop in the Hut
form: 2
quote: "The table does not wobble at all. It is the floor that wobbles."
by: "Alice, under the table"
---

On the last day of the holidays the hut had to be swept. Imsoll began at the door, because he does one thing after the other, and so by noon only the first metre was clean. On the kitchen table stood everything that had been in the way: a ruler, a rubber band, and a box from the rope shop. The shop had given in and had sent four ropes to choose from, "for customers who do not know what they want". You may try all of it. Only leave the soup pot alone. It is Imsoll's turn to wash it.

## The laboratory

### 1. Four ropes in a box

The ropes are 100, 30, 10 and 1 metre long. A rope is good for a slope if any two walkers on it who stand less than one rope apart differ in height by less than 10 metres, *wherever* they stand. There are four slopes to serve. In each formula $x$ is in kilometres and the height is in metres.

- The path of the hut, from the bridge to the chapel.
- The bank with the height $100\sqrt x$, for $x$ from 0 to 1. It starts out vertically.
- The wall with the height $100/x$, for $x$ up to 1. The end at 0 is missing.
- The hill with the height $10x^2$, for $x$ from 0 on. It has no other end.

You choose the rope first. Then Oliver looks for two walkers who spoil it.

::: {.play #four-ropes}
![](figs/01-en.svg)

**For which of the four slopes is there a good rope in the box?** Write down four times "yes" or "no". After that choose a slope and a rope, and let Oliver look.

On paper it is a game for two. One player chooses a slope and a rope. The other one looks for two places that are nearer to each other than the rope and differ in height by 10 metres or more. If there are such places, the rope is lost, and the next shorter one is tried.
:::

Here is what Oliver finds. Each number says by how many metres the heights of the two walkers whom he chose differ, although they stand less than one rope apart. For the path and the bank no pair is worse than this. For the wall and the hill there is no worst pair: Oliver stopped when he had enough, and he could have found 1,000 metres too. A good rope is printed in bold.

| Slope | 100 m | 30 m | 10 m | 1 m |
|---|---:|---:|---:|---:|
| Path of the hut | 32 | **9.6** | **3.2** | **0.32** |
| Bank, $100\sqrt x$ | 31.6 | 17.3 | **10.0** | **3.2** |
| Wall, $100/x$ | 100 | 100 | 100 | 100 |
| Hill, $10x^2$ | 20 | 20 | 20 | 20 |

Many expect the bank to be the worst, because it starts vertically. But it does not stay so for long, and 10 metres of rope are enough. (The heights differ by *less* than 10.0, since the walkers stand less than 10 metres apart.) On the wall Oliver takes the places $\frac1n$ and $\frac1{n+1}$. For the rope of 100 metres he needs $n=3$, for the rope of 1 metre $n=32$, and each time the difference is 100 metres. On the hill he takes $n$ and $n+\frac1n$, and gets a little more than 20 metres each time. For the rope of 1 metre he has to go out to kilometre 1001, where the hill is 10,020 kilometres high. With a shorter rope he only has to go farther.

The first two slopes have both their ends, and for such slopes the theorem of Heine and Cantor promises a good rope. About the other two it says nothing, because an end is missing. There one has to look, as Oliver did. A slope without a second end can have a good rope all the same: see puzzle 5.

### 2. A rubber band beside the ruler

You need a rubber band, scissors, a pen and a ruler of 30 centimetres. Cut the band open, lay it beside the ruler without pulling, and draw a mark on it at each centimetre from 10 to 20. Hold it at the marks 10 and 20. Now pull both ends outwards: the left one from 10 to 7, and the right one from 20 to 22. All marks move apart. Is there one that is still beside its old number? And which?

![Figure 1. The band before and after. The marks on the left have gone to the left, and those on the right have gone to the right. One mark has done neither.](figs/02-en.svg)

It is the mark 16. You can be sure that there is one before you look. The mark 10 has moved to the left, and the mark 20 has moved to the right. The band is in one piece, so the movement does not jump from one mark to the next. Between left and right there is a place that has not moved. This is the trick of the washing rope, with the ends going outwards this time.

If the band stretches evenly, you can also say where it is. It was 10 centimetres long and is now 15, so each centimetre has become 1.5. Let us measure everything from the 10 of the ruler, where the left mark was at first. The left mark is now at $-3$. The mark that was at $x$ is now at $-3+1.5x$, and this is $x$ only for $x=6$. That is the 16 of the ruler. Try other pulls. Cover the last column with your hand, and guess first:

| Left end pulled by | Right end pulled by | Mark that stays |
|---:|---:|---:|
| 4 cm | 4 cm | 15 |
| 3 cm | 2 cm | 16 |
| 2 cm | 3 cm | 14 |
| 1 cm | 4 cm | 12 |

The mark that stays divides the band in the ratio of the two pulls. With 1 to 4 it lies one fifth of the way from the left. If your rubber band is thicker at one place, the numbers will not be right. But a mark that stays, perhaps between two of your pen lines, will still be there. Only if the band snaps is nothing certain any more, because then it is not in one piece.

### 3. The table that wobbles

You need a square table with four legs of the same length, and a floor with gentle bumps, but without a step. The kitchen of the hut has both. The table wobbles, and the usual remedy is a folded napkin under one foot. Don't take the napkin. Turn the table slowly on the spot, by a quarter turn at most, and press on it from time to time. At some angle it stands still.

Why must it? Call the feet A, B, C and D, going round, so that A and C are opposite each other. Add the heights of the floor under A and C, and subtract the heights under B and D. Call the result $w$. If $w=0$, both sums are the same, and so are their halves. Half the sum for A and C is the height of the middle between these two floor points, and the same is true for B and D. So the two middles are equally high. They also lie above the same point of the floor plan, the centre of the table. So they are one and the same point. Two straight lines that cross lie in one plane: all four floor points are in one plane, and all four feet can stand. If $w$ is not 0, three feet stand and the fourth hangs in the air, and that is the wobble.

Now turn the table by 90 degrees. Then A stands where B stood, B where C stood, and so on: A and C have taken the places of B and D. What was added is now subtracted. So $w$ has changed its sign, and if the floor has no step in it, $w$ was 0 on the way.

| Turned by | A and C together | B and D together | $w$ |
|---:|---:|---:|---:|
| 0° | 2 mm | 5 mm | −3 mm |
| 30° | 2 mm | 5 mm | −3 mm |
| 45° | 3 mm | 5 mm | −2 mm |
| 60° | 4 mm | 3 mm | 1 mm |
| 90° | 5 mm | 2 mm | 3 mm |

![Figure 2. Left: the four feet from above. The orange square is the table after a turn of 30 degrees. Right: the number $w$ in the kitchen of the hut. At about 55 degrees it is 0.](figs/03-en.svg)

There is one small cheat in this. A table that leans does not put its feet exactly on the circle that we have drawn. If the bumps are gentle you do not notice it, but a real proof has to take care of it. Four mathematicians did so in a paper of 2005, "Mathematical table turning revisited". And look twice before you put the soup on the table. It does not wobble any more, but it may lean.

## Puzzles

The first ones are easy. For the last one take a chair, after the table has been turned.

1. Alice thinks of a whole number from 1 to 1,000. Oliver may ask questions like "Is it greater than 500?" How many questions are always enough? And how many halvings does the path of 3,200 metres need, until the piece is not longer than one centimetre?
2. Show that $x^4=x+1$ has a solution between 1 and 2, and find it to within a quarter. Between which two neighbouring whole numbers does $2x^3-7x+30$ have a root?
3. Which of these have a maximum, and which have a minimum? (a) $1-|x|$ from $-2$ to 1, with both ends. (b) $\frac1x$ from 1 on, without end. (c) $x$ minus its whole part, from 0 to 2, so that 1.7 gives 0.7. If one is missing, say what the theorem would have needed.
4. Between ten and twelve o'clock a cable car travels up and down over a slope as it likes, without a jump. It was at the bottom at least once and at the top at least once. During these two hours a goat walks about on the slope below it, also as it likes. Show that at some moment the car was straight above the goat.
5. Is one rope enough for $\dfrac{x}{1+x}$, for all $x$ from 0 on? Is one rope enough for $\dfrac1{x^2}$ from 0 to 1, without the 0?
6. What is the inverse of $f(x)=\dfrac{x}{1+x}$ for $x\ge0$? A reader finds the value 0.9 and wants the place. Another finds 0.99. How far apart are their places? What does this say about one rope for the inverse?
7. A path goes on to the left and to the right without end, and it has no jump. Can it take each height exactly twice? And exactly three times?

::: {.answers}
**Answers.**

1. Ten, because $2^{10}=1024$ is at least 1,000, and nine questions tell apart only $512$ numbers. For the path $3200/2^n$ must be at most $0.01$, so $2^n\ge320\,000$. The first such $n$ is $19$, because $2^{18}=262\,144$ and $2^{19}=524\,288$.
2. For $p(x)=x^4-x-1$ we have $p(1)=-1$ and $p(1.5)\approx2.56$ and $p(1.25)\approx0.19$. So it lies between $1$ and $1.25$. The other one has the value $-3$ at $-3$ and $28$ at $-2$, so it has a root between $-3$ and $-2$.
3. (a) Maximum $1$ at $0$, minimum $-1$ at $-2$. (b) Maximum $1$ at $1$. There is no minimum, because the piece has no second end, and the values only come near to $0$. (c) Minimum $0$. There is no maximum: the values come near to $1$, and at $1$ and at $2$ they jump down to $0$.
4. Take the place of the car minus the place of the goat, measured along the slope. When the car was at the bottom, this was not above $0$. When it was at the top, it was not below $0$. The difference has no jump, so between these two moments it was $0$.
5. Yes for the first. The difference of two values is $\dfrac{x-y}{(1+x)(1+y)}$, and its size is at most $|x-y|$. So the rope $\varepsilon$ is good for the error $\varepsilon$, although the piece has no second end. No for the second. At $\frac1n$ and $\frac1{n+1}$ the heights are $n^2$ and $(n+1)^2$. They differ by $2n+1$, while the places come together.
6. From $v=\frac{x}{1+x}$ follows $x=\frac{v}{1-v}$, for $v$ from $0$ up to, but not including, $1$. The places are $9$ and $99$, so they are $90$ apart, although the values differ only by $0.09$. Between $0.99$ and $0.999$ it is worse. No rope is good for the inverse, although one was good for the function.
7. Not twice. Suppose that each height is taken exactly twice, and that the height $v$ is taken at $a$ and at $b$. Between $a$ and $b$ the path never has the height $v$, so it is all above $v$ there or all below. Let it be above. (In the other case turn the picture upside down.) Let $M$ be the highest value between $a$ and $b$, and let it be taken at $c$. The path climbs from $v$ to $M$ before $c$, and it comes down from $M$ to $v$ after $c$. So each height between $v$ and $M$ has already been taken twice. But $M$ too must be taken a second time, at some $d$. If $d$ lies outside, say to the right of $b$, the path has to climb from $v$ to $M$ once more between $b$ and $d$. Then each height between $v$ and $M$ is taken a third time. If $d$ lies between $a$ and $b$, the path has to go down between $c$ and $d$ and come up again, and the heights just below $M$ are taken four times. Both contradict "exactly twice". Three times is possible: go up by 1, down by 1, up by 1. Now you are 1 higher than before. Begin again there, and go on like this for ever. To the left do the same backwards.

![Figure 3. Puzzle 7. Left: if $M$ is taken again at $d$, a height a little below $M$ is taken three times. Right: a path that takes each height exactly three times. The thin lines are the heights 0.5 and 2.](figs/05-en.svg)
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Does the path meet a height between its two ends? | Yes, at least once. Halving finds a place | The path must not jump, and no piece may be missing |
| Are two things equal somewhere? | Take the difference and look whether it changes its sign | No change of sign is not a "no" |
| Is there a highest place? | Yes, on a piece with both ends. The pebbles crowd there | A missing end can take the maximum away |
| Does one rope serve for all places? | Yes, on a piece with both ends | Being steep does no harm. A missing end can |
| Can one read the table backwards? | Yes, if no height comes twice. Then the way back has no jump | The path must be in one piece |
| What are all heights together? | One strip $[m,M]$ without a hole | The theorems say "there is one", and seldom where |

::: {.verse}
**The Hut Is Swept**

| We halved a path to find a place,
|     And found it well enough.
| We met on Monday, face to face,
|     And foreheads, too, are tough.
|
| We hammered in a flag, and then
|     We cut the flag in two.
| We tried a rope, and tried again,
|     Until one rope would do.
|
| We looked for people by their height
|     And found them, soup in hand.
| The table leans a bit tonight,
|     But all its four feet stand.
:::

## The next door

In the evening they went down to the bridge. Imsoll had the soup pot on his back, because it was his turn to wash it. Oliver threw a cork into the river, and Alice counted. Below the bridge the river gets quicker and quicker. After 5 seconds the cork was 2.5 metres away, after 10 seconds 10 metres, and after 11 seconds 12.1 metres.

"How fast is it at second ten?" asked Oliver. "Not on the average. *Then.*"

Alice began with what she could measure. In the second after that the cork goes 2.1 metres, so its mean speed is 2.1 metres per second. In the tenth of a second after that it goes 0.201 metres, and that makes 2.01 metres per second. In the hundredth of a second it makes 2.001.

| Time from second 10 on | 1 s | 0.1 s | 0.01 s | 0 s |
|---|---:|---:|---:|---:|
| Way of the cork | 2.1 m | 0.201 m | 0.02001 m | 0 m |
| Way divided by time, in m/s | 2.1 | 2.01 | 2.001 | ? |

The last column is what Oliver had asked for. In no time the cork goes no way, and nobody can divide 0 by 0. It is the first ridge once more: the path leads up to the edge, and the last stone is missing.

![Figure 4. The mean speed of the cork, for shorter and shorter times. Left of 0 is the time just before second 10, right of 0 the time just after it. At 0 there is a hole.](figs/04-en.svg)

But this time nobody hammered in a flag. Alice looked at the hole for a long time, from the left and from the right. All its neighbours seem to know which number belongs there. May one just put the stone back? And would that number then be the speed at an instant in which the river goes nowhere?
