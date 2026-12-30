---
title: Arrows That Need No Imaginary Numbers
form: 2
---

Frederick the potter had not spoken since a Tuesday, and nobody could say of which year. He was a large grey man, and he was not angry with anybody. He had only noticed that clay listens better to hands than to words, and had decided to treat people in the same way. If something had to be said, he wrote it on a slip of paper.

In his pottery the shelves went up to the ceiling, and on every shelf stood bowls, eggs of stone and jars with lids. Alice and Oliver had come with a question about a matrix. Frederick read it, thought about it, and took them to a rail by the window. On the rail stood two small carts, and on each cart stood a teapot, one brown and one blue. The glaze on them was still wet. If the teapots touched, they would stick together for life. So Frederick had put a spring between the carts, and a spring from each cart to the wall on its side.

![Figure 1. Two carts and three equal springs. Nothing is stretched while both teapots stand on their marks.](figs/01-en.svg)

Oliver pushed the brown teapot one step to the right, to see what would happen. The blue teapot moved as well, although nobody had touched it. Then he pushed the blue one, and the brown one moved. Frederick wrote a slip and laid it on the rail: "Which push gets a straight answer?"

## What the springs answer

To find an answer you need numbers. Alice held both carts still with her hands, moved them by whole steps, and felt how hard each hand had to push. A spring that is one step too long or too short pushes with a strength of $1$. To the right counts as plus, and to the left counts as minus.

First she moved only the brown teapot, one step to the right. The left spring was now too long and the middle spring was too short. Both wanted the brown teapot to go back, so that hand had to push with $2$. The middle spring also pressed on the blue teapot. To keep it on its mark, the other hand had to push it to the left, with $-1$.

Then she moved only the blue teapot, and got the same numbers the other way round: $-1$ for the brown one and $2$ for the blue one. The two answers are the two columns of a matrix:

$$K=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$$

If the brown teapot moves $x_1$ steps and the blue one $x_2$ steps, Alice's hands need the two forces $K\mathbf x$, with $\mathbf x=(x_1,x_2)$. We call them the answer to the push. The springs themselves pull just as hard, the other way.

Oliver had expected something else. The brown teapot was the one that had been pushed, so surely it did more to the blue one than the blue one did to it. But look at the two numbers $-1$. Both of them come from the spring in the middle, and a spring has two ends and no favourite. It presses on the left teapot exactly as hard as on the right one.

## The same numbers on both sides

The numbers $2$ and $2$ lie on the **diagonal** of $K$, the line from the top left corner to the bottom right corner. Fold the matrix along this line, and each number falls on an equal number. In signs: $a_{ij}=a_{ji}$, where $a_{ij}$ is the number in row $i$ and column $j$. A square matrix like this is called **symmetric**.

![Figure 2. Left: the matrix of the springs. Middle: a symmetric matrix of size 3 × 3, where cells of one colour are equal. Right: a matrix that is not symmetric.](figs/02-en.svg)

There is a shorter way to say it. Write the rows of $A$ as columns, and you get the **transpose** $A^{\mathsf T}$. The matrix is symmetric if nothing changes: $A^{\mathsf T}=A$.

A matrix is symmetric when it describes something that is the same in both directions. That is not so rare:

| The number for a pair | Why it is the same both ways |
|---|---|
| Force between two carts | A spring acts on both its ends equally |
| Distance between two towns | The road back is as long as the road there |
| Dot product of two columns | $\mathbf a\cdot\mathbf b=\mathbf b\cdot\mathbf a$ |
| How much one cook owes another | It is not the same, so this matrix is not symmetric |

The third line answers the question that Alice had brought. In the last chapter the best answer came from the matrix $A^{\mathsf T}A$. Its number in row $i$ and column $j$ is the dot product of column $i$ and column $j$ of $A$. A dot product does not ask which arrow came first, so $A^{\mathsf T}A$ is always symmetric.

## The pushes that get a straight answer

Now for Frederick's slip. A push is an arrow $(x_1,x_2)$, and so is its answer. The answer is straight if it lies on the same line as the push.

| Push | Answer | Same line? |
|---|---|---|
| $(1,0)$ | $(2,-1)$ | no |
| $(0,1)$ | $(-1,2)$ | no |
| $(2,1)$ | $(3,0)$ | no |
| $(1,1)$ | $(1,1)$ | yes, $1$ times the push |
| $(1,-1)$ | $(3,-3)$ | yes, $3$ times the push |

![Figure 3. A push that gets a crooked answer, and the two that get a straight one. Orange arrows are the steps, and blue arrows are the forces of the hands that hold the carts there.](figs/03-en.svg)

If both teapots go one step to the right, the middle spring keeps its length and does nothing. Each cart feels only the spring to its wall. If they go one step towards each other, the middle spring is shorter by two steps, and each cart feels $2$ from it and $1$ from its wall.

A direction with a straight answer is an **eigenvector** of the matrix, and the number that multiplies it is the **eigenvalue**. So $K$ has the eigenvector $(1,1)$ with the eigenvalue $1$, and the eigenvector $(1,-1)$ with the eigenvalue $3$. Alice drew them both on one sheet, together with other pushes, and noticed that the two lines cross at a right angle.

