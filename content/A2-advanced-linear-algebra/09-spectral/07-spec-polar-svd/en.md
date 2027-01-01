---
title: A Crate from the Hall of Gates
form: 2
quote: "They told me it was for life. It lasted from Tuesday to Thursday."
by: "Nail number twenty-six, about its career"
---

Under the casting there was a second lid, held down by twenty-six nails.

The turner fetched his pincers, sat down beside the crate and began. "One," he said, and dropped it into his cap. Something heavy lay below. Until he got there, the children could have the casting.

$$T=\begin{pmatrix}-1&-2\\2&1\end{pmatrix}$$

It had no chalk mark. With the machine first and then its partner one gets $\begin{pmatrix}5&4\\4&5\end{pmatrix}$, and in the other order $\begin{pmatrix}5&-4\\-4&5\end{pmatrix}$. These are not the same, so the machine is not normal, and it can have no good set-up. It keeps no real line either. For that a push $(x,y)$ would need $x^2+xy+y^2=0$, and only the vector $0$ can do this.

Oliver closed the case. "Then there isn't a right angle in it anywhere," he said, and he used the machine to hold the door open.

## Looking for a cross

He could prove it, too. He knocked along two rods at a right angle, $(1,0)$ and $(0,1)$, and the answers were $(-1,2)$ and $(-2,1)$. Their inner product is $2+2=4$ and not $0$, so the cross came out skew. He turned the rods a little, and it became worse.

Alice sat on the doorstep and turned them a little more.

| Cross that goes in | Cross that comes out | Inner product |
|---|---|---:|
| (1, 0) and (0, 1) | (−1, 2) and (−2, 1) | 4 |
| (2, 1) and (−1, 2) | (−4, 5) and (−3, 0) | 12 |
| (1, 2) and (−2, 1) | (−5, 4) and (0, −3) | −12 |

First $12$ and then $-12$. If the rods are turned slowly from the one to the other, the inner product does not jump, so on the way it must be $0$ somewhere. Halfway lie $(1,1)$ and $(-1,1)$. Their answers are $(-3,3)$ and $(-1,-1)$, and $3-3=0$. A right angle goes in, and a right angle comes out.

![Figure 1. Three crosses go in, and below them is what comes out. In the middle the right angle is still there.](figs/01-en.svg)

It is the same with each casting that has two dials. Turn a cross by a quarter. It is the same cross again, only one arm points the other way, and so the inner product has the other sign. And whoever changes the sign without a jump must pass $0$.

With more dials one cannot turn and wait like this, but there is another way, and it says at once where to look. For two pushes $\mathbf u$ and $\mathbf v$ the partner lets us carry the machine to the other side:

$$\langle T\mathbf u,T\mathbf v\rangle=\langle\mathbf u,T^{*}T\,\mathbf v\rangle$$

And $T^{*}T$ is a positive machine, whatever $T$ is. It has a good set-up. If $\mathbf u$ and $\mathbf v$ are two of its rods, then $T^{*}T\,\mathbf v$ lies on the line of $\mathbf v$, and the right side is $0$. Here these are the rods $(1,1)$ and $(1,-1)$, which had lain on the bench all week.

## The same lengths as yesterday

Yesterday's casting lay there too. It was the positive root of the first plate above, that is $P=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, and so $P\cdot P=T^{*}T$. Alice gave the same pushes to both machines.

| Push | Answer of $P$ | Answer of $T$ | Squared length, $P$ | Squared length, $T$ |
|---|---|---|---:|---:|
| (1, 0) | (2, 1) | (−1, 2) | 5 | 5 |
| (0, 1) | (1, 2) | (−2, 1) | 5 | 5 |
| (1, 1) | (3, 3) | (−3, 3) | 18 | 18 |
| (1, −1) | (1, −1) | (1, 1) | 2 | 2 |
| (2, −1) | (3, 0) | (0, 3) | 9 | 9 |

The lengths are equal in each line, and so it is for each push:

$$\|T\mathbf v\|^2=\langle\mathbf v,T^{*}T\mathbf v\rangle=\langle\mathbf v,P\,P\,\mathbf v\rangle=\|P\mathbf v\|^2$$

So to get from the answer of $P$ to the answer of $T$, nothing has to be pulled any more. But does one and the same machine do this for all pushes? Alice looked at the two rods. On $(1,1)$ the answers are $(3,3)$ and $(-3,3)$, and on $(1,-1)$ they are $(1,-1)$ and $(1,1)$. So she needed a machine $U$ with

$$U\begin{pmatrix}1\\1\end{pmatrix}=\begin{pmatrix}-1\\1\end{pmatrix},\qquad U\begin{pmatrix}1\\-1\end{pmatrix}=\begin{pmatrix}1\\1\end{pmatrix}.$$

There is such a machine, the quarter turn to the left. On the two rods $T$ does the same as first $P$ and then $U$. Each push is a piece along the one rod plus a piece along the other, and machines carry sums to sums. So it is the same on each push:

$$\begin{pmatrix}-1&-2\\2&1\end{pmatrix}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

![Figure 2. The answers of P (blue) and of T (orange) to three pushes. Each pair lies on one circle, a quarter turn apart.](figs/02-en.svg)

So the casting was yesterday's stretch, and afterwards somebody had turned it. The minus in the wrong place came from the turn.

It goes like this for each machine $T$. Take rods $\mathbf q_1,\mathbf q_2,\dots$ of length $1$ on which $P$ has the numbers $s_1,s_2,\dots$. We have seen that the answers $T\mathbf q_k$ are at right angles to each other, and $T\mathbf q_k$ has the length $s_k$, as $P\mathbf q_k$ has. Divide each answer by its number. That gives a second set of rods of length $1$ at right angles, and $U$ is the machine that carries the first set to the second. If some $s_k$ is $0$, the answer is $0$ too, and then we take for it any rod that is at right angles to the others. By Pythagoras $U$ keeps all lengths, and $T$ is first $P$ and then $U$.

With real numbers $U$ need not be a turn. It can also be a mirror: $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ has the stretch that does nothing, and behind it stands the mirror itself. Professor Abel compared all this with the turning numbers, for each of them is a size and then an angle. He called it the **polar decomposition**, $T=U\,P$.

![Figure 3. A round disc goes through the stretch and then through the turn. The rods are at right angles all the way.](figs/03-en.svg)

## Which one goes first

::: {.verse}
**Stretch and Turn**

| Said Stretch to Turn: "I do the work,
|     I pull them three times long.
| You come behind and give a jerk
|     And make it look all wrong."
|
| Said Turn to Stretch: "I pull at none,
|     I keep each length and square.
| But when your heavy work is done,
|     It's I who bring it there."
|
| They changed their places for a day.
|     No arrow's aim was true,
| For sock and shoe go on one way:
|     First sock, and then the shoe.
:::

If the casting is turned first and then goes through yesterday's stretch, the result is $\begin{pmatrix}1&-2\\2&-1\end{pmatrix}$, another machine. Whoever wants to turn first needs another stretch for it, namely $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$. That is the positive root of $\begin{pmatrix}5&-4\\-4&5\end{pmatrix}$, the plate of the other order. So a casting has one stretch for the front and one for the back. They are the same when both orders give the same plate, and that was the chalk mark. For a marked machine the stretch and the turn may change places.

![Figure 4. What becomes of the disc if the two change places. Without a mark the order counts.](figs/04-en.svg)

Is there a choice in this? Not with the stretch. If $T=U\,P$, then $T^{*}T=P\,U^{*}U\,P=P\,P$, so $P$ is a positive root, and there is only one. The turn can be read off from $P\mathbf v$ and $T\mathbf v$, as long as $P$ presses nothing flat. Take the flat machine $\begin{pmatrix}1&0\\0&0\end{pmatrix}$. It is its own stretch, and nothing ever leaves the first dial. Behind it one can put the machine that does nothing, or a mirror that reverses the second dial, and nobody will see a difference.

## Only averages

