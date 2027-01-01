---
title: Shavings on the Bench
form: 2
quote: "I take off only what is too much. Nobody ever thanks me, and nobody ever sweeps."
by: "A carpenter's plane, about its work"
---

"Along which arrow?" asked the ruler maker, and she blew the dust from her plane. A plane has to know this before it starts. On the bench lay the two boxes that the customer had ordered, $a_1=(1,i,0)$ and $a_2=(0,1,1)$, with three dials each. He wanted them at a right angle, and at this bench two arrows are at a right angle, or **orthogonal**, if the ruler shows $0$ between them. It showed

$$\langle a_1,a_2\rangle=\bar1\cdot0+\bar i\cdot1+\bar0\cdot1=-i.$$

She clamped the first box to the wood. It would stay as it was. From the second one she wanted to take whatever lay along the first, in one long shaving, and to see what was left. Under the bench the black cat Euclid had already lain down, because shavings are warm.

## How thick is a shaving?

A shaving that lies along $a_1$ is a multiple of $a_1$, so it is $c\,a_1$ with some number $c$. The rest is $a_2-c\,a_1$, and between $a_1$ and this rest the ruler shall show $0$. The ruler is linear on the right, so

$$\langle a_1,\,a_2-c\,a_1\rangle=\langle a_1,a_2\rangle-c\,\langle a_1,a_1\rangle=-i-2c.$$

This is $0$ for one number only, $c=-\frac i2$. The same line works for each $u\ne0$ in the clamp and each $v$ that comes to the plane. From $\langle u,v\rangle-c\,\langle u,u\rangle=0$ one gets

$$c=\frac{\langle u,v\rangle}{\langle u,u\rangle}.$$

Oliver had never seen a shaving that is minus half an $i$ thick, but the plane took it off without a sound.

$$\begin{aligned}\text{shaving}&=-\tfrac i2\,(1,i,0)=\left(-\tfrac i2,\ \tfrac12,\ 0\right)\\\text{rest}&=(0,1,1)-\left(-\tfrac i2,\ \tfrac12,\ 0\right)=\left(\tfrac i2,\ \tfrac12,\ 1\right)\end{aligned}$$

The rest is a half of $(i,1,2)$. Alice took a pencil and tested it on the lid: $1\cdot i+(-i)\cdot1+0\cdot2=0$. A right angle.

![Figure 1. The second box is the sum of the shaving and the rest, dial by dial.](figs/01-en.svg)

Then Oliver wanted to plane a box himself. He took a second copy of $a_2$ and asked the ruler the other way round. It showed $\langle a_2,a_1\rangle=i$, and so he took off the part $\frac i2a_1$.

| Who | On the left | Factor $c$ | Rest $a_2-c\,a_1$ | Between $a_1$ and the rest |
|---|---|---|---|---|
| The ruler maker | $a_1$ | $-\frac i2$ | $\left(\frac i2,\frac12,1\right)$ | $\frac i2-\frac i2=0$ |
| Oliver | $a_2$ | $\frac i2$ | $\left(-\frac i2,\frac32,1\right)$ | $-\frac i2-\frac{3i}2=-2i$ |

Before the planing the ruler had shown $-i$. Now it showed twice as much.

He had added a layer, where he wanted to take one off. With real numbers nobody would have noticed, because there the two orders give the same. Here they give mirror images, and only one of them is the thickness of the shaving. So the arrow that stays in the clamp stands on the left of the ruler, and the wood that comes to the plane stands on the right.

![Figure 2. What the ruler shows between the clamped arrow and the other one: before, after the right shaving, and after the wrong one.](figs/02-en.svg)

::: {.verse}
**A Carpenter's Square**

| One arrow is clamped, and it stays as it lay,
| The other one comes to the plane.
| Whatever it had of the first comes away,
| One curl, taken off with the grain.
|
| So measure the curl, and then measure the rest,
| And add up the squares of the pair:
| You get what the arrow at first had possessed,
| And that is a carpenter's square.
:::

## The floor and the wood

The poem claims something, and it can be checked. Multiply out the square of the length of a sum:

$$\begin{aligned}\lVert u+v\rVert^2&=\langle u,u\rangle+\langle u,v\rangle+\langle v,u\rangle+\langle v,v\rangle\\&=\lVert u\rVert^2+2\operatorname{Re}\langle u,v\rangle+\lVert v\rVert^2.\end{aligned}$$

