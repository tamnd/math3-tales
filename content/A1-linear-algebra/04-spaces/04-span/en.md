---
title: The Bricks That Build a World
form: 2
quote: "You may lay me in the path as often as you like. The path will not notice."
by: "The small polished brick from Oliver's cart"
---

William the builder believed that there are only two sorts of brick, those that take you somewhere new and those that are heavy.

On Tuesday he was laying a path across the meadow. He started at his toolbox, and his bricks were not like other bricks, for each of them was an arrow. The brick $(2,1)$ takes you two steps to the right and one step up. It can be laid as it is, or stretched, or turned round, and so it can be laid $a$ times, where $a$ is any real number. Alice and Oliver found him at it and asked him what they had asked at the end of the last tale. If one arrow comes into a subspace, who has to come in with it?

William pointed along the path with his trowel. With the brick $\mathbf u=(2,1)$ one can lay $a\mathbf u=(2a,a)$, for each number $a$, and one gets a straight line through the toolbox. The third gate demands all of these. And nobody else has to come, because the line passes the gates as it is. For one arrow the answer is a line.

## The well

But the well is at the place $(4,5)$, and it is not on this line, where the first number is always twice the second. So William took a second brick from the heap, $\mathbf v=(1,2)$. One of the first and two of the second, laid end to end, go exactly to the well:

$$1\cdot(2,1)+2\cdot(1,2)=(4,5)$$

Such a sum, some number times the one plus some number times the other, is called a **linear combination** of the two. It uses only the two things that one can do in a world, adding and multiplying by a number. All the linear combinations of $\mathbf u$ and $\mathbf v$ together are called their **span**.

![Figure 1. The first brick alone builds a line. With the second brick William gets to the well.](figs/01-en.svg)

How big is the span of these two? One could try numbers all morning, but it is better to ask for any place $(x,y)$ at once. We want $a$ and $b$ with $a(2,1)+b(1,2)=(x,y)$, and this is a system of two equations, $2a+b=x$ and $a+2b=y$. As in the chapter on systems, we take equations from each other until one unknown is left. Twice the first is $4a+2b=2x$, and minus the second it gives $3a=2x-y$. In the same way twice the second minus the first gives $3b=2y-x$. So the only candidates are

$$a=\frac{2x-y}{3},\qquad b=\frac{2y-x}{3}.$$

We put them back. Three times $2a+b$ is $2(2x-y)+(2y-x)=3x$, and three times $a+2b$ is $(2x-y)+2(2y-x)=3y$. Both equations hold, so each place can be reached.

| Place | How many $(2,1)$ | How many $(1,2)$ |
|---|---:|---:|
| the well $(4,5)$ | $1$ | $2$ |
| $(3,3)$ | $1$ | $1$ |
| $(-1,1)$ | $-1$ | $1$ |
| $(1,0)$ | $\tfrac23$ | $-\tfrac13$ |
| the toolbox $(0,0)$ | $0$ | $0$ |

The span is the whole meadow, as far as it goes and further. To find out if a vector is in a span, one always writes down such a system and looks if it has a solution.

![Figure 2. The two bricks lay a leaning grid over the plane. In it, the well stands one step along the first brick and two along the second.](figs/02-en.svg)

## Oliver's cart

At eleven Oliver came back with a handcart. If two bricks could build a meadow, he had thought, five could build a good deal more. He had brought $(3,3)$, $(4,2)$ and a small polished one, $(0,0)$, that weighed nothing and had been easy to carry.

William looked them over with respect, for Oliver was out of breath. Then he put each of them down next to the old ones.

| Brick | The same way with old bricks | What it adds |
|---|---|---|
| $(3,3)$ | $\mathbf u+\mathbf v$ | nothing |
| $(4,2)$ | $2\mathbf u$ | nothing |
| $(0,0)$ | $0\mathbf u+0\mathbf v$ | nothing |

A brick that lies in the span of the others can be taken out of each path. Wherever somebody has laid four times $(3,3)$, one lays four times $\mathbf u$ and four times $\mathbf v$ in its place, and the path $2\mathbf u+1\mathbf v+4\,(3,3)$ becomes $6\mathbf u+5\mathbf v$. It ends at the same spot. So the span does not change when such a brick is added, and it does not change when it is thrown away.

![Figure 3. The brick (3, 3) goes where one of each of the old bricks goes. It opens no new place.](figs/03-en.svg)