The turner put down his pincers. He had had enough of roots since the belt, and he asked if one could find the turn without one.

One can. Write down the inverse of $T$ and exchange its rows and columns. Call this the turned inverse (it is the transpose of the inverse). Then take the mean of it and $T$, number by number:

$$\frac12\left[\begin{pmatrix}-1&-2\\2&1\end{pmatrix}+\begin{pmatrix}\tfrac13&-\tfrac23\\\tfrac23&-\tfrac13\end{pmatrix}\right]=\begin{pmatrix}-\tfrac13&-\tfrac43\\\tfrac43&\tfrac13\end{pmatrix}$$

Do the same with the result, and so on. Why does this find the turn? The inverse of $U\,P$ turns back first, and then it stretches by $\frac1s$ where $P$ stretches by $s$. Exchange rows and columns, and the order is reversed and the turn goes forward again. So the turned inverse is the same $U$ behind a stretch on the same rods, by $\frac1s$ and not by $s$. The mean has the same $U$ once more, and the stretch is now $\frac12\left(s+\frac1s\right)$. The $3$ becomes $\frac12\left(3+\frac13\right)=\frac53$, and the $1$ stays.

A small stretch jumps up at first: $0.2$ becomes $2.6$. But from the first step on no number is below $1$. For $s$ above $1$ the number $\frac1s$ lies below $1$, so the mean has less than half of the distance from $1$ that $s$ had.

| Step | Stretch on (1, 1) | Stretch on (1, −1) |
|---:|---:|---:|
| 0 | 3 | 1 |
| 1 | 1.66667 | 1 |
| 2 | 1.13333 | 1 |
| 3 | 1.00784 | 1 |
| 4 | 1.00003 | 1 |

After four steps the stretch differs from $1$ by $0.00003$, and what is left is the turn, nearly. A flat machine has no inverse, and there the method stops before it has begun.

![Figure 5. The stretch on (1, 1) in blue and its inverse in orange. The mean of both is the stretch of the next row.](figs/05-en.svg)

## Nail number twenty-six

The lid came off. In the straw stood three small brass machines on wheels, and Alice knew each scratch on them. They were her own. In Chapter 13 of A1 she had built them in a garden shed, and the three together had done the work of a thousand machines: one that turns, one that stretches along the dials only, and one more that turns. On top lay a slip of paper. *No longer needed. We have forgotten the order.*

The order was on the bench. The stretch $P$ pulls along slanting rods, and the brass machine can only pull along its dials. So first the cross of $(1,1)$ and $(1,-1)$ must be turned onto the dials, then pulled by $3$ and by $1$, and then turned to where it comes out. Turn, stretch, turn. In the garden she had known it for real numbers only. The reason that she had now holds for complex numbers too.

The three together need no dials at all. One cross goes in and another cross comes out:

| Arm | goes in along | comes out along | times |
|---|---|---|---:|
| 1 | (1, 1) | (−1, 1) | 3 |
| 2 | (1, −1) | (1, 1) | 1 |

The two numbers $3$ and $1$ are the **singular values** of the casting, the numbers of its stretch $P$. Each push is so much of the first arm and so much of the second. For instance $(2,0)$ is $(1,1)+(1,-1)$, so its answer is $(-3,3)+(1,1)=(-2,4)$, and the plate says the same.

![Figure 6. The two crosses of the casting. They tell where each arm goes and how long it becomes.](figs/06-en.svg)

## The road so far

![Figure 7. What one can say of each machine.](figs/07-en.svg)

Now the turner had his answer to the question with which the week had begun. Which machines let you choose axes at right angles? If the same rods must do in front and behind, only those with the mark. If he may use two set-ups, one in front and one behind, then all of them. He took the casting away from the door, picked one of the twenty-six nails out of his cap, and hung a second square beside the first.

To the children he gave two rods, tied together at a right angle with string. What happens to the four numbers on a plate if one turns them slowly by hand?

## The mathematical secret

