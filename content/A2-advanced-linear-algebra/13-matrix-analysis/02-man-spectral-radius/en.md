---
title: Louder First, Then Gone
form: 2
quote: "I would have stayed to the end, if the middle had not been so loud."
by: "A gentleman, from the stairs"
---

An echo has good manners. It repeats exactly what was said, and only then does it begin to forget. In the Dark Works, deep under the Valley of Engines, there is a hall where this takes longer than usual, and Alice, who likes to know why, had asked for a chair.

Beside her sat Oliver, who likes to be first, and had therefore taken the chair near the door. Old Professor Abel stood. Dunmirra, the forewoman, shut her eyes, as she always does when she listens to a machine, and knocked once.

## The hall that answers its own answers

On the wall hangs a brass plate, a matrix. It takes a push, which is a pair of numbers for two dials, and it gives back another push. One such use is a beat. In other rooms the answer goes out at the door. In this hall it flies to the far wall, comes back, and goes into the plate again. So the push after $k$ beats is $A^k\mathbf x$, the $k$-th power of the plate applied to the first push.

$$A=\begin{pmatrix}\frac12&8\\0&\frac12\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}\frac12x+8y\\\frac12y\end{pmatrix}$$

![Figure 1. The way of a push in this hall: into the plate, to the wall, and into the plate again.](figs/01-en.svg)

How loud can it become? One measures a push by its larger entry, without a minus sign. Then the largest answer to a push of size $1$ is the largest row sum, here $\frac12+8=8.5$. This number is the norm $\lVert A\rVert$ of the plate, and it promises that a beat never makes a push more than $8.5$ times larger.

Dunmirra had pushed only the second dial, by $1$. This is what the hall said:

| Beat | First dial | Second dial |
|---:|---:|---:|
| 0 | 0 | 1 |
| 1 | 8 | 1/2 |
| 2 | 8 | 1/4 |
| 3 | 6 | 1/8 |
| 4 | 4 | 1/16 |
| 5 | 2.5 | 1/32 |
| 6 | 1.5 | 1/64 |

Oliver is quick at drawing conclusions. From $1$ to $8$ in one beat, he said, so $64$ at the next and $512$ after that, and the roof was old. At the second beat, which was as loud as the first, he left. He did not hear the third beat, nor the fourth. When the hall was silent again, they had to fetch him from the stairs, where he was guarding his hat. (Alice had given it back to him.)

## One crossing in each story

Why does it become loud, and why does it end? Read the rows of the plate. At each beat each dial keeps half of what it showed. In the same beat the first dial gets something extra: eight times what the second dial showed.

So everything on the first dial has a story. It sat on the second dial for some beats and was halved at each. Then it crossed over and became eight times as large. Then it sat on the first dial and was halved again. In a story of $k$ beats there is one crossing and there are $k-1$ halvings. The crossing can be at the first beat, the second or any later one, so there are $k$ such stories. The first dial shows them all together:

$$k\cdot 8\cdot\left(\tfrac12\right)^{k-1}$$

![Figure 2. The three stories of three beats. Each has one crossing, with the factor 8, and two halvings. Together they give 6.](figs/02-en.svg)

For $k=3$ this is $3\cdot8\cdot\frac14=6$, as in the table. Two forces work in the formula. The number $k$ of the stories grows, slowly. The halving shrinks, and it does so at every beat. At first the $8$ is stronger. But from $10$ to $20$ beats the number of stories becomes two times as large, while each story becomes $1024$ times smaller. After ten beats the first dial is at $0.156$, after twenty at $0.0003$.

![Figure 3. The first dial over twelve beats. It rises at once, stays, and then sinks to 0.](figs/03-en.svg)

## The number that decides in the end

In the end the $\frac12$ decides, and one can find it without any stories. The push $(1,0)$ comes back as $(\frac12,0)$, so it is only halved. A push that comes back as a multiple of itself is an **eigenvector**, and the factor is its **eigenvalue**. After $k$ beats the factor is there $k$ times. An eigenvalue $\lambda$ whose size is less than $1$ makes its push die, and one whose size is more than $1$ makes it grow without end.

