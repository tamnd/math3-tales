---
title: Room for One Number
form: 2
quote: "The prize goes to both machines, since each of them is stronger than the other."
by: "Newspaper of Red Roof Village, page three"
---

At the village fair there are prizes for the longest turnip and for the straightest furrow, and this year two farmers wanted one for the strongest machine.

They stood on both sides of a trestle table and did not look at each other. The farmer had brought the machine that had eaten his umbrella. His neighbour had polished the plate of his own until one could shave in it. Between them stood Eleanor. She had once played the piano in large halls, and she could still hear a wrong note through two closed doors. Now she edited the newspaper of Red Roof Village, and on page three she had left a line for the winner, with room for one number.

She compared the two brass plates and began to laugh. On both of them stood a 3, a 4, and two times 0. The farmer's plate said $\begin{pmatrix}3&0\\4&0\end{pmatrix}$, and his neighbour's said $\begin{pmatrix}0&3\\4&0\end{pmatrix}$. They had quarrelled for a week over the same four numbers.

## Two machines with the same numbers

Alice let a disc go through each of them. The columns of a plate tell where the arrows $(1,0)$ and $(0,1)$ arrive. In the farmer's machine they are $(3,4)$ and $(0,0)$, so the disc becomes a stick, and the singular values are $5$ and $0$. In the neighbour's machine they are $(0,4)$ and $(3,0)$. These two are already at right angles, so they are the arms of the last cross, and the singular values are $4$ and $3$.

![Figure 1. The same four numbers in different places. One machine makes a stick, the other makes an ellipse.](figs/01-en.svg)

It was decided to have three judges, as is the custom with cakes, and they were Oliver, Professor Abel and Alice.

## Three judges

Oliver wanted to see things fly. He took sticks of length $1$, pushed them in at every slant he could think of, and wrote down the longest thing that came out. That was $5$ for the farmer and $4$ for the neighbour. It is the largest singular value. Such a number for the size of a table is called a **norm**, and this one is the **operator norm**. With the farmer's machine no arrow comes out more than $5$ times as long as it went in, and one who builds a shelf behind the machine knows how long it must be.

Professor Abel did not touch the machines. He squared all numbers on the plate, added them, and took the root, just as one finds the length of an arrow. That was $\sqrt{9+16}=5$, and $5$ again for the other plate. This is the **Frobenius norm**. It needs no cross and no dial. But it is not the length of anything that comes out. For the lunch machine $\begin{pmatrix}3&0\\4&5\end{pmatrix}$ it gives $\sqrt{50}\approx7.07$, and we know that no arrow of length $1$ gets longer there than $6.71$.

Alice wanted to know how much was pulled altogether, in all directions, and she added the singular values. That was $5+0$ and $4+3$. This sum is the **nuclear norm**. The farmer's machine and his neighbour's have the same Frobenius norm, but in the first all the strength lies in one direction, and the sum notices this. Take the square of the sum: $(\sigma_1+\sigma_2)^2$ is $\sigma_1^2+\sigma_2^2$, and to this comes $2\sigma_1\sigma_2$. For the farmer that is $25+0$, and for the neighbour $25+24=49$. The extra part is $0$ only if one of the two pulls is $0$. So among machines with the same Frobenius norm the sum is smallest for those with a single player.

| Judge | What is measured | Farmer (5 and 0) | Neighbour (4 and 3) | The prize goes to |
|---|---|---|---|---|
| Oliver | the longest pull | 5 | 4 | the farmer |
| Professor Abel | all squares on the plate, then the root | 5 | 5 | both |
| Alice | the sum of the pulls | 5 | 7 | the neighbour |

![Figure 2. Lay the two singular values at a right angle. Oliver takes the longer side, the professor the slanted side, and Alice walks along both.](figs/02-en.svg)

For every machine Oliver's number is the smallest of the three and Alice's the largest, and the professor's lies between them. Some of them can be equal. The picture shows why. The slanted side of a triangle is at least as long as each of the other two, and it is never longer than the way round. Only for the farmer, whose second side is $0$, are all three the same.

Yet why should the professor's number have anything to do with singular values? He had only looked at the plate. The reason is that a turn does not change it. If you turn a whole machine, the numbers on the plate become different, but each column is an arrow, and turning keeps the length of an arrow. So the sum of all squares stays. That is the last turn. For the first turn, flip the plate over its diagonal, so that the rows become columns. The same four squares stand on it, but the three machines now stand in the opposite order (chapter 3), and the first turn has become the last one. So it does not change the sum either. Take both turns away, and only the middle machine is left, with the two singular values on its plate. Hence the squares on the old plate add up to $\sigma_1^2+\sigma_2^2$.

![Figure 3. The lunch machine before and after a turn. The numbers change, the lengths of the two columns stay 5, and the sum of the squares stays 50.](figs/03-en.svg)

::: {.verse}
**The Prize for Strength**

