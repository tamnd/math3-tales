---
title: The Shortcut on the Blackboard
form: 2
quote: "Please do not hang anything here. The last thing was wrong, and it left a hole."
by: "Notice beside a nail in the drawing office"
---

Oliver's proof fitted on one line of the blackboard, and so he had put a golden frame around the blackboard. He carried it into the drawing office under his arm and asked for a hammer and a nail.

The day before, he had wondered if a recipe that silences a machine can be read off its plate. Now he had one. It was an old friend from A1: the characteristic polynomial, which A1 used in Chapter 8 to find eigenvalues. The machine on the table had two dials and this plate:

$$A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$$

The plate $xI$ has $x$ twice on the main diagonal and 0 beside it. Take $A$ away from it:

$$xI-A=\begin{pmatrix}x-1&-2\\-3&x-4\end{pmatrix}$$

The recipe is the determinant of this plate. For two dials that is one diagonal product minus the other:

$$\det(xI-A)=(x-1)(x-4)-(-2)(-3)=x^2-5x-2$$

Alice put the machine in. Two beats are $A^2$. If the recipe is silent, $A^2$ must be equal to $5A+2I$. She computed the four entries on both sides.

| Entry | $A^2$ | $5A+2I$ |
| --- | --- | --- |
| row 1, column 1 | $1\cdot1+2\cdot3=7$ | $5\cdot1+2=7$ |
| row 1, column 2 | $1\cdot2+2\cdot4=10$ | $5\cdot2=10$ |
| row 2, column 1 | $3\cdot1+4\cdot3=15$ | $5\cdot3=15$ |
| row 2, column 2 | $3\cdot2+4\cdot4=22$ | $5\cdot4+2=22$ |

The hummer was silent. Nobody had looked for a mixture among five plates, and nobody had given a single push. And Oliver had no doubt that it works for each plate, because the proof was on the blackboard.

![Figure 1. Oliver with his framed proof, and the draughtswoman with the nail. The machine on the table is the one that the proof is about.](figs/01-en.svg)

## The line in the frame

On the blackboard it said: in $\det(xI-A)$ put $A$ in the place of $x$. We get $\det(AI-A)=\det 0=0$.

The draughtswoman held the nail. Professor Abel held the blackboard, at arm's length. "This 0 at the end," he asked, "is it a number or a plate?"

It is a number. A determinant gives one number for a whole plate. But the recipe with the machine in it is $A^2-5A-2I$, and this is a plate with four entries. The line in the frame says nothing about these four.

![Figure 2. The line on the blackboard gives one number. What the hummer hears is a plate with four entries.](figs/02-en.svg)

Oliver thought that this was a small matter, since there is a 0 on both sides. So the professor took the chalk and wrote a second line below the first, with the same trick. In place of the determinant he took the trace, the sum of the numbers on the main diagonal:

$$\operatorname{tr}(xI-A)=(x-1)+(x-4)=2x-5$$

Put $A$ in the place of $x$, and the left side is the trace of a plate of zeros, which is 0. So the recipe $2x-5$ should silence $A$ too. In fact

$$2A-5I=\begin{pmatrix}2-5&4\\6&8-5\end{pmatrix}=\begin{pmatrix}-3&4\\6&3\end{pmatrix}$$

and the hummer could be heard in the corridor. The same line proves a true sentence and a false one, and so it proves neither.

The fault sits in the corner of the plate. The first entry of $xI-A$ is $x-1$, one place for one number. A plate with four entries does not go into it. In $\det(xI-A)$ the letter $x$ stands for a number, and it must do so until the determinant is finished.

::: {.verse}
**In the Frame**

| He put the plate where x should be.
| A nought came out for all to see.
| But it was one lone number, though
| The plate has four of them to show.
:::

## Three lines that cancel

Oliver looked at the nail. The recipe is silent all the same, so there must be an honest reason, and it is not much longer.

It begins with a second plate, which A1 used in Chapter 7 and called the **adjugate**. For two dials one exchanges the two entries on the main diagonal and changes the sign of the other two. A plate times its adjugate is the determinant times $I$. The adjugate of $xI-A$ is