A plate can have several eigenvalues. The size of the largest is called the **spectral radius** of the plate and is written $\rho(A)$. The sign is the Greek letter rho. Below the diagonal of our plate there is only $0$, so its eigenvalues are the numbers on the diagonal. Here $\rho(A)=\frac12$.

One must count the complex eigenvalues too. The plate with the rows $0$, $-1$ and $1$, $0$ turns each push by a right angle, so no push comes back as a multiple of itself. Yet it keeps every push as long as it was, and its noise never dies. The plate has no real eigenvalue that could tell us this. It has the complex eigenvalues $i$ and $-i$, since two beats together multiply by $-1$. The size of a complex number $a+bi$ is $\sqrt{a^2+b^2}$, also called its modulus, and here it is $1$.

So two numbers speak about one plate. The norm $8.5$ speaks about one beat, the spectral radius $\frac12$ about the long run. They fit together. An eigenvector with a real eigenvalue is a push that becomes $\lvert\lambda\rvert$ times as large, and no push becomes more than $\lVert A\rVert$ times as large. An eigenvector with a complex eigenvalue has complex entries and is no push on two dials. It needs one more step, which stands below the box at the end. Therefore

$$\rho(A)\le\lVert A\rVert$$

for each ruler that measures pushes. But $\rho$ is not itself a norm. The plate with the rows $0$, $8$ and $0$, $0$ has only the eigenvalue $0$, so $\rho=0$, and yet it turns the push $(0,1)$ into $(8,0)$.

## A change of money

But why must the loudness really end? One eigenvector is halved, and that says nothing about all the other pushes. The professor found the reason in his purse. An amount of money stays the same, whether one counts it in coins or in rolls of coins. So count the first dial in rolls of $64$. If it shows $8$, that is now one eighth of a roll. The second dial stays as it was.

With the new unit nothing in the hall has changed, only the way of writing. The $8$ in the corner becomes $\frac8{64}=\frac18$, and the plate reads $\frac12$, $\frac18$ and $0$, $\frac12$. Its row sums are $\frac58$ and $\frac12$. So, measured by the larger entry in the new money, every beat makes every push at most $\frac58$ times as large, already the first one. After $k$ beats at most $(\frac58)^k$ is left, and that goes to $0$.

And in the old money? An old number is at most $64$ times the new one, always the same $64$, and $64\cdot(\frac58)^k$ goes to $0$ as well. So the noise of the first beats depends on the ruler, and the silence at the end does not.

With still larger rolls the corner becomes as small as one likes, and the norm of the plate comes as near to $\frac12$ as one likes. This works for every plate. Over the complex numbers each plate can be written with nothing but $0$ below the diagonal, if one chooses the coordinates well (tale 9.1 does it). Then the eigenvalues stand on the diagonal, and suitable units make the rest small. So there is always a ruler whose norm is as close to $\rho(A)$ as one wants. This gives the theorem of the hall:

$$A^k\to0\quad\text{exactly when}\quad\rho(A)<1$$

If $\rho(A)$ is at least $1$, an eigenvector to such an eigenvalue never dies, so the powers do not go to $0$.

## What the roots of the norms say

There is a way to hear $\rho$ out of the old ruler. The norm of $k$ beats together is $\lVert A^k\rVert$. Ask which equal factor per beat would do the same in $k$ beats. This is the $k$-th root. For two beats the norm is $8.25$, and $\sqrt{8.25}\approx2.87$.

| Beats $k$ | $\lVert A^k\rVert$ | $k$-th root, about |
|---:|---:|---:|
| 1 | 8.5 | 8.5 |
| 2 | 8.25 | 2.87 |
| 5 | 2.53 | 1.20 |
| 10 | 0.157 | 0.83 |
| 20 | 0.0003 | 0.67 |
| 100 | less than $10^{-26}$ | 0.54 |

