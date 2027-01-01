---
title: The Pinwheel on the Hillside
form: 2
quote: "Our pinwheel turns in every wind that has a reason. Yours has none."
by: "Edmund & Sons, reply to a complaint"
---

Oliver lay in the grass and blew, and as long as he blew the pinwheel turned.

It was not one of those with bent blades, which go round in every wind from the front. Its four paper blades were flat and stood round an upright stick, like the small wheel of the stream warden. When he blew past the stick on one side, it ran. When he stood up and left it to the wind, it stopped, and the wind up here pulled at his coat. It was the same with the other pinwheels on the slope. He had already written to the maker before breakfast.

The wind was of a special kind. When the morning sun warms this slope, the air climbs it. At each place it goes straight up where the slope is steepest, and the steeper the slope, the stronger it blows. Let us take it that the wind keeps to this exactly. A real one does so only roughly.

![Figure 1. Two kinds of wind. Oliver blows past one side of the stick, and the pinwheel turns. In the wind of the slope the other one stands still. The frame shows Oliver's pinwheel from above.](figs/01-en.svg)

## Once round on a slope

Alice drew a map. On it $x$ counts hundreds of metres to the east, $y$ hundreds of metres to the north, and the height $f(x,y)=x^2y$ counts tens of metres. The arrow of the steepest rise, the gradient of Chapter 4, is $\nabla f=(2xy,x^2)$, and this arrow is the wind.

To learn what a wheel does, one goes round and counts the wind along the way, as in the first tale. Here that is easy, because Chapter 12 showed that the wind of a hill gives on each path just what one climbs on it. For the square with the corners $(1,1)$, $(2,1)$, $(2,2)$ and $(1,2)$ one only needs the heights at the corners.

| Side of the square | Height at its start | Height at its end | Wind along the way |
|---|---:|---:|---:|
| going east | $1$ | $4$ | $+3$ |
| going north | $4$ | $8$ | $+4$ |
| going west | $8$ | $2$ | $-6$ |
| going south | $2$ | $1$ | $-1$ |
| all round | $1$ | $1$ | $0$ |

![Figure 2. The slope from above. On each thin line the height is the same, and the blue arrows are the wind. The bold numbers in the corners are heights, and those on the orange arrows are the climbs.](figs/02-en.svg)

Whoever comes back to the same place stands at the same height again. So each walk that closes gives $0$, on this hill and on any other, and a small walk gives $0$ per area. However one holds the stick, the wheel stands still.

The wind of a hill may well be stronger on one side than on the other. In our square it is $6$ along the north side and only $3$ along the south side, but the two other sides make up for the difference. With Oliver's breath nothing makes up for it. Go once round his stick. On one side you have the breath behind you, on the other side the air is still, and on the two ways across it blows from the side. So the sum is not $0$, and this breath is not the wind of any hill.

One also sees it in the three numbers of the curl. In space a hill is a number $f$ at each place $(x,y,z)$, like the temperature in a wall, and its wind is the arrow $\nabla f$. The first number of $\operatorname{curl}\nabla f$ is

$$\frac{\partial}{\partial y}\,\frac{\partial f}{\partial z}-\frac{\partial}{\partial z}\,\frac{\partial f}{\partial y}=0.$$

Both terms ask for two steps, one north and one up, in different order. By Schwarz's theorem from Chapter 6 the order does not matter if these second derivatives are continuous. The two other numbers are $0$ for the same reason. On our slope the third one is $2x-2x$. So $\operatorname{curl}\nabla f=\mathbf 0$.

## The cage among the turnings

The warden had her cage with her, and she asked something else. In moving water there is a curl at each place, an arrow. All these arrows together are again a field. Does the cage find springs in it?

Take water that runs only north, with the speed $xyz$, so $\mathbf F=(0,xyz,0)$. Its curl is $\mathbf G=(-xy,0,yz)$. And let the cage be large, a cube with all three numbers from $0$ to $1$. On the east wall $x=1$, and there $-y$ flows out, on average $-\frac12$. On the top $z=1$, and there $y$ flows out, on average $\frac12$.

| Wall of the cube | $\mathbf G$ outwards | In all |
|---|---:|---:|
| east | $-y$ | $-\frac12$ |
| top | $y$ | $+\frac12$ |
| west, north, south and bottom | $0$ | $0$ |
| all six | | $0$ |

The $0$ has a reason. By Stokes the number of each wall is the round sum of $\mathbf F$ along its four sides, walked against the clock as seen from outside. Six walls have $24$ sides, but a cube has only $12$ edges. So each edge is walked twice, for the wall on its one side and for the wall on its other side, once there and once back. It is Oliver's bag again, this time with corners.

![Figure 3. The cube and three of its walls. Each orange walk goes against the clock as seen from outside. Along the blue edge the walk on the south wall goes up and the walk on the east wall goes down.](figs/03-en.svg)

Nothing in this depended on the field or on the size of the cube. So out of each small cage flows $0$, and $0$ per volume is also $0$. For each field $\mathbf F$ with continuous second partial derivatives

$$\operatorname{div}\operatorname{curl}\mathbf F=0.$$

With the letters one gets six second derivatives, and by Schwarz they fall out in pairs. Gradient, curl and divergence thus make a chain, and two neighbouring steps in it always give $0$. If one leaves out the middle step, this is not so. Then $\operatorname{div}\nabla f$ is the Laplacian from the heat in the wall, and for $x^2y$ it is $2y$.

![Figure 4. The chain. Two steps that follow each other give 0.](figs/04-en.svg)

::: {.verse}
**No Reason to Turn**

| The wind went up the hill by day
|     And took the steepest track.
| Whoever climbs along his way
|     Will lose it coming back.
|
| The wheel stood still and did not care
|     How hard the wind might blow.
| What drove it here was held back there,
|     And so it did not go.
:::

## Is there always a hill?

The reply of Edmund & Sons came at noon, and Oliver read it twice. If the wheel turns only for a reason, he thought, then a wheel that stands still must be proof of a hill. He set out to look for the hill in the second pond, the one with the hole. There too the small wheel stands still at every place away from the hole.

In many lands he would have been right. Suppose that there is a place $A$ from which one can go straight to every other place without leaving the land. Such a land is called **star-shaped**. Let the curl be $0$ in it. Go straight from $A$ to $p$, count the wind along the way, and call this sum the height of $p$. Is the wind of this hill our wind? Take a place $q$ quite near $p$. The triangle with the corners $A$, $p$ and $q$ lies in the land, and no curl goes through it. By Stokes its round sum is $0$. So the height of $q$ minus the height of $p$ is just the wind along the small step from $p$ to $q$. The hill rises at each place as the wind says.

![Figure 5. Left a land in which A sees every place. The walk from A to p, on to q and back to A gives 0. Right the height one collects round the hole. After one round it is larger by 2π at the same place.](figs/05-en.svg)

Round the hole of the pond there is no such place $A$, for behind the hole lies what one does not see. And one trip round it gives $2\pi$. After each round one would be $2\pi$ higher at the same place, as on a spiral stair. But a hill has only one height at each place.

In space the hole of the pond counts as a whole upright pole. If only one point is missing, there is still a hill. For a net in any hoop round the point can be pulled past it, and so every round sum is $0$. The light of the candle $\frac1{r^3}(x,y,z)$ is bad only at the flame, its curl is $0$, and it has a hill: the height $-\frac1r$.

## Is it always a turning?

From the stick that stands still we went back to a hill. Can one go back from the empty cage too? If the cage finds nothing anywhere, is the field then the curl of some other field? In a box without gaps it always is. For $(0,0,1)$ one finds at once more than one answer.

| Field | What it does | Curl |
|---|---|---|
| $\bigl(-\frac12y,\frac12x,0\bigr)$ | turns like a plate | $(0,0,1)$ |
| $(-y,0,0)$ | runs west, the faster the further north | $(0,0,1)$ |
| $(0,x,0)$ | runs north, the faster the further east | $(0,0,1)$ |

![Figure 6. Three fields, seen from above. At each place the small wheel turns equally fast in all three.](figs/06-en.svg)

Any two of them differ by the wind of a hill, which a wheel does not notice. The second minus the first is $\bigl(-\frac12y,-\frac12x,0\bigr)$, and that is the gradient of $-\frac12xy$. For other fields without springs there is a recipe. It stands in the box below.

And here a single missing point does harm. In the light of the candle the cage finds nothing at any place away from the flame. If this light were a curl, nothing in all would go through a closed bag round the flame. But $4\pi$ goes through it. So it is the curl of no field around the flame.

| The field is good in | No wheel turns: is there a hill? | No cage finds a spring: is it a curl? |
|---|---|---|
| a box without gaps | yes | yes |
| space without a pole | not always, $2\pi$ | yes |
| space without a point | yes | not always, $4\pi$ |

The two yeses beside a hole are taken on trust here. Which kind of hole spoils which question is a subject of its own, and volume G4 begins with it.

## The road so far

![Figure 7. From a pinwheel that stands still to the question which fields come from others.](figs/07-en.svg)

With the reply there was a second pinwheel, one with bent blades, "for winds without a reason". It turned all afternoon. In the evening the warden put a soup bowl, a strip of paper and a torch on the kitchen table. How much of the stream can one try out with these three things?

## The mathematical secret

> **A hill turns no wheel:** if $f$ has continuous second partial derivatives, then $\operatorname{curl}\nabla f=\mathbf 0$.
>
> **Turnings have no springs:** if $\mathbf F$ has continuous second partial derivatives, then $\operatorname{div}\operatorname{curl}\mathbf F=0$.
>
> **Back to the hill:** if $\mathbf F$ has continuous first partial derivatives and $\operatorname{curl}\mathbf F=\mathbf 0$ on an open star-shaped region, then $\mathbf F=\nabla f$ for some $f$.
>
> **Back to the turning:** let $\mathbf G=(G_1,G_2,G_3)$ have continuous second partial derivatives and $\operatorname{div}\mathbf G=0$ in an open box, and let $(x_0,y_0,z_0)$ lie in it. Then $\operatorname{curl}\mathbf A=\mathbf G$ for $\mathbf A=(A_1,A_2,0)$ with
> $$\begin{gathered}A_1=\int_{z_0}^zG_2(x,y,t)\,dt-\int_{y_0}^yG_3(x,s,z_0)\,ds,\\A_2=-\int_{z_0}^zG_1(x,y,t)\,dt.\end{gathered}$$

The letters $t$ and $s$ only run along the way from $z_0$ to $z$ and from $y_0$ to $y$. One finds the recipe if one tries a field whose third part is $0$. Then the first number of its curl is only $-\partial A_2/\partial z$, and the second is only $\partial A_1/\partial z$. They have to be $G_1$ and $G_2$, so one adds these up along $z$. The integral with $G_3$ is put in so that the third number is right at the height $z_0$. At other heights the third number is $G_3(x,y,z_0)$ minus the integral of $\partial G_1/\partial x+\partial G_2/\partial y$ from $z_0$ to $z$. Because $\operatorname{div}\mathbf G=0$, that sum is $-\partial G_3/\partial z$, and so the third number becomes $G_3(x,y,z)$. Here too one takes a rate of change under the integral sign, as in the last tale. Such a field $\mathbf A$ is called a **vector potential** of $\mathbf G$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Up and down give $0$ | Four corners with the heights $1,4,8,2$ | Know without a calculation that a gradient has no curl |
| Each edge twice | The cube with $24$ sides and $12$ edges | Know that a curl has no springs |
| Build the hill by walking | The triangle $A$, $p$, $q$ | Find the height from the wind |
| A spiral stair | $2\pi$ higher at the same place | Look for holes before one says "hill" |
| The same turning, other fields | The plate and the two layers | Know that a hill may always be added |

## Think about it

1. Is $(yz,xz,xy)$ the wind of a hill? If so, which one?
2. Oliver says that he knows a field with the curl $(x,y,-z)$, and another one with the curl $(x,y,-2z)$. Which of the two do you not believe? Find the other one with the recipe, starting from $(0,0,0)$.
3. Two hills on the same land, which is all in one piece, have the same wind everywhere. How can they differ?

::: {.answers}
**Answers.** 1. The curl is $(x-x,\ y-y,\ z-z)=\mathbf 0$, and all of space is star-shaped. So there is a hill, and $xyz$ is one. 2. The first. Its divergence is $1+1-1=1$, and a curl has no springs. For $(x,y,-2z)$ it is $0$. The recipe gives $A_1=yz$, because $G_3=0$ at the height $z_0=0$, and $A_2=-xz$. Check: the curl of $(yz,-xz,0)$ is $(x,\ y,\ -z-z)$. 3. Only by a fixed height. The difference of the two has the wind $\mathbf 0$, so on no path does one climb in it, and it is the same everywhere.
:::

## History notes

**Tubes that do not stop in the water.** In 1858 Hermann von Helmholtz, then a professor of anatomy and physiology, published a paper on the motion of a perfect fluid in Crelle's Journal. He drew lines along the axis about which the fluid turns at each place, and bundles of such lines, which he called vortex tubes. He showed that such a tube must close up or run to the edge of the fluid. He also described two rings on one axis that turn the same way. The rear one shrinks, moves faster and slips through the front one, and then the game is repeated with the parts exchanged. At first the paper got little attention. Later it marked the work of Tait and Thomson.

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Ludwig Ferdinand von Helmholtz", MacTutor History of Mathematics.*