$$B(x)=\begin{pmatrix}x-4&2\\3&x-1\end{pmatrix}=xI+B_0,\qquad B_0=\begin{pmatrix}-4&2\\3&-1\end{pmatrix}$$

We multiply the two plates and keep $x$ as a letter. In the first corner stands $(x-1)(x-4)-2\cdot3$, and beside it $(x-1)\cdot2-2\,(x-1)=0$. The other two entries come in the same way, and so

$$(xI-A)(xI+B_0)=(x^2-5x-2)\,I$$

Multiplied out, the left side is $x^2I+x\,(B_0-A)-AB_0$. No value was put in for $x$, it was a letter all the time. So in each of the four places the same recipe in $x$ stands on both sides, and the same recipe has the same coefficients. We write the four coefficients of a power together as one plate. This gives one line for each power, and there is no $x$ in any of them any more.

Now we may multiply each line by a plate, as we may with any equation between plates. We multiply the line of $x^2$ by $A^2$, the line of $x$ by $A$ and the last line by $I$, each time from the left.

| Power | The line | times | Left side | Right side |
| --- | --- | --- | --- | --- |
| $x^2$ | $I=I$ | $A^2$ | $A^2$ | $A^2$ |
| $x$ | $B_0-A=-5I$ | $A$ | $AB_0-A^2$ | $-5A$ |
| $1$ | $-AB_0=-2I$ | $I$ | $-AB_0$ | $-2I$ |
| sum | | | $0$ | $A^2-5A-2I$ |

On the left $A^2$ comes once with plus and once with minus, and so does $AB_0$. Nothing stays. So nothing stays on the right, and there stands the recipe with the machine in it.

![Figure 3. The left side of the three lines. Each plate comes once with plus and once with minus.](figs/03-en.svg)

::: {.verse}
**Three Lines**

| Three lines, and each is given A.
| What one brings in, one takes away.
| The left side cancels bit by bit.
| The right side has to equal it.
:::

With $n$ dials the table has $n+1$ lines and cancels in the same way, each line with the next. The adjugate is then built from smaller determinants. That it does its work for each size we take on trust here. The proof is in the handbook, section 5.4. It uses only adding and multiplying, so it holds over each field, and also on the clocks.

This is the **Cayley-Hamilton theorem**: each plate of finite size is silenced by its own characteristic polynomial, $\det(xI-A)$. The handbook writes $\chi_A$ for it, with the Greek letter chi.

## What one saves

The characteristic polynomial of a machine with $n$ dials has degree $n$. So the shortest recipe has degree $n$ at most. In 5.3 we knew only that $n^2+1$ plates are enough to find a mixture. For ten dials these were 101 plates, and now 11 are enough.

![Figure 4. How many plates one needs at most for a recipe: in 5.3 and now.](figs/04-en.svg)

The shortest recipe divides each recipe that is silent, so it divides the characteristic one. Both have the same roots, because the roots of both are the eigenvalues. But they need not be equal. The two machines from the day with the cold tea show it, and so does a machine that only multiplies by 2.

| Plate with three dials | Characteristic polynomial | Shortest recipe |
| --- | --- | --- |
| $D$: 2, 2, 3 on the diagonal, 0 beside it | $(x-2)^2(x-3)$ | $(x-2)(x-3)$ |
| $J$: the same with a 1 above the diagonal | $(x-2)^2(x-3)$ | $(x-2)^2(x-3)$ |
| $2I$ | $(x-2)^3$ | $x-2$ |

Each root stands in both columns, in the last one perhaps with a smaller power. So whoever has the characteristic polynomial in factors has only a few cards to test.

The stoker liked something else. He had to press the button a hundred times each night. From $A^2=5A+2I$ one gets three beats without multiplying any two plates:

$$A^3=5A^2+2A=5\,(5A+2I)+2A=27A+10I$$

Each further beat goes the same way, and so each power of $A$ is some number of $A$ and some number of $I$. One can even go back by a beat. From $A^2-5A=2I$ we get $A\cdot\tfrac12(A-5I)=I$, and so

$$A^{-1}=\tfrac12\,(A-5I)=\begin{pmatrix}-2&1\\\tfrac32&-\tfrac12\end{pmatrix}$$

