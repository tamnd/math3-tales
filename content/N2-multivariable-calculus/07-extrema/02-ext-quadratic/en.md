---
title: Soup in Three Bowls
form: 2
quote: "It held soup in all four directions that were asked of it. I do not see what else one can demand of a bowl."
by: "Oliver, on his knees, with a cloth"
---

The soup was lentil soup, the slipper was the left one, and until somebody measured it the bowl was thought to be innocent.

The keeper of the Round Hut carves his bowls in winter, when there are no guests to eat from them. Each one begins as a round board. On its bottom he writes the formula by which he cuts it, so that he can make the same bowl again when one is lost. There were three on the shelf that evening. They had the same size and the same wood, and only the middle number of the formula was different.

One puts the point $(0,0)$ in the middle of the bowl, $x$ goes to the east and $y$ to the north, and the formula gives the height of the wood above or below the middle. The edge has the distance $1$ from the middle.

$$x^2+xy+y^2,\qquad x^2+3xy+y^2,\qquad x^2+2xy+y^2.$$

In the middle of each bowl a small board would lie level. All the slopes are $0$ there, just as at the four places on the map of the mountain in the last tale. The question is what the wood does around the middle, and the first bowl had held its soup, the second had emptied itself into the slipper, and the third dripped.

## One step in each direction

Oliver was sure that he had tested them all. From the middle he had gone with his finger straight to the east, to the west, to the north and to the south, and in every bowl the wood had gone up. Alice took the formulas and added two directions between them.

| Place | (1, 0) east | (0, 1) north | (1, 1) northeast | (1, −1) southeast |
|---|---:|---:|---:|---:|
| First bowl | 1 | 1 | 3 | 1 |
| Second bowl | 1 | 1 | 5 | −1 |
| Third bowl | 1 | 1 | 4 | 0 |

For the second bowl and the southeast, for example, one gets $1^2+3\cdot1\cdot(-1)+(-1)^2=-1$. The opposite directions need no new columns. If $x$ and $y$ both change their sign, then $x^2$, $xy$ and $y^2$ stay as they were, so the southwest has the numbers of the northeast. The points $(1,1)$ and $(1,-1)$ lie a little outside the edge of the bowls. That does no harm, because only the sign of the number matters here, and we shall soon see that it stays the same all along one direction.

The first two columns are the ones that Oliver had tested, and there the three bowls cannot be told apart. The last column tells everything: to the southeast the second bowl goes down. That was the way of the soup.

![Figure 1. The three bowls in space and, below them, their maps with contour lines. Look at the lower right of each map, which is the southeast.](figs/01-en.svg)

The middle of the second bowl is the lowest place for somebody who walks from west to east, and the highest place for somebody who walks from northwest to southeast. Two people can meet there and both be right.

![Figure 2. Two walks through the middle of the second bowl, each of the length 1 on both sides.](figs/02-en.svg)

::: {.verse}
**The Bowl Explains Itself**

| You tried me south, you tried me west,
|     You tried me north and east.
| Four times I passed your little test
|     And did not leak the least.
|
| But soup goes where it finds a way,
|     And no one has to show it.
| Between your south and east it lay,
|     And now a slipper knows it.
:::

## One circle is enough

If four directions are not enough, how many are? There are endlessly many, and each of them has endlessly many places on it. But these formulas have a habit that helps. Each term has two letters in it, two of $x$, two of $y$, or one of each. Whoever goes twice as far in the same direction doubles both letters, and each term becomes $4$ times as large. With three times the way it is $9$ times, and with $t$ times the way it is $t^2$ times.

Now $t^2$ is never negative. So along one direction the height keeps its sign, from the middle to the edge. The bowl cannot first go up and then change its mind. It is enough to ask at one place in each direction, and the best places for this are on a circle around the middle.

![Figure 3. The heights on the circle with the radius 1, once round from east to east. Which curve stays above 0?](figs/03-en.svg)

Here one sees the whole bowl as one curve, and its lowest and highest values can be calculated. On this circle $x^2+y^2=1$, so the first bowl has the height $1+xy$. In the direction of the angle $u$ one has $x=\cos u$ and $y=\sin u$, and $xy=\cos u\sin u=\frac12\sin2u$ lies between $-\frac12$ and $\frac12$.

| Bowl | Height on the circle | Lowest | Highest |
|---|---|---:|---:|
| First | $1+xy$ | 0.5 | 1.5 |
| Second | $1+3xy$ | −0.5 | 2.5 |
| Third | $1+2xy$ | 0 | 2 |