The two products in the middle are mirror images. If one adds them, the parts with $i$ cancel, and twice the real part is left. $\operatorname{Re}$ means this real part, the $a$ in $a+bi$. If $u$ and $v$ are orthogonal, the middle is $0$, and what remains is the theorem of Pythagoras. For the shaving the square of the length is $\frac14+\frac14=\frac12$, for the rest it is $\frac14+\frac14+1=\frac32$, and together they make $2$, the square of the length of $a_2$.

![Figure 3. The lengths of the shaving, of the rest and of the whole arrow are the sides of a triangle with a right angle.](figs/03-en.svg)

Two famous rules are lying in the same heap of shavings. The square of the rest is never negative, so a shaving is never longer than the arrow from which it comes. A factor $c$ makes an arrow $|c|$ times as long, so the shaving $cu$ has the length

$$|c|\,\lVert u\rVert=\frac{|\langle u,v\rangle|}{\lVert u\rVert^2}\,\lVert u\rVert=\frac{|\langle u,v\rangle|}{\lVert u\rVert}.$$

This is at most $\lVert v\rVert$. Multiply by $\lVert u\rVert$, and there is the inequality of **Cauchy and Schwarz**:

$$|\langle u,v\rangle|\le\lVert u\rVert\,\lVert v\rVert.$$

For the two boxes it says $1\le\sqrt2\cdot\sqrt2=2$. Both sides are equal only if nothing is left after planing, that is, if one arrow is a multiple of the other. The second rule follows from the first. A real part is never larger than the size of its number, so $\lVert u+v\rVert^2$ is at most $(\lVert u\rVert+\lVert v\rVert)^2$. This is the **triangle inequality**, $\lVert u+v\rVert\le\lVert u\rVert+\lVert v\rVert$: the way over a corner is never shorter than the straight way, with turning numbers too.

## A right angle must not be guessed

For real arrows Pythagoras also works backwards: if the squares add up, the angle is right. Oliver tried this with the two smallest boxes on the shelf, which had one dial each. In one stood $1$, in the other $i$. The sum $1+i$ has the length $\sqrt2$, and $2=1+1$. "A right angle," said Oliver. The ruler showed $\bar1\cdot i=i$.

The ruler is right, because $i$ is a multiple of $1$. The squares hear only the real part of $\langle u,v\rangle$, and the real part of $i$ is $0$. One length is too little here, and so one takes four. Before one adds $v$, one multiplies $u$ by $1$, $i$, $-1$ and $-i$, which turns it by $0$, $1$, $2$ and $3$ quarter turns:

| $u=1$ times | Sum with $v=i$ | Square of its length | Factor in front |
|---|---|---|---|
| $1$ | $1+i$ | $2$ | $1$ |
| $i$ | $i+i=2i$ | $4$ | $i$ |
| $-1$ | $-1+i$ | $2$ | $-1$ |
| $-i$ | $-i+i=0$ | $0$ | $-i$ |

Multiply each square by its factor, add, and divide by $4$: $\frac14(2+4i-2-0)=i$. That is $\langle u,v\rangle$, and it is no accident. Write $p$ for the factor, one of the four numbers $1$, $i$, $-1$, $-i$. A factor on the left of the ruler comes out mirrored, so $\langle pu,v\rangle=\bar p\,\langle u,v\rangle$, and $pu$ is as long as $u$. Multiply out the square and then multiply it by $p$:

$$\begin{aligned}p\,\lVert pu+v\rVert^2&=p\,\bigl(\lVert u\rVert^2+\lVert v\rVert^2\bigr)\\&\quad+p\,\bar p\,\langle u,v\rangle+p\,p\,\langle v,u\rangle.\end{aligned}$$

Now add the four lines, one term after the other.

| In front of | The four factors | Their sum |
|---|---|---|
| $\lVert u\rVert^2+\lVert v\rVert^2$ | $p$: $\ 1,\ i,\ -1,\ -i$ | $0$ |
| $\langle u,v\rangle$ | $p\bar p$: $\ 1,\ 1,\ 1,\ 1$ | $4$ |
| $\langle v,u\rangle$ | $pp$: $\ 1,\ -1,\ 1,\ -1$ | $0$ |