::: {.verse}
**A Present for William**

| Oliver came with a loaded cart
|     And mopped his dripping brow.
| "These three will take you further off
|     Than you can go just now."
|
| "They go," said William, "just as far
|     As mine already do.
| They're handsome bricks, and red and smart,
|     And not one step is new."
:::

One must be fair to $(3,3)$. Had it come first, with $(1,2)$ behind it, then $(2,1)$ would have been the useless one, because $(2,1)=(3,3)-(1,2)$. Being superfluous is not a quality of a brick. It depends on who is there already. And the number of the bricks says little: $(2,1)$ and $(4,2)$ are two bricks, but both lie along the same line, and with these two William would never have seen the well.

## Who must be let in

Now the question of the door can be answered for any number of guests. Let some vectors $\mathbf v_1,\dots,\mathbf v_k$ come into a subspace. Their multiples must come in, by the third gate, and the sums of these multiples by the second. That is the span. Must anybody else come? No, for the span passes the three gates by itself. Take none of each brick, and you have the zero. Two paths added give a path, since $a\mathbf v_1$ and $a'\mathbf v_1$ make $(a+a')\mathbf v_1$, and so on for each brick. And a path that is stretched is a path. So the span is the smallest subspace that has the guests in it. Each other subspace with these guests has the whole span in it.

![Figure 4. No brick, one brick, two bricks. The span grows only when a brick points out of the old span.](figs/04-en.svg)

What about an empty cart? William had thought about this on many mornings. The smallest subspace is the king from page forty, so the span of no bricks at all is $\{\mathbf 0\}$.

::: {.verse}
**The Empty Cart**

| One honest brick will build a road,
|     And two will build a plain.
| The third one lay across the two
|     And took me there again.
|
| With nothing in the cart at all
|     I still know where to stand.
| The place I started from is mine,
|     And all the rest is land.
:::

## Other bricks for the same world

Vectors need not be arrows, and bricks need not be either. The world $\mathcal P_2$ is the span of $1$, $x$ and $x^2$, for the polynomial $3-2x+5x^2$ is nothing but $3$ times the first brick, $-2$ times the second and $5$ times the third. But William once knew a man who built the same world with $1$, $1+x$ and $1+x+x^2$. He began at the top. Only the third brick has an $x^2$, so $5$ of it are needed. They bring $5x$ along, and we want $-2x$, so $-7$ of the second brick are needed. Now there is $5-7=-2$ in the place of the plain number, and we want $3$, so $5$ of the first.

$$3-2x+5x^2=5\,(1+x+x^2)-7\,(1+x)+5\cdot1$$

![Figure 5. The same polynomial from two sets of bricks. In each column the coefficients of 1, x and x² are added.](figs/05-en.svg)

This works for each polynomial of degree at most $2$. Its $x^2$ tells how many of the third brick are needed, then what is missing at $x$ tells how many of the second, and what is missing at the plain number tells how many of the first. No later brick spoils what is done already, because it has no higher power in it. One world can come from different lists, and one chooses the list that is handy. Two bricks such as $1+x$ and $x+x^2$ are not enough. If $1+x^2$ were $a(1+x)+b(x+x^2)$, then $a=1$ because of the plain number and $b=1$ because of the $x^2$, but then there would be $2x$ in the middle, and nobody ordered that.

| World | Bricks that build it |
|---|---|
| the plane $\mathbb R^2$ | $(2,1)$, $(1,2)$ |
| the line in $\mathbb R^2$ with $x=y$ | $(1,1)$ |
| the polynomials $\mathcal P_2$ | $1$, $x$, $x^2$, or $1$, $1+x$, $1+x+x^2$ |
| $\{\mathbf 0\}$ | none |
| all polynomials | no finite list is enough |

The last line cost Oliver an afternoon. He wanted to build *all* polynomials, and he wrote down longer and longer lists. But each list has a highest degree in it, say $8$. Adding and stretching never makes a power that was not there, so $x^9$ is still outside.

## The road so far

![Figure 6. From one brick to the span of a list.](figs/06-en.svg)

