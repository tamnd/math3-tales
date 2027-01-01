---
title: The Same Machine with Turning Dials
form: 2
quote: "I returned the mirror, because there was always somebody in front of everything. They sent it back to me with a comb."
by: "From a letter to a shop"
---

A machine that is sent back to the coupling room gets a label with two lines, one for the fault and one for the repair. On the first line the customer had written: *Keeps no line.* The second was still empty.

The fault was real. The plate is the quarter turn $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, and it turns every arrow by $90$ degrees. No arrow except $\mathbf 0$ can stay on its line in this way. An eigenvalue would have to be a root of $t^2+1$, and there is no real number whose square is $-1$.

![Figure 1. Three arrows and where the quarter turn sends them. The dashed arrow of the same colour is the answer. None of the three stays on its line.](figs/01-en.svg)

The customer had forbidden to change the plate. The clerk read this twice, nodded, and put the machine on the right tray without opening it. In his opinion the machine was in order, and the pushes were too poor.

## Two rows for one push

On paper there is a quick way out. We write a list with complex numbers in it, say $(1,-i)$, and apply the plate in the usual way. The first entry is $0\cdot1+(-1)\cdot(-i)=i$, the second is $1\cdot1+0\cdot(-i)=1$. And $(i,1)$ is $i$ times $(1,-i)$, because $i\cdot(-i)=1$. So here is a line that the machine keeps, with the eigenvalue $i$.

But a push on a real machine is a knock. "Nobody has ever knocked $i$ times," said Professor Abel. If the pushes are polynomials with real coefficients, or anything else of which one can only take real multiples, it is not clear what $i$ times such a thing should be. One wants something that works for every real space $V$, and nobody should have to choose rods for it.

The clerk had just the thing: a pair. The complex numbers can be added and multiplied by real numbers, so they too form a space over the real numbers. It has size $2$, and its single things are $1$ and $i$. He put them on the left tray and the space of pushes on the right one. What does a ticket look like? One pair $(a+bi)\otimes\mathbf v$ can be split into $1\otimes a\mathbf v$ and $i\otimes b\mathbf v$, because $a$ and $b$ are real and may cross. A sum of pairs is split in the same way, pair by pair. So each ticket has a row for $1$ and a row for $i$, and in each row stands an ordinary real push:

$$1\otimes\mathbf x+i\otimes\mathbf y\qquad\text{in short}\qquad\mathbf x+i\,\mathbf y$$

Here $\mathbf x$ and $\mathbf y$ are two whole pushes, and not two numbers. So a complex push is a pair of real pushes, and nobody has to knock $i$ times. The list $(1,-i)$ has the rows $(1,0)$ and $(0,-1)$.

Now everything is done half by half, as in tale 11.4. The machine works on the right half, which means that it works on each row. Multiplication by $i$ works on the left half. It turns $1$ into $i$ and $i$ into $-1$, so $\mathbf x+i\,\mathbf y$ becomes $-\mathbf y+i\,\mathbf x$. The rows change places, and one of them changes its sign. Since each keeps to its own half, it does not matter which of the two goes first. In other words, the machine is linear for complex numbers as well.

| | Row of $1$ | Row of $i$ |
|---|:---:|:---:|
| The push | $(1,0)$ | $(0,-1)$ |
| After the machine | $(0,1)$ | $(1,0)$ |
| After multiplication by $i$ | $(0,1)$ | $(1,0)$ |

The last two lines are equal. The machine, which knows nothing of complex numbers, does to this push exactly what multiplication by $i$ does.

![Figure 2. The machine works on each row. Multiplication by i exchanges the two rows and changes the sign of one. For this push both give the same table.](figs/02-en.svg)

The plate is still the old one. The new space has the rods $1\otimes\mathbf e_1$ and $1\otimes\mathbf e_2$, and the machine sends $1\otimes\mathbf e_1$ to $1\otimes T\mathbf e_1$, with the same numbers as before. The size has not changed either. One needs two complex numbers for a complex push, where one needed two real numbers for a real one. Only somebody who still counts in real numbers finds $2\cdot2=4$.