| One judge admired the longest pull,
|     One weighed the numbers, squared,
| One counted every pull in full,
|     And then the three compared.
|
| Their numbers would not all agree,
|     Yet none of them was wrong.
| They asked three different things, you see,
|     And each one called it "strong".
:::

Eleanor had three verdicts and one line. "And which of them is right?" she asked. It depended on the use, said the professor. If you want to pull one cart, and you may put it into the slot as you like, take the farmer's machine and lay the cart flat: it pulls $5$ times there, but upright it pulls $0$ times. If nothing may be lost in any direction, take the other one. If you want to compare two whole tables, number by number, his own judgement was the handiest. The two farmers counted. Each of them had won once, and once they had both won. So neither could look down on the other, and they began to talk.

## Oliver's guessing stall

At the fair Oliver had also opened a stall. You put an arrow into his machine, secretly, behind a curtain. He saw only what came out. Then he went the way back, as in the affair of the umbrella, and told you what you had put in. The wrong answer cost him a gingerbread heart.

His machine had the plate $\begin{pmatrix}10&0\\0&0.1\end{pmatrix}$. Eleanor put in $(1,0)$, and out came $(10,0)$. But the finest mark on Oliver's ruler was $0.01$, and he slipped by one mark, so he read $(10,0.01)$. A slip of $0.01$ beside a length of $10$ is one part in a thousand. He divided the first number by $10$ and the second by $0.1$, and announced $(1,0.1)$. Now the slip was $0.1$ beside a length of $1$. One part in a thousand had become one part in ten, and Eleanor winced as if somebody had sat down on the keys.

![Figure 4. On the way out the slip is hardly visible. On the way back it grows a hundred times against the arrow. The slips are drawn larger than they are, and all else is to scale.](figs/04-en.svg)

He had made no mistake in the sums. The arrow lay along the strong arm, and the way back divided it by $10$. The slip lay along the weak arm, and there the way back divides by $0.1$, which makes everything ten times larger. Compared with the arrow, the slip grew $10/0.1=100$ times.

This is the **condition number**, the largest singular value divided by the smallest. It is written $\kappa$, the Greek letter kappa. On the way back a relative error, which is an error compared with the length of the thing itself, can grow at most $\kappa$ times. It need not. If the arrow lies along the weak arm and the slip along the strong one, the error even gets smaller. But nobody knows beforehand in which direction he will slip.

| Middle machine | κ | A slip of 1 in 1000 becomes at most | What you may think of the answer |
|---|---|---|---|
| 1 and 1 | 1 | 1 in 1000 | as good as the ruler |
| 4 and 2 | 2 | 2 in 1000 | nearly as good |
| 10 and 1 | 10 | 1 in 100 | two figures are worth reading |
| 10 and 0.1 | 100 | 1 in 10 | only the first figure is worth reading |
| 10 and 0.0001 | $100\,000$ | 100 times the arrow itself | nothing |

![Figure 5. The first four machines of the table, drawn so that all long arms are equal. The thinner the ellipse, the larger κ.](figs/05-en.svg)

Whoever calculates a way back should look at $\kappa$ first. If it is $100$, you lose about two figures of your measurement, and if it is $100\,000$, about five. To calculate with more digits does not help against this. Only a finer measurement does.

::: {.verse}
**What Eleanor Heard**

| I played one note a hair too flat,
|     And nobody looked round.
| But backwards through a box like that
|     It made a dreadful sound.
|
| The tune was soft, as soft as when
|     I played it once before.
| The slip was small, but ten times ten
|     Had turned it to a roar.
:::

## Small numbers do no harm

Oliver now distrusted everything small. One machine had the plate $\begin{pmatrix}0.1&0\\0&0.1\end{pmatrix}$ and made everything ten times smaller. Its determinant is $0.01$, and it looked as if it might flatten something at any moment. But its two pulls are equal, and so $\kappa=1$. The way back makes the arrow ten times larger and the slip ten times larger too, and the ratio of the two stays the same.

The guessing machine, on the other hand, has the determinant $10\cdot0.1=1$, which looks quite safe. The determinant only says what happens to areas, and one large pull can hide a small one there. A table that divides a hundred numbers by ten has a determinant with $99$ zeros after the point before the first $1$ appears, and it is harmless.

![Figure 6. A small determinant with κ = 1, and a determinant of 1 with κ = 100. The second machine is the dangerous one.](figs/06-en.svg)

There is one more way to see the danger. In the guessing machine it is enough to change the $0.1$ by $0.1$, and the plate says $\begin{pmatrix}10&0\\0&0\end{pmatrix}$, which flattens everything. Beside a pull of $10$ this is a change of one part in a hundred, and that is $1/\kappa$.

## The road so far

![Figure 7. Five numbers that one can ask of a machine, and the question that belongs to each.](figs/07-en.svg)

Eleanor asked for more room on page three and printed the whole table of the judges, with the questions in front. The two farmers shared the prize. Then the farmer pushed his machine across to Oliver's stall. For this one the ratio is $5$ divided by $0$, and that is no number at all. Mathematicians write $\kappa=\infty$.

