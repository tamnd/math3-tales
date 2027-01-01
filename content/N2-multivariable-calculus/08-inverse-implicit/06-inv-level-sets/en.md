---
title: The Line That Crosses Itself
form: 2
quote: "We were two for the whole morning. At noon we met a pair of boots, and since then we have been one."
by: "A puddle, behind the hut"
---

In Oliver's school book it said that height lines never cross, and he had underlined it.

So when the fly stopped at the pass and he followed it with his eyes, he saw at once that the big map on the wall was wrong. Two branches of the line of $1200$ metres ran right through each other there. Oliver is a helpful person. He took a rubber, climbed on a chair, and rubbed the crossing out. Now there was a small white hole in the map, with four ends of a line round it.

Sevlumma came in with a bucket, looked at the hole for some time and gave him her pencil. "Good," she said. "Then draw it as it is." How can one join four ends without a crossing? And if the book is right, where did the crossing come from?

## Four ends and a hole

On this map, in kilometres from the hut, the height is $1200+100\,\bigl(p(x)+p(y)\bigr)$ with $p(t)=3t-t^3$. So the line of $1200$ metres is where $p(x)+p(y)=0$. This sum can be written as a product:

$$3x-x^3+3y-y^3=(x+y)\,(3-x^2+xy-y^2).$$

A product is $0$ when one of the factors is. The first factor gives the straight line $y=-x$, the second a flattened ring, an ellipse. Both belong to the same height, and they meet where $y=-x$ and $3-3x^2=0$, at the places $(1,-1)$ and $(-1,1)$. These are the two passes.

![Figure 1. The whole line of 1200 metres: a straight line through the hut and a ring. They meet at the two passes, and nowhere else.](figs/01-en.svg)

Now look at the hole round the pass $(1,-1)$. There are only two ways to join the four ends without a crossing, the left and the right picture of Figure 2. In the first there is one arc at the left and one at the right, in the second one above and one below. Oliver drew the first, lightly. Alice looked up what heights such lines have. North and south of the pass the ground climbs, and east and west of it the ground falls. Oliver's two arcs run over ground that is too low. They belong to $1190$ metres, and the other two to $1210$.

![Figure 2. The ground round the pass (1, −1), three times. At 1190 metres the line has a left and a right piece, at 1210 a lower and an upper one. At 1200 the four ends all come to the pass.](figs/02-en.svg)

Exactly between the two kinds stands the crossing. Oliver drew it in again, and the book kept its sentence, with a small addition. Two lines of *different* heights never cross, because a place has only one height. But a line may meet itself.

"Then it can happen anywhere," said Oliver, "and I have to look at every centimetre of the map." Does he?

## What the arrow knows

At each place the two slopes form the arrow of Chapter 4, the gradient. It points to where the ground climbs most steeply. In the tale about the telegraph we saw: if one of the two slopes is not $0$, then near this place the height line is a list. For each east there is one north, or for each north one east.

A list does not cross itself. Say that near the place each east has exactly one north. Where would a second branch go? If it leads away to the side, an upright line there meets both branches. If it goes straight up and down, the upright line through the place itself meets it again and again. Both times one east would have more than one north. If the list is of the other kind, turn the map and say the same. So where the arrow is not $0$, one single smooth line goes through the place, and Oliver need not look. He only needs to go to the places where the arrow is $0$. Here the slopes are $300(1-x^2)$ and $300(1-y^2)$, and both are $0$ only for $x=\pm1$ and $y=\pm1$. That makes four places on the whole map: the two passes, the summit and the hollow at $(-1,-1)$.

| Place | Height | Arrow | The line near it |
|---|---|---|---|
| hut $(0,0)$ | $1200$ | $(300,\ 300)$ | one smooth line |
| $(\sqrt3,\ 0)$ | $1200$ | $(-600,\ 300)$ | one smooth line |
| pass $(1,-1)$ | $1200$ | $(0,0)$ | a crossing |
| summit $(1,1)$ | $1600$ | $(0,0)$ | a single point |

A place where the arrow is not $0$ is called a **regular point**. The others are the critical points, the flat places of Chapter 7.

But arrow $0$ does not mean "crossing". At the summit the line of $1600$ metres is only a dot, since everything near it is lower. And if one takes the rule $(x-y)^2=0$, the arrow is $0$ everywhere on it, and still there is nothing to see but one straight line. Where the arrow is $0$, one has to go there and look.

![Figure 3. Three places with their arrows. At the left the arrow stands at a right angle to the one line. At the pass and at the summit there is no arrow, and each of the two looks different.](figs/03-en.svg)

## Two puddles and a pair of boots

