---
title: A Plate with i in It
form: 2
quote: "I stand on that plate twice, once as myself and once in the mirror. In the result nobody mentions me."
by: "The letter i, to Oliver"
---

Oliver bet a whole biscuit. The plate from the straw said

$$A=\begin{pmatrix}2&1-i\\1+i&3\end{pmatrix},$$

and he said that a machine with such a plate multiplies its eigenvectors, the arrows that only get a factor, by something with $i$. Where else should the $i$ go? Alice did not say anything. She put her own biscuit next to his and took the chalk.

She was looking for the numbers $\lambda$ for which $Av=\lambda v$ has a solution other than $0$. For this the determinant of the plate with $2-\lambda$ and $3-\lambda$ on the main diagonal must be $0$:

$$(2-\lambda)(3-\lambda)-(1-i)(1+i)=0.$$

Now $(1-i)(1+i)=1+1=2$, and the $i$ was gone. What was left, $\lambda^2-5\lambda+4=0$, has the solutions $1$ and $4$. Oliver checked it twice, and the second time he checked it with the arrows. The arrow $(i-1,\ 1)$ comes out as it went in. The arrow $(1-i,\ 2)$ comes out as $(4-4i,\ 8)$, four times as long. And between the two the ruler shows

$$\overline{(i-1)}\,(1-i)+1\cdot2=(-1-i)(1-i)+2=-2+2=0.$$

So two real numbers came out, and a right angle as a bonus. Oliver's biscuit changed its owner. But was it luck, or does the plate know something?

![Figure 1. The two eigenvectors of A. One comes out unchanged, the other four times as long. No hand has turned. Of the second arrow the half is drawn, so that all dials have the same scale.](figs/01-en.svg)

## One line

The plate has a property that we saw at the end of 8.5: turned over and mirrored, it stays the same. So the machine is its own partner, $A^*=A$. Such a machine may change its side at the ruler, and nobody notices:

$$\langle Au,v\rangle=\langle u,Av\rangle\qquad\text{for all }u\text{ and }v.$$

Alice put the same arrow on both sides and read off $\langle v,Av\rangle$. If the two sides of the ruler are exchanged, the number is mirrored, as in 8.1. So here is the one line:

$$\overline{\langle v,Av\rangle}=\langle Av,v\rangle=\langle v,Av\rangle.$$

A number that is its own mirror image is real. For every arrow $v$, with as many $i$ as you like, the ruler shows a real number between $v$ and $Av$. If $v$ is an eigenvector with $Av=\lambda v$, it shows $\lambda\lVert v\rVert^2$. This is real, $\lVert v\rVert^2$ is real and not $0$, and so $\lambda$ is real. That was the whole bet.

| Arrow $v$ | $\langle v,Av\rangle$ | $\lVert v\rVert^2$ | The first divided by the second |
|---|---|---|---|
| $(1,0)$ | $2$ | $1$ | $2$ |
| $(1,1)$ or $(1,i)$ | $7$ | $2$ | $3.5$ |
| $(1,-1)$ | $3$ | $2$ | $1.5$ |
| $(i-1,\ 1)$ | $3$ | $3$ | $1$ |
| $(1-i,\ 2)$ | $24$ | $6$ | $4$ |

The right angle needs one line as well. Let $Au=\lambda u$ and $Av=\mu v$ with $\lambda\ne\mu$. The ruler shows $\lambda\langle u,v\rangle$ if $A$ stands on the left (the factor is real, and the mirror does nothing to it), and it shows $\mu\langle u,v\rangle$ if $A$ stands on the right. It is the same number, so $\langle u,v\rangle$ must be $0$.

And why does the last column stay between $1$ and $4$? Cut the two eigenvectors to length $1$ and take them as rods $f_1$ and $f_2$. If $v=af_1+bf_2$, the ruler shows $1\cdot|a|^2+4\cdot|b|^2$. Divided by $|a|^2+|b|^2$ this is a mean of $1$ and $4$, and a mean never leaves the space between.

![Figure 2. The numbers in the last column of the table. The eigenvectors give the two ends.](figs/02-en.svg)

::: {.verse}
**The Biscuit**

| I bet upon the letter i,
| My biscuit was not small.
| But i has met its image there,
| And two is left, that's all.
|
| So if you see a plate with i,
| Try this before you bet:
| Turn over, mirror. Still the same?
| Then real is all you get.
:::

## The mirror must be there

Oliver wanted his biscuit back, or at least half of it. He drew a plate that also stays the same when one turns it over:

$$\begin{pmatrix}1&i\\i&1\end{pmatrix}.$$

