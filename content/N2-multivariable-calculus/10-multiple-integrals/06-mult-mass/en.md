---
title: Heavy Snow and Light Snow
form: 2
quote: "I am not heavy. I am merely old and well settled."
by: "A heap of January snow, when it was asked to move"
---

The scales in the passage of the snow store are as honest as their owner, and that morning they spoiled his breakfast. Two cans stood there, each of them holds twenty litres, and each was full to the brim. The first weighed eight kilograms without the can. The second weighed two.

"For years I have paid by the litre," said the milkman. "What have I been buying?"

Mostly air. New snow lies loosely, like a heap of feathers. In January it settles under its own weight, and by March the same can holds four times as many kilograms. The first can had been filled at the back, where the old snow lies, and the second one at the door. So one must ask each snow how much a litre of it weighs: $8:20=0.4$ kilograms in one can and $2:20=0.1$ in the other. Mass divided by volume is called the **density**. The sign for it is the Greek letter $\rho$, which is read "rho".

In a can the density is one number. But in the passage stood a long chest, and there it was not. The chest is $2$ metres long to the east, $1$ metre wide to the north, and the snow in it was half a metre deep. The men had begun in the west with old snow and ended in the east with new snow, and on the way the two had mixed. Alice pressed a ring into the snow at many places and weighed what was in it. Since the depth was the same everywhere, she wrote down how many kilograms lie on one square metre of the floor:

$$\rho(x,y)=200-75x$$

That is $200$ at the west end and $50$ at the east end. This is a density too, only that it is now counted on an area and not in a litre.

![Figure 1. The chest and its floor on the map. The darker the snow, the more kilograms lie on one square metre.](figs/01-en.svg)

## What the chest weighs

A single place has no size and no weight, and yet Alice had written a number of kilograms beside it. That number is a density. One takes a small field around the place, divides the kilograms on it by its area, and lets the field shrink. (Snow is made of grains, and the field should stay much larger than a grain. We count as if the snow could be divided without end.)

From the density one comes back to the mass in a familiar way. On a small field the density hardly changes, so the mass of the field is about density times area. Add all the fields, and make the net finer. This is a Riemann sum, and its limit is an integral:

$$m=\iint_D\rho\,dA$$

Here four strips will do, each half a metre wide. In each strip the density falls evenly, so the value in the middle of the strip is its average.

| Strip, $x$ | from 0 to 0.5 | from 0.5 to 1 | from 1 to 1.5 | from 1.5 to 2 |
|---|---:|---:|---:|---:|
| Density in the middle | 181.25 | 143.75 | 106.25 | 68.75 |
| Mass in kilograms | 90.625 | 71.875 | 53.125 | 34.375 |

The four masses add up to $250$ kilograms. The integral says the same: $\int_0^2(200-75x)\,dx=400-150=250$.

![Figure 2. The density above each place x, and the masses of the four strips. The area below the line is the mass of the whole chest.](figs/02-en.svg)

## Where the log must lie

The chest had to go into the yard, and Oliver knew how. One lays a round log under it, and then a child can hold it level with one finger. He put the log exactly in the middle, at $x=1$, and held out his finger. Guess what the chest did.

It tipped to the west. Between the log and the west end there were $162.5$ kilograms, and on the other side only $87.5$.

::: {.verse}
**The Log in the Middle**

| The log lay halfway, straight and neat,
|     Just where a log should go.
| The chest sat down on both his feet
|     And asked him: "Where's the snow?"
|
| Ask every shovel what it weighs,
|     And ask it where it lies.
| The chest will then lie still for days,
|     And feet will keep their size.
:::

Should one then move the log until the masses on both sides are equal? That is wrong too. Everybody who has sat on a seesaw knows that a light child far out holds a heavy child near the middle. What counts is the mass times its distance from the log. The chest lies still if these products, added up, are the same in the west and in the east. Put the log at $\bar x$. A spot at $x$ has the distance $x-\bar x$, which is negative in the west, so the condition is

$$\iint_D(x-\bar x)\,\rho\,dA=0,\qquad\text{that is}\qquad\bar x=\frac1m\iint_Dx\,\rho\,dA$$

For the chest the integral is $\int_0^2x(200-75x)\,dx=400-200=200$, and $\bar x=\frac{200}{250}=0.8$. They rolled the log twenty centimetres to the west, and Oliver's finger was enough.

![Figure 3. Above: with the log in the middle the chest tips to the west. Below: at 0.8 metres it lies still. The arrows show the masses of the strips.](figs/03-en.svg)

