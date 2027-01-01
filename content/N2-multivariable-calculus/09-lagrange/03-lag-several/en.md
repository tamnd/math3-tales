---
title: Two Fences
form: 2
quote: "The tower was straight when I left it. That is all I have to say."
by: "The builder, to the newspaper of the valley"
---

Nobody could say how the cat had got up there. Euclid walked along the edge of the tower, one paw before the other, and looked down at the people as if they had come too late.

The tower stands behind the last station. It is round, its wall goes straight up, and a careless builder had sawed it off slantwise, so that it was highest on one side. Now a lightning rod was to stand on the highest place of this edge. The mender of paths had brought it, because the edge of a wall is also a path, if one is a cat.

She had the two numbers of the builder's drawing. The lengths are counted in metres from a mark in the middle of the tower, some way above the floor: $x$ to the east, $y$ to the north and $z$ upwards. Every place on the wall obeys

$$x^2+y^2=1$$

and the saw went along a slanted board, on which every place obeys

$$x+y+z=1$$

The edge consists of the places that obey both rules. Where on it is the highest?

![Figure 1. The wall and the slanted board meet in a ring. Its lowest and its highest place lie opposite each other.](figs/01-en.svg)

## One rule at a time

"The wall is one fence and the board is the other," said Oliver. "I shall ask them one after the other." The wall alone goes straight up as far as one likes, so it has no highest place. The board alone rises without end to the southwest. Following it, he left the tower, crossed in his thoughts the yard and the neighbour's plum tree, and got higher with every step. Neither fence had an answer. Only together do they hold the edge.

So Alice walked round it. On the edge the height is $z=1-x-y$, and for some places it is easy to calculate.

| Place on the wall | Where it lies | Height $z$ |
|---|---|---:|
| $x=1,\ y=0$ | in the east | 0 |
| $x=0,\ y=1$ | in the north | 0 |
| $x=-1,\ y=0$ | in the west | 2 |
| $x=-0.6,\ y=-0.8$ | between west and south | **2.4** |
| $x=0,\ y=-1$ | in the south | 2 |

![Figure 2. Walking round the tower: the height of the edge in all directions.](figs/02-en.svg)

From the east the edge first falls a little below the mark, then it climbs. The best place in the table lies somewhere between west and south. But is it the best of all?

## An arrow mixed from two

On the map of the hut, the arrow of the height stood square to the path at the best place, because otherwise a small step along the path would have led up. The same reason holds for a path in the air. The height is $f=z$, and its arrow is $(0,0,1)$, straight up. At the best place it must stand square to the ring.

In space, however, many arrows stand square to a path. At a place on the ring they fill a whole plane, like the spokes of a wheel round its axle. Two of them we know. The arrow of the wall is $(2x,2y,0)$ and points straight outwards. The arrow of the board is $(1,1,1)$. Each of them is square to its own surface, and the ring runs in both surfaces.

![Figure 3. All arrows square to the ring fill one plane. Left: a very small piece of the ring, which looks straight, and the arrows round it. Right: the thin brown arrow is the whole arrow of the wall, and the thick part is 0.707 of it. Together with the arrow of the board it gives the upright arrow.](figs/03-en.svg)

If these two do not lie on one line, every arrow of the plane can be mixed from them: so much of the one and so much of the other. Linear algebra calls such a mixture a **linear combination**. At the best place this holds for the arrow of the height too. There are two numbers $\lambda$ and $\mu$ (the second is a Greek letter with the name mu) with

$$(0,0,1)=\lambda\,(2x,2y,0)+\mu\,(1,1,1)$$

At the end of the last tale we asked which of the two rules gets the number. Each rule gets a number of its own, so there are two **multipliers**.

In the west, at $(-1,0,2)$, such a mixture does not exist. The arrows there are $(-2,0,0)$ and $(1,1,1)$. For the $1$ at the end we need $\mu=1$, but then a $1$ stands also in the middle. The arrow of the wall has a $0$ in the middle, so no multiple of it can take this $1$ away. So the edge is not level there. A small step to the south leads up.