This is what bricks are good for. A world with more in it than its zero has infinitely many members, and nobody can write them all down. But if it is the span of three vectors, then the three vectors are all that has to be written down, and each member is three numbers. The letters on many screens are kept like this. Think of a pen that draws one curved piece of a letter, and let $t$ be the time, from $0$ at the start to $1$ at the end. The height of the pen is then a combination of three polynomials in $t$. These are the bricks $(1-t)^2$, $2t(1-t)$ and $t^2$, one more list for the polynomials of degree at most $2$. How many of each brick are used is told by the heights of three points, and how far the pen is to the right is built in the same way. So the computer keeps only three points and draws the curve again each time.

![Figure 7. Three points are enough for a curved piece of a letter. On the right, each curve is one brick, and its height says how much its point counts at the time t. Point 2 never counts for more than one half, so the arc only bends towards it.](figs/07-en.svg)

At the end of the day William had two bricks in his hands and wrote them down as the columns of a small table. It had looked like a table for his invoice. But Alice had seen such tables before. It was a matrix, and a matrix is a machine: lists of numbers go in, and other lists come out. If its columns are bricks, what can the machine build? And is there anything that it loses on the way?

## The mathematical secret

> **Definition.** Let $\mathbf v_1,\dots,\mathbf v_k$ be vectors of a real vector space $V$. A **linear combination** of them is a vector $a_1\mathbf v_1+\dots+a_k\mathbf v_k$ with $a_1,\dots,a_k\in\mathbb R$. The set of all of them is the **span**, $\operatorname{span}(\mathbf v_1,\dots,\mathbf v_k)$. The span of the empty list is $\{\mathbf 0\}$.
>
> **Theorem.** The span is a subspace of $V$ that has $\mathbf v_1,\dots,\mathbf v_k$ in it, and each subspace of $V$ that has them in it has the whole span in it.
>
> **Theorem.** If $\mathbf w$ is in $\operatorname{span}(\mathbf v_1,\dots,\mathbf v_k)$, then $\operatorname{span}(\mathbf v_1,\dots,\mathbf v_k,\mathbf w)=\operatorname{span}(\mathbf v_1,\dots,\mathbf v_k)$.

How to read the signs: the letter $k$ is the number of bricks, and the small numbers under the letters are their names. The braces in $\{\mathbf 0\}$ mean "the set with this member only".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Linear combination | One of the first brick, two of the second, end to end | Say how a vector is made |
| Span | All places that William can pave | Describe an infinite world with a short list |
| Is it in the span? | The well and two equations | Decide it by solving a system |
| A superfluous brick | $(3,3)$ lies along the way $\mathbf u+\mathbf v$ | Make a list shorter without losing a place |
| Smallest subspace | One guest at the door, and all who must come with him | Know that the span is what the guests need, and no more |
| No finite list | $x^9$ outside a list that ends at $x^8$ | See that some worlds are bigger than any cart |

## Think about it

1. Which vectors of $\mathbb R^3$ are in the span of $(1,1,0)$ and $(0,1,1)$? Is $(2,1,-1)$ one of them, and is $(1,0,1)$?
2. Oliver has the bricks $(2,1)$ and $(1,2)$, but today he may use only whole numbers of each, forwards or backwards. Can he still get to $(1,0)$?
3. A list of vectors has the vector $\mathbf 0$ in it. Does the span change if one takes it out?

::: {.answers}
**Answers.** 1. The combinations are $a(1,1,0)+b(0,1,1)=(a,a+b,b)$. So the middle number must be the sum of the two others. $(2,1,-1)$ is in the span, with $a=2$ and $b=-1$. $(1,0,1)$ is not, because $1+1=2$. 2. No. He would need $\tfrac23$ of the first brick, and the formula for $a$ leaves no other choice. The span needs all real numbers. 3. No. In each combination $a\mathbf 0=\mathbf 0$ can be left out. If $\mathbf 0$ was the only vector, the empty list is left, and its span is $\{\mathbf 0\}$ too.
:::

## History notes

**Letters made of arcs.** A letter on a screen is seldom a photograph of a letter. In the TrueType format a letter is described by its outline. The outlines are made of straight lines and curves, and the description of the format says that the curves are Bezier splines of second order, given by points that lie *on* the curve and points that lie *off* it. Second order means that no power higher than $t^2$ occurs. Each arc is thus a combination of three points in which the numbers are the three polynomials of Figure 7. When a letter is wanted in another size, first the points are scaled, and then the curves are drawn from them.

*Source: "TrueType fundamentals", OpenType specification 1.9.1, Microsoft.*
