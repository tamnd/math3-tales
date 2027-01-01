---
title: Where Is the Mule at Three?
form: 2
quote: "I am never late. I am only somewhere else at the time."
by: "Perhaps, as her driver translates her"
---

Oats have to be punctual. The mule Perhaps, who belonged to the driver Barsev, ate hers at three in the afternoon, wherever she happened to be, and if there were no oats at three she sat down. Once she had sat down on a bridge, and the post had gone round by the valley for two days.

Barsev carried salt and flour from the last station up to the huts, and he was not a man for plans. He started each step, he said, from where he was. "Where will she be at three?" asked Alice, who was to bring the oats. Barsev pointed at the path. It lay on the slope like a dropped ribbon, and it crossed itself once.

"On the path," said Oliver. That was perfectly true, and nobody could do anything with it.

## The line and the hours

Barsev had one good habit. Whenever the station clock struck the half hour, he bent down and chalked the time on the nearest stone. So yesterday's walk was still lying about on the slope. The mule went the same way every day at the same hours, and Alice took a map with squares and went from stone to stone. The place $(0,0)$ on her map was a spring. East was to the right, north was up, and one square was a hundred steps.

She counted the time $t$ in hours from two o'clock. Then half past twelve is $t=-1.5$, one o'clock is $t=-1$, and three o'clock is $t=1$.

| Chalk on the stone | 12:30 | 1:00 | 1:30 | 2:00 | 2:30 | 3:00 | 3:30 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Time $t$ | −1.5 | −1 | −0.5 | 0 | 0.5 | 1 | 1.5 |
| East | 2.25 | 1 | 0.25 | 0 | 0.25 | 1 | 2.25 |
| North | −1.875 | 0 | 0.375 | 0 | −0.375 | 0 | 1.875 |

![Figure 1. On the left the path without its hours. On the right the same path with the chalk. One stone has two times.](figs/01-en.svg)

The left map tells you where the mule has been. Only the right one tells you where she is. At one o'clock she passed a tall stone, went round a patch of thistles, drank at the spring at two, and at three she was at the tall stone again. So that stone had two chalk marks, a 1 and a 3.

Between the marks there is a place for each time too, and Alice found two rules that gave all seven columns: east is $t\cdot t$, and north is $t\cdot t\cdot t-t$. Try half past two. East is $0.5\cdot0.5=0.25$, and north is $0.125-0.5=-0.375$. Two ordinary functions of the same clock, written side by side, are enough for a path that no single graph can draw. Over the one place $x=0.25$ on the east line this path passes twice.

A rule that gives a place for each time, without a jump, is called a **parametrized curve**. The time is the parameter. The places that it visits, all together and without the hours, are its **trace**.

Oliver was sitting beside the tall stone with the oats in his straw hat when the mule went by at one. He did not get up. Alice called that she was walking away. He said that she could walk where she liked, she would be back here at three, it was written on the stone. He had guessed the day before without looking, and today he had looked. He was right.

::: {.verse}
**Oliver Waits**

| The mule went by at one o'clock.
|     She did not stop to chat.
| And Oliver sat by the rock,
|     The oats inside his hat.
|
| "Run after her!" the others cried.
|     He said, "I won't. You'll see.
| The slope is steep, the slope is wide,
|     But she'll be here at three."
|
| She came at three, and came from where
|     She had not gone at one,
| And ate the oats with time to spare,
|     And half the hat, for fun.
:::

## One line, many walks

A trace forgets a good deal. Think of the rim of a clock face. The minute hand goes round it once in an hour. A beetle with more ambition goes round twice in an hour, and a beetle that dislikes clocks goes round once the other way. All three leave the same circle behind them. They are three curves with one trace, and after a quarter of an hour they are in three different places.

![Figure 2. Three walks round one circle, all from the top. After a quarter of an hour each walker has reached another place.](figs/02-en.svg)

Here are four rules that one meets again and again. In each of them $t$ is the clock.

| The path | Place at the time $t$ | What one sees |
|---|---|---|
| Straight on | $(1+3t,\ 2-4t)$ | Each hour adds the same step $(3,-4)$ |
| Round a post, radius $r$ | $(r\cos t,\ r\sin t)$ | One round takes the time $2\pi$ |
| Up a round tower | $(r\cos t,\ r\sin t,\ ct)$ | The same round, and the height $c\,t$ grows with the clock |
| The graph of $f$ | $(t,\ f(t))$ | One walks east evenly, and $f$ says how far north |

The third rule has three numbers, because it leaves the map and climbs. Nothing else changes.

## Which way is she facing?

At one o'clock and at three the mule stood at the same stone. Was it, then, the same thing happening twice? Alice asked what the mule would do next. She took the place at one o'clock, $(1,0)$, and a place a little later. The difference of two places is an arrow. Divided by the time, it says how many squares an hour the mule made on this short trip.

