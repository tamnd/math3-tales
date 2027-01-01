---
title: Behind the Glass of the Gauge
form: 2
quote: "Please do not knock. I shall only tell you the same number again."
by: "A notice on a gauge of the Dark Works"
---

Every Friday the measuring bench received an order for one single arrow. It was never a pair, never a set of rods, and the maker of gauges, who sent it, never wrote what he wanted it for. The ruler maker had cut the arrows and sent the bills for years. She had wondered, and she had not asked.

Now Oliver put a gauge on the bench, one of the many that hang on the walls of the Works. A gauge takes an arrow and shows one number. It is an honest and slightly dull thing. For a sum of two arrows it shows the sum of its two numbers, and for $c$ times an arrow it shows $c$ times its number. In Chapter 3 it got its proper name, **linear functional**, and it got a letter, the Greek $\varphi$, which is read "phi". On the brass rim of this one stood its rule for arrows with two dials:

$$\varphi(z)=z_1+i\,z_2.$$

Oliver laid the box $z=(2,\ 1+i)$ in front of it, and the gauge showed $2+i(1+i)=2+i-1=1+i$. He was sure that there was a wheel inside for the multiplying, and another one for the adding. The ruler maker reached for her screwdriver.

## No wheels

Behind the glass there was no wheel. There stood a small ruler of her own make. On its left side lay a flat box, screwed down, with the entries $1$ and $-i$. The right side was empty, because there the arrow goes that somebody brings.

![Figure 1. The opened gauge. The arrow behind the glass stands on the left of a ruler, and the box that is brought comes to the right.](figs/01-en.svg)

"So that is where they go," said the ruler maker. She calculated the ruler's answer by hand. The left entries are mirrored, so $1$ stays $1$, and $-i$ becomes $i$:

$$\langle(1,-i),\,(2,1+i)\rangle=1\cdot2+i\,(1+i)=1+i.$$

And this is no lucky box. For each arrow the mirrored entries are $1$ and $i$, and $1\cdot z_1+i\cdot z_2$ is exactly what stands on the brass rim. The gauge does nothing but measure with the one arrow $u=(1,-i)$.

## Knocking from outside

Oliver wanted to know what was in the next gauge, but its screws were painted over. One needs no screwdriver, though. Bring the gauge the first axis arrow $(1,0)$, then the second, $(0,1)$. Both are rods, and a rod with its $1$ on one dial asks for the hidden entry on that dial.

The gauge from before shows $1$ and $i$. If $u$ is the arrow behind the glass, the ruler gives $\langle u,(1,0)\rangle=\bar u_1$ and $\langle u,(0,1)\rangle=\bar u_2$. The readings are the mirror images of the entries. So the last step is to mirror them back.

![Figure 2. Knock with the two rods, write down the readings and mirror them. The result is the hidden arrow.](figs/02-en.svg)

Oliver had forgotten this step, and he had written $(1,i)$ on his label. A few arrows show the difference:

| Arrow $z$ | The gauge shows | Ruler with $(1,i)$ on the left | Ruler with $(1,-i)$ on the left |
|---|---|---|---|
| $(1,0)$ | $1$ | $1$ | $1$ |
| $(0,1)$ | $i$ | $-i$ | $i$ |
| $(1,i)$ | $0$ | $2$ | $0$ |
| $(2,1+i)$ | $1+i$ | $3-i$ | $1+i$ |

In the third row his label measures itself and gets $2$, the square of its own length. The gauge shows $0$.

::: {.verse}
**No Wheels**

| He looked for a wheel and a spring and a bell,
| For something that hums and that thinks.
| An arrow lay there by a ruler as well,
| And nothing had levers or links.
|
| Whatever you bring it, it lays on the right;
| On the left is the arrow, in place.
| The ruler compares them, and under the light
| The number appears on its face.
:::

## Each gauge has one, and only one

Could there be a gauge without an arrow, or one with two? Take any gauge $\varphi$ for arrows with finitely many dials, and rods $e_1,\dots,e_n$ that are enough for all these arrows. From 8.2 we know how an arrow $z$ is built from them: the ruler gives the numbers $\langle e_1,z\rangle,\dots,\langle e_n,z\rangle$, and $z$ is the sum of the rods with these numbers in front. A gauge is linear, so it needs only its $n$ readings on the rods:

$$\varphi(z)=\langle e_1,z\rangle\,\varphi(e_1)+\dots+\langle e_n,z\rangle\,\varphi(e_n).$$

