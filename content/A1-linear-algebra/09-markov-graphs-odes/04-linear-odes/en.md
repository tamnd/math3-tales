---
title: The Two Vessels That Could Not Keep a Secret
form: 2
quote: "Every minute he comes a little nearer, and every minute he is in less of a hurry."
by: "The cold vessel, about the hot one"
---

Clara, who makes lamps, owns two copper vessels, and they cannot keep a secret from each other. She has put a thick copper rod between them. If one of them is hot, the other knows it within the minute.

She poured water of $80$ degrees into the first vessel and water of $20$ degrees into the second, and put felt round both, so that no heat could get out into the room. Then she set the table for tea. There was one blue glass cup, which was hers, and there was a plum cake.

Oliver was in high spirits that afternoon, and he made a promise. He would not touch the cake until the two vessels were exactly equally warm. He said it in front of witnesses, and he had already worked it out. At the start the hot vessel lost $9$ degrees in a minute. It had $30$ degrees to lose until it stood at $50$, where the cold one would meet it. That makes three minutes and twenty seconds.

After three minutes and twenty seconds the first vessel stood at $61$ degrees and the second at $39$. Alice took a slice of cake. When may Oliver have his?

## How fast, and not how much

Oliver had read the speed once and used it for the whole journey. But the rod carries more heat when the gap is large, and less when it is small. Clara had measured her rod. At each moment the heat goes over at a speed of $0.15$ of the gap per minute. As soon as some heat has crossed, the gap is smaller, and so the speed is smaller too.

Write $T_1$ and $T_2$ for the two temperatures, and put a small dash behind a letter when you mean how fast it is changing at this moment, here in degrees per minute. This speed is called the **derivative**. Then the rod says

$$T_1'=-0.15\,(T_1-T_2),\qquad T_2'=0.15\,(T_1-T_2).$$

What the one loses, the other gains. In a matrix this is

$$\begin{pmatrix}T_1'\\T_2'\end{pmatrix}=\begin{pmatrix}-0.15&0.15\\0.15&-0.15\end{pmatrix}\begin{pmatrix}T_1\\T_2\end{pmatrix},\qquad\text{or in short}\qquad \mathbf x'=A\mathbf x.$$

This is a **linear system of differential equations**. It looks like the rule of the baths in the last tale, but it says something else. There the matrix gave the next state, one round later. Here it gives the speed at this moment, and no moment has a next one, because between any two there is a third.

![Figure 1. The two vessels at the start and after five minutes. The arrow shows how much heat the rod carries.](figs/01-en.svg)

| Minute | First vessel | Second vessel | Gap | Speed of the first, degrees per minute |
|---:|---:|---:|---:|---:|
| 0 | 80.0 | 20.0 | 60.0 | −9.0 |
| 1 | 72.2 | 27.8 | 44.4 | −6.7 |
| 2 | 66.5 | 33.5 | 32.9 | −4.9 |
| 5 | 56.7 | 43.3 | 13.4 | −2.0 |
| 10 | 51.5 | 48.5 | 3.0 | −0.4 |
| 20 | 50.1 | 49.9 | 0.1 | −0.02 |