Only $4\langle u,v\rangle$ is left, for each two arrows $u$ and $v$. This is called **polarization**, and it says: whoever knows all lengths knows all answers of the ruler.

![Figure 4. The arrow 1 is turned by quarter turns and added to i. Blue is the turned u, orange is v, and black is their sum. The squares of the four lengths are 2, 4, 2 and 0.](figs/04-en.svg)

## Rods

The ruler maker cut both arrows to length $1$. The first has the length $\sqrt2$, and $(i,1,2)$ has $\sqrt{1+1+4}=\sqrt6$. So the customer got $\frac1{\sqrt2}(1,i,0)$ and $\frac1{\sqrt6}(i,1,2)$. Arrows of length $1$ at right angles to each other are called rods at this bench. In books a list of them is **orthonormal**. If a third arrow comes, one takes off its part along the first rod and its part along the second, and cuts the rest to length $1$. In this way each independent list of arrows becomes a list of rods. This is the process of **Gram and Schmidt**, which Chapter 10 of A1, the first volume, has used with real numbers. If one keeps the thickness of each shaving and the length before each cut, one can build the old arrows again.

What does one gain from rods? On the shelf stood a box with two dials, $v=(3,1)$, and $\sqrt{10}$ had been written on its lid since yesterday. The ruler maker laid two rods beside it, $e_1=\frac1{\sqrt2}(1,i)$ and $e_2=\frac1{\sqrt2}(1,-i)$. How much of each rod is in the box? We look for two numbers with $v=c_1e_1+c_2e_2$, and that sounds like two equations with two unknown numbers. But put $e_1$ on the left of the ruler. From $c_1e_1$ it shows $c_1$, from $c_2e_2$ it shows $0$. One measurement gives one coordinate:

$$\begin{aligned}c_1&=\langle e_1,v\rangle=\tfrac1{\sqrt2}\bigl(1\cdot3+(-i)\cdot1\bigr)=\tfrac{3-i}{\sqrt2}\\c_2&=\langle e_2,v\rangle=\tfrac1{\sqrt2}\bigl(1\cdot3+i\cdot1\bigr)=\tfrac{3+i}{\sqrt2}\end{aligned}$$

Put together again, the first dial is $\frac{(3-i)+(3+i)}2=3$, and the second is $\frac{i(3-i)-i(3+i)}2=1$. The rods are orthogonal, so the squares of the lengths add up by Pythagoras. Here each of the two sizes has the square $\frac{9+1}2=5$, and $5+5$ is $10$, the number whose root is on the lid. This is the identity of **Parseval**: if the rods are enough to build every arrow, the squares of the coordinates always add up to the square of the length.

![Figure 5. The square of the length of (3, 1), counted on its own dials and with the two rods.](figs/05-en.svg)

## If a rod is missing

In a box with three dials two rods are not enough for all arrows. One can still measure with them, and add the parts. What comes out is the **projection** $p$ of the arrow, and the rest $v-p$ is orthogonal to both rods. Take $v=(0,0,1)$ and the two rods of the customer. The first shows $0$, the second $\frac2{\sqrt6}$, so $p=\frac26(i,1,2)$, and the square of its length is $\frac46$. For the rest $1-\frac46=\frac13$ is left.

No other point that the two rods can reach is nearer to $v$. From $v$ to such a point $x$ one can go in two pieces, first to $p$ and then from $p$ to $x$. The pieces are orthogonal, so the square of the whole way is the square of the first piece plus something that is not negative. And if some rods are missing, the squares of the coordinates give at most the square of the length: $\frac46\le1$. This last rule is called **Bessel's** inequality.

