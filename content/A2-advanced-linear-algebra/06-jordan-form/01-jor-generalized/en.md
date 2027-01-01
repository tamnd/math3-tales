---
title: Not Gone Yet
form: 2
quote: "Received: one arrow, bent. The post says that it was bent when it left. The post says that of everything."
by: "Edmund of the attic, in the book of goods received"
---

Beside the stove in the attic stands a basket, and on the basket hangs a card with one word: GONE. Of the things in it, says the card, nothing is left. This was the first thing that Alice read up there. The attic lies above the halls of the Dark Works, right under the roof, and it is so full of small wooden stairs that one has to walk sideways. The stairs belong to Edmund & Sons. The firm has a shop in each land, and in each shop there is an Edmund. The Edmund of the attic weighs everything twice, sends postcards to the other Edmunds, and complains about the post.

Between two sales he tests machines. That morning he had one with two dials, so a push on it is a pair of numbers, one for each dial. We can draw such a pair as an arrow. Edmund put an arrow in, let the machine run for one beat, and laid what came out beside what had gone in. If the arrow had kept its direction, it got a place on the shelf. If it had turned, he dropped it into the basket. What happens to the arrows in the basket?

## The shelf and the basket

On the machine was screwed the plate

$$A=\begin{pmatrix}2&1\\0&2\end{pmatrix}.$$

It takes the arrow $(x,y)$ to $(2x+y,\,2y)$. Edmund had tried three arrows before breakfast.

| The arrow goes in | It comes out | Its direction | Edmund puts it |
|---|---|---|---|
| $(1,0)$ | $(2,0)$ | the same, and twice as long | on the shelf |
| $(0,1)$ | $(1,2)$ | turned | in the basket |
| $(1,1)$ | $(3,2)$ | turned | in the basket |

![Figure 1. Two arrows before the beat (thin) and after it (thick). The blue one only gets longer. The orange one turns to the right.](figs/01-en.svg)

An arrow that is not $0$ and that the machine only stretches is called an **eigenvector**, and the number that stretches it is its **eigenvalue**. A1, Chapter 8, is about them. The number may also be $-1$, and then the arrow is turned round, or $0$, and then the arrow becomes $0$. Here it is $2$. Which arrows are fit for the shelf? The second entry is doubled in any case. So the first one must be doubled too, $2x+y=2x$, and that means $y=0$. Only the arrows along $(1,0)$ will do. All others go into the basket, and that is nearly the whole plane.

Oliver read the card and nodded. The machine has two dials, he thought, so it ought to have two directions of its own, and it has only one. It is half a machine, and the rest is rubbish. "Once a thing has turned, there is nothing more to say about it," he said.

## Take the doubling away

Edmund has a good habit. He weighs a jar of jam twice, once full and once empty, because otherwise he does not know what the jar weighs. Alice did the same with the arrow. The machine doubles everything, that much one could see. So she took the doubling away and looked at what was left.

The arrow $(0,1)$ comes out as $(1,2)$. Doubling alone would have made $(0,2)$ of it. The difference is $(1,0)$.

![Figure 2. The arrow (1, 2) is made of two parts. One is the doubled arrow (0, 2), and the other is the small arrow (1, 0) that the machine adds.](figs/02-en.svg)

This difference is again the work of a plate. The machine that only doubles has the plate $2I$, with $2$ in each place of the main diagonal and $0$ elsewhere. One takes it away entry by entry:

$$S=A-2I=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad S\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}y\\0\end{pmatrix}.$$

We call one use of $S$ a **weighing**. An arrow from the shelf weighs nothing, because the machine does nothing to it but double it: $S(1,0)=(0,0)$. The arrow from the basket does weigh something. What is left of it is $(1,0)$. But this is an arrow from the shelf! So Alice weighed once more, and then nothing was left. Only now is the arrow gone. In this chapter the word always means that: it has become $0$.

$$(0,1)\ \xrightarrow{\ S\ }\ (1,0)\ \xrightarrow{\ S\ }\ (0,0)$$

![Figure 3. The arrow (0, 1) falls down one step at each weighing. After the first it is an arrow from the shelf, after the second it is gone.](figs/03-en.svg)

The arrow in the basket is not an eigenvector. It stands one step above one.

This is the idea that we need for the whole chapter, and it has a name. Let $T$ be a machine and $\lambda$ a number. ($\lambda$ is the Greek letter lambda, the usual sign for such a number.) A vector $v\neq0$ is a **generalized eigenvector** of $T$ for $\lambda$ if it vanishes when one takes the stretching by $\lambda$ away often enough:

$$(T-\lambda I)^k v=0\quad\text{for some whole number }k\geq1.$$

If $k=1$ is enough, it is an eigenvector of the old kind. For $(0,1)$ one needs $k=2$. Now look at the last arrow that is still there before the $0$. The next weighing makes $0$ of it, so it is an eigenvector. That is why this way brings no new numbers $\lambda$. If a machine has a generalized eigenvector for $\lambda$, then $\lambda$ was an eigenvalue before.