## The highest place

Now let us read the three numbers one by one. The last one says $1=\mu$. The first two say $0=2\lambda x+1$ and $0=2\lambda y+1$. So $x$ and $y$ are equal, both are $-\frac1{2\lambda}$, and the wall demands $2x^2=1$.

| Place | Height | $\lambda$ for the wall | $\mu$ for the board |
|---|---:|---:|---:|
| $x=y=-\frac1{\sqrt2}$, southwest | $1+\sqrt2\approx2.414$ | $\frac1{\sqrt2}\approx0.707$ | 1 |
| $x=y=\frac1{\sqrt2}$, northeast | $1-\sqrt2\approx-0.414$ | $-\frac1{\sqrt2}$ | 1 |

A highest and a lowest place must exist: the ring lies in a bounded piece of space and contains all its border places. We have found only two candidates. So $1+\sqrt2$ is the greatest height and $1-\sqrt2$ the lowest, a little below the mark.

When the mender came to the southwest with the lightning rod, the place was taken. Euclid lay on it and slept.

The numbers are prices again. If the wall gets the rule $x^2+y^2=1.01$, the tower is a little wider, and the same calculation gives the height $1+\sqrt{2.02}$. That is about $0.0071$ more, or $0.707$ times $0.01$. If the saw is set at $x+y+z=1.01$, the whole edge rises by exactly $0.01$, and the price is $1$. Each multiplier tells what it brings to loosen **its** rule while the other one stays as it is. The reason is the one from the bench. A small step from the old highest place to the new edge raises $x^2+y^2$ by $0.01$ and $x+y+z$ by nothing. The arrow of the height is mixed from the two arrows, so the step lifts by about $\lambda\cdot0.01+\mu\cdot0$.

## Seen from above

Professor Abel looked from the road at the tower, at the board and at the two Greek letters, and asked whether one could not do it with less. One can, here. Seen from straight above, the edge is the circle $x^2+y^2=1$, and the height over each of its places is $1-x-y$. The board has been used up to get rid of $z$. What remains is a map with one path, as on the mountain.

![Figure 4. The same edge from above. The contour lines of the board are straight, and two of them only touch the circle.](figs/04-en.svg)

If a rule can be solved for one of its letters, one may put it in and has one rule less. That is the shorter way, but it has two drawbacks. Many rules cannot be solved, and the price of the rule that one has used up no longer appears.

## When two fences are too few

The mixing had a condition: the two arrows must not lie on one line. An old board stood upright, close against the wall of the tower, in the east. Its rule was $x=1$. The wall and this board have one upright line in common, the places $(1,0,z)$. Let us ask for the place on it that lies farthest north.

![Figure 5. An upright board that touches the wall in one line. Both arrows point to the east, and no mixture of them points to the north.](figs/05-en.svg)

It is a strange question, for none lies farther north than the others. On the whole line $f=y$ has the value $0$, so each place is a best place. But look at the arrows. The wall has $(2,0,0)$, the board has $(1,0,0)$, and $f$ has $(0,1,0)$. Nothing that is mixed from two arrows to the east points to the north. There are no multipliers, though there are best places. Two arrows on one line fill only this line, and not the plane that is square to the path.

With three or more rules it goes on in the same way. Each rule brings an arrow and a number, and none of the arrows may be a mixture of the others. In mechanics the numbers belong to forces. Let a smooth, heavy bead rest where a wall and a board hold it. Both push it, each of them square to its surface. If $f$ is the weight of the bead times its height, then each push is as strong as the multiplier times the length of the arrow.

## The road so far

![Figure 6. From the sawed-off tower to one number for each rule.](figs/06-en.svg)

The lightning rod was screwed on a hand's breadth beside the highest place. The mender did not want to wake anybody.

::: {.verse}
**The Edge of the Tower**

