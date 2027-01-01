---
title: Always a Little Down
form: 2
quote: "My left foot is always right. My right foot is right too, but one step later."
by: "A walker who never lost his way, and never found it either"
---

The keeper of the Round Hut had one rule for fog, and it was so short that he had sewn it into the lining of his cap: always a little down.

He explained it at the door. At the bottom of the long valley behind the hut there is a well, and the well is at the lowest place. If one sees nothing at all, one feels with the stick which way the ground falls, goes a little that way, and feels again. He had never solved an equation in order to fetch water. Then he gave them three buckets and a rope, and Alice, Oliver and Professor Abel went out into a whiteness in which one's own nose was hearsay.

::: {.verse}
**The Rule for the Fog**

| I cannot see the valley floor,
|     I cannot see my toes,
| But with my stick I feel before
|     Which way the hillside goes.
|
| One step, then feel. One step, then feel,
|     And keep the paces small:
| A man who strides with too much zeal
|     Climbs up the other wall.
:::

## What the stick tells

The well is at $(0,0)$. They started at $(4,1)$, that is $400$ metres east and $100$ metres north of it. The height over the well, in units of $10$ metres, is

$$f(x,y)=\tfrac12\bigl(x^2+10y^2\bigr).$$

At the start this is $\frac12(16+10)=13$, so the well lay $130$ metres below them. We know the formula. The three in the fog did not, and this is what the tale is about.

The slopes are $x$ to the east and $10y$ to the north. Here, at $(4,1)$, they are $4$ and $10$. So the arrow of steepest way up is $(4,10)$, and the steepest way down is the opposite, $(-4,-10)$. The stick can find this much: four units of slope one way, ten the other.

It does not find the well. From the start, the well lies in the direction $(-4,-1)$, nearly west. The stick says nearly south. That is because the valley is long and narrow, and the near wall is much steeper than the floor. The steepest way down is the best direction for the next little piece of way, and it promises nothing about the end.

![Figure 1. The long valley. The dashed line leads to the well, the blue arrow is the way that the stick finds.](figs/01-en.svg)

## Three strides

How far should one go before feeling again? One takes a number $t$, the **stride**, multiplies the slopes with it, and goes that far against them:

$$\text{new place}=\text{old place}-t\cdot\text{arrow}.$$

So on steep ground one goes far and on gentle ground only a little, and at a level place one stays. With $t=0.1$ the first step leads from $(4,1)$ to $(4-0.4,\ 1-1)=(3.6,\ 0)$, where the blue arrow in Figure 1 ends. This procedure is called **gradient descent**.

Each of the three chose a stride and was sure of it. Professor Abel wanted to be careful and took $t=0.01$. Alice took $t=0.1$. Oliver was thirsty and took $t=0.21$.

| Height after | 0 steps | 1 | 2 | 3 | 10 |
|---|---:|---:|---:|---:|---:|
| Professor Abel, $t=0.01$ | 13 | 11.89 | 10.97 | 10.19 | 7.15 |
| Alice, $t=0.1$ | 13 | 6.48 | 5.25 | 4.25 | 0.97 |
| Oliver, $t=0.21$ | 13 | 11.04 | 10.44 | 10.80 | 33.71 |

After ten steps the professor could still hear the kettle in the hut. Alice was about ten metres above the well. Oliver had done exactly what he was told, always against the slope, and stood $337$ metres above the well, more than two hundred metres higher than where he had begun. He sat down on his bucket and asked the fog for an explanation.

