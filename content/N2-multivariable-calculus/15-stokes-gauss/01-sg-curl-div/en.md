---
title: A Wheel and a Cage
form: 2
quote: "I have been looked at before, but never for a whole trip round a pond."
by: "The trout, from the frying pan"
---

The stream warden was frying a trout when the cat put to sea.

Her hut stands below the glacier, where many small streams come together, and she looks after the water. In front of the kitchen window lie two round ponds, each four metres wide. The first is a wooden vat on an old mill axle. The stream has driven it round since spring, and by now the water goes round with the wood, like a plate. The second has a wall of stone that stands still, and a hole in the middle of its floor. There the water runs out, and it circles round the hole, faster the nearer it comes.

Euclid, the black cat, had wanted to be a little nearer to the trout. He stepped on a tray with corks under it, and the tray left. It floated in the first pond, one metre from the middle, and it took him round once in about $6.28$ turns of the warden's small sand glass. His nose pointed at the frying pan when he started. Then it pointed at the glacier, at the woodshed and at the path, and at last at the pan again. He did not look pleased. So Alice lifted tray and cat over into the second pond, again one metre from the middle. There the water is just as fast, and the trip took just as long. But this time he looked at the trout all the way round.

![Figure 1. Two trips, one metre from the middle. The dark arrow is the direction of the nose. The pan is in the north.](figs/01-en.svg)

| The tray is | First pond, the nose points | Second pond, the nose points |
|---|---|---|
| east of the middle | north, at the trout | north, at the trout |
| north of the middle | west, at the glacier | north, at the trout |
| west of the middle | south, at the woodshed | north, at the trout |
| south of the middle | east, at the path | north, at the trout |

Oliver had always thought that water which goes round turns whatever floats in it. Here were two waters that went round, and only one of them turned the cat.

## A wheel with four paddles

The warden does not use cats for this. She has a cork on a thin stick, with four small paddles round it. She holds the stick upright in the water, and the little wheel turns to one side, turns to the other side, or stands still.

One can find out what the wheel will do without a wheel. At every place the water has a speed and a direction, so one draws an arrow there. Arrows at every place are called a **vector field**. Now go round a small square on the water, against the clock as seen from above. On each side count how fast the water runs along your way, times the length of the side. Water that runs with you counts plus, water against you counts minus, and water that only crosses your way counts $0$. We call the total the round sum. Its school name is **circulation**.

In the first pond let $x$ be the metres to the east of the middle and $y$ the metres to the north. The time unit is one sand glass. At $(x,y)$ the water runs with the arrow $(-y,x)$. This arrow is square to the way from the middle, and as long as that way. Take the square with its lower left corner at $(1,0.5)$ and sides of $0.1$.

| Side of the square | Speed along the walk | Length | Product |
|---|---:|---:|---:|
| south side, going east | $-0.5$ | $0.1$ | $-0.05$ |
| east side, going north | $1.1$ | $0.1$ | $+0.11$ |
| north side, going west | $0.6$ | $0.1$ | $+0.06$ |
| west side, going south | $-1$ | $0.1$ | $-0.10$ |
| all round | | | $+0.02$ |

![Figure 2. The small square in the first pond. The blue arrows are the water, and the orange arrows are the walk. The water is a little faster on the two outer sides, and this little is the whole result.](figs/02-en.svg)

The square has the area $0.01$, so the round sum per area is $0.02/0.01=2$. Is that only so at this place? Take the corner $(a,b)$ and a side $h$. The four sides give

$$-b\,h+(a+h)\,h+(b+h)\,h-a\,h=2h^2.$$

Both $a$ and $b$ have dropped out. So it is $2$ per area everywhere in the vat, at the rim as well as in the middle. This number, the round sum per area for smaller and smaller squares round one place, is the **curl** of the field there, seen along an upright stick.

