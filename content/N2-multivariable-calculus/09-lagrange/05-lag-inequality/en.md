---
title: If the Fence Does Not Matter
form: 2
quote: "She does not lean on the fence. The fence leans on her."
by: "The farmer, about his goat"
---

The farmer's goat had one wish from morning to evening, and that was to stand higher. When she was let into a field, she climbed until every step she could take led down, and there she stayed and looked up. This was hard on the fences. The farmer had already mended one of them four times, and he asked the mender of paths which fences of a field one has to build strongly and which could be made of string.

The first field lies on the map of the hut. It has three sides: a fence along $x=0$, a fence along $y=0$, and a slanted one along $x+y=1$. The goat may go where

$$x\ge0\qquad y\ge0\qquad x+y\le1$$

This is not a path any more. She may stand at the fence, and she may stand anywhere in the field. Where will she be in the evening?

In the fields of this tale the climbing leads her to the highest place of the whole field. In other fields a goat who only climbs may stay on a smaller top, and we shall meet such a case below. So we always look for the highest place of the whole field.

## The goat at the fence

Alice first looked into the inside of the field. There the goat can take a step in every direction. So if the highest place lies inside, the ground must be level there. On the whole map it is level at four places, $(1,1)$, $(-1,-1)$, $(1,-1)$ and $(-1,1)$, and none of them lies in the field. So the highest place lies at a fence.

On the west fence and on the south fence the highest places are the ends, $(1,0)$ and $(0,1)$, with $1400$ metres. On the slanted fence it is the place of the bench, $(\frac12,\frac12)$, with $1475$ metres. There she stood, with her front feet on the lowest board.

![Figure 1. The field on the map of the hut. The goat is held by the slanted fence, and the arrow of the height points straight out through it.](figs/01-en.svg)

The arrow of the height is $(225,225)$ there, and it is $225$ times the arrow $(1,1)$ of the fence. Now the number $\lambda=225$ has a second meaning. The goat wants to go where the arrow points, and the fence does not let her. The number tells how strongly she pushes. If the fence is moved out a little, she gains height at the rate of $225$ metres for a kilometre of moving.

"A goat always stands at the fence," said Oliver. "So every fence has a price."

## The field beyond the summit

The farmer had a larger field too. It also begins at the fences $x=0$ and $y=0$, but it reaches to $x=2$ and to $y=2$, and its slanted fence runs along $x+y=3$. That makes five fences. In the evening Oliver walked along all its fences to find the goat. He walked for more than seven kilometres and found a good deal of wool and a hat.

The goat stood at $(1,1)$, on the summit, where the Society for Higher Benches had been having a picnic.

| Slanted fence | Highest place on this fence | Number $\lambda$ there | Where the goat stands |
|---|---|---:|---|
| $x+y\le1$ | $(\frac12,\frac12)$, 1475 m | 225 | at the fence, 1475 m |
| $x+y\le3$ | $(\frac32,\frac32)$, 1425 m | $-375$ | on the summit, **1600 m** |

On the fence of the large field the equations also have a solution, $(\frac32,\frac32)$. But the arrow of the height is $(-375,-375)$ there, since $300\,(1-\frac94)=-375$. It points **into** the field. At this place the goat would not lean on the fence. She would turn round and go up.

![Figure 2. Walking from the hut straight to the northeast. The first fence stands before the summit and holds the goat, the second stands behind it.](figs/02-en.svg)

## The sign of the price

A rule of the form $g\le c$ is called an **inequality constraint**. Its arrow $\nabla g$ points to where $g$ grows, and so it points out of the field. That gives the sign of $\lambda$ a meaning that it did not have on a path.

Let the highest place of the field lie on the fence. It is enough that it is the highest among the places nearby. Let $\nabla f=\lambda\nabla g$ there. If $\lambda$ were negative, the arrow of the height would point the opposite way from $\nabla g$, that is, into the field. Then a small step inwards, against $\nabla g$, would stay in the field and would lead up. At a highest place this is impossible. So

$$\lambda\ge0$$

On a path the number could well be negative. There the step inwards is forbidden, because it leads off the path. For a lowest place of a field everything is the other way round, and $\lambda\le0$.

If the highest place lies inside, the ground is level there, and $\nabla f=\mathbf 0$. This too can be written as $\nabla f=\lambda\nabla g$, with the price $\lambda=0$. So both cases fit into one line:

$$\lambda\,(g-c)=0$$

In words: either the fence is touched, and then $g-c=0$, or its price is $0$.

![Figure 3. The slanted fence is moved outwards from c = 0 to c = 3. Above: the height of the goat. Below: the price of the fence, which reaches 0 when the fence reaches the summit.](figs/03-en.svg)

