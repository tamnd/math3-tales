---
title: The Branch He Forgot
form: 2
quote: "This box grows when somebody turns a crank. Please do not feed it."
by: "Label on a crate at the upper station"
---

Eighteen litres of apples fitted exactly into the crate, until Oliver gave the crank a little turn.

The crate belonged to the keeper of the cable, who did not like to own many crates and so had built one that grows. It had a square floor, four walls and a lid, and two cranks. Before the next ride the crate was to hold more apples. Oliver turned the first crank from 1 to 1.1, calculated for a moment, and put in 1.2 litres of apples. (A litre of apples is here a litre of room with apples in it, the gaps included.) It was not enough. The apples rolled from wall to wall and played skittles with each other. The keeper measured with a jug and came to a little more than 3 litres of new room.

Where did the room come from that Oliver did not know about?

![Figure 1. The crate grew, and Oliver brought apples for one part of it only. The crate is drawn larger than it is.](figs/01-en.svg)

## A tree with its root on top

The keeper knew her crate. The cranks stand at $s$ and $t$. The floor is a square with the side $x=s+t$ decimetres, and the walls are $y=st$ decimetres high. A cubic decimetre is a litre, so $z=x\cdot x\cdot y=x^2y$ litres go in. With $s=1$ and $t=2$ this is $x=3$, $y=2$ and $z=9\cdot2=18$.

She drew what hangs on what. On top stands $z$. From it one branch goes down to $x$ and one to $y$, since the room depends on both. And from each of them branches go down to $s$ and $t$. It looks like a tree that somebody has put on its head. Beside each branch she wrote how many times as much the upper letter changes as the lower one, here, with the cranks at 1 and 2.

![Figure 2. The tree of the crate. Two ways lead from z to s. The one on the right is the one that Oliver forgot.](figs/02-en.svg)

The floor side $x=s+t$ grows as much as $s$ does: slope 1. The height $y=st$ grows $t=2$ times as much as $s$. The room $x^2y$ has the slope $2xy=2\cdot3\cdot2=12$ for $x$, when the height stays as it is, and the slope $x^2=9$ for $y$, when the floor stays as it is.

Oliver had gone down the left branch only: $12\cdot1=12$ litres for each unit of the crank, so $12\cdot0.1=1.2$ litres. But there is a second way to $s$, through the height. This way gives $9\cdot2=18$, and it is the larger one. Together it is $12+18=30$, and for a turn of $0.1$ that makes 3 litres.

| From $z$ down to | Through the floor side $x$ | Through the height $y$ | Together |
|---|---:|---:|---:|
| the first crank $s$ | $12\cdot1=12$ | $9\cdot2=18$ | 30 |
| the second crank $t$ | $12\cdot1=12$ | $9\cdot1=9$ | 21 |

This is the **tree rule** for the chain rule: to find how $z$ changes with $s$, follow every way from $z$ down to $s$, multiply the slopes along each way, and add the ways. It needs the same condition as in 5.1. Each letter must be a differentiable function of the letters right below it, and all slopes are taken here.

::: {.verse}
**The Tree on Its Head**

| This tree grows downward from the top,
| With $z$ where roots should be.
| Take every way that ends in $s$,
| And leave the ways to $t$.
|
| Along a branch you multiply,
| From way to way you add.
| And Oliver, who missed a way,
| Got less than half, poor lad.
:::

## Two walls and a lid

The two ways can be touched. Let us see what was added when $s$ went from 1 to 1.1. The floor side went from 3 to 3.1, and the height from 2 to $1.1\cdot2=2.2$.

The floor became wider, so a slab stands at two of the walls. Each slab is 3 long, 2 high and $0.1$ thick, and holds $0.6$ litres. These two slabs are Oliver's $1.2$. The crate also became higher, so a slab lies under the lid. It is 3 long, 3 wide and $0.2$ thick, and holds $9\cdot0.2=1.8$ litres. This is what Oliver had forgotten.

![Figure 3. The new room, drawn to scale. Left, the crate from above with the two slabs at the walls. Right, the crate from the side with the slab under the lid.](figs/03-en.svg)

The crate now holds $3.1^2\cdot2.2=21.142$ litres. That is $3.142$ more, and the slabs explain 3 of it. The last $0.142$ sits in the edges, where the slabs do not reach each other. Why may one forget it? Because each piece of an edge is small in two directions at once, and the piece in the corner even in three.

