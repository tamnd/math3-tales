---
title: The Bowl That Brings the Marble Home
form: 2
quote: "People walk round a plate and nod. I go straight to the place where they did not look."
by: "The soup, inspector of plates"
---

The only critic whom Frederick trusts is a marble. When a new bowl comes off the wheel, he puts the marble in somewhere near the rim and lets it go. If it comes home to the bottom, the bowl is good. If not, the bowl goes back into the clay.

The plate from the second crate was thrown exactly as the card asked. At the point $(x,y)$ its clay stands at the height

$$x^2+4xy+y^2$$

above the middle, or below it if the number is negative. Oliver tested it before the marble could. He looked along the line from left to right: heights $1$ and $4$ on both sides. He looked from front to back: again $1$ and $4$. Then he sat down behind it and poured in the soup.

| Point | Height | Seen from the middle |
|---|---|---|
| $(1,0)$ | $1$ | up |
| $(0,1)$ | $1$ | up |
| $(1,1)$ | $6$ | up |
| $(1,-1)$ | $-2$ | down |
| $(2,-2)$ | $-8$ | far down |

The soup needed no table. It found the direction $(1,-1)$ at once, ran down there and over the edge, and Oliver was sitting at that corner. How can you know that a bowl is a bowl, without pouring soup into it in every direction?

![Figure 1. Four walks from the middle of the plate. Three of them go up. The fourth goes down, and the soup needs only one.](figs/01-en.svg)

::: {.verse}
**Soup**

| The plate went up to left and right,
|     And up in front of me.
| I filled it to the brim. A sight!
|     The soup went running free.
|
| For on the slant, between the two,
|     A narrow way went down.
| The soup knew what it had to do.
|     My trousers now are brown.
|
| So test each way before you pour,
|     And not just two or three.
| One way that leads down to the floor
|     Will get there over me.
:::

## Bowl, trough and saddle

The height is a quadratic form, $\mathbf x\cdot A\mathbf x$, and in the last tale we saw that on its own axes it is $\lambda_1u^2+\lambda_2v^2$. The plate has the matrix $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ with the eigenvalues $3$ and $-1$. That is what the minus sign does: along one axis the clay goes down instead of up. The surface is called a **saddle**, because the legs of a rider hang down on both sides, and there is a rise in front and behind. The matrix of a saddle is called **indefinite**: its form has positive and negative values.

If all eigenvalues are positive, each step away from the middle goes up. Then the symmetric matrix $A$ is called **positive definite**. In one line: $\mathbf x\cdot A\mathbf x>0$ for every arrow $\mathbf x$ except the zero arrow. Between the bowl and the saddle stands the **trough**. It goes down nowhere, but it is level along one line. Its matrix is only **positive semidefinite**: the value is never negative, but it can be $0$ away from the middle.

![Figure 2. The three surfaces, with the eigenvalues of their matrices. The marble comes home only in the first one.](figs/02-en.svg)

You cannot see from the entries of a matrix which one you have. Oliver tried to, of course. All four numbers of the plate were positive, so he had expected a good one. But look at these two:

| Matrix | Its entries | Its form | What it is |
|---|---|---|---|
| $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ | all positive | $x^2+4xy+y^2$ | a saddle |
| $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ | two are negative | $x^2+y^2+(x-y)^2$ | a bowl |

The second is the matrix of the two teapots on their springs. Its form is a sum of three squares, so it cannot be negative. In the first one, the mixed part is too strong for the two squares. If $x$ and $y$ have opposite signs, it pulls the clay down more than the squares can lift it.

## Five doors

There are infinitely many directions, and nobody can walk them all. Fortunately there are five tests that need only a few numbers. Alice went through them with $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, a bowl that had passed the marble.

1. **Every direction.** Write the form as squares: $2x^2+2xy+2y^2=x^2+y^2+(x+y)^2$. This is more than $0$, except for $x=y=0$.
2. **Eigenvalues.** They are $3$ and $1$. All are positive.
3. **A matrix times its mirror image.** The three numbers under the squares of the first door are $x$, $y$ and $x+y$. A matrix $R$ with the rows $(1,0)$, $(0,1)$ and $(1,1)$ makes them out of $\mathbf x$. So the form is the square of the length of $R\mathbf x$, which is $\mathbf x\cdot R^{\mathsf T}R\,\mathbf x$, and $A=R^{\mathsf T}R$. It is $0$ only if $R\mathbf x$ is the zero arrow. For a bowl only $\mathbf x=\mathbf 0$ may be sent there, so the columns of $R$ must be independent.
4. **Corner determinants.** Cut squares from the top left corner, of size $1$, then $2$, and so on, and take the determinant of each. Here they are $2$ and $2\cdot2-1\cdot1=3$. All are positive.
5. **Pivots.** Take $x$ out by completing the square: $2\left(x+\tfrac12y\right)^2+\tfrac32y^2$. The numbers $2$ and $\tfrac32$ in front of the squares are the **pivots**, the same ones that elimination puts on the diagonal. All are positive.

