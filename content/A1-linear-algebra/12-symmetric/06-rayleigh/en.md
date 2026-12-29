---
title: The Search for the Strongest Direction
form: 2
---

All twenty-four arrows said that they had won. Alice had painted them on a round sheet of clay, from the middle to the rim, like the hours of a clock with too much time. Then Frederick took hold of the sheet and pulled. It became an oval. Every point $\mathbf x$ went to $A\mathbf x$, with the matrix

$$A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$$

and each arrow became longer and thought that it was the strongest. Some were certainly long. Others had been turned to the side, and were proud of that.

![Figure 1. The sheet before and after the pull. The orange and the blue arrows have stayed on their lines. All the others have been turned.](figs/01-en.svg)

::: {.verse}
**The Arrows' Quarrel**

| "I won!" said the arrow that pointed to noon.
|     "I won!" said the arrow at seven.
| "We won!" came a cry from the rest, very soon,
|     And the loudest of all was eleven.
|
| "I'm longest!" "But you were the longest before!"
|     "I moved the most!" "You only tilted!"
| They argued till nobody knew any more
|     Which arrow was straight and which wilted.
|
| "First settle," said Alice, "what winning should mean,
|     And then we can measure and know it."
| It grew very quiet where shouting had been,
|     For nobody wanted to show it.
:::

An eigenvector would settle it, and the eigenvalues can be calculated. But for a matrix with a million rows, that is a great deal of work for one winner. Can you find the strongest direction by a contest?

## The rule of the contest

Oliver was made the judge, and he needed one number for each arrow. The length after the pull will not do. An arrow that is pushed sideways gets longer too, and it is not stronger in its own direction for that. So he counts only how far the arrow has come along its own line. For this he takes the shadow of $A\mathbf x$ on the line of $\mathbf x$, and the dot product $\mathbf x\cdot A\mathbf x$ gives it.

One arrow came to the start in a tall pointed hat. It was twice as long as the others, and its number was four times as large: $12$ and not $3$. That is no strength, only hat. So the judge divides by the square of the length, which is $\mathbf x\cdot\mathbf x$:

$$R(\mathbf x)=\frac{\mathbf x\cdot A\mathbf x}{\mathbf x\cdot\mathbf x}$$

This is called the **Rayleigh quotient**. It depends on the direction only. If $\mathbf x$ is an eigenvector, then $A\mathbf x=\lambda\mathbf x$, and the score is exactly its eigenvalue $\lambda$.

![Figure 2. How the judge measures. The arrow (1, 0) goes to (3, 1). Only the part along its own line counts, and that is 3.](figs/02-en.svg)

## A tie that was none

Oliver tried the arrow to the right and got $3$. He tried the arrow to the top and got $3$ again. These are the two numbers on the diagonal of $A$. So he declared a tie, and wanted to go to lunch. All the arrows between the two began to shout.

| Arrow | $\mathbf x\cdot A\mathbf x$ | $\mathbf x\cdot\mathbf x$ | Score $R$ |
|---|---|---|---|
| $(1,0)$ | $3$ | $1$ | $3$ |
| $(1,1)$ | $8$ | $2$ | $4$ |
| $(0,1)$ | $3$ | $1$ | $3$ |
| $(1,-1)$ | $4$ | $2$ | $2$ |

![Figure 3. The scores of all directions, once round the clock face. There are two tops at 4 and two bottoms at 2.](figs/03-en.svg)

Between two equal scores there was the best one, and on the other side the worst. The figure also shows two winners. They stand back to back, at $45$ and at $225$ degrees. An arrow and its opposite lie on the same line, so they always have the same score. The winner is a line and not an arrow.

## Why an eigenvector must win

The winner $(1,1)$ is an eigenvector, and so is the loser $(1,-1)$. This is no chance. Suppose that the pull takes an arrow to one side of its own line. Then turn the arrow a little towards that side. The line on which you measure now lies better, and because the matrix is symmetric, the pull along it gains the same amount once more. So the arrow was not yet the best. Only an arrow that is not taken to either side cannot be improved in this way, and such an arrow is an eigenvector.

You can also see it from the shadows. A symmetric matrix has perpendicular eigenvectors. Let an arrow of length $1$ have the shadows $u$ and $v$ on them. Then $u^2+v^2=1$ by Pythagoras, and the score is

