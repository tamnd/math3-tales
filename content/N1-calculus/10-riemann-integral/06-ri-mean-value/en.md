---
title: The Level Meadow
form: 2
quote: "Take from the hill and give to the hollow, and stop when neither has more than the other."
by: "Mrs Rood, leaning on her spade"
---

The first ball that Professor Abel rolled up his bank of earth came back to him. The second did the same, and he saw that one cannot play bowls on a hill. So he borrowed two spades and a wheelbarrow, and he set only one condition: no earth is brought, and none is carted away. What is dug from the high places goes into the low ones, until everything is level.

The bank lies across the road, behind the miller's garden, and it is as long as the garden, $60$ metres. It is $10$ metres wide. At $x$ metres from its left end it is $\frac{x(60-x)}{100}$ decimetres high, so it rises from $0$ to $9$ decimetres and goes down to $0$ again. These are the numbers of the garden, with decimetres of height in place of metres of depth.

A piece of the bank that is one metre long, ten metres wide and one decimetre high has $1\cdot10\cdot0.1=1$ cubic metre of earth. So length in metres times height in decimetres gives the cubic metres, and the integral of the height is all the earth. For the garden the integral is $360$, a triangle of $1080$ without a corner of $720$. So the bank holds $360$ cubic metres.

![Figure 1. The bank from the side, drawn much higher than it is. It is 60 metres long and 9 decimetres high in the middle.](figs/01-en.svg)

How high will the lawn be? The answer has a name, the **mean** of the height, and it is harder to guess than Oliver thought.

## Three guesses

"The middle of the lowest and the highest," said Oliver, "is four and a half decimetres." They hammered in pegs and stretched a string at this height. Before anybody dug, Mrs Rood reckoned how it would end. At $d$ metres from the middle the bank is $9-\frac{d^2}{100}$ decimetres high. So it reaches the string where $d^2=450$, about $21.21$ metres to each side. The earth above the string stands in a box that is $42.43$ metres long and $4.5$ decimetres high, but on each side a crooked corner is missing, a third of its half of the box. Two thirds of the box are left, $\frac23\cdot42.43\cdot4.5\approx127.3$ cubic metres. The other $232.7$ of the $360$ lie below the string. There is space for $60\cdot4.5=270$ below it, so there is room for only $37.3$ more. In the end $90$ cubic metres would be left over, in a heap in the middle of the lawn.

![Figure 2. The first guess. Above the string there is far more earth than fits below it.](figs/02-en.svg)

His second guess was more careful. He took the heights at the seven posts, $0,5,8,9,8,5$ and $0$ decimetres, added them and divided by seven. This gives $5$. But seven posts leave out a great deal of bank between them. So he measured again with more posts, and again.

| Posts, at equal distances | 7 | 13 | 61 | 601 |
|---|---:|---:|---:|---:|
| Mean of the heights at the posts | 5 | 5.5 | 5.9 | 5.99 |

The number grows as the posts get denser, and it seems to be on its way to $6$. The two posts at the very ends have the height $0$ and pull the mean down, but the more posts there are, the less the two of them count. A table with a finite number of posts is a mean of some heights of the bank. What we want is the mean of all of them.

The third guess was Alice's, and it was a calculation. The bank holds $360$ cubic metres of earth. When it is level, the same earth lies in a box that is $60$ metres long, and length times height must again give $360$. So the lawn is

$$\frac{360}{60}=6$$

decimetres high. The rule is this: **the mean height is the integral divided by the length.** The shape of the bank does not matter, only how much earth there is.

![Figure 3. The level at 6 decimetres. The earth above the line is just as much as the room below it.](figs/03-en.svg)

| Height of the string | Earth above it | Room below it | Left over |
|---:|---:|---:|---|
| 4.5 | 127.3 | 37.3 | 90 cubic metres too much |
| 6 | 69.3 | 69.3 | nothing |
| 7 | 37.7 | 97.7 | 60 cubic metres missing |

## Where nobody had to dig

They moved the string up to six decimetres. Before the digging began, Alice walked along it once. On the left the string hung above the ground, in the middle it disappeared in the bank, and on the right it hung above the ground again. So there had to be places in between where the string just touched the grass. At these places nobody digs and nobody fills. The new height is the height that the land had there before.

![Figure 4. The string at 6 decimetres meets the edge of the bank at two places. There the land already has its new height.](figs/04-en.svg)

On this bank there are two such places. The height is $6$ where $\frac{d^2}{100}=3$, about $17.32$ metres to each side of the middle, which is $12.68$ metres and $47.32$ metres from the left end. But is there one on every bank? Two things are needed for it.

First, the level lies between the lowest and the highest place. It cannot be higher than the highest one. For the whole bank fits into a box that is as high as its highest place, and so there is not enough earth for more. In the same way it cannot be lower than the lowest place. Here this says that $360$ lies between $0\cdot60$ and $9\cdot60=540$.

Secondly, the edge has no jump. It is continuous on the whole length, with both ends. Somewhere it is as low as its lowest place, somewhere as high as its highest, and on the way from the one to the other it cannot leave out a height. This is the intermediate value theorem of Chapter 6. That there is a lowest and a highest place at all is also a theorem from there. We take both on trust here. With them we know: **a bank without a jump has at least one place that is as high as the mean.**

The theorem does not say where this place is, and it does not say that it is halfway. Look at the professor's meadow, all $100$ metres of it. If its river side were made straight and parallel to the road, with the same area, it would be a rectangle $\frac{5333\frac13}{100}=53\frac13$ metres deep. In the middle, at $50$ metres, the meadow is only $45$ metres deep. It has the depth $53\frac13$ about $57.7$ metres from the gate. The far end is so deep that it pulls the mean up, and the place moves to the right.

