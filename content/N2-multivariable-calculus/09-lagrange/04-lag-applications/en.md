---
title: The Largest Box That Fits
form: 2
quote: "The egg is not for sale, not for boiling, and not for climbing."
by: "Sign in the garden of the museum"
---

Three orders stood on one page, because paper is dear at the last station. The first came from the museum and was about the egg. The second came from a farmer who wanted water. The third came with a drawing. The stationmaster takes a walk after supper, always round the same hollow, and he wanted a lamp at the highest place of his walk and a drain at the lowest. The mender of paths read all three. She mended paths, she said, and two of the orders had no path in them at all.

Alice was not so sure. Each order asked for a best place, and each time the place had to lie on something: on a shell, on a stream or on a ring. Can one and the same method answer three such different letters?

## The first order: the egg

The egg of the museum is made of stone, and it is hollow. It is equally round at both ends, which no hen would allow. Inside it is $4$ metres long, $3$ metres wide and $2$ metres high. The director wanted the largest tool box that fits, with its edges along the length, the width and the height.

From the middle to the shell it is $2$, $\frac32$ and $1$ metre. We put the middle of the box in the middle of the egg. From there let the box reach $x$ metres along the length, $y$ to the side and $z$ up. If its corners hung free inside the egg, it could still grow a little. So the corners of the largest box lie on the shell, and for $x$, $y$ and $z$ this means

$$\frac{x^2}{4}+\frac{y^2}{9/4}+\frac{z^2}{1}=1$$

The box reaches equally far to both sides of the middle, so its edges are $2x$, $2y$ and $2z$, and its volume is $8xyz$.

![Figure 1. The egg with a box in it. All eight corners touch the shell.](figs/01-en.svg)

Oliver had his own ideas about tools. A long egg, he thought, asks for a long box, and a long box could also take his fishing rod of three and a half metres. He drew one that was $3.58$ metres long. The rod fitted. But the box was only $63$ centimetres high, and the lid did not close over the wheelbarrow.

Look at the three numbers on the left side of the rule. They are never negative, and together they make $1$. Each tells how much of the $1$ one direction has received. Let us call them the **shares** $p$, $q$ and $r$. From the shares we get the box back. Since $p=\frac{x^2}4$, we have $x=2\sqrt p$, and the length of the box is twice as much, $4\sqrt p$. For $p=0.8$ this is Oliver's $3.58$ metres. The volume is $8\cdot2\sqrt p\cdot\frac32\sqrt q\cdot\sqrt r=24\sqrt{pqr}$.

| Shares of length, width, height | Edges of the box in metres | Volume $24\sqrt{pqr}$ |
|---|---|---:|
| 0.8, 0.1, 0.1 (Oliver's box) | 3.58, 0.95, 0.63 | 2.15 m³ |
| 0.6, 0.3, 0.1 | 3.10, 1.64, 0.63 | 3.22 m³ |
| 0.5, 0.25, 0.25 | 2.83, 1.50, 1.00 | 4.24 m³ |
| $\frac13$, $\frac13$, $\frac13$ | 2.31, 1.73, 1.15 | **4.62 m³** |

![Figure 2. Four boxes for the same egg, drawn to one scale, and below them how the 1 was shared out.](figs/02-en.svg)

Oliver's box is the smallest of the four, and it holds less than half of the last one. Is the last one the largest of all?

## Equal shares

With the shares, we no longer need the egg. We look for the greatest product $pqr$ for three numbers that are not negative and obey $p+q+r=1$. The arrow of this rule is $(1,1,1)$ everywhere. The arrow of the product is $(qr,\,pr,\,pq)$, for if $p$ grows alone, the product grows by $qr$ times as much. So at the best place

$$qr=\lambda\qquad pr=\lambda\qquad pq=\lambda$$

None of the shares is $0$ there, since a box without width holds nothing. From $qr=pr$ follows $q=p$, from $pr=pq$ follows $r=q$. All three shares are equal, so each is $\frac13$. That is the last line of the table.

One step is still missing, and it is easily forgotten: that there is a largest box at all. The possible shares form a triangle together with its edge. It is bounded and contains its border places, so by Chapter 2 the product has a greatest value on it. On the edge a share is $0$, and the product too. So the greatest value lies inside, and inside the equations leave only one place.

![Figure 3. The triangle of all shares. Each corner gives everything to one direction. On the lines the product is the same everywhere.](figs/03-en.svg)

The long egg does get a box that is longer than it is high. But in each direction the box uses the same part of what the egg offers, $\frac1{\sqrt3}$ or about $58$ per cent. This part does not depend on the numbers $2$, $\frac32$ and $1$, so it is the same for a thin egg and for a flat one.

The box also teaches us something about numbers. Let three numbers be positive and have the sum $S$. If one divides them by $S$, they are shares, and the product of the shares is at most $\frac13\cdot\frac13\cdot\frac13$. So the product of the three numbers is at most $\left(\frac S3\right)^3$. For example, three numbers with the sum $6$ have at most the product $2\cdot2\cdot2=8$.

Instead of three numbers one can take $n$. Then the arrow of the product has $n$ entries, and in each of them one factor is left out, as $p$ is left out in $qr$. At the best place all entries are equal to $\lambda$, and from this it follows as before that all numbers are equal. This is the **inequality of the means**: the $n$-th root of the product is never greater than the sum divided by $n$, and both are equal only for equal numbers.

## The second order: the well

The farmer's well stands at $(0,2)$. A stream runs in a bend along $y=x^2$, and the map counts in units of $100$ metres. To which place of the stream is the shortest pipe?

"Straight south," said Oliver. "Two hundred metres, and you are at the bottom of the bend." That sounded so natural that the farmer had already fetched his spade.

We look for the smallest value of $f=x^2+(y-2)^2$, the square of the distance. The stream is the rule $x^2-y=0$ with the arrow $(2x,-1)$, which is nowhere $0$. So the equations are

$$2x=2\lambda x\qquad 2(y-2)=-\lambda\qquad y=x^2$$

The first one leaves two ways open. Either $x=0$. Then the place is $(0,0)$, at the bottom of the bend, with $\lambda=4$. Or $x$ is not $0$, and then $\lambda=1$. The second equation gives $y-2=-\frac12$, so $y=1.5$ and $x=\pm\sqrt{1.5}\approx\pm1.225$.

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

The stationmaster had drawn the hollow and the path of his walk, a circle round the deepest place. Its radius is $1$, and the unit is again $100$ metres. Above the deepest place the ground has the height, in metres,

$$f=5x^2+4xy+2y^2$$

Where does he need the lamp, and where the drain? In the east, at $(1,0)$, the height is $5$. In the north it is $2$. And in the northeast, at $x=y=\frac1{\sqrt2}$, it is $5.5$, more than in both.

The rule is $x^2+y^2=1$. Its arrow $(2x,2y)$ points straight outwards. The arrow of the height is $(10x+4y,\,4x+4y)$. If we divide both sides by $2$, the equations say

$$\begin{pmatrix}5&2\\2&2\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}=\lambda\begin{pmatrix}x\\y\end{pmatrix}$$

