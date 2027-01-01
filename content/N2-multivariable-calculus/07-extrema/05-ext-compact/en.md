---
title: Do Not Forget the Fence
form: 2
quote: "I have looked at the gate from both sides. It is the same gate, but only one of the sides has clover."
by: "A goat, to the post"
---

A goat asks nobody. It goes up until it is as high as it can get, and there it stays and looks down on people.

This one lived on a round pasture beside the Round Hut, with a fence around it. The keeper had two wishes. He wanted to put the water trough at the lowest place of the pasture, because that is where the water goes anyway. And he wanted to know the highest place, because there he would find the goat in the evening, without running around the whole fence with a lantern. Alice and Oliver thought that it would be done before breakfast.

::: {.verse}
**The Goat**

| The board lies level in the dip.
|     I went the other way,
| Until the fence was at my lip
|     And told me I must stay.
|
| Beyond the rail the hill still climbs,
|     With better grass than mine.
| I've tried the fence a hundred times:
|     The top is on the line.
:::

## One level board

They measured from the middle of the pasture, $x$ to the east and $y$ to the north, both in units of $100$ metres. The fence is the circle with the radius $1$. For the height, one unit is $10$ metres, and the middle has the height $0$. The ground follows the formula

$$f(x,y)=x^2+2y^2-x.$$

| Place | the middle | fence, east | fence, north | fence, west | fence, south |
|---|---:|---:|---:|---:|---:|
| $(x,y)$ | $(0,0)$ | $(1,0)$ | $(0,1)$ | $(-1,0)$ | $(0,-1)$ |
| Height | 0 | 0 | 2 | 2 | 2 |

The slope to the east is $2x-1$, and the slope to the north is $4y$. A board lies level only where both are $0$, and that is at $x=\frac12$, $y=0$. The height there is $\frac14-\frac12=-\frac14$, so this place lies two and a half metres lower than the middle.

Is it the lowest of all? One can write the height in another way:

$$f(x,y)=\bigl(x-\tfrac12\bigr)^2+2y^2-\tfrac14.$$

The two squares are never negative, so nowhere can the height be less than $-\frac14$. The trough had found its place.

![Figure 1. The round pasture as a map and in space. Blue is low and orange is high. The only level board lies at the blue point.](figs/01-en.svg)

And the highest place? At a highest place the board must lie level. That was the rule of the first tale. There was only one level board, and it was taken by the trough. Oliver drew the conclusion, wrote "no highest place" on a slip of paper, and pinned it to the fence for the keeper.

The goat ate the slip. Then it stood at the highest place.

## The fence has its own list

The goat had read the rule more carefully than Oliver. The rule of the first tale has a condition: around the place there must be ground on all sides. Only then does one see, from walking a little back and a little forward, that no slope can be left. At the fence one can walk back, but not forward. There the ground may be as steep as it likes, and still be highest.

So a highest or a lowest place can hide in three ways. It lies inside the fence, and the board is level. Or it lies inside, and the ground has no board there, as on the tip of a tent. Or it lies on the fence. There is no fourth way, because a place inside with a tilted board has a higher place on one side and a lower one on the other.

The first list has one entry, the place of the trough. The second list is empty here, because the ground is smooth everywhere. The third list is the fence itself, and it has endlessly many places. But on the fence one letter is enough. There $x^2+y^2=1$, so if $c$ tells how far east one is, then $y^2=1-c^2$, and the height is

$$c^2+2(1-c^2)-c=2-c^2-c.$$

| How far east, $c$ | $-1$ | $-\frac12$ | $0$ | $\frac12$ | $1$ |
|---|---:|---:|---:|---:|---:|
| Height on the fence | 2 | 2.25 | 2 | 1.25 | 0 |

The slope of $2-c^2-c$ is $-2c-1$, and it is $0$ at $c=-\frac12$, where the height is $\frac94=2.25$. The letter $c$ also has two ends, $-1$ and $1$, and the ends must be looked at too, for the same reason as the fence. They give $2$ and $0$.

![Figure 2. Once around the fence, beginning in the east. The ground rises twice to the same height.](figs/02-en.svg)

To $c=-\frac12$ belong two places, because $y^2=\frac34$ holds for $y=\frac{\sqrt3}2$ and for $y=-\frac{\sqrt3}2$, which is about $0.87$ to the north or to the south. Now one only has to compare.

