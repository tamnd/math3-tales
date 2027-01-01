---
title: A Saddle for a Monkey
form: 2
quote: "I went down without once walking straight. Nobody had asked me whether I was going to."
by: "The mule, if mules were asked"
---

The letter smelled of lions and was addressed to the best woodcarver within a day's walk of the circus. There was only one, so it reached him.

The keeper of the Round Hut had never sold anything but bowls, and he read the letter aloud at breakfast, with pride and a pause after each line.

::: {.verse}
**The Letter from the Circus**

| Dear Sir, a saddle has two dips,
|     And each leg sits in one.
| Our monkey slides about and slips
|     Until the show is done.
|
| He has two legs like you and me,
|     And yet our saddles fail:
| So make the dips not two but three,
|     And give one to the tail.
:::

All the saddles on his poles had two dips. So had every saddle that he had ever seen. He went to the shelf where the pattern pieces lay, and there he remembered his other worry. The number $ac-b^2$ had told him so nicely whether to nail on a cap, a bowl or a saddle. But it could also be $0$, and then it told him nothing. Alice had a feeling that these two worries would like to meet.

## Twins

She began with the bare pole. To see what it can hide, she wrote down two grounds and asked for their bends at $(0,0)$.

$$x^2+y^4\qquad\text{and}\qquad x^2-y^4.$$

The slopes to the east are $2x$ both times, the slopes to the north $4y^3$ and $-4y^3$. In the middle all of them are $0$, so the board lies level. The bends are $a=2$ to the east and $c=12y^2$ or $c=-12y^2$ to the north, which is $0$ in the middle. The mixed bend is $b=0$. So both grounds have the same three bends $2,0,0$ at $(0,0)$, and both have $ac-b^2=0$. A test that asks only for the bends must give both the same answer. But look at the heights.

| Step from the middle | $(0.5,0)$ east | $(0,0.5)$ north | $(0.5,0.5)$ northeast |
|---|---:|---:|---:|
| $x^2+y^4$ | 0.25 | 0.0625 | 0.3125 |
| $x^2-y^4$ | 0.25 | −0.0625 | 0.1875 |

On the first ground every place outside the middle is higher, because $x^2+y^4$ is a sum of two numbers that are never negative, and both are $0$ only in the middle. That is a hollow. On the second one goes down to the north and to the south.

![Figure 1. Twins with the same bends in the middle. Follow the black walk from south to north on both.](figs/01-en.svg)

One can also see why the test must be silent. The bent board of the last tale makes a small mistake. A cap can bear it, because a cap sinks in every direction, and near the pole it sinks by more than the mistake. With the bends $2,0,0$ the bent board is $x^2$, a gutter, and along the gutter it neither rises nor sinks. There even the smallest mistake counts. So the higher term decides, and here it is $y^4$ on one ground and $-y^4$ on the other.

Such a level place, with $ac-b^2=0$, is called **degenerate**. It means that one has to look at the next terms, one by one, and that there is no single recipe for it.

The bends are not quite useless there. If the ground has a negative bend in some direction, then in that direction it goes down on both sides, and the place cannot be a hollow. If it has a positive bend in some direction, it cannot be a top. So both twins were safe from being a top from the start.

## A name for all the others

What is the second twin, then? It is not a top and not a hollow. One goes up to the east and down to the north, as on a pass. The school gives all such places one name. A level place is a **saddle point** if it is neither a local maximum nor a local minimum. So however small a circle one draws around it, there are always higher places in it and lower ones.

Note what the name does not say. It does not say how many ways go up, and how many go down.

## Three dips

Alice took a formula in which each term has three letters, $x^3-3xy^2$, and asked for the heights on a circle with the radius $1$. At the angle $60°$ one has $x=\frac12$ and $y=\frac{\sqrt3}2$, so $y^2=\frac34$, and the height is $\frac18-3\cdot\frac12\cdot\frac34=-1$. In the same way she got the others.

| Angle from the east | 0° | 60° | 120° | 180° | 240° | 300° |
|---|---:|---:|---:|---:|---:|---:|
| Height | 1 | −1 | 1 | −1 | 1 | −1 |