![Figure 2. The same valley, the same rule, three strides. Of Oliver's way you see only the first six steps.](figs/02-en.svg)

## Two factors

One step takes $x$ to $x-tx=(1-t)x$, and $y$ to $y-10ty=(1-10t)y$. So each step multiplies the two numbers of the place by two fixed factors.

| Stride $t$ | factor of $x$: $1-t$ | factor of $y$: $1-10t$ | What happens |
|---|---:|---:|---|
| 0.01 | 0.99 | 0.9 | both shrink, but slowly |
| 0.1 | 0.9 | 0 | the wall is gone after one step |
| 0.2 | 0.8 | −1 | from wall to wall for ever |
| 0.21 | 0.79 | −1.1 | each jump lands farther out on the wall |

A negative factor means that one jumps over the floor of the valley to the other side. That does no harm as long as one lands lower. With the factor $-1.1$ one lands a tenth farther out each time, and however small the beginning was, this grows without limit. At first Oliver still came down, because his $x$ shrank. But the wall won. Only if $y$ were $0$ from the start would one not notice it. So the walk comes to the well from every start only if both factors lie between $-1$ and $1$. The steep direction is the strict one: $1-10t>-1$ gives $t<\frac15$. The number $10$ in this is the bend across the valley. The sharper the bend, the shorter the stride has to be.

And the gentle direction suffers for it. Which stride is best, if the slower of the two factors counts? If $t$ grows, $1-t$ becomes smaller, which is good for $x$. But above $0.1$ the other factor grows on the negative side. The best is where both are equally large, without the sign:

$$1-t=10t-1,\qquad t=\tfrac2{11},\qquad 1-t=\tfrac9{11}.$$

With it the first step leads to $(\frac{36}{11},-\frac9{11})$. Each step leaves $\frac9{11}$ of the way to the well, and after four steps less than half is left. If the bends are $1$ and $100$ in place of $1$ and $10$, the same sum gives $\frac{99}{101}$, and then it takes $35$ steps to halve the way. So what makes the descent slow is the ratio of the bends, in other words how narrow the valley is compared with its length.

![Figure 3. The height after each step. All strides below 0.2 lead to the well, and 2/11 is the best for this valley.](figs/03-en.svg)

![Figure 4. The best stride in a narrow valley and in a rounder one. In the narrow one the way goes from wall to wall.](figs/04-en.svg)

## If one does not know the bends

In the fog nobody knows the bends. But the stick and a height meter are enough for a modest rule. One begins with a large stride, for example $t=1$, and looks where one would land. The slopes make a promise. With the arrow $(4,10)$ and a small stride $t$, one goes $4t$ against the slope $4$ and $10t$ against the slope $10$. That should bring one down by about

$$4\cdot4t+10\cdot10t=116t.$$

If the ground really falls by at least a tenth of this, one goes. If not, one halves the stride and looks again. The tenth is a free choice, and another part of the whole would do as well.

| Stride $t$ | One would land at | Height there | It must be at most $13-11.6t$ |
|---|---|---:|---:|
| $1$ | $(0,-9)$ | 405 | 1.4 |
| $\frac12$ | $(2,-4)$ | 82 | 7.2 |
| $\frac14$ | $(3,-1.5)$ | 15.75 | 10.1 |
| $\frac18$ | $(3.5,-0.25)$ | 6.44 | 11.55 |

The fourth try is good. This is called **backtracking**. The halving always comes to an end, except at a level place: for small strides the ground keeps its promise almost completely, and so at some time it keeps a tenth of it. That is what "slope" means.

And when is one there? One never stands exactly at the lowest place, except by luck. One stops when the slopes are smaller than one cares about, and for a bucket that is soon.

## Who says that it is the lowest place?

The rule ends where the ground is level. But this whole chapter has shown that level says little. On the map of the hut two walkers can start close together, one at $(0.9,\ 0.2)$ and one at $(1.1,\ 0.2)$. The first ends in the hollow. The second runs down to the east and leaves the map, where the ground falls without end. And whoever starts exactly one kilometre to the east, at $(1,-0.5)$, feels no slope to the east or west, goes straight south and comes to the pass $(1,-1)$. There the board lies level, and the walker stops, with lower ground on both sides of him, and looks for a well.

![Figure 5. Three walks down on the map of the hut. At the circles the board lies level.](figs/05-en.svg)

In the long valley this cannot happen, and the rope shows why. Two people stand anywhere on the ground and pull the rope tight between them. If the rope never passes below the ground, wherever the two stand, the ground is called **convex**.

On a convex ground a level place is always the lowest of all. For suppose that there were a lower place somewhere. Pull the rope from the level place to the lower one. The rope goes down evenly right from the beginning, and the ground must stay at the rope or below it. So the ground falls too, from the first bit on, and at least as steeply. But then it is not level at the beginning. Here the slopes at one single place decide about the whole land, and no bend, no circle and no fence is needed.

![Figure 6. The blue boards lie level. On the left the rope is above the ground. On the right it runs through the hill, and the blue place is not the lowest.](figs/06-en.svg)

Is the long valley convex? For the square $x^2$ one can work it out. Between $a$ and $b$, at the part $s$ of the way, the rope is higher than the ground by

$$(1-s)a^2+sb^2-\bigl((1-s)a+sb\bigr)^2=s(1-s)(a-b)^2,$$

and this is never negative. Add such grounds, or multiply them by a positive number, and the rope stays above. So the valley $\frac12x^2+5y^2$ is convex. So is every sum of squared misses, like the one with the nine poles: from one end of the rope to the other each miss changes evenly from some number $a$ to some number $b$, and then the line above holds for its square. For grounds with continuous second slopes there is also a test with bends: a ground is convex exactly if at every place no direction has a negative bend. We take this on trust here. It comes from the book of one variable, used on each straight walk.

One thing should be said. That a convex ground has only good level places does not mean that it has one. The ground $e^x$ is convex and falls to the west for ever. And how fast one comes down is a question of the strides, and there the narrow valleys stay unpleasant.

## The road so far

![Figure 7. The rule from the lining of the cap, written out.](figs/07-en.svg)

Alice filled her bucket and pulled the rope, and at the other end, after a while, came Oliver. The professor arrived for supper. He had taken the longest time and was the only one who had not fallen down, and he praised his stride so much that the keeper asked him to fetch the water from then on.

So three people with the same rule had come to three very different places, and only because of one number. Which number would you have taken, if nobody had told you the bends of the valley?

## The mathematical secret

> **Gradient descent:** $\mathbf x_{k+1}=\mathbf x_k-t\,\nabla f(\mathbf x_k)$ with a step $t>0$.
>
> **Fixed step in a valley:** let $H$ be a positive definite matrix, and let $f(\mathbf x)=\frac12\mathbf x^{\mathsf T}H\mathbf x$. If $\lambda_{\min}$ and $\lambda_{\max}$ are the smallest and the largest eigenvalue of $H$ (in the long valley the bends $1$ and $10$), the walk goes to $\mathbf 0$ from every start exactly if $0<t<2/\lambda_{\max}$. The best fixed step is $t=2/(\lambda_{\min}+\lambda_{\max})$, and its factor is $(\lambda_{\max}-\lambda_{\min})/(\lambda_{\max}+\lambda_{\min})$.
>
> **Convex function:** $f\bigl((1-s)\mathbf a+s\mathbf b\bigr)\le(1-s)f(\mathbf a)+sf(\mathbf b)$ for all $\mathbf a,\mathbf b$ and all $s$ from $0$ to $1$.
>
> **Level means lowest:** if a convex function is differentiable and $\nabla f(\mathbf a)=\mathbf 0$, then $f(\mathbf a)$ is the smallest value of $f$.

$\mathbf x_k$ is the place after $k$ steps, and $\nabla f$ is the arrow of the slopes there. The eigenvalues of $H$ are the bends along and across the valley. The words of the school are a little unlucky: the "step" in the box is the number $t$, our stride, and the piece of way that one goes is $t$ times the length of the arrow.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Gradient descent | The stick in the fog | Go down without solving equations |
| Stride too long | Oliver on the other wall | Keep $t$ below 2 divided by the largest bend |
| Narrow valley | From wall to wall | Know why it takes long |
| Backtracking | Halve until it goes down enough | Find a stride without knowing the bends |
| Convex | The tight rope above the ground | Know that level means lowest |

## Think about it

1. In the valley $\frac12(x^2+4y^2)$, which strides lead to the lowest place from every start, and which is the best?
2. Is $x^2-y^2$ convex? Where would you hold the two ends of the rope?
3. Why does the walk with $t=0.1$ from $(4,1)$ reach $y=0$ in one step? Is $0.1$ therefore the best stride?

::: {.answers}
**Answers.** 1. The factors are $1-t$ and $1-4t$. Both lie between $-1$ and $1$ for $0<t<\frac12$. The best is $1-t=4t-1$, so $t=\frac25$ with the factor $\frac35$. 2. No. Hold the ends at $(0,1)$ and $(0,-1)$. The rope has the height $-1$ everywhere, but the ground in the middle has the height $0$. 3. Because $1-10\cdot0.1=0$. But $0.1$ is not the best: after that step $x$ is still left, with the factor $0.9$, and $\frac9{11}$ is only about $0.82$.
:::

## History notes

**Six unknowns for a heavenly body.** On 18 October 1847 Augustin-Louis Cauchy presented a note to the Academy in Paris. He wanted to calculate the orbit of a heavenly body, with six unknowns. Usually one reduced several equations to a single one, and he remarked that this often cannot be done at all. So he had another proposal. If $u=0$, $v=0$ and $w=0$ are to hold at once, one looks for the place where $u^2+v^2+w^2$ becomes $0$, and goes there from a starting point, each time by a small multiple $\theta$ against the slopes. That the values reach a smallest one he mentioned only in passing. Claude Lemaréchal, who told the story in 2012, calls this part sloppy, and adds that Cauchy had announced no more than the principles.

*Source: C. Lemaréchal, Cauchy and the Gradient Method, Documenta Mathematica, Extra Volume ISMP, 2012, pages 251 to 254.*