![Figure 5. The meadow and the rectangle with the same area. They have the same depth about 57.7 metres from the gate, which is not halfway.](figs/05-en.svg)

The others had begun to dig in the meantime, and on the evening of the third day a ball lay still wherever the professor put it down.

## The terrace

The next morning the baker came to look, and he wanted a level piece of ground too. Behind his oven there is a terrace with one step. For the first $30$ metres it is $3$ decimetres high, and for the other $30$ metres it is $5$ decimetres high. It is $10$ metres wide like the bank. This makes $30\cdot3+30\cdot5=240$ cubic metres, and

$$\frac{240}{60}=4.$$

The mean is $4$ decimetres. But no place on the terrace is $4$ decimetres high. The step jumps over this height. On the one side one has to fill everywhere, and on the other one has to dig everywhere.

![Figure 6. The terrace with its mean of 4 decimetres. The line runs through the step, and no piece of the ground has this height.](figs/06-en.svg)

So the first condition alone is not enough. A mean exists for each bank that has an integral, with jumps or without. The place that already has this height is sure only when there is no jump.

::: {.verse}
**Level Ground**

| They hammered in pegs, and they stretched out a cord.
| The hill stood above it, with earth to afford,
| The hollows below it were waiting for clay,
| And nothing was brought, and none carted away.
|
| But where the string touched, at a tuft and a stone,
| The land had been right, and they left it alone.
| It never had known it was standing just so:
| As high as the mean, neither lofty nor low.
|
| The baker went over his terrace to see:
| The one side is five, and the other is three.
| The ground makes a jump, and no spot where he stands
| Is four before anyone dirties his hands.
:::

## The road so far

![Figure 7. The mean needs only the integral. Whether some place already has this height depends on the jumps.](figs/07-en.svg)

The lawn was ready, and the Road Office heard of it. Now it wanted to know how much earth there is in seven more banks down the river. For each strip somebody has to find the lowest place and the highest place, and this takes most of the day. Oliver, who was tired, asked a question that Mrs Rood could not answer at once. Why does one not simply measure somewhere in each strip, wherever one happens to be sitting?

## The mathematical secret

> **The mean.** If $f$ is integrable on $[a,b]$, its mean on $[a,b]$ is
>
> $$\mu=\frac1{b-a}\int_a^b f(x)\,dx.$$
>
> **Mean value theorem for integrals.** If $f$ is continuous on $[a,b]$, there is a $c$ in $[a,b]$ with
>
> $$f(c)=\mu,\quad\text{that is}\quad\int_a^b f(x)\,dx=f(c)\,(b-a).$$

How to read the signs: $\mu$ (mu) is the height of the level lawn. $c$ is a place where nobody digs. There may be several such places.

The reason in three lines. Let $f(s)$ be the smallest and $f(t)$ the largest value of $f$. Because the boards and sheets of a single strip are already on the right sides, $f(s)(b-a)\le\int_a^b f\le f(t)(b-a)$, and so $f(s)\le\mu\le f(t)$. By the intermediate value theorem $f$ takes the value $\mu$ somewhere between $s$ and $t$.

**With weights.** If a second continuous function $g$ is never negative, there is a $c$ with

$$\int_a^b f(x)g(x)\,dx=f(c)\int_a^b g(x)\,dx.$$

Here $g$ tells how much each place counts, for example how much earth lies on each metre. The reason is the same: $f(s)\,g\le f\,g\le f(t)\,g$ everywhere, so the integral on the left lies between $f(s)$ times and $f(t)$ times the integral of $g$. The condition on $g$ is needed. For $f(x)=g(x)=x$ on $[-1,1]$ the left side is $\frac23$ and the integral of $g$ is $0$.

**A small bump is enough.** If $f$ is continuous and never negative, and positive at a single place, then its integral is positive. For near this place $f$ stays above half of its value there, on a piece of some width, and this alone gives an area.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The mean of a function | A bank made level, no earth brought or taken | Mean height, mean depth |
| Not the middle of lowest and highest | A heap that is left over | Not to guess |
| A table of heights comes near | Two end posts that count less and less | See what a mean of all heights is |
| No jump, so some place has the mean | A string that touches the grass | Replace a curve by one of its values |
| A jump can spoil it | The baker's terrace | Remember the condition |

## Think about it

1. What is the mean depth of the baker's piece of meadow, from $0$ to $30$ metres, with its $690$ square metres? Where does the meadow have this depth? The depth is $20+\frac{x^2}{100}$.
2. The mean of $x^2$ on the way from $0$ to $1$ is $\frac13$. Is there a place with this value, and is it to the left or to the right of $\frac12$?
3. For $20$ metres a terrace is $2$ decimetres high, and for the next $10$ metres it is $5$ decimetres high. Is its mean $3.5$?

::: {.answers}
**Answers.** 1. $\frac{690}{30}=23$ metres. The depth is $23$ where $\frac{x^2}{100}=3$, so $x^2=300$, about $17.3$ metres from the gate. 2. Yes, $x^2$ has no jump. The place is $\frac1{\sqrt3}$, about $0.577$, to the right of the middle. 3. No. The low part is longer and counts more: $\frac{20\cdot2+10\cdot5}{30}=\frac{90}{30}=3$ decimetres.
:::

## History notes

**A word from the sea.** The English word "average" is another name for the mean. According to the Oxford English Dictionary it appeared in English around 1500, in connection with trade by ship in the Mediterranean. Among its older meanings are a charge on goods and a loss to the owners by damage at sea. From 1598 it could also mean that such a loss was shared fairly by a group. This was a kind of levelling, with money in place of earth. Only later the word came to be used for the arithmetic mean of numbers, for which the dictionary names the year 1755.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (A)", MacTutor History of Mathematics.*
