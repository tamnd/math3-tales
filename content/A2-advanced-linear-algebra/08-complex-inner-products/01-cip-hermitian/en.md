---
title: An Arrow without Length
form: 2
quote: "The rule has been right for forty years. Lately the arrows have been getting worse."
by: "The ruler maker, to a customer"
---

Whatever comes down to the measuring bench of the Dark Works is measured first and greeted afterwards. The bench is twelve metres long, with one lamp at each end, and in the dark between them sits the ruler maker. She has made a ruler for everything: a soft one for eels, and one for quarrels, which folds. Above her head hangs a brass tag with the rule for arrows. *Multiply each entry by itself. Add. Take the root.*

An arrow, down here, is anything that one can add and stretch. Books say vector. Most of them arrive as lists of numbers. The arrow $(3,4)$ gives $9+16=25$, and the root of $25$ is $5$. The rule had done this for forty years, and nobody had ever looked up at the tag.

Then the lift brought Oliver, Alice and a flat wooden box. The delivery note said: *one arrow, entries $1$ and $i$*. The ruler maker calculated, wrote "length $0$" on the lid and opened the drawer for arrows of length $0$. In that drawer lay the arrow $(0,0)$, which takes no room at all. The box was not large, but it took some, and the drawer would not close.

How can something lie on a bench and have no length?

## Hands on a dial

The box was as wide as a slice of bread, and it had two dials, one for each entry, and each dial had a single hand. Alice had met such numbers before. In the Works they are called turning numbers, and at school **complex numbers**. This is the little that one has to remember about them.

An ordinary number is a hand on the level line. For $1$ the hand has the length $1$ and points to the right, and for $-1$ it points to the left. So multiplying by $-1$ is a half turn. The number $i$ is a hand of length $1$ that points straight up, and multiplying by $i$ is a quarter turn, against the clock. Two quarter turns make a half turn, and that is the whole meaning of $i\cdot i=-1$.

![Figure 1. Multiplying by i turns a hand by a quarter turn. After two turns, 1 has become minus 1.](figs/01-en.svg)

Every complex number is $a+bi$ with two ordinary numbers $a$ and $b$: go $a$ to the right and $b$ up. The length of the hand is $\sqrt{a^2+b^2}$, by Pythagoras. It is called the **size** of the number, and for a number $z$ one writes $|z|$. If the hand is mirrored in the level line, $a+bi$ becomes $a-bi$. This mirror image is the **conjugate** of $z$, written $\bar z$.

| Number $z$ | Its hand | Conjugate $\bar z$ | Size $\lvert z\rvert$ |
|---|---|---|---|
| $3$ | right, length $3$ | $3$ | $3$ |
| $i$ | up, length $1$ | $-i$ | $1$ |
| $2+i$ | $2$ to the right, $1$ up | $2-i$ | $\sqrt5$ |
| $1-i$ | $1$ to the right, $1$ down | $1+i$ | $\sqrt2$ |

A number times its own mirror image is worth a second look. For $2+i$ one gets $(2-i)(2+i)=4+2i-2i-i^2=5$, and in general

$$\bar z\,z=(a-bi)(a+bi)=a^2+b^2=|z|^2.$$

The two middle products cancel, and what is left is an ordinary number that is never negative. The picture says it too. Multiplying by any number turns a hand by the angle of that number, as $i$ turns it by a quarter. (We take this rule from school; the reason is in the formulas for the sine and the cosine of a sum.) The mirror image turns it back by the same angle, and the hand is on the level line again, pointing to the right.

![Figure 2. The number 2 + i, its size and its mirror image.](figs/02-en.svg)

## Where the length went

Now the tag above the bench could be read slowly. In the box the first entry gives $1\cdot1=1$, a hand to the right. The second gives $i\cdot i=-1$, a hand to the left. The one eats up the other, and the sum is $0$.

![Figure 3. The old rule on the arrow (1, i). The second square points to the left and takes away the first.](figs/03-en.svg)

