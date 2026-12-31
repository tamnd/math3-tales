---
title: The Ruler Goes through the Machine
form: 2
quote: "I went in with length one and came out with length one. What happened in between is my own affair."
by: "An arrow, on arrival in Hall Three"
---

*Dear Ruler Maker, the arrow you sent us had length 1 on your bill and $\sqrt2$ on our table. We do not pay for wood that we did not order. Hall Three.*

The ruler maker read the letter twice, and the second time aloud. She had measured that arrow herself, one evening, under both lamps. But between her bench and Hall Three every arrow goes through a transport machine, and nobody had ever looked at its plate. Alice went and copied it. Next to the machine stood a new one, which was still packed in straw, and she copied that plate as well:

$$L=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad U=\frac15\begin{pmatrix}3&4i\\4i&3\end{pmatrix}.$$

The old machine $L$ looks quite harmless. The new one, with its fifths and its $4i$, looks as if nothing that goes in would come out whole.

## Four arrows on a journey

Alice sent four arrows through both machines. For the arrow $(2,i)$ the new machine gives

$$U\begin{pmatrix}2\\i\end{pmatrix}=\frac15\begin{pmatrix}6-4\\8i+3i\end{pmatrix}=\frac15\begin{pmatrix}2\\11i\end{pmatrix},$$

and the square of its length is $\frac{4+121}{25}=5$. Before the journey it was $4+1=5$ too.

| Arrow | Square of the length before | after $L$ | after $U$ |
|---|---|---|---|
| $(1,0)$ | $1$ | $1$ | $1$ |
| $(0,1)$ | $1$ | $2$ | $1$ |
| $(1,1)$ | $2$ | $5$ | $2$ |
| $(2,i)$ | $5$ | $6$ | $5$ |

So the old machine had stretched the wood. Whoever tests it with $(1,0)$ alone finds nothing. And what about the new one? Four good arrows are not all arrows.

![Figure 1. The squares of the lengths of the four arrows. Each bar shows what the first dial gives and what the second dial gives.](figs/01-en.svg)

## It is enough to look at the plate

An arrow $(a,b)$ is $a$ times the first rod and $b$ times the second one. The machine sends the rods to the two columns $c_1$ and $c_2$ of its plate, and so $(a,b)$ becomes $ac_1+bc_2$. Alice let the ruler loose on this sum. The square of the length of $ac_1+bc_2$ is

$$|a|^2\lVert c_1\rVert^2+2\operatorname{Re}\bigl(\bar a\,b\,\langle c_1,c_2\rangle\bigr)+|b|^2\lVert c_2\rVert^2,$$

where $\operatorname{Re}$ stands for the real part of a number. If both columns have length $1$ and the ruler shows $0$ between them, only $|a|^2+|b|^2$ is left. This is the square of the length before the journey. Three measurements on the plate are enough for all the arrows in the world!

For $U$ the columns are $\frac15(3,4i)$ and $\frac15(4i,3)$. Their lengths are $1$, because $9+16=25$. Between them the ruler shows

$$\tfrac1{25}\bigl(3\cdot4i+\overline{4i}\cdot3\bigr)=\tfrac1{25}(12i-12i)=0.$$

For this the $i$ on the plate is needed. Oliver had suggested a cheaper copy of the machine, with $3$ and $4$ over $4$ and $3$ and without any $i$. The columns still have length $1$, but the ruler shows $\frac{24}{25}$ between them, and $(1,1)$ comes out as $\frac15(7,7)$. The square of the length grows from $2$ to $\frac{98}{25}$.

| Plate | Length of $c_1$ | Length of $c_2$ | $\langle c_1,c_2\rangle$ | Keeps all lengths? |
|---|---|---|---|---|
| old machine $L$ | $1$ | $\sqrt2$ | $1$ | no |
| cheap copy | $1$ | $1$ | $\frac{24}{25}$ | no |
| new machine $U$ | $1$ | $1$ | $0$ | yes |

![Figure 2. The columns of the new machine are at right angles. Those of the cheap copy are not, although each has length 1.](figs/02-en.svg)

The three measurements are also necessary. If all lengths stay the same, then $(1,0)$ and $(0,1)$ say that the columns have length $1$. The arrow $(1,1)$ says that the real part of $\langle c_1,c_2\rangle$ is $0$. And $(1,i)$ says the same of the real part of $i\langle c_1,c_2\rangle$, so the imaginary part is $0$ as well.

