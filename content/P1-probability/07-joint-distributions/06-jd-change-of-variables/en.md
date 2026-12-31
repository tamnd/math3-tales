---
title: A Straw on a Round Table
form: 2
quote: "Dropped, pushed and rolled in one afternoon, and three people wrote it down. At home in the broom it was quieter."
by: "A straw"
---

"One in three," said Oliver. "One in two," said Alice. "One in four," said the kite maker. They had taken turns the whole afternoon with the same straw and the same round table, and nobody had counted wrong.

On this table a triangle is drawn in chalk. Its three sides are equal, and its corners lie on the edge. The kite maker needs it for her spars. She lays a stick across the table. The piece of a straight line inside a circle, from edge to edge, is called a **chord**. If the chord is longer than a side of the triangle, she takes the stick for a large kite. So the question of the afternoon was this one: if a straw falls across the table without any preference, how often is its chord longer than the side?

Each of them had taken great care that no preference came in. How can there be three answers?

![Figure 1. The round table from above. The long straw is longer than a side of the triangle, the short one is not.](figs/01-en.svg)

## Three fair ways

Oliver had thought that a straw crosses the edge twice. So he spun a bottle in the middle of the table, marked the point on the edge at which it pointed, spun it again and marked a second one. Then he laid the straw through both.

Alice had thought that what counts is how far from the middle the straw lies. She spun the bottle once and laid a ruler from the centre to the edge in this direction. On the ruler she chose a place, and no part of it was preferred. There she laid the straw at right angles to the ruler.

The kite maker had thought that a straw has a middle. She closed her eyes and let a lentil fall on the table, again and again, until it stayed on it, and no part of the table was preferred. Then she laid the straw so that the lentil was exactly in the middle of the chord.

| Who | What is chosen without preference | Long straws in 300 |
|---|---|---:|
| Oliver | two points on the edge | 97 |
| Alice | a point on a ruler | 155 |
| The kite maker | a point on the table | 75 |

"Then two of us have cheated without noticing," said Oliver. But that is not how it is. Let us look at one straw after the other.

## When is a straw long?

Take half the width of the table as the unit, so that the radius is 1. If a straw lies at the distance $d$ from the centre, the middle of its chord is there. From the centre to an end of the chord it is 1, so by the theorem of Pythagoras half the chord is $\sqrt{1-d^2}$, and the whole is $2\sqrt{1-d^2}$. The nearer to the centre, the longer it is.

The sides of the triangle are chords too. They are at the distance $\frac12$ from the centre, because in a triangle with equal sides the centre cuts each height in the ratio $2:1$, and the longer part is the radius 1. So a straw is long exactly if its distance is less than $\frac12$. Now three short calculations are enough.

**Oliver.** Turn the table until a corner of the triangle lies at his first point. The two other corners cut the edge into three equal arcs. The straw is longer than the side if the second point falls in the arc opposite, and that is $\frac13$ of the edge.

**Alice.** The straw is long if her point lies on the inner half of the ruler. That is $\frac12$.

**The kite maker.** The straw is long if the lentil lies in the disc with radius $\frac12$ round the centre. This disc has the area $\pi\cdot\frac14$, the table has $\pi$. That is $\frac14$.

![Figure 2. Each way asks for another part: an arc, a piece of a ruler, a disc.](figs/02-en.svg)

So in 300 straws one expects 100, 150 and 75 long ones, and that is close to what they had counted. Each of the three is right for the way in which it was drawn. The words "without any preference" do not yet say what is not preferred, points on the edge, places on a ruler or places on the table. A question about a chance is complete only when it is said how one draws.

## Rings on the table

Alice was still not content. Her own number is the distance from the centre. The kite maker's straw has such a distance too. Every place on the table is as good as every other, so why is not every distance as good as every other?

She drew rings on the table, each a tenth wide. The innermost, from 0 to $0.1$, has the area $\pi\cdot0.01$. The ring from $0.5$ to $0.6$ has $\pi\cdot(0.36-0.25)=\pi\cdot0.11$. It is just as wide, and it has eleven times as much room for lentils.

A thin ring at the distance $r$ is nearly a strip that one can unroll. It is $2\pi r$ long. On the table the thickness of the chance is everywhere $\frac1\pi$, since the whole area is $\pi$. So the distance has the density

$$2\pi r\cdot\frac1\pi=2r,$$

which is 0 at the centre and 2 at the edge. The chance of a distance up to $\frac12$ is the area below this line, a triangle, $\frac12\cdot\frac12\cdot1=\frac14$. That is the lentil's answer again.

![Figure 3. Two pieces with the same steps in r and in the angle. Outside there is more room, and the factor is r.](figs/03-en.svg)

