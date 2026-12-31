---
title: The Workshop on Sweeping Day
form: 2
quote: "Whoever leans on this table takes a piece of the valley home on his elbow."
by: "A sign above Vessolm's table"
---

Once a year Vessolm the model maker sweeps her workshop. It takes a whole day, because under the plaster dust there are always things that she has been looking for since the last time. This year they were a pencil, a ruler, a sheet of squared paper, and four small boards that nobody had labelled. She put everything on the table and went to look for a bigger dustpan. Until she comes back, all of it is yours.

## The laboratory

### 1. Four boards without a label

On each board a model is changed every evening. On day $n$ it has the height that stands here, in metres, and $x$ is in metres too.

- The cliff: $x^n$, for $x$ from 0 to 1. The plan is 0 before the end and 1 at the end.
- The gorge: $\sqrt{x^2+\frac1{n^2}}$, for $x$ from $-1$ to 1. The plan is $|x|$.
- The mole: $\frac{nx}{1+n^2x^2}$, for $x$ from 0 to 1. The plan is 0.
- The short board: $x^n$, for $x$ from 0 to 0.9. The plan is 0.

The gap to the plan is to be less than 0.1 metre *everywhere*, on the day that you name and on all later days. You name the day: 1, 10, 100 or 1,000. Then Alice looks for a place that is late. The picture shows days 1, 3 and 10, and the plan is dashed.

