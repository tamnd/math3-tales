---
title: Count the Pluses
form: 2
quote: "We have never met. But he leaves the lid off the glue."
by: "The floor layer, on the man who works at night"
---

The glue was dry again, and on the floor stood a sum in chalk that nobody had ordered. The floor layer knew her floor. Its height at $(x,y)$ is $x^2+4xy+y^2$, and she had built it from two bent sheets, $(x+2y)^2$ and $-3y^2$. The chalk claimed something else:

$$\tfrac32(x+y)^2-\tfrac12(x-y)^2.$$

"Open the brackets," said Alice. The first square gives $\frac32$ of $x^2$ and of $y^2$ and $3xy$, the second takes $\frac12$ of each away again and brings another $xy$. Together they make $x^2+4xy+y^2$. The night layer was right. So was the day layer.

| | By day | By night |
|---|---|---|
| Rods | (1, 0) and (-2, 1) | (1/2, 1/2) and (1/2, -1/2) |
| Readings of the rods | 1 and -3 | 3/2 and -1/2 |
| Rods with each other | 0 | 0 |

Oliver took this as good news. The bender charges two pence for a sheet that is bent up and five for one that is bent down, because he must climb on the table for it. If two people get different numbers, a third may get better ones. Why not two sheets that are both bent up? He sharpened a pencil and began to look for rods.

## The numbers are nobody's

How free are the numbers? Take a rod of the day layer and make it twice as long. Then its reading is four times as large, because it stands under both feet. A rod that is $t$ times as long gets $t^2$ times its reading. So $1$ and $-3$ can become $4$ and $-3$, or $1$ and $-300$.

With real numbers we can go further and tidy up. Divide a rod that reads $d\neq0$ by $\sqrt{|d|}$. Then it reads $1$ or $-1$. Each symmetric meter with real numbers therefore has rods that are orthogonal for it and that read only $1$, $-1$ and $0$. All sizes are gone. But $t^2$ is never negative, so in this way no minus ever turned into a plus.

"In this way," said Oliver, and he went on looking.

## Why he will not find them

Suppose he had two rods $\mathbf r_1$ and $\mathbf r_2$ that both read a plus and read $0$ with each other. Each arrow of the plane is $a\mathbf r_1+b\mathbf r_2$, and its reading is

$$a^2B(\mathbf r_1,\mathbf r_1)+b^2B(\mathbf r_2,\mathbf r_2).$$

Two squares with two pluses: this is positive for every arrow but zero. But the arrow $(-2,1)$ reads $-3$ on this floor. It read that by day and it reads it at night. So two such rods do not exist, and Alice took the pencil out of his hand.

Two minuses are out of the question too, because $(1,0)$ reads $1$. What remains is one plus and one minus.

![Figure 1. The floor from above. In the coloured part the height is positive, in the white part negative. Each pair has one rod in each part.](figs/01-en.svg)

## In space one has to count directions

In the plane one arrow was enough. In space there is more room for doubts. Take the meter with the reading $x^2+y^2-z^2$, two pluses and one minus. Could a cleverer person get one plus and two minuses?

Two rods with a plus span a plane, and in this plane every arrow but zero reads a plus. Here it is the floor $z=0$. The clever person would have two rods with a minus, and they too span a plane, in which every arrow but zero reads a minus. But two planes through the zero of our space always share a line. An arrow on this line would have to read a plus and a minus at the same time, and this cannot be.

![Figure 2. Arrows inside the double cone read a minus. The plane z = 0 meets the cone only in 0, and each other plane through 0 meets the plane z = 0 in a line.](figs/02-en.svg)

It is the same with $n$ directions. Say one person has $p$ rods with a plus and another has $p'$. The first $p$ rods span a space of dimension $p$ in which each nonzero arrow reads a plus. The other person's rods with a minus or a $0$ span a space of dimension $n-p'$ in which no arrow reads a plus. So the two spaces share only the zero. By the count of dimensions from Chapter 1 this needs room for both:

$$p+(n-p')\le n,\qquad\text{so}\qquad p\le p'.$$

In our space with $n=3$, $p=2$ and $p'=1$ the left side would be $2+2=4$, and there is room only for $3$. Now they change roles, and $p'\le p$. The numbers of pluses are equal! For the minuses one argues in the same way, and whatever is left over are the zeros.

This is the **law of inertia**, and its author chose the word because the signs stay as they are, like a cart that nobody pushes. The three numbers $(n_+,n_-,n_0)$ of pluses, minuses and zeros are called the **signature** of the form. Our floor has the signature $(1,1,0)$.

::: {.verse}
**The Night Shift**

| He clears by night, I clear by day,
| We never meet along the way.
| His numbers are not mine at all,
| They may be great, they may be small.
|
| But count the pluses, his and mine,
| And count each minus, line by line:
| No rods on earth, no trick, no art
| Can pull the two accounts apart.
:::

## Six kinds of floor

The rods with $1$, $-1$ and $0$ now sort everything. Two forms over the real numbers are equivalent if and only if they have the same signature. In the plane this leaves six kinds, and in space there are ten.

![Figure 3. The six kinds of quadratic form in the plane, with their signatures.](figs/03-en.svg)

The count belongs to real numbers. With complex numbers $i\mathbf r$ reads minus what $\mathbf r$ reads, and only the rank is left. With fractions one cannot always shrink a rod to $1$, as we saw at the nail with the height $3$.

## Three ways to count

Must one always clear the cross terms to know the signs? No, there are two shortcuts.

The first uses eigenvalues. For rods of length $1$ at right angles the mover and the meter change by one rule, so we may read the plate as a mover for a moment. Volume 1 showed that a symmetric plate has such rods which are eigenvectors (the spectral theorem). With them the plate has only the eigenvalues on its diagonal, and these are the readings. For $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ these are $3$ and $-1$. One plus, one minus. The night layer had used exactly these directions.

The second uses the corners of the plate. Write down $1$, then the determinant of the first corner, then that of the first two rows and columns, and so on. If no $0$ comes, each change of sign in this list is one minus.

![Figure 4. The corners of three plates and their determinants. In the third list a 0 comes, and the list does not decide.](figs/04-en.svg)

| Plate | Squares | Eigenvalues | Corners |
|---|---|---|---|
| $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ | $1,-3$ | $3,-1$ | $1,1,-3$: one change |
| $\begin{pmatrix}2&1&0\\1&2&1\\0&1&2\end{pmatrix}$ | $2,\frac32,\frac43$ | $2$ and $2\pm\sqrt2$ | $1,2,3,4$: no change |
| the plate with three rows from the second tale | $1,-3,\frac13$ | one minus, two pluses | $1,1,0,-1$: no answer |

Why do the corners work? To clear from above is to subtract a multiple of an upper row from a lower row, and then the same with the columns. Inside a corner this is a step that keeps its determinant, because the upper row lies in the corner too. At the end only the numbers $d_1,d_2,d_3$ of the squares stand on the diagonal, and the corners are $d_1$, $d_1d_2$ and $d_1d_2d_3$. So each $d$ is one corner divided by the corner before. For the second plate these are $\frac21$, $\frac32$ and $\frac43$. Where a corner is $0$, one would have to divide by it, and one must count in another way.

## A plus becomes a minus

Can one bend the plate itself? Take $x^2+2axy+y^2$ and turn $a$ up slowly from $0$. Its determinant is $1-a^2$. At first there are two pluses. At $a=1$ we have $(x+y)^2$, one plus and one zero. Beyond that there is a plus and a minus.

![Figure 5. The floor for a = 1/2, a = 1 and a = 2. The dark line rises at both ends, then it lies flat, and then it falls.](figs/05-en.svg)

An eigenvalue that goes from plus to minus must go through $0$. If the plate changes gently and its determinant never gets $0$, then no eigenvalue goes through $0$, and the signature stays.

Even Number Eight has to obey, the old machine at the bottom of the Works that nobody has seen from outside. It has eight dials, and one beat turns the numbers $\mathbf v=(v_1,\dots,v_8)$ on them into

$$T\mathbf v=(v_2,\ v_3,\ 0,\ 0,\ -v_6,\ v_5,\ -v_8,\ v_7-v_8).$$

The professor took the dot product of $\mathbf v$ and $T\mathbf v$. What dials 5 and 6 give is $-v_5v_6+v_6v_5=0$, and in the same way $v_7v_8$ goes away. There remains $v_2(v_1+v_3)-v_8^2$. A product of two free numbers has one plus and one minus, $-v_8^2$ is one more minus, and the other five are zeros. The signature is $(1,2,5)$.

There is one meter which everybody lives in. Physicists put together a time $t$ and three distances, and they read $t^2-x^2-y^2-z^2$ if light travels one unit of distance in one unit of time. A passenger in a fast train uses other rods than the people on the platform and gets other times and distances. But the reading is the same for both, and so is the signature: one plus for the time and three minuses for the space.

## The road so far

![Figure 6. From two sums in chalk to three numbers that do not depend on rods.](figs/06-en.svg)

Oliver paid seven pence, two for the plus and five for the minus. The floor layer wrote "Agreed. One plus, one minus. Lid on the glue, please" under the chalk.

In the morning the lid was on. Beside it lay a marble and a drawing of a floor that was not a quadratic form: $x^4-2x^2+y^2$. "Can stay in three places," said the note. "But will it?" Has a floor like this any pluses and minuses to count?

## The mathematical secret

> **Sylvester's law of inertia:** let $B$ be a symmetric bilinear form on a real vector space of finite dimension $n$. In each orthogonal basis for $B$ the numbers $n_+$, $n_-$ and $n_0$ of basis vectors with $B(\mathbf r,\mathbf r)>0$, $<0$ and $=0$ are the same.
>
> **Signature:** $(n_+,n_-,n_0)$. The rank is $n_++n_-$. Two real quadratic forms on spaces of dimension $n$ are equivalent if and only if they have the same signature.
>
> **Eigenvalues:** for a real symmetric matrix $A$ the signature counts the positive, negative and zero eigenvalues, each as often as it occurs.
>
> **Corners:** if all corner determinants $D_1,\dots,D_n$ are different from $0$, then $n_-$ is the number of changes of sign in $1,D_1,\dots,D_n$.

$n_+$ is also the largest dimension of a subspace on which the form is positive for each nonzero vector. In this sentence there are no rods at all, and this is the reason behind the law. If all are pluses, so $n_+=n$, the form is called positive definite.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Only the signs are common | Day book and night book | Compare two ways of clearing |
| The proof | Two planes in space share a line | See why no rods will do better |
| Signature | Three numbers on one tag | Sort all real quadratic forms |
| Corner determinants | $1$, corner, larger corner, whole plate | Count minuses quickly, if no $0$ comes |
| Through $0$ | $a=1$, the gutter between bowl and saddle | Know where a sign can change |

## Think about it

1. What is the signature of $xy$, and what is that of $x^2+6xy+9y^2$?
2. A plate with two rows has a negative determinant. What is its signature? Is a positive determinant also enough to know it?
3. Two spaces of dimension $3$ lie in a space of dimension $5$. Could the form be positive on the one and negative on the other, for all nonzero arrows?

::: {.answers}
**Answers.** 1. $xy=\frac14(x+y)^2-\frac14(x-y)^2$ has $(1,1,0)$, and $(x+3y)^2$ has $(1,0,1)$. 2. The determinant is the product of the two eigenvalues, so with a minus there is one of each sign, and the signature is $(1,1,0)$. A positive determinant leaves $(2,0,0)$ and $(0,2,0)$. The first corner tells them apart. 3. No. Since $3+3>5$, the two spaces share a nonzero arrow, and it would have to read a plus and a minus.
:::

## History notes

**An actuary with a law.** James Joseph Sylvester worked for a life assurance company in London and gave private lessons in mathematics, one of them to Florence Nightingale. In the same years he studied law, and at the law courts he met Arthur Cayley, who was a lawyer too. They talked about mathematics while they walked around the courts, and out of such talks came a good part of the theory of matrices. In 1852 Sylvester published the theorem on the pluses and minuses and called it the law of inertia. He was fond of inventing words, and also of poetry: later he wrote a book on *The Laws of Verse* and signed himself as its author. The word "signature" for the count came in 1895, from Georg Frobenius.

*Source: J. J. O'Connor and E. F. Robertson, "James Joseph Sylvester", MacTutor. J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*
