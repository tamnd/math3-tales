---
title: A Three That Never Comes
form: 2
quote: "I am on my way. The traffic is terrible."
by: "The number 3, to the floor layer, for the ninth time"
---

Oliver had made a timetable: nail in the floor by nine, breakfast by half past. At eleven the nail was still in his hand, and Alice was eating his egg.

The floor was a dish without any cross terms. At the place $(x,y)$ its height is $x^2+y^2$. The customer wanted the nail where the height is exactly $3$, and he had left his folding rule, which has marks for whole numbers and for fractions and for nothing else. The floor layer crawled from place to place, and Oliver read the meter in the bed, with the same arrow under both feet.

| Place | Reading |
|---|---:|
| (3/2, 4/5) | 2.89 |
| (7/5, 1) | 2.96 |
| (5/4, 6/5) | 3.0025 |
| (17/10, 1/3) | 3.0011... |
| (13/8, 3/5) | 3.000625 |

"You see, it is getting better," said Oliver. Around the dish the places with fractions lie as close together as you like. "So somewhere among them must be a three. We need only patience."

![Figure 1. All places whose numbers are fifths, and the line where the height is 3. Many places are near the line, and none of them is on it. The ring shows one of them ten times as large.](figs/01-en.svg)

## One arrow under both feet

First a name for what Oliver reads all morning. Put one arrow $\mathbf v$ under both feet of a symmetric meter $B$. The reading $Q(\mathbf v)=B(\mathbf v,\mathbf v)$ is called a **quadratic form**. In numbers it is a sum in which each term is a number times two letters, and both may be the same letter: $x^2+y^2$, or the floor $x^2+4xy+y^2$ of the last tale. If the arrow is stretched by $a$, both feet are, and so

$$Q(a\mathbf v)=a^2\,Q(\mathbf v).$$

Does one lose anything if both feet always do the same? One would think so, for $B$ takes all pairs and $Q$ only twins. But three readings are enough to find any pair. We have $Q(\mathbf u+\mathbf v)=Q(\mathbf u)+2B(\mathbf u,\mathbf v)+Q(\mathbf v)$, and therefore

$$B(\mathbf u,\mathbf v)=\tfrac12\bigl(Q(\mathbf u+\mathbf v)-Q(\mathbf u)-Q(\mathbf v)\bigr).$$

![Figure 2. Three readings of the floor x² + 4xy + y². From 1, 1 and 6 comes the reading for the pair.](figs/02-en.svg)

On the floor of the last tale the two rods read $1$ and $1$, and their sum reads $6$. So the rods read $\frac12(6-1-1)=2$ with each other, and this is the number beside the diagonal. The cross term was $4xy$. Its $4$ is shared by two places of the plate, and each gets half. For $x^2+6xy+5y^2$ the plate is $\begin{pmatrix}1&3\\3&5\end{pmatrix}$. On the clock with two hours nobody can halve, and there $xy$ has no symmetric plate at all.

## The professor counts what is left

At noon Professor Abel came by, looked at the list of near misses and asked for the box with the left-over tiles.

He laid a square of $4\cdot4$ tiles and sorted it into rows of three. One tile was left. He did it with $5\cdot5$ tiles, and again one was left. With $3\cdot3$ tiles nothing is left, and with $6\cdot6$ neither. It has to be so: a number is $3k$, $3k+1$ or $3k+2$, and the squares of the last two are $9k^2+6k+1$ and $9k^2+12k+4$. After division by $3$ a square leaves $0$ or $1$. It never leaves $2$.

![Figure 3. Squares of tiles in rows of three. Nothing is left, or one tile.](figs/03-en.svg)

Now suppose that somewhere there is a place with fractions and the height $3$. Write both fractions with one denominator, $x=\frac ac$ and $y=\frac bc$, and cancel until $a$, $b$ and $c$ have no common factor. Then

$$a^2+b^2=3c^2.$$

On the right stands a number that leaves $0$. On the left each square leaves $0$ or $1$, so together they leave $0$, $1$ or $2$. The sum leaves $0$ only if both do, and then $3$ divides $a$ and $b$. But then $9$ divides $a^2+b^2$, so $9$ divides $3c^2$, so $3$ divides $c^2$, and with it $c$. All three have the factor $3$! But we had cancelled every common factor. So there is no such place. And whoever forgot to cancel could divide all three by $3$, and then again, without end. No whole number stands that, except $0$.

Oliver looked at his list. He could have gone on with it for years, a little nearer with each line, and never arrived.

::: {.verse}
**The Three That Never Comes**

