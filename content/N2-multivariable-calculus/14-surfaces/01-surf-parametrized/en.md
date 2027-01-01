---
title: Two Threads on the Cloth
form: 2
quote: "Lost: one tent. Last seen directly behind the patch that I was holding."
by: "Oliver, on the board beside the meadow"
---

Oliver sewed a patch onto nothing at all, and he did it with great care.

On Saturday three hundred guests were coming to the meadow for a feast, and since Monday morning Nell the sailmaker had been sewing the tents for them. She wears a pencil behind each ear and trusts a thread more than a number. The first tent stood already. It was round, with a mast in the middle, and Oliver had found a hole in it. He had measured where the hole was: two metres east of the mast, two metres north of it, half a metre above the grass. Then he went to cut a patch.

Nobody sews on a roof, so Nell let the tent down and dragged the cloth into the shade of a tree. Oliver came back with the patch and found his place at once. That no cloth was there any more he did not see. He held the patch in the air, two metres east, two metres north, half a metre up, and pushed the needle through it three times before he noticed that it was very easy.

![Figure 1. The place that Oliver had measured, before and after. The tent is cut through the mast and the hole.](figs/01-en.svg)

The cloth lay in the shade in a heap, and the hole was somewhere in it. How can one say where the hole is, so that it is still true when the tent stands, when it lies, and when it is folded up in a sack?

## Ask the thread

"Ask the thread," said Nell. All cloth is made of two kinds of thread. One kind runs along the cloth, the other kind runs across it, and through each place goes one of each. Nell had laid this cloth flat with the spot for the mast in the middle, and had drawn a coloured thread in at every metre. The blue ones run north, and a blue thread has the number $u$, its distance to the east of the middle. The orange ones run east, and an orange thread has the number $v$, its distance to the north. West of the middle $u$ is negative, and south of it $v$ is negative. A place between two coloured threads has numbers in between, such as $1.5$.

The hole was on blue thread 2 and on orange thread 2. So its address on the cloth is $(2,2)$, and the cloth can go where it likes: the address goes with it.

And when the tent stands? For this Nell had a line in her pattern book. Think of the cloth spread flat on the grass once more, with its middle at the foot of the mast. From there each place is lifted straight up, to the height $4.5-\frac12(u^2+v^2)$. So the address $(u,v)$ goes to this place, counted east, north and up from the foot of the mast:

$$\mathbf r(u,v)=\bigl(u,\ v,\ 4.5-\tfrac12(u^2+v^2)\bigr).$$

| Address on the cloth | $u^2+v^2$ | Place in space |
|---|---:|---|
| $(0,0)$, the top of the mast | $0$ | $(0,0,4.5)$ |
| $(1,1)$ | $2$ | $(1,1,3.5)$ |
| $(1,2)$ | $5$ | $(1,2,2)$ |
| $(2,2)$, the hole | $8$ | $(2,2,0.5)$ |
| $(3,0)$, at the edge | $9$ | $(3,0,0)$ |

The cloth is a disc of radius $3$, so $u^2+v^2$ is at most $9$, and at the edge the height is $0$: there the tent is fixed to the grass.

![Figure 2. The same threads on the cloth and on the tent. The hole is where blue thread 2 crosses orange thread 2, and this stays so.](figs/02-en.svg)

For this the cloth must stretch. From its middle to its edge it measures $3$ metres on the grass, and on the tent even a tight rope from the top to the edge is $\sqrt{3^2+4.5^2}\approx5.4$ metres long. Nell's cloth is woven loosely for just that purpose. How much cloth one has to pay for, is a question for Wednesday. Today the rule says only where each place goes.

A flat piece of cloth, together with a rule that sends each of its places into space, is called a **parametrized surface**. The two numbers $u$ and $v$ are its **parameters**. The word "surface" means the cloth alone, a skin without thickness, and not the room under it.

## A beetle on a thread

On orange thread 2, at the hole, sat a beetle. It walked along the thread to the east. If $v$ stays $2$ and only $u$ changes, only one number is left that can change, and that is a path in space as in Chapter 3, with $u$ as the time. The height on this thread is $4.5-\frac12(u^2+4)=2.5-\frac12u^2$.

How does the beetle move at the moment when it leaves the hole? For each metre of $u$ it goes one metre to the east, and it stays equally far north. Up and down one has to try:

| $u$ | Height $2.5-\frac12u^2$ | Change of height since $u=2$ | Change for each metre of $u$ |
|---:|---:|---:|---:|
| $2$ | $0.5$ | | |
| $2.1$ | $0.295$ | $-0.205$ | $-2.05$ |
| $2.01$ | $0.47995$ | $-0.02005$ | $-2.005$ |

The last column comes as near to $-2$ as one likes, and $-u$ at $u=2$ is indeed the slope of $2.5-\frac12u^2$. So on the orange thread the velocity at the hole is $(1,0,-2)$. In the same way a beetle on blue thread 2, which walks north, has the velocity $(0,1,-2)$. One writes these two arrows $\mathbf r_u$ and $\mathbf r_v$: the small letter names the number that runs while the other one waits.