::: {.verse}
**The Basket by the Stove**

| An arrow came that would not do:
| It went in straight and came out skew.
| We took the doubling off. The rest
| Was shelf stock, straight, and of the best.
| Weigh that once more, and nothing's there:
| It stood on step two of the stair.
:::

## How often must one weigh?

In the afternoon a machine with three dials came up.

$$\begin{pmatrix}2&1&0\\0&2&1\\0&0&2\end{pmatrix}\qquad\text{less the doubling:}\quad(x,y,z)\mapsto(y,z,0)$$

Now one weighing moves each number one place to the left. The first number falls out, and a $0$ comes in on the right. So $(5,7,4)$ becomes $(7,4,0)$, then $(4,0,0)$, then $(0,0,0)$. Edmund no longer dropped the arrows into one basket. He wrote on each how many weighings it takes until it is gone.

| Gone after | The arrows | How many free numbers |
|---:|---|---:|
| 1 weighing | $(x,0,0)$ | 1 |
| 2 weighings | $(x,y,0)$ | 2 |
| 3 weighings | $(x,y,z)$ | 3 |

In Figure 3 a whole arrow stood on each step. The next picture uses the stair in another way: one arrow takes up the whole stair, with its first number on the lowest step, its second on the next and its third on the top.

![Figure 4. One arrow, (5, 7, 4), with one number on each step. Each weighing moves all numbers one step down, and the number on the lowest step falls out. After three weighings the arrow is gone.](figs/04-en.svg)

Each line of the table contains the one above it, for what is gone after one weighing is certainly gone after two. The vectors that a machine sends to $0$ form its kernel (A1, Chapter 6). So the table shows the kernels of $S$, $S^2$ and $S^3$, and they grow.

Must one go on for ever, in case an arrow vanishes only after the hundredth weighing? Oliver was ready to do so. Alice found a reason to go home. Suppose that one weighing brings nothing new, and each arrow that is gone after three weighings was already gone after two. Now take an arrow that is gone after four. Weigh it once. What is left is gone after three more, so, as we supposed, it is gone after two more. So the arrow itself was gone after three. In the same way the fifth weighing brings nothing new, nor does any after it. So the kernels grow for a while and then stop for good.

At each growth at least one free number is added, and a space of dimension $n$ has only $n$ of them. So at the latest after $n$ weighings all is said.

## An arrow that does not go

It can stop much earlier. The third plate of the day was

$$B=\begin{pmatrix}3&1&0\\0&3&0\\1&1&2\end{pmatrix},\qquad B-3I=\begin{pmatrix}0&1&0\\0&0&0\\1&1&-1\end{pmatrix}.$$

This time they took a threefold stretching away. What is left of $(x,y,z)$ is $(y,\,0,\,x+y-z)$. It is $0$ if $y=0$ and $z=x$. That is a line, the line of $(1,0,1)$. Put the result in once more, and you get $(0,\,0,\,z-x)$. It is $0$ if $z=x$, and that is a whole plane. A third weighing only changes the sign, to $(0,\,0,\,x-z)$. The condition remains $z=x$, and nobody new vanishes.

![Figure 5. How many directions are gone after each weighing. For the plate with three twos the number grows up to 3. For the plate B and the number 3 it stops at 2.](figs/05-en.svg)

So there are arrows that never vanish. $(0,0,1)$ becomes $(0,0,-1)$, then $(0,0,1)$ again, and so on. No wonder: the machine $B$ does not triple this arrow, it doubles it. It belongs to another number.

What vanishes sooner or later for $\lambda$ is called the **generalized eigenspace** of $\lambda$, with the sign $G_\lambda$. For the plate $B$, the space $G_3$ is the plane $z=x$. The eigenvectors for $3$ fill only a line in it.

The machine never leads out of this space. Take an arrow $v$ from $G_3$ that is gone after two weighings. Then $Bv$ is the sum of $3v$ and the rest $(B-3I)v$. Weigh both parts twice. Two weighings make $0$ of $v$, so they make three times $0$ of $3v$, and that is $0$. The rest has already been weighed once. One more weighing makes $0$ of it, and the second weighing leaves it at $0$. So $Bv$ is gone after two weighings as well, and lies in $G_3$. In the Dark Works a part of the space that the machine does not leave is called a room. The handbook says **invariant subspace**.

## Ten beats without the machine

Edmund had to know where the arrow $(0,1)$ stands after ten beats of the first machine. He wanted to run it. Alice put two arrows on the table, $v=(0,1)$ from the basket and $u=(1,0)$ from the shelf. In one beat $v$ becomes $2v+u$, and $u$ becomes $2u$. So at each beat everything is doubled, and each $v$ throws one $u$ on top.

| Beats | How many $v$ | How many $u$ | The arrow |
|---:|---:|---:|---|
| 1 | 2 | 1 | $(1,2)$ |
| 2 | 4 | $2\cdot1+2=4$ | $(4,4)$ |
| 3 | 8 | $2\cdot4+4=12$ | $(12,8)$ |
| 4 | 16 | $2\cdot12+8=32$ | $(32,16)$ |
| $m$ | $2^m$ | $m\cdot2^{m-1}$ | $(m\cdot2^{m-1},\,2^m)$ |

