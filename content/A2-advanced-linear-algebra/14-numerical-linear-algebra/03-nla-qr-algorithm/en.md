---
title: Unscrew, Swap, Screw Together
form: 2
quote: "Two parts were left over last time. I have put them where they looked happiest."
by: "Oliver, clockmaker for one afternoon"
---

When the signal bell strikes, everybody near the shaft takes three steps back, and the soup is put down. It is an old bell with two hammers. Lately it had begun to rattle. Each hammer, when it struck, pushed the other one a little, and instead of two clear tones one heard something like a drawer full of spoons.

There was time to look at it. The hall with the five dials was waiting for its eigenvalues, and Gilmirk had no rule that would find them. So he stopped the bell, spread a cloth on the floor of the cabin, and let Oliver take the clockwork out.

On the back was a small brass plate that told how the two hammers depend on each other:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}.$$

Each column belongs to one hammer. If one pushes hammer 1 with the strength $1$, hammer 1 itself answers with $2$ and its neighbour with $1$. The $1$ beside the diagonal is the rattle. If it were $0$, each hammer would mind its own business, and the two numbers on the diagonal would be the eigenvalues, the pure tones of the bell.

## A turn and a triangle

The clockwork came apart into two pieces. Alice knew the kind from Chapter 10 of A1: each plate is a turn $Q$ times a triangle $R$. A turn here means a plate that changes no lengths and no angles, so mirrors count too; its name in books is orthogonal matrix. A triangle is a plate with zeros below the diagonal. The first column of $A$ is $(2,1)$, and its length is $\sqrt5$. So $Q$ is the turn that carries the first direction onto $(2,1)$. What remains is $R$:

$$\begin{pmatrix}2&1\\1&2\end{pmatrix}=\frac1{\sqrt5}\begin{pmatrix}2&-1\\1&2\end{pmatrix}\cdot\frac1{\sqrt5}\begin{pmatrix}5&4\\0&3\end{pmatrix}.$$

One can multiply it back: $2\cdot5$ divided by $5$ is $2$, and so on.

![Figure 1. What the plate does to a circle, in two steps. First the triangle stretches and slants it, then the turn swings it round.](figs/01-en.svg)

Oliver polished both pieces until he could see his nose in them. Then he screwed them together again. Only when the last screw was tight did Alice ask whether the triangle had not been on the other side. It had. He had built $RQ$ in place of $QR$, and for plates this is a different thing. Oliver did not dare to breathe. Gilmirk struck the bell.

It rattled less.

::: {.verse}
**Oliver Mends the Bell**

| He took the bell apart at ten.
|     He put it back at two.
| The part that should go in the front
|     Went in behind the screw.
|
| "It can't be right," said Oliver,
|     "The wrong way round is wrong."
| The bell gave out a clearer note
|     Than it had had for long.
|
| He made the same mistake again,
|     And then again with care.
| And every time he got it wrong
|     There was less rattle there.
:::

Alice calculated what stood on the plate now:

$$RQ=\frac15\begin{pmatrix}5&4\\0&3\end{pmatrix}\begin{pmatrix}2&-1\\1&2\end{pmatrix}=\begin{pmatrix}2.8&0.6\\0.6&1.2\end{pmatrix}.$$

The rattle had gone down from $1$ to $0.6$. So they did it on purpose: unscrew, swap, screw together. That is one round.

| Round | Upper corner | Rattle | Lower corner | Sum of the corners |
|---:|---:|---:|---:|---:|
| 0 | 2 | 1 | 2 | 4 |
| 1 | 2.8 | 0.6 | 1.2 | 4 |
| 2 | 2.9756 | 0.2195 | 1.0244 | 4 |
| 3 | 2.9973 | 0.0740 | 1.0027 | 4 |
| 4 | 2.9997 | 0.0247 | 1.0003 | 4 |

![Figure 2. The three numbers of the plate, round by round.](figs/02-en.svg)

The corners run to $3$ and $1$. On a small plate one can check it with the old rule: the eigenvalues are the roots of $t^2-4t+3=(t-1)(t-3)$. But nobody had solved an equation. Somebody had only put a bell together wrongly four times.

## The same bell from another chair

Why does this not give just another bell? From $A=QR$ one gets the triangle by turning back. A turn is undone by its mirrored table, in which rows and columns have changed places, so $R=Q^{\mathsf T}A$. Put this into the new order:

$$RQ=Q^{\mathsf T}A\,Q.$$

