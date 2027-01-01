---
title: The Easier Way to Cut
form: 2
quote: "Mind your head. The stairs will not mind it for you."
by: "Notice on the door of the room below the stairs"
---

The room below the stairs was the only room of the snow store in which one had to take off one's hat in order to measure. It had three walls. The first one ran straight to the north, one metre long. The second one ran from its northern end straight to the east, one metre too. The third one came back across, below the steps, from the north-east corner to the south-west corner. On Alice's map these are the corners $(0,\ 0)$, $(0,\ 1)$ and $(1,\ 1)$.

![Figure 1. The room below the stairs and its floor on the map. The slanting wall is the line y = x. South of it is the corridor.](figs/01-en.svg)

"For a floor with four corners you have taught me the cutting," said the milkman. "Cut, write down the area, add the cuts. But here each cut has another length."

That is the whole difficulty, and it can be written into the integral. Alice cuts straight to the north, at the place $x$. Her knife enters the room at the slanting wall, at $y=x$, and it leaves the room at the north wall, at $y=1$. Oliver cuts straight to the east, at the place $y$. His knife enters at the west wall, at $x=0$, and it leaves at the slanting wall, at $x=y$.

| Alice at $x$ | $y$ runs | Oliver at $y$ | $x$ runs |
|---:|---|---:|---|
| 0 | from 0 to 1 | 0 | not at all |
| 0.25 | from 0.25 to 1 | 0.25 | from 0 to 0.25 |
| 0.5 | from 0.5 to 1 | 0.5 | from 0 to 0.5 |
| 1 | not at all | 1 | from 0 to 1 |

If $f(x,y)$ is the height of the snow, the two ways of cutting are written like this:

$$\int_0^1\int_x^1f(x,y)\,dy\,dx=\int_0^1\int_0^yf(x,y)\,dx\,dy$$

![Figure 2. The same floor, cut to the north and cut to the east. Each arrow is one cut, and it runs from the place where the knife enters to the place where it leaves.](figs/02-en.svg)

Why may one do this? Because one can draw a square around the room and put the height $0$ outside, as with the round room of the mason. On the square, Fubini's theorem allows both directions. In each cut the zeros add nothing, so one may begin where the snow begins and stop where it stops. The walls are lines without jumps, so they have content zero and do no harm.

## Oliver in the corridor

"So one exchanges the two signs and the two letters," said Oliver, "and that is all." He left the limits as they were and wrote $\int_x^1\int_0^1f\,dx\,dy$. The outer integral is calculated last. When all the cuts were added, there was still an $x$ in his result.

"How much snow is it?" asked the milkman.

"It depends on $x$."

"Which $x$?"

Oliver looked around in the room for an $x$, but the knife was hanging on its nail, and there was none. The **outer limits** must be plain numbers, for after the last step nothing may be left that runs. The **inner limits** may contain the outer letter, because during the inner step the knife stands at a fixed place.

He tried once more: $x$ from $0$ to $1$ outside, and inside $y$ from $0$ to $x$. That looked right. Every limit obeyed the rule, and Oliver took his shovel and cleared exactly the places that his limits described. He came back after a while, very warm. He had swept the corridor.

![Figure 3. Left: y runs from x to 1, and this is the room. Right: y runs from 0 to x, and this is the corridor on the other side of the wall.](figs/03-en.svg)

::: {.verse}
**In the Corridor**

| He wrote new limits, took his spade
|     And worked an hour or two.
| A tidy corridor he made,
|     With not a flake in view.
|
| The snow they wanted lay indoors,
|     As quiet as before.
| O you who calculate with floors,
|     Take chalk, and draw the floor!
:::

So the safest way to new limits is a picture. One draws the floor, lays the knife down in the new direction, and reads off where it enters and where it leaves. (One can also calculate. The room is $0\le x\le y\le1$. For a fixed $y$ this says that $x$ goes from $0$ to $y$.)

## One way is stuck

Now the snow. It was low in the south and rose towards the north, and at each place it was $e^{y^2}$ decimetres high. Alice began with her cuts and needed $\int_x^1e^{y^2}\,dy$. She looked for a function with the derivative $e^{y^2}$. Most people would say that one only has to look long enough. But one can look for ever. Joseph Liouville proved that no formula made of powers, roots, sines, $e$ to some power and logarithms has this derivative. We take this on trust. The area under the curve exists, of course. Only nobody can write it down in the usual words.

Before you read on: do you think that the volume can be written down?

Oliver cut to the east. Along such a cut $y$ does not change, so the height $e^{y^2}$ does not change either. His cut is a plain rectangle, $y$ metres long and $e^{y^2}$ decimetres high.

![Figure 4. Left: a cut to the north, below a curve without a formula for its area. Right: three cuts to the east, and each is a rectangle.](figs/04-en.svg)

Its area is $y\,e^{y^2}$, and this extra $y$ is just what was missing. The function $\frac12e^{y^2}$ has the derivative $y\,e^{y^2}$:

