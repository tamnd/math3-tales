---
title: Knock and Listen
form: 2
quote: "I have told you the same thing ten times now. I only said it louder."
by: "The wall, after the tenth knock"
---

At the end of a long passage stood a wall with two holes in it. Under the left hole somebody had written PUSH, and under the right one ANSWER. Behind it, said the man with the cough, was his machine with the million dials. Here one could not take anything apart. One could not even see it.

Alice asked for the plate. He shook his head. A plate with a million rows and a million columns has $10^{12}$ numbers. If Oliver wrote one number each second, day and night, he would need more than thirty thousand years. But nearly all of these numbers are $0$. Each gauge behind the wall hangs on five dials only. So for one push the machine has to do no more than five million small products, and that is quickly done.

So the wall can answer: one puts in a push $\mathbf b$, and out comes $A\mathbf b$. It cannot do more. How much can one learn from it?

![Figure 1. What one has: a wall that turns a push into an answer. The answer may be pushed in again.](figs/01-en.svg)

## Three knocks on a small wall

Beside the large wall there was a small one to practise on, with three dials. Alice pushed $(1,1,1)$ and got $(1,2,3)$. What next? She had no better idea than to push the answer in again. The wall said $(1,4,9)$. Once more, and it said $(1,8,27)$.

| Push number | In | Out |
|---:|---|---|
| 1 | $(1,1,1)$ | $(1,2,3)$ |
| 2 | $(1,2,3)$ | $(1,4,9)$ |
| 3 | $(1,4,9)$ | $(1,8,27)$ |

Written with the plate $A$ that nobody sees, the lists are $\mathbf b$, $A\mathbf b$, $A^2\mathbf b$ and $A^3\mathbf b$. They are four lists with three entries each. In a space with three directions four lists cannot be independent, this is from Chapter 1. So at the latest the fourth one is a mixture of the others. Alice called the three unknown shares $x$, $y$ and $z$, for $A^2\mathbf b$, $A\mathbf b$ and $\mathbf b$. Each dial gives one equation: $x+y+z=1$, then $4x+2y+z=8$, then $9x+3y+z=27$. Take each from the next, and there remain $3x+y=7$ and $5x+y=19$. So $x=6$, and then $y=-11$ and $z=6$:

$$A^3\mathbf b=6\,A^2\mathbf b-11\,A\mathbf b+6\,\mathbf b.$$

Three lists are not enough for such a mixture. If $(1,4,9)$ were $x\,(1,2,3)+y\,(1,1,1)$, the first two dials would ask for $x=3$ and the last two for $x=5$.

Bring all to one side, and it says that the recipe $t^3-6t^2+11t-6$ sends $\mathbf b$ to zero. This recipe is $(t-1)(t-2)(t-3)$. In Chapter 5 we saw that the roots of the shortest recipe which silences a push are eigenvalues. So Alice told the man that his small machine has the eigenvalues $1$, $2$ and $3$. He looked at his drawing and nodded. Behind the small wall the dials do not disturb each other, and the machine multiplies the first by $1$, the second by $2$ and the third by $3$.

All that one can reach with the first $k$ lists of this kind, and with their mixtures, has a name. It is the **Krylov space** $\mathcal K_k(A,\mathbf b)$, which all combinations of $\mathbf b,A\mathbf b,\dots,A^{k-1}\mathbf b$ make up.

## What a knock does not hear

Oliver pushed $(1,1,0)$, because he had only two fingers free. Out came $(1,2,0)$, then $(1,4,0)$. And already $(1,4,0)=3\,(1,2,0)-2\,(1,1,0)$. That gives the recipe $t^2-3t+2=(t-1)(t-2)$. Of the eigenvalue $3$ no trace. The push had no part in the third direction, so the wall could not say anything about it, however often he knocked.

So a knock tells the truth, but perhaps not the whole truth. A push in which each eigenvector has a part is a better start, and a push from chance nearly always is one.

## The tenth time

If three knocks are good, ten must be better. Oliver filled slip after slip with answers and hung them on a string. The tenth one was $(1,1024,59\,049)$. Then the string tore.