Sevlumma had come with the bucket because it rained through the roof. Behind the hut the rain stood in two puddles, and between them stood Oliver's boots. Sevlumma knows this yard, for she once measured it for practice. $x$ steps to the east and $y$ steps to the north of the boots, the height of the ground is

$$F(x,y)=(x^2+y^2)^2-2\,(x^2-y^2),$$

measured in hands. At the boots the height is $0$, and the deepest places are $(1,0)$ and $(-1,0)$, one hand lower. The edge of the water is a height line of the yard, and when the water rises one sees them all, one after the other.

![Figure 4. The water in the yard at four heights. At −1 the yard is dry, and only two points would be wet first. At −0.6 there are two puddles, at 0 they touch at the place of the boots, at 0.6 there is one. The black dot is this place, and the boots are drawn beside it.](figs/04-en.svg)

The arrow of the yard is

$$\bigl(\,4x\,(x^2+y^2-1),\ \ 4y\,(x^2+y^2+1)\,\bigr).$$

The second number is $0$ only for $y=0$, because the bracket is at least $1$. Then the first is $4x(x^2-1)$, and it is $0$ for $x=0$, $x=1$ and $x=-1$. So the arrow fails only at the boots and at the two deepest places, and only the heights $0$ and $-1$ have such a place.

| Height of the water | Places with arrow $0$ on the edge | The edge |
|---|---|---|
| $-1$ | $(1,0)$ and $(-1,0)$ | two points |
| $-0.6$ | none | two smooth rings |
| $0$ | $(0,0)$ | a figure eight |
| $0.6$ | none | one smooth ring |

When the water stood at the height $0$, Alice looked from the window at the far end of the puddle. There the edge was as round and clean as could be. But that is only one piece of it. The edge is smooth all the way round only if none of its places has the arrow $0$. Then the height is called a **regular value**. In the yard all heights are regular values, except $0$ and $-1$.

This saves much work, and not only with puddles. Whoever builds a dam wants to know at which height of the water two valleys become one lake. He need not draw the shore for every centimetre. He looks for the flat places between the valleys. The lowest one over which the water gets from one valley to the other gives the height. Between two such heights nothing tears or joins. This is a theorem, and here we take it on trust.

## A board on an egg

In three numbers one condition leaves a surface. Take the egg which Alice was to peel for supper. Measured from its middle, its shell has the rule

$$x^2+2y^2+3z^2=6,$$

and the place $(1,1,1)$ lies on it. The arrow is $(2x,4y,6z)$, here $(2,4,6)$. It is $0$ only in the middle of the egg, and the shell does not go there. So $6$ is a regular value, and the shell is smooth everywhere.

Now lay a small board on the egg at $(1,1,1)$. In which directions does it run? If one goes from this place by a small $(v_1,v_2,v_3)$, the left side changes by about $2v_1+4v_2+6v_3$. To stay on the shell one must choose a direction that changes nothing:

$$2v_1+4v_2+6v_3=0.$$

Two such directions are $(2,-1,0)$ and $(3,0,-1)$. Go a tenth in the first, to $(1.2,\ 0.9,\ 1)$. Instead of $6$ one finds there $6.06$. With a hundredth one finds $6.0006$. But a tenth in the direction $(1,1,1)$ gives $7.26$, and with that one has left the egg.

All the directions that leave the left side unchanged form a plane, and this is called the **tangent space** of the shell at this place. The board is the same plane, laid through $(1,1,1)$, and there it is called the tangent plane. Its rule is $x+2y+3z=6$.

![Figure 5. Left: the egg with the board and the arrow (2, 4, 6) at (1, 1, 1), the arrow drawn shorter. Right: the cut at the height z = 1. There the board is the line x + 2y = 3.](figs/05-en.svg)

To find the board we needed no formula for the height of the shell. It is the same with two conditions at once. On the ring of the last tale each condition has its own arrow, at the fly $(2,4,2)$ and $(1,1,1)$. The direction $(1,0,-1)$ changes neither of the two, for $2-2=0$ and $1-1=0$, and along it the fly had walked. With two conditions it is not enough that neither arrow is $0$. They must also point along different lines. When the ball only just touches the plane, both arrows lie in the same line, and a single point is all that is left.

## The road so far

![Figure 6. What one learns from the arrow at a place of a height line. On the left one can stop, on the right one has to go and look.](figs/06-en.svg)

::: {.verse}
**Two Puddles**

| Two points, two ponds, and higher yet
| one moment when their edges met.
| A crossing stood there. Rain fell on:
| one shore was left, the cross was gone.
|
| Where there's an arrow, great or small,
| one line goes through, and that is all.
| But where the arrow sleeps, take care:
| go out and look at what is there.
:::

Oliver went out and looked. His boots stood in the middle of the puddle, and each of them held a puddle of its own.