In general, one describes a point by other numbers, here by the distance $r$ and the angle $\theta$ (the Greek letter "theta") instead of $x$ and $y$. A small step in $r$ and a small step in $\theta$ cut out a small piece of the plane. A piece of a ring from $r_1$ to $r_2$ over the angle $\theta$, measured in radians, has the area

$$\tfrac12\theta\,(r_2^2-r_1^2)=\tfrac{r_1+r_2}2\cdot(r_2-r_1)\,\theta.$$

That is the step in $r$ times the step in the angle, times the middle radius. So the **factor** is $r$. The chance of the piece stays the same, whatever one calls it. If therefore $f(x,y)$ is the thickness on the plane, then the thickness for the pair of distance and angle is $f(x,y)\cdot r$.

It works for other new numbers too. Suppose somebody measures the same table in half units, $u=2x$ and $v=2y$. One square of the new numbers, 1 by 1, is only $\frac12$ by $\frac12$ in the old ones, so it has a quarter of the area and of the chance. The new thickness is the old one times $\frac14$. One **multiplies** by the old area that belongs to one new unit. Often one knows it the other way round, that every area becomes 4 times as large in the new numbers. Then one **divides** by 4, and it is the same.

The three laws of the distance now stand side by side. For Alice it is flat with the height 1. For the kite maker it is $2d$. For Oliver it takes a step more. Let $\alpha$ be the angle between his chord and the line from the centre to one of his points. It is flat from 0 to a right angle, $\frac\pi2$, and the distance is $\sin\alpha$. So the distance is at most $d$ if $\alpha$ is at most $\arcsin d$, the angle with the sine $d$. The chance of this is $\arcsin d$ divided by $\frac\pi2$, or $\frac2\pi\arcsin d$. For $d=\frac12$ the angle is $\frac\pi6$, and out comes $\frac13$ again. The density is the slope of this curve, $\frac2{\pi\sqrt{1-d^2}}$. It climbs without end towards the edge, but the area under it is 1, because it is $\frac2\pi\arcsin1$.

![Figure 4. The distance of the straw from the centre, for the three ways. The marked areas are 1/3, 1/2 and 1/4.](figs/04-en.svg)

::: {.verse}
**Three Ways to Fall**

| Two marks upon the edge for one,
|     A ruler for the next,
| A lentil for the last of them,
|     And Oliver perplexed.
|
| Now, which of them has fallen right?
|     The table will not say.
| Say first how you will lay the straw,
|     Then count them in that way.
:::

## Round the peg

On the field behind the house there is a peg in the ground. The kite maker's kites are made to come down there, and they do so with errors. The error $X$ to the east and the error $Y$ to the north are independent, both normal with the mean 0 and the standard deviation 1 (in steps). The thickness is the product of two hills of Chapter 6:

$$\frac1{\sqrt{2\pi}}e^{-x^2/2}\cdot\frac1{\sqrt{2\pi}}e^{-y^2/2}=\frac1{2\pi}e^{-(x^2+y^2)/2}.$$

It is largest at the peg. "So most of them lie right at the peg," said Oliver, and he looked for them on her map of two hundred landings. Within a tenth of a step of the peg he found one.

In the new numbers $x^2+y^2$ is $r^2$, and the factor is $r$. The thickness for distance and angle is

$$\frac1{2\pi}\cdot r\,e^{-r^2/2}.$$

The angle $\theta$ does not occur in it, and the region is a rectangle, all distances with all angles. This is a product of the law of the angle, which is flat, and the law of the distance, $r\,e^{-r^2/2}$. So distance and direction are independent. The density of the distance is 0 at the peg, because the rings there are so small. It is largest at $r=1$, where its slope $(1-r^2)\,e^{-r^2/2}$ is 0.

Since $r\,e^{-r^2/2}$ is the slope of $-e^{-r^2/2}$, the chance of a distance up to $r$ is $1-e^{-r^2/2}$. Within a tenth of a step it is $0.005$, within one step $0.39$, and within two steps $0.86$. If one may look at only one small patch, it should be the one at the peg, where the thickness is largest. But the distance that comes most often is about one step, because the ring there has room for so many patches.

![Figure 5. Two hundred landings. They lie thickest at the peg, but 119 of them lie more than one step away.](figs/05-en.svg)

| Steps from the peg | Expected in 200 | Landings in figure 5 |
|---|---:|---:|
| 0 to a half | 24 | 22 |
| a half to 1 | 55 | 59 |
| 1 to one and a half | 56 | 56 |
| one and a half to 2 | 38 | 36 |
| more than 2 | 27 | 27 |