And the dials? A dial of the old kind shows a real number, so its pointer can only grow or shrink along one line. A complex number has a length and a direction, and its pointer can point anywhere. Put $(1,-i)$ on two such dials. At each beat both numbers are multiplied by $i$, and multiplication by $i$ is a quarter turn of the pointer.

![Figure 3. The two dials for the push (1, -i). At each beat both pointers turn by a quarter and keep their lengths.](figs/03-en.svg)

Under *Repair* the clerk wrote: *Pushes paired with complex numbers. Plate untouched.*

## What may cross the counter

Oliver wanted to see what the complex numbers would do with each other, and put $i$ on both trays. The first ticket was $i\otimes1$, the second $1\otimes i$. In earlier tales a number could cross the counter. Are these two tickets the same, then?

No. The pairs were made over the real numbers, and there only real numbers may cross. The $5$ in $5i\otimes1=i\otimes5$ can change sides, but the $i$ is not a number for this counter. It is one of the two single things on its tray. So the table has four squares, $1\otimes1$, $1\otimes i$, $i\otimes1$ and $i\otimes i$, and the two tickets have their $1$ in different squares. Had the clerk worked over the complex numbers, $i$ would have been free to cross, and the table would have had one single square.

That is why one writes the field below the sign when there could be a doubt: $\mathbb C\otimes_{\mathbb R}\mathbb C$ has size $4$ over the real numbers, and $\mathbb C\otimes_{\mathbb C}\mathbb C$ is only $\mathbb C$, of size $2$ over the real numbers.

::: {.verse}
**The Label**

| "It turns each line," the letter read,
|     "And does not keep a single one."
| "It now keeps two," the label said,
|     "And nothing on the plate was done."
|
| What did he do? The push was thin.
|     He wrote below it one more row.
| The plate is still as it has been,
|     And keeps two lines it did not know.
:::

## What the real machine has from it

Does this tell us anything about the real machine? Let us take a machine that does not turn so evenly, and look.

$$T=\begin{pmatrix}3&-4\\2&-1\end{pmatrix}$$

Its eigenvalues are the roots of $t^2-2t+5$, and these are $1+2i$ and $1-2i$. The push $(2,1-i)$ goes to $(2+4i,\,3+i)$, which is $1+2i$ times the push. Now we read the same fact row by row. The push is $\mathbf x+i\,\mathbf y$ with two real pushes, $\mathbf x=(2,1)$ and $\mathbf y=(0,-1)$. On the one side the machine gives $T\mathbf x+i\,T\mathbf y$. On the other side we multiply out:

$$(1+2i)(\mathbf x+i\,\mathbf y)=(\mathbf x-2\mathbf y)+i\,(2\mathbf x+\mathbf y)$$

A table has only one row for $1$ and one for $i$, so the rows must agree one by one:

$$T\mathbf x=\mathbf x-2\mathbf y=(2,3)\qquad T\mathbf y=2\mathbf x+\mathbf y=(4,1)$$

These are two sentences about real pushes. They say that $T$ sends the plane of $\mathbf x$ and $\mathbf y$ into itself, and they say how. If one measures with the rods $\mathbf x$ and $\mathbf y$ and draws them at right angles and equally long, the machine stretches everything by $\sqrt5$ and turns it by about $63.4$ degrees. These are the length of $1+2i$ and its angle. Only the direction is reversed. The number $1+2i$ has its angle against the clock, and the turn goes with the clock. The reason is the minus sign in $T\mathbf x=\mathbf x-2\mathbf y$: the rod $\mathbf x$ is turned away from $\mathbf y$. With $-\mathbf y$ as the second rod the turn would go against the clock too.

![Figure 4. Left, the real pushes as they are. Right, the same pushes measured with the rods x and y: a turn by 63.4 degrees with the clock, and a stretch by the root of 5.](figs/04-en.svg)