The first bowl has only positive values on the circle. The second has both signs. The third comes down to $0$ and does not go below.

The curve of the first bowl says even more. Its lowest value is $0.5$, so at the distance $r$ from the middle the wood is at least $0.5\,r^2$ high, whichever way one goes. We shall need this in the next tale. There the ground is a bowl plus a small mistake, and this number will tell us how large the mistake may be.

## Two squares in each bowl

To draw a circle for each bowl is slow work. Alice looked for something in the formula that shows the signs at once. She knew one thing about signs: a square is never negative. So she tried to lay the pieces of $x^2+xy+y^2$ together to squares.

![Figure 4. The white quarter of the square y² has gone into the corner of the large square. Three quarters are left.](figs/04-en.svg)

The large square has the side $x+\frac12y$. In its area are $x^2$, two strips of $\frac12xy$, and a corner of $\frac14y^2$. The corner was borrowed from $y^2$, so $\frac34y^2$ is left. With the other two bowls she did the same, with the sides $x+\frac32y$ and $x+y$:

$$\begin{aligned}
x^2+xy+y^2&=\bigl(x+\tfrac12y\bigr)^2+\tfrac34y^2,\\
x^2+3xy+y^2&=\bigl(x+\tfrac32y\bigr)^2-\tfrac54y^2,\\
x^2+2xy+y^2&=(x+y)^2.
\end{aligned}$$

Now one can read. In the first line two squares are added, and the sum is $0$ only if both are $0$. Then $y=0$, and so $x=0$: away from the middle the height is always positive.

In the second line the squares work against each other. With $y=0$ only the first is left, and the height is positive. But one can also switch off the first square. At $(3,-2)$ it is $(3-3)^2=0$, and the height is $-\frac54\cdot4=-5$. The edge of the bowl comes before that place, but the direction is the same, and with it the sign.

In the third line there is one square only. It is $0$ along the whole line $y=-x$. This bowl has a level groove from northwest to southeast, and the soup walks slowly along it and drips over the edge.

## Four shapes

Turn the first bowl upside down. All heights change their sign, and the bowl has become a cap. With it there are four shapes, and the keeper had a use for each. The first went back to the shelf. The second he held upside down and the right way up and found it the same kind of thing both times, a saddle. The third became a piece of gutter under the roof.

![Figure 5. The four shapes, and the signs of their heights around the middle.](figs/05-en.svg)

In the school such a formula, in which each term has exactly two letters, is called a **quadratic form**, and the shapes have these names.

| Shape | Values away from the middle | Name |
|---|---|---|
| Bowl | all positive | positive definite |
| Cap | all negative | negative definite |
| Saddle | some positive, some negative | indefinite |
| Gutter | one sign, but also 0 away from the middle | semidefinite, but not definite |

One can also find the shape without drawing anything. Write the form as $ax^2+2bxy+cy^2$. The middle number is called $2b$ because its term is cut into two equal strips, and each strip is $bxy$. If $a$ is not $0$, then the same work with the square gives

$$ax^2+2bxy+cy^2=a\Bigl(x+\frac bay\Bigr)^2+\frac{ac-b^2}a\,y^2.$$

There are two squares, and in front of them stand $a$ and $\frac{ac-b^2}a$. If $ac-b^2$ is positive, both numbers have the sign of $a$: a bowl for $a>0$ and a cap for $a<0$. If $ac-b^2$ is negative, the signs are different, and it is a saddle. If $ac-b^2=0$, one square is gone, and a gutter is left, which may also hang upside down.

For the three bowls $a=c=1$, and $b$ is half of the middle number:

| Bowl | $b$ | $ac-b^2$ | Shape |
|---|---:|---:|---|
| First | $\frac12$ | $\frac34$ | bowl |
| Second | $\frac32$ | $-\frac54$ | saddle |
| Third | $1$ | $0$ | gutter |

And if $a=0$? Then $ac=0$ too, and $ac-b^2=-b^2$. If $b$ is not $0$, the form is $y(2bx+cy)$. For a fixed $y>0$ the bracket is positive for some $x$ and negative for others, so it is a saddle, as the sign says. If $b=0$ too, only $cy^2$ is left, which is a gutter, or nothing at all.

The number $ac-b^2$ is easy to remember. Put $a$ and $c$ on the diagonal of a matrix and $b$ in the two other places. Then $ac-b^2$ is its determinant (Volume A1):