| Candidate | From which list | Height |
|---|---|---:|
| $(\frac12,0)$ | level board | $-\frac14$ |
| $(1,0)$ | fence, an end of $c$ | $0$ |
| $(-1,0)$ | fence, an end of $c$ | $2$ |
| $(-\frac12,\frac{\sqrt3}2)$ and $(-\frac12,-\frac{\sqrt3}2)$ | fence | $\frac94$ |

The lowest place is the trough, and the highest places are two places on the fence, each $22.5$ metres above the middle. The goat had taken the northern one.

Professor Abel wanted to test the bends at the goat as well. They are $2$ and $4$, as everywhere on this pasture, and he was about to announce that the goat was standing in a hollow. But the bends are only asked at a level board. In the comparison nobody needs them.

## With its chin over the fence

How does the board lie under the goat? The slope to the east is $2\cdot(-\frac12)-1=-2$, and the slope to the north is $4\cdot\frac{\sqrt3}2=2\sqrt3$, about $3.46$. So the arrow of steepest way up is $(-2,2\sqrt3)$. That is four times the way from the middle to the goat, $(-\frac12,\frac{\sqrt3}2)$, and therefore it points straight outward, at a right angle to the fence.

This is no accident. If the arrow leaned a little to one side, one could follow the fence to that side and come higher. So at a highest place the arrow makes a right angle with the fence. It cannot point straight inward either, because there is pasture inside, and a step inward would lead higher. Only outward is left, and the goat looked the same way: it had laid its chin over the top rail. In Chapter 9 this picture will become a method of its own.

![Figure 3. On the left the contour line of the height 2.25 touches the fence, and the arrow points outward. On the right the same walk from the middle to the goat, seen from the side.](figs/03-en.svg)

## Must there be a highest place?

The comparison has a gap. If there were no highest place, the table would still have a largest number, but this number would mean nothing. So we first need a reason why a highest place exists.

Draw a square around the pasture and cut it into four quarters. We call a quarter good if it keeps up with the whole pasture: for each place of the pasture it has one that is no lower. In Figure 4 the two western quarters are good, because they come up to $2.25$, and the two eastern ones come up only to $2$.

![Figure 4. In each quarter stands the largest height that it reaches. A good quarter is cut into four, one of its parts is good again, and so on.](figs/04-en.svg)

One quarter at least is always good, even if nobody knows a highest place yet. Suppose that none is. Then some place $A$ of the pasture is higher than all ground in the northwest quarter. For the other three quarters there are such places $B$, $C$ and $D$. Take the highest of the four places. It lies in some quarter. But the place that we found for this quarter is higher than all ground in it, and so it is higher than the highest of the four. That cannot be.

Now cut a good quarter in the same way. One of its parts keeps up with this quarter, and so with the whole pasture. Cut this part again, and go on without end. The squares shrink down to one single place $P$. It belongs to the pasture, because there is ground of the pasture as near to it as one likes, and the edge counts as pasture.

Could a place $Q$ be higher than $P$? The heights do not jump, so all ground very close to $P$ would still be lower than $Q$. But one of our small squares lies very close to $P$, and it has a place that is no lower than $Q$. Both cannot be true. So $P$ is a highest place.

The argument has used three things. The pasture does not run on without end, so that it fits into a square: it is **bounded**. Its edge belongs to it: it is **closed**. And the height does not jump: it is **continuous**. A set of places that is closed and bounded is called **compact**. So on a compact set a continuous height has a highest place, and in the same way a lowest. The circle of the second tale was also compact, and therefore there was a direction in which the carved bowl rises least.

Take one of the three things away, and it can go wrong. Walk from the middle through the place of the goat, and $s$ times as far. Then $x=-\frac s2$ and $y^2=\frac34s^2$, and the height is $\frac74s^2+\frac s2$.

| $s$ | 0.9 | 0.99 | 0.999 | 1 |
|---|---:|---:|---:|---:|
| Height, rounded | 1.87 | 2.21 | 2.246 | 2.25 |

Without the fence it goes on beyond $1$, higher and higher. If the fence stands but its line does not count as pasture, then for every place there is a higher one, still nearer to $2.25$. And if somebody digs a ditch exactly along the fence, the goat comes near to $2.25$ and then falls into the ditch.

![Figure 5. Three grounds without a highest place. The open circle does not belong to the ground.](figs/05-en.svg)

## When nobody has built a fence

The three conditions are enough, but they are not always needed. Take the fence away, and the lowest place is still at the trough. One can see it without the trick of the two squares.

