---
title: Where the Board Lies Level
form: 2
quote: "Lost between the hut and the summit: one marble. It always knew the way, and the way was always down."
by: "Notice in the hallway of the hut"
---

The sign came up on a Tuesday, tied to a cheese. It was made of oak, it said SUMMIT in letters as long as a hand, and it was meant for the highest place of the mountain. The mule had carried it as far as the Round Hut and not a step farther, because nobody had paid for more.

The keeper of the hut read it twice. He was a careful man, who counted the spoons each evening and could tell of each bent one who had bent it. But about the summit he knew only that it was outside. When guests asked him for the way, he had always opened the door and wished them luck.

So Alice and Oliver offered to put up the sign. They were given a hammer, two nails and the map from the hallway. The keeper opened the door for them and wished them luck, and outside stood the fog, as white as a plate and just as full of advice.

## Twenty-five numbers

The map names each place by two numbers: $x$ kilometres to the east of the hut and $y$ kilometres to the north. West and south have a minus sign, and the paper ends at $2$ and $-2$. In a corner stands the formula for the height in metres:

$$h(x,y)=1200+100\bigl(p(x)+p(y)\bigr),\qquad p(t)=3t-t^3.$$

One only needs a few values of $p$.

| $t$ | −2 | −1 | 0 | 1 | 2 |
|---|---:|---:|---:|---:|---:|
| $p(t)$ | 2 | −2 | 0 | 2 | −2 |

The hut is at $(0,0)$ and has $1200$ metres. At $(1,1)$ the height is $1200+100(2+2)=1600$. In this way Alice filled in all places with whole numbers.

![Figure 1. The heights at 25 places, in metres. The hut is in the middle. Look for the largest number.](figs/01-en.svg)

The largest number, $1600$, stands there four times, and three of these places are on the edge of the paper. Worse, the mountain does not consist of 25 places. Between two numbers there may be a top that the table has missed, and nobody can write down the height of every place. What was needed was a rule that says where it is worth looking.

Alice sat down on the doorstep to find one. Oliver already had one. He took the sign, a breadboard and a glass marble. "On a summit the ground goes up no more," he said. "So the board lies level there, and a marble on it does not roll. I shall walk until mine lies still." And the fog closed behind him like a curtain.

## Why the board must be level

His rule is good. It is called **Fermat's rule**, after Pierre de Fermat, a judge in Toulouse, who hunted for largest and smallest values in the 1630s. And it is easy to see why it is true. A board laid on the ground at one point is the picture of Chapter 4: it touches there and has the slope of the ground in each direction, so for small steps it is as good as the ground. Now let the point be a summit, which means that no place nearby is higher.

![Figure 2. Three boards, seen from the south, with east to the right. In which of the three pictures can the blue point be a top?](figs/02-en.svg)

If the board rises to the east, then a small step to the east leads to a higher place, and the point was no summit. If it sinks to the east, then it rises to the west, and the small step to the west leads higher. Only one slope is left for the direction east, and it is $0$. The same holds to the north. And a board that is level to the east and to the north is level in every direction: whoever goes $a$ to the east and $b$ to the north on it rises by $a\cdot0+b\cdot0=0$.

At the lowest place of a hollow the same is true, with "higher" and "lower" exchanged. There too the board can only be level.

## Two slopes, two equations

So Alice looked for the places where both slopes are $0$. First she tried one step at the hut. At $x=0.1$, which is $100$ metres to the east, $p(0.1)=0.3-0.001=0.299$, and the height is $1229.9$ metres. That is $29.9$ metres on a tenth of a kilometre, so the slope must be about $300$ metres for each kilometre.

Exactly, it goes like this. The slope of $3t$ is $3$ and the slope of $t^3$ is $3t^2$, so $p$ has the slope $3-3t^2$. Whoever walks to the east changes only $x$, and whoever walks to the north changes only $y$. This gives the two partial derivatives, the slope to the east and the slope to the north, at the point $(x,y)$:

$$\frac{\partial h}{\partial x}=300(1-x^2),\qquad\frac{\partial h}{\partial y}=300(1-y^2).$$

At the hut both are $300$, and so the hut stands on a slope, and not on a summit. The first is $0$ where $x=1$ or $x=-1$. The second is $0$ where $y=1$ or $y=-1$. Both must happen at the same place, so there are two choices for $x$ and two for $y$, and that makes four places.

