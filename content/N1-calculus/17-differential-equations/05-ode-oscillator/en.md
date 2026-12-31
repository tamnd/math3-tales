---
title: The Buoy That Bobs
form: 2
quote: "I have been at the right height nine times now. I should like to stay there once."
by: "Lummane, from the top of a pole"
---

Lummane only wanted to help. The longest marking pole, twelve metres of it with an iron foot, floated upright in the lake where the water is deepest, and someone had to put a rope round it. So the walker climbed from the boat onto the flat top of the pole, and there they stood in their grey coat and went up and down.

Every pole has one height at which it floats at rest. Lummane is a person who comes nearer to a goal each day by half of what is left, and they had planned to come to this height in the same way. The pole had other plans. It rose to the height of rest, went past it, stopped 5 decimetres above it, came back, went past it again and stopped 5 decimetres below. Oliver sat in the boat with the rope and called out each time that this was the right height.

A pole that has risen too high is pulled down by its weight, and one that is too deep is pushed up by the water. So everything pulls to the middle. Then why does it not simply stay in the middle, when it gets there?

## What pulls, and how much

Alice measured the height $y$ above the height of rest, in decimetres, and below it $y$ is negative. The time $t$ runs in seconds. The slope $y'$ is the speed, positive upwards. The slope of the speed, $y''$, is called the **acceleration**. It says how much speed is added per second, and this is what a pull does. Suppose that the pole rises with 4 decimetres per second and the pull stays the same for two seconds:

| Pull $y''$ | Speed at the start | After 1 second | After 2 seconds |
|---:|---:|---:|---:|
| −3 | 4 | 1 | −2 |
| 0 | 4 | 4 | 4 |
| 3 | 4 | 7 | 10 |

With the pull −3 the pole has turned round before the two seconds are over.

How strong is the pull? With Lummane on it the pole goes 9.8 metres deep when it is at rest, and then the water carries its whole weight. If it stands 1 decimetre higher, a piece of 1 decimetre is missing under water, and one ninety-eighth of the weight is not carried. A thing that nothing carries falls, and each second it gets faster by 98 decimetres per second. One ninety-eighth of the weight does this only by 1. At a height of 3 decimetres it is 3, and always downwards. We count neither the friction in the water nor the water that has to move along, so this is a model. It gives a rule of a new kind:

$$y''=-y.$$

At the start of the watch the pole was 3 decimetres above the middle and rose with 4 decimetres per second. Alice wrote down what she saw at each quarter of a bob:

| Time (seconds) | Height $y$ | Speed $y'$ | Pull $y''$ |
|---:|---:|---:|---:|
| 0 | 3 | 4 | −3 |
| 1.57 | 4 | −3 | −4 |
| 3.14 | −3 | −4 | 3 |
| 4.71 | −4 | 3 | 4 |
| 6.28 | 3 | 4 | −3 |

![Figure 1. The height of the pole over two bobs. The orange arrows show the pull, which goes to the middle. Where the curve is above the middle it bends down, below the middle it bends up.](figs/01-en.svg)

The first question can now be answered. In the middle the pull is 0, and a pull of 0 leaves the speed as it is. After about 2.5 seconds the pole comes down through the middle for the first time, and just there it is faster than anywhere else, with 5 decimetres per second. Only on the other side does the pull begin to slow it.

## A curve that bends by its own height

Which curve has a slope of its slope that is the curve itself turned over? We met two of them at the wall of taps in Chapter 16. The slope of $\sin t$ is $\cos t$, and its slope is $-\sin t$. For $\cos t$ it goes in the same way. And because the rule is linear, one may multiply them by numbers and add them. Alice took

$$y=3\cos t+4\sin t,\qquad y'=4\cos t-3\sin t.$$

At $t=0$ this has the height 3 and the speed 4, as it should, and the slope of $y'$ is $-4\sin t-3\cos t=-y$. A movement by this rule is called a **harmonic oscillation**.

At all earlier rules one number was enough for the start. Here it is not. A second pole that starts at the same height 3, but is only let go there, follows $3\cos t$. The rule speaks of the second slope, so the start needs two numbers: where the pole is, and how fast it is.

![Figure 2. Two poles start at the height 3. One of them has a speed of 4, the other has none, and they part at once.](figs/02-en.svg)

## Once round in the clock's direction