Draw the circle with the radius $1$ around $(\frac12,0)$. Outside it, $(x-\frac12)^2+y^2$ is more than $1$, and so the height is more than $1-\frac14=\frac34$. On the disc inside, edge included, there is a lowest place, because the disc is compact. It is at most $0$, since the middle of the pasture, with its height $0$, lies in the disc. Outside everything is higher than $\frac34$. So the lowest place of the disc is the lowest place of the whole endless land, and there is no fence on which it could lie. It must be at a level board, and there is only one.

![Figure 6. A circle that one draws oneself can do the work of a fence. In the coloured land outside, nothing is lower than 0.75.](figs/06-en.svg)

What helped was that the ground is high everywhere out there. A function is called **coercive** if for each height $M$ there is a circle outside which every place is higher than $M$. A continuous coercive function always has a lowest place. One takes the height of any real place for $M$ and draws the circle for this $M$. Then the lowest place must lie inside, as above, where the middle gave the height $0$. The map of the hut is not coercive, because far to the east it falls without end.

## The road so far

![Figure 7. Three lists and one comparison.](figs/07-en.svg)

From then on the keeper went straight to the goat in the evening, and the goat seemed a little offended. As an apology he promised it a roof. It was to lie on nine poles behind the hut, where the snow stays until June, and each pole had a height of its own. A flat board that touches all nine did not exist. Among all boards there must still be a best one. Must there? And what does a board have to do in order to come near to nine poles at once?

## The mathematical secret

> **Existence:** a continuous function on a compact set $K$ that is not empty takes a largest and a smallest value on $K$. In $\mathbb R^n$ compact means closed and bounded.
>
> **Where they lie:** at a place inside $K$ where $\nabla f=\mathbf 0$, at a place inside $K$ where $f$ is not differentiable, or on the boundary of $K$.
>
> **Method:** write the three lists, compare the values. The largest is the maximum on $K$, the smallest the minimum. Bends are not needed.
>
> **Coercive:** for each $M$ there is an $R$ such that $f(\mathbf x)>M$ whenever $\|\mathbf x\|>R$. A continuous coercive function on $\mathbb R^n$ has a smallest value, and where $f$ is differentiable this happens at a critical point.

$\nabla f$ is the arrow made of all slopes, and $\mathbf 0$ is the arrow with only zeros. $\|\mathbf x\|$ is the distance of the point $\mathbf x$ from the origin. The **boundary** of $K$ is its edge: in every ball around such a place there are points of $K$ and points that do not belong to $K$. A closed set contains its boundary.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Three lists | Trough, tip of a tent, fence | Forget no candidate |
| The fence | One letter goes around | Turn two unknowns into one |
| Compact | Edge included, and it fits into a square | Know that a highest place exists |
| Arrow at the highest place | The goat's chin over the rail | See that it need not be a level place |
| Coercive | The land rises all around | Find a lowest place without a fence |

## Think about it

1. Look for the largest and the smallest value of $x+y$ on the closed disc with the radius $1$.
2. Is $x^2-y^2$ coercive? It grows without end to the east.
3. A pasture is the rectangle $0\le x\le2$, $0\le y\le1$ with the height $x^2-2x+y^2$. Where is it highest, and where lowest?

::: {.answers}
**Answers.** 1. The slopes are $1$ and $1$, so there is no level board. At a highest place of the fence the arrow $(1,1)$ must point straight outward. At a lowest place it points straight inward, for the same reason turned around. That happens at $(\frac{\sqrt2}2,\frac{\sqrt2}2)$ with the value $\sqrt2$ and at the opposite place with $-\sqrt2$. 2. No. To the north the value is $-y^2$ and falls without end. Coercive asks for all directions. 3. The height is $(x-1)^2+y^2-1$. It is smallest at $(1,0)$ with $-1$, and this place is on two lists: it lies on the fence, and the board is level there too. It is largest at the corners $(0,1)$ and $(2,1)$ with $1$.
:::

## History notes

**A lowest value that nobody had secured.** In his thesis, which was examined in December 1851, Bernhard Riemann used a principle that he knew from the lectures of Dirichlet. It takes for granted that among certain functions there is one for which a certain quantity is smallest. Karl Weierstrass showed later that such a smallest one is not guaranteed. Felix Klein reports that Riemann admitted this, but called the principle a convenient tool that was right at hand, and held that his results were still correct. Here the "places" are functions, and a fence of the usual kind is not enough for them. In 1901 David Hilbert gave the principle a correct form.

*Source: MacTutor, "Georg Friedrich Bernhard Riemann".*
