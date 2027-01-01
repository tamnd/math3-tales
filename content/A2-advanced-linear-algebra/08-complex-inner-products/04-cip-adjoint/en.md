---
title: The Same Push from the Other Side
form: 2
quote: "They told me to bring it from the other side. I have walked round it three times now."
by: "A porter, with a machine on his back"
---

On the right end of the bench the ruler maker ate her soup at noon, and there the porters had put the machine. It was as big as a stove, it hummed, and they were gone before she could say anything. Each arrow that came to the right side of the ruler had to pass through it first. On its plate stood

$$T=\begin{pmatrix}1&i\\0&2\end{pmatrix}.$$

She wanted her place back. The left end of the bench was free. But a customer was already using the numbers that came out here, and not one of them was allowed to change. So she needed something for the left end that gives the same numbers, for all arrows on both sides. "Then we carry the stove across," said Oliver, and rolled up his sleeves.

## Three tries, two of them wrong

They took two arrows for a test, $w=(i,1)$ for the left side and $v=(1,1)$ for the right. With the stove on the right, $v$ becomes $Tv=(1+i,\ 2)$, and the ruler shows

$$\langle w,Tv\rangle=-i\,(1+i)+1\cdot2=3-i.$$

This number must stay. Then the stove went to the left. There it makes $(2i,2)$ of $w$, and the ruler shows $2-2i$. Oliver rolled his sleeves down again. Alice remembered that rows and columns had to change places somewhere, and she turned the plate over at its main diagonal. This time $1-i$ came out. Then she also mirrored the numbers on the plate.

| On the left stands | $w=(i,1)$ becomes | The ruler with $v=(1,1)$ shows | Right number $3-i$? |
|---|---|---|---|
| $T$ itself | $(2i,\ 2)$ | $-2i+2=2-2i$ | no |
| $T$ turned over | $(i,\ 1)$ | $-i+1=1-i$ | no |
| $T$ turned over and mirrored | $(i,\ 3)$ | $-i+3=3-i$ | yes |

The third machine has the plate that we met in 8.1 as the conjugate transpose:

$$T^*=\begin{pmatrix}1&0\\-i&2\end{pmatrix}.$$

One right number may be luck. "I can't sell luck to a customer," said the ruler maker.

![Figure 1. Above, the machine T works on the right arrow. Below, its partner works on the left arrow. The ruler shows the same number.](figs/01-en.svg)

## Four knocks

Rods settle the matter. Let $e_1=(1,0)$ and $e_2=(0,1)$. If the rod $e_j$ lies on the left and $e_k$ goes through $T$ on the right, then $Te_k$ is column $k$ of the plate, and the ruler picks its entry in row $j$. With four such knocks all four entries of $T$ are read off.

Now let an unknown machine $S$ stand on the left. The rod $e_j$ becomes column $j$ of the plate of $S$. The ruler mirrors it and picks the entry in row $k$. So the numbers agree if and only if

$$\overline{\text{row }k,\text{ column }j\text{ of }S}\;=\;\text{row }j,\text{ column }k\text{ of }T.$$

This says: turn over and mirror. If the numbers agree for the rods, they agree for all arrows, because every arrow is a sum of multiples of rods, and on both sides of the ruler a sum gives the sum of the numbers. So $T^*$ gives the right number every time, and no other machine does.

::: {.verse}
**Instructions for Porters**

| If you would move it to the left,
| Do this before you go:
| Take every row and stand it up,
| A column for each row.
|
| Then mirror every number there
| And write down what you see.
| The ruler shows the same as then,
| And now the seat is free.
:::

## What the partner is

There is also a reason that needs no plate. Let $w$ lie on the left, and let the machine $T$ stand on the right. Bring an arrow $v$: a number comes out. A sum gives the sum of the numbers, a multiple the multiple. So $w$, the ruler and $T$ together are a gauge! From 8.3 we know what is in a gauge, if the space has finite dimension: exactly one arrow. This arrow is called $T^*w$. It satisfies

$$\langle T^*w,v\rangle=\langle w,Tv\rangle\qquad\text{for all }v\text{ and }w.$$

Another $w$ gives another gauge with another arrow, and so $T^*$ is a machine that takes $w$ and gives $T^*w$. It is linear as well. Put $cw$ on the left. The ruler mirrors the factor when it leaves the left side, and mirrors it again when it goes back:

$$\langle T^*(cw),v\rangle=\langle cw,Tv\rangle=\bar c\,\langle T^*w,v\rangle=\langle c\,T^*w,v\rangle.$$