![Figure 3. The five tests with the numbers of a bowl and of the soup plate. For each matrix they all give the same answer.](figs/03-en.svg)

All five doors lead into the same room, and a bowl that gets through one of them gets through the others too. The first two we know already. From the eigenvalues you can also build a matrix $R$ for the third door. On its own axes the form is $\lambda_1u^2+\lambda_2v^2$, and this is the sum of the squares of $\sqrt{\lambda_1}\,u$ and $\sqrt{\lambda_2}\,v$. Let $R$ make these two numbers. It needs the roots, so no eigenvalue may be negative.

The corners work because a part of a bowl is a bowl. If you allow only points with $y=0$, the marble must come home there too, and that is the form of the smaller square. The determinant of each such square is the product of its eigenvalues, so it must be positive.

From the corners you get to the pivots. Elimination takes a multiple of one row from a row below it, and this changes no corner determinant. At the end there are only zeros below the pivots, and each corner determinant is the product of the pivots in it: $2$, and $2\cdot\tfrac32=3$. So each pivot is one corner determinant divided by the one before it. If all corners are positive, so are all pivots, and then the form is a sum of squares with positive numbers in front. That is the first door again.

![Figure 4. The corner squares of a matrix with three rows. Their determinants are 2, 3 and 4, so this matrix is positive definite.](figs/04-en.svg)

Which door you take depends on the size. For two rows, the determinants are quickest. For a thousand rows a computer takes the pivots, because they come out of the elimination that it has to do anyway.

## Take care at zero

It seems natural that a trough passes the same tests, if you allow $0$ as well. For the eigenvalues this is right. For the corners it is wrong. Take the matrix $\begin{pmatrix}0&0\\0&-1\end{pmatrix}$. Its corner determinants are $0$ and $0$, and neither is negative. But its form is $-y^2$, and that goes down on both sides, like a roof. The first corner is $0$, and so the second one is $0$ too, whatever stands in the last place. The $-1$ stays hidden.

| Matrix | Corner determinants | Eigenvalues | What it is |
|---|---|---|---|
| $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ | $1$, $0$ | $2$, $0$ | a trough: the form is $(x+y)^2$ |
| $\begin{pmatrix}0&0\\0&-1\end{pmatrix}$ | $0$, $0$ | $0$, $-1$ | a roof: the form is $-y^2$ |

So if a zero turns up in a corner, go back to the eigenvalues.

## Why the best answer exists

A bowl can also have its lowest point somewhere else on the table. Look at one variable first. The curve $x^2-4x$ is $(x-2)^2-4$, so it is lowest at $x=2$. It has the form $\tfrac12ax^2-bx$ with $a=2$ and $b=4$, and $2$ is the solution of $ax=b$. This is always so if $a$ is positive. Go a step $h$ away from the place with $ax=b$, and the height changes by $axh-bh+\tfrac12ah^2$. The first two parts cancel. What is left is $\tfrac12ah^2$, and that goes up on both sides.

With a matrix it is the same sum. The height is $\tfrac12\,\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$. Go an arrow $\mathbf h$ away from the place with $A\mathbf x=\mathbf b$, and the height changes by

$$\mathbf h\cdot A\mathbf x-\mathbf h\cdot\mathbf b+\tfrac12\,\mathbf h\cdot A\mathbf h=\tfrac12\,\mathbf h\cdot A\mathbf h$$

For a bowl this is positive. So the lowest point is the solution of $A\mathbf x=\mathbf b$, and a marble that rolls to the bottom solves a system of equations. For $\mathbf b=(4,5)$ and Alice's matrix it comes to rest at $(1,2)$.

![Figure 5. A bowl seen from above, as a map with lines of equal height. Its lowest point (1, 2) solves the two equations.](figs/05-en.svg)

In the last chapter we looked for the best answer to equations $A\mathbf x=\mathbf b$ that contradict each other. The error was the square of the length of $A\mathbf x-\mathbf b$. Multiply it out, and the part with two $\mathbf x$ in it is $\mathbf x\cdot A^{\mathsf T}A\,\mathbf x$, the square of the length of $A\mathbf x$. By the third door this is a bowl or a trough, and never a saddle. If the columns of $A$ are independent, it is a bowl, and there is exactly one best answer.

## How quickly does it get home?

A computer that looks for a lowest point often works like a marble that cannot steer. It finds the direction that goes down most steeply from where it is, and runs along this straight line as long as the line goes down. There it stops, finds the steepest direction again, and runs on. In a nearly round bowl this is quick. In a long narrow bowl the steepest direction points across the valley and not along it, and the marble goes to and fro between the walls.

| Bowl | Eigenvalues | Steps from $(10,1)$ until it is $0.01$ from the bottom |
|---|---|---|
| $x^2+2y^2$ | $1$ and $2$ | $4$ |
| $x^2+10y^2$ | $1$ and $10$ | $35$ |