Read it from the right. Turn by $Q$, let the old plate work, turn back. This is the same machine, and only the person who describes it has turned his chair. The eigenvalues belong to the machine and not to the chair. So they are the same after each round, and with them their sum $4$ and their product $3$. The plate after round 1 has $2.8\cdot1.2-0.6\cdot0.6=3$.

So Oliver had never changed the bell. He had turned himself round it, until he sat where its two tones are easy to tell apart.

## Where the chair is going

But why does the chair turn in this direction, and not in some other? Call the plates $A_0=A$, $A_1$, $A_2$, and call the pieces of the rounds $Q_1,R_1$ and $Q_2,R_2$. Then $A=Q_1R_1$, and $R_1Q_1=A_1=Q_2R_2$. So

$$\begin{gathered}A^2=Q_1R_1\,Q_1R_1=Q_1\,(R_1Q_1)\,R_1\\=Q_1Q_2\,R_2R_1.\end{gathered}$$

In the same way one finds $A^3$ and each other power. All turns together, $Q_1Q_2\cdots Q_k$, times a triangle give $A^k$. And a triangle sends the first direction only to a multiple of itself. So the first arrow of the turned chair, $Q_1Q_2\cdots Q_k$ applied to $(1,0)$, has the same direction as $A^k$ applied to $(1,0)$. The swapping of pieces has used the old plate again and again:

$$(1,0)\to(2,1)\to(5,4)\to(14,13)\to\cdots$$

![Figure 3. The first arrow of the chair after 0, 1, 2 and 3 rounds, all drawn with the same length. The dashed line is the direction (1, 1).](figs/03-en.svg)

These arrows lean to $(1,1)$, the direction that the plate stretches by $3$, because $A$ sends $(1,1)$ to $(3,3)$. This is the power method from Chapter 8 of A1. The direction $(1,-1)$ is stretched by $1$ only. So in each round the part that is wrong becomes three times smaller beside the part that is right.

And what has this to do with the rattle? Suppose that the first arrow of the chair has reached the direction $(1,1)$. The plate only stretches this arrow, by $3$. Whoever sits in this chair calls it $(1,0)$, and sees it go to $(3,0)$. So the first column of his plate is $(3,0)$, and where the rattle was there is a $0$. The nearer the arrow comes to $(1,1)$, the smaller is the rattle: $0.2195$, $0.0740$, $0.0247$, each about a third of the one before. The speed is the ratio of the two eigenvalues.

If a plate has more dials, each number just under the diagonal has its own speed. Arrange the eigenvalues by size, $\lvert\lambda_1\rvert>\lvert\lambda_2\rvert>\cdots$. If all sizes are different, and the start is not one of the rare unlucky ones, the number in column $j$ shrinks in the long run by the factor $\lvert\lambda_{j+1}/\lambda_j\rvert$ in each round. We take this on trust until volume C3.

## Lifting the scale

With $3$ and $1$ things go fast. With $10$ and $9.9$ the factor is $0.99$, and it takes about $229$ rounds to win a single digit, because $0.99^{229}$ is about a tenth.

There is a way to help. Take a number $s$ away from the whole diagonal. All eigenvalues go down by $s$. Do the round, and add $s$ again:

$$A-sI=QR,\qquad A'=RQ+sI.$$

A turn there and back does nothing to $sI$, so $A'$ is still $Q^{\mathsf T}AQ$, the same bell. But the speed has changed. After round 1 the lower corner says $1.2$, and the true value is $1$. With the **shift** $s=1.2$ the eigenvalues are $1.8$ and $-0.2$ for the moment, and the ratio of their sizes is $\frac19$ in place of $\frac13$. So the rattle falls from $0.6$ to about $0.074$ in a single round. Without the shift this took two. If the next shift is the new lower corner, it falls to $0.0001$.

Why does just the last corner profit? The second arrow of the chair always stands at a right angle to the first one, so it turns to $(1,-1)$, the direction with the smallest eigenvalue. After a shift, the smallest one is the one that was nearest to $s$. So the last corner runs to the eigenvalue nearest to the shift, and the nearer the shift is, the faster it runs. On larger plates it is the same.

![Figure 4. The last number under the diagonal of a plate with five dials, without a shift and with a good one. The plate has 5, 4, 3, 2, 1 on the diagonal, 1 in all places next to it, and 0 elsewhere. Each mark on the vertical axis is a thousand times smaller than the one above it.](figs/04-en.svg)