Oliver thought that this might be bad luck and tried the arrow $(1,2i)$. The rule gave $1-4=-3$. "Then it is shorter than nothing," he said, "and we need a drawer below the bottom drawer."

The arrows were not at fault. The rule was made for real numbers, and the square of a real number is never negative. With $i$ in the list this is no longer so. A length must be a real number, and it must be greater than $0$ for each arrow except the arrow $0$.

Alice covered one of the dials with her hand and looked at the other. A single dial with the entry $z$ is an arrow too, and its length can only be the length of its hand. The square of this length is $\bar z z$ and not $zz$. So one of the two factors has to be mirrored before the ruler multiplies.

$$\begin{aligned}(1,i):&\quad \bar1\cdot1+\bar i\cdot i=1+(-i)\,i=1+1=2\\(1,2i):&\quad 1+(-2i)(2i)=1+4=5\end{aligned}$$

The first arrow has the length $\sqrt2$, about $1.41$, and the second has $\sqrt5$. For $(3,4)$ nothing changes, because a hand on the level line is its own mirror image. The ruler maker took the box out of the drawer, and the drawer closed by itself.

![Figure 4. The new rule on the same arrow. One factor is mirrored first, and both products point to the right.](figs/04-en.svg)

::: {.verse}
**The Box on the Bench**

| The box had two dials, and it lay on the wood
| As wide as a slice of brown bread.
| The ruler had squared every hand where it stood:
| "There's nothing on here," so it said.
|
| One hand had turned up, and its square had turned round
| And eaten the one by its side.
| So mirror one factor, and two will be found:
| The products no longer collide.
:::

## Who stands on the left?

A ruler of this kind does more than measure one arrow. The old rule could take two arrows, multiply entry by entry and add, and the answer $0$ meant a right angle. The new one does this too, and now somebody has to decide which arrow is mirrored. At this bench it is the left one. For two arrows $u$ and $v$ with two entries each, the ruler shows

$$\langle u,v\rangle=\bar u_1v_1+\bar u_2v_2.$$

Take $u=(1+i,\ 1+2i)$ and $v=(3,\ 1-i)$, and let them change places.

| Order | First entries | Second entries | The ruler shows |
|---|---|---|---|
| $\langle u,v\rangle$ | $(1-i)\cdot3=3-3i$ | $(1-2i)(1-i)=-1-3i$ | $2-6i$ |
| $\langle v,u\rangle$ | $3\,(1+i)=3+3i$ | $(1+i)(1+2i)=-1+3i$ | $2+6i$ |

The order matters now, but the two answers are mirror images. In each product the mirror has gone to the other factor. So the factor that was mirrored is itself again, the other one is mirrored, and both have changed into their mirror images. Then the product changes into its mirror image as well, because only the terms with one $i$ change their sign:

$$\begin{aligned}(a+bi)(c+di)&=(ac-bd)+(ad+bc)\,i,\\(a-bi)(c-di)&=(ac-bd)-(ad+bc)\,i.\end{aligned}$$

A sum of mirror images is the mirror image of the sum, and so the two answers of the ruler are a pair. An arrow measured against itself can change places with itself as often as it likes. Its number is its own mirror image, which means that it is real.

![Figure 5. The two answers of the ruler. If the arrows change places, the hand is mirrored in the level line.](figs/05-en.svg)

There is a second consequence. If the right arrow is multiplied by $i$, the answer is multiplied by $i$ as well: $\langle u,iv\rangle=i(2-6i)=6+2i$. If the left arrow is multiplied by $i$, the factor is mirrored on its way out: $\langle iu,v\rangle=-i(2-6i)=-6-2i$. Many books mirror the right arrow instead of the left. Before you use a formula from another book, look which one it is.

## What makes a ruler

Now the ruler can get its proper name, after the mathematician Charles Hermite. A **Hermitian inner product** on a space of vectors with complex numbers as factors is a rule that gives a complex number $\langle u,v\rangle$ for each two vectors and has three properties:

1. It is linear on the right: $\langle u,v+w\rangle=\langle u,v\rangle+\langle u,w\rangle$ and $\langle u,cv\rangle=c\,\langle u,v\rangle$ for each complex number $c$.
2. Changing places conjugates: $\langle v,u\rangle=\overline{\langle u,v\rangle}$.
3. An arrow has a length: $\langle u,u\rangle$ is a real number greater than $0$ for each $u$ except the vector $0$.

The length, or **norm**, of $u$ is $\lVert u\rVert=\sqrt{\langle u,u\rangle}$. The first two properties together say what happens on the left: a factor $c$ comes out as $\bar c$. This is called conjugate linear.

More than one ruler has these three properties. One may give the first dial the weight $3$ and the second the weight $5$, so that it shows $3\bar u_1v_1+5\bar u_2v_2$. With the weights $1$ and $-1$ the arrow $(0,1)$ would have $-1$ as the square of its length, and with the weights $1$ and $i$ it would have $i$. So the weights must be real and positive. Continuous functions can be measured as well: one conjugates the values of the first function, multiplies them by those of the second and takes the average. On the numbers from $0$ to $1$ the ruler shows $\frac12$ between the functions $1$ and $x$, because the average of $1\cdot x$ is $\frac12$.

## A right angle that is none

Oliver had an objection. Each dial needs two real numbers, so the box $(1,i)$ could also be written as the list $(1,0,0,1)$ of four real numbers, and for real numbers the old rule was fine. That is true, and for the length it even gives the same: $1+1=2$. But look at two arrows. Turn both hands of the box by a quarter turn. The box $u=(1,i)$ becomes $iu=(i,-1)$, or $(0,1,-1,0)$ in real numbers. The old rule gives $0+0+0+0=0$, a right angle. The new ruler shows $\langle u,iu\rangle=i\cdot2=2i$, which is not $0$.

![Figure 6. The arrow (1, i) and the same arrow times i. In four real numbers they are perpendicular, and for the new ruler they are not.](figs/06-en.svg)

The new ruler is right to protest. The second arrow is only a multiple of the first, and two arrows on the same line should not stand at a right angle to each other. The real part of its answer is what the old rule says about the four real numbers, because the real part of $(a-bi)(c+di)$ is $ac+bd$. The imaginary part, the number in front of $i$, is what the old rule loses. Here it is $2$. The new ruler speaks of a right angle only if both parts are $0$.

One more thing of daily use follows from the mirror. If $u$ and $v$ are written as columns, then $\langle u,v\rangle$ is a row times a column: lay $u$ down as a row and conjugate its entries. This row is written $u^*$, and $\langle u,v\rangle=u^*v$. The same can be done to a whole plate, which is what the Works call a matrix. Turn it over at its main diagonal, so that rows become columns, and conjugate each entry. The result is the **conjugate transpose** $A^*$.

$$A=\begin{pmatrix}1&i\\2-i&3\end{pmatrix}\qquad A^*=\begin{pmatrix}1&2+i\\-i&3\end{pmatrix}$$

![Figure 7. A plate and its conjugate transpose: turn it over at the main diagonal, then mirror each hand.](figs/07-en.svg)

## The road so far

![Figure 8. From the box in the drawer to a ruler with two sides.](figs/08-en.svg)

The bench has its rule back, and the brass tag needed only a few new words. *Multiply the mirror image of each entry by the entry. Add. Take the root.* Under it the ruler maker painted one word at each end of the bench: *left* and *right*.

::: {.verse}
**Left and Right**

| If $u$ is first and $v$ is last,
| The ruler's hand points low.
| But let them change, and it swings past
| To where the lamplights glow.
|
| Put $u$ behind and $u$ before:
| It cannot point both ways.
| It turns to neither any more,
| But on the level stays.
:::

In the evening two more boxes came down with the lift, $(1,i,0)$ and $(0,1,1)$. A customer wanted a pair of arrows at a right angle, and the ruler showed $-i$ between them. The ruler maker reached under the bench and brought up a carpenter's plane. Can one plane an arrow until it stands at a right angle to another?

## The mathematical secret