For the fence $x+y\le c$ the best height is the one from the table of the Society, as long as $c$ is at most $2$. The price sinks from $300$ at $c=0$ over $225$ at $c=1$ to $0$ at $c=2$. If the fence is moved farther out than that, the goat does not get higher.

## Several fences at once

In the first field there are really three fences. We write all of them with $\le$, so that each arrow points outwards: $-x\le0$, $-y\le0$ and $x+y\le1$. At $(\frac12,\frac12)$ the goat touches only the third. The prices are $0$, $0$ and $225$, and now the farmer has his answer: string will do in the west and in the south. If these two fences are moved by ten metres, nothing changes for the goat.

But take the small word "price" seriously here as well. It speaks of a small move. If the west fence is torn down altogether, the field reaches as far as the west edge of the map, and its highest place is another one: $(-2,1)$, with $1600$ metres. A goat who only climbs will not get there. She stands at $(\frac12,\frac12)$, and from there every way goes down at first. So $(\frac12,\frac12)$ is now only a **local** highest place, the highest among the places nearby. The conditions that we are collecting hold at such places too, and they cannot tell them apart.

A goat can also stand in a corner. In the square field with $0\le x\le\frac12$ and $0\le y\le\frac12$ she gets to the same place as before, but now two fences hold her, one in the east and one in the north. Their arrows are $(1,0)$ and $(0,1)$, and

$$(225,225)=225\cdot(1,0)+225\cdot(0,1)$$

![Figure 4. The corner of the square field. Each arrow between the two arrows of the fences can be mixed from them without a negative number. An arrow outside this fan would lead the goat along a fence or back into the field.](figs/04-en.svg)

So three conditions hold at a highest place with several fences. First, the arrow of the height is mixed from the arrows of the fences. Second, no price is negative. Third, each fence that is not touched has the price $0$. These are the **conditions of Karush, Kuhn and Tucker**, or KKT for short. As in the tale of the tower there is a proviso: the arrows of the touched fences must be independent of each other. We have proved the case of one fence. The general case we take on trust. Its proof belongs to a book on optimization.

## Positive is not enough

If all prices are positive, is the goat at the highest place? Not always. Take a round field $x^2+y^2\le1$ with the height $f=x^2+2y^2-x$. Inside, the arrow $(2x-1,4y)$ is $0$ only at $(\frac12,0)$. On the fence the equations are $2x-1=2\lambda x$ and $4y=2\lambda y$. The second leaves $y=0$ or $\lambda=2$.

| Place | $\lambda$ | Height $f$ |
|---|---:|---:|
| $(\frac12,0)$, inside | 0 | $-\frac14$ |
| $(1,0)$ | $\frac12$ | 0 |
| $(-1,0)$ | $\frac32$ | 2 |
| $(-\frac12,\pm\frac{\sqrt3}2)$ | 2 | $\frac94$, **the highest** |

![Figure 5. The round field. At (1, 0) the goat leans on the fence, and yet the ground rises along the fence to both sides.](figs/05-en.svg)

At $(1,0)$ the goat would push against the fence with $\frac12$. But two steps along the fence, at $(0.87,\,0.5)$, she would already be higher, at about $0.38$. The sign tells only that the way **inwards** does not lead up. It says nothing of the ways along the fence. So at the end one compares, as always. That there is a highest place to be found follows from Chapter 2, because the field with its fence is compact.

And where a fence has no arrow, it cannot have a price either. The field $x^3+y^2\le0$ runs to the east into a sharp tip at $(0,0)$. The tip is its easternmost place, but the arrow $(3x^2,2y)$ is $(0,0)$ there, and no number makes $(1,0)$ out of it. Such places go on the list by hand.

The three conditions are used wherever a limit says "at most". The bakery of the second tale has at most so much flour and at most so many hours. If flour is left over in the evening, more flour would bring nothing, and its price is $0$. If the flour and the hours are both used up, their prices tell which of the two limits is worth loosening first.

## The road so far

![Figure 6. From a goat to the sign of a price.](figs/06-en.svg)

The farmer built one strong fence and two of string. The goat ate the string, but she did not go through, because on the other side every way went down at first.

::: {.verse}
**The Price of a Fence**

| The fence that stands before the top
| Must hold with all its might.
| It is the one that makes her stop,
| She leans there day and night.
|
| The fence that stands beyond the peak
| Hears neither push nor bleat.
| Its price is nought from week to week,
| Its paint is fresh and neat.
:::

