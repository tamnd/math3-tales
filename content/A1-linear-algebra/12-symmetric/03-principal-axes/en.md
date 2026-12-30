---
title: Which Way Does the Egg Like to Lie?
form: 2
quote: "I lie perfectly straight. It is your paper that is crooked."
by: "The stone egg, by post"
---

The egg arrived by post, without the egg. There was a crate as big as a cupboard, it was full of straw, and at the bottom of the straw lay a card. A museum far away owned an egg of stone. It was too precious to travel. So the museum had sent only its equation, and ordered a box for it:

$$5x^2+6xy+5y^2=8$$

On the back of the card it said that this is the outline of the egg on the table, seen from above, that $x$ is counted to the right and $y$ to the top of the paper, that the unit is a hand's width, and that the egg is two hands high. It is not like a hen's egg, which has a pointed end. It is equally round at both ends.

Frederick had made boxes for many things, but always with the thing in front of him. He gave the card to Alice and spread a large sheet of paper on the floor. How long is this egg, how wide is it, and which way does it lie?

## A number for each point

An equation like this is a question that you can ask at any point. Put in the $x$ and the $y$ of the point, and see what comes out on the left. If it is $8$, the point lies on the rim of the egg. If it is less than $8$, the point is inside, and if it is more, it is outside.

| Point | $5x^2+6xy+5y^2$ | Where it is |
|---|---|---|
| $(0,0)$ | $0$ | inside, in the middle |
| $(1,0)$ | $5$ | inside |
| $(0,1)$ | $5$ | inside |
| $(1,1)$ | $16$ | outside |
| $(1,-1)$ | $4$ | inside |

![Figure 1. The values of the expression at some points of the paper. Blue points are inside the egg, and orange points are outside.](figs/01-en.svg)

Oliver stopped after the third row. Five to the right and five to the top, he said, so the egg is equally wide on all sides, and Frederick can take a hat box. Alice still did the fourth and the fifth. On the diagonal to the upper right the value goes up to $16$ after one step in each direction. On the diagonal to the lower right it only gets to $4$. So the egg must stretch much further to the lower right. The two lines on which Oliver had asked were lines of the paper, and the egg does not know them.

Look at the three parts of the expression. In each of them two coordinates are multiplied: $x$ with $x$, $x$ with $y$, or $y$ with $y$. Such an expression is called a **quadratic form**. If you go twice as far in the same direction, both factors double, and the value is four times as large.

## Where the six belongs

Now the matrix comes in. Take the arrow $\mathbf x=(x,y)$, let a matrix $A$ work on it, and multiply the result by $\mathbf x$ again. That is a dot product, so it is one number, $\mathbf x\cdot A\mathbf x$. The numbers $5$ and $5$ belong on the diagonal of the matrix, for $x$ with $x$ and for $y$ with $y$. But for the mixed part there are two places, $x$ with $y$ and $y$ with $x$. The six goes into both of them, half in each:

$$5x^2+6xy+5y^2=\mathbf x\cdot A\mathbf x\qquad\text{with}\qquad A=\begin{pmatrix}5&3\\3&5\end{pmatrix}$$

![Figure 2. The four places of the matrix. The two places for the mixed part share the 6.](figs/02-en.svg)

Oliver would have put the whole six into one place and a zero into the other. The values would be the same. But the matrix would not be symmetric, and everything that we know about square corners holds only for symmetric matrices. With two threes we may use all of it.

Frederick had run his thumb along the paper with the springs' numbers and asked whether a table of numbers has a shape. A symmetric table has one: the curve of all points where $\mathbf x\cdot A\mathbf x$ has one chosen value.

## The axes of the egg

A symmetric matrix has perpendicular directions in which it only stretches. This one sends $(1,1)$ to $(5+3,3+5)=(8,8)$ and $(1,-1)$ to $(5-3,3-5)=(2,-2)$. So the eigenvalue is $8$ in the first direction and $2$ in the second. Alice drew both lines through the middle of the paper and measured along them instead of along $x$ and $y$. Let $u$ be the distance along the first line, and $v$ the distance along the second one. Then the long expression becomes

$$5x^2+6xy+5y^2=8u^2+2v^2$$

The mixed part has gone. Why? Split $\mathbf x$ into its two shadows on these lines. The matrix multiplies one of them by $8$ and the other by $2$. Then comes the dot product with $\mathbf x$. The first shadow has the length $u$, so $8$ times this shadow, times the shadow itself, is $8u^2$. In the same way the second one gives $2v^2$. A product of the first shadow with the second is $0$, because they are perpendicular.

These lines are the **principal axes** of the egg. The part $6xy$ was never a property of the egg. It only said that the egg does not lie along the edges of the paper. Turn the paper under the egg, and the part is gone.

![Figure 3. Left: the egg on the paper, with the axes of the paper. Right: the same egg, and the paper has been turned. Now the equation has no mixed part.](figs/03-en.svg)

## The box