But it sends $(1,1)$ to $(1+i)(1,1)$ and $(1,-1)$ to $(1-i)(1,-1)$. Here he had his $i$! Turning over alone does not help. Two numbers that meet when the plate is folded at its main diagonal must be mirror images of each other. The numbers on the diagonal itself meet themselves, so they must be real.

![Figure 3. The eigenvalues of the two plates. Those of A lie on the line of the real numbers, those of Oliver's plate do not.](figs/03-en.svg)

A machine with $A^*=A$ is called **self-adjoint**, and its plate with respect to rods is called **Hermitian**. If there are only real numbers on the plate, there is nothing to mirror, and it is a symmetric plate as in A1.

## From the numbers back to the machine

If a machine is its own partner, the ruler always shows real numbers between $v$ and the arrow that comes out. Does it also hold the other way round? Take the quarter turn of the plane. The arrow that comes out is always at a right angle to the one that went in, so the ruler always shows $0$, and this is as real as can be. But its plate

$$\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

is not symmetric. So the answer is no, as long as one only has arrows with real numbers.

On our bench there are more arrows. The quarter turn makes $(-i,1)$ of $(1,i)$, and the ruler shows $-i-i=-2i$. So one arrow with $i$ in it is enough to find this machine out. Is there always such an arrow?

In 8.2 a factor $p$ went through $1,i,-1,-i$, and of a long sum only one term was left. We do the same with $T$ on the right side. For two arrows $u$ and $w$ and for $x=pu+w$ the ruler gives

$$\begin{aligned}p\,\langle x,Tx\rangle&=p\,\bigl(\langle u,Tu\rangle+\langle w,Tw\rangle\bigr)\\&\quad+p\,\bar p\,\langle u,Tw\rangle+p\,p\,\langle w,Tu\rangle.\end{aligned}$$

These are the factors of the table in 8.2, and over the four values of $p$ they add up to $0$, $4$ and $0$. So the four numbers $\langle x,Tx\rangle$ are enough to calculate $4\langle u,Tw\rangle$.

What does the partner give for the same $x$? It changes sides, and then the two sides are exchanged:

$$\langle x,T^*x\rangle=\langle Tx,x\rangle=\overline{\langle x,Tx\rangle}.$$

If $\langle x,Tx\rangle$ is real for every $x$, the mirror changes nothing. Then $T^*$ and $T$ give the same four numbers, and so $\langle u,T^*w\rangle=\langle u,Tw\rangle$ for all $u$ and $w$. This means $T^*=T$. So the answer is yes if the arrows may have $i$ in them, and the factor $p=i$ needs this.

![Figure 4. The quarter turn. For real arrows the ruler always shows 0. For the arrow (1, i) it shows −2i. On the left the whole lines go in, and the dashed ones come out.](figs/04-en.svg)

## A dictionary

By now Alice had a suspicion, and she wrote it down as a table.

| A number $z$ | A machine $T$ |
|---|---|
| mirror image $\bar z$ | partner $T^*$ |
| real, $\bar z=z$ | self-adjoint, $T^*=T$ |
| a real number times $i$, $\bar z=-z$ | $T^*=-T$ |
| size $1$, $\bar zz=1$ | unitary, $T^*T=I$ |
| $z=x+iy$ with $x,y$ real | $T=A+iB$ with $A,B$ self-adjoint |

The last line works for every machine. One takes $A=\frac12(T+T^*)$ and $B=\frac1{2i}(T-T^*)$, as one finds $x$ and $y$ from $z$ and $\bar z$. For example, one machine $T$ splits like this:

$$\begin{pmatrix}1+i&2\\0&2-i\end{pmatrix}=\begin{pmatrix}1&1\\1&2\end{pmatrix}+i\begin{pmatrix}1&-i\\i&-1\end{pmatrix}.$$

For an arrow $v$ of length $1$ the number $\langle v,Tv\rangle$ is $\langle v,Av\rangle+i\langle v,Bv\rangle$, and the two parts are real. As in Figure 2, each part is a mean of eigenvalues. The eigenvalues of this $A$ are about $0.38$ and $2.62$, and those of $B$ are about $-1.41$ and $1.41$. So all these numbers lie in the rectangle between these ends.

![Figure 5. Each dot is the number between v and Tv for one arrow v of length 1. No dot leaves the rectangle of A and B. The eigenvalues of T are marked too.](figs/05-en.svg)

The dictionary does not translate everything. Numbers may be exchanged in a product, machines may not. For instance the eigenvalues of $T$ are in general not sums of those of $A$ and $iB$.

Physics uses such machines. In quantum mechanics, the theory of the smallest things, an arrow $v$ of length $1$ with complex numbers describes a state, and a self-adjoint machine $A$ stands for each quantity that one can measure. Then $\langle v,Av\rangle$ is the mean of many measurements. This is a law of physics, and we do not prove it here. But a measured mean must be a real number, and now you know why this machine always gives one.

## The road so far

![Figure 6. From a lost biscuit to a dictionary.](figs/06-en.svg)

Oliver ate no biscuit, Alice ate two, and the ruler maker fixed the plate to a machine of its own.

::: {.verse}
**The Dictionary**

| The bar belongs to numbers, and
| The star to a machine.
| A bar that changes nothing says:
| There is no i between.
|
| A star that changes nothing lets
| The i stay on the plate,
| But factors that come out of it
| Are real at any rate.
:::

In the evening the pipes above the bench began to knock: four strokes, each a little louder than the last, and then again from the start. "Always the same noise," said the ruler maker, "and I have never seen what is in it." Can one take a noise apart, with rods that turn?

## The mathematical secret

> **Self-adjoint.** An operator $T$ on a complex inner product space of finite dimension is called self-adjoint if $T^*=T$, that is, if $\langle Tu,v\rangle=\langle u,Tv\rangle$ for all $u$ and $v$. In an orthonormal basis this means $a_{jk}=\overline{a_{kj}}$ for its matrix, which is then called Hermitian.
>
> **Real numbers.** If $T$ is self-adjoint, then $\langle v,Tv\rangle$ is real for every $v$, every eigenvalue is real, and eigenvectors for different eigenvalues are orthogonal.
>
> **Converse, over the complex numbers.** If $\langle v,Tv\rangle$ is real for every $v$, then $T$ is self-adjoint.
>
> **Two parts.** Every operator is $T=A+iB$ with exactly one pair of self-adjoint operators, $A=\frac12(T+T^*)$ and $B=\frac1{2i}(T-T^*)$.

$a_{jk}$ is the entry in row $j$ and column $k$. There is exactly one such pair, because $T=A+iB$ gives $T^*=A-iB$, and from these two one gets $A$ and $B$ back. An operator with $T^*=-T$ is called skew-adjoint. It is $i$ times a self-adjoint one, so its eigenvalues are real multiples of $i$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Self-adjoint, $T^*=T$ | It changes sides at the ruler and nobody notices | Machines that behave like real numbers |
| Hermitian matrix | Fold the plate at the diagonal: mirror images meet | See it from the plate |
| Real eigenvalues | $\langle v,Tv\rangle$ is its own mirror image | Expect no $i$ in the result |
| Between $1$ and $4$ | A mean of the eigenvalues | Bounds for $\langle v,Tv\rangle$ |
| $T=A+iB$ | Real part and imaginary part of a machine | Reduce questions to self-adjoint machines |

## Think about it

1. Which of these plates are Hermitian?

   $$\begin{pmatrix}1&i\\-i&0\end{pmatrix},\qquad\begin{pmatrix}i&1\\1&i\end{pmatrix}$$

2. Find the eigenvalues of the plate with the rows $(1,\ -2i)$ and $(2i,\ 1)$.
3. Let $A$ and $B$ be self-adjoint. When is $AB$ self-adjoint too?

::: {.answers}
**Answers.** 1. The first one: $0$ and $1$ are real, and $i$ meets its mirror image $-i$. The second one is not, because on its main diagonal stands $i$. 2. $(1-\lambda)^2-(-2i)(2i)=(1-\lambda)^2-4=0$, so $\lambda=3$ and $\lambda=-1$, with the eigenvectors $(1,i)$ and $(1,-i)$. 3. $(AB)^*=B^*A^*=BA$, by the rule of the reversed order in 8.4. So $AB$ is self-adjoint if and only if $AB=BA$.
:::

## History notes

**Planets and an i.** The paths of the planets change very slowly, and the equation that describes these changes has only real roots. Cauchy gave the first general proof of this. In 1855 Charles Hermite published a remark on it: one may put complex numbers into the table of the equation, if those that lie opposite each other are conjugate. The determinant stays real, "quoique composé d'éléments imaginaires", although it is composed of imaginary elements, and again all roots are real. For the determinant he had one line, too. Write $-i$ for $i$ everywhere: this exchanges rows and columns, and a determinant does not notice that.

*Source: Charles Hermite, "Remarque sur un théorème de M. Cauchy", Comptes rendus 41 (1855), page 181, in: Œuvres, volume I, page 479.*

**The name.** The words "Hermitian matrix" appear in a paper of Arthur Cayley in 1866. But he meant a different kind of matrix, which came from another work of Hermite.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (H)", MacTutor History of Mathematics Archive.*