::: {.verse}
**Before You Send It**

| Don't try the arrows one by one,
| There always will be more.
| Just lay the columns on the bench,
| And ask, before the door:
|
| Is this one one? Is that one one?
| Do they stand square, these two?
| Three times the ruler nods its head,
| And all the wood goes through.
:::

## The whole ruler goes through

A machine that changes no length changes nothing else that the ruler shows. Whoever knows all lengths knows all answers of the ruler: in 8.2 four lengths were enough for one number $\langle u,v\rangle$. If the four lengths come through whole, the number does too:

$$\langle Uu,Uv\rangle=\langle u,v\rangle\qquad\text{for all }u\text{ and }v.$$

Right angles stay right angles, and rods come out as rods. Such a machine is called **unitary**. If its plate has only real numbers, we know it from A1: these are the turns and the reflections.

![Figure 3. Two real machines and the circle of all arrows of length 1. The quarter turn keeps the circle, the old machine L makes an ellipse of it.](figs/03-en.svg)

Now the partner from 8.4 can help. It carries the left $U$ over to the right, and the equation reads $\langle u,U^*Uv\rangle=\langle u,v\rangle$ for all $u$. Two arrows that give the same number with every $u$ are the same arrow. So $U^*Uv=v$, or for short

$$U^*U=I,$$

where $I$ is the machine that does nothing. Here was the answer to Alice's question from last time: a machine is undone by its partner if and only if it keeps all lengths. One does not have to solve equations for the way back. One turns the plate over and mirrors it, and the partner

$$U^*=\frac15\begin{pmatrix}3&-4i\\-4i&3\end{pmatrix}$$

makes $(2,i)$ again of $\frac15(2,11i)$.

## Where the numbers of such a machine lie

Some arrows only get a factor in the machine. They are called eigenvectors, and the factor is the eigenvalue. For our $U$ they are quickly found:

$$U\begin{pmatrix}1\\1\end{pmatrix}=\frac{3+4i}5\begin{pmatrix}1\\1\end{pmatrix},\qquad U\begin{pmatrix}1\\-1\end{pmatrix}=\frac{3-4i}5\begin{pmatrix}1\\-1\end{pmatrix}.$$

If $Uv=\lambda v$, then $v$ comes out $|\lambda|$ times as long. A unitary machine does not allow this, so $|\lambda|=1$: every eigenvalue lies on the circle of the numbers of size $1$. The factor can only turn the hands, all of them by the same angle. The quarter turn of the plane has no eigenvector with real numbers. On our boxes it has two: $(1,-i)$ gets the factor $i$, and $(1,i)$ gets $-i$.

![Figure 4. The eigenvalues of U and of the quarter turn. All of them lie on the circle of the numbers of size 1.](figs/04-en.svg)

And look at the two eigenvectors: $(1,1)$ and $(1,-1)$ are orthogonal. This is no accident. If $Uu=\lambda u$ and $Uv=\mu v$, with two different numbers (the Greek letters are called lambda and mu), then the ruler shows

$$\langle u,v\rangle=\langle Uu,Uv\rangle=\bar\lambda\mu\,\langle u,v\rangle.$$

Because $|\lambda|=1$, $\bar\lambda=\frac1\lambda$. So $\bar\lambda\mu=\frac\mu\lambda$ is not $1$, and only $\langle u,v\rangle=0$ remains.

## Two dials that come back

The new machine passed, and it came out of the straw. Oliver wanted a stamp for good machines, and as a test he took four dials of Number Eight, the great machine with eight dials that changes their numbers at each beat by a fixed linear rule. At each beat dials 5 and 6 make a quarter turn, $(a,b)$ becomes $(-b,a)$. On dials 7 and 8 $(a,b)$ becomes $(-b,\ a-b)$. After four beats the first pair is back at the start, and the second pair after three.

"What always comes back must be all right," said Oliver. Alice asked him to measure on the way.

![Figure 5. Squares of the lengths, starting from (1, 1). Dials 5 and 6 keep the 2, dials 7 and 8 show 2, 1, 1, 2.](figs/05-en.svg)

