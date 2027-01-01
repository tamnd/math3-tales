---
title: First the Cabin, Then the Cold
form: 2
quote: "Passengers are asked not to shout at the mountain. It has not moved."
by: "Notice in cabin number 2"
---

That afternoon no place on the mountain grew colder, and yet Oliver put on a second jumper after a minute and a half in the cable.

He rode with Alice and Professor Abel in cabin number 1 of the cable, and he sat in front. Beside the cable stood masts, and each mast had a thermometer. The keeper of the cable, a woman who owned two cabins, one clock and a great many thermometers, had copied their numbers into her book at noon. By evening not one of them had changed. But the cabin had a thermometer too, at its window, and that one was falling. The keeper wanted to know how fast, in degrees per minute, because at 2 degrees per minute she has to give out blankets.

How can it get colder for the traveller when it gets colder nowhere?

![Figure 1. The masts keep their numbers, and the cabin goes from one number to the next.](figs/01-en.svg)

## Two machines, one behind the other

The keeper unrolled her map. The lower station is at $(0,0)$. The first number of a place counts the way to the east and the second the way to the north, and the unit is 100 metres. In the north-east lies a glacier, so it is colder the farther one goes to the east and to the north. From her thermometers she had found a rule: at the place $(x,y)$ it is $12-\frac{1}{10}xy$ degrees.

The engine has a rule as well. After $t$ minutes the cabin is at the place $(2t,\,3t^2)$. It goes east at a steady pace, and to the north it becomes faster and faster. On the map its rope makes a bend, which is unusual for a cable.

| Minute $t$ | Place of the cabin | Degrees at this place |
|---:|---|---:|
| 0 | $(0,\,0)$ | 12 |
| 0.5 | $(1,\,0.75)$ | 11.925 |
| 1 | $(2,\,3)$ | 11.4 |
| 1.5 | $(3,\,6.75)$ | 9.975 |

So two machines stand in a row. The clock goes into the first one, and a place comes out. The place goes into the second one, and the cold comes out. The thermometer at the window never looks at the clock. It only hears of the clock through the place.

![Figure 2. The map. On each grey line it is equally cold everywhere. The dots are the cabin after 0, 0.5, 1 and 1.5 minutes.](figs/02-en.svg)

## Minutes, metres, degrees

Let us stand at the end of the first minute. The cabin is at $(2,3)$. Two things can be read off here.

The map tells us the slopes of the cold here. Whoever goes 100 metres to the east adds 1 to $x$ and loses $\frac1{10}\cdot3=0.3$ degrees. Whoever goes 100 metres to the north adds 1 to $y$ and loses $\frac1{10}\cdot2=0.2$ degrees. The engine tells us the speeds now: 200 metres per minute to the east, and 600 metres per minute to the north. The 600 comes from $3t^2$, which grows at the rate $6t$.

Oliver was ready first. He added the slopes, $0.3+0.2=0.5$, asked for the whole speed, which is about 630 metres per minute, and multiplied. That made 3.2 degrees per minute, and he demanded a blanket at once.

But he had counted each metre twice. The 0.3 belongs to the metres to the east, and the cabin makes only 200 of these in a minute. The 0.2 belongs to the metres to the north. One has to take each direction by itself:

| Way | Hundreds of metres per minute | Degrees per hundred metres | Degrees per minute |
|---|---:|---:|---:|
| through the east | 2 | $-0.3$ | $-0.6$ |
| through the north | 6 | $-0.2$ | $-1.2$ |
| both ways together | | | $-1.8$ |

Along one way the numbers are multiplied: so many hundreds of metres in a minute, so many degrees for each hundred metres. The ways themselves are added, because the cold at the window loses a little through each of them. Here and now it falls by 1.8 degrees per minute, and there is no blanket yet.

![Figure 3. From the clock to the thermometer there are two ways. Multiply along each way, then add.](figs/03-en.svg)

This is the **chain rule**: the rate of the whole is, for each direction, the slope here times the speed in this direction, and then the sum.

::: {.verse}
**In the Front Seat**

| The masts still had the warmth they had,
| As steady as the trees.
| But Oliver looked out and said,
| "We've lost some more degrees."
|
| "The cold," said Alice, "does not come.
| It waits along the line.
| You ride to it, and so your nose
| Turns blue ahead of mine."
:::

## Two arrows

The two slopes form an arrow on the map, the gradient (Chapter 4). At $(2,3)$ it is $(-0.3,\,-0.2)$, and it points to where it gets warmer fastest, back towards the valley. The two speeds form an arrow too, the velocity $(2,6)$. What the table did is the dot product of the two arrows: first number times first, second times second, and add.

