---
title: The Largest Box That Fits
form: 2
quote: "The egg is not for sale, not for boiling, and not for climbing."
by: "Sign in the garden of the museum"
---

Three orders stood on one page, because paper is dear at the last station. The first came from the museum and was about the egg. The second came from a farmer who wanted water. The third was only a drawing, and nobody had signed it. The mender of paths read all three and said that she mended paths, and that there was not one path among them.

Alice was not so sure. In all three somebody wanted the best place, and in all three something held it fast: a shell, a stream and a ring. Can one and the same rule answer three such different letters?

## The first order: the egg

The egg of the museum is made of stone, and it is hollow. It has the same round at both ends, which no hen would allow. Inside it is $4$ metres long, $3$ metres wide and $2$ metres high. The director wanted the largest box that fits, with its edges along the length, the width and the height.

From the middle to the shell it is $2$, $\frac32$ and $1$ metre. If the box reaches from the middle $x$ metres to the front, $y$ to the side and $z$ up, its corner has to lie on the shell:

$$\frac{x^2}{4}+\frac{y^2}{9/4}+\frac{z^2}{1}=1$$

The box lies on both sides of the middle, so its volume is $2x\cdot2y\cdot2z=8xyz$.

![Figure 1. The egg with a box in it. All eight corners touch the shell.](figs/01-en.svg)

Oliver had his own ideas about tools. A long egg, he thought, asks for a long box, and a long box could also take his fishing rod. He drew one of $3.58$ metres. Its rod fitted, and beside the rod there was room for a pair of socks.

Look at the three numbers on the left side of the rule. They are never negative, and together they make $1$. Each tells how much of the $1$ one direction has received. Let us call them the **shares** $p$, $q$ and $r$. From them come the sides, for example $x=2\sqrt p$, and the volume is $8\cdot2\sqrt p\cdot\frac32\sqrt q\cdot\sqrt r=24\sqrt{pqr}$.