Half way between two of them, at $30°$, at $90°$ and so on, the height is $0$. So once around the circle the ground goes up three times and down three times. If one goes $t$ times as far in the same direction, each of the three letters grows $t$ times, and the height is multiplied by $t^3$. For a positive $t$ this changes no sign, and what the circle says holds all the way in to the middle.

![Figure 2. The saddle for a monkey, in space and as a map. The monkey looks to the east. The black lines are the three ways down, and on the grey lines of the map the height is 0.](figs/02-en.svg)

That was the order from the circus: the monkey looks to the east and has a ridge in front of him, his legs hang down at $60°$ and at $300°$, and the tail hangs down behind, at $180°$. Mathematicians really call it the **monkey saddle**.

And the bends? To the east the bend is $6x$, to the north $-6x$, and the mixed bend is $-6y$. In the middle all three are $0$. The bent board is flat there, like a table. So here the two worries met: the monkey's saddle is a pole at which the test is silent.

![Figure 3. Once around the circle on two saddles. Above is x² − y², the saddle for a rider, below the saddle for a monkey.](figs/03-en.svg)

The flat board even had to come out. A bent board has the same height in two opposite directions, because $x$ and $y$ both change their sign and the squares do not notice. But opposite the tail the monkey needs a ridge. No formula with two letters in each term can do that.

## Straight ahead is not enough

Oliver had been thinking about the bare pole as well. "If the bends are silent, one goes and looks," he said. "I walk straight through the place, in every direction. If I always go up, it is a hollow." It sounded careful. He had even learned from the soup, since he said every direction and not four.

Behind the stable there is a level place on which he could try it. We measure the ways $x$ and $y$ and also the height in hundreds of metres from the stable door, and there the height is

$$f(x,y)=(y-x^2)(y-2x^2).$$

Multiplied out, this is $y^2-3x^2y+2x^4$. The slopes are $-6xy+8x^3$ to the east and $2y-3x^2$ to the north, and at the door both are $0$. So the board lies level there.

Straight to the north, with $x=0$, the height is $y^2$, and that is never negative. Straight to the east, with $y=0$, it is $2x^4$, and that is not negative either. Every other straight line is slanted, $y=mx$, and one can take out $x$ twice:

$$f(x,mx)=x^2(m-x)(m-2x).$$

Near the middle $x$ is small compared with $m$, both brackets have the sign of $m$, and their product is positive. So on each straight line the stable door is the lowest place, at least for a while. To the northeast, where $m=1$, the height after $x=0.1$, which is $10$ metres to the east and $10$ to the north, is $0.01\cdot0.9\cdot0.8=0.0072$, or $72$ centimetres. Oliver came back from all his straight walks and declared the place a hollow.

Meanwhile the mule stood on lower ground and chewed. He is called Perhaps, because this is what his driver answers if one asks whether they will arrive. He had gone out of the stable door in a wide arc, always on the curve $y=\frac32x^2$. There the first bracket is $\frac12x^2$ and the second is $-\frac12x^2$, and so

$$f\bigl(x,\tfrac32x^2\bigr)=-\tfrac14x^4.$$

This is below $0$ everywhere except at the door. At $x=0.1$ it is only $-0.000025$, a quarter of a centimetre, and only a mule notices that. At $x=0.5$ it is $-\frac1{64}$, about a metre and a half.

![Figure 4. The map behind the stable. Between the two parabolas y = x² and y = 2x² the ground lies below 0. The orange points show where three slanted lines walk in.](figs/04-en.svg)

How can both be right? Look at the blue strip. Between the parabolas one bracket is positive and the other negative. The lines to the north and to the east never enter it. Every slanted line begins outside the strip too, but it enters the strip later, at $x=\frac m2$. For $m=1$ that is after $50$ metres to the east, for $m=\frac1{10}$ after $5$ metres, for $m=\frac1{100}$ after half a metre. So each line has its own piece of good ground, but this piece can be as short as you like. Therefore there is no circle around the door, however small, in which all ground is higher. Each circle holds a piece of the strip, and in the strip goes the mule.

![Figure 5. Heights along two straight lines and along the way of the mule. In the first two pictures the middle is the lowest place nearby, and in the last it is the highest.](figs/05-en.svg)