| A hundred fractions, neat and small,
| Came close to three, and that was all.
| A hundred more may come as near,
| But three itself will not appear.
|
| A square of tiles, in rows of three,
| Leaves one behind, or comes out free.
| Two squares leave nothing only when
| Each side divides by three. And then
|
| Divide them all, and start once more:
| They all divide, just as before.
| But cut whole numbers as you may,
| The threes are used up one fine day.
:::

And if the customer had brought a better rule? With real numbers the nail is in the floor in a minute, at $(1,\sqrt2)$. Plate and floor are the same as before, and only the stock of numbers is larger.

## The same plate on two clocks

A form lives over a field, so Alice tried the plate $\begin{pmatrix}1&0\\0&1\end{pmatrix}$ on the clocks. On the clock with five hours there are only $25$ places, and one can write all heights down. On the clock with seven hours there are $49$.

![Figure 4. All heights x² + y² on the clock with five hours and on the clock with seven hours. The places with height 0 have a ring.](figs/04-en.svg)

On the first clock the nail is found at once: $(2,2)$ has the height $4+4=8$, and that is $3$. But look at $(1,2)$. There the height is $1+4=5$, and that is $0$. An arrow that is not zero reads $0$ with itself, although only squares are added! It happens at eight places. On the clock with seven hours there is a three too, at $(3,1)$, but a $0$ stands only in the corner $(0,0)$. For a second $0$ one square must be the opposite of another. With five hours the opposite of $1$ is $4$, which is $2^2$. With seven hours it is $6$, and the squares there are only $0$, $1$, $2$ and $4$.

| Numbers | Is there a height 3? | Height 0 away from (0, 0)? |
|---|---|---|
| Fractions | never | never |
| Real numbers | (1, √2) | never |
| Clock with 5 hours | (2, 2) | (1, 2) |
| Clock with 7 hours | (3, 1) | never |

In fact each number occurs on a clock with a prime number of hours. Take seven again, with its four squares. If the height is to be $3$, then $x^2$ must be $3-y^2$, and this also takes four values, $3$, $2$, $1$ and $6$. Four and four are eight, but the clock has only seven numbers. So the two lists share one, and there is the place. For another height you count in the same way, and for another odd prime $p$ too. There $x$ and $-x$ have the same square, so there are $\frac{p+1}2$ squares, and two lists of this length are together longer than $p$. With two hours the heights $0$ and $1$ are at $(0,0)$ and $(1,0)$.

## Are these two the same meter?

In the store lay a second meter with the reading $x^2+3y^2$. Is it a meter of its own, or only the first one in other rods? If a change of rods turns one quadratic form into the other, they are called **equivalent**. In plates this is the $P^{\mathsf T}AP$ from the first tale.

With real numbers the answer is yes. Shorten the second rod to $\bigl(0,\frac1{\sqrt3}\bigr)$. It then reads $1$, and the plate is $\begin{pmatrix}1&0\\0&1\end{pmatrix}$.

With fractions one may not do this, but perhaps there are cleverer rods? Here the nail helps. Equivalent forms have the same list of readings, because they are one meter and only its arrows are written with other numbers. The meter $x^2+3y^2$ reads $3$ at $(0,1)$. The meter $x^2+y^2$ never does. So no rods with fractions will turn one into the other, and nobody has to try them.

Do not judge too quickly, though. The form $2x^2+2y^2$ reads $2$ on both rods and looks as different. But

$$2x^2+2y^2=(x+y)^2+(x-y)^2.$$

The rods $\bigl(\frac12,\frac12\bigr)$ and $\bigl(\frac12,-\frac12\bigr)$ both read $1$ here, and $0$ with each other. This is the first meter again, even with fractions.

![Figure 5. The places where x² + y² and where x² + 3y² is 3. The second line goes through a place with whole numbers, the first through none with fractions.](figs/05-en.svg)

So how many kinds there are depends on the field. A change of rods multiplies the determinant by a square, $(\det P)^2$. Take the meters $x^2+dy^2$ for the primes $d=2,3,5,7,\dots$ over the fractions. Their determinants are $d$, and no quotient of two different primes is the square of a fraction. So there are infinitely many kinds.

On a clock with an odd prime number of hours there are only two kinds of plates with two rows that are not degenerate: the determinant is a square there, or it is not. We do not prove this here. And with real numbers signs decide, which is a tale of its own.

This has a use where one would not look for it. There are ways to sign a message by computer with quadratic forms over a small field. The owner of the key has forms that are easy for him, and he shows the world the same forms in other rods. Whoever does not know the rods sees only cross terms.