| Turn of $s$ | New room in truth | 30 times the turn | In the edges |
|---:|---:|---:|---:|
| 0.1 | 3.142 | 3 | 0.142 |
| 0.01 | 0.301402 | 0.3 | 0.001402 |
| 0.001 | 0.030014 | 0.03 | 0.000014 |

Each time the turn becomes 10 times smaller, the edges become about 100 times smaller. So the number 30 is the exact slope at this place, as the rule says.

## The sign that does not say everything

In books this is written $\frac{\partial z}{\partial s}=\frac{\partial z}{\partial x}\frac{\partial x}{\partial s}+\frac{\partial z}{\partial y}\frac{\partial y}{\partial s}$. The round sign $\partial$ means that only one letter moves. For $\frac{\partial z}{\partial x}$ the letter $x$ moves and $y$ stands still. For $\frac{\partial z}{\partial s}$ the crank $s$ moves and the crank $t$ stands still. The sign does not show which letters stand still, so one has to know it. The tree tells it.

The keeper had learned this on an evening in autumn. On that evening it grew colder everywhere on the mountain, at each mast by $0.05$ degrees per minute. At the same time cabin 1 went towards the glacier, 200 metres per minute, and there each 100 metres cost $0.3$ degrees. The cold $w$ depends on the place $x$ and on the time $t$. But the place depends on the time too. So the letter $t$ hangs at the tree twice: once below $x$, and once directly below $w$.

![Figure 4. The evening tree. The time reaches the cold on two ways. At a mast only the direct way is open.](figs/04-en.svg)

| Who reads the thermometer | Through the place | Directly through the time | Degrees per minute |
|---|---:|---:|---:|
| a mast, which stands still | $-0.3\cdot0=0$ | $-0.05$ | $-0.05$ |
| cabin 1 | $-0.3\cdot2=-0.6$ | $-0.05$ | $-0.65$ |

The mast shows $\frac{\partial w}{\partial t}=-0.05$: the time runs, the place is held. The cabin shows $\frac{dw}{dt}=-0.65$: the time runs and carries the place along. Both divide a change of the cold by the same piece of time, but the cabin has one way more on the tree.

## A level path for the mule

From the upper station the crate rides on a mule to the hut and beyond. If the path is level, no apple rolls out. How does one find a level path on a map of heights?

On the map of the hut $x$ counts the kilometres to the east and $y$ those to the north. The map has a rule for the height in metres:

$$h(x,y)=1200+100(3x-x^3)+100(3y-y^3)$$

Its slopes, in metres per kilometre, are $300(1-x^2)$ to the east and $300(1-y^2)$ to the north. The crate waits at the place $(\frac12,0)$. The height there is $1200+150-12.5=1337.5$ metres, and the slopes are $300\cdot\frac34=225$ to the east and $300$ to the north.

The level path is a line on which $y$ depends on $x$. So the height hangs on $x$ twice, directly and through $y$, as the cold hung on the time. If the path goes $m$ kilometres to the north for each kilometre to the east, the two ways add up to

$$225+300\cdot m.$$

On a level path this must be 0. So $m=-\frac{225}{300}=-\frac34$. For 10 metres to the east one goes $7.5$ metres to the south.

The keeper tried it. With the 10 metres to the east alone one would stand more than 2 metres higher. With the $7.5$ metres to the south as well, the rule of the map gives about $1337.485$ metres. That is one and a half centimetres too low, because the keeper walked straight on, while the true level path bends a little. For a tenth of the walk, 1 metre to the east, the mistake is only a hundredth as large, about $0.15$ millimetres.

![Figure 5. The level line of 1337.5 metres on the map of the hut. The arrow of the slopes stands square to it. The short board shows the direction 10 to the east, 7.5 to the south.](figs/05-en.svg)

The sum $225\cdot1+300\cdot(-\frac34)=0$ is also the dot product of the gradient $(225,300)$ and the direction $(1,-\frac34)$ of the path. It is 0, so the two stand at a right angle. This is the reason for what Chapter 4 told us about the gradient and its contour lines: along a level line the height does not change, because the two ways, here $225$ and $-225$, cancel.

One does not need the line as a formula for this trick. Nobody had to solve the equation of the map for $y$. It is called **implicit differentiation**, because $y$ is hidden in an equation and is differentiated all the same.

But we divided by 300, the slope to the north. At the place $(2,1)$ this slope is $300(1-1^2)=0$, and the slope to the east is $300(1-2^2)=-900$. The two ways give $-900+0\cdot m$, and no $m$ makes this 0. The level path runs due north there, and for a moment it makes no way to the east at all. And one thing we have taken on trust: that near $(\frac12,0)$ there is a level path, and that it has a slope. Chapter 8 shows that this is true near each place where the slope to the north is not 0, if the slopes change without a jump.