![Figure 4. The factor per beat, for 1 to 40 beats. It comes down to the spectral radius one half and never goes below it.](figs/04-en.svg)

The factor per beat sinks to $\frac12$. That it always goes to $\rho(A)$, whatever the plate and whatever the norm, is **Gelfand's formula**. The reason is again the change of ruler. Two rulers differ by a fixed factor $C$ at most, and the $k$-th root of a fixed factor goes to $1$. It can take long: after ten beats the factor per beat is still $0.83$.

Not each plate has a hump. If a plate is normal, which includes all symmetric plates, its eigenvectors stand at right angles (tale 9.3). Then for the usual length $\lVert A^k\rVert_2=\rho(A)^k$ from the first beat on, and nobody needs to leave.

## On the border

What if $\rho(A)$ is exactly $1$? Then this number alone does not decide.

| Plate with $\rho=1$ | What the hall hears |
|---|---|
| Rows $\frac12$, $0$ and $0$, $1$ | The first dial fades, the second stays as it is |
| Rows $0$, $-1$ and $1$, $0$ | The quarter turn: the push comes back after 4 beats |
| Rows $1$, $1$ and $0$, $1$ | A stair: the push $(0,1)$ becomes $(k,1)$ and grows without end |


## A knock at every beat

An echo that dies has a use. Let Dunmirra knock at every beat, always with $(0,1)$, while the old echoes are still in the hall. Will this pile up without end?

It will not. The first dial collects all numbers of the first table: $0+8+8+6+4+2.5+1.5$ makes $30$ after seven knocks, and the rest is small. The second collects $1+\frac12+\frac14+\cdots=2$. And one can find the end without adding. When the hall has settled at $\mathbf x$, one beat and one knock $\mathbf c$ change nothing more: $\mathbf x=A\mathbf x+\mathbf c$. The second dial says $y=\frac12y+1$, so $y=2$. The first says $x=\frac12x+8\cdot2$, so $x=32$.

![Figure 5. The first dial with a knock at every beat. It climbs to 32 and stays below it.](figs/05-en.svg)

In signs, $(I-A)\mathbf x=\mathbf c$, where $I$ is the plate that does nothing. So the sum of all echoes is an inverse:

$$I+A+A^2+A^3+\cdots=(I-A)^{-1}=\begin{pmatrix}2&32\\0&2\end{pmatrix}$$

This is the **Neumann series**, and it holds for each plate with $\rho(A)<1$. For numbers it is an old friend: $1+\frac12+\frac14+\cdots$ is $1/(1-\frac12)=2$.

Read from right to left it is a method. To solve $\mathbf x=A\mathbf x+\mathbf c$, begin with any $\mathbf x$ whatever and put it into the right side, again and again. The error is only pushed by $A$ and gets no knocks, because the true $\mathbf x$ gets the same ones. So it is an echo, and it dies. A poor start only costs some beats. Large systems of equations are solved in this way every day.

## The road so far

![Figure 6. From one beat to the long run.](figs/06-en.svg)

::: {.verse}
**The Man on the Stairs**

| He heard it once, he heard it twice,
|     He took his hat and fled.
| "At such a rate," was his advice,
|     "The roof comes down," he said.
|
| The echo called him up the stair
|     With half the breath each time,
| And when it had no breath to spare,
|     He still had stairs to climb.
:::

Oliver sat down again, on the chair near the door. The hall was right about its plate, that much was clear. But all of them had read the numbers from two dials in poor light, and a moth was walking on the glass of one of them. What if the machine is right, and the reading is a little wrong?

## The mathematical secret