![Figure 6. A sketch of the rods' plane in space. The way from v to any other point x of the plane is longer than the way to p.](figs/06-en.svg)

## The road so far

![Figure 7. From one shaving to the nearest point.](figs/07-en.svg)

Nearly everything on this bench came from one idea: take off what lies along the arrow in the clamp, and the rest is at a right angle to it. Only the four lengths needed another one, a quarter turn. The cat got up, with a curl of $-\frac i2a_1$ on his back, and carried it out of the light.

::: {.verse}
**Two Rods**

| One rod, one look, one number found,
| The next rod has its say.
| They do not push each other round,
| For neither's in the way.
|
| Now square both sizes, add, and then
| Look at the lid once more.
| For five and five together are ten,
| And ten it was before.
:::

Oliver kept one rod in his hand. Put it on the left of the ruler, and each arrow on the right gives one number. In the Works there is a whole wall of things that do this, one number for each arrow, and they are called gauges. What is in a gauge?

## The mathematical secret

> **Taking off a part.** Let $u\ne0$ and $c=\frac{\langle u,v\rangle}{\langle u,u\rangle}$. Then $v-cu$ is orthogonal to $u$.
>
> **Cauchy and Schwarz.** $|\langle u,v\rangle|\le\lVert u\rVert\,\lVert v\rVert$, with equality if and only if one of $u,v$ is a multiple of the other. It follows that $\lVert u+v\rVert\le\lVert u\rVert+\lVert v\rVert$.
>
> **Polarization.** $\langle u,v\rangle=\frac14\bigl(\lVert u+v\rVert^2+i\lVert iu+v\rVert^2-\lVert-u+v\rVert^2-i\lVert-iu+v\rVert^2\bigr)$.
>
> **Coordinates.** If $e_1,\dots,e_n$ is an orthonormal basis, then
>
> $$v=\langle e_1,v\rangle e_1+\dots+\langle e_n,v\rangle e_n,\qquad\lVert v\rVert^2=|\langle e_1,v\rangle|^2+\dots+|\langle e_n,v\rangle|^2.$$
>
> **Projection.** If $e_1,\dots,e_m$ is only an orthonormal list, the first sum is the point of its span nearest to $v$, and the second sum is at most $\lVert v\rVert^2$.

Orthonormal means that $\langle e_j,e_k\rangle$ is $1$ for $j=k$ and $0$ otherwise. In each formula the fixed arrow stands on the left of the ruler and the arrow that is measured on the right. The span is the set of all sums of multiples of the listed arrows.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Take off a part | A shaving along the clamped arrow | Make a right angle |
| Order of the ruler | Oliver's plane that glued on a layer | The clamped arrow stands on the left |
| Cauchy and Schwarz | No shaving is longer than its arrow | An upper bound for the ruler |
| Polarization | One arrow turns, four lengths | Lengths give back the inner product |
| Orthonormal basis | Rods | One measurement for each coordinate |
| Projection | The foot of the way to a plane | The nearest point |

## Think about it

1. Plane the arrow $(1,1)$ along $(1,i)$. What is left? Test the right angle.
2. Find the coordinates of $(1,0)$ in the rods $e_1=\frac1{\sqrt2}(1,i)$ and $e_2=\frac1{\sqrt2}(1,-i)$. Do the squares add up?
3. How large are the two sides of the inequality of Cauchy and Schwarz for the arrows $1$ and $i$ with one dial? What does this say about the "right angle" that Oliver saw?

::: {.answers}
**Answers.** 1. The ruler shows $\langle(1,i),(1,1)\rangle=1-i$, so $c=\frac{1-i}2$. The rest is $(1,1)-\frac{1-i}2(1,i)=\frac12(1+i,\ 1-i)$. Test: $\frac12\bigl((1+i)-i(1-i)\bigr)=\frac12(1+i-i-1)=0$. 2. Both coordinates are $\frac1{\sqrt2}$. The squares are $\frac12+\frac12=1$, the square of the length of $(1,0)$. 3. $|i|=1$ and $1\cdot1=1$. The sides are equal, so one arrow is a multiple of the other. They lie on one line, and there is no right angle.
:::

## History notes

**One process and four names.** Erhard Schmidt described the way to orthonormal functions in a paper on integral equations in 1907, and a year later he used it for endless lists of complex numbers. Jørgen Pedersen Gram's name stands first, but Cauchy had used the process in 1836, and it seems to be a result of Laplace. Only two of the four men stand in its name.

*Source: J. J. O'Connor and E. F. Robertson, "Erhard Schmidt" and "Jørgen Pedersen Gram", MacTutor History of Mathematics Archive.*

**The length with a mirror in it.** In 1908 Schmidt studied lists of complex numbers with infinitely many entries. His inner product simply multiplied entry by entry and added, without a mirror. So he put the mirror into the length: its square is the product of the list with its conjugate. The result is the same as on the brass tag above the bench, for a box with endlessly many dials.

*Source: J. J. O'Connor and E. F. Robertson, "Erhard Schmidt", MacTutor History of Mathematics Archive.*