![Figure 2. The two temperatures and Oliver's guess. He followed the first speed in a straight line. The true curve bends at once.](figs/02-en.svg)

(Each number is rounded by itself.) Look at the first minute. The speed at its start is $9$, but the first vessel does not come down to $71$. It comes only to $72.2$, because during this minute the speed has already sunk from $9$ to $6.7$.

Where did Alice get these numbers, if at every moment the speed is a different one?

## The middle and the gap

She stopped looking at the vessels. She looked at the middle of the two temperatures and at the distance of each from the middle:

$$\begin{pmatrix}80\\20\end{pmatrix}=50\begin{pmatrix}1\\1\end{pmatrix}+30\begin{pmatrix}1\\-1\end{pmatrix}.$$

The first part is two vessels of $50$ degrees. There is no gap, so nothing flows, and this part stays as it is for ever. The second part is nothing but gap. The rod makes it smaller, but it cannot change its shape: what is plus on the one side is minus on the other, all the time. So this part needs only one number, and this number $y$ obeys

$$y'=-0.3\,y.$$

Why $0.3$? The first vessel comes down with $0.15$ of the gap per minute, and the second comes up with $0.15$ of it. Together they close the gap with $0.3$ of itself per minute, and $y$ is half the gap.

Now divide one minute into a thousand short moments. In each of them $y$ loses about $0.3$ thousandths of itself, so it is multiplied by $0.9997$. A thousand times this makes $0.9997^{1000}\approx0.741$. The finer one divides, the nearer one comes to the number that is written $e^{-0.3}$, with $e=2.718\ldots$ The next minute multiplies by the same factor again, and after $t$ minutes the factor is $e^{-0.3t}$. In the same way $y'=\lambda y$ always gives

$$y(t)=y(0)\,e^{\lambda t}.$$

Try it for one minute: $30\cdot0.741\approx22.2$, so the first vessel stands at $50+22.2=72.2$ degrees, as in the table. The whole tea is

$$\mathbf x(t)=50\begin{pmatrix}1\\1\end{pmatrix}+30\,e^{-0.3t}\begin{pmatrix}1\\-1\end{pmatrix}.$$

![Figure 3. The start is the sum of two arrows. The blue one stays, and the orange one shrinks.](figs/03-en.svg)

The two arrows are eigenvectors of $A$, with the eigenvalues $0$ and $-0.3$. That was not luck. If $A\mathbf v=\lambda\mathbf v$, then a state along $\mathbf v$ has a speed along $\mathbf v$, so it never leaves its line, and the whole system is one number there. For each new start one does the same three things: divide the start into eigenvectors, let each part run by itself with $e^{\lambda t}$, and add the parts again. One may add them because the rule is linear: the speed of a sum is the sum of the speeds.

And the cake? The gap is $60e^{-0.3t}$. In every $2.31$ minutes it falls to one half of what it was, and half of something is always something.

::: {.verse}
**The Promise**

| He swore he would not touch the cake
|     Until the two were one.
| The gap was halved for fairness' sake,
|     And there was half to run.
|
| Then half of that was left to go,
|     Then half of that once more,
| And he who walks by halves, we know,
|     Will not come through the door.
|
| The cake was plum. The clock struck three.
|     The gap was very small.
| "How small," said Clara, "must it be
|     To be no gap at all?"
:::

Clara's thermometer had marks for each tenth of a degree. After $21.4$ minutes the gap was smaller than one of these marks, and no witness could have found it. By the formula the vessels never become equal. In the kitchen they do, as soon as nobody can tell the difference. Oliver thought that this was a very sound piece of mathematics, and took two slices.

## A tea leaf that knows the way

Two temperatures are two numbers, and two numbers are a point in the plane. So the whole state of the table is one point, and while the tea cools, the point moves. At each point the matrix says how fast and in which direction. Alice drew this as a small arrow at many points, and the paper looked like a pond with a current in it. If you drop a tea leaf at your start, it floats along the arrows and shows you everything that is going to happen.

![Figure 4. All starts at once. Each path runs straight to the line of equal temperatures and gets slower on the way.](figs/04-en.svg)

Such a map is called a **phase portrait**. It shows the way of each leaf, but not the time. The vessels can rest at every point of a whole line, because one of the eigenvalues is $0$. Two paths never cross, because the arrow at a point depends only on the point, and so a leaf there has only one way to go.

## Four saucers

Clara said that not everything in her workshop comes to rest so well, and she put four saucers on the table. In each of them the leaves moved by a different matrix, and in the middle was the state $\mathbf 0$, where nothing moves.

![Figure 5. Four phase portraits. The dashed lines in the first two are the lines of the eigenvectors, and each is marked with its eigenvalue.](figs/05-en.svg)

| Saucer | Matrix | Eigenvalues | What a leaf does |
|---|---|---|---|
| Saddle | $\begin{pmatrix}1&1\\4&1\end{pmatrix}$ | $3$ and $-1$ | It comes nearer along one line and is carried off along the other |
| Node | $\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$ | $-1$ and $-3$ | It comes to the middle, as a rule at last along the slower line |
| Spiral | $\begin{pmatrix}-1&-4\\1&-1\end{pmatrix}$ | $-1\pm2i$ | It turns round the middle and comes in |
| Centre | $\begin{pmatrix}0&1\\-4&0\end{pmatrix}$ | $\pm2i$ | It goes round for ever and comes back to its start |

The reason stands in $e^{\lambda t}$. With a negative $\lambda$ this number dies away, with a positive one it grows without end. If $\lambda$ has a part with $i$, the number with $i^2=-1$ from Chapter 8, then the eigenvectors have an $i$ in them too. No line on the paper keeps its direction, and so the leaf must turn. The real part of $\lambda$ decides whether it comes in, and the number before the $i$ decides how fast it turns. If both eigenvalues of a node were positive, all its arrows would point the other way, and the leaves would run outwards.

## A lamp needs two numbers

The fourth saucer looked like a game, until somebody pushed the lamp above the table. It swung to and fro. What is the state of a lamp? Oliver said, the place where it is. But at the lowest point the lamp is sometimes on its way to the left and sometimes on its way to the right, and these are two different futures. One must know the place $x$ and also the speed $v$.

Then everything fits. The place changes as the speed says. The speed changes because the lamp is pulled back, and the farther out it is, the stronger the pull. As long as the lamp swings only a little, the pull is very nearly a fixed multiple of the place. For this lamp

$$\begin{aligned}x'&=v\\v'&=-4x\end{aligned}\qquad\text{so}\qquad\begin{pmatrix}x\\v\end{pmatrix}'=\begin{pmatrix}0&1\\-4&0\end{pmatrix}\begin{pmatrix}x\\v\end{pmatrix}.$$

That is the matrix of the fourth saucer. From $10$ centimetres and at rest, the lamp moves as $x=10\cos2t$, with $t$ in seconds, and is back after $3.14$ seconds. The cosine is the first coordinate of a point that walks round a circle of radius $1$, so it goes to and fro between $1$ and $-1$. One way round is $2\pi\approx6.28$ long, and $2t$ gets there when $t$ is $3.14$. Give the speed a letter of its own, and every such swing becomes a system of our kind.

![Figure 6. The lamp, its place in time, and its path in the plane of place and speed. The four numbers mark the same four moments. The swing is drawn wider than it is. The scale for the speed is smaller, and so the long loop of the fourth saucer looks round here.](figs/06-en.svg)

## Where the method stops

If the felt comes off, the room of $10$ degrees joins in, and it pulls every vessel towards itself. That is a constant in the equations, and $\mathbf x'=A\mathbf x$ has no constants. But one only has to count from the new place of rest. Measured in degrees above the room, the temperatures obey a system of the old kind, and the tea goes to $10$.

![Figure 7. The same vessels without felt. They still come together, and then both go down to the room.](figs/07-en.svg)

It is worse if something grows with its own square, $x'=x^2$. Then twice the start does not give twice the result, so one may not divide the start into parts and add them. And look how it grows from $x=1$. It is at $2$ after half a minute, at $4$ after a quarter of a minute more, at $8$ after an eighth more. Twice the size, twice the haste. All these times together never make more than one minute, so before the minute is over the thing has passed every number. No linear system can do that.

## The road so far

![Figure 8. From a speed to the whole future.](figs/08-en.svg)

Oliver wrote the poem this time, with crumbs on it:

::: {.verse}
**How to Know the Tea**

| The matrix tells how fast, not where.
|     So take the start in two,
| One part for every arrow there,
|     And see what each will do.
|
| A part with minus fades from sight,
|     A part with plus will grow,
| With i it turns by day and night,
|     With nought it does not go.
|
| Then lay the parts together. Look,
|     There is the tea at three,
| And not one moment in the book
|     Was skipped by you or me.
:::

It was a good method, but for each guest with a new pair of temperatures Alice had to begin again: divide, let run, add. The professor listened to the clock in the tower. A clock does not ask where you started. One turns its handle by five minutes, and it is five minutes later for everybody. Is there a machine like that for tea, one single matrix that takes every start to minute five?

## The mathematical secret

> **Linear system:** $\mathbf x'=A\mathbf x$ with a constant $n\times n$ matrix $A$ and a start $\mathbf x(0)=\mathbf x_0$. The matrix gives the speed at each state.
>
> **Solution along an eigenvector:** if $A\mathbf v=\lambda\mathbf v$, then $\mathbf x(t)=e^{\lambda t}\mathbf v$ is a solution.
>
> **All solutions:** if $\mathbf v_1,\dots,\mathbf v_n$ is a basis of eigenvectors and $\mathbf x_0=c_1\mathbf v_1+\dots+c_n\mathbf v_n$, then the only solution is $\mathbf x(t)=c_1e^{\lambda_1t}\mathbf v_1+\dots+c_ne^{\lambda_nt}\mathbf v_n$.
>
> **Two numbers, complex eigenvalues:** if a real $2\times2$ matrix has the eigenvalues $a\pm bi$ with $b\ne0$, each solution turns about $\mathbf 0$. One turn takes the time $2\pi/|b|$, and after it the state is multiplied by $e^{2\pi a/|b|}$.

The numbers $c_1,\dots,c_n$ say how much of each eigenvector is in the start. The letter $i$ is the number with $i^2=-1$. If a matrix has too few eigenvectors for a basis, the third sentence is not enough, and the next tale will help.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\mathbf x'=A\mathbf x$ | A rod that carries less and less heat | Describe a change that never stops to wait |
| Solution along an eigenvector | The gap that keeps its shape | Turn a system into single numbers |
| Divide, let run, add | The middle and the gap | Know the state at each moment |
| Phase portrait | A tea leaf in a saucer | See all starts at once |
| Place and speed | A lamp on its way down | Turn a swing into a system |

## Think about it

1. In another experiment the vessels start at $60$ and $40$ degrees. Which part is different from Clara's tea, and which is the same?
2. Does a gap of $30$ degrees need longer to fall to $15$ than a gap of $20$ degrees needs to fall to $10$?
3. In the saddle most leaves are carried off in the end. Is there any start from which a leaf comes to the middle?

::: {.answers}
**Answers.** 1. The middle is again $50$, and the halving time is the same. Only the second part is smaller: $10$ instead of $30$. After five minutes the first vessel is at $52.2$ degrees. 2. No. Each gap needs $2.31$ minutes to become one half of itself, whether it is large or small. 3. Yes, each start that lies exactly on the line of the eigenvalue $-1$. The smallest push to the side is enough to lose the way, because then a small part of the other eigenvector is in the start, and it grows.
:::

## History notes

**An official who studied heat.** Joseph Fourier was the son of a tailor in Auxerre. He went to Egypt with Napoleon in 1798, and later he was the Prefect in Grenoble. Beside this office he worked on the way in which heat moves through solid bodies. On 21 December 1807 his memoir was read in Paris. Lagrange and Laplace objected to one part of it: Fourier wrote functions as sums of sines and cosines. His book on the theory of heat came out in 1822. In a rod with felt round it, such a wave of heat keeps its shape and only becomes smaller, each wave at its own speed. It behaves like the gap in Alice's sum.

*Source: J. J. O'Connor and E. F. Robertson, "Jean Baptiste Joseph Fourier", MacTutor.*