So $T^*(cw)=c\,T^*w$, and sums go the same way without any mirror. This machine is called the **adjoint** of $T$. The Works say partner. In Chapter 3 the dual map of $T$ took a gauge and gave a new gauge: first $T$, then the old gauge. The partner does this too. If $w$ is the arrow behind the old gauge, $T^*w$ is the arrow behind the new one.

![Figure 2. The arrow w, the ruler and the machine T form one gauge. The arrow behind its glass is T*w.](figs/02-en.svg)

The word *turned over* does not occur in this definition, and there is a good reason. Give the second dial of the ruler the weight $2$, and the short rule for the plate is wrong. Take the machine that sends $(0,1)$ to $(1,0)$ and $(1,0)$ to $0$. With $(1,0)$ on the left and $(0,1)$ on the right the number is $1$. The plate that is turned over sends the left arrow to $(0,1)$, and this ruler shows $2\cdot1\cdot1=2$. The true partner sends it to $(0,\frac12)$. For this ruler $(0,1)$ is no rod, because its length is $\sqrt2$. The partner belongs to the machine and to the ruler. Its plate is the conjugate transpose if the axes are rods, and in general one must calculate.

## Two machines in a row

Behind the stove $T$ there was a second machine $S$. An arrow $v$ first went through $T$ and then through $S$, and then it came to the ruler: $\langle w,S\,T\,v\rangle$. The two must be moved one after the other, and the one that stands at the ruler goes first. When $S$ has changed sides, the ruler shows $\langle S^*w,Tv\rangle$. Now $T$ stands at the ruler and can go too: $\langle T^*S^*w,v\rangle$. So the order is reversed,

$$(ST)^*=T^*S^*.$$

![Figure 3. Two machines change sides. The one next to the ruler goes first, so the partners stand in the reversed order.](figs/03-en.svg)

There are two smaller rules. A factor $c$ of the machine changes sides too, and there it is mirrored: $(cT)^*=\bar c\,T^*$. If one turns over and mirrors twice, everything is as it was: $T^{**}=T$.

## What never comes out

The ruler maker had her soup place back. Why should anybody else want a partner? Because it answers a question that one cannot answer by trying. Take the machine

$$T=\begin{pmatrix}1&i\\i&-1\end{pmatrix}.$$

It makes $(v_1+iv_2,\ iv_1-v_2)$ of $v$, and this is $(v_1+iv_2)$ times $(1,i)$. So all that comes out is a multiple of $(1,i)$. Which arrows stand at a right angle to everything that ever comes out? Such an arrow $w$ satisfies $\langle w,Tv\rangle=0$ for all $v$. On the other side this reads $\langle T^*w,v\rangle=0$ for all $v$, and then $T^*w$ is orthogonal even to itself and so it is $0$. In short: the arrows orthogonal to the image of $T$ are the arrows that $T^*$ sends to $0$, its **kernel**.

Here $T^*w=0$ says that $w_1-iw_2=0$, and its solutions are the multiples of $(1,-i)$. One arrow now checks each wish $b$. If the ruler does not show $0$ between $(1,-i)$ and $b$, the machine cannot make $b$. And if it shows $0$? Then $b_1+ib_2=0$, so $b_2=ib_1$ and $b=b_1(1,i)$. The machine makes this from $(b_1,0)$. So the test never errs:

| Wish $b$ | $\langle(1,-i),b\rangle$ | Can the machine make it? |
|---|---|---|
| $(2,2i)$ | $2+i\cdot2i=0$ | yes, from $(2,0)$ |
| $(1,0)$ | $1$ | no |
| $(1,1)$ | $1+i$ | no |
| $(i,-1)$ | $i-i=0$ | yes, from $(i,0)$ |

After a "no" one can stop trying.

![Figure 4. The same with real numbers. The machine sends (x, y) to (2x + 4y, x + 2y), which is always on the blue line. Its partner sends the whole orange line to 0.](figs/04-en.svg)

In general one counts. In a space of dimension $n$, let $r$ be the rank of $T$, the dimension of its image. Then the arrows orthogonal to the image have the dimension $n-r$. The arrows orthogonal to all of these have the dimension $r$ again, and the image is among them, so it is all of them. This is why the test works for every machine. The partner sends $n-r$ directions to $0$. What a machine sends to $0$ and what comes out of it always have the dimensions $n$ together, so $r$ directions come out of the partner too: a machine and its partner have the same rank.

We can try this count on a large machine. At the bottom of the Works stands Number Eight, which we know since 1.2. It has eight dials, and at each beat a fixed linear rule changes the eight numbers. Dials 1 to 3 are a stair: the number on dial 3 goes to dial 2, the one on dial 2 to dial 1, and the one on dial 1 is gone. The number on dial 4 is gone too. Dials 5 to 8 mix their numbers and lose nothing. So one beat sends two directions to $0$, and the rank is $8-2=6$. Its plate has only real numbers, so for the partner one just turns it over, and then the stair runs the other way.