![Figure 3. The two threads through the hole, each with its velocity arrow. In the tent the arrows are drawn half as long as they are. On the right is the orange thread alone.](figs/03-en.svg)

Both arrows end below the grass. An arrow says where one would be after one unit of time if one kept the speed, and it does not ask whether there is ground in the way.

A beetle that walks across the cloth on some other way changes $u$ and $v$ together. If $u$ grows by $a$ and $v$ by $b$ in each second, then its velocity in space is $a\,\mathbf r_u+b\,\mathbf r_v$: that is the chain rule of Chapter 5, which adds up what each number contributes. With $a=1$ and $b=-1$ this gives $(1,-1,0)$, and for a moment the beetle goes neither up nor down. So these two arrows are enough for each way over the cloth at this place.

## Twelve buttons for a ball

The second tent was to be a ball for the small children, with radius $2$. Here the cloth was a rectangle. Its two numbers were angles, as on the globe of Chapter 11. The tilt $\varphi$ (the Greek letter phi) says how far one has leaned away from straight up, from $0°$ to $180°$. The turn $\theta$ (theta) says how far one has gone round, from $0°$ to $360°$. At the tilt $\varphi$ one is at the height $2\cos\varphi$, seen from the middle of the ball, and $2\sin\varphi$ away from the line of the mast, and the turn shares out this distance between east and north:

$$\mathbf r(\varphi,\theta)=(2\sin\varphi\cos\theta,\ 2\sin\varphi\sin\theta,\ 2\cos\varphi).$$

Oliver was allowed to decorate it. He sewed twelve buttons along the upper edge of the rectangle, with equal gaps, and was pleased with the row. Then Nell pulled the cloth up into a ball. At $\varphi=0$ the sine is $0$, so whatever the turn is, the rule gives $(0,0,2)$. All twelve buttons sat on one point, one on top of the other.

![Figure 4. The rectangle and the ball. The whole orange edge becomes one point, and the two thick black edges meet in one line.](figs/04-en.svg)

The left and the right edge meet too, because after a full turn one is where one began: that is the seam. So on the edge of the cloth different addresses may come to the same place. Inside the rectangle this does not happen, and there each place of the ball has one address only. As in Chapter 11, this is allowed on the edge, which in the books is called the **boundary**. It is thin, and it will not matter when one measures.

Most of Nell's tents are made like the ball. She draws a line beside the mast, with the distance $g$ and the height $h$ at each place, and turns it round the mast. The place is then $(g\cos\theta,\ g\sin\theta,\ h)$. Oliver's row of buttons is what happens when $g$ is $0$.

| Cloth | Line beside the mast: $g$ and $h$ | The number on the line |
|---|---|---|
| Ball of radius $2$ | $2\sin\varphi$ and $2\cos\varphi$, half a circle | $\varphi$ from $0°$ to $180°$ |
| Round wall | $2$ and $s$, an upright line | $s$ from $0$ to $2$ |
| Pointed hat | $s$ and $2-s$, a slanted line | $s$ from $0$ to $2$ |
| Tyre | $3+\cos s$ and $\sin s$, a circle beside the mast | $s$ once round |

![Figure 5. Four lines beside the mast, and what each one makes when it is turned. The wall is open above and below.](figs/05-en.svg)

A tent with corners, such as a box, is sewn from several pieces. Each piece has its own two numbers, and as long as there are finitely many pieces this is allowed.

::: {.verse}
**Row of Buttons**

| I sewed a dozen in a row,
| Each one a hand apart.
| They pulled the cloth up, nice and slow,
| And ruined all my art.
|
| For at the top, turn as you may,
| You never leave the spot.
| Twelve buttons share one point today:
| A row is what they're not.
:::

## The tent that became a rope

After this Oliver wrote a rule of his own. It had two numbers, as it should: $(u+v,\ u+v,\ 0)$. Nell read it, took the place with the address $(1,2)$ in one hand and the place $(2,1)$ in the other, and brought both to $(3,3,0)$. Then she did the same with the other places. The whole square of cloth went onto a single line, like a rope.