For supper there was the egg, but the pantry was locked. "The key lies under the floor," said Sevlumma, and read from the book of the hut: "From the corner where the table stands it is two big steps in a straight line. And the steps to the east times the steps to the north make one." These are two rules, and each of them is a line on the floor. Where they cross, one must lift a plank. At which numbers is that?

## The mathematical secret

> **Regular point:** let $F$ be of class $C^1$ from an open set of $\mathbb R^n$ to $\mathbb R^m$, with $m < n$. A point $a$ is regular if the Jacobian matrix $DF(a)$ has the rank $m$. For one condition this means $\nabla F(a)\ne0$.
>
> **Regular value:** $c$ is a regular value if every point of the level set $F=c$ is regular.
>
> **Level sets near a regular point:** near a regular point $a$ the level set through $a$ is the graph of a map of class $C^1$. This means that $n-m$ of the numbers lead, and the other $m$ follow them as in a list.
>
> **Tangent space:** the velocities at $a$ of all $C^1$ curves in the level set that pass through a regular point $a$ are exactly the vectors $v$ with $DF(a)\,v=0$. They form a space of dimension $n-m$, the kernel of $DF(a)$.

The sign $\nabla F$ is the gradient, the arrow. The rank is the number of independent rows, as in Volume A1. If it is $m$, then some $m$ columns have a determinant different from $0$, and the implicit function theorem of the last tale gives the third sentence. In the fourth, one half is the chain rule: along a curve $\gamma$ in the level set $F(\gamma(t))=c$ does not change, so $DF(a)\,\gamma'(0)=0$. For the other half take a $v$ with $DF(a)\,v=0$. Let the guides walk straight on with their part of $v$. The followers go along by the list, and by the formula for its slopes they have just the other part of $v$.

At a point that is not regular the last sentence can be wrong. At the pass both slopes are $0$, so the table sends each direction to $0$. But the line of $1200$ metres leaves the pass only in the directions of its two branches, $(1,-1)$ and $(1,1)$, and back.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Regular point | An arrow at a right angle to one line | To know that nothing crosses here |
| Arrow $0$ | The hole in the map | To find the few places where one has to look |
| Regular value | The edge of the water when nobody meets | To know that a whole level set is smooth |
| Tangent space | The board on the egg | To find the directions that keep to the surface |

## Think about it

1. At which places is the arrow of $F(x,y)=x^3-3x-y^2$ equal to $0$, and which two values does $F$ have there? For which values $c$ are you sure that $F=c$ is smooth everywhere?
2. What is the rule of the board on the egg at $(\sqrt6,\ 0,\ 0)$?
3. The rule $x^2+y^2-z^2=0$ gives two ice cream cones that touch at their tips. Where is the arrow $0$? Could one lay a board on that place, so that it touches the cones as it does the egg?

::: {.answers}
**Answers.** 1. The arrow is $(3x^2-3,\ -2y)$. It is $0$ at $(1,0)$, where $F=-2$, and at $(-1,0)$, where $F=2$. For all $c$ except $-2$ and $2$ one can be sure. 2. The arrow is $(2\sqrt6,\ 0,\ 0)$, so the directions are those with $v_1=0$, and the board is $x=\sqrt6$. 3. The arrow $(2x,2y,-2z)$ is $0$ only at the tip $(0,0,0)$. There the curves in the cones run in all the directions of the cones themselves, and these do not form a plane. So no board fits.
:::

## History notes

**The sea rises.** In December 1870 the Philosophical Magazine printed a letter of James Clerk Maxwell, "On Hills and Dales". In it he lets a level surface rise slowly through the earth. At the lowest place a first region is enclosed, and later others. Two regions can grow until they meet and run into one. The height line through the meeting point, he writes, is a closed curve with a double point, and he calls the place a Bar. At the end the last pieces of dry land shrink to points, the summits. In his letter to the editors he adds that Professor Cayley had already found most of it in 1859. All the events in this story happen at heights that are not regular values.

*Source: J. C. Maxwell, "On Hills and Dales", Philosophical Magazine, December 1870, in his Scientific Papers, volume 2.*

**A ribbon and a mistake about the sun.** The figure eight of the yard has a name. In 1694 Jacob Bernoulli described it in the Acta Eruditorum. It was shaped like an eight or the bow of a ribbon, and he called it *lemniscus*, a hanging ribbon. He did not know that Giovanni Cassini had already had the whole family in 1680: the curves on which the product of the distances from two fixed points is always the same. Cassini believed that the sun ran round the earth on such an oval. For the two deepest places of our yard, his curves are exactly the edges of the water.

*Sources: "Lemniscate of Bernoulli" and "Cassinian Ovals", Famous Curves Index, MacTutor.*
