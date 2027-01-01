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

So the old machine had stretched the wood. Whoever tests it with $(1,0)$ alone finds nothing. And what about the new one? The table says nothing on a fifth arrow.

![Figure 1. The squares of the lengths of the four arrows. Each bar shows what the first dial gives and what the second dial gives.](figs/01-en.svg)

## It is enough to look at the plate

An arrow $(a,b)$ is $a$ times the first rod and $b$ times the second one. The machine sends the rods to the two columns $c_1$ and $c_2$ of its plate, and so $(a,b)$ becomes $ac_1+bc_2$. Alice let the ruler loose on this sum. The square of the length of $ac_1+bc_2$ is

$$|a|^2\lVert c_1\rVert^2+2\operatorname{Re}\bigl(\bar a\,b\,\langle c_1,c_2\rangle\bigr)+|b|^2\lVert c_2\rVert^2,$$

where $\operatorname{Re}$ stands for the real part of a number. If both columns have length $1$ and the ruler shows $0$ between them, only $|a|^2+|b|^2$ is left. This is the square of the length before the journey. So for a box with two dials, three measurements on the plate are enough for all arrows. With more dials the same sum has more terms. Then one measures the length of every column, and lays the ruler between every two columns.

For $U$ the columns are $\frac15(3,4i)$ and $\frac15(4i,3)$. Their lengths are $1$, because $9+16=25$. Between them the ruler shows

$$\tfrac1{25}\bigl(3\cdot4i+\overline{4i}\cdot3\bigr)=\tfrac1{25}(12i-12i)=0.$$

Oliver had suggested a cheaper copy of the machine, without any $i$:

$$\frac15\begin{pmatrix}3&4\\4&3\end{pmatrix}.$$

The columns still have length $1$, but the ruler shows $\frac{24}{25}$ between them, and $(1,1)$ comes out as $\frac15(7,7)$. The square of the length grows from $2$ to $\frac{98}{25}$. With four positive numbers nothing can cancel between the columns. Something must turn the other way. In $U$ the mirror and the $i$ do this, and a minus sign can do it too: the rows $\frac15(3,-4)$ and $\frac15(4,3)$ also pass the test.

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
| Has each the length of one? And then:
| Do they stand square, these two?
| If all three answers come out right,
| Then all the wood goes through.
:::

## The whole ruler goes through

A machine that changes no length changes nothing else that the ruler shows. For two arrows $w$ and $v$, the polarization of 8.2 makes $4\langle w,v\rangle$ from four lengths:

$$\lVert w+v\rVert^2+i\lVert iw+v\rVert^2-\lVert-w+v\rVert^2-i\lVert-iw+v\rVert^2.$$

For $Uw$ and $Uv$ it takes the lengths of $Uw+Uv$, $iUw+Uv$ and so on. But these are $U(w+v)$, $U(iw+v)$ and so on, and $U$ changes no length. So the four numbers are the same, and with them the answer of the ruler:

$$\langle Uw,Uv\rangle=\langle w,v\rangle\qquad\text{for all }w\text{ and }v.$$

Right angles stay right angles, and rods come out as rods. Such a machine is called **unitary**. With two dials and only real numbers we know these machines from A1: they are the turns and the reflections. With more dials one machine can turn a pair of dials and reflect another dial at the same time.

![Figure 3. Two real machines and the circle of all arrows of length 1. The quarter turn keeps the circle, the old machine L makes an ellipse of it. The black arrow shows where (1, 0) goes, the orange one where (0, 1) goes.](figs/03-en.svg)

Now the partner from 8.4 can help. It carries the left $U$ over to the right, and the equation reads $\langle w,U^*Uv\rangle=\langle w,v\rangle$ for all $w$. Two arrows that give the same number with every $w$ are the same arrow. So $U^*Uv=v$, or for short

$$U^*U=I,$$

where $I$ is the machine that does nothing. One can also read this backwards. If $U^*U=I$, then $\langle Uv,Uv\rangle=\langle v,U^*Uv\rangle=\langle v,v\rangle$, and no length changes. Here was the answer to Alice's question from last time: a machine is undone by its partner if and only if it keeps all lengths. One does not have to solve equations for the way back. One turns the plate over and mirrors it, and the partner

$$U^*=\frac15\begin{pmatrix}3&-4i\\-4i&3\end{pmatrix}$$

makes $(2,i)$ again of $\frac15(2,11i)$.

## Where the numbers of such a machine lie

Some arrows only get a factor in the machine. They are called eigenvectors, and the factor is the eigenvalue. For our $U$ they are quickly found:

$$U\begin{pmatrix}1\\1\end{pmatrix}=\frac{3+4i}5\begin{pmatrix}1\\1\end{pmatrix},\qquad U\begin{pmatrix}1\\-1\end{pmatrix}=\frac{3-4i}5\begin{pmatrix}1\\-1\end{pmatrix}.$$

If $Uv=\lambda v$, then $v$ comes out $|\lambda|$ times as long. A unitary machine does not allow this, so $|\lambda|=1$: every eigenvalue lies on the circle of the numbers of size $1$. The factor can only turn the hands, all of them by the same angle. The quarter turn of the plane has no eigenvector with real numbers. On our boxes it has two: $(1,-i)$ gets the factor $i$, and $(1,i)$ gets $-i$.

![Figure 4. The eigenvalues of U and of the quarter turn. All of them lie on the circle of the numbers of size 1.](figs/04-en.svg)