![Figure 6. A square of cloth under Oliver's rule. Each of its places comes to the same line.](figs/06-en.svg)

"But it has two numbers," said Oliver.

So it has. Look at the two velocity arrows, though. If $u$ runs, the place moves with $(1,1,0)$. If $v$ runs, it moves with $(1,1,0)$ again. Both threads go the same way in space, so a beetle that wants to leave the line has no thread that would take it.

At the hole the arrows were $(1,0,-2)$ and $(0,1,-2)$, and neither is a multiple of the other. Where the two arrows have different directions, the cloth is spread out around the place, and everything that Nell does this week works there. Where they lie on one line, the arrows alone cannot tell what the cloth does. It may be a rope. It may also be spread out quite well, with unlucky numbers, as at the place with the twelve buttons. Then one has to look in another way.

## The road so far

![Figure 7. From a place in the air to two arrows on the cloth.](figs/07-en.svg)

Oliver went into the shade, followed blue thread 2 and orange thread 2 through the heap, and sewed his patch on where they met, this time with some resistance. Then the mast went up. He measured again. The patch was two metres east, two metres north and half a metre up, just where he had sewn in the morning.

Now each place of the cloth has two arrows, and together they say how the cloth lies there. Nell finds two arrows too many. She wants to push one single pole against the cloth so that it does not slip to any side. In which direction must it point?

## The mathematical secret

> **Parametrized surface.** Let $D$ be a closed and bounded region of the plane, and let $\mathbf r(u,v)=(x(u,v),\,y(u,v),\,z(u,v))$ be a rule whose slopes exist and change without a jump, on $D$ and a little beyond it. The surface is the set of all places $\mathbf r(u,v)$ with $(u,v)\in D$. The numbers $u,v$ are the **parameters**.
>
> This also allows the rope of Oliver. A place where $\mathbf r_u$ and $\mathbf r_v$ have two different directions is called **regular**. The rope has no regular place.
>
> **Coordinate curves.** If one parameter stays the same, $\mathbf r$ runs along a curve. The velocities of the two curves through a place are $\mathbf r_u=\dfrac{\partial\mathbf r}{\partial u}$ and $\mathbf r_v=\dfrac{\partial\mathbf r}{\partial v}$.
>
> **Graph** of a function $f$: $\mathbf r(x,y)=(x,y,f(x,y))$.
>
> **Surface of revolution**, with $g\ge0$: $\mathbf r(s,\theta)=(g(s)\cos\theta,\ g(s)\sin\theta,\ h(s))$, $0\le\theta\le2\pi$.
>
> **Sphere** of radius $a$: $\mathbf r(\varphi,\theta)=(a\sin\varphi\cos\theta,\ a\sin\varphi\sin\theta,\ a\cos\varphi)$, $0\le\varphi\le\pi$, $0\le\theta\le2\pi$.

Read $\mathbf r(u,v)$ as "where the address $(u,v)$ goes". The sign $\in D$ means "belongs to $D$", and $\partial\mathbf r/\partial u$ is the slope of each of the three numbers while $v$ is held still, as in Chapter 4. Here $2\pi$ is a full turn, $360°$, and $\pi$ is half of it. The tales often give an angle in degrees, because one can picture them. In the formulas of this chapter, whenever a slope or an integral is taken, angles count in radians: only then does the sine have the slope cosine. The box of Nell is made of several such surfaces, sewn together along their edges.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Parameters | The address of the hole on the cloth | Say where a place is, however the cloth lies |
| The rule $\mathbf r(u,v)$ | The cloth goes up, the numbers go with it | Describe a tent by a flat piece |
| Velocities $\mathbf r_u$, $\mathbf r_v$ | A beetle on each thread | Know every direction along the cloth |
| Edge | Twelve buttons on one point | Allow a pole or a seam at the edge |
| Turning a line | A line beside the mast | Make a ball, a wall, a hat and a tyre |
| Two different directions | Oliver's rope | Be sure that the cloth is spread out there |

## Think about it

1. Where on the standing tent is the place with the address $(-1,2)$? Which address has the place at the edge that is exactly north of the mast?
2. The rule $(2\cos\theta,\ 2\sin\theta,\ s)$ makes a round wall. What does one get if $\theta$ runs from $0°$ to $720°$ and not to $360°$?
3. Why can nobody describe the whole ball tent as a graph, with one height $f(x,y)$ for each spot of the ground?

::: {.answers}
**Answers.** 1. The sum of the squares is $1+4=5$, so the height is $4.5-2.5=2$, and the place is $(-1,2,2)$. The place at the edge in the north has the address $(0,3)$: at the edge the height is $0$, so it stays where it lay on the grass. 2. The same wall, but each place now has two addresses or more, and the cloth lies there double. For the shape this does not matter. Whoever counts cloth counts it twice. 3. Over the spot $(1,0)$ of the ground the ball has two places, one above the middle and one below it, with the heights $\sqrt3$ and $-\sqrt3$. A graph has only one height there. One needs two graphs, or the two angles.
:::

## History notes

**An offering for a tyre.** The shape of Nell's tyre was studied long ago. Proclus, a Greek writer on geometry, tells of a certain Perseus, who found the curves that appear when one cuts a tyre parallel to its axis. Proclus describes the surface itself just as Nell makes it: a circle is turned round a line that lies in its plane. Perseus is said to have written a verse about his discovery, in which he makes an offering to the gods. Nobody knows where he lived. It was after Euclid in any case, historians think, and more than two thousand years ago. What his verse means by "three curves upon five sections" is still discussed.

*Source: J. J. O'Connor and E. F. Robertson, "Perseus", MacTutor History of Mathematics.*
