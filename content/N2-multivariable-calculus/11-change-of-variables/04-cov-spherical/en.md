---
title: The Serious Roller
form: 2
quote: "No pushing, no blowing, and no cats on the course."
by: "Rules of the race, on the door of the wooden hut"
---

A notice hung on the door of the hut. It said: *Race at ten. Three metres downhill, over the long board. Runners: the roller, the globe, the hoop.* All three were of the same wood and had the same diameter. The roller was solid and had pressed snow for thirty years. The globe was solid too, and the hoop was only a thin ring, with nothing in it but the view.

Bets were taken at the window. Oliver put a crown on the roller, because it looked serious. Nobody, he said, bets on a toy. Professor Abel put his crown on the globe and did not say why. Alice kept hers in her pocket. It was a quarter past nine, and one could still calculate. Who would be first?

## What turning costs

Whoever rolls downhill does two things. He moves on, and he turns. The height of the board pays for both, and what goes into the turning is missing for the moving on. So the runner that is hard to turn must lose.

How hard it is to turn a body was measured in Chapter 10: take each little piece, multiply its weight by the square of its distance from the axis, and add. This sum is the **moment of inertia**. Divide it by the whole weight, and there remains the mean squared distance of the wood from the axis. For the hoop no sum is needed. All its wood is at the rim, at the distance $R$, so the mean is $R^2$.

![Figure 1. The three runners from the side they roll on, with the axis as a dot. In the roller half of the wood lies inside the dashed circle. The globe is darker where more wood lies behind the spot.](figs/01-en.svg)

In the roller the wood is everywhere between the axis and the rim. Cut it with the net of the cake, and give each piece a height as well: the distance $r$ from the axis, the turn $t$, and the place $z$ along the axis. These three are called **cylindrical coordinates**. A piece of the floor with the area $r\,dr\,dt$ becomes a block with the height $dz$, so its volume is $r\,dr\,dt\,dz$. The factor is still $r$.

![Figure 2. A block of the roller, and its floor seen from above. The sides are the step outwards, the way along the ring, and the step along the axis.](figs/02-en.svg)

Turn and height change nothing in the distance, so they drop out of the mean. What remains is a sum over $r$, in which each distance counts $r$ times:

$$\frac{\int_0^Rr^2\cdot r\,dr}{\int_0^Rr\,dr}=\frac{R^4/4}{R^2/2}=\frac12R^2$$

Half of the hoop's. "I have always said that it has good qualities," said Oliver.

## The globe gets a net

Now the globe. The measurer had drawn circles on hers long ago, in order to know where she was when she turned it. To find a piece of the wood, one needs three numbers. Go out from the middle by the distance $s$. Tilt the way down from the top by the angle $w$: at the top $w=0$, at the belly $w=\frac\pi2$, at the bottom $w=\pi$. Then turn round the axis by $t$. These are **spherical coordinates**.

![Figure 3. A block in the globe, and beside it the globe cut through the axis. The distance from the axis is s times the sine of w, and the third side of the block is a piece of the circle with this radius.](figs/03-en.svg)

A block of this net has three sides. The step outwards is $ds$. The step downwards runs along a circle with radius $s$, so it is $s\,dw$. The third step runs round the axis, and Oliver at once made it $s\,dt$. Then the block would be $s^2\,ds\,dw\,dt$, and the globe

$$\frac{R^3}3\cdot\pi\cdot2\pi=\frac{2\pi^2}3R^3\approx6.58\,R^3$$

But the globe fits into a barrel with the radius $R$ and the height $2R$, and the barrel holds only $\pi R^2\cdot2R\approx6.28\,R^3$. No globe is larger than its barrel. Something was counted too large, and Euclid had found out where. He sat on top of the globe and turned with it, and his tail drew a very small circle.

The way round is short near the top. It is a circle about the axis, and its radius is the distance from the axis, $r=s\sin w$. So the third side is $s\sin w\,dt$. Alice took blocks $10$ centimetres from the middle, with a step of $1$ centimetre outwards and with $\frac1{10}$ for both angles:

| Tilt from the top | Outwards | Downwards | Round the axis | Volume in cm³ |
|---|---:|---:|---:|---:|
| 5 degrees | 1 | 1 | 0.09 | 0.09 |
| 30 degrees | 1 | 1 | 0.50 | 0.50 |
| 90 degrees | 1 | 1 | 1.00 | 1.00 |

![Figure 4. The three blocks of the table, seen from outside. They are equally high, but near the top they are narrow.](figs/04-en.svg)

The three sides stand at right angles to each other, so the small block is almost a box, and its volume is the product of the sides:

$$dV=s^2\sin w\,ds\,dw\,dt$$

It is "almost" as it was at the rocks: away from the middle the mistake is only a small share of each block, and the share goes to $0$. The blocks that touch the middle are an exception. From $0$ to $ds$ the integral gives $\frac{ds^3}3$, and with the middle distance $\frac{ds}2$ one gets only $\frac{ds^3}4$. A quarter is missing, however small $ds$ is. But these blocks together are only a tiny ball with the radius $ds$, and its volume goes to $0$.

The determinant has the same value. Its three arrows are at right angles and have the lengths $1$, $s$ and $s\sin w$. Two places want care: along the axis the turn means nothing, and the turns $0$ and $2\pi$ are the same. But all this comes from the edge of the paper box, and the edge weighs nothing.

On the paper the globe is now a box: $s$ from $0$ to $R$, $w$ from $0$ to $\pi$, $t$ from $0$ to $2\pi$. Its volume is the product of three short sums:

$$\begin{gathered}\int_0^R\!s^2\,ds\cdot\int_0^\pi\!\sin w\,dw\cdot\int_0^{2\pi}\!dt\\=\frac{R^3}3\cdot2\cdot2\pi=\frac43\pi R^3\end{gathered}$$

Many people know this formula by heart from school. Here one can see where it comes from: the $3$ from the squares of $s$, one $2$ from the tilt, and $2\pi$ from the turn. It is $\frac23$ of the barrel.

## The wood of the globe

For the race one needs the mean squared distance from the axis. Alice began with something easier, the mean squared distance from the middle. The distance $s$ counts $s^2$ times, so

$$\frac{\int_0^Rs^2\cdot s^2\,ds}{\int_0^Rs^2\,ds}=\frac{R^5/5}{R^3/3}=\frac35R^2$$

By Pythagoras the squared distance from the middle is $x^2+y^2+z^2$. A globe looks the same from all directions, so the means of $x^2$, $y^2$ and $z^2$ must be equal, and each of them is $\frac15R^2$. If the axis points in the direction $z$, the squared distance from it is only $x^2+y^2$. Two of the three parts remain, $\frac25R^2$.

![Figure 5. The mean squared distance from the middle has three equal parts. Only two of them count for the axis.](figs/05-en.svg)

So much wood is near the axis of a globe because it is not only round like the roller, but also thin at its two ends. It was five to ten. Alice took the crown out of her pocket.

How the height is shared we take from physics, on trust. If the mean squared distance is $c\cdot R^2$ and the body rolls without sliding, then for each part that goes into moving on, $c$ parts go into turning. So only the share $\frac1{1+c}$ of the height makes it faster. Beside a sledge that slides down without friction, such a runner behaves as if the board were less steep: it gains speed only $\frac1{1+c}$ times as fast, and in the same time it gets only $\frac1{1+c}$ times as far. Weight and radius do not appear in this. So when the globe has its $3$ metres behind it, the others have come to $3\cdot\frac{1.4}{1+c}$:

| Runner | $c$ | $1+c$ | Way when the globe arrives |
|---|---:|---:|---:|
| Globe | 2/5 | 1.4 | 3.00 m |
| Roller | 1/2 | 1.5 | 2.80 m |
| Hoop | 1 | 2 | 2.10 m |

At ten o'clock the measurer cut the string.

::: {.verse}
**The Race on the Long Board**

| The roller was solid, the roller was grave,
| And Oliver praised it for being so brave.
| The hoop was a nothing, a line round a hole,
| The globe was a toy and was eager to roll.
|
| They let go the string and the three came along,
| And Oliver cheered for the heavy and strong.
| The globe came in first, and the cat leapt aside,
| The roller came second, with all of its pride.
|
| The hoop had its wood at the rim, every bit,
| And half of the hill went to turning for it.
| So look where the wood is before you decide,
| A serious face does not show the inside.
:::

![Figure 6. The board at the moment when the globe arrives. The roller is 20 centimetres behind, the hoop 90.](figs/06-en.svg)

Oliver demanded a second race, and for this one he fetched the largest roller from the shed. It had four times the radius and far more weight, and it lost by the same $20$ centimetres, measured from axis to axis. The number $c$ had not changed. Only one thing could have helped: the numbers are true for wood that is equally dense everywhere. A wooden roller with a core of lead has most of its weight near the axis, and it could beat the globe. A roller of lead through and through could not, because its $c$ is $\frac12$ again.

This can be turned round, and then it tells something about places that nobody can visit. For a globe of one material $c$ is $0.4$. For the Earth, $c$ is given as about $0.33$. So its heavy material must lie deep inside, near the middle, and the stone that we know from above is the lighter part.