This needs a constant term that is not 0. One finds this term with 0 in the place of $x$: it is $\det(-A)$, and that is $\det A$ or $-\det A$. For two dials it is $\det A$, here $1\cdot4-2\cdot3=-2$. The plate $\begin{pmatrix}1&2\\2&4\end{pmatrix}$ has determinant 0 and the recipe $x^2-5x$. There is nothing to divide by, and this plate has no inverse.

![Figure 5. Each power of A is a mixture of A and I. Two numbers describe it.](figs/05-en.svg)

## The road so far

![Figure 6. Oliver's line goes straight to the result and breaks. The long way holds.](figs/06-en.svg)

A recipe that silences the machine can be read off the plate, and it has only the degree $n$. Oliver's result was right, but his line did not prove it. The proof is the table, where each plate on the left comes once with plus and once with minus.

Oliver wiped his line away and wrote the table in its place. It needed the whole blackboard and a part of the golden frame. Meanwhile the draughtswoman wrote the recipe of $D$ on a card and cut it at the bracket, into $x-2$ and $x-3$. Each piece alone makes the hummer hum. But what does a piece do with the pushes?

## The mathematical secret

> **The characteristic polynomial.** For an $n\times n$ matrix $A$ over a field $F$ let $\chi_A(x)=\det(xI-A)$. It has degree $n$ and leading coefficient 1.
>
> **Theorem (Cayley-Hamilton).** $\chi_A(A)=0$. The same holds for an operator on a space of finite dimension.
>
> **Consequences.** The minimal polynomial $m_A$ divides $\chi_A$, its degree is at most $n$, and the two have the same roots in $F$.
>
> **The inverse.** If $\det A\neq0$, then $A^{-1}$ is a polynomial in $A$.

The 0 in the theorem is a matrix. In $\chi_A(A)$ one first computes the coefficients with the letter $x$ and then puts the matrix into the finished polynomial.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| $\chi_A(A)=0$ | $A^2$ and $5A+2I$, four entries | Read a silent recipe off the plate |
| The false line | One number and four entries | Ask what kind of thing a 0 is |
| The test with the trace | $2A-5I$ hums | See if a proof proves too much |
| The true reason | Each plate with plus and with minus | Carry the theorem to all sizes |
| $m_A$ divides $\chi_A$ | 2, 2, 3 | Have few cards to test |
| Powers and inverse | $27A+10I$ | Calculate without multiplying plates |

## Think about it

1. Find the characteristic polynomial of $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ and write the inverse as a mixture of this plate and $I$.
2. The shear $S=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ has the recipe $(x-1)^2$. Show that $S^{100}=100S-99I$, without a hundred products.
3. On the clock with two hours, take $G=\begin{pmatrix}1&1\\1&0\end{pmatrix}$. What is $G^2$ as a mixture, and after how many beats is everything as it was?

::: {.answers}
**Answers.** 1. $(x-2)(x-1)-1=x^2-3x+1$. So $3A-A^2=I$, and the inverse is $3I-A=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$. 2. Let $N=S-I$. Then $N^2=0$, so each further factor $I+N$ only adds one $N$: $S^2=I+2N$, $S^3=I+3N$, and $S^{100}=I+100N=100S-99I=\begin{pmatrix}1&100\\0&1\end{pmatrix}$. 3. The recipe is $x^2-x-1$, and on this clock $-1$ is 1, so $G^2=G+I$. Then $G^3=G^2+G=2G+I=I$, because 2 is 0. After three beats everything is as it was.
:::

## History notes

**The labour of a formal proof.** In 1858 Arthur Cayley published a memoir on matrices. In it he showed that a matrix of two rows satisfies its own characteristic equation, and he wrote that he had checked it for three rows. For the general case he had "not thought it necessary to undertake the labour of a formal proof". William Rowan Hamilton had found a special case a few years before, with his quaternions. The first proof for all sizes came from Georg Frobenius in 1878, and he did not know Cayley's memoir. When he had read it, he named the theorem after Cayley.

*Source: J. J. O'Connor and E. F. Robertson, "Matrices and determinants", MacTutor History of Mathematics Archive.*