![Figure 6. The level line of 1200 metres through (2, 1). It consists of an oval and a straight line. At (2, 1) the slope to the north is 0, and the path runs due north.](figs/06-en.svg)

## The road so far

![Figure 7. The steps of this tale, and two places where one must take care.](figs/07-en.svg)

Oliver fetched the missing apples. The mule set out with a full crate, and nothing rolled. The keeper looked after them for a long time, as far as the last bend. "I know how steep it is at each place," she said, "but I have no list of the heights." How much higher can the mule stand in the evening, if all one knows is that the slope was never more than so and so much?

## The mathematical secret

> **Classical form of the chain rule.** If $x=x(s,t)$ and $y=y(s,t)$ are differentiable at $(s,t)$, and $z=f(x,y)$ is differentiable at the place $(x,y)$ that belongs to it, then
> $$\frac{\partial z}{\partial s}=\frac{\partial z}{\partial x}\frac{\partial x}{\partial s}+\frac{\partial z}{\partial y}\frac{\partial y}{\partial s}.$$
>
> **A direct way and a way through $x$.** If $w=f(x,t)$ and $x=x(t)$ are differentiable, then
> $$\frac{dw}{dt}=\frac{\partial f}{\partial x}\frac{dx}{dt}+\frac{\partial f}{\partial t}.$$
>
> **Level lines.** If a differentiable curve $\gamma$ stays on a level line of a differentiable $f$, then $\nabla f(\gamma(t))\cdot\gamma'(t)=0$.
>
> **Implicit differentiation.** If $F(x,\phi(x))=0$, where $F$ and $\phi$ are differentiable, and $\frac{\partial F}{\partial y}\ne0$ at the place, then
> $$\phi'(x)=-\frac{\partial F/\partial x}{\partial F/\partial y}.$$

In the first line $z$ and $f$ are the room of the crate. In the second one $f$ is the rule for the cold, and $w$ is what the cabin reads. In the last one $\phi$ (phi) is the name of the level path as a function: $\phi(x)$ is the $y$ of the path that belongs to $x$, and $\phi'(x)$ is our $m$. For the mule one takes $F$ as the height minus $1337.5$, so that the path is where $F=0$. All slopes of $F$ are taken at the place $(x,\phi(x))$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Tree | The letter that we ask about stands on top | See what depends on what |
| Every way counts | Two walls and a lid: $12+18=30$ | Miss no part of the change |
| The rest in the edges | $0.142$, then $0.0014$ | Know why the slope is exact |
| $\frac{dw}{dt}$ and $\frac{\partial w}{\partial t}$ | The cabin and the mast | Say what stands still |
| Level path | $225+300m=0$ | Find a direction without solving an equation |

## Think about it

1. Let $z=xy$ with $x=s^2$ and $y=s+t$. Find $\frac{\partial z}{\partial s}$ at $s=1$, $t=1$ with the tree.
2. The place $(1,2)$ lies on the curve $x^3+y^3=9$. Which slope does the curve have there?
3. On the cold evening a cabin comes back from the glacier, also with 200 metres per minute. What does its thermometer do?

::: {.answers}
**Answers.** 1. Here $x=1$ and $y=2$. The slopes are $y=2$ for $x$ and $x=1$ for $y$, and below them $2s=2$ and $1$. So $2\cdot2+1\cdot1=5$. 2. The slopes of $x^3+y^3-9$ are $3x^2=3$ and $3y^2=12$, so the slope is $-\frac3{12}=-\frac14$. 3. Through the place it gets $-0.3\cdot(-2)=0.6$ warmer per minute, and directly $0.05$ colder. So it rises by $0.55$ degrees per minute.
:::

## History notes

**A heap of brackets.** Leonhard Euler and others wrote a partial derivative with the ordinary $d$ and put it in brackets. In 1786 Adrien-Marie Legendre used the round $\partial$ for it, in order to avoid every ambiguity, as he wrote, but then he gave the sign up again. Carl Gustav Jacob Jacobi brought it back in 1841. He complained that a heap of brackets is a burden for the reader and for the writer, and that he therefore preferred the sign $d$ for the ordinary change and the sign $\partial$ for the partial one.

*Source: Jeff Miller and contributors, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics Archive. C. G. J. Jacobi, "Ueber die Functionaldeterminanten" (1841), German edition by P. Stäckel, 1896.*