Oliver, who had tasted success, wanted to begin with the corner at once, with $s=2$ in the very first plate. This leaves $0$ on the diagonal and $1$ beside it. Such a plate is a mirror, so the triangle has nothing to do. The round gives back $2$ and $2$, and the rattle can at most change its sign. The next round is no better, and so on for ever.

The cure is called the **Wilkinson shift**. Take the four numbers in the lower right corner as a small plate of its own. Its equation has degree two only, so one can solve it. Of its two roots take the one that is nearer to the last corner; if both are equally near, take any. For the bell this gives $3$ or $1$ at once, because there the corner is the whole plate.

## Three mirrors for five dials

Now for the hall that was waiting. A plate with five rows has ten numbers below the diagonal. First one makes as many zeros as possible with mirrors, before the rounds begin. A mirror that works on rows 2 to 5 leaves the top number of column 1 alone. It can swing the four numbers below it into one direction, so that the first of them gets their whole length and the other three become $0$. To stay with the same machine, one must use the mirror also from the right, and there it mixes the columns 2 to 5. It leaves column 1 alone, so the new zeros stay. Three such mirrors are enough for five dials, and $n-2$ for $n$.

![Figure 5. Three mirrors. An empty cell is a zero, and a coloured one may hold any number. Blue cells lie on the diagonal or above it, and dark orange ones directly below it. The light orange ones are to become empty, one column with each mirror.](figs/05-en.svg)

What is left is a **Hessenberg matrix**: below the diagonal only the first slanting line may have numbers. Why not clean this line too? A mirror that did it would have to work on row 1 as well. Then, from the right, it would mix column 1 with the others, and fill it again.

Nobody has a better trick of this kind. A list of mirrors that always ended at a triangle would show the eigenvalues after finitely many roots, sums and products. And each equation is the characteristic equation of some plate. So such a list would be a formula for all equations of degree five, and Niels Henrik Abel (not our professor) proved in 1824 that there is none. We take his proof on trust; it is in volume A5.

## One corner after another

That was the answer for Gilmirk. If no rule solves the equation, one goes round and round, and each round comes nearer. The rounds keep the form of Hessenberg, so they are cheap; this one can check by following the zeros. When the last rattle is so small that the engine can no longer tell it from $0$ beside its neighbours, one writes $0$. The last corner is then an eigenvalue of a plate that is nearly ours. One notes it, crosses out the last row and the last column, and goes on with a smaller plate. This is **deflation**.

| Part of the work | How often |
|---|---|
| Mirrors | $n-2$ times, then never again |
| Rounds with shift | Usually two or three for each eigenvalue |
| Deflation | Once for each eigenvalue |

The whole method is backward stable, in the sense of the last tale. We take that on trust as well.

One plate remained in the drawer. It is the quarter turn, $0$ and $-1$ above $1$ and $0$. It is a turn already, so $R$ does nothing, and each round gives the same plate. The quarter turn keeps no direction in the plane, and its eigenvalues $i$ and $-i$ are not real. Each real number is equally far from both, so with a real shift neither of them is nearer. John Francis found a round that uses two such shifts at once and still calculates with real numbers only. Then the two numbers stay together in a small block of two rows, and one reads them from there.

By evening the tube had its five eigenvalues, and the bell rang with two clear tones. Then somebody below cleared his throat, for a long time. He had a plate too, he said. It had a million dials. He had not brought it, because there is no cloth on which one could spread it. What do you do with a plate that is too large to be taken apart?

## The road so far

![Figure 6. The way of the tale. The upper row tells why it works, the lower row how one makes it fast.](figs/06-en.svg)

Taking apart and putting together the other way round changes only the chair. The chair follows the powers of the plate. So without shifts the largest eigenvalue comes to the top and the smallest to the bottom. Mirrors do the coarse work once, and shifts make the rounds few.

::: {.verse}
**Round and Round**

| Unscrew the triangle and turn,
|     And swap the two about.
| The tones were always in the bell.
|     The rounds will bring them out.
|
| A shift will make the rattle fall
|     If it is near a tone.
| When there is nothing left to hear,
|     That corner stands alone.
:::

## The mathematical secret