A computer uses this backwards. It draws a flat number between 0 and 1, say $0.39$, and asks at which distance the curve $1-e^{-r^2/2}$ has this height. That is at $r=1$. For $0.86$ it would be $r=2$. Then it draws a flat angle. The point that belongs to them has two coordinates, and these are two independent normal numbers.

## The road so far

![Figure 6. From three answers to one factor.](figs/06-en.svg)

The landings round the peg make a round cloud. In a drawer the kite maker keeps another list of points, which is not round at all. She builds each kite exactly as high as the person who is to fly it, and very often a father and his grown son had come together to be measured. Oliver had already seen that this cloud has the form of an egg. He also had an opinion about how to read it, and a week of washing-up to bet on it. If the father is very tall, how tall should one expect the son to be?

## The mathematical secret

> **Change of variables:** let $(X,Y)$ have the density $f$, and let $x=x(u,v)$, $y=y(u,v)$ describe each point of the plane by exactly one pair $(u,v)$ (up to a set of area 0), smoothly in both directions. Then $(U,V)$ has the density
>
> $$\begin{gathered}g(u,v)=f\bigl(x(u,v),y(u,v)\bigr)\cdot\lvert J\rvert,\\J=\frac{\partial x}{\partial u}\frac{\partial y}{\partial v}-\frac{\partial x}{\partial v}\frac{\partial y}{\partial u}.\end{gathered}$$
>
> **Distance and angle:** for $x=r\cos\theta$, $y=r\sin\theta$ it is $\lvert J\rvert=r$.
>
> **Round the peg:** for independent standard normal $X$ and $Y$ the distance $R$ and the angle $\Theta$ are independent, $\Theta$ is flat from 0 to $2\pi$, and
>
> $$P(R\le r)=1-e^{-r^2/2}\qquad(r\ge0).$$

The sign $\frac{\partial x}{\partial u}$ is the slope of $x$ if only $u$ moves and $v$ stands still. $J$ is the determinant of the four slopes and is called the Jacobian. For $r$ and $\theta$ it is $\cos\theta\cdot r\cos\theta+r\sin\theta\cdot\sin\theta=r$. The proof of the first statement is in the volume on calculus with several variables (N2), and determinants are in the volume on linear algebra (A1). The capital $\Theta$ is the angle as a random variable.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| How one draws | Bottle, ruler, lentil | Complete a question before one answers it |
| Distance of a straw | $2\sqrt{1-d^2}$, long if $d<\frac12$ | Bring three ways to one number |
| Factor $r$ | Rings of equal width | Go from $x$ and $y$ to distance and angle |
| Other factors | A table in half units | Multiply by the old area of one new unit |
| Round the peg | Thickest at the peg, and hardly a kite lies there | Keep thickness and chance apart |

## Think about it

1. How likely is it in each of the three ways that the chord is shorter than the radius?
2. Let $X$ and $Y$ have the density $f(x,y)$, and take $u=x$ and $s=x+y$ as new numbers. What is the factor, and what does the formula say if $X$ and $Y$ are independent?
3. The kite maker's helper wants a flat point on the table. He chooses the angle flat from 0 to $2\pi$ and the distance flat from 0 to 1. Where do too many points lie, and how can he repair it?

::: {.answers}
**Answers.** 1. $2\sqrt{1-d^2}<1$ means $d>\frac{\sqrt3}2\approx0.866$. Oliver: the second point must be within a sixth of the edge on one side or the other, $\frac13$. Alice: $1-0.866\approx0.13$. The kite maker: $1-\frac34=\frac14$. 2. Here $x=u$ and $y=s-u$, so $J=1\cdot1-0\cdot(-1)=1$. The density of the pair is $f(u,s-u)$. If the two are independent, it is $f_X(u)\,f_Y(s-u)$, and the marginal density of $s$ is the convolution of the fourth tale. 3. Too many lie near the centre. The distance needs the density $2r$, so $P(R\le r)=r^2$. He draws a flat number between 0 and 1 and takes its root.
:::

## History notes

**Broom straws on the floor.** In 1889 Joseph Bertrand put the question of the straw, with a line and a circle, and gave the three answers $\frac12$, $\frac13$ and $\frac14$ to show that the question was not well put. In 1973 the physicist Edwin Jaynes answered that it can be well put. If somebody throws a straw from far away and the circle was not aimed at, then the law must stay the same when the circle is moved a little or made smaller. Only one law of the distance does so, the flat one, with the answer $\frac12$. He and Charles Tyler also tried it. They tossed broom straws from a standing position at a circle of five inches on the floor, and 128 tosses agreed with the flat law. So for straws that are thrown like this, Alice's way to draw is the right one.

*Source: E. T. Jaynes, "The Well-Posed Problem", Foundations of Physics 3, 1973, pages 477 to 493.*