$$R=\lambda_1u^2+\lambda_2v^2$$

So $u^2$ and $v^2$ are two shares that make a whole, and the score is an average of the two eigenvalues with these shares. An average is never above the largest number or below the smallest one. Here every score lies between $2$ and $4$.

![Figure 4. Four arrows and their shares. The more an arrow has of the first eigenvector, the nearer its score comes to 4.](figs/04-en.svg)

This is useful even without any contest. The numbers on the diagonal of $A$ are the scores of the arrows along the axes. So each of them lies between the smallest and the largest eigenvalue, and you see that at a glance.

## A little beside the top

How exactly must you hit the winner? Oliver pointed with his thumb, and Professor Abel measured how far he was off.

| Degrees beside the winner | Score | What is missing from $4$ |
|---|---|---|
| $0$ | $4$ | $0$ |
| $5$ | $3.985$ | $0.015$ |
| $10$ | $3.940$ | $0.060$ |
| $20$ | $3.766$ | $0.234$ |

Twice as far off costs about four times as much. The error in the score goes like the square of the error in the direction, because a top is flat where it is highest. So a rough direction already gives a good eigenvalue.

Engineers live on this. Take three carts in a row between two walls, with a spring in each gap. The matrix is the one with the corner determinants $2$, $3$ and $4$. When the carts swing, the smallest eigenvalue belongs to the slowest swing. What does this swing look like? Nobody has to know exactly. Guess how far each cart goes, and calculate the score:

| Guess for the three carts | Score |
|---|---|
| $(1,1,1)$: all go equally far | $2/3\approx0.667$ |
| $(2,3,2)$: the middle one goes further | $10/17\approx0.588$ |
| the exact swing $(1,\sqrt2,1)$ | $2-\sqrt2\approx0.586$ |

![Figure 5. Three guesses for the slowest swing. The height of an arrow shows how far the cart goes, to the right. Each guess gives a number that is not below the true one.](figs/05-en.svg)

The second guess is a guess for children, and it is off by less than one part in two hundred. And you always know on which side the error is. No score can be below the smallest eigenvalue, so the smaller of two guesses is the better one. In the same way you can estimate how slowly a bridge will swing before it is built.

## Who is second?

The arrow next to the winner had $3.9$ and wanted the silver medal. The judge refused. It had this number only because it stood so near to the winner. The second place goes to the best arrow among those at a **right angle** to the winner. On our sheet only the line of $(1,-1)$ is left, with $2$. In space there is a whole circle of arrows perpendicular to the first, and the contest begins again on it. Its winner is the second eigenvector. The third one is then perpendicular to both.

There is a second way to all the axes. Do not look for a direction, but turn the matrix itself. Choose two axes and turn them, just as we turned the paper under the egg, until their mixed number is $0$. Then choose the next two. This is the **Jacobi method**.

![Figure 6. Two turns for a matrix with three rows. The sum of the squares of the orange numbers goes from 6 to 4 to 0, and the eigenvalues 4, 1 and 1 remain on the diagonal.](figs/06-en.svg)

Two turns were enough here. In general a zero can be spoiled by a later turn. But each turn makes the sum of the squares of all mixed numbers smaller, and after some rounds nothing worth mentioning is left.

## The contest needs a fair sheet

Oliver wanted to use his rule everywhere, and tried it on $\begin{pmatrix}1&4\\0&1\end{pmatrix}$. Its only eigenvalue is $1$. But the arrow $(1,1)$ wins there with the score $3$, and it goes to $(5,1)$, far off its own line. Why can it not do better by turning towards $(5,1)$? In the score the arrow stands twice, once as the line on which you measure, and once as the arrow that is pulled. For a symmetric matrix both gain the same when you turn. Here the one gains exactly what the other loses. So the argument needs a symmetric matrix, and without it a winner need not be an eigenvector.

![Figure 7. Left: the winner of a symmetric matrix keeps its line. Right: a matrix that is not symmetric. The arrow with the best score has been turned.](figs/07-en.svg)

## The road so far

![Figure 8. From the rule of the contest to all the axes.](figs/08-en.svg)

The strongest direction can be found by asking, then, and you need not even ask exactly. Alice painted the result on the back of the sheet, where no arrow could read it.

::: {.verse}
**The Winner**