The last line goes on by itself. If $m\cdot2^{m-1}$ is right for one beat, the next beat gives $2\cdot m\cdot2^{m-1}+2^m=(m+1)\cdot2^m$, and this is the same rule for $m+1$. For ten beats it gives $(5120,\,1024)$, with one line of writing.

Divide both numbers by $2^m$. Then the direction is that of $(\frac m2,\,1)$: after ten beats $(5,1)$, after a hundred $(50,1)$. The arrow never comes to the shelf, for its second number never becomes $0$. But it turns towards it, a little less at each beat.

![Figure 6. The direction of the arrow after 0, 1, 2, 4 and 10 beats. The five arrows are drawn with the same length. They come nearer and nearer to the blue line of (1, 0).](figs/06-en.svg)

Alice took the card off the basket. In the evening it hung there again, with two more words on it: NOT GONE YET.

## The road so far

![Figure 7. The road so far.](figs/07-en.svg)

The first machine had one number. But the plate $B$ had two of them, $3$ and $2$, and a room for each. Edmund already had the next plate under his arm, and the postman stood behind him with a parcel that was addressed to nobody in particular. If a machine has two rooms, where do you put an arrow that lies in neither?

## The mathematical secret

> **Generalized eigenvector.** Let $T:V\to V$ be linear and $\dim V=n$. A vector $v\neq0$ is a generalized eigenvector of $T$ for $\lambda$ if $(T-\lambda I)^kv=0$ for some $k\geq1$. For $k=1$ it is an eigenvector.
>
> **The kernels grow and then stop.** $\ker(T-\lambda I)\subseteq\ker(T-\lambda I)^2\subseteq\cdots$. If two neighbours are equal, all later ones are equal to them. This happens at the latest at the power $n$.
>
> **Generalized eigenspace.** $G_\lambda=\ker(T-\lambda I)^n$. It holds all generalized eigenvectors for $\lambda$, and the vector $0$. $T$ takes $G_\lambda$ into itself.
>
> **No new numbers.** $G_\lambda$ contains more than $0$ if and only if $\lambda$ is an eigenvalue of $T$.

The sign $\subseteq$ says that all that lies in the left space lies in the right one too. The power $(T-\lambda I)^k$ means that one uses the machine "$T$ less the stretching" $k$ times, one after the other. All this holds over any field, for example over the fractions, or when one calculates with the remainders after a division by $5$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Take the stretching away, $T-\lambda I$ | Weigh the jar full and empty | One sees what a machine does besides stretching |
| Generalized eigenvector | An arrow some steps above the shelf | It describes a machine that has too few eigenvectors |
| The kernels grow, then stop | Each weighing brings new arrows, until one brings none | One knows when one may stop, at the latest after $n$ |
| Generalized eigenspace $G_\lambda$ | A room that the machine does not leave | One can work in it as if there were one number only |

## Think about it

1. The plate is $\begin{pmatrix}2&0\\0&2\end{pmatrix}$. The number $2$ stands there twice, just as in the first plate of the tale. What is in the basket now?
2. The plate has the rows $5\ 1\ 0$, $0\ 5\ 0$ and $0\ 0\ 1$. How large are the eigenspace and the generalized eigenspace for the number $5$?
3. The machine with the plate $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ stretches by $1$, that is, not at all. Where is the arrow $(0,1)$ after ten beats?

::: {.answers}
**Answers.**

1. Nothing. The machine doubles each arrow, so all of them lie on the shelf. A number that stands there twice does not force an arrow into the basket.
2. Take the $5$ away. What is left of $(x,y,z)$ is $(y,\,0,\,-4z)$. It is $0$ for $y=z=0$, a line. A second weighing gives $(0,\,0,\,16z)$. It is $0$ for $z=0$, a plane. A third brings nothing new. So the eigenspace has the dimension $1$ and the generalized eigenspace has the dimension $2$.
3. At each beat $v=(0,1)$ stays as it is and throws one $u=(1,0)$ on top. After ten beats it is at $(10,1)$.
:::

## History notes

**The time that came out of the sine.** In 1766 Joseph-Louis Lagrange had a general method for small swings. The speeds of the swings come from the roots of one equation. With the method went a belief: the swings stay small only if these roots are all different, for with a double root the time $t$ itself would step out in front of the sine. In 1870 Antoine Yvon-Villarceau objected and gave an example. A round body that hangs from a point of its axis has two equal roots, and it still swings quietly. In 1871 Camille Jordan showed by his method which systems fall into separate equations and which do not. In Edmund's rule the number of beats $m$ also steps out in front of the power, and it does so for the first plate, but not for the plate that only doubles.

*Source: Frédéric Brechenmacher, "Algebraic generality vs arithmetic generality in the controversy between C. Jordan and L. Kronecker (1874)", arXiv 0712.2566.*