Now build the arrow $u$ from the mirrored readings, $u=\overline{\varphi(e_1)}\,e_1+\dots+\overline{\varphi(e_n)}\,e_n$. On the left of the ruler each factor is mirrored a second time, so $\langle u,z\rangle$ is the same sum. So there is always an arrow. A gauge that shows $0$ for everything hides the vector $0$.

There cannot be two. If $u$ and $u'$ give the same number with each arrow $z$, then $u-u'$ gives $0$ with each arrow. So it gives $0$ also with itself, and an arrow whose length is $0$ is the vector $0$. This is the drawer from 8.1, and nothing else fits into it.

What Oliver and the ruler maker had found is the **representation theorem of Riesz**: on a space of finite dimension with an inner product, each linear functional is "measure with one fixed vector $u$", and this $u$ is unique. In Chapter 3 the gauges formed a space of their own, the dual space, and whoever wanted to match gauges with arrows had to choose something first, for example a basis. Here the ruler is the choice, and another ruler matches them in another way. Give the second dial the weight $2$. Then $\bar u_1z_1+2\bar u_2z_2$ must be $z_1+iz_2$ for each $z$, so $\bar u_1=1$ and $2\bar u_2=i$. The arrow behind the same brass rim is now $(1,-\frac i2)$.

## Which way the hidden arrow points

For real numbers one can see all this on paper. The gauge $2x+y$ hides the arrow $u=(2,1)$. The points at which the gauge shows the same number form a line, and all these lines are perpendicular to $u$. The reason is short: if two points $p$ and $q$ give the same number, then $\langle u,p-q\rangle=0$.

![Figure 3. The gauge 2x + y. On each line it shows one number. The hidden arrow (2, 1) is perpendicular to the lines, and the circle holds the arrows of length 1.](figs/03-en.svg)

Which arrow of length $1$ gets the largest number? The inequality of Cauchy and Schwarz says that $|\langle u,v\rangle|$ is at most $\lVert u\rVert\cdot1$, here $\sqrt5\approx2.24$. The arrow of length $1$ in the direction of $u$ reaches it. So the hidden arrow points to where the gauge rises fastest, and its length says how fast. People who climb mountains with formulas call it the gradient.

## A gauge that looks at one point

The next gauge had no dials in its rule. It was made for recipes $p(x)=a+bx$, and on the rim stood "value at $0$". For $a+bx$ it shows $a$. For recipes the bench uses the ruler from 8.1 that conjugates the first function, multiplies and takes the average. From $0$ to $1$ the average is the area under the curve.

This looked impossible. The ruler looks at all points from $0$ to $1$, and the gauge looks at one. But the recipes $a+bx$ form a space of dimension $2$, so an arrow must be behind the glass. We look for a recipe $u=s+tx$. The gauge shows real numbers for real recipes, so we try real $s$ and $t$. If this gives a solution, it is the only one. The areas under $1$, $x$ and $x^2$ are $1$, $\frac12$ and $\frac13$.

| Bring the gauge | It shows | The ruler with $s+tx$ shows | Condition |
|---|---|---|---|
| $1$ | $1$ | area under $s+tx$ | $s+\frac t2=1$ |
| $x$ | $0$ | area under $sx+tx^2$ | $\frac s2+\frac t3=0$ |

These two tests are enough. The gauge and the ruler are both linear on the right, so if they agree on $1$ and on $x$, they agree on $a$ times $1$ plus $b$ times $x$. The solution is $s=4$ and $t=-6$. Behind the glass lies $4-6x$. The readings $1$ and $0$ alone would have suggested the recipe $1$, but $1$ and $x$ are not rods for this ruler, and so one must solve the two equations.

Alice tested it with $p=1+x$, whose value at $0$ is $1$. The product is $(4-6x)(1+x)=4-2x-6x^2$, and its area from $0$ to $1$ is $4-1-2=1$.

![Figure 4. The product of 4 − 6x with 1 + x. The area above the axis is 44/27, the area below it is 17/27, and the difference is 1.](figs/04-en.svg)

The gauge does look everywhere. It takes more on the left, takes some away on the right, and for these recipes all the rest cancels.

## Where the shelf is too long

Does "value at $0$" hide an arrow if the shelf goes on without end and holds recipes of every degree? This space has no finite dimension, and the proof above does not run, because no finite list of rods is enough. Then look at $(1-x)^n$. At $0$ each of these recipes has the value $1$. The square of its length is the area under $(1-x)^{2n}$, which is $\frac1{2n+1}$: seen in a mirror it is the area under $x^{2n}$.

![Figure 5. Three recipes with the value 1 at 0. The higher the power, the shorter the recipe is for the ruler.](figs/05-en.svg)