![Figure 4. Each orange arrow is a push, and the blue arrow is the direction of its answer. Only on the two dashed lines do they agree, and these lines are perpendicular.](figs/04-en.svg)

The teapots, for their part, saw it like this:

::: {.verse}
**The Brown One and the Blue One**

| "You pushed me!" cried the teapot Brown.
|     "You pushed me back!" said Blue.
| "As hard as you?" "As hard as me.
|     A spring takes care of two."
|
| "Let's both go right," said Brown to Blue,
|     And neither went ahead.
| The spring between them did not stretch.
|     It might have been in bed.
|
| "Let's go apart," said Blue to Brown.
|     They did, by one step each.
| The spring between them, pulled by two,
|     Let out a dreadful screech.
:::

## The machine that has no such line

Oliver did not trust the right angle, or the two whole numbers. He had once met a machine that turns each arrow by a quarter turn:

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

It gives no straight answer to anybody. Its eigenvalues are $i$ and $-i$, and $i$ is the imaginary number whose square is $-1$. With two teapots everything had gone well. With fifty teapots and springs of all kinds, might an $i$ not get in somewhere?

![Figure 5. The quarter turn sends each arrow off at a right angle, so no arrow keeps its line. The springs keep two lines.](figs/05-en.svg)

For springs this would be bad news. When the hands let go, the eigenvalues decide how the carts swing. An eigenvalue with an $i$ in it would mean a motion that swings wider and wider by itself, until the teapots are on the floor. Frederick has fifty teapots. He would like to know this before and not after.

Professor Abel took the cover off his pen. "Fifty is too many to test," he said. "We need a reason that does not count teapots."

## A matrix that may change sides

The reason is one small rule. Take two arrows $\mathbf x$ and $\mathbf y$. Let the matrix work on $\mathbf x$, and take the dot product with $\mathbf y$. Or let it work on $\mathbf y$, and take the dot product with $\mathbf x$. If $A$ is symmetric, you get the same number:

$$(A\mathbf x)\cdot\mathbf y=\mathbf x\cdot(A\mathbf y)$$

![Figure 6. The same two arrows, multiplied twice. For the springs both ways give 3. For a matrix that is not symmetric they give 14 and 9.](figs/06-en.svg)

It is true because of the fold. Multiply everything out, and the left side is the sum of all pieces $a_{ij}x_jy_i$. On the right side the same two numbers $x_j$ and $y_i$ meet the number $a_{ji}$. In a symmetric matrix these are equal, piece by piece. If only one pair of numbers in the matrix is not equal, take the two arrows of length $1$ on the axes $i$ and $j$ of that pair. They pick out exactly these two numbers, and the rule fails. So this rule belongs to the symmetric matrices, and to no others.

## Why no i can get in

Suppose that there is an eigenvalue $\lambda$ with an $i$ in it, and an eigenvector $\mathbf v$ with it: $A\mathbf v=\lambda\mathbf v$. Now write $-i$ in place of each $i$. This gives the **conjugate**, marked with a bar, which is the mirror image of a number across the line of the ordinary numbers, which are called real. The matrix has no $i$, so it does not change, and we get $A\bar{\mathbf v}=\bar\lambda\bar{\mathbf v}$.

![Figure 7. A number and its mirror image. They can only be equal on the line of the real numbers.](figs/07-en.svg)

Let the matrix stand between $\bar{\mathbf v}$ and $\mathbf v$ and use the rule. If it works on $\mathbf v$, the result is $\lambda\,(\bar{\mathbf v}\cdot\mathbf v)$. If it works on $\bar{\mathbf v}$, the result is $\bar\lambda\,(\bar{\mathbf v}\cdot\mathbf v)$. These are one and the same number, so

$$\lambda\,(\bar{\mathbf v}\cdot\mathbf v)=\bar\lambda\,(\bar{\mathbf v}\cdot\mathbf v)$$

The number in the brackets is not $0$. It is a sum of products such as $(2-3i)(2+3i)=2^2+3^2=13$, one for each entry of $\mathbf v$. None of them is negative, and at least one is more than $0$. So we may divide by the sum, and $\lambda=\bar\lambda$. The eigenvalue is its own mirror image, and that happens only to a real number.

**All eigenvalues of a symmetric matrix of real numbers are real.** Nobody had to count the teapots.

## Why the corner is square

The right angle comes from the same rule. Let $\mathbf u$ and $\mathbf v$ be two eigenvectors with the eigenvalues $\lambda$ and $\mu$. Put the matrix between them. On one side it turns into $\lambda$, and on the other side it turns into $\mu$:

$$\lambda\,(\mathbf u\cdot\mathbf v)=\mu\,(\mathbf u\cdot\mathbf v)$$

If $\lambda$ and $\mu$ are different, this is possible only for $\mathbf u\cdot\mathbf v=0$. **Eigenvectors with different eigenvalues are perpendicular.** The word "different" is necessary here. If the two numbers are equal, the line above says nothing, and the next tale has to look at that case.