This is an old acquaintance from linear algebra. An arrow that a matrix only stretches, without turning it, is an **eigenvector**, and the factor is its **eigenvalue**. So the multiplier is an eigenvalue. Now multiply the first line by $x$, the second by $y$ and add them. On the left stands $f$, on the right $\lambda(x^2+y^2)=\lambda$. So at these places the number $\lambda$ is also the height.

The two lines also say $(5-\lambda)x=-2y$ and $(2-\lambda)y=-2x$. Multiply them with each other: $(5-\lambda)(2-\lambda)\,xy=4xy$. Here $xy$ is not $0$, for if one of the two numbers were $0$, the lines would make the other $0$ as well, and $(0,0)$ does not lie on the ring. So we may divide by $xy$ and get $(5-\lambda)(2-\lambda)=4$. That is $\lambda^2-7\lambda+6=0$, so $\lambda=6$ or $\lambda=1$.

| | $\lambda$ | Places on the ring | Height |
|---|---:|---|---:|
| highest | 6 | $\pm\frac1{\sqrt5}(2,1)$ | 6 |
| lowest | 1 | $\pm\frac1{\sqrt5}(1,-2)$ | 1 |

![Figure 5. The ring and the contour lines of the hollow. The line of height 6 touches the ring from outside, the line of height 1 from inside. The black arrows belong to the ring, the brown ones to the height.](figs/05-en.svg)

The circle is bounded and no place is missing from it, so by Chapter 2 the height has a greatest value on it. So the matrix **must** have an eigenvector, and we could know this before we calculated anything. The same reason works in every dimension, if the matrix is symmetric, which means that it looks the same when it is mirrored in its diagonal. Only for such a matrix is half the arrow of the height the matrix times the place. Other matrices may have no eigenvector at all. The matrix that turns the plane by a right angle is one of them: it turns every arrow to the side and stretches none along its own line.

## The road so far

![Figure 6. Three orders, one rule.](figs/06-en.svg)

The museum got its box, and the wheelbarrow goes in. The farmer laid $132$ metres of pipe. The stationmaster has two lamps and two drains now, for the ring has two highest places and two lowest.

::: {.verse}
**Equal Parts**

| I built it long, I built it low,
| The rod went in all right.
| The barrow, though, refused to go:
| The lid would not shut tight.
|
| Now each direction gets a third,
| The barrow rolls inside.
| The rod stays out. I have not heard
| Of any fish that cried.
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
| False candidate | Straight south to the bend | Remember to compare at the end |
| Multiplier as eigenvalue | The ring in the hollow | See why a symmetric matrix has an eigenvector |

## Think about it

1. A string of $12$ metres is laid as a rectangle. Use the inequality of the means for two numbers to find the largest area.
2. Find the greatest value of $xyz$ for $x,y,z\ge0$ with $x+y+z=6$.
3. On the circle $x^2+y^2=1$, find the highest and the lowest places of $f=2x^2+2xy+2y^2$.

::: {.answers}
**Answers.** 1. Two neighbouring sides have the sum $6$. The root of their product is at most $\frac62=3$, so the area is at most $9$ square metres, and this is reached only by the square. 2. The mean is $2$, so the product is at most $2^3=8$, at $(2,2,2)$. 3. Divided by $2$, the equations are $2x+y=\lambda x$ and $x+2y=\lambda y$, or $(2-\lambda)x=-y$ and $(2-\lambda)y=-x$. Multiplied with each other they give $(2-\lambda)^2=1$, so $\lambda=3$ with $x=y=\pm\frac1{\sqrt2}$ and $\lambda=1$ with $x=-y=\pm\frac1{\sqrt2}$. The greatest height is $3$, the smallest $1$.
:::

## History notes

**The same border for everybody.** The Greek mathematician Zenodorus wrote a treatise "On isometric figures", about figures that have borders of equal length. It is lost. We know what it said because Theon of Alexandria quotes from it and Pappus uses it in the fifth book of his own work. Zenodorus showed that among all polygons with the same perimeter and the same number of sides the regular one has the greatest area, and that a circle is greater than any regular polygon with the same perimeter. He also treated solid bodies and the ball.

*Source: "Zenodorus", MacTutor History of Mathematics Archive.*
