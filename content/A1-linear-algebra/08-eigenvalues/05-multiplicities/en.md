---
title: Two Crates with One Label
form: 2
---

Two crates came with the noon train, and they had the same label, the same weight and the same number of nails. One was for the baker, who had ordered a machine that makes everything twice as large. The other was for the tailor, who had ordered something with a slant in it, for sleeves. In that country the label of a machine does not say what the machine is for. It gives the characteristic equation, whose solutions are the eigenvalues, and both labels said

$$(\lambda-2)^2=0$$

The station master looked at one crate and then at the other. He said that a label was a label. He would give the left crate to whoever came first. Oliver agreed with him: if two machines have the same equation, they must be the same machine. The nails were good ones, and nobody wanted to pull them out. How could Alice find out whether he was right?

![Figure 1. Two crates on the platform. The equations on their labels are the same.](figs/01-en.svg)

## A slot and two arrows

Each crate had a slot for letters, or in this case for arrows. Oliver put $(1,0)$ into both of them, and both gave back $(2,0)$. He was satisfied. Alice put in $(0,1)$. From the left crate came $(0,2)$, and from the right crate came $(1,2)$, leaning over like a man who looks round a corner. Two arrows are enough to know a machine with two rows, for the answers are its columns:

$$B=\begin{pmatrix}2&0\\0&2\end{pmatrix},\qquad T=\begin{pmatrix}2&1\\0&2\end{pmatrix}$$

| What we ask | Baker's machine $B$ | Tailor's machine $T$ |
|---|---|---|
| The equation | $(\lambda-2)^2=0$ | $(\lambda-2)^2=0$ |
| Sum of the diagonal (trace) | 4 | 4 |
| Determinant | 4 | 4 |
| Where it sends (1, 0) | (2, 0) | (2, 0) |
| Where it sends (0, 1) | (0, 2) | (1, 2) |
| Arrows that keep their line | all | only those along (1, 0) |

So the label does not tell everything. It tells which numbers a machine has. It does not tell how many arrows live with each number.

![Figure 2. Sixteen arrows go in, blue, and come out, orange. The baker's machine turns none of them. The tailor's machine turns all except the two that lie flat.](figs/02-en.svg)

## Chairs and guests

But why does the number $2$ stand twice on the label, if only one direction belongs to it? Think of the equation as somebody who lays the table. The factor $(\lambda-2)$ occurs twice, so two chairs are put out at table Two. The number of chairs is called the **algebraic multiplicity** of the eigenvalue. Then the guests arrive. They are the eigenvectors, but multiples of one arrow count as one guest, because they come arm in arm on the same line. So we count independent directions. This number, the dimension of the eigenspace, is the **geometric multiplicity**.

For the baker's machine there are two chairs and two guests. For the tailor's there are two chairs and one guest.

![Figure 3. The label sets the chairs. How many of them are taken, only the machine can tell.](figs/03-en.svg)

::: {.verse}
**Dinner at Table Two**

| The label said that two would dine,
|     And so we laid for two:
| Two plates, two chairs, two spoons in line,
|     A bowl of turnip stew.
|
| At eight came One-and-Nought, polite,
|     And sat, and passed the bread.
| We waited for the rest all night.
|     "There is no rest," she said.
:::

There are two rules at this dinner. The first is that at least one guest comes to every table. A table stands there only because $\det(A-\lambda I)=0$, and a machine with determinant zero sends some arrow to zero, although it is not zero itself. That arrow is the guest.

The second rule is that there are never more guests than chairs. Suppose that two independent guests come to table Two. Describe every arrow by steps along these two, and by steps in some other directions if there are more dimensions. Seen in this way the machine only doubles along the first two directions, so it has $2$ and $2$ on its diagonal and zeros below them. The factor $(\lambda-2)$ is then in the equation at least twice, because a new description does not change a determinant (see tale 7.6), and so it does not change the equation either. In short, each guest brings a chair:

$$1\le\text{geometric multiplicity}\le\text{algebraic multiplicity}$$

## When every chair is taken

Now we can say when a machine can be **diagonalized**, that is, when enough of its eigenvectors exist to take every arrow apart. A machine with $n$ rows needs $n$ independent ones. If its equation has only real solutions, then the label puts out $n$ chairs in all. Guests from different tables are always independent. So the machine is diagonalizable exactly when every chair is taken. If one stays empty, the machine is called **defective**. This only means that something is missing, and does not mean that it is broken.

