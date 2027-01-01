---
title: Which Circle Fits the Bend?
form: 2
quote: "Not sharp at all. I have been round it every day, and I only fell over twice."
by: "Barsev, asked about the bend below the gate"
---

The sign said SHARP BEND, and it was Oliver's work. He had painted it in the morning and nailed it to the gate. By noon three people had complained. The boy of the post had seen it, slowed down, and found the bend quite mild. A man with a long ladder had seen it, kept going, and was still stuck. The mule Perhaps had eaten the letter P.

"Sharp compared with what?" asked Alice.

Oliver said that one saw it. Barsev said that from where he was one did not. So they needed a number for the bend.

## What a circle does

In the last section Alice had walked the path so that her arrow was always $1$ long. Such an arrow can only turn. So she asked how much it turns in one metre, and she began with the simplest bend there is, the one that is the same everywhere.

Whoever walks once round a circle turns once, by the angle $2\pi$, whether the circle is large or small. But on the large one there is more way to do it.

| Radius of the circle, metres | 0.5 | 1 | 2 | 10 |
|---|---:|---:|---:|---:|
| Once round, metres | $\pi$ | $2\pi$ | $4\pi$ | $20\pi$ |
| Turned in all | $2\pi$ | $2\pi$ | $2\pi$ | $2\pi$ |
| Turned in one metre | 2 | 1 | 0.5 | 0.1 |

![Figure 1. One metre of walking on two circles. On the small one the arrow turns much, on the large one little.](figs/01-en.svg)

The last row is always $1$ divided by the radius. So a circle of radius $r$ gets the **bend number** $\frac1r$. A small circle bends sharply and has a large number. A straight road has the number $0$, and one may think of it as a circle whose radius is larger than every number.

## The bend below the gate

The bend itself was no circle. The road there lies flat on the meadow, and somebody had laid a low wall at its edge exactly along the curve $y=x^2$, with one metre as the unit. All pictures of it are maps, seen from above. "Up" on the map means only a larger $y$. The place $(0,0)$ we call the **tip** of the bend. The arrow has the slope $2x$. So Alice could look up its angle at two places, and the metres between them come from the last section. She divided the angle by the metres.

| Piece of the bend, values of $x$ | Turned | Metres | Turned in one metre |
|---|---:|---:|---:|
| −0.1 to 0.1 | 0.3948 | 0.2013 | 1.961 |
| −0.01 to 0.01 | 0.0400 | 0.0200 | 2.000 |
| 0.4 to 0.6 | 0.2013 | 0.2833 | 0.711 |
| 0.49 to 0.51 | 0.0200 | 0.0283 | 0.707 |

(The last column is calculated before the others are rounded.) At the tip the bend has the number $2$, and half a metre to the side only about $0.707$. So each place in the bend has its own number.

"Then a circle must fit there," said Oliver. "With $2$ the radius is a half." He went off and came back with Barsev's salt barrels, or rather with their lids. There were three sizes.

## Lids in the bend

They laid the lids flat on the ground and pushed them into the bend, up to the tip. The radii were $0.3$, $0.5$ and $1$ metre. A lid that touches the tip has its middle at $(0,r)$, and it must not cut through the wall anywhere. Here is a test at $x=0.1$. There the wall has $y=0.1^2=0.0100$, and the edge of the lid has $y=r-\sqrt{r^2-0.1^2}$. The edge needs the larger $y$.

| Lid, radius | $y$ of its edge at $x=0.1$ | $y$ of the wall | What happens |
|---:|---:|---:|---|
| 0.3 | 0.0172 | 0.0100 | goes in, and rocks |
| 0.5 | 0.0101 | 0.0100 | goes in, and lies snug |
| 1 | 0.0050 | 0.0100 | does not get to the tip |

One test at $x=0.1$ does not speak for the other places. But the place $(x,x^2)$ of the wall is at least as far from $(0,r)$ as the radius says exactly if $x^2\ge2r-1$. This follows from Pythagoras. For $r\le\frac12$ it is true at each $x$. For a larger lid it fails close to the tip.

![Figure 2. Three lids in the bend y = x², seen from above. The small one has room on both sides, the one with radius 1/2 lies close to the wall, the large one does not reach the tip.](figs/02-en.svg)

The large lid sat between the two sides of the wall, with a gap before the tip. Oliver gave it a kick to help. It jumped out, rolled down the meadow on its edge, and came to rest against Perhaps, who licked off the salt.

Then they moved half a metre to the side, to the place $(\frac12,\frac14)$, where the number is smaller and the circle should be larger. None of the three lids would do. So Oliver sawed a round board and planed its edge until it was the largest one that could touch this place from inside. Its radius was $0.707$. Happily he pushed it in, and it did not move at all.