He wished to sort the slips by eye. But the late ones all looked alike: a large number on the third dial, and on the others next to nothing. The reason is the power method again. Each knock multiplies the third dial by $3$ and the others only by $1$ and $2$, so the directions all lean to the same side. If one divides each slip by its largest number, slips nine and ten are

$$(0.00005,\,0.0260,\,1)\quad\text{and}\quad(0.00002,\,0.0173,\,1).$$

![Figure 2. The answers after 0, 1, 2, 3 and 10 knocks. Each is divided by its largest number, so that only its direction is seen.](figs/02-en.svg)

On paper these are still different directions. But two arrows that lean so close are a bad basis. Each further knock brings them closer, until an engine that rounds sees one arrow in place of two.

::: {.verse}
**Ten Knocks**

| I gave the wall a little push,
|     It gave me back a sound.
| I pushed the sound into the wall,
|     And so it went around.
|
| The first few told me something new.
|     The tenth was loud and long,
| But all that it could tell me then
|     Was one old note, made strong.
|
| So now I take each answer first
|     And strike out what I know.
| The little that is left of it
|     Is where I want to go.
:::

## Strike out what you know

The better way is to clean each answer at once, before one pushes it in again. One takes away its shadows on all earlier arrows, as with Gram and Schmidt in Chapter 10 of A1, and gives the rest the length $1$. What is pushed is then always a new direction at a right angle to all the old ones.

On the small wall it goes like this. Start with $\mathbf q_1=(1,1,1)/\sqrt3$. The answer is $(1,2,3)/\sqrt3$. Its shadow on $\mathbf q_1$ is $2\,\mathbf q_1$, and the rest is $(-1,0,1)/\sqrt3$. With length $1$ this is $\mathbf q_2=(-1,0,1)/\sqrt2$. The next round gives $\mathbf q_3=(1,-2,1)/\sqrt6$. The three arrows span the same spaces as before, but they stand apart as widely as arrows can.

![Figure 3. The first round, seen in the plane of the two arrows. The answer falls apart into its shadow on the old arrow and a new direction. All numbers here are multiplied by √3.](figs/03-en.svg)

The numbers that one takes away are not rubbish. One writes them into a small plate: in column $j$ the shadows of the answer $A\mathbf q_j$ on $\mathbf q_1,\mathbf q_2,\dots$, and below them the length of the rest. For the small wall it is

$$T=\begin{pmatrix}2&\sqrt{2/3}&0\\\sqrt{2/3}&2&\sqrt{1/3}\\0&\sqrt{1/3}&2\end{pmatrix}.$$

This is the machine behind the wall, described from the chair $\mathbf q_1,\mathbf q_2,\mathbf q_3$, so it has the same eigenvalues $1$, $2$ and $3$. And it has the form of Hessenberg at once, without any mirror, because the answer to $\mathbf q_j$ needs only one new direction. This way of knocking is the **Arnoldi method**.

If $A$ is symmetric, there is less to do. Then $\mathbf q_i\cdot A\mathbf q_j=A\mathbf q_i\cdot\mathbf q_j$. The arrow $A\mathbf q_i$ lies in the span of the first $i+1$ arrows, and so it is at a right angle to $\mathbf q_j$ as soon as $i+1<j$. So all shadows are $0$, except those on the last two arrows. One may forget the older ones, and this saves much room if an arrow has a million entries. This is the **Lanczos method**. With an engine that rounds one has to watch over the right angles, for they get lost in time, and then eigenvalues appear twice.

## Ten knocks for a hundred and two dials

One need not go on to the end. After $k$ knocks one has a small plate with $k$ rows. Its eigenvalues are called **Ritz values**, and the QR rounds of the last tale find them. On the small wall the first is $2$. After two knocks they are $2-0.816$ and $2+0.816$. After three they are $1$, $2$ and $3$.

To see it on a larger scale, Alice asked for a wall with $102$ dials. Its eigenvalues are known, so that one can compare: a hundred of them lie evenly between $0$ and $2$, and then there are $2.5$ and $3$. The push has $1$ on each dial.

| Knocks | Largest Ritz value | Second largest |
|---:|---:|---:|
| 2 | 1.758 | 0.491 |
| 4 | 2.873 | 1.707 |
| 6 | 2.989 | 2.227 |
| 8 | 2.9999 | 2.490 |
| 10 | 2.999999 | 2.4998 |