![Figure 5. The first four dials of Number Eight and of its partner in one beat. The other four dials are not shown.](figs/05-en.svg)

After a beat Number Eight always shows $0$ on dials 3 and 4, because no number goes there. So the partner sends the arrows with numbers on dials 3 and 4 only to $0$. These are two directions, and the count says that there are no more.

## The road so far

![Figure 6. From the soup place to the arrows that never come out.](figs/06-en.svg)

The porters came back in the evening and carried the stove away. They did not notice that the machine at the other end was a different one.

::: {.verse}
**What Never Comes Out**

| To learn what never will come out,
| Don't stand beside the door.
| Go round and see what falls from sight
| Upon the partner's floor.
|
| For all the partner brings to nought
| Stands square to great and small,
| To everything that ever came
| Or will come out at all.
:::

Alice sent the arrow $(1,0)$ first through the stove and then through its partner, and hoped that it would come back. It came back as $(1,-i)$. Is there a machine that is undone by its partner?

## The mathematical secret

> **Adjoint.** Let $V$ and $W$ be complex inner product spaces of finite dimension, and let $T:V\to W$ be linear. There is exactly one map $T^*:W\to V$ with
>
> $$\langle T^*w,v\rangle=\langle w,Tv\rangle\quad\text{for all }v\text{ in }V,\ w\text{ in }W.$$
>
> It is linear, and it is called the adjoint of $T$.
>
> **Matrix.** In orthonormal bases the matrix of $T^*$ is the conjugate transpose of the matrix of $T$.
>
> **Rules.** $(S+T)^*=S^*+T^*$, $(cT)^*=\bar c\,T^*$, $(ST)^*=T^*S^*$, $T^{**}=T$.
>
> **Kernel and image.** The kernel of $T^*$ consists of all vectors that are orthogonal to the image of $T$. $T$ and $T^*$ have the same rank.

The star makes a partner out of a machine. The notation $T:V\to W$ says that $T$ takes vectors from $V$ and gives vectors in $W$, and the partner goes back. In the story $V$ and $W$ are the same space. In the formula with the two brackets the left bracket is the ruler of $V$, and the right one is the ruler of $W$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Adjoint $T^*$ | The stove goes to the other end of the bench | Move a machine from one side of the ruler to the other |
| Why it exists | $w$, the ruler and $T$ are one gauge | It works without a matrix |
| Conjugate transpose | Turn the plate over and mirror | The matrix of $T^*$, if the axes are rods |
| $(ST)^*=T^*S^*$ | The one next to the ruler goes first | Partners of long products |
| Kernel of $T^*$ | What is at a right angle to all that comes out | Tell which arrows cannot be reached |

## Think about it

1. A machine has the plate with the rows $(2,\ i)$ and $(1,\ 1-i)$. Write down the plate of its partner.
2. What is the partner of the machine that multiplies each arrow by $3i$? For which numbers $c$ is "multiply by $c$" its own partner?
3. A machine on arrows with five dials has a partner that sends only the multiples of one arrow $w\ne0$ to $0$. What is the rank of the machine, and how does one test whether it can make a given arrow $b$?

::: {.answers}
**Answers.** 1. The rows are $(2,\ 1)$ and $(-i,\ 1+i)$. 2. Multiply by $-3i$, because $\langle w,3iv\rangle=3i\langle w,v\rangle=\langle-3iw,v\rangle$. The machine is its own partner if $\bar c=c$, that is, for real $c$. 3. The kernel of the partner has dimension $1$, so the rank is $5-1=4$. The machine can make $b$ if and only if $\langle w,b\rangle=0$, because its image has dimension $4$ and is exactly the set of arrows that are orthogonal to $w$.
:::

## History notes

**One word, several things.** Lagrange wrote *équation adjointe* in his work on differential equations. The English word came slowly. In 1889 T. Craig told the readers of his book that he had found no English term and had taken "adjunct", after the German *adjungirte*. Now he preferred "associate", and "adjoint" only for the equation of Lagrange.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (A)", MacTutor History of Mathematics Archive.*

**A trap in old books.** Maxime Bôcher's algebra book of 1907 calls something else the adjoint of a matrix: the matrix of the cofactors, turned over, which one needs for the inverse. Some books still use the word in this way. If a text says "adjoint", look whether it speaks of a ruler or of determinants.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (A)", MacTutor History of Mathematics Archive.*