::: {.play #late-place}
![](figs/01-en.svg)

**For which of the four boards is there a good day?** Write down four times "yes" or "no". After that choose a board and a day, and let Alice look.

On paper it is a game for two. One player names a board and a day. The other one looks for a place where the gap on this day is still 0.1 metre or more. If there is such a place, the day is lost, and the first player may name a later one.
:::

These are the places that Alice finds, and the gaps there in metres. A good day is printed in bold.

| Board | Alice looks at | Day 1 | Day 10 | Day 100 | Day 1,000 |
|---|---|---:|---:|---:|---:|
| Cliff | the place with height $\frac12$ | 0.5 | 0.5 | 0.5 | 0.5 |
| Gorge | $x=0$ | 1 | 0.1 | **0.01** | **0.001** |
| Mole | $x=\frac1n$ | 0.5 | 0.5 | 0.5 | 0.5 |
| Short board | $x=0.9$ | 0.9 | 0.349 | **0.00003** | **0** |

The last 0 is rounded. For the gorge day 10 is lost by a hair: the gap at the bottom is exactly 0.1, and less than 0.1 was asked for. Day 11 would do. For the short board the first good day is day 22. All days after a good day are good too, because the largest gaps, $\frac1n$ at the gorge and $0.9^n$ on the short board, only get smaller.

At the cliff Alice needs a place before the end whose height is still a half. There is one each day: 0.5 on day 1, about 0.933 on day 10, 0.9931 on day 100 and 0.99931 on day 1,000. If you name a later day, she only goes farther to the right. This is the difference between the two orders. If *she* has to name the place first, you win on every board, because each single place has its day. If *you* have to name the day first, you win on two of them.

### 2. A curve out of straight threads

You need squared paper, a ruler and a pencil. Draw three handles: $A$ at 0 centimetres to the right and 12 up, $B$ at 6 and 0, $C$ at 12 and 12. Join $A$ with $B$ and $B$ with $C$. Now choose a part, for example one quarter. Go one quarter of the way from $A$ to $B$ and make a dot, go one quarter of the way from $B$ to $C$ and make a dot. Join the two dots, and on this new line go one quarter of the way again. This last dot belongs to the curve.

![Figure 1. Three handles and the points for one quarter, one half and three quarters. The three lines touch the curve, as each line made in this way does.](figs/02-en.svg)

| Part of the way | Right (cm) | Up (cm) |
|---:|---:|---:|
| $\frac14$ | 3 | 7.5 |
| $\frac12$ | 6 | 6 |
| $\frac34$ | 9 | 7.5 |

Do it for a few more parts, and the lines alone will show the curve, before you draw it. Then guess: where does the lowest point go, if you push the handle $B$ up by 4 centimetres?

It goes from 6 up to 8. The curve follows only half of the way, because at the middle the handle $B$ has the weight $\frac12$, and $A$ and $C$ have $\frac14$ each. The lowest point can never reach a middle handle that lies below the other two.

### 3. A hill on squared paper

This is the hill that is smooth nowhere, in a size for the table. Draw a line that is 16 centimetres long. Find its middle and go up by half of its width, that is 8. Join. Now each half is 8 centimetres wide: at its middle go up by 4 from the line that is there. Then by 2, then by 1. After four rounds you have these heights above the 17 marks, and you can check your drawing:

| Mark | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Height (cm) | 0 | 4 | 6 | 8 | 8 | 10 | 10 | 10 | 8 |

The right half is the mirror image. Now lay a thread along the broken line and measure it. Do this after each round, and also count the squares under the line.

![Figure 2. The hill after four rounds on squared paper. The grey lines are the earlier rounds.](figs/03-en.svg)

| Round | Length of the line (cm) | Area under it (cm²) |
|---:|---:|---:|
| 1 | 22.6 | 64 |
| 2 | 25.9 | 96 |
| 3 | 29.6 | 112 |
| 4 | 32.1 | 120 |

The area arrives fast. Each round sets a triangle on each piece, twice as many as before, but half as wide and half as high. So it adds half as much as the round before: 64, 32, 16, 8, and the total is 128. That is weighing layer by layer, which a common day allows. The length does not arrive. It is lengthened in each round, and it grows beyond every number, which we only report here and do not prove. A common day says that the heights come together. About the length of the way over the hill it says nothing.

## Puzzles

Puzzle 7 is the hard one. For it you will want a clean table and some time.

1. Which of these have a common day for each width? (a) $\frac{x^n}n$ on the board from 0 to 1. (b) $\big(\frac x2\big)^n$ on the board from 0 to 1. (c) $\big(\frac x2\big)^n$ on the board from 0 to 2, without the end 2.
2. Which of these layers have a budget with a total? (a) $\frac{\cos(kx)}{k^2}$ for all $x$. (b) $\frac{x^k}k$ for $x$ from 0 to 1. (c) $\frac{x^k}{k!}$ for $x$ from 0 to 10, where $k!=1\cdot2\cdot3\cdots k$.
3. A clay tent stands on the foot from 0 to $\frac1n$ metre and is $h$ centimetres high, so it weighs $\frac h{2n}$ kilogram. Choose the height $h$ for each day $n$ so that the weights go to 0 and there is still no common day.
4. While the models change, a snail walks. On day $n$ it is at the place $x_n$, and these places go to $c$. The models have no jump, and they have a common day. Does the height of the snail go to the height of the plan at $c$? And what happens to a snail on the mole's board that is at $\frac1n$ on day $n$?
5. How high is the hill of Tale 14.6 at the place $\frac15$? Write down the first four layers and look for a pattern.
6. On day $n$ a board from 0 to 1 has the height $x^n(1-x)$. Show without any slope that it is nowhere higher than $\frac1{n+1}$. Hint: $(1-x)(1+x+x^2+\cdots+x^n)$.
7. In Tale 14.7 the board had two ends. Now let the board be the whole line, without an end on either side. A sequence of polynomials has a common day there, for each width. Show that the plan is a polynomial again. Hint: take two models that are both less than 1 metre away from the plan everywhere. What kind of function is their difference, and how large can it get?

::: {.answers}
**Answers.**

1. (a) Yes. The plan is $0$ and the gap is at most $\frac1n$. (b) Yes, the gap is at most $\frac1{2^n}$. (c) No. This is the cliff, stretched to double length: close to $2$ there is a place with the height $\frac12$ on each day.
2. (a) Yes, $\frac1{k^2}$ has a total. (b) No. The budget is $\frac1k$, and $1+\frac12+\frac13+\cdots$ has no total. At $x=1$ the layers themselves have none. (c) Yes. The budget is $\frac{10^k}{k!}$. Each number is the one before times $\frac{10}k$. From $k=21$ on this is less than half, so the rest has a total.
3. For example $h=2$ on every day: the weight is $\frac1n$, and the largest gap stays $2$ centimetres. Even $h=\sqrt n$ does it. The weight is then $\frac1{2\sqrt n}$, although the tents get higher and higher.
4. Yes. The height of the snail differs from the plan at the place $x_n$ by less than the width that you allow, from the common day on. The plan has no jump (Tale 14.3), so its height at $x_n$ goes to its height at $c$. On the mole's board the snail sits on the top of the hill all the time, at the height $\frac12$, although it goes to the place $0$, where the plan has the height $0$.
5. The layers are $\frac15$, $\frac15$, $\frac1{20}$, $\frac1{20}$, and after that each pair is a quarter of the pair before. So the height is $\frac25\cdot\big(1+\frac14+\frac1{16}+\cdots\big)=\frac25\cdot\frac43=\frac8{15}$ metre.
6. If you multiply out, almost everything cancels, and $1-x^{n+1}$ is left. This is at most $1$. In the bracket there are $n+1$ terms, and none is smaller than $x^n$. So $(1-x)\cdot(n+1)\cdot x^n\le1$. So there is a common day, although $x^n$ alone has none.
7. From some day $N$ on each model is less than $1$ away from the plan, at all places. So the models of the days $n$ and $N$ differ by less than $2$ everywhere. Their difference is a polynomial. Far outside, the highest power of a polynomial outweighs all the others, so a polynomial that is not constant grows beyond every number there. So the difference is a constant. So from day $N$ on all models are the model of day $N$ plus a constant $c_n$. At the place $0$ the models settle, so the numbers $c_n$ have a limit $c$. The plan is the model of day $N$ plus $c$, and that is a polynomial.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| When is a sequence of models finished? | For each allowed gap: pointwise, each place has its day. Uniformly, one day serves all places | The order of the two moves decides |
| How do I test for a common day? | Look for the largest gap of each day and see whether it goes to 0 | Single places in a table do not show it |
| Does the plan have a jump? | Not if the models have none and there is a common day | Without a common day everything is open |
| May I weigh the models instead of the plan? | Yes, with a common day on a board of finite length | For slopes the slopes need a common day of their own |
| Can I know the day before I know the plan? | Yes, if the largest thicknesses of the layers have a total | If they have none, the test is silent |
| Is a curve without a jump smooth somewhere? | It need not be. The hill of zigzags has a slope nowhere | Corners at a few places are not the worst case |
| Can polynomials come close to each such curve? | Yes, on a board with both ends | One millimetre may need a great many handles |

::: {.verse}
**Sweeping Day**

| We scraped a ramp and got a cliff,
|     And while the paint was wet
| We asked the painter, humbly, if
|     One day for all was set.
|
| We weighed a tower built of clay,
|     We added sheet on sheet,
| And made a hill where, come what may,
|     No ruler finds a seat.
|
| Now sweep the plaster from the floor,
|     The dust from every shelf.
| Whoever wants to know some more
|     Must name a day himself.
:::

## The next door

It got dark while they were still sweeping. Vessolm lit the lamp above the long board and found one more order in her apron pocket. It was short. *Day 1: $1+x$. Day 2: $1+x+x^2$. Each day one power more, and what is there stays there.*

"At last somebody who does not change everything overnight," she said. With the handles, a new day changed nearly all the numbers in front of the powers. This polynomial only gets longer. But the order did not say how long the board should be. Alice worked out a few heights.

| Day | At $x=0.5$ | At $x=0.9$ | At $x=-1$ | At $x=2$ |
|---:|---:|---:|---:|---:|
| 1 | 1.5 | 1.9 | 0 | 3 |
| 2 | 1.75 | 2.71 | 1 | 7 |
| 5 | 1.969 | 4.69 | 0 | 63 |
| 10 | 1.999 | 6.86 | 1 | 2,047 |

At 0.5 the heights go to 2, and at 0.9, slowly, to 10. At $-1$ they change to and fro for ever, and at 2 they shoot through the roof. Chapter 4 knows this sum: where it settles, it is $\frac1{1-x}$.

![Figure 3. The models of days 2, 5 and 10, and the curve to which they go. Beyond the two dashed lines they go their own ways.](figs/04-en.svg)

Oliver held a finger on the board at 0 and moved it slowly to the right. It settled there, and a little farther on it settled too. "And if somebody sends us other numbers in front of the powers?" he asked. The light of the lamp made a round spot on the board, and outside it one could see nothing. How far does an endless polynomial shine?