![Figure 6. The way of the marble from (10, 1) to the bottom in two bowls, seen from above. In the narrow bowl it needs many short steps.](figs/06-en.svg)

It is the ratio of the largest to the smallest eigenvalue that counts. Computers that learn go down such slopes, with millions of variables. Their surfaces are no single bowls. But near a place where the ground is level, the surface looks almost like a quadratic form. If its matrix is positive definite, the place is a lowest point of its surroundings. If it has eigenvalues of both signs, it is a saddle, and there is a way down. If one of them is $0$ and the others are positive, the matrix cannot tell, and you must look more closely.

## The road so far

![Figure 7. Five doors into one room, and what a bowl is good for.](figs/07-en.svg)

So you need not pour soup in every direction. Look at a few numbers. Alice wrote the five questions in verse on the lid of the marble's box.

::: {.verse}
**Is It a Bowl?**

| Is it a bowl? Then walk about:
| It climbs whichever way goes out.
| Is it a bowl? Its spectrum's clean:
| No nought, no minus to be seen.
| Is it a bowl? Then it is made
| Of R and R's own mirrored shade.
| Is it a bowl? Its corners, done
| In order, all give more than none.
| Is it a bowl? The pivots stand
| All positive, on every hand.
| Five doors there are, one room, one floor.
| The marble rests there. Shut the door.
:::

Oliver wrote an angry letter to the museum about the plate. The answer came by return of post. Nobody there had ever wanted to eat from it. The museum had a stone horse, and the thing was its saddle. Frederick was content, for his clay had been right. But he had kept thinking about the third door. If every bowl is made of a matrix and its mirror image, a potter would like to cast it in two halves that match. Professor Abel said that people had wanted this for ordinary numbers too, and had called it a root. How do you find something like a root for a matrix?

## The mathematical secret

> Let $A$ be a symmetric matrix of real numbers with $n$ rows. $A$ is **positive definite** if $\mathbf x\cdot A\mathbf x>0$ for all $\mathbf x\ne\mathbf 0$. Each of these statements says the same:
>
> 1. All eigenvalues of $A$ are positive.
> 2. $A=R^{\mathsf T}R$ for a matrix $R$ with independent columns.
> 3. All $n$ corner determinants, cut from the top left, are positive.
> 4. Elimination without exchanging rows gives $n$ positive pivots.
>
> $A$ is **positive semidefinite** if $\mathbf x\cdot A\mathbf x\ge0$ for all $\mathbf x$. This is so exactly when no eigenvalue is negative. $A$ is **indefinite** if the form takes positive and negative values.
>
> If $A$ is positive definite, then $\tfrac12\,\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$ has exactly one lowest point, the solution of $A\mathbf x=\mathbf b$.

$\mathbf 0$ is the zero arrow, and $\ne$ means "not equal to". The form is always $0$ at the zero arrow, so the definition has to leave it out. The four statements and the definition are the five doors. The words are for symmetric matrices only.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Positive definite | A bowl that brings the marble home | Know that there is one lowest point |
| Semidefinite | A trough with a level line | Know that the lowest point may not be the only one |
| Indefinite | A saddle, where soup runs off | Know that you can still go lower |
| The five tests | Five doors into one room | Choose the cheapest one |
| Lowest point of a bowl | A marble at rest at $A\mathbf x=\mathbf b$ | Turn equations into a way down |
| Ratio of the eigenvalues | A round bowl and a narrow bowl | Guess how long the way down takes |

## Think about it

1. Which of the matrices $\begin{pmatrix}4&6\\6&8\end{pmatrix}$ and $\begin{pmatrix}1&2\\2&5\end{pmatrix}$ belongs to a bowl?
2. The number at the top left of a symmetric matrix is $-3$. Can the matrix be positive definite?
3. A computer is at a place where the ground is level. The matrix of the surface there has the eigenvalues $7$, $2$ and $-0.1$. Has it arrived?

::: {.answers}
**Answers.** 1. The second one. Its corner determinants are $1$ and $5-4=1$. For the first one they are $4$ and $32-36=-4$, so it is a saddle. In the direction $(-3,2)$ it goes down to $-4$. 2. No. This number is the height at $(1,0,\dots,0)$, and there the surface is already below the middle. 3. No. In the direction of the third eigenvector the ground falls, though very gently. It is a saddle.
:::

## History notes

**Stuck on a saddle.** A computer that learns goes downhill on a surface with very many dimensions. For a long time many people were afraid that it would get caught in a small hollow, high above the lowest place. In 2014 Yann Dauphin and five other authors wrote that something else is a deeper difficulty: saddle points, which are very numerous in high dimensions. The ground around them is almost level and high, and this can slow the learning down a great deal. It can also give the false impression that a hollow has been reached. They proposed a method that leaves saddles quickly.

*Source: Y. Dauphin and others, "Identifying and attacking the saddle point problem in high-dimensional non-convex optimization", 2014, arXiv:1406.2572, summary.*