Look at the table once more. The heights are 3, 4, −3, −4, and the speeds are 4, −3, −4, 3. In each row the two squares add up to $9+16=25$. Oliver drew a map on the wet boards of the boat, with the height to the right and the speed upwards, and marked each row as a point. All of them lay on a circle of radius 5.

![Figure 3. Height and speed as one point: the first number is the height, the second the speed. The point runs round a circle, in the direction of the clock.](figs/03-en.svg)

Between the rows it is no different, and one sees this from a slope. The sum $y^2+(y')^2$ has the slope $2yy'+2y'y''$. By the rule $y''$ is $-y$, so this is $2yy'-2y'y=0$. What has the slope 0 does not change (Chapter 8). At the top all of the 25 is height, in the middle all of it is speed, and on the way the one is changed into the other. The sum is called the **energy** of the movement, up to a fixed factor.

So the pole cannot come to rest, for at rest the sum would be 0. It cannot rise above 5 either. If one lets friction in, the sum shrinks slowly and the circle becomes a spiral, and in the evening Lummane does stand still. That is another rule, with one more term.

::: {.verse}
**The Walker on the Pole**

| I wished to stop at middle height,
|     It was not far to go.
| I passed it from above, in flight,
|     I passed it from below.
|
| When I stand still, I am too high
|     Or just as much too low,
| And at the middle I rush by,
|     The fastest that I go.
:::

## No other tomorrow

Could the pole do anything else with the start 3 and 4? In 17.2 and 17.4 a glass decided this. Here the energy does it. Suppose that a second solution began with the same height and the same speed. We take the difference $z$ of the two. In it the starts cancel, so $z$ begins with the height 0 and the speed 0. The rule holds for $z$ as well, since $z''=-y_1+y_2=-z$. So the sum $z^2+(z')^2$ does not change, and at the start it is $0+0$. Two squares have the sum 0 only if both are 0. Therefore $z$ is 0 at all times, and the two solutions are one.

So $3\cos t+4\sin t$ is the only solution with this start. For a start with the height $a$ and the speed $b$ it is $a\cos t+b\sin t$, and there is nothing beyond this.

## How long does one bob take?

Oliver now jumped up and down in the boat until waves ran and pushed the pole. When the water was calm again, the pole rose 8 decimetres instead of 5. He expected longer bobs, since the way is longer. The watch said 6.28 seconds, as before. Each movement is $a\cos t+b\sin t$, and cosine and sine are back at their start after $2\pi$, whatever $a$ and $b$ are. A pole that goes higher has a longer way, and it is faster by just as much.

![Figure 4. Three heights, one time. All of them are through the middle at the same moment.](figs/04-en.svg)

What does change the time is the pole. With a quarter of the depth, the same decimetre is four times as large a part of the weight, so the rule is $y''=-4y$. Its solutions are made of $\cos2t$ and $\sin2t$, because each of the two slopes brings a factor of 2. They are round in half the time, in 3.14 seconds.

With a spring it is the same. The **stiffness** $\kappa$ of a spring (a Greek k, kappa) is its force for each metre of stretch, in newtons per metre. At the stretch $y$ it pulls back with the force $\kappa y$. A force of 1 newton gives a mass of 1 kilogram the acceleration 1, in metres, and twice the mass only half of that. So the mass $m$ stands below: $y''=-\frac{\kappa}{m}y$. One round takes $2\pi\sqrt{\frac m\kappa}$.

| What is changed | Time for one round |
|---|---|
| A bigger push at the start | the same |
| Four times the mass on the spring | twice as long |
| Four times the stiffness | half as long |

This is of use where no scale works. In a space station every scale shows 0, so a person is strapped to a seat on a spring, and one measures how long a swing takes. With 600 newtons per metre and 2.3 seconds, seat and person together have a mass of about 80 kilograms.

![Figure 5. A mass on a spring. Four times the mass has twice the time.](figs/05-en.svg)

All this holds as long as the pull is exactly in proportion to the distance. A spring that is pulled too far no longer obeys, and a pole that jumps out of the water does not either.

## The road so far

![Figure 6. Two ways start at the rule. Sine and cosine give solutions, and the energy says that there are no more. The orange box tells how long one round takes.](figs/06-en.svg)

Towards evening Lummane had come to rest at last and tied the rope. They climbed into the boat with the remark that half of the rest each day was more restful. On the shore they had left a bucket full of water that morning. Now it stood there empty. The plug from the hole in its bottom lay beside it, and the stones around it were still wet. The rules of this chapter all tell what comes afterwards. Can one also run them backwards and find out when the bucket became empty?

## The mathematical secret

> **Theorem.** Let $y$ be a function on the whole number line with $y''+y=0$. Then
> $$y(x)=a\cos x+b\sin x\qquad\text{with}\qquad a=y(0),\quad b=y'(0).$$
> So for each two numbers $a$ and $b$ there is exactly one solution with this start.
>
> **Energy.** For each solution $y^2+(y')^2$ is constant, and its value is $a^2+b^2$.
>
> **One wave.** If $R=\sqrt{a^2+b^2}$ is not 0, there is an angle $\varphi$ with $\cos\varphi=\frac aR$ and $\sin\varphi=\frac bR$, and $y(x)=R\cos(x-\varphi)$. The number $R$ is called the amplitude.
>
> **Other springs.** For $\omega>0$ the solutions of $y''+\omega^2y=0$ are $a\cos\omega x+b\sin\omega x$. Their period is $\frac{2\pi}{\omega}$.

How to read the signs: $\varphi$ (phi) says how far the wave is shifted. For the pole $R=5$ and $\varphi\approx0.93$, so it was highest after 0.93 seconds. The letter $\omega$ (omega) says how fast one goes round. For a spring $\omega=\sqrt{\kappa/m}$, and $\kappa$ is the stiffness.

*Proof.* Let $z=y-a\cos x-b\sin x$. Then $z''+z=0$ and $z(0)=z'(0)=0$. For $E=z^2+(z')^2$ one gets $E'=2z'(z+z'')=0$. So $E$ is constant, and $E=E(0)=0$. Therefore $z=0$. In the same way $\bigl(y^2+(y')^2\bigr)'=0$.

For one wave the addition formula of the cosine gives $R\cos(x-\varphi)=R\cos\varphi\cos x+R\sin\varphi\sin x$, and this is $a\cos x+b\sin x$. For other springs let $u(s)=y\left(\frac s\omega\right)$. By the chain rule $u''=\frac1{\omega^2}y''=-u$, so $u$ is known from the theorem, and $y(x)=u(\omega x)$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $y''=-y$ | A pole that is always pulled to the middle | Springs, clocks, buoys |
| Two numbers at the start | Same height, with a push and without | The start of any rule with a second slope |
| Energy | A point on a circle of radius 5 | Shows how high it goes, without solving |
| Uniqueness | The difference has the energy 0 | There are no other solutions |
| Period $2\pi/\omega$ | A big bob takes as long as a small one | Clocks, and weighing without a scale |

## Think about it

1. A pole follows $y''=-y$ with $y(0)=2$ and $y'(0)=-1$. Give the solution. How high does it go?
2. Fix a number $c$. Show that $\sin(x+c)$ solves $y''=-y$. What does the theorem then say about $\sin(x+c)$?
3. Half a kilogram hangs on a spring of 50 newtons per metre. How long does one round take? Which mass needs twice as long?

::: {.answers}
**Answers.** 1. It is $2\cos x-\sin x$, and it goes up to $\sqrt{4+1}\approx2.24$. 2. Its slope is $\cos(x+c)$ and the slope of this is $-\sin(x+c)$. The start is $y(0)=\sin c$, $y'(0)=\cos c$. So $\sin(x+c)=\sin c\cos x+\cos c\sin x$, and the addition formula of Chapter 16 has a second proof. 3. $\omega=\sqrt{50/0.5}=10$, so one round takes $\frac{2\pi}{10}\approx0.63$ seconds. Four times the mass, 2 kilograms, needs twice as long.
:::

## History notes

**A patent that was not granted.** In 1660 Robert Hooke found a case of the law of springs while he was working on springs for the balance of clocks. A patent was prepared, and Wren, Moray and Brouncker supported it. Then Hooke saw that anyone who improved his design would get the money for it, and he refused to go on. He announced the general law only in 1678, in a lecture with the title *Of Spring*.

*Source: J. J. O'Connor and E. F. Robertson, "Robert Hooke", MacTutor History of Mathematics, University of St Andrews.*

**Buoys that do not see waves.** The measuring buoys of the National Data Buoy Center in the United States do not measure the height of the waves directly. Instruments on board measure how the buoy is accelerated up and down, or how far it is moved. A processor in the buoy works out the waves from this. Where the acceleration is measured, one begins with the second slope here too and asks for the movement.

*Source: National Data Buoy Center, "How are spectral wave data derived from buoy motion measurements?", ndbc.noaa.gov.*