Oliver now had a rule and wanted to use it backwards. If the eigenvalues are real, he said, the matrix must be symmetric. But take $B=\begin{pmatrix}2&1\\0&1\end{pmatrix}$. Its eigenvalues are $2$ and $1$, as real as teapots, and it is not symmetric. What it has lost is the right angle.

![Figure 8. The matrix B has two real eigenvalues, but its lines cross at 45 degrees. Real numbers are not enough to make a matrix symmetric.](figs/08-en.svg)

| Matrix | Eigenvalues | Angle between the lines |
|---|---|---|
| $K$, symmetric | $1$ and $3$ | a right angle |
| $B$, not symmetric | $1$ and $2$ | 45 degrees |
| $R$, the quarter turn | $-i$ and $i$ | there are no lines |

## The road so far

![Figure 9. One rule gives both results. The first line of each box is the thing, and the second line is what we know about it.](figs/09-en.svg)

Oliver wrote to Frederick on one of his own slips. The pushes with a straight answer are $(1,1)$ and $(1,-1)$. With fifty teapots the numbers will still be real, and pushes with different numbers will still be perpendicular. No $i$ will ever swing a teapot off the rail. On the back of the slip stood this:

::: {.verse}
**The Fold**

| Along the middle fold the square,
| And every number finds its pair.
| So let it work on this, or that:
| The products match, and that is that.
| Each special number, as you pass
| It slowly by the looking-glass,
| Sees just itself, and so is real:
| No i slips through it, like an eel.
| And if two special numbers fight,
| The lines they live on cross at right
| Angles, with nothing in between.
| It is the neatest house I've seen.
:::

Frederick read both sides, folded the slip along its diagonal, and put it in his apron. Then he took his hands off the carts. The two teapots set off, forwards and backwards, sometimes together and sometimes not, in a way that nobody could follow. What are they doing when nobody holds them? That is the next tale.

## The mathematical secret

> Let $A$ be a square matrix of real numbers. $A$ is **symmetric** if $A^{\mathsf T}=A$, which means $a_{ij}=a_{ji}$ for all $i$ and $j$.
>
> **The rule of the two sides.** $A$ is symmetric exactly when $(A\mathbf x)\cdot\mathbf y=\mathbf x\cdot(A\mathbf y)$ for all $\mathbf x$ and $\mathbf y$.
>
> **Real eigenvalues.** If $A$ is symmetric, each eigenvalue of $A$ is a real number, and it has a real eigenvector.
>
> **Right angles.** If $A$ is symmetric, $A\mathbf u=\lambda\mathbf u$, $A\mathbf v=\mu\mathbf v$ and $\lambda\ne\mu$, then $\mathbf u\cdot\mathbf v=0$.

The letters $\lambda$ and $\mu$ are the Greek letters lambda and mu, and here they stand for eigenvalues. "Exactly when" means that each side follows from the other. The other two statements go in one direction only. They need both conditions, real numbers in the matrix and symmetry: the quarter turn has real numbers, but it is not symmetric.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Symmetric matrix | A square that is folded along its diagonal | Describe an effect that is the same both ways |
| Eigenvector of the springs | Two teapots that step together | Find the pushes with a straight answer |
| The rule of the two sides | A matrix between two arrows | Prove both theorems |
| Real eigenvalues | A number that meets itself in the mirror | Know that no motion grows by itself with an $i$ |
| Perpendicular eigenvectors | Two lines with a square corner | Get axes that do not disturb each other |

## Think about it

1. A table shows how many letters each of five friends wrote to each other friend last year. When is this matrix symmetric?
2. Without a calculation: can the matrix $\begin{pmatrix}1&4\\4&1\end{pmatrix}$ have the eigenvector $(1,1)$ with the eigenvalue $5$ and the eigenvector $(1,0)$ with another eigenvalue?
3. A matrix has the real eigenvalues $1$ and $2$, and its two lines cross at $45$ degrees. What do you know about the matrix?

::: {.answers}
**Answers.** 1. Only if each pair of friends wrote equally many letters to each other. The table counts something that has a direction, so there is no reason why it must be symmetric. 2. No. The matrix is symmetric, so eigenvectors with different eigenvalues are perpendicular, and $(1,1)\cdot(1,0)=1$. The second eigenvector is $(1,-1)$, with the eigenvalue $-3$. 3. It is not symmetric. If it were, two different eigenvalues would give a right angle.
:::

## History notes

**Would the planets stay?** The planets pull on each other, as the teapots do through their spring, and slowly change each other's paths. Lagrange studied this with an equation whose solutions are what we now call eigenvalues. For the planets in his calculation, the numbers came out real and unequal. But he only knew the masses of the planets approximately. He wrote in 1784 that with other values "perhaps equal or imaginary roots might occur". That was Oliver's worry about the fifty teapots. In 1829, Cauchy published what is, seen from today, the first general proof that the eigenvalues of a symmetric matrix are real. He was thinking of the axes of curves and surfaces, and he saw that it was the equation of the planets.

*Source: F. Brechenmacher, article arXiv:0712.2566, which quotes Lagrange in the translation of T. Hawkins.*
