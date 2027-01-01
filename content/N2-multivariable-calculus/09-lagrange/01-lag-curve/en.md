---
title: Beside the Summit
form: 2
quote: "This bench may be moved to any place on the path. It may not be moved to the summit. People have tried."
by: "Work order, glued under the bench"
---

The mender of paths came up the hill with a bench on her back and four screws between her teeth, so it took a while to find out what she wanted. She looks after the paths above the last station of the railway. One of them is straight, and it runs past the summit without going up to it.

On the bench was a brass plate, and on the plate stood HIGHEST POINT OF THIS PATH. The engraver had been quicker than the surveyors. The plate was finished, it had cost more than the bench, and now somebody had to find the place that belonged to it.

Alice unrolled the map. In the middle of it stands a hut, at the place $(0,0)$. The first number of a place says how many kilometres it lies east of the hut, the second how many it lies north. The thin lines on the map are contour lines: each of them joins places of the same height. The summit is at $(1,1)$ and has $1600$ metres. The path crosses the map from the northwest to the southeast. One kilometre north of the hut it passes $(0,1)$, one kilometre east of the hut it passes $(1,0)$, and everywhere on it the two numbers add up to $1$:

$$x+y=1$$

![Figure 1. The map of the hut, with a contour line for every 50 metres. The stronger lines carry their height. The orange path runs past the summit.](figs/01-en.svg)

Such a rule, which says where one may stand, is called a **constraint**. The highest among the allowed places is a **constrained maximum**, and the lowest a constrained minimum. The whole mountain has its summit. But what is the highest place for somebody who may not leave the path?

## A path without a highest point

Oliver knew how one finds a highest place. In Chapter 7 a flat board was laid on the mountain, and at a summit it lies level, because the ground there rises in no direction. On this map there are four places with a level board: the summit $(1,1)$, the hollow $(-1,-1)$ and the two passes $(1,-1)$ and $(-1,1)$. The sums of their numbers are $2$, $-2$, $0$ and $0$. None of them is $1$, so none of them lies on the path.

"Then your path has no highest point," said Oliver, "and you can take the bench home again." The mender of paths sat down on it.

She walks this path every day, and every day there is a place at which she stops puffing and starts to whistle. So Alice calculated. The height on this map, in metres, is

$$h(x,y)=1200+100\,(3x-x^3+3y-y^3)$$

and on the path she could write $1-x$ for $y$. The cubes cancel, and what is left is $h=1475-300\left(x-\frac12\right)^2$. (Far away at the western edge of the map, at $(-2,1)$, this formula gives $1600$ metres once more. In this tale nobody goes there, but in the fifth one it will matter.)

| Place on the path | $(0,1)$ | $(\frac14,\frac34)$ | $(\frac12,\frac12)$ | $(\frac34,\frac14)$ | $(1,0)$ |
|---|---:|---:|---:|---:|---:|
| Height in metres | 1400 | 1456.25 | **1475** | 1456.25 | 1400 |

![Figure 2. The heights along the path. The middle is the highest place, and to both sides the path only goes down. The heights are strongly stretched: in truth the path climbs only 75 metres on the 700 metres from (0, 1) to the bench.](figs/02-en.svg)

A square is never below $0$. So no place on the path is higher than $1475$ metres, and the bench belongs at $(\frac12,\frac12)$. They carried it there. But the ground under it did not lie level at all. Whoever sat on the bench had the mountain rising in front of his nose, and the tea ran to one side of the cup.

## Crossing and touching

So the best place of a path is not a place where the mountain is level. How can one recognize it then, if nobody has a formula? Look at the contour lines through two places of the path.

![Figure 3. Left: at (1/4, 3/4) the path crosses a contour line. Right: at (1/2, 1/2) it touches one. The higher ground is shaded.](figs/03-en.svg)

At $(\frac14,\frac34)$ the path crosses the line of $1456.25$ metres. On one side of this line the ground is higher, on the other side lower. The path goes from the one side to the other, so one of its two ways leads up, and this place is not the highest.

At $(\frac12,\frac12)$ the path comes to the line of $1475$ metres, touches it and turns away again. The higher ground lies beyond the line, and the path has no piece there. At the best place the path and the contour line have **the same direction**.

This can be measured with arrows. In Chapter 4 each place got an arrow, the gradient, which is written $\nabla h$. Its two numbers are the slopes to the east and to the north, it points up the steepest way, and it stands square to the contour line. On this map it is

$$\nabla h(x,y)=\big(300(1-x^2),\ 300(1-y^2)\big)$$

in metres of height for one kilometre, which is the same as millimetres for one metre. Now take a small step along the path: one metre east and one metre south. At $(\frac14,\frac34)$ the arrow is $(281.25,\,131.25)$. One metre east lifts us by about $281$ millimetres, one metre south lowers us by about $131$, and together we gain $150$. In signs this is the dot product of the arrow with the step $(1,-1)$.