| Shares of length, width, height | Sides of the box in metres | Volume $24\sqrt{pqr}$ |
|---|---|---:|
| 0.8, 0.1, 0.1 (Oliver's box) | 3.58, 0.95, 0.63 | 2.15 m³ |
| 0.6, 0.3, 0.1 | 3.10, 1.64, 0.63 | 3.22 m³ |
| 0.5, 0.25, 0.25 | 2.83, 1.50, 1.00 | 4.24 m³ |
| $\frac13$, $\frac13$, $\frac13$ | 2.31, 1.73, 1.15 | **4.62 m³** |

![Figure 2. Four boxes for the same egg, drawn to one scale, and below them how the 1 was shared out.](figs/02-en.svg)

The fairer the sharing, the larger the box. Is the last line the best of all?

## Equal shares

With the shares, the egg has disappeared. We look for the greatest product $pqr$ for three numbers that are not negative and obey $p+q+r=1$. The arrow of this rule is $(1,1,1)$ everywhere. The arrow of the product is $(qr,\,pr,\,pq)$, for if $p$ grows alone, the product grows by $qr$ times as much. So at the best place

$$qr=\lambda\qquad pr=\lambda\qquad pq=\lambda$$

None of the shares is $0$ there, since a box without width holds nothing. From $qr=pr$ follows $q=p$, from $pr=pq$ follows $r=q$. All three shares are equal, so each is $\frac13$, and the last line of the table wins.

One step is still missing, and it is the one that is easily forgotten: that there is a best box at all. The possible shares form a triangle together with its edge. It is bounded and contains its border places, so by Chapter 2 the product has a greatest value on it. On the edge a share is $0$, and the product too. So the greatest value lies inside, and inside the equations leave only one place.

![Figure 3. The triangle of all shares. Each corner gives everything to one direction. On the lines the product is the same everywhere.](figs/03-en.svg)

The long egg does get a box that is longer than it is high. But each direction uses the same part of what the egg offers, $\frac1{\sqrt3}$ or about $58$ per cent. This part does not depend on the numbers $2$, $\frac32$ and $1$, so it holds for every such egg, a thin one or a flat one.

And something else falls out of the box. Let three numbers be positive and have the sum $S$. If one divides them by $S$, they are shares, and their product is at most $\frac13\cdot\frac13\cdot\frac13$. So the product of the three numbers is at most $\left(\frac S3\right)^3$. Instead of three, one can take $n$ numbers. Then $n$ products with one factor left out must be equal, and again all numbers are equal. This is the **inequality of the means**: the $n$-th root of the product is never greater than the sum divided by $n$, and both are equal only for equal numbers.

## The second order: the well

The farmer's well stands at $(0,2)$. A stream runs in a bend along $y=x^2$, and the map counts in units of $100$ metres. To which place of the stream is the shortest pipe?

"Straight down," said Oliver. "Two hundred metres to the bottom of the bend." That sounded so natural that the farmer had already fetched his spade.

We look for the smallest value of $f=x^2+(y-2)^2$, the square of the distance. The stream is the rule $x^2-y=0$ with the arrow $(2x,-1)$, which is nowhere $0$. So the equations are

$$2x=2\lambda x\qquad 2(y-2)=-\lambda\qquad y=x^2$$

The first one leaves two ways open. Either $x=0$. Then the place is $(0,0)$, at the bottom of the bend, with $\lambda=4$. Or $\lambda=1$. Then $y-2=-\frac12$, so $y=1.5$ and $x=\pm\sqrt{1.5}\approx\pm1.225$.

| Place on the stream | Distance from the well |
|---|---:|
| $(0,0)$, Oliver's place | 200 m |
| $(1,1)$ | about 141 m |
| $(1.225,\,1.5)$ | about **132 m** |
| $(1.5,\,2.25)$ | about 152 m |

![Figure 4. Well and stream. The small circle touches the stream at the two nearest places, and the pipes meet it at a right angle.](figs/04-en.svg)

Oliver's place solves the equations and is still wrong. A small step along the stream to either side brings the well nearer, so among its neighbours it is even the farthest place. The equations know only that the distance is level there. They do not say whether it is smallest or greatest. That is why the last step of the method is to compare.

And does a nearest place exist, though the stream has no end? It does. Whoever wants to beat $200$ metres need look only at the part of the stream that lies at most $200$ metres from the well. This part is bounded and contains its ends.

The mender asked where the pipe would have to lie. With $\lambda=1$ the arrow from the well to the nearest place is half the arrow of the stream's rule, so it is square to the stream. This holds for every smooth path and every place beside it: **the shortest way meets the path at a right angle**, unless the path has an end and the nearest place is that end.

## The third order: the ring in the hollow

On the drawing was a hollow, and round its deepest place a path, exactly a circle with radius $1$. Above the deepest place the ground has the height

$$f=5x^2+4xy+2y^2$$

Where is the path highest, and where lowest? In the east, at $(1,0)$, the height is $5$. In the north it is $2$. And in the northeast, at $x=y=\frac1{\sqrt2}$, it is $5.5$, more than in both.

The rule is $x^2+y^2=1$. Its arrow $(2x,2y)$ points straight outwards. The arrow of the height is $(10x+4y,\,4x+4y)$. Halved, the equations say

$$\begin{pmatrix}5&2\\2&2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\lambda\begin{pmatrix}x\\y\end{pmatrix}$$

Here an old acquaintance from linear algebra stands in the hollow. An arrow that a matrix only stretches, without turning it, is an **eigenvector**, and the factor is its **eigenvalue**. So the multiplier is an eigenvalue. And more: multiply the first line by $x$, the second by $y$ and add. On the left stands $f$, on the right $\lambda(x^2+y^2)=\lambda$. The number $\lambda$ is the height itself.

From the two lines follows $(5-\lambda)x=-2y$ and $(2-\lambda)y=-2x$, and these fit together only if $(5-\lambda)(2-\lambda)=4$. That is $\lambda^2-7\lambda+6=0$, so $\lambda=6$ or $\lambda=1$.

| | $\lambda$ | Places on the ring | Height |
|---|---:|---|---:|
| highest | 6 | $\pm\frac1{\sqrt5}(2,1)$ | 6 |
| lowest | 1 | $\pm\frac1{\sqrt5}(1,-2)$ | 1 |

![Figure 5. The ring and the contour lines of the hollow. The line of height 6 touches the ring from outside, the line of height 1 from inside. The black arrows belong to the ring, the brown one to the height.](figs/05-en.svg)

The circle has a highest place, because it is bounded and has no end that is missing. So the matrix **must** have an eigenvector, and we knew it before we calculated anything. The same reason works in every dimension, if the matrix is symmetric, which means that it looks the same when it is mirrored in its diagonal. Without this condition it is false: a quarter turn of the plane leaves no arrow on its line. Its matrix is not symmetric.

## The road so far

![Figure 6. Three orders, one rule.](figs/06-en.svg)

The museum got its box. The farmer laid $132$ metres of pipe and still goes round with the spade to the bottom of the bend, out of habit. For the third order nobody could send a bill.

::: {.verse}
**Equal Parts**

| I built it long, I built it thin,
| It held a rod, no more.
| I built it wide, and crammed within
| One mat lay on the floor.
|
| Then each direction got its third
| Of what the egg could give,
| And room enough, upon my word,
| For all the tools to live.
:::

In each of the three orders the best place had to lie **on** something: on the shell, on the stream, on the ring. Most fences are not like that. One may stand beside them or anywhere in the field. Does the fence then still have a price?

## The mathematical secret

> **The largest box.** In the ellipsoid $\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$ the largest box with edges along the axes has its corner at $\frac1{\sqrt3}(a,b,c)$ and the volume $\frac{8abc}{3\sqrt3}$.
>
> **The inequality of the means.** For positive numbers $x_1,\dots,x_n$,
> $$\sqrt[n]{x_1x_2\cdots x_n}\le\frac{x_1+x_2+\dots+x_n}{n},$$
> with equality only if all of them are equal.
>
> **The shortest way.** If $\mathbf q$ is the nearest place to $\mathbf p$ on a smooth curve $g=c$ with $\nabla g(\mathbf q)\ne\mathbf 0$, then $\mathbf q-\mathbf p$ is a multiple of $\nabla g(\mathbf q)$.
>
> **Eigenvalues.** Let $A$ be a real symmetric matrix. On the set of all $\mathbf x$ with length $1$, the function $\mathbf x\cdot A\mathbf x$ has a greatest and a smallest value. They are the greatest and the smallest eigenvalue of $A$, and they are taken at eigenvectors.

How to read the signs: an ellipsoid is a ball that has been stretched by $a$, $b$ and $c$ along the three axes, like our egg. $\sqrt[n]{\ }$ is the $n$-th root. $A\mathbf x$ is the matrix times the arrow, and the dot product with $\mathbf x$ makes a number of it, in the hollow $5x^2+4xy+2y^2$. Every other eigenvalue lies between the two, because at an eigenvector of length $1$ the function has the eigenvalue as its value.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Equal shares | The box with three thirds | Find the largest product for a fixed sum |
| Inequality of the means | The middle of the triangle | Compare product and sum |
| Right angle | The pipe from the well | Recognize a shortest way |
| False candidate | Straight down to the bend | Remember to compare at the end |
| Multiplier as eigenvalue | The ring in the hollow | See why a symmetric matrix has an eigenvector |

## Think about it

1. A string of $12$ metres is laid as a rectangle. Use the inequality of the means for two numbers to find the largest area.
2. Find the greatest value of $xyz$ for $x,y,z\ge0$ with $x+y+z=6$.
3. On the circle $x^2+y^2=1$, find the highest and the lowest places of $f=2x^2+2xy+2y^2$.

::: {.answers}
**Answers.** 1. Two neighbouring sides have the sum $6$. The root of their product is at most $\frac62=3$, so the area is at most $9$ square metres, and this is reached only by the square. 2. The mean is $2$, so the product is at most $2^3=8$, at $(2,2,2)$. 3. The halved equations are $2x+y=\lambda x$ and $x+2y=\lambda y$. So $(2-\lambda)^2=1$, which gives $\lambda=3$ with $x=y=\pm\frac1{\sqrt2}$ and $\lambda=1$ with $x=-y=\pm\frac1{\sqrt2}$. The greatest height is $3$, the smallest $1$.
:::

## History notes

**The same border for everybody.** The Greek mathematician Zenodorus wrote a treatise "On isometric figures", about figures that have borders of equal length. It is lost. We know what it said because Theon of Alexandria quotes from it and Pappus uses it in the fifth book of his own work. Zenodorus showed that among all polygons with the same perimeter and the same number of sides the regular one has the greatest area, and that a circle is greater than any regular polygon with the same perimeter. He also treated solid bodies and the ball. So fair sharing won long before anybody had a multiplier to prove it.

*Source: "Zenodorus", MacTutor History of Mathematics Archive.*
