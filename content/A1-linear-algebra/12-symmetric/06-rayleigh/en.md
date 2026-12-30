---
title: The Search for the Strongest Direction
form: 2
quote: "I went in pointing at my breakfast. After five rounds I was pointing where everybody points after five rounds."
by: "An arrow, out of breath"
---

All twenty-four arrows said that they had won. Alice had painted them on a round sheet of clay, from the middle to the rim, like the hours on the dial of a clock that shows all twenty-four. Then Frederick took hold of the sheet and pulled. It became an oval. Every point $\mathbf x$ went to $A\mathbf x$, with the matrix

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
| "I'm long now!" "You leaned to the side to get long!"
|     "I moved!" "Yes, but out of the way!"
| They argued till nobody knew right from wrong,
|     And they kept at it most of the day.
|
| "First settle," said Alice, "what winning should mean,
|     And then we can measure and know it."
| It grew very quiet where shouting had been,
|     For nobody wanted to show it.
:::

An eigenvector would settle it, and the eigenvalues can be calculated. But for a matrix with a million rows, that is a great deal of work for one winner. Can you find the strongest direction by a contest?

## The rule of the contest

Oliver was made the judge, and he needed one number for each arrow. The length after the pull will not do. An arrow that is pushed sideways gets longer too, and it is not stronger in its own direction for that. So he counts only how far the arrow has come along its own line. For this he takes the shadow of $A\mathbf x$ on the line of $\mathbf x$. All his arrows have the length $1$, and then the dot product $\mathbf x\cdot A\mathbf x$ is the length of this shadow. If the arrow is thrown back over the middle, the number is negative.

One arrow came to the start in a tall pointed hat. It was twice as long as the others, and its number was four times as large: $12$ and not $3$. The arrow stands twice in the dot product, so the hat counts twice. For this reason the judge divides by the square of the length, which is $\mathbf x\cdot\mathbf x$:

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

Between two equal scores there was the best one, and on the other side the worst. The figure also shows two winners. They stand back to back, at $45$ and at $225$ degrees. An arrow and its opposite lie on the same line, so they always have the same score, and they win together.

## Why an eigenvector must win

The winner $(1,1)$ is an eigenvector, and so is the loser $(1,-1)$. This is no chance. A symmetric matrix has perpendicular eigenvectors. Let an arrow of length $1$ have the shadows $u$ and $v$ on them. Then $u^2+v^2=1$ by Pythagoras. The pull makes the shadows $\lambda_1u$ and $\lambda_2v$, and the dot product of the arrow before and after is

$$R=\lambda_1u^2+\lambda_2v^2$$

So $u^2$ and $v^2$ are two shares that make a whole, and the score is an average of the two eigenvalues with these shares. An average is never above the largest number or below the smallest one. Here every score lies between $2$ and $4$. Only an arrow that has its whole share on the first eigenvector gets the $4$.

![Figure 4. Four arrows and their shares. The more an arrow has of the first eigenvector, the nearer its score comes to 4.](figs/04-en.svg)

This is useful even without any contest. The numbers on the diagonal of $A$ are the scores of the arrows along the axes. So each of them lies between the smallest and the largest eigenvalue, and you see that at a glance.

But take care with minus signs. If the eigenvalues are $2$ and $-5$, the contest is won by $2$. The other arrow becomes longer, but it is thrown backwards, and so it comes last with $-5$. The contest finds the largest and the smallest eigenvalue, and not the arrow that grows most.

## The search

With a million rows, nobody can try all directions. But the pull itself shows where to go. The arrow $(1,0)$ came to $(3,1)$, a little nearer to the winner. So let $(3,1)$ start next, and then the arrow to which $(3,1)$ goes, and so on:

| Arrow | goes to | Score |
|---|---|---|
| $(1,0)$ | $(3,1)$ | $3$ |
| $(3,1)$ | $(10,6)$ | $3.6$ |
| $(10,6)$ | $(36,28)$ | $3.88$ |
| $(36,28)$ | $(136,120)$ | $3.97$ |

This is the power method from *The Arrow That Wins after a Thousand Times*. Each round costs one product of the matrix with an arrow, and that can be done with a million rows too. If no eigenvalue is negative, the score never goes down from round to round, and unless the first arrow is perpendicular to the winner, it comes as near to the largest eigenvalue as you like. The Rayleigh quotient tells the computer how good its arrow is already.

## A little beside the top

How exactly must you hit the winner? Oliver pointed with his thumb, and Professor Abel measured how far he was off.

| Degrees beside the winner | Score | What is missing from $4$ |
|---|---|---|
| $0$ | $4$ | $0$ |
| $5$ | $3.985$ | $0.015$ |
| $10$ | $3.940$ | $0.060$ |
| $20$ | $3.766$ | $0.234$ |