| At the place | the arrow of the height is | and the step southeast gives |
|---|---:|---:|
| $(0,1)$ | $(300,0)$ | $+300$ mm |
| $(\frac14,\frac34)$ | $(281.25,\,131.25)$ | $+150$ mm |
| $(\frac12,\frac12)$ | $(225,225)$ | $0$ |
| $(\frac34,\frac14)$ | $(131.25,\,281.25)$ | $-150$ mm |
| $(1,0)$ | $(0,300)$ | $-300$ mm |

![Figure 4. The arrows of the height at the five places. Only at the bench does the arrow stand square to the path.](figs/04-en.svg)

As long as the step gains something, one should go on. Where it loses, one should go back. At the best place it gives $0$, and a dot product of $0$ means that the arrow stands at a right angle to the path. The mountain still rises there by $225$ metres a kilometre to the east and as much to the north. But it rises straight away from the path, and that way is not allowed.

## The path has an arrow too

The number $x+y$ is also a kind of height. It is $0$ at the hut, $1$ on the path and $2$ at the summit. So the path is a contour line too, the line of height $1$ on a slanted board. The arrow of this board is $(1,1)$ everywhere, and it stands square to the path everywhere. We shall call it the arrow of the path. It is the arrow of the rule $x+y=1$ and points across the path. It does not show which way one walks.

At the bench, then, two arrows stand square to the same path: $(225,225)$ from the mountain and $(1,1)$ from the rule. On a flat map only one line stands square to a path at a given place. So both arrows lie on this line, and one of them is a multiple of the other:

$$(225,225)=225\cdot(1,1)$$

At $(\frac14,\frac34)$ no number does this. To make $(281.25,\,131.25)$ out of $(1,1)$ one would need $281.25$ and $131.25$ at the same time.

Does this also hold for a path that bends? The second path of the mender runs in a circle over a wide, flat pass. Let $x$ and $y$ count hundreds of metres from the middle of this pass. Then the path is $x^2+y^2=2$, and the ground is $x\cdot y$ metres higher than the middle. At the time $t$ the mender is at $(\sqrt2\cos t,\ \sqrt2\sin t)$. Her height is $2\cos t\sin t$, and this is $\sin 2t$, a wave that swings between $-1$ and $1$. One round has two highest places, $(1,1)$ and $(-1,-1)$, and two lowest ones, $(1,-1)$ and $(-1,1)$.

The arrow of the height $xy$ is $(y,x)$, the arrow of $x^2+y^2$ is $(2x,2y)$:

| Place | Height | Arrow of the height | Arrow of the path | On one line? |
|---|---:|---:|---:|---|
| $(\sqrt2,0)$ | $0$ | $(0,\sqrt2)$ | $(2\sqrt2,0)$ | no, here it still rises |
| $(1,1)$ | $1$ | $(1,1)$ | $(2,2)$ | yes, with the number $\frac12$ |
| $(-1,1)$ | $-1$ | $(1,-1)$ | $(-2,2)$ | yes, with the number $-\frac12$ |

![Figure 5. The round path on the pass. At four places it touches a contour line, and there the two arrows lie on one line.](figs/05-en.svg)

The lowest places pass the test too. The arrows say that the path neither climbs nor falls at this place. Whether the place is high or low, they do not say.

## What the walk needs

On the circle we had a formula that says where the mender is at each time $t$. For most paths nobody has such a formula. But we do not need the whole walk, only a small piece of it that goes through the best place. At this place the height must have the rate $0$, since otherwise one way or the other would lead up. And this rate is the dot product of the arrow with the velocity, by the chain rule of Chapter 5. Only the walker must not stop there. While she stands still her velocity is $(0,0)$, and then the dot product is $0$ at any place, good or bad, and tells us nothing.

Chapter 8 promised such a piece. Where the arrow of the constraint is not $0$, the path is near this place a smooth curve: one of the two numbers can be calculated from the other, even if nobody finds the formula. This is the implicit function theorem, and we use it here without proving it again.

![Figure 6. Three paths on the same slope, which rises to the top of the picture. Left: an end. Middle: the path touches and goes through. Right: the path touches and turns back.](figs/06-en.svg)

Two things can still go wrong. If a gate closes the path at $(\frac14,\frac34)$ and the mender comes from $(0,1)$, then the highest place she can reach is the gate. She crosses a contour line there, and the arrow is not square to the path. At an end there is only one way, and the argument needs two.

And a path that touches may still go on upwards. On the path $y=x^3$, on ground with the height $y$, the walker is at $-\frac18$ for $x=-\frac12$, at $0$ for $x=0$ and at $\frac18$ for $x=\frac12$. At $(0,0)$ the path runs for a moment along the contour line of height $0$, and then it goes through to the higher side. So touching does not prove that a place is the highest. It only gives us a short list of places to look at.