| The winner does not turn aside.
| He takes the pull along his stride.
| All others, when the pull is done,
| Have leaned a little to that one.
| And if you miss him by a hair,
| The number scarcely is aware.
| Who's second? None of those nearby:
| They shine because he's standing by.
| Look square across. There, on his own,
| The second has a different tone.
:::

The clay went into the fire, and with it the twenty-four arrows, who were at last all equally hard. On the table there remained two keys, a piece of string, an egg box and the marble. Frederick pushed them over to Alice and Oliver and went to wash his hands. In this chapter they had calculated a great deal. What can you find out about axes with two keys and a piece of string?

## The mathematical secret

> Let $A$ be a symmetric $n\times n$ matrix of real numbers with the eigenvalues $\lambda_1\ge\lambda_2\ge\dots\ge\lambda_n$ and perpendicular eigenvectors $\mathbf q_1,\dots,\mathbf q_n$ of length $1$. For $\mathbf x\ne\mathbf 0$ the **Rayleigh quotient** is
> $$R(\mathbf x)=\frac{\mathbf x\cdot A\mathbf x}{\mathbf x\cdot\mathbf x}$$
>
> 1. If $\mathbf x$ has length $1$ and $u_i=\mathbf q_i\cdot\mathbf x$, then $R(\mathbf x)=\lambda_1u_1^2+\dots+\lambda_nu_n^2$ with $u_1^2+\dots+u_n^2=1$.
> 2. So $\lambda_n\le R(\mathbf x)\le\lambda_1$. The largest value is $R(\mathbf q_1)=\lambda_1$, and the smallest is $R(\mathbf q_n)=\lambda_n$.
> 3. Among all $\mathbf x$ perpendicular to $\mathbf q_1$ the largest value is $\lambda_2$, and so on.
> 4. If $\mathbf x$ is at the small angle $\varepsilon$ from an eigenvector $\mathbf q_i$, then $R(\mathbf x)$ differs from $\lambda_i$ by at most $(\lambda_1-\lambda_n)\sin^2\varepsilon$.

The sign $\ge$ means "at least as large as", and the eigenvalues are put in order from the largest to the smallest. The letter $\varepsilon$ stands for a small angle. Its sine is squared, and that is the flat top.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rayleigh quotient | How far along your own line, without the hat | Give each direction one number |
| Average with shares | A bar in two colours that make a whole | Know that no score leaves the eigenvalues |
| The winner is an eigenvector | An arrow that is not taken to either side | Find the largest eigenvalue by a search |
| Flat top | A rough thumb and a good number | Estimate an eigenvalue from a guess |
| Second place | Square across from the winner | Find the other axes one by one |
| Jacobi method | The matrix is turned until the mixed numbers are gone | Find all axes at once |

## Think about it

1. For $\begin{pmatrix}5&2\\2&2\end{pmatrix}$, calculate the scores of $(1,0)$, $(1,1)$ and $(2,1)$. One of them is the winner. How do you know?
2. A symmetric matrix has $7$, $1$ and $4$ on its diagonal. What do you know about its largest and its smallest eigenvalue?
3. Two engineers estimate the slowest swing of the same bridge from two guesses, and get the scores $0.52$ and $0.49$. Which one do you believe?

::: {.answers}
**Answers.** 1. The scores are $5$, $11/2=5.5$ and $30/5=6$. The arrow $(2,1)$ goes to $(12,6)$, which is $6$ times $(2,1)$. So it is an eigenvector with the eigenvalue $6$. The other eigenvalue is $5+2-6=1$, so $6$ is the largest. 2. The largest is at least $7$, and the smallest is at most $1$. 3. The one with $0.49$. Both numbers are too large, or exactly right, so the smaller one is nearer to the truth.
:::

## History notes

**A guess that is good enough.** John William Strutt, later Lord Rayleigh, began his book on sound during a voyage on the Nile in the winter of 1872 to 1873. The first volume came out in 1877. In it he calculates how long a swing takes, from a shape that he only assumes. He says that the result differs from the truth only by quantities that depend on the squares of the errors in the shape. He also says that it lies between the longest and the shortest swing that the body has by nature. In 1904 he got the Nobel Prize, for the discovery of the gas argon.

*Source: J. W. Strutt, Baron Rayleigh, "The Theory of Sound", volume 1, 1877, sections 88 and 89, and MacTutor, University of St Andrews, biography of Lord Rayleigh.*