![Figure 3. On the orange lines the slope to the east is 0, on the dashed blue lines the slope to the north. Only the four crossings lie on both.](figs/03-en.svg)

One of the two zeros is not enough. At $(1,0)$ the slope to the east is $0$, but to the north the ground still rises by $300$ metres for each kilometre. Oliver's marble would roll off to the south.

A place where all partial derivatives are $0$ is called a **critical point**. The gradient, the arrow made of the two slopes, is $(0,0)$ there: it has no length and shows no direction. If there is a summit away from the edge of this map, it stands on one of the four critical points.

::: {.verse}
**Four Places**

| The board lies level here and there,
|     Four places, and no more.
| The marble rests without a care
|     On any of the four.
:::

## What the marble did not say

Looking around was the next thing to do. Alice calculated the height at each of the four places and then $100$ metres away in four directions. From $(1,1)$ to the east, for example, $p(1.1)=3.3-1.331=1.969$, and the height is $1200+100(1.969+2)=1596.9$.

| Place | Here | East | West | North | South |
|---|---:|---:|---:|---:|---:|
| $(1,1)$ | 1600 | 1596.9 | 1597.1 | 1596.9 | 1597.1 |
| $(-1,-1)$ | 800 | 802.9 | 803.1 | 802.9 | 803.1 |
| $(1,-1)$ | 1200 | 1196.9 | 1197.1 | 1202.9 | 1203.1 |
| $(-1,1)$ | 1200 | 1202.9 | 1203.1 | 1196.9 | 1197.1 |

The first row looks like a top and the second like the bottom of a hollow. In the third row the ground sinks to the east and to the west and rises to the north and to the south. Such a place is a **pass**. Where a road crosses a range of mountains, it looks for one: the ground rises to the left and to the right of the road, and it sinks before and behind.

![Figure 4. The four level places on the map and in space. Orange is high and blue is low. Look how the contour lines run around 1600 and 800, and how they run near 1200.](figs/04-en.svg)

About noon the fog went up, and the two on the doorstep saw Oliver. He had walked until the marble lay still, and there he had put up the sign, with both nails. It had seemed to him that the way to the summit was pleasantly easy. He stood at $(-1,-1)$, at the bottom of the hollow, $800$ metres high, and a cow was reading the word SUMMIT with great interest.

::: {.verse}
**The Marble's Report**

| The marble rolled. "Then climb," it said,
|     "The other way from me."
| The marble lay as if in bed:
|     "I've nothing more to see.
|
| It may be top, it may be pit,
|     It may be in between.
| I only tell you how I sit
|     And not what I have seen."
:::

So Fermat's rule can be read in one direction only. At a top the board is level, but a level board does not make a top.

Now the words of the school can be said. A function has a **local maximum** at a point if no place in some small region around it has a larger value, and a **local minimum** if none there has a smaller one. If all others nearby are truly smaller, or truly larger, one adds the word *strict*. "Local" says that only the neighbours count: a molehill is a local maximum too. Both together are called **local extrema**. A pass is neither.

But are four neighbours enough for the sign? It was Professor Abel who asked this, from behind the door, where he was looking after the cheese. In general they are not, because a higher place could lie in a direction that nobody has tried. For this map, however, one can prove that $(1,1)$ is a summit. The slope of $p$, which is $3-3t^2$, is positive between $-1$ and $1$ and negative outside. So on the way from $-2$ to $2$ the value $p$ falls from $2$ to $-2$, climbs to $2$ at $t=1$, and falls again. It is never more than $2$. So no height on the map is more than $1200+100(2+2)=1600$, and near $(1,1)$ every other place is lower. Oliver pulled out both nails, climbed $800$ metres with the sign on his back, and put it where it belonged.

## A tent and the edge of the paper

On the way back they passed two places about which the rule says nothing at all.

The first was a tent with a round floor and a pole of $3$ metres. Its height is $3$ metres minus the distance from the pole. From the tip it goes down to the east, by one metre for each metre, and to the west just as steeply. No board can sink on both sides at once, so at the tip there is no board, no slope and no equation. Yet the tip is the highest point of the tent.