With that one can use any hiking map, without a single formula. Follow the trail with a finger. As long as it crosses contour lines, it climbs or falls. Its highest point is at an end, at a sharp corner, at a place where it touches a contour line, or at a place where the ground itself is level: a trail may go right over a summit.

## The road so far

![Figure 7. From the brass plate to the two arrows.](figs/07-en.svg)

The bench was screwed on at $(\frac12,\frac12)$, a little crooked because of the slope, and the mender of paths sang while she polished the plate.

::: {.verse}
**The Bench**

| The tea runs over to one side,
| And so does every bun.
| I searched the path, both far and wide,
| For higher ground. There's none.
|
| The mountain goes on climbing still
| The summit is quite near.
| But on the path, go where you will,
| It's all downhill from here.
:::

Oliver read on the map: the arrow of the mountain is $225$ times the arrow of the path. He had checked that the number is right, but he could not say what it was the number of. It is no height, for the bench stands at $1475$ metres. Two hundred and twenty-five of what?

## The mathematical secret

> **Constrained extremum.** Let $S$ be the set of places with $g(x,y)=c$. The function $f$ has a local maximum on $S$ at $\mathbf a$ if $f(\mathbf x)\le f(\mathbf a)$ for all $\mathbf x$ in $S$ near $\mathbf a$. With $\ge$ it is a local minimum.
>
> **Along a walk.** Let $\boldsymbol\gamma$ be a walk in $S$ with $\boldsymbol\gamma(0)=\mathbf a$, defined for times before and after $0$ and differentiable at $0$. If $f$ is differentiable at $\mathbf a$ and has a local extremum on $S$ there, then
> $$\nabla f(\mathbf a)\cdot\boldsymbol\gamma'(0)=0.$$
>
> **In the plane.** Let $f$ and $g$ have continuous partial derivatives, and let $\nabla g(\mathbf a)\neq\mathbf 0$. If $f$ has a local extremum on $S$ at $\mathbf a$, then there is a number $\lambda$ with
> $$\nabla f(\mathbf a)=\lambda\,\nabla g(\mathbf a).$$

How to read the signs: $\mathbf a$ and $\mathbf x$ are places, $f$ is the height and $g(x,y)=c$ is the constraint, for example $x+y=1$. The Greek letter $\boldsymbol\gamma$, gamma, is the walk, and $\boldsymbol\gamma'(0)$ is its velocity at the time $0$. The letter $\lambda$, lambda, is the number between the two arrows, $225$ at the bench. "Local" means that one compares only with the places nearby. A path can have several local maxima of different heights, and then one has to compare them.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Constraint | The path past the summit | Say where one may stand |
| Constrained maximum | A bench on a slope | Ask for the best among the allowed places |
| Crossing | One of the two ways goes up | See that a place is not the best |
| Touching | The path and the contour line have the same direction | Find the places that can be the best |
| Two arrows on one line | $(225,225)$ and $(1,1)$ | Write the touching as an equation |
| An end, a path that goes through | The gate, and $y=x^3$ | Know when the test is not enough |

## Think about it

1. A path runs along $x-y=0$ over the map of the hut. Which places on it can be the highest or the lowest, if we leave out its ends? Use the arrows.
2. On the round path, what does a small step along the path bring at $(\sqrt2,0)$, if one walks counterclockwise? Use the arrow $(0,\sqrt2)$.
3. On a hiking map a trail crosses the line of $900$ metres, and later it crosses the same line again. In between it meets no sharp corner and no end, it goes over no summit, no hollow and no pass, and it does not stay on the line. What must there be between the two crossings?

::: {.answers}
**Answers.** 1. The arrow of $x-y$ is $(1,-1)$. So we need $300(1-x^2)=-300(1-y^2)$ with $y=x$, and this gives $1-x^2=0$. The places are $(1,1)$ and $(-1,-1)$, the summit and the hollow. Here the best place of the path is the summit itself, and the number between the arrows is $0$. 2. There the path runs exactly north, and the arrow $(0,\sqrt2)$ points north too. The height is in metres and the distance in hundreds of metres, so the ground rises by $\sqrt2\approx1.41$ metres for a hundred metres of path. 3. A place at which the trail touches a contour line: it leaves the height of $900$ metres and comes back to it, so it has a highest or a lowest point on the way.
:::

## History notes

**A book without pictures.** In 1788 Joseph-Louis Lagrange printed a book on mechanics in Paris. He had written it in Berlin. In the notice at its front he says that the reader will find no figures in this work. The methods in it need no constructions and no geometrical or mechanical arguments, only algebraic operations that follow a regular course. The rule with the number between two arrows stands in this book, as a rule for calculating. He did not draw the touching of two lines, so this tale does it for him, in Figure 3.

*Source: J.-L. Lagrange, "Méchanique analitique", Paris 1788, notice at the front, scan at archive.org; "Joseph-Louis Lagrange", MacTutor History of Mathematics Archive.*