If one arrow $u$ served for all of them, Cauchy and Schwarz would give $1\le\lVert u\rVert\cdot\frac1{\sqrt{2n+1}}$ for each $n$. For $n=12$ this says that $u$ is at least $5$ long, for $n=60$ at least $11$, and no length is enough for all $n$. So there is no such arrow, and the theorem needs its finite dimension. On the infinite spaces that are called Hilbert spaces the theorem comes back, for those gauges whose reading is never more than a fixed multiple of the length. "Value at $0$" is no such gauge. We take this on trust, and books on functional analysis prove it.

## The road so far

![Figure 6. From the closed gauge to the arrow in it, and to the place where there is none.](figs/06-en.svg)

The ruler maker screwed the glass on again and wrote the Friday bill. For the first time she added a line: *mirror before use*.

::: {.verse}
**How to Knock**

| Knock with one rod, knock with two,
| Write both numbers on the wall.
| Mirror each, and there for you
| Is the arrow, dials and all.
|
| Say another one is there,
| Same replies to all you bring.
| Take the difference of the pair:
| Length is zero. Not a thing.
:::

In this gauge the left side was screwed down for good. On the open bench it is not. What happens if one puts a whole machine on one side of the ruler, and wants the number to stay the same?

## The mathematical secret

> **Theorem (Riesz).** Let $V$ be a complex vector space of finite dimension with a Hermitian inner product, and let $\varphi$ be a linear functional on $V$. Then there is exactly one vector $u$ in $V$ with
>
> $$\varphi(z)=\langle u,z\rangle\quad\text{for each }z\text{ in }V.$$
>
> If $e_1,\dots,e_n$ is an orthonormal basis of $V$, then
>
> $$u=\overline{\varphi(e_1)}\,e_1+\dots+\overline{\varphi(e_n)}\,e_n.$$
>
> The number $\lVert u\rVert$ is the largest value of $|\varphi(z)|$ on the vectors $z$ of length $1$.
>
> If the dimension is not finite, such a $u$ need not exist.

The letter $\varphi$ is a gauge: it takes a vector and gives a number, and it is linear. The bars mirror the readings on the rods. The vector $u$ depends on the inner product: with another ruler the same gauge hides another arrow.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Linear functional | A gauge: one arrow in, one number out | Each measurement that respects sums |
| Theorem of Riesz | An arrow behind the glass | A gauge becomes a vector |
| How to find $u$ | Knock with rods, mirror the readings | One knock for each entry |
| Only one $u$ | The difference fits into the drawer for length $0$ | Equal readings, equal vectors |
| Direction of $u$ | Perpendicular to the lines of equal reading | Where the gauge rises fastest |
| Finite dimension | $(1-x)^n$ gets shorter and keeps its value | The theorem needs this condition |

## Think about it

1. Which arrow is behind the glass of the gauge $\varphi(z)=2z_1-iz_3$ for boxes with three dials?
2. Somebody multiplies each reading of the gauge $z_1+iz_2$ by $i$. Which arrow must be behind the new glass?
3. The gauge "area from $0$ to $1$" for recipes $a+bx$ uses the same ruler. What does it hide? You need no equations.

::: {.answers}
**Answers.** 1. The readings on the three axis arrows are $2$, $0$ and $-i$. Mirrored they give $u=(2,0,i)$. 2. The new gauge is $iz_1-z_2$. Its readings are $i$ and $-1$, so $u=(-i,-1)$. This is $-i$ times the old arrow $(1,-i)$: a factor on the gauge is mirrored on the arrow. 3. The recipe $1$, because the area under $1\cdot p$ is the area under $p$.
:::

## History notes

**Two teachers, one theorem.** In 1907 Maurice Fréchet discovered how certain functionals on a space of functions can be written with an integral, and Frigyes Riesz found a similar result independently. Both earned their living at schools. Fréchet taught at the Lycée in Besançon from 1907 to 1908, and Riesz had been a teacher in Levoča since 1904. The functions of their theorem need infinitely many dials, so they had to be careful with the condition that our last gauge broke.

*Source: J. J. O'Connor and E. F. Robertson, "Maurice René Fréchet" and "Frigyes Riesz", MacTutor History of Mathematics Archive.*

**A prize for writing.** As a schoolboy in Győr, Riesz won prizes in mathematics competitions, and in the last two school years he won prizes for literature as well. A reviewer later praised his style in Hungarian, French and German. For Riesz, he wrote, there was no mere abstraction, and he was always turning back to some concrete situation.

*Source: J. J. O'Connor and E. F. Robertson, "Frigyes Riesz", MacTutor History of Mathematics Archive.*