$$(-0.3,\,-0.2)\cdot(2,\,6)=-0.6-1.2=-1.8$$

The picture of it is in the volume on linear algebra (A1, Chapter 10): the length of one arrow times the length of the shadow that the other throws on its line. If the shadow falls in the opposite direction, the product gets a minus sign. So it is here: the gradient points to the valley, the cabin goes towards the glacier, and the shadow of the velocity falls backwards. If the cabin went back with the velocity $(-2,-6)$, the shadow would fall forwards, and it would get warmer by 1.8 degrees per minute.

And then there was cabin number 2, which crossed the same place a little later on a second rope, with the velocity $(2,-3)$. The number on its thermometer stood still, since $(-0.3)\cdot2+(-0.2)\cdot(-3)=-0.6+0.6=0$. At that moment it was moving exactly along a line of equal cold.

![Figure 4. The place (2, 3) with the gradient and the velocities of both cabins. The gradient is drawn ten times as long. Cabin 2 touches the line of 11.4 degrees.](figs/04-en.svg)

## What became of the small mistakes

The rate $-1.8$ speaks about one moment. In the next half minute the cabin gets faster and the slopes change. So how good is the promise "step times $-1.8$"? The keeper compared it with the true numbers.

| Step after minute 1 | True change | Step times $-1.8$ | Mistake |
|---:|---:|---:|---:|
| 0.5 | $-1.425$ | $-0.9$ | $-0.525$ |
| 0.1 | $-0.1986$ | $-0.18$ | $-0.0186$ |
| 0.01 | $-0.0181806$ | $-0.018$ | $-0.0001806$ |

The last mistake is less than two hundredths of its step of 0.01. That is what counts: the mistake becomes small even when one divides it by the step. But why must it?

Alice took the last mistake apart. In 0.01 minutes the engine should bring the cabin $0.06$ to the north. In truth it brings it $3\cdot1.01^2-3=0.0603$. That is the mistake of the first machine. The second machine makes its own mistake, because the slopes change a little under way.

| Whose mistake | How it arises | Degrees lost in addition |
|---|---|---:|
| the engine | $0.0003$ too far north, times the slope $0.2$ | $0.00006$ |
| the mountain | $\frac1{10}$ times both moves, $\frac1{10}\cdot0.02\cdot0.0603$ | $0.0001206$ |
| together | | $0.0001806$ |

It is the same for other machines. The mistake of the first one is small compared with the step, and the slopes of the second one only multiply it by a fixed number. The mistake of the second one is small compared with the move of the cabin: here it is $0.00012$ for a move of about $0.064$. And the move is not much longer than the step, here about 6.4 times as long. So both mistakes are small compared with the step.

There is one condition. At the place of the cabin a flat board must fit the cold in all directions at once, with a mistake that is small compared with the distance. This is what "differentiable" meant in Chapter 4.

## The spring where two slopes were not enough

On a meadow above the cable there is a spring, and we count the places from there. Due east of it, due west, north and south it is 12 degrees everywhere. So both slopes at the spring are 0, and Oliver concluded that a walker loses nothing at the spring, whichever way he goes.

Alice walked to the north-east, equally far to the east and to the north, and read her thermometer.

| Place | $(0,\,0)$ | $(0.01,\,0.01)$ | $(0.1,\,0.1)$ | $(1,\,1)$ |
|---|---:|---:|---:|---:|
| Degrees | 12 | 11.995 | 11.95 | 11.5 |

At $(t,t)$ it is $\frac t2$ degrees colder. The cooling starts at once, at the rate $\frac12$, while the rule of the two ways says $0\cdot1+0\cdot1=0$. (The formula of this odd meadow is $12-\frac{x^2y}{x^2+y^2}$, with 12 at the spring.) At the spring no flat board fits, so the condition of the chain rule is missing. The level board of the two slopes is wrong by $\frac t2$ at $(t,t)$, and that is not small compared with the distance. Two slopes speak about two directions. Only if the cold is differentiable here do they speak for all the others.

![Figure 5. Left, three walks from the spring. Right, the thermometer at the places of each walk: two walks stay at 12, and the one between them falls at once.](figs/05-en.svg)

## What the keeper does with it

Since then the keeper no longer rides along to measure. She keeps one list of slopes, which belongs to the mountain, and one list of speeds, which belongs to the engine. If she gets a new engine, she changes the second list only.