![Figure 4. The Ritz values after 1 to 20 knocks. On the right the true eigenvalues of the wall with 102 dials. The two largest are found first.](figs/04-en.svg)

After ten knocks the two largest eigenvalues are there. Those in the crowd between $0$ and $2$ are still on their way. Why the largest first? In Chapter 13 each arrow $\mathbf v$ of length $1$ had a height, $\mathbf v\cdot A\mathbf v$, and for a symmetric plate the greatest height is the largest eigenvalue. The largest Ritz value is the greatest height among the arrows of the Krylov space only. So it is never too large, and it can only grow when the space grows. And the space also contains $A^{k-1}\mathbf b$, the arrow of the power method. So it is never worse than the power method, and as a rule much better. With the smallest eigenvalue it is the same the other way round. So the outer eigenvalues show early, above all those that stand alone.

## Down into the bowl

The man with the cough scratched his head. That was all well and good, but in fact he had wanted to solve a system, $A\mathbf x=\mathbf b$. Can one do this too by knocking?

One can, if $A$ is symmetric and all its eigenvalues are positive. With one dial the system is $ax=b$. The curve $\frac12ax^2-bx$ has the slope $ax-b$, so its lowest point is the solution. With more dials the curve becomes a bowl over the space of all $\mathbf x$. Its height is $\frac12\,\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$. Its slope along dial $i$ is entry $i$ of $A\mathbf x-\mathbf b$, and here one needs that $A$ is symmetric. At the lowest point there is no slope, so this point is the solution.

In step $k$ one goes to the lowest point that the Krylov space $\mathcal K_k(A,\mathbf b)$ has. Take

$$A=\begin{pmatrix}4&1\\1&3\end{pmatrix},\qquad\mathbf b=\begin{pmatrix}1\\2\end{pmatrix}.$$

First one may only walk along $\mathbf b$, so to the points $s\,\mathbf b$. There the height is $10s^2-5s$, because $\mathbf b\cdot A\mathbf b=20$ and $\mathbf b\cdot\mathbf b=5$. It is lowest at $s=\frac14$, which is the point $(\frac14,\frac12)$. After the second step the space is the whole plane, so the step ends at the lowest point of all, $(\frac1{11},\frac7{11})$. And indeed $\frac4{11}+\frac7{11}=1$ and $\frac1{11}+\frac{21}{11}=2$.

![Figure 5. The bowl from above, with lines of equal height. The axes are the two dials of x. Two steps lead to the lowest point.](figs/05-en.svg)

This is the **conjugate gradient method**. Each step needs one knock, and the method remembers only a handful of arrows. That it finds the lowest point of each Krylov space although it has forgotten the older arrows, we take on trust; the proof is in volume C3. On paper it ends after $n$ steps at the latest. But it is near enough long before, and this is what the man needs. For each further digit it takes about $\sqrt\kappa$ steps, with the condition number $\kappa$ of Chapter 13; this too we take on trust. If $\kappa$ is $10\,000$, this is about a hundred knocks, and the number of dials does not appear at all.

The man went away with his slips and coughed contentedly. Gilmirk looked at the wall for a while. One must wait for each answer, he said, before one can push again. Could one not push in many things at once, just as they come to hand? Oliver already had something in his pocket that rattled. What if one lets chance do the knocking?

## The road so far

![Figure 6. The way of the tale. The upper row is about asking, the lower row about using the answers.](figs/06-en.svg)

A machine that one cannot see can still be asked. Its answers to one push and to the answers of that push contain the eigenvalues that the push has touched. If one cleans each answer before the next knock, one gets a small plate, and the outer eigenvalues show in it early.

::: {.verse}
**What the Wall Kept Quiet**

| You need not see the works inside,
|     Nor open up the wall.
| But what your knock has never touched
|     It will not say at all.
|
| The outer tones come early on,
|     The inner ones come late.
| If outer tones are all you want,
|     You need not stand and wait.
:::

## The mathematical secret