![Figure 5. Left: at the tip every board wobbles. Right: a walk along the line x = 1 from the lower edge of the map. At the edge the height is 1600, and the board is steep.](figs/05-en.svg)

The second was the place $(1,-2)$ at the lower edge of the map. It is $1200+100(2+2)=1600$ metres high, as high as the summit, and the slope to the north there is $300(1-4)=-900$. The board is as steep as a roof. Our reason needed a step to the north and a step to the south. At the edge the step to the south leaves the paper, and the reason falls down with it.

So whoever looks for the highest place has three things to search: the points with a level board, the points without a board, and the edge. Only for the first there are equations. The edge gets its own tale, the fifth of this chapter.

## The road so far

![Figure 6. How the search for a summit became a short list. The boxes below show what the two equations do not find.](figs/06-en.svg)

On this mountain east and north had settled everything, because the height is a sum of a part that knows only $x$ and a part that knows only $y$. In the evening the keeper served soup in a bowl that he had carved himself. Its rim was higher than its middle to the east, to the west, to the north and to the south. Oliver had checked each of them. Then where did the soup come from that was running into the keeper's slipper?

## The mathematical secret

> **Local extrema:** $f$ has a local maximum at $\mathbf a$ if $f(\mathbf x)\le f(\mathbf a)$ for all $\mathbf x$ in some ball around $\mathbf a$. For a local minimum one writes $\ge$. It is strict if equality holds only at $\mathbf x=\mathbf a$.
>
> **Critical point:** a point $\mathbf a$ with $\nabla f(\mathbf a)=\mathbf 0$, which means that all partial derivatives are $0$ there.
>
> **Fermat's rule:** if $f$ has a local extremum at $\mathbf a$, if $f$ is defined in a whole ball around $\mathbf a$, and if all partial derivatives exist at $\mathbf a$, then $\mathbf a$ is a critical point.
>
> **Not the other way round:** a critical point can be a maximum, a minimum or neither.

The bold letter $\mathbf a$ stands for a point, here with two coordinates, and $\nabla f(\mathbf a)$ is the gradient at this point. A ball around $\mathbf a$ holds all points that are nearer to $\mathbf a$ than some fixed distance; on a map it is a disc. With more unknowns the reason is the same: one changes one coordinate at a time, and each time the slope must be $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fermat's rule | The marble lies still on the summit | Leave out almost every place |
| Critical point | Four crossings of four lines | Turn a search into equations |
| Maximum, minimum, pass | Three rows of the table | Say what a level board can mean |
| Local | The molehill | Compare with the neighbours only |
| No board | The tip of the tent | Remember that equations can miss a top |
| The edge | 1600 metres and a steep board | Search the edge by itself |

## Think about it

1. Find the critical point of $f(x,y)=x^2+xy+y^2-3y$. Its slopes are $2x+y$ and $x+2y-3$. How large is $f$ there?
2. The ground $x^2-y^2$ has one critical point. Is it a top, a hollow or a pass?
3. A flat table has the same height everywhere. Which of its points, away from the edge, are critical? Which are local maxima? Which are strict?

::: {.answers}
**Answers.** 1. From $2x+y=0$ comes $y=-2x$, and then $x-4x-3=0$ gives $x=-1$ and $y=2$. The value is $1-2+4-6=-3$. 2. The slopes are $2x$ and $-2y$, so the point is $(0,0)$. To the east the ground rises and to the north it sinks: a pass. 3. All of them are critical. All are local maxima and also local minima, because no neighbour is higher or lower. None is strict.
:::

## History notes

**A letter about hills and dales.** In October 1870 the physicist James Clerk Maxwell sent a paper on summits, bottoms and passes to a magazine, with a letter to the editors. In the greater part of it, he wrote, he had been anticipated by Arthur Cayley, who had published on contour lines in 1859. But "loose notions on the subject are so prevalent" that he sent it all the same. In the paper he lets an imagined surface of water rise from the deepest bottom of the sea, and watches the land that still stands out of it. Each time a region is cut in two, the place of the cut is a pass. For the lowest points he borrowed a word of Cayley's: Immits.

*Source: J. Clerk Maxwell, "On Hills and Dales", Philosophical Magazine, December 1870, in The Scientific Papers of James Clerk Maxwell, volume 2, pages 233 to 240.*