> **Spectral radius.** For a complex $n\times n$ matrix, $\rho(A)$ is the largest $\lvert\lambda\rvert$ among the eigenvalues $\lambda$ of $A$. For each operator norm $\rho(A)\le\lVert A\rVert$, and for each $\varepsilon>0$ there is an operator norm with $\lVert A\rVert\le\rho(A)+\varepsilon$.
>
> **Gelfand's formula.** For each norm on the matrices, $\rho(A)=\lim\limits_{k\to\infty}\lVert A^k\rVert^{1/k}$.
>
> **The long run.** $A^k\to0$ if and only if $\rho(A)<1$.
>
> **Neumann series.** If $\rho(A)<1$, then $I-A$ has an inverse and
> $$(I-A)^{-1}=\sum_{k=0}^{\infty}A^k$$
> The iteration $\mathbf x_{k+1}=A\mathbf x_k+\mathbf c$ reaches $(I-A)^{-1}\mathbf c$ in the limit from each start.

How to read the signs: $\varepsilon$ is a positive number as small as you like. $A^0$ is $I$. $\lim$ is the number to which the values come as near as one wants, if $k$ is large enough. A real matrix counts as a complex one here, so its complex eigenvalues count too.

Why $\rho(A)\le\lVert A\rVert$ also holds for a complex eigenvalue $\lambda$ of a real plate: multiply its eigenvector by each complex number of size $1$ and keep only the real parts of the entries. This gives a closed loop of real pushes, and one beat turns each of them into $\lvert\lambda\rvert$ times another one of them. Take the largest push of the loop, of size $m$. Then $\lvert\lambda\rvert\,m$ is the size of an answer to a push of size at most $m$, so it is at most $\lVert A\rVert\,m$.

Why the series gives the inverse: multiply $I+A+\cdots+A^{m-1}$ by $I-A$. Everything in the middle cancels, and $I-A^m$ is left. This goes to $I$, because $A^m\to0$. That the series has a limit at all follows from the ruler with a norm $q<1$: the terms are at most as large as $q^k$ up to a fixed factor.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Norm of the plate | The loudest first beat | A promise for one beat |
| Spectral radius | The factor that rules in the end | Tell if a noise dies |
| Another unit | A purse with rolls of 64 coins | See that every beat shrinks |
| Gelfand's formula | The factor per beat sinks to rho | Hear rho out of any ruler |
| The border $\rho=1$ | A turn, a stair | Know when one must look closer |
| Neumann series | A knock at every beat | Solve equations by waiting |

## Think about it

1. Find $\rho$ for the plate with the rows $0.9$, $5$ and $0$, $0.2$. Does its echo die? What is its largest row sum?
2. A plate has the rows $0$, $\frac12$ and $\frac12$, $0$. What does it do in two beats? Find the sum $I+A+A^2+\cdots$ or, if you prefer, the inverse of $I-A$.
3. With rolls of $800$ for the first dial, what does the plate of the tale read, and what is its largest row sum?

::: {.answers}
**Answers.** 1. Below the diagonal is $0$, so the eigenvalues are $0.9$ and $0.2$, and $\rho=0.9$. The echo dies, though the largest row sum is $5.9$. 2. Two beats give a quarter of the push. The even powers add up to $1+\frac14+\frac1{16}+\cdots=\frac43$ on the diagonal, and the odd ones to half of that, $\frac23$, off it. So the inverse has the rows $\frac43$, $\frac23$ and $\frac23$, $\frac43$. 3. The corner is $\frac8{800}=0.01$, so the rows are $0.5$, $0.01$ and $0$, $0.5$, and the largest row sum is $0.51$.
:::

## History notes

**The door keeper.** Israil Gelfand went to Moscow in 1930, at the age of 16, before he had finished secondary school. He took different jobs, one of them as door keeper at the Lenin library, and he began to teach elementary mathematics in evening classes. In 1935 he presented a first thesis. The next one, of 1938, held his theory of commutative normed rings, which showed close connections between functional analysis and classical analysis. In a normed ring one can multiply things and measure their size, as with our plates.

*Source: J. J. O'Connor and E. F. Robertson, "Israil Moiseevich Gelfand", MacTutor History of Mathematics, University of St Andrews.*