The curl is not the speed of the wheel. The vat turns at the speed $1$: one metre from the middle the water goes one metre in one glass. The wheel turns with the vat, so its speed is $1$ too, and that is half of $2$. It is always half. Fill a small circle of the radius $\rho$ with tiny squares. Their inner sides are walked there and back, so the round sum along the circle is the curl times the area $\pi\rho^2$. Divided by the way $2\pi\rho$, this gives the average speed of the water along the circle, $\frac12\rho$ times the curl. And what goes round at the distance $\rho$ with this speed turns at half the curl. We take it that the small wheel follows the average.

In the second pond the water at the distance $r$ has the speed $1/r$. Take a small block between the ring at $1$ metre and the ring at $1.1$ metres, cut out by an angle of $0.1$. An arc is as long as its radius times this angle. The outer arc is $0.11$ long, and there the water runs with us at the speed $1/1.1$. That gives $+0.1$. The inner arc is $0.1$ long, and the water runs against us at the speed $1$. That gives $-0.1$. The two short sides point to the hole, and the water only crosses them. Together it is $0$.

![Figure 3. A block in the second pond, drawn much larger than it is. The outer arc is longer, and the water there is slower by the same factor.](figs/03-en.svg)

It is the same for each walk that does not go round the hole, whatever its shape. Let somebody stand at the hole and turn his head after the walker. At the distance $2$ the water has the speed $\frac12$. If the walker goes $0.02$ with the water there, he counts $\frac12\cdot0.02=0.01$. The head turns by the angle $0.02/2$, and that is $0.01$ as well. A step towards the hole or away from it counts $0$ and turns no head, and a slanting step is made of two such steps. So the walk counts the turning of the head. When the walker is back, the plus and minus of the head have made $0$. So the curl is $0$ at every place of this pond, and a small wheel stands still while it goes round. Only a walk round the hole itself comes back with a whole turn, $2\pi$. About the middle of the hole nothing can be said, because $1/r$ has no value there. A real drain keeps this rule only roughly, and a tray with a cat is rather wide for a small wheel.

::: {.verse}
**Two Ponds**

| The cat went round the wooden pond
|     And saw the trout go past,
| And then the glacier, then the shed,
|     And then the path at last.
|
| The cat went round the other pond
|     As fast, and just as far,
| And all the way he faced the trout,
|     As sailors face a star.
:::

## Three ways to hold the stick

In the stream the water also runs up and down, so each arrow has three numbers, $\mathbf F=(P,Q,R)$: $P$ to the east, $Q$ to the north and $R$ upwards. And the stick need not stand upright.

First let it stand. On the east side of a small square $Q$ is a little different from $Q$ on the west side. We write $\partial Q/\partial x$ for the rate at which $Q$ grows on the way east. Then the two sides together give about $\partial Q/\partial x\cdot h$ times the length $h$. In the same way the north side and the south side give $-\partial P/\partial y\cdot h\cdot h$, with the minus because one goes west in the north. Per area there remains $\partial Q/\partial x-\partial P/\partial y$. Chapter 13 found this number on a flat field.

In the vat these rates are the same everywhere, and there the sum was exact. In other water "about" remains, but the error per area goes to $0$ with the square. The reason stands below the box at the end.

For the two other ways to hold the stick, go on in the order east, north, up, and then east again. The right hand keeps the sign: if the curved fingers show the way round, the thumb shows the stick.

| The stick points | The walk turns from | Round sum per area |
|---|---|---|
| up | east to north | $\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}$ |
| east | north to up | $\dfrac{\partial R}{\partial y}-\dfrac{\partial Q}{\partial z}$ |
| north | up to east | $\dfrac{\partial P}{\partial z}-\dfrac{\partial R}{\partial x}$ |

![Figure 4. One small wheel, held in three ways. The orange arrow shows which way round counts as plus. The stick is the thumb of a right hand.](figs/04-en.svg)

Together, in the order east, north, up, the three numbers make one arrow, and this arrow is the whole curl:

$$\operatorname{curl}\mathbf F=\Bigl(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z},\ \frac{\partial P}{\partial z}-\frac{\partial R}{\partial x},\ \frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Bigr).$$

For the vat it is $(0,0,2)$. For the field $(z,x,y)$, which runs east the faster the higher one is, it is $(1,1,1)$.