To the north nothing changes in the chest, so there the balance is in the middle, at $\bar y=\frac12$. The point $(\bar x,\ \bar y)=(0.8,\ 0.5)$ is called the **centre of mass**. It is the average of all places, and each place counts as much as its mass. One point is enough for all logs: under this point the log may also lie slantwise. The distance of the spot $(x,\ y)$ from a slanting line through the centre is

$$\alpha\,(x-\bar x)+\beta\,(y-\bar y)$$

with two fixed numbers $\alpha$ and $\beta$, and it is negative on one side of the line. (For a line that runs exactly to the north east, for example, they are $0.71$ and $-0.71$.) Multiply by the mass and add over the chest. The first part gives $\alpha\cdot0$ and the second $\beta\cdot0$, so the chest lies still on this log too.

## The lid on the broomstick

The round room has a wooden lid for its skylight, and it opens in two halves. Each half is a half disc with the radius $1$ metre, and the wood is equally thick everywhere. The milkman wanted to carry one half on the end of a broomstick, as waiters carry a tray. Where must the stick go?

Lay the straight edge along the x axis, with its middle at $(0,\ 0)$. The left part of the half lid is the mirror image of the right part. For each spot at $x$ there is a spot at $-x$ with the same mass, and the two products cancel. So $\bar x=0$ without any calculation, and the centre lies on the mirror line, which goes from the middle of the straight edge up to the top of the arc. This **symmetry** saves a whole integral each time that a body and its density are their own mirror image.

Now the height. The lid reaches from $0$ to $1$. Would you try $\frac12$? With equal wood the density cancels in the fraction, and one may put $\rho=1$. The area is half of $\pi$. Cut to the north, a cut at $x$ runs from $0$ to $\sqrt{1-x^2}$:

$$\iint_Dy\,dA=\int_{-1}^1\int_0^{\sqrt{1-x^2}}y\,dy\,dx=\int_{-1}^1\frac{1-x^2}2\,dx=\frac23$$

Therefore $\bar y=\frac23:\frac\pi2=\frac4{3\pi}\approx0.424$. The stick must go below the middle, because the lid is wide at the bottom and narrow at the top, and more wood lies low.

![Figure 4. The half lid. Left: two spots with the same mass on both sides of the mirror line. Right: the centre of mass is at the height 0.424, below the middle.](figs/04-en.svg)

The centre need not even lie in the wood. An iron ring has it in the middle of the hole, where no broomstick finds anything to hold.

## The table that did not want to turn

Cans are filled on a square board of $1$ by $1$ metre. It weighs $6$ kilograms and turns on an iron pin in its middle. On it stood two cans of $5$ kilograms each. With both cans close to the pin, a push with the thumb was enough. Then Alice moved them out towards two corners, and the thumb began to hurt. The scales would not have noticed any difference.

The reason is the speed. When the table turns, a spot at the distance $r$ from the pin moves $r$ times as fast as a spot at the distance $1$. Its energy of motion is $\frac12$ mass times speed squared, so the distance comes in squared. Twice as far costs four times as much. One adds mass times distance squared over the whole body, and this is its **moment of inertia**:

$$I=\iint_Dr^2\rho\,dA,\qquad r^2=x^2+y^2$$

Our board reaches from $-\frac12$ to $\frac12$ in both directions, and $6$ kilograms lie on its one square metre, so $\rho=6$. We cut to the north first:

$$I=\int_{-1/2}^{1/2}\int_{-1/2}^{1/2}6\,(x^2+y^2)\,dy\,dx=\int_{-1/2}^{1/2}6\Big(x^2+\frac1{12}\Big)dx=6\Big(\frac1{12}+\frac1{12}\Big)=1$$

Here $\frac1{12}$ is the integral of $y^2$ from $-\frac12$ to $\frac12$, and then that of $x^2$. (In the same way a board from $-a$ to $a$ and from $-b$ to $b$ with the mass $m$ has $I=\frac m3(a^2+b^2)$.)

Each can we count as a point with all its mass in the middle. A real can is as wide as a dinner plate, but this adds the same small amount at every distance, and we leave it out. Then the two cans add $2\cdot5\cdot r^2$:

| Distance of the cans, in metres | 0.1 | 0.2 | 0.3 | 0.4 |
|---|---:|---:|---:|---:|
| The cans alone | 0.1 | 0.4 | 0.9 | 1.6 |
| Cans and board | 1.1 | 1.4 | 1.9 | 2.6 |

![Figure 5. The table from above. The same two cans near the pin and far from the pin. The arrows show how fast each can moves while the table turns equally fast.](figs/05-en.svg)

![Figure 6. Distance and share of the two cans in the moment of inertia. At twice the distance the share is four times as large, at four times the distance sixteen times.](figs/06-en.svg)