Here the plane was all there was. In a large machine it is only a small part, which the machine sends into itself. In Number Eight the dials $5$ and $6$ hold our quarter turn. They are the plane that belongs to its eigenvalue $i$.

This works for each real machine and each eigenvalue $a+bi$ with $b\ne0$. Why do $\mathbf x$ and $\mathbf y$ always span a plane? If both lay on one line, the whole complex push would be $z\,\mathbf w$, a complex number $z\ne0$ times one real push $\mathbf w$. The machine would multiply $z\,\mathbf w$ by $a+bi$. Divide by $z$ on both sides, and it multiplies $\mathbf w$ by $a+bi$. But a real machine sends $\mathbf w$ to a real push, and a real push is no multiple of $\mathbf w\ne\mathbf 0$ by a number that is not real. So a real eigenvalue belongs to a line that the machine keeps, and one that is not real to a plane in which it turns and stretches.

## The mirror, and other fields

Why was there a second eigenvalue, $1-2i$? Let us exchange $i$ and $-i$ in every ticket, that is, change the sign of the second row. The machine does not notice, because it works on each row by itself. So if $\mathbf x+i\,\mathbf y$ is multiplied by $1+2i$, then its mirror image $\mathbf x-i\,\mathbf y$ is multiplied by $1-2i$. The eigenvalues of a real machine that are not real always come in such pairs.

![Figure 5. The mirror exchanges i and -i. An eigenvalue that is not real comes with its mirror image.](figs/05-en.svg)

Pairing the pushes with larger numbers works for other fields as well. The left tray takes any field that contains the numbers of the pushes. One chooses it so that the missing root is in it.

| Numbers of the pushes | Plate | Missing | On the left tray | New eigenvector |
|---|:---:|---|---|:---:|
| Real numbers | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | a root of $t^2+1$ | complex numbers | $(1,-i)$ |
| Rational numbers | $\begin{pmatrix}0&2\\1&0\end{pmatrix}$ | a root of $t^2-2$ | all $p+q\sqrt2$ | $(\sqrt2,1)$ |
| $0$ and $1$, with $1+1=0$ | $\begin{pmatrix}0&1\\1&1\end{pmatrix}$ | a root $w$ of $t^2+t+1$ | $0$, $1$, $w$, $w+1$ | $(1,w)$ |

We check the last column. In the second line $(\sqrt2,1)$ goes to $(2,\sqrt2)$, which is $\sqrt2$ times as much. In the third line there are only the numbers $0$ and $1$, and $-1$ is the same as $1$. Neither $0$ nor $1$ is a root, so a new number $w$ is added, with the rule $w^2=w+1$. The plate sends $(1,w)$ to $(w,1+w)$. This is $(w,w^2)$, or $w$ times $(1,w)$. In all three lines the plate stays as it is, and the size is still $2$.

## The road so far

![Figure 6. The road of this tale.](figs/06-en.svg)

In the evening a note came down from the office upstairs. Two plates of size $2$ were to be multiplied, it said, and eight pence were enclosed, one for each of the eight products. The clerk took out his pencil and calculated for some time. Then he sent one penny back. Had he forgotten something?

## The mathematical secret

> Let $V$ be a real vector space and $T:V\to V$ a linear map.
>
> **Complexification:** $V_{\mathbb C}=\mathbb C\otimes_{\mathbb R}V$, with $z\,(w\otimes\mathbf v)=(zw)\otimes\mathbf v$ for complex $z$. Each element is $\mathbf x+i\,\mathbf y$ with exactly one pair $\mathbf x,\mathbf y$ from $V$.
>
> **The map** $T_{\mathbb C}=\operatorname{id}\otimes T$ sends $\mathbf x+i\,\mathbf y$ to $T\mathbf x+i\,T\mathbf y$. In a basis of $V$ it has the same matrix as $T$, and $\dim_{\mathbb C}V_{\mathbb C}=\dim_{\mathbb R}V$.
>
> **The plane of a complex eigenvalue:** if $T_{\mathbb C}(\mathbf x+i\,\mathbf y)=(a+bi)(\mathbf x+i\,\mathbf y)$, $b\ne0$ and $\mathbf x+i\,\mathbf y\ne\mathbf 0$, then $\mathbf x,\mathbf y$ are linearly independent, $T\mathbf x=a\mathbf x-b\mathbf y$ and $T\mathbf y=b\mathbf x+a\mathbf y$.
>
> **Conjugate pairs:** then $a-bi$ is an eigenvalue too, with $\mathbf x-i\,\mathbf y$.
>
> **Extension of scalars:** for fields $F\subset K$ the space $K\otimes_FV$ is a vector space over $K$ with $\dim_K(K\otimes_FV)=\dim_FV$.