## The road so far

![Figure 6. From a nail at the height 3 to forms that belong to a field.](figs/06-en.svg)

The customer bought a new folding rule. It has one more mark, at $\sqrt2$, and he is proud of it. Oliver had breakfast at two.

Next morning the floor $x^2+4xy+y^2$ from the other hall was covered with chalk. The night layer had been there, whom nobody ever meets. "Cleared it once more," said his note. "My numbers are $\frac32$ and $-\frac12$." The floor layer had $1$ and $-3$ in her book, and she had checked them. Can both be right, and if so, what do they agree on?

## The mathematical secret

> **Quadratic form:** if $B$ is a symmetric bilinear form on $V$ over a field with $1+1\neq0$, then $Q(\mathbf v)=B(\mathbf v,\mathbf v)$ is its quadratic form. We have $Q(a\mathbf v)=a^2Q(\mathbf v)$.
>
> **The way back:** $B(\mathbf u,\mathbf v)=\tfrac12\bigl(Q(\mathbf u+\mathbf v)-Q(\mathbf u)-Q(\mathbf v)\bigr)$. So each quadratic form belongs to exactly one symmetric matrix in a given basis, and the matrix has half of each cross coefficient in each of two places.
>
> **Equivalent forms:** two quadratic forms with the symmetric matrices $A$ and $A'$ are equivalent over $F$ if $A'=P^{\mathsf T}AP$ for an invertible $P$ with entries in $F$. Equivalent forms take the same values.
>
> **Values:** $x^2+y^2=3$ has no solution with $x,y\in\mathbb Q$. Over each field with a prime number of elements $x^2+y^2$ takes every value.

"The same values" is a good test for telling two forms apart. If the lists agree, that alone does not yet prove that the forms are equivalent. And the proof for the $3$ answers a question that no list of near misses can answer, however long it is.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $Q(\mathbf v)=B(\mathbf v,\mathbf v)$ | One arrow under both feet | Heights, lengths, energies |
| The way back to $B$ | Three readings: one, the other, the sum | Get each pair from the twins |
| Half of the cross coefficient | $4xy$ is shared by two places | Write the plate without a mistake |
| Remainders | Tiles in rows of three | Prove that something never comes |
| Equivalent | One meter, other rods | Know what is new and what is only written otherwise |

## Think about it

1. Which plate belongs to $3x^2-8xy+y^2$? Check your answer by finding the reading of $(1,0)$ with $(1,1)$ in two ways.
2. The height $2$ is easy, at $(1,1)$. Find a place with fractions that are not whole numbers.
3. Divide squares of whole numbers by $4$. Which numbers can therefore never be the sum of two squares of whole numbers?

::: {.answers}
**Answers.** 1. The plate is $\begin{pmatrix}3&-4\\-4&1\end{pmatrix}$. It gives $3-4=-1$ for the pair. With three readings: $Q(2,1)=12-16+1=-3$, $Q(1,0)=3$, $Q(1,1)=-4$, so $\frac12(-3-3+4)=-1$. 2. For example $\bigl(\frac75,\frac15\bigr)$, for $\frac{49}{25}+\frac1{25}=2$. 3. A square leaves $0$ or $1$, so two squares leave $0$, $1$ or $2$. The numbers $3,7,11,15,\dots$ that leave $3$ never come.
:::

## History notes

**One prize for two.** In 1881 the Academy in Paris set a problem: in how many ways is a whole number a sum of five squares? Hermann Minkowski, a student from Königsberg, sent in a whole theory of quadratic forms. The Academy did not know that Henry Smith had published the outline of a proof in 1867, and Smith now wrote it down in full. On 2 April 1883 the Academy gave the prize to both. Smith did not live to see it, for he had died on 9 February. Minkowski was eighteen. He went on with forms in his doctoral thesis. His question was ours with the two meters in the store: how many kinds are there?

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Minkowski" and "Henry John Stephen Smith", MacTutor.*

**A question for all primes.** In October 1920 Helmut Hasse, a student in Marburg, discovered a principle for quadratic forms with fractions. Does such a form read $0$ for an arrow that is not zero? It does if and only if it does so with real numbers and also in a kind of number system for each prime $p$, which his teacher Hensel had invented. In the same way one can decide whether two forms are equivalent. The professor's rows of three are a small piece of this: looking at the prime $3$ is already enough to rule out the nail.

*Source: J. J. O'Connor and E. F. Robertson, "Helmut Hasse", MacTutor.*