On her last evening in the valley the mender of paths laid a round path about the hut. It climbs and falls three times on one round, and six times it touches a contour line. She has one bench left. Where would you put it?

## The mathematical secret

> **The sign of the multiplier.** Let $f$ and $g$ have continuous partial derivatives, and let $f$ have a local maximum at $\mathbf a$ on the field $g\le c$. Let $g(\mathbf a)=c$ and $\nabla g(\mathbf a)\ne\mathbf 0$. Then
> $$\nabla f(\mathbf a)=\lambda\,\nabla g(\mathbf a)\quad\text{with}\quad\lambda\ge0.$$
> At a local minimum the same holds with $\lambda\le0$. If $g(\mathbf a)<c$, then $\nabla f(\mathbf a)=\mathbf 0$.
>
> **The conditions of Karush, Kuhn and Tucker.** Let $f$ have a local maximum at $\mathbf a$ on the field with $g_1\le c_1,\ \dots,\ g_m\le c_m$, and let the arrows $\nabla g_i(\mathbf a)$ of the touched fences be linearly independent. Then there are numbers $\lambda_1,\dots,\lambda_m$ with
> $$\begin{gathered}\nabla f(\mathbf a)=\lambda_1\nabla g_1(\mathbf a)+\dots+\lambda_m\nabla g_m(\mathbf a),\\ \lambda_i\ge0,\qquad \lambda_i\,(g_i(\mathbf a)-c_i)=0\quad\text{for each }i.\end{gathered}$$
> These conditions are necessary. They do not prove that $\mathbf a$ is a maximum.

How to read the signs: $m$ is the number of fences, and $i$ is the number of one of them. A fence is touched at $\mathbf a$ if $g_i(\mathbf a)=c_i$. The last equation says that of its two factors at least one is $0$. The step inwards is $\mathbf a-t\,\nabla g(\mathbf a)$ with a small $t>0$. By the chain rule $g$ changes along it at first at the rate $-\lVert\nabla g(\mathbf a)\rVert^2<0$, and $f$ at the rate $-\lambda\lVert\nabla g(\mathbf a)\rVert^2$, which would be positive for $\lambda<0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inequality constraint | A field with its fence | Allow more than a path |
| $\lambda\ge0$ | The goat pushes outwards | Strike out false places on the fence |
| $\lambda=0$ | The fence behind the summit | Know which limit does not matter |
| $\lambda\,(g-c)=0$ | Touched, or the price is 0 | Write both cases in one line |
| Several fences | The goat in the corner | Find the best place with many limits |
| Not enough | The place $(1,0)$ of the round field | Not to forget the comparing |

## Think about it

1. The slanted fence stands at $x+y=1.5$. Where is the goat, and what is the price? You may use the numbers of the tale "The Price of One Kilometre".
2. Find the highest and the lowest places of $f=xy$ on the round field $x^2+y^2\le2$. What kind of place is $(0,0)$?
3. A farmer has two fences that are both touched by his goat, with the prices $5$ and $80$. He can move only one of them by a metre. Which one, and what does he not know for certain?

::: {.answers}
**Answers.** 1. At $(0.75,0.75)$, at $1565.625$ metres, and the price is $131.25$. 2. Inside, the arrow $(y,x)$ is $0$ only at $(0,0)$, with $f=0$. This is a pass, since $f$ is positive for $x=y$ and negative for $x=-y$. On the fence $y=2\lambda x$ and $x=2\lambda y$ give $\lambda=\pm\frac12$. The highest places are $(1,1)$ and $(-1,-1)$ with $\lambda=\frac12$ and $f=1$, the lowest are $(1,-1)$ and $(-1,1)$ with $\lambda=-\frac12$ and $f=-1$. Both signs are as they should be. 3. The one with the price $80$, if both prices are counted for a metre of moving. But the price holds only for the beginning of the move. Whether it stays near $80$ for the whole metre, the price alone does not tell.
:::

## History notes

**A thesis of twenty-five pages.** The conditions became known through a paper by Harold Kuhn and Albert Tucker of 1951. But they stood already in the master's thesis of William Karush at the University of Chicago, dated December 1939, which was not published. Kuhn learned of it from a book on mathematical economics by Takayama, and in February 1975 he wrote to Karush and asked why he had not published it. Karush answered a few days later that the thought of publication had never occurred to him at the time. He supposed that nobody then foresaw the future interest in these problems. The thesis itself says what is new in it: earlier work asked for points that satisfy equations, and this work takes up points that satisfy inequalities.

*Source: R. W. Cottle, "William Karush and the KKT Theorem", Documenta Mathematica, Extra Volume ISMP (2012), pages 255 to 269.*