The milkman did not believe it before he had sat on the table himself. He held a can in each outstretched hand, and Oliver gave him a push. Then his arms got tired, and he drew the cans to his chest. At once the table whirled round with him like a top. Without a further push the product of $I$ and the speed of turning stays the same. We take this law of mechanics on trust. So when $I$ falls, the speed must rise. (His own share of $I$ he did not wish to have calculated.)

## The road so far

![Figure 7. The road from two cans on the scales to the turning table.](figs/07-en.svg)

Mass, centre and moment: three times one adds small parts over a floor. Beside $dA$ stands $\rho$, or $x\rho$, or $r^2\rho$, and for the centre one divides by the mass at the end. But each of these floors could be written down, with a wall here and a curve there. When the milkman could stand straight again, he fetched a map of the lake from which his water comes. He wished to know its area. No formula in the world knows that shore. What does one integrate when nobody can write down the floor?

## The mathematical secret

> **Mass:** let $D$ be a floor with an area and $\rho>0$ a continuous density on it. Its mass is
>
> $$m=\iint_D\rho\,dA$$
>
> **Centre of mass:** the point $(\bar x,\ \bar y)$ with
>
> $$\bar x=\frac1m\iint_Dx\,\rho\,dA,\qquad\bar y=\frac1m\iint_Dy\,\rho\,dA$$
>
> **Symmetry:** if $D$ and $\rho$ stay the same when $x$ becomes $-x$, then $\bar x=0$.
>
> **Moment of inertia:** if $r(x,y)$ is the distance from a fixed axis, then
>
> $$I=\iint_Dr(x,y)^2\,\rho\,dA$$
>
> For a body in space one writes $\iiint$ and $dV$, and there is a third coordinate $\bar z$.

How to read the signs: $\rho$ (rho) is the mass on one unit of area, or in space the mass in one unit of volume. The bar in $\bar x$ means an average, and $\bar x$ is read "x bar". If $\rho$ is the same everywhere, it cancels in $\bar x$ and $\bar y$, and the centre depends on the shape only. At the turning speed $\omega$ (omega) the energy of motion is $\frac12I\omega^2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Density | Two full cans, one of them heavy | Give a weight to every place |
| Mass | Four strips of the chest | Add density times area |
| Centre of mass | A log at 0.8 and one finger | Support or lift a body |
| Symmetry | The mirror line of the half lid | Save an integral |
| Moment of inertia | Two cans on the turning table | See how hard a body is to turn |

## Think about it

1. Why does the log not belong at the place where the masses on both sides are equal?
2. Find the centre of mass of an equally thick triangle with the corners $(0,\ 0)$, $(1,\ 0)$ and $(0,\ 1)$.
3. What if the pin of the square board sits in a corner and no longer in the middle? Calculate $I$ for the empty board.

::: {.answers}
**Answers.** 1. A mass far from the log counts more than an equal mass near it, because mass times distance decides. At the place with equal masses the new snow in the east lies farther out than the old snow in the west, so the chest would tip to the east. 2. The area is $\frac12$. A cut at $x$ has the length $1-x$, so $\iint x\,dA=\int_0^1x(1-x)\,dx=\frac12-\frac13=\frac16$ and $\bar x=\frac16:\frac12=\frac13$. In the same way $\bar y=\frac13$. 3. Now $x$ and $y$ run from $0$ to $1$, and $\rho=6$. Then $I=6\cdot(\frac13+\frac13)=4$, four times as much as with the pin in the middle.
:::

## History notes

**First weighed, then proved.** In the summer of 1906 the philologist Johan Ludvig Heiberg found a manuscript of the tenth century, and in it stood a work of Archimedes called "The Method". There Archimedes tells how he found many of his results. Some things, he writes, first became clear to him by a mechanical method, and afterwards they had to be proved by geometry. In another work, on the balance of plane figures, he finds the centres of gravity of the triangle, the trapezium and a piece of a parabola. He had no integral, but he already asked where the log must lie.

*Source: MacTutor History of Mathematics, "Archimedes of Syracuse".*

**A clock for the sea.** In 1656 Christiaan Huygens patented the first pendulum clock. He hoped that seamen would find their longitude with such clocks, and two trials at sea followed in 1662 and 1686. In his book on the pendulum clock of 1673 he also dealt with the compound pendulum. This is a body that swings as a whole, and not only a small weight on a thread. Parts near the axis and parts far from it must then swing together, although they move at different speeds. It is the same question that the two cans put to Alice's thumb.

*Source: MacTutor History of Mathematics, "Christiaan Huygens".*
