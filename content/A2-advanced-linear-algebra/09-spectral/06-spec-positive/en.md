---
title: Half a Stretch
form: 2
quote: "Whoever does the same thing twice should take care that he doesn't have to apologise in the middle."
by: "The gatekeeper of the Dark Works, about doors"
---

The belt of the lathe was older than the turner and had won the right to refuse.

It is a leather belt, and it drives the spindle. For small work it is excellent. At a stretch by nine it squeals, slips off and lies under the bench. But the order was there, and it wanted nine:

$$P=\begin{pmatrix}5&4\\4&5\end{pmatrix}$$

This machine makes $(1,1)$ into $(9,9)$ and leaves $(1,-1)$ as it is. "Two passes," said the turner. "The same casting twice. Which casting?"

## Not four and a half

They needed a machine that gives $P$ when it is used twice. Half a machine, so to speak. Alice took the half of each number, $2.5$ and $2$, and tried it on $(1,1)$. After the first pass it was $(4.5,\,4.5)$, and after the second $(20.25,\,20.25)$. On this line that is more than twice as much as ordered. On the line of $(1,-1)$ the same machine has the number $2.5-2=0.5$, and after two passes only a quarter was left.

A stretch is a multiplication, and whoever multiplies twice by the same number and wants $9$ must take $3$. Half of a stretch by nine is a stretch by three. In numbers this is called the square root, and in machines as well: a **root** of $P$ is a machine $R$ with $R\cdot R=P$.

![Figure 1. The push (1, 1) after two passes. With 4.5 each it goes past the 9, with 3 each it comes out right.](figs/01-en.svg)

## Two answers to one question

They now worked separately, Alice at the bench and Oliver on the floor. Alice wanted the number $3$ on the line of $(1,1)$ and the number $1$ on the line of $(1,-1)$, and she knew the plate for that. It had been in the box of the last tale. Oliver tried small whole numbers until something fitted.

$$\text{Alice: }\begin{pmatrix}2&1\\1&2\end{pmatrix}\qquad\text{Oliver: }\begin{pmatrix}1&2\\2&1\end{pmatrix}$$

| Start | Alice, 1 pass | Alice, 2 passes | Oliver, 1 pass | Oliver, 2 passes |
|---|---|---|---|---|
| (1, 0) | (2, 1) | (5, 4) | (1, 2) | (5, 4) |
| (0, 1) | (1, 2) | (4, 5) | (2, 1) | (4, 5) |

Oliver looked at his slip and asked where the mistake was. The turner calculated it once more.

"There is none, lad," he said.

![Figure 2. From (1, 0) to (5, 4) in two passes. The two machines agree at the end, but not halfway.](figs/02-en.svg)

How can both be right? On $(1,1)$ both machines have the number $3$. But on $(1,-1)$ Alice has the number $1$ and Oliver the number $-1$, for his machine makes $(-1,1)$ out of it. Two passes give $1\cdot1$ or $(-1)\cdot(-1)$, and that is the same.

So on each of the two lines there is a choice of the sign, and this makes four roots. There are no others. Let $R$ be any root of $P$. Both $R\,P$ and $P\,R$ are $R$ used three times, so $R$ and $P$ commute. We know from the last tale that $R$ then keeps the rooms of $P$. These rooms are the two lines, so $R$ has a number on each of them. Used twice, it must give $9$ on the first line and $1$ on the second. So the first number is $3$ or $-3$, and the second is $1$ or $-1$.

| Number on (1, 1) | Number on (1, −1) | Plate |
|---:|---:|---|
| 3 | 1 | $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ |
| 3 | −1 | $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ |
| −3 | 1 | $\begin{pmatrix}-1&-2\\-2&-1\end{pmatrix}$ |
| −3 | −1 | $\begin{pmatrix}-2&-1\\-1&-2\end{pmatrix}$ |

## Against itself

There were four castings, and the turner wanted one. "Take the one that you can stop halfway," said Professor Abel.

The turner knew at once what he meant. If the belt slips after the first pass, the work lies there half done. With Alice's machine the push $(1,-1)$ then lies where it was. With the one of Oliver it points the other way, and whoever does not know it runs into the chisel with it.

This can be seen on a gauge. For a push $\mathbf v$ and a machine $T$ it shows $\langle\mathbf v,T\mathbf v\rangle$, the inner product of the push with its own answer. If the reading is negative, the angle between them is larger than a right angle, and the answer points backwards. We say then that the machine turns the push against itself.

| Push | Reading, Alice | Reading, Oliver |
|---|---:|---:|
| (1, 1) | 6 | 6 |
| (1, 0) | 2 | 1 |
| (1, −1) | 2 | −2 |
| (2, −1) | 6 | −3 |