## The road so far

![Figure 7. Two nets for bodies in space, and how they decided the race.](figs/07-en.svg)

Abel collected his winnings and explained at last how he had known. He had not calculated, he had seen this race before. Alice was still looking at $x^2+y^2+z^2$. On a line the squared distance from the middle is one square, in a disc it is a sum of two, and in a globe a sum of three. On paper nothing stops a fourth letter and a fifth. But what would a globe be there, and how much would it hold?

## The mathematical secret

> **Cylindrical coordinates.** With $x=r\cos\theta$, $y=r\sin\theta$ and $z$, the factor is $r$:
>
> $$dV=r\,dr\,d\theta\,dz$$
>
> **Spherical coordinates.** With $x=\rho\sin\varphi\cos\theta$, $y=\rho\sin\varphi\sin\theta$, $z=\rho\cos\varphi$, where $\rho\ge0$, $0\le\varphi\le\pi$ and $0\le\theta\le2\pi$, the factor is $\rho^2\sin\varphi$:
>
> $$dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta$$
>
> So the ball of radius $R$ has the volume $\frac43\pi R^3$. For a body of mass $m$ with the same density everywhere, the moment of inertia about its axis is $\frac12mR^2$ for a solid cylinder and $\frac25mR^2$ for a solid ball. For a thin ring it is $mR^2$.

How to read the signs: $\rho$, the Greek letter rho, is the distance from the middle, called $s$ in the tale. The angle $\varphi$, phi, is the tilt from straight up, called $w$, and $\theta$, theta, is the turn round the axis, called $t$. The distance from the axis is $r=\rho\sin\varphi$. The sign $dV$ stands for a little piece of volume, and $m$ for the mass. Some books exchange the letters $\varphi$ and $\theta$, so look at their picture first.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Distance, turn, height | A block of the roller | Bodies with an axis, factor $r$ |
| Distance, tilt, turn | The globe with its circles | Balls and cones, factor $s^2\sin w$ |
| The sine | The cat on top of the globe | Blocks near the top are narrow |
| The barrel | A globe of 6.58 that does not fit in | To notice a wrong factor |
| Three equal means | Three bars, and two that count | $\frac25$ without a hard integral |
| The number $c$ | The finish with 20 centimetres | To see who rolls faster |

## Think about it

1. A hollow globe has all its wood in a thin skin at the distance $R$ from the middle. What is its number $c$, and at which place does it finish among the three others?
2. Alice cuts a cone out of a solid globe, with its tip in the middle and with all tilts up to $30$ degrees. Which share of the globe does she get?
3. Snow lies in a bowl: all places with $x^2+y^2\le z\le1$. Which of the two nets fits, and how much snow is it?

::: {.answers}
**Answers.** 1. The mean of $x^2+y^2+z^2$ is $R^2$, and two thirds of it remain, so $c=\frac23$. This lies between $\frac12$ and $1$. The hollow globe comes in behind the roller and before the hoop. 2. Only the sum over the tilt changes. Instead of $2$ it is $1-\cos30^\circ\approx0.134$, so the share is about $0.067$, one part in fifteen. 3. The net of the roller fits. For each place on the floor the height goes from $r^2$ to $1$, so the volume is $2\pi\int_0^1(1-r^2)\,r\,dr=2\pi\,(\frac12-\frac14)=\frac\pi2$. That is half of the barrel round it.
:::

## History notes

**A globe on a grave.** Archimedes proved that a globe has two thirds of the volume of the barrel that fits round it, and also two thirds of its surface, when the two lids are counted. He was so pleased with this that he asked for a globe and a cylinder on his tomb. In the year 75 BC Cicero was in Sicily and looked for it. He found a small column that rose a little above the bushes, with the two bodies on it. Men with sickles cleared the way, and about half of the lines of the verse below could still be read. The $\frac23$ is the quotient of $\frac43\pi R^3$ and $2\pi R^3$.

*Source: J. J. O'Connor and E. F. Robertson, "Archimedes of Syracuse", MacTutor.*

**Slow enough to be watched.** A falling stone is too fast for the eye, and a body on a slope is slow. Galileo studied slopes and pendulums in the years 1602 to 1604, and in this time he found the right law of falling. It was printed more than thirty years later, in his Discourses. The book was smuggled out of Italy and published in Leyden. The board in front of the hut uses the same slowness, and it lets one see a difference of $20$ centimetres.

*Source: J. J. O'Connor and E. F. Robertson, "Galileo Galilei", MacTutor; for the number of the Earth: NASA, "Earth Fact Sheet".*