| Machine | Table | Chairs | Guests | Diagonalizable? |
|---|---:|---:|---:|---|
| $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | 3 | 1 | 1 | yes |
| | 1 | 1 | 1 | |
| $\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix}$ | 1 | 2 | 2 | yes |
| | 4 | 1 | 1 | |
| $\begin{pmatrix}3&1&0\\0&3&0\\0&0&3\end{pmatrix}$ | 3 | 3 | 2 | no |
| $\begin{pmatrix}3&1&0\\0&3&1\\0&0&3\end{pmatrix}$ | 3 | 3 | 1 | no |

A table with one chair never makes trouble, because at least one guest comes and at most one can sit. That is why a machine with $n$ different numbers is always all right. A table with several chairs may be full, as in the second line. You must look.

And you must look with care, because an empty chair is not always so easy to see as in the tailor's machine. Here is one without a zero and without a single $2$:

$$H=\begin{pmatrix}3&1\\-1&1\end{pmatrix}$$

Its trace is $4$ and its determinant is $3\cdot1-1\cdot(-1)=4$, so its label is once more $(\lambda-2)^2=0$. Subtract $2$ on the diagonal. Then the first row says $x+y=0$ and the second says $-x-y=0$, which is the same, and there is only one guest, $(1,-1)$. To count guests you always do the same: solve $(A-\lambda I)\mathbf v=\mathbf 0$ and count the free directions.

## Where the second guest is

Alice did not like the empty chair. She changed one number of the tailor's machine by a little, and called the change $\varepsilon$, which is a letter that people use for small things:

$$\begin{pmatrix}2&1\\0&2+\varepsilon\end{pmatrix}$$

Now there are two different numbers, $2$ and $2+\varepsilon$, and two guests, $(1,0)$ and $(1,\varepsilon)$. You can test the second one: the machine sends it to $(2+\varepsilon,\ 2\varepsilon+\varepsilon^2)$, and this is $2+\varepsilon$ times the arrow. If $\varepsilon$ gets smaller, the second arrow comes down towards the first like the blade of a pair of scissors, and when $\varepsilon$ is $0$, they are one arrow.

![Figure 4. The second eigenvector for ε = 1, 0.5 and 0.1, and at last for ε = 0.](figs/04-en.svg)

This matters to everybody who calculates with measured numbers. A tiny error can part the scissors again, so on paper the machine looks harmless. But with two arrows that are almost the same one, it is bad to take anything apart. The pieces become enormous and nearly cancel each other.

## What the empty chair leaves behind

Can we still say what a hundred passes will do? For the baker's machine it is easy, since $B^k$ multiplies everything by $2^k$. Alice sent $(0,1)$ through the tailor's machine several times and kept a list.

| Passes $k$ | First number | Second number | First divided by second |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 0 |
| 1 | 1 | 2 | 0.5 |
| 2 | 4 | 4 | 1 |
| 3 | 12 | 8 | 1.5 |
| 4 | 32 | 16 | 2 |
| 5 | 80 | 32 | 2.5 |

The second number doubles, as it should. The first number also doubles, but in every pass it is given a present by the second. After $k$ passes it has received $k$ presents. An early present is small, but it is doubled in many passes. A late one is large, but it is doubled in few. So in the end all are of the same size, $2^{k-1}$. In pass 3, for example, the first number was given $1$, $2$ and $4$, which have become $4$, $4$ and $4$, and that makes $12$. In general:

$$T^k=\begin{pmatrix}2^k&k\,2^{k-1}\\0&2^k\end{pmatrix}$$

A new factor $k$ has come in. This is the sign by which you know an empty chair. The arrow leans over more and more towards the only guest, but slowly, since the quotient in the last column grows only by $0.5$ in each pass.