![Figure 3. The push (1, −1) after the first pass. For Alice it stays, for Oliver it is turned against itself.](figs/03-en.svg)

For Alice no reading is ever negative, and one need not try all pushes to know it. Split a push into its two pieces on the rods, and let their squared lengths be $p$ and $q$. As the rods are at right angles, the reading is $3p+1q$. For Oliver it is $3p-1q$. Squared lengths are not negative. So the numbers on the rods decide: if none of them is negative, no reading is.

A self-adjoint machine whose reading is never negative is called **positive**. The word does not mean that the numbers on the plate are positive. All four on Oliver's plate are, and the machine is not. And $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$ is positive, for it has the numbers $1$ and $3$ on the same two rods. The number $0$ is allowed. The projection that drops each push at a right angle onto a line has the numbers $1$ and $0$, and it is positive.

::: {.verse}
**The Belt**

| I'm leather, and I'm fifty-three,
|     And I was never strong.
| Don't hang a stretch by nine on me:
|     I'll slip, and sing a song.
|
| But give me three, and three again,
|     And nine is what you get.
| With four and a half it's ten and ten,
|     And then a quarter yet.
|
| And let no piece lie back to front
|     When I slip off halfway.
| I'm old, and so I may be blunt:
|     It happens every day.
:::

## Only one

Among the four roots of $P$ exactly one is positive, the one of Alice, for it alone has no negative number.

Is it always so? Oliver, who had tasted being right, looked for a machine with more roots, and found the one that does nothing. A mirror is a root of it, for whoever is mirrored twice looks as before. For example

$$\begin{pmatrix}\tfrac35&\tfrac45\\\tfrac45&-\tfrac35\end{pmatrix}\begin{pmatrix}\tfrac35&\tfrac45\\\tfrac45&-\tfrac35\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}.$$

And since a mirror can be hung on each line through the middle, the machine that does nothing has infinitely many roots.

![Figure 4. Three of the mirrors. Each one returns the dot to its place at the second pass.](figs/04-en.svg)

But a mirror turns the push across it against itself, with the number $-1$. So no mirror is positive. What would a positive root look like? On good rods it has only numbers that are not negative, and their squares must be $1$. So all of them are $1$, and it does nothing either. There is one positive root here as well.

It goes in the same way for each positive machine $T$. Let $R$ be a positive root of it, and let a rod $\mathbf v$ of $R$ have the number $r$. Then $T\mathbf v=R(R\mathbf v)=r^2\,\mathbf v$. So this rod lies in the room of $T$ for the number $r^2$, and $r$ must be the root of this number that is $0$ or more. Of these there is only one. So $R$ has no choice: in the room of $T$ for the number $9$ it multiplies by $3$, in the room for $4$ by $2$, in the room for $0$ by $0$. This one root is written $\sqrt T$.

## Four grains of brass

The customer who had ordered the $P$ came in person. He makes snow globes, and he wanted clouds in them that lie aslant. The turner shook four grains of brass on the bench, at $(1,1)$, $(1,-1)$, $(-1,1)$ and $(-1,-1)$. The average of the square of the first number is $1$ here, that of the second also, and the average of the product of the two is $0$. That is a cloud without a direction.

Then he sent them through Alice's casting, one pass only. They came out at $(3,3)$, $(1,-1)$, $(-1,1)$ and $(-3,-3)$. The average of the squares was now $\frac{9+1+1+9}4=5$ for both numbers, and that of the products $\frac{9-1-1+9}4=4$. One may write such averages as a plate, those of the squares on the diagonal and that of the product in the two other corners. Before the pass it was $\begin{pmatrix}1&0\\0&1\end{pmatrix}$, and after it $\begin{pmatrix}5&4\\4&5\end{pmatrix}$, which is $P$. The $4$ says that the two numbers of a grain tend to be large together and small together, so the cloud lies aslant along $(1,1)$. Whoever orders a cloud with the plate $P$ needs one pass of the root.

![Figure 5. Four grains and a cloud of them, before and after one pass with the root of P.](figs/05-en.svg)

"And with mine?" asked Oliver. With his the grains lay on the same four places, only two of them had changed places, so the averages were the same. For a cloud each of the four roots will do.

## The road so far

![Figure 6. How the root is found.](figs/06-en.svg)

The belt lay in its place again and drove, and it did not squeal. In the afternoon a crate came, with the sender "Hall of Gates". The casting in it had no mark. The turner sent a push through the machine and the answer at once through its partner, and read off the plate: $5$ and $4$, $4$ and $5$. The same $P$! But the machine itself was a different one, with a minus in the wrong places and without a single real line that it kept. How does so good a stretch get into so wild a machine?