"It fits," he said. Alice looked at the other side. The board touched the wall at $(\frac12,\frac14)$, but also at $(-\frac12,\frac14)$. It was simply jammed. That it had the radius $0.707$, and the bend the number $0.707$, was an accident. The largest lid depends on both sides of the wall. The bend number depends on one place only.

## Three places close together

Through two places there are many circles. Through three that are not in a line there is exactly one. So Alice took the place at $x=\frac12$ and one on each side of it, at the distance $h$ in $x$. She drew the circle through all three, and then she let them come closer.

| Distance $h$ | 0.5 | 0.3 | 0.1 | 0.01 |
|---|---:|---:|---:|---:|
| Radius of the circle | 1.4252 | 1.4156 | 1.4142 | 1.4142 |

The radius comes to $\sqrt2\approx1.4142$, and the middle comes to $(-\frac12,\frac54)$. And $\frac1{\sqrt2}\approx0.707$ is just the number from the arrow. Here the arrow and the three places agree. That they agree in every bend, you must take on trust. This circle is called the **osculating circle**, and *osculari* is Latin for "to kiss".

![Figure 3. Three places on the bend, and the circle through them. When the outer two move in, it becomes the circle of radius √2.](figs/03-en.svg)

But no lid of this size goes in here. The circle crosses the wall at the very place where it kisses it. On the one side of $(\frac12,\frac14)$ the bend gets sharper and lies inside the circle, on the other side it gets milder and lies outside. At the tip the bend is milder on both sides, and only therefore the lid of radius $\frac12$ went in so nicely.

![Figure 4. Left, the jammed lid of radius 0.707. In the middle, the kissing circle of radius √2. Right, its small square drawn larger: at the place (1/2, 1/4) the circle goes through the wall.](figs/04-en.svg)

::: {.verse}
**The Jammed Lid**

| He pushed a lid into the bend,
|     It touched on either side.
| "It fits!" he told his thoughtful friend.
|     "It's stuck," his friend replied.
|
| "A lid needs room, and everywhere,
|     And stops at either wall.
| How sharp it bends just here, or there,
|     It cannot tell at all."
:::

## With any clock

Nobody wants to look for metre marks first each time. Let the path be $(x(t),y(t))$ with any clock. Its arrow is $(x',y')$, and the direction of the arrow is the angle whose tangent is $m=\frac{y'}{x'}$. By N1 the angle changes $\frac1{1+m^2}$ times as fast as $m$, and the quotient rule gives the rate of $m$. So the angle changes at the rate

