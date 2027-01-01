---
title: Around, Out and Up
form: 2
quote: "Turn until you see the cow, then walk two hundred metres. If the cow has moved, wait."
by: "Directions in the guest book of the hut"
---

Three messages came about Oliver's hat, and each named a different place.

Oliver had last seen it on the pasture round the upper station. The hut reported a hat 100 metres to the west and 173 metres to the north of the station. The keeper of the cable, who sits in the station, had written down: 200 metres away, a third of a turn to the left, counted from the east. The goat neighbour had seen one too, also 200 metres away, but two thirds of a turn to the right. Oliver drew a sensible conclusion. He packed three lunches, for three walks, and was pleased about so many hats.

Why did he eat all three lunches at the same place?

![Figure 1. Three messages and three lunches.](figs/01-en.svg)

## One place, many names

The upper station is the point $(0,0)$ today, and one unit is 100 metres. The hut names a place by two ways, $x$ to the east and $y$ to the north. Its message is the place $(-1,\sqrt3)$, because $\sqrt3$ is about $1.73$.

The keeper sits in the middle and sees all round her. She names a place by the distance $r$ and by the turn from the east to the left. For the turn, books take the Greek letter $\theta$, read theta. She measures it by the way that it makes on a circle with the radius 1. One unit of this measure is called a **radian**. So a full turn is $2\pi$, about $6.28$, and a third of it is $\frac{2\pi}{3}$. A turn to the right is negative. These two numbers are the **polar coordinates** of the place, and one gets back to the map by

$$x=r\cos\theta,\qquad y=r\sin\theta.$$

| Message from | In its own words | On the map |
|---|---|---|
| the hut | 1 to the west, $\sqrt3$ to the north | $(-1,\,\sqrt3)$ |
| the keeper | $r=2$ and $\theta=\frac{2\pi}{3}$ | $(-1,\,\sqrt3)$ |
| the neighbour | $r=2$ and $\theta=-\frac{4\pi}{3}$ | $(-1,\,\sqrt3)$ |

For a third of a turn the cosine is $-\frac12$ and the sine $\frac{\sqrt3}{2}$, and twice that gives the place of the hut. The neighbour turned the other way round and came to the same ray. Somebody who first turns once right round also ends there. So one may add full turns to the turn of a place, or take them away. At the station itself the distance is 0, and there every turn is as good as any other. The middle has no fixed turn.

![Figure 2. Three ways of naming one hat. Blue the hut, orange the keeper, green the neighbour.](figs/02-en.svg)

## Fields between rings and rays

The keeper has fenced the pasture in her own way, with rings at the distances 1, 2, 3 and 4 and with twelve rays. Each goat should get a field one unit deep and a twelfth of a turn wide. "The same for each," said the keeper. The goats in the inner fields did not think so.

A step outwards of the size $\Delta r$ is $\Delta r$ long, wherever one stands. But a small turn $\Delta\theta$ leads along a circle, and there the way is $r\cdot\Delta\theta$, at the distance 4 four times as long as at the distance 1. The two steps stand square to each other. So a small field has nearly the area

$$r\cdot\Delta r\cdot\Delta\theta.$$

With the distance $r$ of the middle of the field this is even exact. For a field is what is left of a large sector, like a piece of pie, when one takes a small sector away. Up to the ring $b$ the sector has the area $\frac12b^2\,\Delta\theta$, up to the ring $a$ it has $\frac12a^2\,\Delta\theta$. The difference is $\frac12(b^2-a^2)\,\Delta\theta=\frac{a+b}{2}\cdot(b-a)\cdot\Delta\theta$, and $\frac{a+b}{2}$ is the distance of the middle. One square unit is a hectare. A twelfth of a turn is $\frac{2\pi}{12}$, about $0.52$.

| Field between the rings | Middle distance $r$ | Area $r\cdot1\cdot\frac{2\pi}{12}$, hectares |
|---|---:|---:|
| 0 and 1 | 0.5 | 0.26 |
| 1 and 2 | 1.5 | 0.79 |
| 3 and 4 | 3.5 | 1.83 |

The matrix of slopes from 5.2 knows this factor too. Its first column says how $x=r\cos\theta$ and $y=r\sin\theta$ change with $r$, and its second column how they change with $\theta$:

$$J=\begin{bmatrix}\cos\theta&-r\sin\theta\\\sin\theta&r\cos\theta\end{bmatrix}$$

The determinant is

$$\cos\theta\cdot r\cos\theta-(-r\sin\theta)\cdot\sin\theta=r(\cos^2\theta+\sin^2\theta)=r.$$

At the hat the columns are $(-\frac12,\frac{\sqrt3}{2})$ and $(-\sqrt3,-1)$, and the determinant is $\frac12+\frac32=2$, just the distance of the hat.