Why should three numbers be enough, when a stick can point in endlessly many directions? Hold it slanting, along $(1,1,1)$, in the field $(z,x,y)$. Instead of a square go round a slanting triangle with the corners $A=(1,0,0)$, $B=(0,1,0)$ and $C=(0,0,1)$. This triangle is the front of a small tent in the corner between two walls and the floor. Now let three more people go, one round the triangle on the floor and one round each triangle on a wall, all in the way round that fits. Each edge that lies in the corner is walked twice, once there and once back, and the two parts fall out. What remains is the walk round the slanting triangle.

![Figure 5. Left the slanting triangle in its corner. Right the three other triangles, folded flat. The grey edges are walked there and back, so only the three blue edges remain.](figs/05-en.svg)

On the floor $z=0$, so there no water runs east, and the speed to the north is $x$. Along the two edges in the corner this gives $0$. On the way from $A$ to $B$ one comes $1$ to the north, and $x$ is $\frac12$ on average. So the triangle on the floor gives $\frac12$, half of what the whole square would give. The two on the walls give $\frac12$ each in the same way, and the slanting walk gives $\frac32$. Its area is $\frac{\sqrt3}2$. Per area that is $\sqrt3$, about $1.73$.

With another slanting stick the corners lie at other distances on the three edges, and the triangle on the floor is half a rectangle. It has half the round sum of this rectangle, as here. Let $\mathbf n=(n_1,n_2,n_3)$ be the arrow of length $1$ along the stick. The triangle on the floor is the shadow of the slanting one, and its area is $n_3$ times as large. The walls take the other two shadows. So per area one gets

$$\mathbf n\cdot\operatorname{curl}\mathbf F.$$

If a number of $\mathbf n$ is negative, that triangle is walked the other way round, and the formula stays. The product is largest when $\mathbf n$ points along the curl, and then it is the length of the curl. So the arrow says how to hold the stick for the fastest wheel, and half its length is the speed of this wheel.

## The cage

The warden's second tool is a cage of wire, a small cube with the side $h$. Water runs in and out through its six walls. One counts only what crosses a wall: the speed square to the wall times its area. Out is plus and in is minus.

Take two opposite walls. Through the east wall $P$ carries water out, and through the west wall it carries water in. The difference is about $\partial P/\partial x\cdot h$ times the area $h^2$. North with south, and top with bottom, do the same with $Q$ and $R$. Per volume $h^3$ there remains one number, the **divergence**:

$$\operatorname{div}\mathbf F=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}.$$

![Figure 6. The cage in the field (x, y, z). Opposite walls are counted together. More goes out on the right than comes in on the left.](figs/06-en.svg)

If it is positive, more goes out of the cage than comes in, as if there were a small spring at this place. If it is negative, the water disappears there. The divergence has no direction.

| Field | What it does | Curl | Divergence |
|---|---|---|---:|
| $(-y,x,0)$ | turns like the vat | $(0,0,2)$ | $0$ |
| $\dfrac{(-y,x,0)}{x^2+y^2}$ | circles the hole | $(0,0,0)$ away from the hole | $0$ away from the hole |
| $(x,y,z)$ | runs away from the middle | $(0,0,0)$ | $3$ |
| $(z,x,y)$ | rushes past in layers | $(1,1,1)$ | $0$ |

## The road so far

![Figure 7. From the cat on the tray to the two numbers of a place.](figs/07-en.svg)

The trout was ready, and Euclid had seen enough of it from a distance. The warden hung the wheel and the cage on their two nails. Each of them speaks for one small place. But beside them hung a net on a hoop, and in a net there are many small places side by side. If the water turns a little in every mesh, what does one notice at the hoop?

## The mathematical secret