| Trip from one o'clock | New place | Gain east | Gain north | Gain in squares an hour |
|---|---|---:|---:|---|
| Half an hour | $(0.25,\ 0.375)$ | −0.75 | 0.375 | $(-1.5,\ 0.75)$ |
| A tenth of an hour | $(0.81,\ 0.171)$ | −0.19 | 0.171 | $(-1.9,\ 1.71)$ |
| A hundredth | $(0.9801,\ 0.019701)$ | −0.0199 | 0.019701 | $(-1.99,\ 1.9701)$ |

The shorter the trip, the closer the last column comes to $(-2,2)$. This arrow is called the **velocity** at one o'clock. Its length is the **speed**: $\sqrt{(-2)^2+2^2}\approx2.83$ squares an hour, by Pythagoras.

![Figure 3. Trips that start at one o'clock, each gain divided by its time. The grey arrows of the first two turn towards the orange arrow (−2, 2). The arrow of the third trip would lie almost on the orange one.](figs/03-en.svg)

There is a shorter way to it. The gain to the east never asks what the gain to the north is doing. So each coordinate has its own derivative, as in N1 Chapter 7, and the velocity is the pair of them. For $t^2$ and $t^3-t$ this gives the arrow $(2t,\ 3t^2-1)$. At $t=-1$ it is $(-2,2)$. At $t=1$ it is $(2,2)$.

![Figure 4. The tall stone at (1, 0) at one o'clock and at three. The place is the same, the arrows are not.](figs/04-en.svg)

So it was not the same thing twice. At one she faced north-west, to go round the thistles. At three she faced north-east, towards the huts. A velocity belongs to a time and not to a stone, and whoever asks for "the arrow at the tall stone" must say at which hour.

## A mule on a rope

Two arrows $(a,b)$ and $(c,d)$ stand at a right angle when $ac+bd=0$. That is the dot product of A1 Chapter 1. Barsev sometimes tied Perhaps to a post with a rope of length $5$, and when she walked with the rope tight she went round a circle. Suppose that she is at $(3,4)$, seen from the post. Which way can she go? If she gained anything in the direction of the rope, the rope would have to be longer. So she goes square to it, for example with the arrow $(-4,3)$, and indeed $3\cdot(-4)+4\cdot3=0$.

![Figure 5. The rope is tight, so the distance from the post does not change, and the velocity is square to the rope.](figs/05-en.svg)

This is true for each path that keeps one distance from a point, also in space, where it runs on a ball. The product rule of N1 works for the dot product: the change of (place · place) is twice (place · velocity). If the distance stays the same, this change is $0$, and so the place and the velocity stand square. We shall need it for other arrows that keep their length.

## The day the gate was shut

A low wall ran due east from the spring, and its gate was at the tall stone. On the next day somebody had shut this gate, so the mule had to find another path. She went down along the south side of the wall, turned at its end by the spring, and went back up along the north side. This time the chalk marks followed the rule $(t^2,\ t^3)$.

| Time $t$ | −1 | −0.5 | 0 | 0.5 | 1 |
|---|---|---|---|---|---|
| Place | $(1,-1)$ | $(0.25,-0.125)$ | $(0,0)$ | $(0.25,\ 0.125)$ | $(1,1)$ |
| Velocity $(2t,3t^2)$ | $(-2,3)$ | $(-1,\ 0.75)$ | $(0,0)$ | $(1,\ 0.75)$ | $(2,3)$ |

![Figure 6. The path of the shut gate, with the wall between its two halves. The arrows get shorter and shorter, are 0 at the tip, and grow again the other way.](figs/06-en.svg)

The path has a tip as sharp as a thorn. Oliver looked for the mistake in the rule, for some jump or break, and there is none. $t^2$ and $t^3$ are as well behaved as functions can be. The secret is in the third line: at two o'clock the velocity is $(0,0)$. A mule who stands still, if only for a moment, can turn on the spot and leave in any direction. Her velocity goes down to $0$ and up again, and it does not jump.

A curve whose velocity is never $0$ is called **regular**. Such a curve cannot make a thorn. The velocity has an east part and a north part, and at each time at least one of them is not $0$. Say it is the east part, and it is positive. The velocity has no jumps, so the east part stays positive for a while (that was Chapter 2). For that while the mule gains ground to the east and never turns back, so her path is a piece of an ordinary graph, with an ordinary tangent line in the direction of the arrow. With a negative part, or with the north part, it is the same to another side.

The rule works in one direction only. On a regular curve there is no thorn. But a rest need not leave one. By $(t^3,t^3)$ a mule goes along a perfectly straight path, and at $t=0$ she stands still on it for a moment. The trace does not show that either. The chalk would.

## The road so far

![Figure 7. From a rule for the places to the arrow. If the arrow is never 0, there is no thorn.](figs/07-en.svg)

::: {.verse}
**Chalk and Arrow**

| The line says where, the chalk says when,
| The arrow, how she hurries then.
| One stone has seen her twice this day,
| And twice she faced another way.
| The arrow goes with hour, not stone,
| So do not name the stone alone.
| But when she stops and has no pace,
| A thorn may grow in that one place.
:::

Oliver, without a hat, was looking along the loop from the 1 to the 3. He had walked it after all, to fetch the brim. How long is a path that has not a single straight piece in it, when every ruler in the world is straight?

## The mathematical secret

> A **parametrized curve** in $\mathbb R^n$ is a continuous map $\boldsymbol\gamma:[a,b]\to\mathbb R^n$, $\boldsymbol\gamma(t)=(\gamma_1(t),\dots,\gamma_n(t))$. Its **trace** is the set of all its points.
>
> **Velocity and speed.** If each $\gamma_i$ is differentiable, then
>
> $$\begin{gathered}\boldsymbol\gamma'(t)=\lim_{h\to0}\frac{\boldsymbol\gamma(t+h)-\boldsymbol\gamma(t)}h\\=(\gamma_1'(t),\dots,\gamma_n'(t))\end{gathered}$$
>
> is the velocity, and $\lVert\boldsymbol\gamma'(t)\rVert$ is the speed.
>
> **Constant distance.** If $\lVert\boldsymbol\gamma(t)\rVert$ does not change, then $\boldsymbol\gamma(t)\cdot\boldsymbol\gamma'(t)=0$ for each $t$.
>
> **Regular.** A curve with a continuous velocity is regular if $\boldsymbol\gamma'(t)\ne\mathbf 0$ for each $t$. Then it has at each time the tangent line through $\boldsymbol\gamma(t)$ in the direction of the **unit tangent** $\mathbf T(t)=\boldsymbol\gamma'(t)/\lVert\boldsymbol\gamma'(t)\rVert$.

How to read the signs: $\boldsymbol\gamma$ is the Greek letter gamma, and here it is the whole rule of the walk. $\boldsymbol\gamma(t)$ is one place, a list of $n$ numbers, with $n=2$ on the map and $n=3$ in space. The little stroke means the derivative, one for each coordinate. The double bars are the length of an arrow, the norm of Chapter 1. $\mathbf T$ is the velocity divided by its own length, so it shows only the direction and has the length $1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Parametrized curve | A chalk mark for each time | Say where something is, and when |
| Trace | The ribbon without the chalk | See the shape, and forget the clock |
| Velocity | Shorter and shorter trips, divided by their time | Know the direction and the pace at one time |
| Speed | The length of the arrow | Know how fast, whatever the direction |
| Tight rope | The arrow square to the rope | Use that a length does not change |
| Regular curve | No rest, and so no thorn | Be sure that there is a tangent line |

## Think about it

1. A snail goes by the rule $(1+3t,\ 2-4t)$. What is its speed? When and where does it cross the line on which north is $0$?
2. A beetle goes round by $(\cos 2t,\ \sin 2t)$, another by $(\cos t,\ \sin t)$. They have the same trace. What is different?
3. A mule walks by $(t^2,\ t^4)$ for $t$ from $-1$ to $1$. Which line does she walk on, and what does she do at $t=0$?

::: {.answers}
**Answers.** 1. The velocity is $(3,-4)$ at each time, so the speed is $\sqrt{9+16}=5$. North is $0$ when $2-4t=0$, that is at $t=\frac12$, and the place is $(2.5,\ 0)$. 2. The velocity of the first is $(-2\sin2t,\ 2\cos2t)$ with the length $2$, the speed of the second is $1$. The first is round in the time $\pi$, the second in $2\pi$. 3. North is the square of east, so she is on the curve $y=x^2$, and only on its right half, because $t^2$ is never negative. She comes down to $(0,0)$, stands still there for a moment, and goes back up on her own track.
:::

## History notes

**The point between two moving lines.** In October 1666 Isaac Newton wrote a small work about motion and curves. In it a curve is drawn by a point that moves. Two lines move, one gives the place across and the other the place up, and the point is where they meet. The speed up divided by the speed across gave him the direction of the tangent. Many mathematicians saw the work, but it was not published at the time. In Newton's calculus the flowing quantities are called fluents, and their rates fluxions. So the two coordinates that share one clock are as old as the calculus itself.

*Source: J. J. O'Connor and E. F. Robertson, "A history of the calculus", MacTutor History of Mathematics Archive.*