> **A QR step.** Let $A$ be a real square matrix and $s$ a real number. Write $A-sI=QR$ with $Q^{\mathsf T}Q=I$ and $R$ upper triangular. Then
>
> $$A'=RQ+sI=Q^{\mathsf T}A\,Q,$$
>
> so $A'$ has the same eigenvalues as $A$.
>
> **What the turns collect.** Without shifts, $A^k=(Q_1\cdots Q_k)(R_k\cdots R_1)$.
>
> **Hessenberg form.** For each real $n\times n$ matrix there are $n-2$ reflections whose product $Q$ makes $Q^{\mathsf T}AQ$ zero below the first line under the diagonal. A QR step with turns in neighbouring coordinates keeps this form.
>
> **Speed.** Keep $s$ fixed, and let $\lambda_n$ be the eigenvalue nearest to $s$ and $\lambda_{n-1}$ the next one. If all distances from $s$ are different, the last number under the diagonal in the long run shrinks by the factor
>
> $$\frac{\lvert\lambda_n-s\rvert}{\lvert\lambda_{n-1}-s\rvert}$$
>
> in each step, apart from rare unlucky starts.

The letter $I$ is the plate that does nothing, with $1$ on the diagonal, and $Q^{\mathsf T}$ is $Q$ with rows and columns exchanged. The first claim needs no condition at all. It is two lines long: $R=Q^{\mathsf T}(A-sI)$, so $RQ+sI=Q^{\mathsf T}AQ-sQ^{\mathsf T}Q+sI$, and the last two terms cancel. The speed without a shift is the same formula with $s=0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $QR\to RQ$ | Oliver's bell | To move numbers to the diagonal without solving anything |
| $Q^{\mathsf T}AQ$ | Another chair, the same bell | To be sure that the eigenvalues stay |
| Hessenberg form | Three mirrors for five dials | To make each round cheap |
| Shift | Lifting the scale | To make the rounds few |
| Deflation | The last corner stands alone | To be finished some day |

Programs ask for eigenvalues when a bridge sways, when a molecule sings in the light, and when the wing of an aeroplane must not begin to flutter. For plates of moderate size they nearly all go round like this.

## Think about it

1. Do one round for the plate with the rows $(1,1)$ and $(1,0)$, without a shift. The first column has the length $\sqrt2$. Check your plate with the sum and the product.
2. A plate has the eigenvalues $8$, $4$ and $1$. Which of the two numbers under the diagonal goes to $0$ more slowly without a shift? By what factor does each one shrink?
3. Why can a round never turn a symmetric plate into one that is not symmetric?

::: {.answers}
**Answers.** 1. $Q$ has the columns $(1,1)$ and $(-1,1)$, divided by $\sqrt2$, and $R=Q^{\mathsf T}A$ has the rows $(2,1)$ and $(0,-1)$, divided by $\sqrt2$. So $RQ$ has the rows $(1.5,-0.5)$ and $(-0.5,-0.5)$. The sum of the corners is $1$ as before, and $1.5\cdot(-0.5)-0.25=-1$ is the old $1\cdot0-1\cdot1$. 2. The first shrinks by $\frac48=\frac12$, the second by $\frac14$. So the first one is slower. 3. The new plate is $Q^{\mathsf T}AQ$. If one exchanges rows and columns, one gets $Q^{\mathsf T}A^{\mathsf T}Q$, and this is the same plate if $A^{\mathsf T}=A$.
:::

## History notes

**Two people at the same time.** John Francis in England sent in his first paper on the QR algorithm in October 1959. Vera Kublanovskaya in Leningrad sent in hers in July 1960, and her papers came out in 1961 and 1962. Both had begun independently, and both had started from an earlier method of Heinz Rutishauser, with a second triangle in place of the turn. In 2000 the method of Francis was number six in a list of ten algorithms of the century.

*Source: G. Golub and F. Uhlig, The QR algorithm: 50 years later, IMA Journal of Numerical Analysis 29 (2009).*

**The man who did not know.** Francis left the subject after his papers, and from 1972 he worked as a systems engineer. In 2007 Gene Golub found him on the south coast of England. Francis was "entirely unaware and quite amazed" that so much had been built on his work.

*Source: G. Golub and F. Uhlig, The QR algorithm: 50 years later, IMA Journal of Numerical Analysis 29 (2009).*

**An example that said no.** At school Niels Henrik Abel believed that he had a formula for equations of degree five. The mathematician Ferdinand Degen asked him for an example with numbers, and while Abel worked it out, he found his own mistake. In 1824 he proved that no such formula exists, and had the work printed at his own expense.

*Source: J. J. O'Connor and E. F. Robertson, Niels Henrik Abel, MacTutor History of Mathematics, University of St Andrews.*