Oliver had seen the numbers $8$ and $2$ and was already sawing. Eight is more than two, so he made the box long in the direction $(1,1)$ and narrow in the direction $(1,-1)$. Then they cut an egg out of cardboard, to try it. It stuck out on both sides, by a whole hand each time.

What went wrong? Walk from the middle along the first line. The value there is $8u^2$. It climbs steeply and reaches $8$ after one hand, for $u=1$. On the other line the value is $2v^2$. It climbs slowly and reaches $8$ only after two hands, for $v=2$. A large eigenvalue means a steep way, and on a steep way you reach the rim soon.

![Figure 4. The value on the way out from the middle, along both axes. On the steep way it reaches 8 after 1 hand, and on the gentle way after 2 hands.](figs/04-en.svg)

The distance from the middle to the rim along an axis is called the **half axis**. If the rim has the value $c$, then $\lambda r^2=c$, and so

$$r=\sqrt{\frac c\lambda}$$

| Axis | Eigenvalue $\lambda$ | Half axis $\sqrt{8/\lambda}$ | Whole width of the egg |
|---|---|---|---|
| $(1,1)$ | $8$ | $1$ hand | $2$ hands |
| $(1,-1)$ | $2$ | $2$ hands | $4$ hands |

![Figure 5. Left: the box of Oliver is long in the direction of the larger number. Right: the box that fits, 4 hands long and 2 hands wide.](figs/05-en.svg)

::: {.verse}
**The Egg's Complaint**

| You took the larger of the two
|     And made that side the longer.
| I must inform you: this won't do.
|     Your box could not be wronger.
|
| A larger number climbs so fast,
|     It's there in half the stride.
| The smaller one gets there at last,
|     And that's my longer side.
|
| So turn the box the other way,
|     And put the straw back in.
| I've lain here crossways all the day,
|     My knees against my chin.
:::

Was it luck that the axes lay exactly between $x$ and $y$? Yes. It comes from the two equal numbers $5$ on the diagonal. The museum had sent the card of a second egg as well, $5x^2+4xy+2y^2=6$. Its matrix is $\begin{pmatrix}5&2\\2&2\end{pmatrix}$, with the eigenvalue $6$ on $(2,1)$ and the eigenvalue $1$ on $(-1,2)$. So its half axes are $\sqrt{6/6}=1$ and $\sqrt{6/1}\approx2.45$. This egg lies at an angle that nobody would have guessed. But its axes are perpendicular too.

## Not every equation is an egg

Professor Abel looked at the crate and said that the museum had been lucky. There are cards of the same kind for which nobody can make a box.

On its own axes each quadratic form is $\lambda_1u^2+\lambda_2v^2$. Suppose that the number on the right of the equation is positive, as on our cards. Then the signs of the two eigenvalues decide what kind of curve it is. If both are positive, the value climbs on all sides, and the rim goes round: an **ellipse**, or a circle if the two are equal. If one is negative, the value falls along that axis for ever. The curve never comes back, and it has two branches: a **hyperbola**. If one is $0$ and the other is positive, nothing changes along the axis of the $0$, and the curve is a pair of parallel lines. And if both are negative, no point at all has a positive value.

![Figure 6. Five symmetric matrices and the points where the form has the value 1, with the two eigenvalues below. The last sheet stays empty.](figs/06-en.svg)

You can often see the signs without the eigenvalues. For two rows, the **determinant** $ac-b^2$ of $\begin{pmatrix}a&b\\b&c\end{pmatrix}$ is the product of the two eigenvalues, and $a+c$ is their sum. That was in 8.2, *The Equation That Finds the Special Arrows*.

| $ac-b^2$ | Signs of the eigenvalues | Curve with a positive value |
|---|---|---|
| more than $0$, and $a+c>0$ | both positive | ellipse or circle |
| more than $0$, and $a+c<0$ | both negative | no point |
| less than $0$ | one of each | hyperbola |
| $0$, and $a+c>0$ | one positive, one $0$ | two parallel lines |

For the egg we get $5\cdot5-3^2=16$ and $5+5=10$. It is an ellipse, and Frederick could have known that before he bought the wood.

Be careful with one more thing. The matrix $A$ can also be used as a machine that moves points, and then it turns a circle into an ellipse too. That ellipse is long in the direction $(1,1)$, because the machine stretches there by $8$. Our egg is short in this direction. The first picture shows where the points go, and the second shows which points have the value $8$. The axes are the same, but where one ellipse is long, the other is short.

![Figure 7. The same matrix, used in two ways. Left: where it sends the points of the small circle, and by how much it stretches along each axis. Right: the points with the value 8, and the two half axes.](figs/07-en.svg)

The egg of stone also has a height. With $z$ for the way up from its middle, the whole egg is $5x^2+6xy+5y^2+8z^2=8$. Now $\mathbf x$ has three coordinates, the matrix has three rows, and there are three perpendicular axes, each with its own half axis $\sqrt{c/\lambda}$. The third one is $\sqrt{8/8}=1$, so the egg is $2$ hands high, as the card said. The rule does not change with the number of dimensions. For this reason it is used where nobody can draw any more. In Chapter 14 a crowd of measured flowers gets its principal axes in the same way.