| The wall says: "Higher, if you dare!"
| And never says how far.
| The board says: "Walk upon the air
| To where the plum trees are!"
|
| But where the wall and board agree
| There is an edge, a ring,
| And on its highest place we see
| A small, black, sleeping thing.
:::

On the way home they passed the museum, where a great egg of stone has stood in the garden for many years. It is hollow, and the director had long wanted to put a box of tools into it. She wanted the largest one. How large can a box in an egg be?

## The mathematical secret

> **Several rules.** Let $f$ and $g_1,\dots,g_k$ have continuous partial derivatives in $\mathbb R^n$, with $k<n$. Let $f$ have a local maximum or minimum at $\mathbf a$ on the set of all places with $g_1=c_1,\ \dots,\ g_k=c_k$. Let the arrows $\nabla g_1(\mathbf a),\dots,\nabla g_k(\mathbf a)$ be linearly independent. Then there are numbers $\lambda_1,\dots,\lambda_k$, and only one choice of them, with
> $$\nabla f(\mathbf a)=\lambda_1\nabla g_1(\mathbf a)+\dots+\lambda_k\nabla g_k(\mathbf a).$$

How to read the signs: $\mathbb R^n$ is the space with $n$ coordinates, at our tower $n=3$. There are $k$ rules, at the tower $k=2$, and $\lambda_1$ and $\lambda_2$ were called $\lambda$ and $\mu$. Linearly independent means that none of the arrows can be mixed from the others. For two arrows that is: they do not lie on one line, and none of them is $0$. That near $\mathbf a$ the rules really leave a smooth path, or a smooth surface, is once more the implicit function theorem of Chapter 8, and we use it without a new proof.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two rules | Wall and board leave a ring | Describe a path in space |
| Arrows square to the path | The spokes round an axle | See which arrows are possible |
| Mixed arrow | So much wall, so much board | Write the best place as an equation |
| Two multipliers | 0.707 for the wall, 1 for the board | Know the price of each rule |
| Putting a rule in | The tower from above | Get rid of one rule, if it can be solved |
| Independent arrows | The old board close against the wall | Know when the rule may be used |

## Think about it

1. Walk from the north place $(0,1,0)$ a little way along the edge to the west. Does the edge go up or down? Look at $z=1-x-y$.
2. Show with the arrows that the east place $(1,0,0)$ cannot be the lowest.
3. On the sphere $x^2+y^2+z^2=1$ and the plane $y+z=1$, which place lies farthest east? Look for the greatest $x$, with two multipliers or by putting one rule in.

::: {.answers}
**Answers.** 1. To the west $x$ becomes negative, and $y$ hardly changes at first, because the circle runs exactly east and west there. So $z$ grows, and the edge goes up. 2. The arrows there are $(2,0,0)$ and $(1,1,1)$. For $(0,0,1)$ one needs $\mu=1$, and then the middle number is $1$ and not $0$. There is no mixture, so the place is neither highest nor lowest. 3. With $z=1-y$ the sphere gives $x^2=1-y^2-(1-y)^2=\frac12-2\left(y-\frac12\right)^2$. The greatest value is $\frac12$, at $y=z=\frac12$. So $x=\frac1{\sqrt2}$. With arrows: $(1,0,0)=\lambda(2x,2y,2z)+\mu(0,1,1)$ gives $y=z$ at once.
:::

## History notes

**An extremely simple rule.** In his book of 1788 Lagrange asks when bodies that are tied together by many conditions stay at rest. He answers with a rule that he calls extremely simple. To the sum that belongs to the forces one adds one term for each condition, multiplied by a coefficient that is not yet known. Then one treats the whole like an ordinary problem of greatest and least values, and at the end one removes the unknown coefficients from the equations. A little later he gives them a meaning: the added terms can be seen as forces that act square to the surfaces of the conditions. For him a wall and a board would have been two things that push.

*Source: J.-L. Lagrange, "Méchanique analitique", Paris 1788, first part, pages 45 to 48, scan at archive.org.*