And look at the two eigenvectors: $(1,1)$ and $(1,-1)$ are orthogonal. They had to be. If $Uw=\lambda w$ and $Uv=\mu v$, with two different numbers (the Greek letters are called lambda and mu), then the ruler shows

$$\langle w,v\rangle=\langle Uw,Uv\rangle=\bar\lambda\mu\,\langle w,v\rangle.$$

Because $|\lambda|=1$, $\bar\lambda=\frac1\lambda$. So $\bar\lambda\mu=\frac\mu\lambda$ is not $1$, and only $\langle w,v\rangle=0$ remains.

Cut to length $1$, these two arrows are new rods. Let them be the columns of a plate $P$. Then $P$ turns the coordinates in the new rods into the numbers on the dials. Its columns are rods, so $P$ is unitary, and $P^*$ goes the way back. What does the plate of $U$ look like for somebody who counts in the new rods? He goes from his coordinates to the dials, lets the machine run, and goes back:

$$P^*UP=\frac15\begin{pmatrix}3+4i&0\\0&3-4i\end{pmatrix},\qquad P=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.$$

In these rods the machine multiplies each coordinate by one number and mixes nothing.

## Two dials that come back

The new machine passed, and it came out of the straw. Oliver thought of a test without a ruler: let the machine run until everything is back. He tried it on dials 5 to 8 of Number Eight, the machine with eight dials from 8.4. At each beat dials 5 and 6 make a quarter turn, $(a,b)$ becomes $(-b,a)$. On dials 7 and 8 $(a,b)$ becomes $(-b,\ a-b)$. After four beats the first pair is back at the start, and the second pair after three.

"What always comes back must be all right," said Oliver. Alice asked him to measure on the way.

![Figure 5. Squares of the lengths, starting from (1, 1). Below each bar stands the arrow after this beat. Dials 5 and 6 are back after four beats, dials 7 and 8 after three.](figs/05-en.svg)

The second pair does come back after three beats, but on the way the arrow is shorter. The plate has the column $(-1,-1)$, and its length is $\sqrt2$. Even its eigenvalues lie on the circle. After three beats each eigenvector is back, so the third power of its factor is $1$, and then the factor has the size $1$. So a machine whose eigenvalues all lie on the circle can still change lengths.

## The road so far

![Figure 6. From a letter of complaint to dials that come back.](figs/06-en.svg)

The ruler maker answered Hall Three. She wrote that the wood was a present, and that from now on everything would travel through the machine with the $4i$.

::: {.verse}
**The Transport Machine**

| It turns the hands, it mixes them,
| As if it did not care,
| And yet the ruler on its bench
| Finds every length still there.
|
| And should you want your arrow back,
| The partner knows the way.
| It puts each hand back where it stood
| When it was sent away.
:::

One plate was left over in the straw, and there was an $i$ in it. Alice turned it over, mirrored it, and it was the same plate as before. What does a machine do that is its own partner?

## The mathematical secret

> **Unitary operator.** Let $U$ be an operator on a complex inner product space $V$ of finite dimension. The following statements say the same, and then $U$ is called unitary:
>
> 1. $\langle Uw,Uv\rangle=\langle w,v\rangle$ for all $v,w$ in $V$;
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
| Test of the columns | For two dials, three measurements on the plate | Decide it for all arrows at once |
| $U^*U=I$ | The partner walks the way back | An inverse without solving equations |
| $\lvert\lambda\rvert=1$ | The factor only turns the hands | Where eigenvalues can lie |
| New axes $P^*AP$ | To the dials, through the machine, and back | The plate for other rods |
| Dials 7 and 8 | They come back, but not with the same length | Coming back is not enough |

## Think about it

1. A plate has the rows $(1,i)$ and $(i,1)$. By which positive number must one divide it to make it unitary?
2. For which numbers $c$ is the machine "multiply by $c$" unitary?
3. A machine multiplies the first dial by $i$ and the second by $-1$. Is it unitary? What are its eigenvalues, and after how many beats is every arrow back?

::: {.answers}
**Answers.** 1. By $\sqrt2$. Both columns have length $\sqrt2$, and between them the ruler shows $1\cdot i+(-i)\cdot1=0$. 2. For the numbers with $|c|=1$, because the length of $cv$ is $|c|$ times the length of $v$. 3. Yes: the columns are $(i,0)$ and $(0,-1)$, both have length $1$, and they are orthogonal. The eigenvalues are $i$ and $-1$. After four beats every arrow is back, because $i^4=1$ and $(-1)^4=1$, and earlier $i$ is not yet at $1$.
:::

## History notes

**Where the name comes from.** According to C. C. MacDuffee's book on matrices of 1933, Alfred Loewy introduced the term "unitary matrix". He did it in a paper of 1900 on families of real quadratic forms and of Hermitian forms. The plates of Hermitian forms are the subject of our next tale.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (U)", MacTutor History of Mathematics Archive.*

**Alfred Loewy (1873 to 1935).** He taught at the University of Freiburg from 1897. By 1916 he had lost the sight of one eye, and after a failed operation in 1928 he was blind. He went on teaching. In 1933 he was forced to retire, because the new Civil Service Law in Germany removed Jewish teachers from the universities. He died in Freiburg two years later.

*Source: J. J. O'Connor and E. F. Robertson, "Alfred Loewy", MacTutor History of Mathematics Archive.*