How to read the signs: the small letter below $\otimes$ names the field whose numbers may cross. $\operatorname{id}$ is the machine that changes nothing. $\dim_{\mathbb C}$ counts complex numbers, $\dim_{\mathbb R}$ counts real ones. If $V$ has finite dimension and is not $\{\mathbf 0\}$, then $T_{\mathbb C}$ always has an eigenvalue, because each polynomial that is not constant has a complex root. We take this theorem on trust here, as in volume A1.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\mathbf x+i\,\mathbf y$ | One push with two rows | Nobody knocks $i$ times |
| $T_{\mathbb C}$ | The machine works on each row | Same plate, same size |
| Complex eigenvector | Two dials whose pointers turn | A line for the quarter turn |
| Plane of $\mathbf x$ and $\mathbf y$ | A turn, measured with the rods $\mathbf x$ and $\mathbf y$ | What the real machine does there |
| Conjugate pair | The mirror | The second eigenvalue is free |
| $\otimes_{\mathbb R}$ | Who may cross the counter | $i\otimes1\ne1\otimes i$ |

## Think about it

1. The plate $\begin{pmatrix}0&-4\\1&0\end{pmatrix}$ has the eigenvalue $2i$ with the push $(2i,1)$. Which two real pushes are the rows, and where does the machine send them?
2. Write $(2+i)\bigl((1-i)\otimes\mathbf e_1\bigr)$ in the form $\mathbf x+i\,\mathbf y$.
3. Why does a real machine of size $3$ always keep a real line?

::: {.answers}
**Answers.** 1. $\mathbf x=(0,1)$ and $\mathbf y=(2,0)$. With $a=0$ and $b=2$ we get $T\mathbf x=-2\mathbf y=(-4,0)$ and $T\mathbf y=2\mathbf x=(0,2)$, and the plate says the same. 2. $(2+i)(1-i)=3-i$, so it is $3\mathbf e_1+i\,(-\mathbf e_1)$. 3. Its characteristic polynomial has three complex roots, each counted as often as it occurs. Those that are not real come in pairs, and three is odd. So at least one is real, and it has a real eigenvector.
:::

## History notes

**Two real ones, and one times $i$.** In 1901 E. B. Wilson published a textbook after the lectures of J. W. Gibbs. At the end he adds to the displacement of a wave its velocity, divided by a fixed number and multiplied by $\sqrt{-1}$, and calls the result a "bivector or imaginary vector". It is, he writes, "the formal sum of two real vectors of which one has been multiplied by the imaginary unit". That is the ticket with two rows. He found it very convenient for elliptic harmonic motion, where a point goes round an ellipse.

*Source: E. B. Wilson, "Vector Analysis", founded upon the lectures of J. W. Gibbs, 1901, pages 427 to 429.*

**Pairs of numbers.** On 4 November 1833 William Rowan Hamilton read a paper to the Royal Irish Academy in which he treated complex numbers as ordered pairs of real numbers. Seen in this way, nothing about them is imaginary: $a+bi$ is the pair $(a,b)$ with a rule for multiplication. Our left tray makes use of this, for it asks only that its things can be added and multiplied by real numbers.

*Source: "Sir William Rowan Hamilton", MacTutor, University of St Andrews.*