With a real bowl this cannot happen. There the ground rises by at least a fixed number times $r^2$, with the same number for all directions, and therefore one circle is good for all of them. But the bends of our ground are $a=-6y+24x^2$, $b=-6x$ and $c=2$, and at the stable door that is $0$, $0$ and $2$. It is a gutter again.

What does one do, then, at a bare pole? To prove a hollow, one has to show for all places nearby at once that none is lower, as with the sum $x^2+y^4$. To prove a saddle point, two ways are enough, one that goes up and one that goes down, and they may be as bent as they like.

## The road so far

![Figure 6. What to do when the bends say nothing.](figs/06-en.svg)

The saddle was finished on a Friday. Professor Abel tried it out on a barrel, because there was no monkey, and reported that one misses a tail. Then it was tied on the mule, who set out for the circus in a wide curve. Alice had run her hand over the wood once more. It was a round piece, and its only level place was in the middle, where it was neither highest nor lowest. But a piece of wood must have a highest place somewhere. Must it? And where does one look for it, if no level board will show it?

## The mathematical secret

> **Saddle point:** a critical point $\mathbf a$ of $f$ at which $f$ has no local extremum. In every ball around $\mathbf a$ there are points with a larger value than $f(\mathbf a)$ and points with a smaller one.
>
> **Degenerate critical point:** the determinant of the Hessian matrix $H$ is $0$ there. With two unknowns this is $ac-b^2=0$, and then the second derivative test is silent.
>
> **What the bends still say:** if $f$ has continuous second derivatives and a local minimum at $\mathbf a$, then the bend in every direction is $0$ or positive. If bends of both signs appear, $\mathbf a$ is a saddle point.
>
> **Lines are not enough:** $(y-x^2)(y-2x^2)$ has a strict local minimum at $(0,0)$ on each straight line through $(0,0)$, and still $(0,0)$ is a saddle point.

The bend in a direction is the second derivative that one finds on the straight walk in this direction. In the words of the second tale, at a local minimum the matrix $H$ is positive definite or positive semidefinite, which means that its square form is nowhere negative. With two unknowns, bends of both signs mean $ac-b^2<0$. With three or more, the determinant can be $0$ and bends of both signs can be there all the same, and then the place is a saddle point too, because one way up and one way down are enough.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Degenerate | A bare pole | Know when the bends are silent |
| Twins | $x^2+y^4$ and $x^2-y^4$ | Show that the bends cannot decide here |
| Saddle point | Higher and lower in every circle | One name for all that is no top and no hollow |
| Monkey saddle | Two legs and a tail | Remember that there can be more than two ways down |
| Straight lines | The mule in the blue strip | Do not prove a hollow by straight walks |

## Think about it

1. What kind of place is $(0,0)$ for $x^4+y^4$, for $-x^4-y^4$ and for $x^4-y^4$? What does the test say?
2. What kind of place is $(0,0)$ for $x^2+y^3$?
3. Someone finds that the bends at a level place are $a=0$, $b=0$ and $c=-3$. What can the place be, and what can it not be?

::: {.answers}
**Answers.** 1. A hollow, a top and a saddle point. All bends are $0$, so the test is silent three times. 2. A saddle point. On the line $x=0$ the height is $y^3$, which is positive to the north and negative to the south. The bends are $2,0,0$ again. 3. To the north the ground goes down on both sides, so it is not a hollow. It can be a top, as with $-x^4-\frac32y^2$, or a saddle point, as with $x^4-\frac32y^2$.
:::

## History notes

**An error that was copied for a long time.** In 1884 a textbook of the calculus appeared in Turin. It was based on the lectures of Angelo Genocchi, and on the title page stood that it had additions by Dr. Giuseppe Peano. In these remarks Peano showed that the usual reasoning for the silent case was false. Harris Hancock, who wrote a book on maxima and minima in 1917, traced the error back to Lagrange and found it again in Bertrand, Serret and Todhunter. He uses as the classic example the product $(y-p^2x^2)(y-q^2x^2)$, which is our ground behind the stable. Genocchi declared that he had had no part in the book, and that all was due to "that outstanding young man".

*Source: H. Hancock, Theory of Maxima and Minima, 1917, preface and sections 24 and 25, and MacTutor, "Giuseppe Peano".*