$$\int_0^1\int_0^ye^{y^2}\,dx\,dy=\int_0^1y\,e^{y^2}\,dy=\frac12e^1-\frac12e^0=\frac{e-1}2\approx0.859$$

A layer of one decimetre on a square metre is $100$ litres, so this is almost $86$ litres, or eight and a half glasses. Both orders give the same number, and one of them cannot be finished by hand. So when an integral is stuck, one draws the floor and tries the other direction.

## A puddle, and a floor that fits neither way

In the north room somebody had spilt milk. The puddle reached from the gutter $y=x^2$ up to the step $y=x$, for $x$ between $0$ and $1$, and the milkman wanted to know how large a cloth he needed. For an area one lets the height be $1$. Cut to the north, each cut is $x-x^2$ long.

Cut to the east, one has to ask each wall for its $x$. At $y=\frac14$ the knife meets the step first, at $x=\frac14$. Then it meets the gutter, and there $x^2=\frac14$, so $x=\frac12$. In general the gutter $y=x^2$ lies at $x=\sqrt y$, and $x$ runs from $y$ to $\sqrt y$:

$$\int_0^1(x-x^2)\,dx=\frac12-\frac13=\frac16\qquad\int_0^1(\sqrt y-y)\,dy=\frac23-\frac12=\frac16$$

Both limits may thus be functions, and the curve that the knife meets first is the lower limit.

Some floors fit neither way. The big store room is $2$ metres by $2$, but in the north-east a corner of $1$ by $1$ is missing. A cut to the north leaves the room at $y=2$ at first, and later at $y=1$. Then one puts up a thin wall at $x=1$, integrates on both sides, and adds: $2+1=3$ square metres. A wall has content zero, so nothing is counted twice.

![Figure 5. Left: the puddle between the gutter and the step, with a cut in each direction. Right: the floor without its corner, divided by a wall into two parts.](figs/05-en.svg)

## Level slices

In the corner of the yard snow had slid down and made a pile with three flat sides against two walls and the ground. It reached $a=2$ metres to the east, $b=1.5$ metres to the north and $c=1.2$ metres up. This time they held the knife level. That is allowed too, because Fubini's theorem also holds with three directions: a body can be cut into level slices, and their areas are added from the bottom to the top. The slice at the height $z$ is a triangle like the one on the ground, only smaller in all its lengths by the factor $1-\frac zc$. An area has two directions, so the factor counts twice:

$$S(z)=\frac{ab}2\Big(1-\frac zc\Big)^2$$

| Height $z$ | 0 | 0.3 | 0.6 | 0.9 | 1.2 |
|---|---:|---:|---:|---:|---:|
| Factor $1-\frac zc$ | 1 | 0.75 | 0.5 | 0.25 | 0 |
| Area in square metres | 1.5 | 0.844 | 0.375 | 0.094 | 0 |

The function $-\frac c3(1-\frac zc)^3$ has the derivative $(1-\frac zc)^2$. It is $0$ at $z=c$ and $-\frac c3$ at $z=0$, so the slices add up to

$$\int_0^cS(z)\,dz=\frac{ab}2\cdot\frac c3=\frac{abc}6=0.6$$

cubic metres, one sixth of the box with the same three sides.

![Figure 6. The pile in the corner with its level slices, and the slices seen from above. At half the height the area is a quarter.](figs/06-en.svg)

Alice wished to check this with a **triple integral**, one for each direction. How high is the snow above the place $(x,\ y)$? In the corner it is $1.2$ metres. The lid is flat, so the height falls evenly. To the east it is used up after $2$ metres, so $x$ metres cost $1.2\cdot\frac x2$. To the north it is used up after $1.5$ metres, so $y$ metres cost $1.2\cdot\frac y{1.5}=0.8y$. So the snow reaches from $z=0$ up to $z=1.2-0.6x-0.8y$.

On the ground the snow ends where this height is $0$, at $y=1.5-0.75x$. And $x$ goes from $0$ to $2$. These are all the limits:

$$\int_0^2\int_0^{1.5-0.75x}\int_0^{1.2-0.6x-0.8y}1\,dz\,dy\,dx$$

One begins inside. The first integral gives the height $1.2-0.6x-0.8y$. The second one gives the area of a cut to the north at $x$. This cut is a triangle, $1.5-0.75x$ long and $1.2-0.6x$ high, so its area is $\frac12(1.5-0.75x)(1.2-0.6x)=0.9\,(1-\frac x2)^2$. The third one adds the cuts:

$$\int_0^20.9\Big(1-\frac x2\Big)^2dx=0.9\cdot\frac23=0.6$$

"And if the pile had slipped to one side?" asked the milkman. He feared that a leaning pile holds more. Push a stack of paper so that it leans. Every sheet stays as large as it was, and only its place is another. If two bodies have slices of equal areas at each height, the same integral gives both volumes, so the volumes are equal. This is the **principle of Cavalieri**.