But the curtain was drawn, somebody had put in an arrow, and out came $(3,4)$. It might have been $(1,0)$, or $(1,3)$, or an umbrella. Oliver looked at his last gingerbread heart. What should an honest guesser say, if the smallest singular value is $0$?

## The mathematical secret

> Let $A$ have the singular values $\sigma_1\ge\sigma_2\ge\dots\ge\sigma_p\ge0$.
>
> **Operator norm:** $\lVert A\rVert=\sigma_1$, and $\lVert A\mathbf x\rVert\le\lVert A\rVert\,\lVert\mathbf x\rVert$ for each $\mathbf x$.
>
> **Frobenius norm:** $\lVert A\rVert_F$ is the root of the sum of the squares of all entries, and it is equal to $\sqrt{\sigma_1^2+\dots+\sigma_p^2}$.
>
> **Nuclear norm:** $\lVert A\rVert_*=\sigma_1+\dots+\sigma_p$.
>
> No turn changes these numbers, and $\lVert A\rVert\le\lVert A\rVert_F\le\lVert A\rVert_*$.
>
> **Condition number:** if $A$ is square and $\sigma_n>0$, then $\kappa(A)=\dfrac{\sigma_1}{\sigma_n}\ge1$. If $A\mathbf x=\mathbf b$ and $A\hat{\mathbf x}=\hat{\mathbf b}$, with $\mathbf b\ne\mathbf 0$, then
>
> $$\dfrac{\lVert\hat{\mathbf x}-\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\kappa(A)\,\dfrac{\lVert\hat{\mathbf b}-\mathbf b\rVert}{\lVert\mathbf b\rVert}$$
>
> **Distance to ruin:** if $A$ is square, the nearest matrix that flattens is $\sigma_n$ away: the operator norm of the difference is $\sigma_n$.

The double lines are the sign for a length or a size, and the small letter behind them says which judge has measured. The hat marks what comes from a slip: $\hat{\mathbf b}$ is what was read, and $\hat{\mathbf x}$ is what one calculates from it. The letter $p$ is the smaller of the numbers of rows and columns.

For the last statement, take the neighbour's machine with the pulls $4$ and $3$. A change of $3$ makes the smaller pull $0$, and then it flattens. A smaller change cannot do it. To change a plate means to add another table to it. If this added table has an operator norm less than $3$, it moves the end of each arrow of length $1$ by less than $3$. But the machine pulls every such arrow to at least $3$, so none of them comes to $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Operator norm | The longest stick that flies out | Promise how long a thing can become |
| Frobenius norm | The slanted side of the triangle | Compare tables number by number |
| Nuclear norm | The way along both sides | See whether the strength lies in one direction or in several |
| Turning | Columns that keep their length 5 | Know that a norm belongs to the machine and not to the paper |
| Condition number | The tune stays soft, the slip roars | Know how much a relative error can grow |
| Determinant | An area with a thin side and a long one | Not for this. It gives no warning |
| Smallest singular value | The change that makes $\begin{pmatrix}10&0\\0&0\end{pmatrix}$ of Oliver's plate | Know how far away the nearest flattening machine is |

## Think about it

1. A machine with nine numbers has the singular values $6$, $3$ and $2$. What do the three judges write down, and what is $\kappa$?
2. Oliver's ruler makes a relative error of $0.002$, and his machine has $\kappa=50$. How large can the relative error of his answer be? What if somebody makes all numbers on the plate ten times smaller?
3. A machine only turns things. What do Oliver's norm and $\kappa$ say, and why is it the best machine for the guessing stall?

::: {.answers}
**Answers.** 1. Oliver writes $6$, the professor $\sqrt{36+9+4}=7$, and Alice $11$. $\kappa=6/2=3$. 2. At most $50\cdot0.002=0.1$, one part in ten. The smaller numbers change nothing, since both singular values are divided by ten and the ratio stays $50$. 3. All singular values are $1$, so the norm is $1$ and $\kappa=1$. No relative error grows on the way back.
:::

## History notes

**A term of abuse.** Alan Turing gave the condition number its name in 1948. In a paper of that year he remarks that the words "ill-conditioned" were already in use, sometimes "merely as a term of abuse applicable to matrices or equations". Most often, he found, they had a meaning similar to the one that he then defined with a number. Before that, a person whose answers came out wrong could only scold the equations.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter C, "Condition number", MacTutor, University of St Andrews.*

**A factor in the sky.** A satellite receiver finds its place from the distances to several satellites, and this too is a way back. Richard Langley described in 1999 how the errors of the measurement are multiplied by a factor that depends only on where the satellites stand. If they all crowd into a small part of the sky, the factor is large. He names the streets between high houses as a place where this happens. The receiver may be excellent and the answer still poor, since the slip lies along a weak arm.

*Source: R. B. Langley, "Dilution of Precision", GPS World, May 1999.*