The second pair does come back after three beats, but on the way the arrow is shorter. The plate has the column $(-1,-1)$, and its length is $\sqrt2$. Even its eigenvalues lie on the circle, for after three beats every factor must be $1$. That they lie there is necessary for a unitary machine. It is not enough.

## The road so far

![Figure 6. From a letter of complaint to dials that come back.](figs/06-en.svg)

The ruler maker answered Hall Three. She wrote that the wood was a present, and that from now on everything would travel through the machine with the $4i$.

::: {.verse}
**The Transport Machine**

| It turns the hands, it mixes them,
| It leaves no dial at rest,
| And yet the ruler finds no change
| In any single test.
|
| And should you want your arrow back,
| The partner knows the way.
| It turns to left what turned to right
| And has no more to say.
:::

One plate was left over in the straw, and there was an $i$ in it. Alice turned it over, mirrored it, and it was the same plate as before. What does a machine do that is its own partner?

## The mathematical secret

> **Unitary operator.** Let $U$ be an operator on a complex inner product space $V$ of finite dimension. The following statements say the same, and then $U$ is called unitary:
>
> 1. $\langle Uu,Uv\rangle=\langle u,v\rangle$ for all $u,v$ in $V$;
> 2. $\lVert Uv\rVert=\lVert v\rVert$ for all $v$ in $V$;
> 3. $U^*U=I$, that is, $U^{-1}=U^*$;
> 4. $U$ sends every orthonormal basis to an orthonormal basis;
> 5. in an orthonormal basis the columns of the matrix of $U$ are orthonormal.
>
> **Eigenvalues.** Every eigenvalue of a unitary operator satisfies $|\lambda|=1$, and eigenvectors for different eigenvalues are orthogonal.
>
> **New axes.** If one passes from one orthonormal basis to another, the matrix $A$ of an operator becomes $P^*AP$ with a unitary matrix $P$.

An operator is a linear map from a space to itself. $I$ is the identity and $U^{-1}$ the inverse map. In test 3 the equation $U^*U=I$ is enough, because in finite dimension a map that loses no vector can be inverted. In the last statement the columns of $P$ are the new basis vectors, written in the old axes. If two unitary machines run one after the other, the result is unitary, because no length changes on either journey.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Unitary | The ruler shows the same before and after the journey | Machines that keep lengths and right angles |
| Test of the columns | Three measurements on the plate | Decide it for all arrows at once |
| $U^*U=I$ | The partner walks the way back | An inverse without solving equations |
| $\lvert\lambda\rvert=1$ | The factor only turns the hands | Where eigenvalues can lie |
| Dials 7 and 8 | They come back, but not with the same length | Coming back is not enough |

## Think about it

1. A plate has the rows $(1,i)$ and $(i,1)$. By which positive number must one divide it to make it unitary?
2. For which numbers $c$ is the machine "multiply by $c$" unitary?
3. A machine multiplies the first dial by $i$ and the second by $-1$. Is it unitary? What are its eigenvalues, and after how many beats is every arrow back?

::: {.answers}
**Answers.** 1. By $\sqrt2$. Both columns have length $\sqrt2$, and between them the ruler shows $1\cdot i+(-i)\cdot1=0$. 2. For the numbers with $|c|=1$, because the length of $cv$ is $|c|$ times the length of $v$. 3. Yes: the columns are $(i,0)$ and $(0,-1)$, both have length $1$, and they are orthogonal. The eigenvalues are $i$ and $-1$. After four beats every arrow is back, because $i^4=1$ and $(-1)^4=1$, and earlier $i$ is not yet at $1$.
:::

## History notes

**Where the name comes from.** According to C. C. MacDuffee's book on matrices of 1933, Alfred Loewy introduced the term "unitary matrix". He did it in a paper of 1900 on families of real quadratic forms and of Hermitian forms, the subject of our next tale.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (U)", MacTutor History of Mathematics Archive.*

**Alfred Loewy (1873 to 1935).** He taught at the University of Freiburg from 1897. By 1916 he had lost the sight of one eye, and after a failed operation in 1928 he was blind. He went on teaching. In 1933 he was forced to retire, because the new Civil Service Law in Germany removed Jewish teachers from the universities. He died in Freiburg two years later.

*Source: J. J. O'Connor and E. F. Robertson, "Alfred Loewy", MacTutor History of Mathematics Archive.*