> **Krylov space.** For an $n\times n$ matrix $A$ and $\mathbf b\ne\mathbf 0$ let
>
> $$\mathcal K_k(A,\mathbf b)=\operatorname{span}\{\mathbf b,A\mathbf b,\dots,A^{k-1}\mathbf b\}.$$
>
> **Arnoldi.** If one makes each new arrow orthogonal to the earlier ones and gives it length $1$, then $\mathbf q_1,\dots,\mathbf q_k$ is an orthonormal basis of $\mathcal K_k(A,\mathbf b)$, as long as no rest is zero. With $Q_k=(\mathbf q_1\cdots\mathbf q_k)$ the matrix
>
> $$H_k=Q_k^{\mathsf T}A\,Q_k$$
>
> is a Hessenberg matrix. If the next rest is zero, each eigenvalue of $H_k$ is an eigenvalue of $A$.
>
> **Lanczos.** If $A$ is symmetric, $H_k$ is symmetric too, and it has numbers only on the diagonal and directly beside it. Its largest eigenvalue does not fall when $k$ grows, and it never goes above the largest eigenvalue of $A$.
>
> **Conjugate gradients.** If $A$ is symmetric with positive eigenvalues, the method finds in exact arithmetic the point of $\mathcal K_k(A,\mathbf b)$ where $\frac12\mathbf x\cdot A\mathbf x-\mathbf b\cdot\mathbf x$ is smallest. This point is the solution of $A\mathbf x=\mathbf b$ for some $k\le n$.

The word span means all combinations of the arrows in the braces. The matrix $Q_k$ has $n$ rows and only $k$ columns, so $H_k$ is a small square plate. Its eigenvalues are the Ritz values. The plate $T$ of the tale is $H_3$ for the small wall. A rest of zero is good news: then the space holds all that this push can reach.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\mathbf b,A\mathbf b,A^2\mathbf b,\dots$ | The answer is pushed in again | To ask a machine that one cannot see |
| Krylov space | All that one push can reach | To know what the answers can tell |
| Arnoldi, Lanczos | Strike out what you know | To keep the arrows apart |
| Ritz values | Ten knocks for $102$ dials | To find the outer eigenvalues early |
| Conjugate gradients | Two steps down into the bowl | To solve a large system |

Whoever works with the heat in an engine block or with the air around a wing has plates with millions of rows. There one knocks.

## Think about it

1. A wall answers the push $(1,1)$ with $(3,1)$, and $(3,1)$ with $(7,3)$. Find the mixture $(7,3)=p\,(3,1)+q\,(1,1)$ and with it the two eigenvalues.
2. A machine with four dials moves each list one place on: $(a,b,c,d)$ becomes $(0,a,b,c)$. What can one reach from the push $(1,0,0,0)$, and what from $(0,0,1,0)$?
3. Somebody pushes, and the answer is the push itself times $5$. What does he know now, and what can he not learn by further knocks of this kind?

::: {.answers}
**Answers.** 1. From $3p+q=7$ and $p+q=3$ one gets $p=2$ and $q=1$. The recipe is $t^2-2t-1$, and the eigenvalues are $1+\sqrt2$ and $1-\sqrt2$. 2. From $(1,0,0,0)$ one gets all four directions one after the other, so the whole space. From $(0,0,1,0)$ one reaches only the third and the fourth direction, and after that the answer is zero. 3. The push is an eigenvector with the eigenvalue $5$. The Krylov space has only one direction, and all further answers are multiples of the same push. He needs another push.
:::

## History notes

**The engineer and his ships.** Aleksei Krylov taught at the Maritime Academy in Saint Petersburg for almost fifty years, and many shipbuilders were his students. In 1931 he found a new method for the equation whose roots tell how fast a mechanical system swings. The spaces of this tale bear his name.

*Source: J. J. O'Connor and E. F. Robertson, Aleksei Nikolaevich Krylov, MacTutor History of Mathematics, University of St Andrews.*

**Found twice.** Magnus Hestenes in Los Angeles and Eduard Stiefel in Zurich found the method of conjugate gradients independently. In December 1952 they published it together. Their paper says at the start that it gives the solution in $n$ steps.

*Source: M. R. Hestenes and E. Stiefel, Methods of Conjugate Gradients for Solving Linear Systems, Journal of Research of the National Bureau of Standards 49 (1952).*