![Figure 3. Left the keeper's list, where all fields look alike. Right the pasture. The same two fields are coloured.](figs/03-en.svg)

::: {.verse}
**Three Letters and a Hat**

| The first one counted west and north,
| The next one turned, then went,
| The third one turned the other way,
| One hat is all they meant.
|
| A step straight out has equal length
| Wherever you may stand.
| The same small turn is long far out
| And short when near at hand.
:::

## And up

If one adds the height $z$ to $r$ and $\theta$, one has **cylindrical coordinates**. A small block of air over the field is $\Delta z$ high, and so its volume is $r\cdot\Delta r\cdot\Delta\theta\cdot\Delta z$.

The people on the glacier watch balloons, and they do it with two turns. They, too, count from the station. First comes the distance $\rho$, read rho, in a straight line through the air. Then comes the turn $\varphi$, read phi, from straight up down to the balloon. The last number is the turn $\theta$ of its shadow on the map. These are **spherical coordinates**.

One balloon hangs at the distance $\rho=10$, a twelfth of a turn away from straight up. Here $\sin\varphi=\frac12$ and $\cos\varphi$ is about $0.866$. So the shadow is $10\cdot\frac12=5$ away from the station, and the height is about $8.66$.

How large is a small block of air there? It has three sides that stand square to each other:

- outwards $\Delta\rho$,
- downwards along the big arc $\rho\cdot\Delta\varphi$,
- sideways $r\cdot\Delta\theta$ with the distance $r=\rho\sin\varphi$ of the shadow, because sideways the balloon goes round on the circle of its shadow.

![Figure 4. The balloon, its shadow and the two turns. The small block of air at the balloon is drawn apart and much too large.](figs/04-en.svg)

With $\Delta\rho=0.1$ and both turns $0.01$ the sides are $0.1$, $0.1$ and $0.05$, so 10, 10 and 5 metres. That makes about 500 cubic metres. In general the volume is about

$$\rho^2\sin\varphi\cdot\Delta\rho\cdot\Delta\varphi\cdot\Delta\theta.$$

One need not learn this by heart, because it is the polar step twice:

- From $\rho$ and $\varphi$ to $z=\rho\cos\varphi$ and $r=\rho\sin\varphi$. This happens in the upright plane, $\theta$ stays, and the factor is the distance $\rho$.
- From $r$ and $\theta$ to $x=r\cos\theta$ and $y=r\sin\theta$. This happens on the map, $z$ stays, and the factor is the distance $r$.

By 5.2 the factors of two steps in a row are multiplied, and $\rho\cdot r=\rho\cdot\rho\sin\varphi=\rho^2\sin\varphi$. Straight up, $\varphi=0$, the turn of the shadow is not fixed, just as in the middle of the pasture.

## The same ground in two languages

At the place $(3,4)$, which is 5 away from the station, the ground rises by 10 metres for each 100 metres to the east, and by 5 to the north. What does the keeper say about it?

For one step outwards she goes $\frac35$ to the east and $\frac45$ to the north. By the chain rule the height grows by $10\cdot\frac35+5\cdot\frac45=6+4=10$. When she turns, she goes along the circle, square to the line from the station. That line leads 3 to the east and 4 to the north. Turned by a quarter to the left, it leads 4 to the west and 3 to the north, and this is her way for each unit of turn. The second column of the matrix says the same: $-r\sin\theta=-4$ and $r\cos\theta=3$. So the height changes by $-10\cdot4+5\cdot3=-25$.

That sounds steep. But the number $-25$ belongs to a whole unit of turn, and at the distance 5 this is a way of 500 metres. For each 100 metres sideways the ground falls by 5.

| The hut says | The keeper says |
|---|---|
| 10 to the east | 10 outwards |
| 5 to the north | $-25$ per unit of turn, so $-5$ per 100 metres |
| $10^2+5^2=125$ | $10^2+(-5)^2=125$ |

The gradient is one arrow on the ground, and both take it apart into two pieces that stand square to each other. So by Pythagoras both find the same length, $\sqrt{125}$, about $11.2$ metres for each 100. And one can go back: 10 outwards make $(6,8)$, 5 to the right make $(4,-3)$, and together they are $(10,5)$.

![Figure 5. One arrow, two ways to take it apart. Blue the hut: 10 east and 5 north. Orange the keeper: 10 outwards and 5 to the right.](figs/05-en.svg)

Now for the mountain of 5.5 with its strange marks. Its rule was $x^3-3xy^2$. In the keeper's language this is $r^3(\cos^3\theta-3\cos\theta\sin^2\theta)$, and the bracket is $\cos3\theta$. For by the rule for the cosine of a sum

$$\begin{gathered}\cos(2\theta+\theta)=\cos2\theta\cos\theta-\sin2\theta\sin\theta\\[4pt]=(\cos^2\theta-\sin^2\theta)\cos\theta-2\sin\theta\cos\theta\sin\theta\\[4pt]=\cos^3\theta-3\cos\theta\sin^2\theta\end{gathered}$$

So the height is

$$r^3\cos3\theta.$$

One sees the three ridges at once: in one turn $3\theta$ goes round three times. Outwards the slope is $3r^2\cos3\theta$. For each unit of turn it is $-3r^3\sin3\theta$, and divided by $r$ this is $-3r^2\sin3\theta$. The squares add up to $9r^4$, since $\cos^2+\sin^2=1$. So the steepness is $3r^2$, and the turn is gone from it. On each circle the model is equally steep all the way round, on the ridges, in the valleys and between them. At $(2,1)$ we have $r^2=5$ and the steepness 15, and the arrow $(9,-12)$ of 5.5 does have the length $\sqrt{81+144}=15$. In $x$ and $y$ it takes more work to see this.

## The road so far

![Figure 6. From the hat to the steepness of a circle.](figs/06-en.svg)

The hat lay on a fence post, where Oliver had hung it up himself so as not to lose it. He ate the first lunch for the hut, the second for the keeper and the third for the neighbour. Afterwards he was too full to walk far, and so they all went to the keeper's workshop behind the engine house. The machine with the two handles still stood there. Can one turn both handles so that a dial does not notice?

## The mathematical secret

> **Polar coordinates.** $x=r\cos\theta$, $y=r\sin\theta$ with $r>0$. The turn $\theta$ is fixed up to multiples of $2\pi$. The determinant of the Jacobian matrix, in the order $r,\theta$, is $r$.
>
> **Slopes.** Let $u(x,y)$ be differentiable and $v(r,\theta)=u(r\cos\theta,\,r\sin\theta)$. Then
> $$\frac{\partial v}{\partial r}=\cos\theta\,\frac{\partial u}{\partial x}+\sin\theta\,\frac{\partial u}{\partial y},$$
> $$\frac{\partial v}{\partial\theta}=-r\sin\theta\,\frac{\partial u}{\partial x}+r\cos\theta\,\frac{\partial u}{\partial y},$$
> $$\lVert\nabla u\rVert^2=\Bigl(\frac{\partial v}{\partial r}\Bigr)^2+\frac{1}{r^2}\Bigl(\frac{\partial v}{\partial\theta}\Bigr)^2.$$
>
> **Cylindrical coordinates.** $r,\theta$ and the height $z$, in this order, with the determinant $r$.
>
> **Spherical coordinates.** $x=\rho\sin\varphi\cos\theta$, $y=\rho\sin\varphi\sin\theta$, $z=\rho\cos\varphi$ with $\rho>0$ and $0<\varphi<\pi$. In the order $\rho,\varphi,\theta$ the determinant is $\rho^2\sin\varphi$.

Here $u$ is the height as the hut names it, $v$ the same height as the keeper names it, and $\nabla u$ is the gradient on the map. $r$ is the distance from the middle, or in space from the upright line through the middle, and $\rho$ is the distance in a straight line through the air. $\varphi$ is counted from straight up, so it is a quarter of a turn on the level of the station and half a turn straight below.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Polar coordinates | One hat, three messages | Name places from a middle |
| In the middle the turn is not fixed | Every direction is as good | Know where the names fail |
| Factor $r$ | Small fields inside, large fields outside | Turn steps into areas |
| Factor $\rho^2\sin\varphi$ | A block of air, 10 by 10 by 5 metres | Turn steps into volumes |
| Slopes change, the steepness stays | $10^2+5^2=10^2+(-5)^2$ | Translate gradients |
| The right language | $r^3\cos3\theta$ | See what $x$ and $y$ hide |

## Think about it

1. Name the place $(1,1)$ in the language of the keeper, in two ways.
2. A field lies between the distances 4 and 5 and has the turn $0.1$. How large is it?
3. At the place $(4,3)$ the ground rises by 2 to the east and by 1 to the north. What are the slopes outwards and for a unit of turn? Check the steepness.

::: {.answers}
**Answers.** 1. The distance is $\sqrt2$, and the turn an eighth, so $\frac{\pi}{4}$. Seven eighths to the right will do too, so $-\frac{7\pi}{4}$. 2. The middle distance is $4.5$, so $4.5\cdot1\cdot0.1=0.45$. 3. Outwards $2\cdot\frac45+1\cdot\frac35=\frac{11}{5}$. For a unit of turn one goes 3 to the west and 4 to the north, so $-2\cdot3+1\cdot4=-2$. Divided by the distance 5 this is $-\frac25$. The squares give $\frac{121}{25}+\frac{4}{25}=5=2^2+1^2$.
:::

## History notes

**Who turned first?** Isaac Newton described ten kinds of coordinates in a work on his method of fluxions, written about 1671, and polar ones were among them. But it was printed only in 1736. By then Jakob Bernoulli had long made them public, in a journal of 1691. The historian David Eugene Smith gives the idea to Gregorio Fontana, who was born only in 1735. The name was used by Italian writers of the 18th century. In English it is found in 1816, in a translation of a textbook by Lacroix.

*Source: Jeff Miller, Earliest Known Uses of Some of the Words of Mathematics (P), "Polar coordinates".*

**Which letter is which?** In this book $\varphi$ is the turn from straight up and $\theta$ the turn on the map. Many physicists do it the other way round and write $\theta$ for the turn from straight up. Some also write $r$ for $\rho$. So anyone who takes a formula from another book should first look at its picture. The encyclopedia MathWorld lists the habits of a dozen books and warns that one needs extreme care here.

*Source: Eric W. Weisstein, "Spherical Coordinates", MathWorld.*