$$\begin{pmatrix}a&b\\b&c\end{pmatrix}.$$

## The road so far

![Figure 6. From a level place to two signs.](figs/06-en.svg)

The keeper washed his slipper and asked for an edge that was equally high all around. Professor Abel, who had kept both feet on the bench since the soup, said that he would rather talk about mountains. The bent board of Chapter 6 follows the ground near a place with three parts: the height, the slopes, and then terms with two letters. At a level place the slopes are $0$, and what is left is the height and a quadratic form. So near a level place a mountain is a bowl, a cap, a saddle or a gutter, and a small mistake. But how large may the mistake be before a cap is no longer a cap?

## The mathematical secret

> **Quadratic form:** $Q(\mathbf h)=\mathbf h^{\mathsf T}S\mathbf h$ with a symmetric matrix $S$. In two unknowns with $\mathbf h=(h,k)$ this is $ah^2+2bhk+ck^2$.
>
> **Kinds:** $Q$ is positive definite if $Q(\mathbf h)>0$ for all $\mathbf h\ne\mathbf 0$, negative definite if $Q(\mathbf h)<0$ for all $\mathbf h\neq\mathbf 0$, indefinite if it has values of both signs, and semidefinite if at least one of the two signs never appears. The definite forms are semidefinite too.
>
> **Test for two unknowns:** if $ac-b^2>0$, then $Q$ is positive definite for $a>0$ and negative definite for $a<0$. If $ac-b^2<0$, it is indefinite. If $ac-b^2=0$, it is semidefinite but not definite.
>
> **Lower bound:** if $Q$ is positive definite, there is a number $m>0$ with $Q(\mathbf h)\ge m\lVert\mathbf h\rVert^2$ for all $\mathbf h$.

The sign $\mathbf h^{\mathsf T}$ means the step $\mathbf h$ written as a row, and $\lVert\mathbf h\rVert$ is its length. The number $m$ is the lowest point of the curve in Figure 3, and it is also the smallest eigenvalue of $S$ (Volume A1, Chapter 12). That a lowest point exists for each such curve, also with more unknowns, we take on trust until the fifth tale. With more unknowns one completes more squares. $Q$ is positive definite if and only if the determinants of the squares in the upper left corner of $S$, with one row, two rows and so on, are all positive. For a negative definite form their signs are $-,+,-$ and so on. The reason for two unknowns stands in the tale; for more we take it on trust here.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Quadratic form | A formula under a bowl | Describe the ground near a level place |
| $Q(t\mathbf h)=t^2Q(\mathbf h)$ | The bowl does not change its mind | Ask on one circle only |
| Two squares | They add, or they fight | See the sign in all directions |
| $a$ and $ac-b^2$ | The label on the shelf | Name the shape without a drawing |
| $Q\ge m\lVert\mathbf h\rVert^2$ | The lowest point of the curve | Know how large a mistake may be |

## Think about it

1. Which shape has $2x^2+4xy+5y^2$? Write it with two squares.
2. Which shape has $x^2+4xy+y^2$, and in which direction does the soup run?
3. Can $ax^2+2bxy+cy^2$ be a bowl if $c$ is negative?

::: {.answers}
**Answers.** 1. Here $a=2$, $b=2$, $c=5$ and $ac-b^2=6$, so it is a bowl: $2(x+y)^2+3y^2$. 2. $ac-b^2=1-4=-3$, a saddle. The soup runs to the southeast and the northwest: at $(1,-1)$ the height is $1-4+1=-2$. 3. No. At $(0,1)$ the height is $c$, and this is already below the middle.
:::

## History notes

**A law that was called easy.** Each of our bowls can be written with squares in many ways. The squares have to be independent: no bracket may be put together from the others, so $2(x+y)^2-(x+y)^2$ does not count. In 1852 James Joseph Sylvester remarked that in all these ways the number of plus signs is the same, and the number of minus signs too. Today this is his law of inertia. He wrote that it was easily proved, and he gave the proof a year later. Others had been there before him: Carl Jacobi had a proof that was printed only in 1857, after his death, and Bernhard Riemann heard the law in the lectures of Gauss in 1846. So a saddle stays a saddle, whichever way one lays the squares.

*Source: É. Ghys and A. Ranicki, "Signatures in algebra, topology and dynamics", 2015, arXiv 1512.09258.*