> Let $\mathbf F=(P,Q,R)$ be a vector field whose first partial derivatives exist and are continuous.
>
> **Curl:** $\operatorname{curl}\mathbf F=\Bigl(\dfrac{\partial R}{\partial y}-\dfrac{\partial Q}{\partial z},\ \dfrac{\partial P}{\partial z}-\dfrac{\partial R}{\partial x},\ \dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)$, a vector at each place.
>
> **Divergence:** $\operatorname{div}\mathbf F=\dfrac{\partial P}{\partial x}+\dfrac{\partial Q}{\partial y}+\dfrac{\partial R}{\partial z}$, a number at each place.
>
> **What the wheel shows:** for a unit vector $\mathbf n$, the circulation round a small flat loop square to $\mathbf n$, divided by its area, tends to $\mathbf n\cdot\operatorname{curl}\mathbf F$ as the loop shrinks to the place.
>
> **What the cage shows:** the flow out of a small cube, divided by its volume, tends to $\operatorname{div}\mathbf F$ as the cube shrinks to the place.

The sign $\partial Q/\partial x$ is a partial derivative: how fast $Q$ changes when only $x$ changes. Many books write $\nabla\times\mathbf F$ for the curl and $\nabla\cdot\mathbf F$ for the divergence. There $\nabla$ stands for the three signs $\bigl(\frac{\partial}{\partial x},\frac{\partial}{\partial y},\frac{\partial}{\partial z}\bigr)$, and one multiplies with the rules of the cross product and of the dot product. The way round and the vector $\mathbf n$ belong together by the right hand.

Three reasons are still owed. **The word "about":** if the rates are continuous, the speeds on a small square differ from those of a field with constant rates by at most $\varepsilon h$, where $\varepsilon$ goes to $0$ with $h$. The walk is $4h$ long, so the sum is wrong by at most $4\varepsilon h^2$, and per area that is $4\varepsilon$. **Half a rectangle:** let the rates be constant, and turn one half of the rectangle by half a turn about the middle. It lies on the other half. All differences of the speeds change their sign, and all directions of the walk do so too, so the products stay, and both halves have the same round sum. **A number of $\mathbf n$ that is $0$:** then there is no tent. But the tiniest tilt of the stick makes one, and the round sum per area and the formula change only a tiny bit with it. So they agree there too.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Round sum | Walk round a small square and count the water along the way | See whether the water turns a wheel |
| Curl as an arrow | Three ways to hold the stick | Know the turning about every axis from three numbers |
| Going round and turning | The cat who saw the trout all the way | Not to mistake a round trip for a curl |
| Edges there and back | The tent in the corner | Get the slanting stick from the three straight ones |
| Divergence | The cage and its opposite walls | Find out where something arises or disappears |

## Think about it

1. In a straight canal the water at $(x,y)$ runs with the arrow $(0,x)$: all of it goes north, and the further east the faster. Nothing goes round. What does the small wheel do?
2. The warden turns her stick upside down and looks along it as before. What happens to the number of the wheel, and what happens to the number of the cage?
3. All water of the field $(-x,-y,0)$ runs to the middle line. Which of the two tools notices it, and with which number?

::: {.answers}
**Answers.** 1. Here $\partial Q/\partial x-\partial P/\partial y=1-0=1$, so the wheel turns against the clock. The paddle in the east is pushed harder than the one in the west. Water can turn a wheel without going round anything. 2. With $-\mathbf n$ in the place of $\mathbf n$ the number $\mathbf n\cdot\operatorname{curl}\mathbf F$ changes its sign: the same wheel, seen from its other end, turns the other way round. The cage has no stick and no direction, and its number stays. 3. The cage, with $-1-1+0=-2$: more comes in than goes out. The curl is $(0,0,0)$, so the wheel stands still.
:::

## History notes

**A name for a pure mathematician.** On 7 November 1870 James Clerk Maxwell wrote to his friend Peter Guthrie Tait and asked for help with names. For the turning part he tried "twist", but that made one think of a screw. "Twirl" he found free from the screw and "sufficiently racy", though perhaps too lively for pure mathematicians. "So for Cayley's sake I might say Curl." In his book of 1873 he proposed the word with great diffidence, and it has stayed. For the other number he looked at what comes in, and called it the convergence. William Kingdon Clifford turned the sign round in 1878, and so we say divergence.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C) and (D)", MacTutor History of Mathematics.*