## The road so far

![Figure 8. From the equation to the box. The first line of each box is the thing, and the second line is what you do with it.](figs/08-en.svg)

The box went to the museum: $4$ hands long, $2$ hands wide, $2$ hands high, and with an arrow on the lid that points from the upper left to the lower right. That is how this egg likes to lie. Oliver wrote the instructions.

::: {.verse}
**A Table and Its Shape**

| Within a table made of numbers
| An egg, or something like it, slumbers.
| Its axes are the lines that stay
| While other arrows swing away.
| The larger number, steep and proud,
| Is where less room will be allowed.
| The other number, mild and slow,
| Is where the egg has room to grow.
| But if one minus comes to sit,
| The curve runs off, no end to it.
| And if one number drops to nought,
| Two lines are left. No box is bought.
:::

In the same week the museum sent another crate. This time a plate was ordered, for soup, and again there was only a card in the straw. Alice worked out the two numbers. One was $3$, and the other had a minus sign. Frederick had already put the clay on the wheel. What does a minus sign do to a plate of soup?

## The mathematical secret

> A **quadratic form** in two variables is $ax^2+2bxy+cy^2=\mathbf x\cdot A\mathbf x$ with the symmetric matrix $A=\begin{pmatrix}a&b\\b&c\end{pmatrix}$. In $n$ variables it is $\mathbf x\cdot A\mathbf x=\mathbf x^{\mathsf T}A\mathbf x$ with a symmetric $n\times n$ matrix $A$.
>
> **Principal axes.** Let $\mathbf q_1,\dots,\mathbf q_n$ be perpendicular eigenvectors of $A$ of length $1$, with the eigenvalues $\lambda_1,\dots,\lambda_n$, and let $u_i=\mathbf q_i\cdot\mathbf x$. Then
> $$\mathbf x\cdot A\mathbf x=\lambda_1u_1^2+\dots+\lambda_nu_n^2$$
>
> **Half axes.** If all $\lambda_i>0$ and $c>0$, then the points with $\mathbf x\cdot A\mathbf x=c$ form an ellipse (for $n=2$) or an ellipsoid (for $n=3$). Its half axis along $\mathbf q_i$ is $\sqrt{c/\lambda_i}$.

$u_i$ is the coordinate of the point along the axis number $i$, so $u_1$ and $u_2$ are the $u$ and the $v$ of the tale. The $2$ in front of $b$ is the reason why you halve the number that stands before $xy$. In $\mathbf x^{\mathsf T}A\mathbf x$ the arrow stands once as a row and once as a column.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Quadratic form | A number on each point of the paper | Describe an egg, a bowl or a cost |
| Symmetric matrix of the form | Two places that share the six | Use all that we know about symmetric matrices |
| Principal axes | The paper turns, and the egg lies still | Get rid of the mixed part |
| Half axis $\sqrt{c/\lambda}$ | A steep way is a short way | Find length and width |
| Signs of the eigenvalues | A shelf with an egg, two branches and two lines | Know the kind of the curve before you draw it |

## Think about it

1. An egg has the equation $3x^2-2xy+3y^2=8$. What is its matrix, which way does it lie, and how long are its half axes?
2. What kind of curve is $x^2+6xy+y^2=1$? You need no eigenvalues.
3. The museum writes that the egg of the tale has the equation $5x^2+6xy+5y^2=32$ after all. What happens to the box?

::: {.answers}
**Answers.** 1. The matrix is $\begin{pmatrix}3&-1\\-1&3\end{pmatrix}$. It has the eigenvalue $2$ on $(1,1)$ and the eigenvalue $4$ on $(1,-1)$. The egg is long in the direction $(1,1)$, with the half axes $\sqrt{8/2}=2$ and $\sqrt{8/4}\approx1.41$. 2. A hyperbola, because $1\cdot1-3^2=-8$ is negative, so the two eigenvalues have different signs. 3. The value is four times as large, so each distance doubles. The box must be $8$ hands long and $4$ hands wide, and the egg lies in the same direction.
:::

## History notes

**How the Earth lies.** Is the Earth an ellipsoid that is flat at the poles? Newton and Huygens had said so. In 1736 the Paris Academy sent an expedition to Lapland to measure a degree of the meridian. It was led by Maupertuis, and Alexis Clairaut, who was not yet 23 when he left, was one of the group. In summer the insects attacked them, in winter they suffered from the cold, and on the way home they were shipwrecked in the Baltic Sea. The records were saved. On 20 August 1737 Maupertuis reported to the Academy that the Earth is indeed flattened. In 1743 Clairaut published the theory for it in a book on the shape of the Earth.

*Source: MacTutor, University of St Andrews, biographies of Pierre Louis Maupertuis and Alexis Clairaut.*