> **Polar decomposition:** let $T$ be an operator on a real or complex inner product space of finite dimension. Then $T=U\,P$, where $P$ is positive and $U$ is unitary (over the real numbers: orthogonal).
>
> **What is unique:** always $P=\sqrt{T^{*}T}$. If $T$ is invertible, $U=T\,P^{-1}$ is unique too. If not, one can choose what $U$ does with the vectors at right angles to the range of $P$, as long as $U$ remains unitary.
>
> **Singular value decomposition:** there are orthonormal bases $\mathbf e_1,\dots,\mathbf e_n$ and $\mathbf f_1,\dots,\mathbf f_n$ and numbers $\sigma_1\ge\dots\ge\sigma_n\ge0$ with
> $$T\mathbf v=\sigma_1\langle\mathbf e_1,\mathbf v\rangle\,\mathbf f_1+\dots+\sigma_n\langle\mathbf e_n,\mathbf v\rangle\,\mathbf f_n.$$
> The $\sigma_k$ are the eigenvalues of $\sqrt{T^{*}T}$.
>
> **Normal:** for a polar decomposition $T=U\,P$, the operator $T$ is normal if and only if $U\,P=P\,U$.
>
> **The method of the means:** for an invertible $T$, start with $X_0=T$ and set $X_{k+1}=\frac12\left(X_k+(X_k^{-1})^{*}\right)$. Then $X_k$ tends to $U$.

How to read the signs: $\sqrt{T^{*}T}$ is the one positive root from the tale of the belt. The $\mathbf e_k$ are orthonormal eigenvectors of $P$, and $\mathbf f_k=U\mathbf e_k$. The $\sigma_k$ are the singular values. In the method each of them follows the rule that makes $\frac12\left(s+\frac1s\right)$ out of $s$, and this tends to $1$ for each $s>0$. Near the end the number of correct digits about doubles with each step. That the method also suits plates whose stretches are very unequal is shown in the handbook, with a small change that saves steps.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Some cross stays a cross | 12, then 0, then −12 | Find a right angle in any machine |
| Equal lengths | Blue and orange lie on one circle | See that no stretch is missing any more |
| First stretch, then turn | The sock and the shoe | Understand a machine without a mark |
| The mean with the turned inverse | 3, 1.67, 1.13, 1.01 | Get the turn without a root |
| One cross in, another out | Two squares on the wall | Take apart any machine |

## Think about it

1. Take $\begin{pmatrix}0&-2\\1&0\end{pmatrix}$ apart into a stretch and a turn.
2. Do the same with $\begin{pmatrix}-2&0\\0&3i\end{pmatrix}$. May the two parts change places?
3. Do two steps with the rule $\frac12\left(s+\frac1s\right)$, once from $s=2$ and once from $s=\frac12$. What do you notice?

::: {.answers}
**Answers.** 1. The machine and then its partner give $\begin{pmatrix}1&0\\0&4\end{pmatrix}$, so the stretch is $\begin{pmatrix}1&0\\0&2\end{pmatrix}$. The turn after it is the quarter turn $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. 2. The stretch is $\begin{pmatrix}2&0\\0&3\end{pmatrix}$ and the other part is $\begin{pmatrix}-1&0\\0&i\end{pmatrix}$, which keeps all lengths. Both are diagonal, so they may change places, and the machine is normal. 3. Both go to $\frac54$ and then to $\frac{41}{40}$. A stretch by $2$ and one by $\frac12$ have the same mean with their inverses. So after the first step no stretch is smaller than $1$.
:::

## History notes

**The bed of Procrustes.** In an old Greek story the robber Procrustes tied his victims to an iron bed. Whoever was too short for it was stretched, and whoever was too long was cut. A problem about matrices is named after him. Two tables of numbers are given, and one looks for the machine without any stretch that brings the one as close as possible to the other. The solution is the factor $U$ in the polar decomposition of a product of the two tables. Chemists use the same factor to straighten skew vectors. Of all matrices with orthonormal columns, none is closer to the matrix it comes from.

*Source: Nicholas J. Higham, "What Is the Polar Decomposition?", nhigham.com, 28 July 2020.*