## The mathematical secret

> **Positive operator:** an operator $T$ on an inner product space of finite dimension is positive if $T^{*}=T$ and $\langle\mathbf v,T\mathbf v\rangle\ge0$ for each vector $\mathbf v$. It is positive definite if moreover $\langle\mathbf v,T\mathbf v\rangle>0$ for each $\mathbf v\ne\mathbf 0$.
>
> **Four ways to say it:** for a self-adjoint $T$ these are equivalent: $T$ is positive; all eigenvalues of $T$ are at least $0$; $T$ has a positive square root; $T=R^{*}R$ for some operator $R$.
>
> **Exactly one:** a positive operator has exactly one positive square root $\sqrt T$. If $T=\lambda_1P_1+\dots+\lambda_mP_m$ is the spectral decomposition, then $\sqrt T=\sqrt{\lambda_1}\,P_1+\dots+\sqrt{\lambda_m}\,P_m$.
>
> **Clouds:** let a cloud of points have the average $0$, and let $C$ be its plate of averages, with the average of the product of the $i$-th and the $j$-th number in row $i$ and column $j$. If all numbers are real and $C=I$, then after $R$ the plate is $RR^{T}$. For $R=\sqrt T$ this is $T$.

How to read the signs: the $P_k$ are the orthogonal projections onto the eigenspaces, as in the tale of the casting that wobbles. $R^{*}R$ is positive for each $R$, since $\langle\mathbf v,R^{*}R\mathbf v\rangle=\langle R\mathbf v,R\mathbf v\rangle=\|R\mathbf v\|^2$, a squared length. Over the real numbers one must ask for $T^{*}=T$. A quarter turn has the reading $0$ for each real push, and still it is not positive. Over the complex numbers the condition follows from the readings: the quarter turn reads $2i$ for $(1,-i)$, and that is not a real number. In A1 a matrix of this kind was called positive semidefinite. The plate $C$ is called the covariance matrix. A point $\mathbf v$, written as a column, adds $\mathbf v\mathbf v^{T}$ to it, and after $R$ this is $(R\mathbf v)(R\mathbf v)^{T}=R\,\mathbf v\mathbf v^{T}R^{T}$. So $C$ becomes $RCR^{T}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Half of a stretch by 9 is one by 3 | 4.5 goes far past the end | Multiply twice, so take the root |
| Four roots, a sign for each line | Both slips come to (5, 4) | Look for all roots |
| Positive | No push is turned against itself | Choose one root |
| Only one positive root | A mirror is no positive root | One may write $\sqrt T$ |
| Machine, then partner | A squared length is never negative | Get a positive machine from any machine |

## Think about it

1. Find the positive root of $\begin{pmatrix}10&6\\6&10\end{pmatrix}$ and say how many self-adjoint roots this machine has.
2. Why has $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ no root that is self-adjoint?
3. Let $R=\begin{pmatrix}1&1\\0&1\end{pmatrix}$. Calculate $R^{T}R$, and find its reading for the push $(1,-1)$ in two ways.

::: {.answers}
**Answers.** 1. The numbers are $16$ on $(1,1)$ and $4$ on $(1,-1)$. The root has $4$ and $2$ there, and this is $\begin{pmatrix}3&1\\1&3\end{pmatrix}$. With two signs there are four self-adjoint roots. 2. A self-adjoint machine has only real numbers on its rods, and their squares are not negative. But this machine has the number $-1$. 3. $R^{T}R=\begin{pmatrix}1&1\\1&2\end{pmatrix}$. It makes $(0,-1)$ out of $(1,-1)$, and the inner product is $1$. The other way: $R$ makes $(0,-1)$ out of $(1,-1)$ as well, and the squared length of this is $1$.
:::

## History notes

**One lecture a week.** James Joseph Sylvester published a formula for the powers and the roots of matrices in 1882, when he was a professor in Baltimore. He coined the name "latent roots" for the eigenvalues, because they are in the matrix "as vapour may be said to be latent in water or smoke in a tobacco-leaf". At this time he was to teach from a new book by Netto. After about three lectures he began to think about matrices again and said that he must give one lecture a week on those. "Two weeks were passed," one of his listeners reported, "and Netto was forgotten entirely and never mentioned again."

*Source: N. J. Higham, "Cayley, Sylvester, and Early Matrix Theory", MIMS EPrint 2007.119, The University of Manchester, with a report of E. W. Davis quoted from K. H. Parshall.*