> **Hermitian inner product.** Let $V$ be a vector space over the complex numbers. A Hermitian inner product gives a complex number $\langle u,v\rangle$ for each $u,v$ in $V$, such that
>
> 1. $\langle u,v+w\rangle=\langle u,v\rangle+\langle u,w\rangle$ and $\langle u,cv\rangle=c\,\langle u,v\rangle$,
> 2. $\langle v,u\rangle=\overline{\langle u,v\rangle}$,
> 3. $\langle u,u\rangle>0$ for each $u\ne0$.
>
> From 1 and 2 it follows that $\langle cu,v\rangle=\bar c\,\langle u,v\rangle$.
>
> **The usual ruler.** For lists of $n$ complex numbers, $\langle u,v\rangle=\bar u_1v_1+\dots+\bar u_nv_n=u^*v$, and $\lVert u\rVert^2=|u_1|^2+\dots+|u_n|^2$.
>
> **Conjugate transpose.** $A^*$ is the matrix whose entry in row $j$ and column $k$ is the conjugate of the entry of $A$ in row $k$ and column $j$.

The angle brackets $\langle\ ,\ \rangle$ hold the two arrows, and the left one is conjugated. A bar over a number is its mirror image in the level line. The double bars $\lVert u\rVert$ are the length of an arrow, and the single bars $|z|$ are the size of one number. Without property 3 the word length has no meaning, and the old rule fails exactly there.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Complex number | One hand on one dial | Numbers that can turn |
| Conjugate $\bar z$ | The hand in a mirror | Undo the turn: $\bar zz=\lvert z\rvert^2$ |
| Hermitian inner product | A ruler that mirrors the left arrow | Lengths and right angles with complex numbers |
| Conjugate symmetry | Change places, and the answer is mirrored | $\langle u,u\rangle$ is real |
| Norm | The box does not fit in the drawer | Only the vector $0$ has length $0$ |
| Conjugate transpose $A^*$ | Turn the plate over and mirror each hand | The ruler as a row times a column |

## Think about it

1. How long is the arrow $(2,\ 1-i)$? What does the old rule give?
2. Which of the arrows $(i,1)$, $(1,i)$ and $(1,-i)$ are at a right angle to $(1,i)$?
3. A ruler is made with the weights $1$ and $0$, so $\langle u,v\rangle=\bar u_1v_1$. Which of the three properties fails?

::: {.answers}
**Answers.** 1. $\lVert u\rVert^2=4+(1+i)(1-i)=4+2=6$, so the length is $\sqrt6$. The old rule gives $4+(1-i)^2=4-2i$, which is not even a real number. 2. For $(i,1)$ the ruler shows $1\cdot i+(-i)\cdot1=0$, a right angle. For $(1,i)$ it shows $2$. For $(1,-i)$ it shows $1+(-i)(-i)=1-1=0$, a right angle. The two arrows that passed the test, $(i,1)$ and $(1,-i)$, lie on one line, because $i\cdot(1,-i)=(i,1)$. 3. The third. The arrow $(0,1)$ gets the length $0$ although it is not the vector $0$.
:::

## History notes

**A surveyor in the dark.** The first to draw complex numbers as directions in a plane was no professor. Caspar Wessel measured Denmark for the Royal Danish Academy of Sciences, and the drawing is already in a report on surveying that he wrote in 1787. His paper about it was read to the Academy on 10 March 1797 and printed in 1799. Argand found the idea again in 1806, and Gauss in 1831. The same hands, long and turned, stand on the dials of the box.

*Source: J. J. O'Connor and E. F. Robertson, "Caspar Wessel", MacTutor History of Mathematics Archive.*

**A word for the mirror image.** In 1821 Augustin-Louis Cauchy needed a name for the two numbers $a+bi$ and $a-bi$ in his course of analysis. He called them *conjuguées*, conjugated. Gauss gave the numbers $a+bi$ themselves the name complex, because before him $bi$ and $a+bi$ had both been called imaginary. Today each of the two numbers of Cauchy is still called the conjugate of the other.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor History of Mathematics Archive.*