Oliver discovered that he had received an old rule as a present. How fast does the product $xy$ grow when both factors change? Multiplying is a machine too. Its slope for $x$ is $y$, and its slope for $y$ is $x$. So the rate is $y$ times the speed of $x$ plus $x$ times the speed of $y$, and at minute 1 that is $3\cdot2+2\cdot6=18$. This is the product rule for one variable. It is also the sum from the table once more, because the cold is $12-\frac1{10}xy$, and a tenth of 18 is 1.8.

## The road so far

![Figure 6. The steps of this tale, and the two places where one must take care.](figs/06-en.svg)

::: {.verse}
**What a Minute Costs**

| How many metres in a tick?
| What does each metre cost?
| You multiply, and that is what
| Along one way is lost.
|
| But east and north are two such ways,
| Add both, and you are through.
| And take the slopes from where you are:
| The old ones will not do.
:::

At the upper station the keeper unlocked her engine house. In it stood a machine with two handles in place of one clock, and each handle turned each wheel. How many ways are there now from a handle to the last dial, and who is going to keep count of them?

## The mathematical secret

> **Chain rule along a path.** If the curve $\gamma$ is differentiable at $t$ and the function $g$ is differentiable at the place $\gamma(t)$, then
> $$(g\circ\gamma)'(t)=\nabla g(\gamma(t))\cdot\gamma'(t).$$
>
> **Chain rule, total form.** If $f$ is differentiable at $\mathbf a$ and $g$ is differentiable at $f(\mathbf a)$, then $g\circ f$ is differentiable at $\mathbf a$, and
> $$D(g\circ f)(\mathbf a)=Dg(f(\mathbf a))\circ Df(\mathbf a).$$
>
> **Condition.** The partial derivatives of $g$ alone are not enough.

The sign $\circ$ is read from right to left: $g\circ f$ means first $f$, then $g$. In the tale $\gamma(t)=(2t,3t^2)$ is the cabin and $g$ is the cold. $\nabla g$ is the gradient, the arrow of the two slopes. The letter $D$ stands for the total derivative, the linear machine that belongs to the flat board at a place. So the second line says: the board of the whole is the board of the first machine followed by the board of the second one, and the second board is taken at the place where the first machine has put us. In the next tale the boards become tables of numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A function of a function | The thermometer hears of the clock through the place | See which machine comes first |
| Multiply along a way, add the ways | $-0.6$ through the east, $-1.2$ through the north | The rate for somebody who moves |
| Gradient times velocity | Cabin 2 moves along a line of equal cold | See when nothing changes |
| Two small mistakes | $0.00006$ and $0.0001206$ | Why the rule is exact for a moment |
| Differentiable, not only two slopes | The walk from the spring to the north-east | Know when the rule may be used |

## Think about it

1. Where is the cabin after half a minute, and how fast does its thermometer fall there?
2. The engine stops at minute 1 and the cabin hangs at $(2,3)$. What does the chain rule say, and is it right?
3. Somebody takes the slopes at $(0,0)$, where he bought his ticket, and the speeds of minute 1. What does he get, and what is his fault?

::: {.answers}
**Answers.** 1. It is at $(1,\,0.75)$. The slopes there are $-0.075$ and $-0.1$, the speeds are $2$ and $6\cdot0.5=3$. So the rate is $-0.15-0.3=-0.45$ degrees per minute. 2. The velocity is $(0,0)$, so the rate is $0$. That is right, because the cabin stays at a place whose cold does not change. 3. At $(0,0)$ both slopes are $0$, so he gets $0$. The slopes must be taken where the cabin is now, and the cabin is no longer at the ticket office.
:::

## History notes

**A chain for merchants.** Long before it stood in books on slopes, the chain rule belonged to trade. It was the rule for changing one measure into another when a third measure lies between them. Old Dutch books call it "Den Kettingh-Regel". In 1795 an English book on trade promised on its title page the "Chain Rule of Three", and its author signed as "an old Merchant". He multiplied along the chain, link by link, as the keeper does with minutes, metres and degrees.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (C)", entry "Chain rule", MacTutor History of Mathematics Archive.*

**An old rule with a young name.** Leibniz already used the rule for a function of a function in a manuscript of 1676. But for a long time it had only a long name, such as "rule for differentiating a function of a function". The German word "Kettenregel" has been found in a book by Hermann Rothe of 1921, where it is used for three or more functions, and in Richard Courant's lectures of 1927 for two. Courant's book came out in English in 1934. Probably this translation brought the words "chain rule" to English readers.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (C)", entry "Chain rule", MacTutor History of Mathematics Archive.*