Twice as far off costs about four times as much. The error in the score goes like the square of the error in the direction, because a top is flat where it is highest. So a rough direction already gives a good eigenvalue.

Engineers use this every day. Take three equal carts in a row between two walls, with an equal spring in each gap. You have met their matrix among the bowls:

$$\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}$$

When the carts swing, the smallest eigenvalue belongs to the slowest swing. What does this swing look like? Nobody has to know exactly. Guess how far each cart goes, and calculate the score:

| Guess for the three carts | Score |
|---|---|
| $(1,1,1)$: all go equally far | $2/3\approx0.667$ |
| $(2,3,2)$: the middle one goes further | $10/17\approx0.588$ |
| the exact swing $(1,\sqrt2,1)$ | $2-\sqrt2\approx0.586$ |

![Figure 5. Three guesses for the slowest swing. The white boxes are the places of rest, and each arrow shows how far its cart goes to the right. No score is below that of the exact swing.](figs/05-en.svg)

A child could make the second guess, and it is off by less than one part in two hundred. And you always know on which side the error is. No score can be below the smallest eigenvalue, so the smaller of two guesses is the better one. In the same way you can estimate how slowly a bridge will swing before it is built.

## Who is second?

The arrow next to the winner had $3.9$ and wanted the silver medal. The judge refused. It had this number only because it stood so near to the winner. The second place goes to the best arrow among those at a **right angle** to the winner. On our sheet only the line of $(1,-1)$ is left, with $2$. In space there is a whole circle of arrows perpendicular to the first, and the contest begins again on it. Its winner is the second eigenvector. The third one is then perpendicular to both.

There is a second way to all the axes. Do not look for a direction, but turn the matrix itself. Choose two axes and turn them, just as we turned the paper under the egg, until their mixed number is $0$. Then choose the next two. This is the **Jacobi method**.

Here is an example with $2$ on the diagonal and $1$ everywhere else. For the axes $1$ and $2$ we need the small matrix $\begin{pmatrix}2&1\\1&2\end{pmatrix}$. Its own axes are $(1,1)$ and $(1,-1)$, with $3$ and $1$. So we turn by $45$ degrees, and its mixed number is gone. The two numbers $1$ and $1$ beside it are measured along the new axes too: they become $(1+1)/\sqrt2=\sqrt2$ and $(1-1)/\sqrt2=0$. Now the axes $1$ and $3$ have the small matrix $\begin{pmatrix}3&\sqrt2\\\sqrt2&2\end{pmatrix}$. Its eigenvalues add up to $5$, and their product is $3\cdot2-2=4$. So they are $4$ and $1$.

![Figure 6. Two turns for a matrix with three rows. The sum of the squares of the orange numbers goes from 6 to 4 to 0, and the eigenvalues 4, 1 and 1 remain on the diagonal.](figs/06-en.svg)

Two turns were enough here. In general a zero can be spoiled by a later turn. But each turn makes the sum of the squares of all mixed numbers smaller, and after some rounds nothing worth mentioning is left.

## When the contest is not fair

Oliver wanted to use his rule everywhere, and tried it on $\begin{pmatrix}1&4\\0&1\end{pmatrix}$. Its only eigenvalue is $1$. But the arrow $(1,1)$ wins there with the score $3$, and it goes to $(5,1)$, far off its own line. How can that be? For an arrow $(x,y)$ this matrix gives $\mathbf x\cdot A\mathbf x=x^2+4xy+y^2$. But the symmetric matrix $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ gives exactly the same expression. The judge cannot tell the two apart. He finds the best arrow of the symmetric one, which has the eigenvalue $3$ on $(1,1)$. So without symmetry the winner of the contest need not be an eigenvector.

![Figure 7. Left: the winner of a symmetric matrix keeps its line. Right: a matrix that is not symmetric. The arrow with the best score has been turned.](figs/07-en.svg)

## The road so far

![Figure 8. From the rule of the contest to all the axes.](figs/08-en.svg)

So a contest does find the strongest direction, and the thumb need not even be exact. Alice painted the result on the back of the sheet, where no arrow could read it.

::: {.verse}
**The Winner**

| The winner does not turn aside.
| He takes the pull along his stride.
| The last one keeps his line as well,
| But all the others leaned and fell.
| You missed him slightly? Never fret.
| His score is nearly what you get.
| Who's second? None of those nearby:
| They shine because he's standing by.
| Look square across, and there he'll stand,
| The silver medal in his hand.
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
| The winner is an eigenvector | An arrow that is not taken to either side | Find the largest eigenvalue, round by round |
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