![Figure 5. The direction of the arrow (0, 1) after 0 to 8 passes through the tailor's machine. It comes closer to the line of (1, 0), in smaller and smaller steps.](figs/05-en.svg)

Nor is $T$ an odd exception. Seen along $(1,-1)$ and $(1,0)$, the machine $H$ from before is nothing but $T$. In general, every machine whose chairs are all real can be described so that its eigenvalues stand on the diagonal, with zeros everywhere else except for some ones just above the diagonal, one for each empty chair. This is called the **Jordan form**. The proof belongs to a later book, but you may know the name now.

## A door that closes well

A machine with an empty chair hangs above many doors. A door closer is a spring with a brake. The spring pulls the door towards the frame, and the brake works against the speed. Write down the position of the door and its speed as a pair. For one particular brake, and with convenient units, the machine that tells how fast this pair changes is

$$\begin{pmatrix}0&1\\-1&-2\end{pmatrix},\qquad(\lambda+1)^2=0$$

It has two chairs at the number $-1$ and one guest, $(1,-1)$. If the door is opened by $1$ and let go, it stands at $(1+t)e^{-t}$ after the time $t$. The part $e^{-t}$, which shrinks by the same factor in every second, comes from the number $-1$, and the $t$ beside it is the present of the empty chair. How to find such formulas is told in Chapter 9.

![Figure 6. Three doors that were opened to 1 and let go. The weak brake lets the door swing through, the strong one makes it creep, and between them is the brake with the empty chair.](figs/06-en.svg)

With a weaker brake the door swings through the frame and back. With a stronger one it creeps. The double number stands just at the border, where the door closes as fast as it can without swinging. Engineers aim at this border for doors, for scales and for the springs of cars.

## The road so far

![Figure 7. How to find out whether a table is full.](figs/07-en.svg)

The baker got the left crate and the tailor the right one, and each was content. The station master copied a rhyme on the back of the freight bill:

::: {.verse}
**What a Label Tells**

| The label tells how many chairs
|     To set for every number.
| It does not tell who climbs the stairs
|     And who prefers to slumber.
|
| One guest at least will always come,
|     And never more than places.
| Subtract the number, solve the sum,
|     And count the different faces.
|
| If every chair is filled, then send
|     For clerks. They will be able.
| If not, you'll find a $k$, my friend,
|     Left over on the table.
:::

So two machines can have the same equation and be different, and what tells them apart is the number of guests. While they were loading the crates, Euclid the cat walked through a round gate behind the station. The label on this gate said $\lambda^2+1=0$. No real number solves that. Is there a table at which nobody sits at all?

## The mathematical secret

> Let $\lambda$ be an eigenvalue of an $n\times n$ matrix $A$.
>
> **Algebraic multiplicity:** how many times $\lambda$ is a root of $p_A(\lambda)=\det(\lambda I-A)$.
>
> **Geometric multiplicity:** $\dim E_\lambda$, the number of independent eigenvectors with this eigenvalue. It equals $n$ minus the rank of $A-\lambda I$.
>
> **Always:** $1\le$ geometric $\le$ algebraic.
>
> **Diagonalizable:** if all $n$ roots of $p_A$ are real, counted with multiplicity, then $A$ is diagonalizable exactly when the two multiplicities are equal for every eigenvalue. If they differ for some eigenvalue, $A$ is **defective**.

The algebraic number is read from the polynomial, and the geometric number comes from solving a system of equations. The rank is the number of equations of that system that say something new, so $n$ minus the rank counts the free directions.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Same polynomial, different machines | Two crates with one label | Do not trust the eigenvalues alone |
| Algebraic multiplicity | Chairs at a table | Count the roots |
| Geometric multiplicity | Guests who come | Count the directions |
| At least 1, at most algebraic | One guest comes, each has a chair | Look only at tables with several chairs |
| Diagonalizable | Every chair is taken | Know whether clerks can do the work |
| Two eigenvectors become one | Scissors that close | Be careful with numbers that are nearly equal |
| Factor $k$, Jordan form | A present in every pass | Find powers without a diagonal form |

## Think about it

1. A matrix has $5$ rows, and one of its eigenvalues has the algebraic multiplicity $2$. What can its geometric multiplicity be?
2. For which numbers $b$ is $\begin{pmatrix}1&b\\0&4\end{pmatrix}$ diagonalizable? And $\begin{pmatrix}4&b\\0&4\end{pmatrix}$?
3. A matrix with two rows is diagonalizable, and its label is $(\lambda-2)^2=0$. Which machine is in the crate?

::: {.answers}
**Answers.** 1. It is $1$ or $2$. The number of rows does not matter. 2. The first one for every $b$, because $1$ and $4$ are different. The second one only for $b=0$, because otherwise there are two chairs and one guest. 3. The baker's machine and no other. Two independent guests come to table Two, so every arrow is made of parts that are doubled, and every arrow is doubled.
:::

## History notes

**Three men called Jordan.** Camille Jordan (1838 to 1922) was a French engineer who did mathematics beside his work. His treatise on algebra appeared in 1870, and in it stands the theorem on the form that has his name. There it is not about ordinary numbers, but about a finite supply of numbers in which one counts round and round as on a clock. He seems not to have known that Karl Weierstrass had found results of this kind before him. The Jordan of Gauss-Jordan elimination is another man, Wilhelm, who used the method for measuring land. The Jordan of the Jordan algebras is a third, the physicist Pascual. It is the same trouble as on the platform, one label on several crates.

*Source: MacTutor, "Marie Ennemond Camille Jordan".*