$$\frac1{1+(y'/x')^2}\cdot\frac{x'y''-y'x''}{x'^2}=\frac{x'y''-y'x''}{x'^2+y'^2}$$

for each unit of time. We want it for each metre. In a unit of time one goes as many metres as the speed says, so we divide by the speed once more:

$$k=\frac{x'y''-y'x''}{(x'^2+y'^2)^{3/2}}.$$

The bottom is the speed to the power three. Where the arrow points straight up, $\frac{y'}{x'}$ makes no sense, but there one measures the angle from the other axis and gets the same. For the bend, $x=t$ and $y=t^2$. Then $x'=1$, $x''=0$, $y'=2t$ and $y''=2$, and so $k=\frac2{(1+4t^2)^{3/2}}$. At $t=0$ this is $2$. At $t=\frac12$ it is $\frac2{2^{3/2}}=\frac1{\sqrt2}$. A place that is $2$ metres to the side has only $0.029$ left. There the road is almost straight, although its line on the map is very steep.

## Left and right

The number $k$ can have a minus. We agree, once for all: if the walker's arrow turns to the left, $k$ is positive, and if it turns to the right, $k$ is negative. Here is a path that does both, $y=x^3-x$, walked from left to right.

| At $x$ | −1 | −0.58 | 0 | 0.58 | 1 |
|---|---:|---:|---:|---:|---:|
| $k$, about | −0.54 | −3.46 | 0 | 3.46 | 0.54 |

![Figure 5. The path y = x³ − x with its teeth. At (0, 0) the teeth change sides.](figs/05-en.svg)

In the picture a tooth stands on the outer side at many places, and it is longer where the bend is sharper. First the path turns to the right, then to the left. In between, at $(0,0)$, the number is $0$ and changes its sign. A place where $k$ changes its sign is called an **inflection point**. The number $0$ alone is not enough: the curve $y=x^4$ has $k=0$ at $x=0$, and it turns to the left on both sides.

A single place with the number $0$ does not make a road straight. But if the number is $0$ along a whole piece, then the arrow never turns there, and the piece is straight.

For a path in space there is no left and no right, and no plus or minus either. There one uses only the size of the number, how much the arrow of length $1$ turns in each metre. It is written $\kappa$. The usual name of the bend number is **curvature**.

## The road so far

![Figure 6. From the turning arrow to a number for each place, and from the number to a circle.](figs/06-en.svg)

In the evening a new sign hung on the gate. It said 2, and below it, smaller, 1/2 m. The man with the ladder found it very helpful. Oliver had another question. If somebody tells him the bend number at every metre, with plus and minus, he can walk a flat path with his eyes shut, because he always knows how far to turn before the next step. But the stairs round the tower bend by the same amount everywhere, just like a circle, and still do not come back to where they began. What has one forgotten to tell him?

## The mathematical secret

> Let $\boldsymbol\gamma$ be a regular curve with a continuous second derivative, and let $\mathbf T(s)$ be its unit tangent at the metre $s$.
>
> **Curvature.** $\kappa(s)=\lVert\mathbf T'(s)\rVert$. A circle of radius $r$ has $\kappa=\frac1r$ everywhere. A piece of a curve has $\kappa=0$ everywhere exactly if it is straight.
>
> **In the plane, with any clock.** For $\boldsymbol\gamma(t)=(x(t),y(t))$ the curvature with its sign is
>
> $$k=\frac{x'y''-y'x''}{(x'^2+y'^2)^{3/2}},\qquad\kappa=|k|,$$
>
> positive where the path turns to the left. For a graph $y=f(x)$ it is $\frac{f''}{(1+f'^2)^{3/2}}$.
>
> **Osculating circle.** Where $\kappa>0$, the circle with the same tangent, on the side to which the path bends, with the radius $\frac1\kappa$. It is the limit of the circles through three places of the curve that come together there.

How to read the signs: $\kappa$ is the Greek letter kappa, and it is never negative. In $\mathbf T'(s)$ the derivative is taken by metres, and not by hours. In the formula for $k$ the strokes are derivatives by the clock $t$, one stroke for the first and two strokes for the second. The power $3/2$ means: take the square root, and then the third power.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Curvature, the bend number | How far the arrow turns in one metre | Say how sharp, without a ladder |
| Circle | $1$ divided by the radius | Compare each bend with a lid |
| Osculating circle | Through three places that come together | See the bend as a circle |
| The jammed lid | It touches at two places | Do not mix up "largest lid" and "best circle" |
| Sign | Left is plus, right is minus | Find the place where the bend changes sides |
| $k=0$ on a whole piece | The arrow sleeps | Know that the piece is straight |

## Think about it

1. Find the bend number of the curve $y=\ln x$ at $x=1$. Does it turn to the left or to the right there, if one walks to the right? How large is the kissing circle?
2. The oval race track is $(2\cos t,\ \sin t)$. Its bend number is $\frac{2}{(4\sin^2t+\cos^2t)^{3/2}}$. How large is it at $(2,0)$, and how large at $(0,1)$?
3. Oliver draws the curve $y=x^2$ again, but all lengths doubled. What happens to the bend number at the tip?

::: {.answers}
**Answers.** 1. $f'=\frac1x$ is $1$ and $f''=-\frac1{x^2}$ is $-1$. So $k=\frac{-1}{2^{3/2}}\approx-0.354$. The curve turns to the right, and the circle has the radius $2\sqrt2\approx2.83$. 2. At $(2,0)$ we have $t=0$, and the number is $2$. At $(0,1)$ we have $\sin t=1$, and it is $\frac2{4^{3/2}}=\frac14$. At the ends of the long axis the track is eight times as sharp. 3. All radii are doubled too, also that of the kissing circle. It has the radius $1$ now, and the number is $1$ instead of $2$.
:::

## History notes

**A circle that kisses.** The word *osculating* for such a circle was used by Gottfried Wilhelm Leibniz in an article of 1686. An English dictionary of arts and sciences of 1728 explains it to everybody: a circle that touches a curve in this closest way is said to osculate, or kiss, the curve. It adds that Christiaan Huygens called the point of the kiss *osculum*. And an English lexicon of 1710 already knew the number: the curvatures of different circles are to one another inversely as their radii.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", entries "Osculating curve" and "Curvature", MacTutor History of Mathematics Archive.*

**The middles make a curve too.** Huygens wanted a pendulum clock that keeps time however wide the pendulum swings. For this he studied the curve on which the middles of all the kissing circles lie. In his book of 1673 on the pendulum clock he found this second curve for the bend $y=x^2$ and for the arch of the nail from section 3.2. For the arch the result is the same arch again, only moved.

*Source: J. J. O'Connor and E. F. Robertson, "Christiaan Huygens" and "Cycloid", MacTutor History of Mathematics Archive.*