![Figure 7. A straight stack and a leaning stack. At each height the two slices have the same area, so the volumes are the same.](figs/07-en.svg)

## The road so far

![Figure 8. The road from the room below the stairs to the level slices.](figs/08-en.svg)

The milkman could now buy any room. He sat down on two milk cans that he had filled with snow that morning, and noticed that he sat crooked. Both cans were full to the brim. But one of them had sunk into the ground much deeper than the other. Is one litre of snow not as heavy as the next?

## The mathematical secret

> **Cuts to the north:** let $g\le h$ be continuous on $[a,b]$, let $D$ be the floor with $a\le x\le b$ and $g(x)\le y\le h(x)$, and let $f$ be continuous on $D$. Then
>
> $$\iint_Df\,dA=\int_a^b\int_{g(x)}^{h(x)}f(x,y)\,dy\,dx$$
>
> **Cuts to the east:** if $D$ is the floor with $c\le y\le d$ and $p(y)\le x\le q(y)$, with $p\le q$ continuous, then
>
> $$\iint_Df\,dA=\int_c^d\int_{p(y)}^{q(y)}f(x,y)\,dx\,dy$$
>
> **Bodies between two lids:** if $E$ lies above the floor $D$ between the heights $\varphi(x,y)\le\psi(x,y)$, with $\varphi$, $\psi$ and $f$ continuous, then
>
> $$\iiint_Ef\,dV=\iint_D\int_{\varphi(x,y)}^{\psi(x,y)}f(x,y,z)\,dz\,dA$$
>
> **Level slices:** if the slice of $E$ at the height $z$ has the area $S(z)$, for $z$ from $c$ to $d$, then $v(E)=\int_c^dS(z)\,dz$.

How to read the signs: $g(x)$ is the place where the cut at $x$ enters the floor, and $h(x)$ is the place where it leaves. The functions $p$ and $q$ do the same for cuts to the east. The outer limits $a$, $b$, $c$, $d$ are numbers. The Greek letters $\varphi$ (phi) and $\psi$ (psi) are the lower and the upper lid of a body. A floor that fits both ways gives two iterated integrals with the same value.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inner limits | Where the knife enters and where it leaves | Integrate over a floor of any shape |
| Outer limits are numbers | No $x$ to be found in the room | Notice a mistake at once |
| Change the order | Oliver in the corridor | Draw the floor first, then read the limits again |
| The easier way | A rectangle instead of a curve | Finish an integral that is stuck |
| A thin wall | The floor without its corner | Split a floor that fits neither way |
| Level slices | A leaning stack of paper | Compare volumes without lids |

## Think about it

1. Why can the limits $\int_0^y\int_0^1f\,dx\,dy$ never describe a room?
2. Write $\int_0^1\int_y^1\sin(x^2)\,dx\,dy$ with the other order and calculate it.
3. What if the puddle has the depth $xy$ instead of $1$? Calculate the volume in both orders.

::: {.answers}
**Answers.** 1. The outer integral is calculated last, and there $y$ itself is running. Its own limit cannot be $y$. The result would still contain a letter, and a room has a number. 2. The floor is $0\le y\le x\le1$. Cut to the north, $y$ runs from $0$ to $x$: $\int_0^1\int_0^x\sin(x^2)\,dy\,dx=\int_0^1x\sin(x^2)\,dx=\frac{1-\cos1}2\approx0.230$. 3. To the north: $\int_0^1x\cdot\frac{x^2-x^4}2\,dx=\frac12(\frac14-\frac16)=\frac1{24}$. To the east: $\int_0^1y\cdot\frac{y-y^2}2\,dy=\frac12(\frac13-\frac14)=\frac1{24}$.
:::

## History notes

**Slices in China.** Zu Geng was born about the year 450 in Jiankang, which is called Nanjing today, and his father Zu Chongzhi, who knew mathematics and the stars, taught him. His work is known to us because Li Chunfeng quoted it in his notes to the famous "Nine Chapters". There one finds the rule: if two bodies of the same height have slices in the same ratio at each height, then their volumes have this ratio too. With it Zu Geng found the volume of the ball. More than a thousand years later Cavalieri used the same rule in Italy, and in Europe it got his name.

*Source: MacTutor History of Mathematics, "Zu Geng" and "Bonaventura Francesco Cavalieri".*

**A friar with a stack of slices.** Bonaventura Cavalieri joined the religious order of the Jesuati in Milan in 1615. In 1627 he wrote to Galileo that his book on geometry was finished, but it was printed only in 1635. There a body is made of endlessly many parallel slices, and a body whose slices are pushed to one side keeps its volume. What exactly such a slice was, the book did not explain well, and it was widely attacked. Galileo had recommended him all the same: few men since Archimedes, he wrote, had gone so deep into geometry. Today a slice is an area with a number, and an integral adds the areas.

*Source: MacTutor History of Mathematics, "Bonaventura Francesco Cavalieri".*
