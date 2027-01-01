---
title: One Dial for Them, Two for Us
form: 2
quote: "Dear day shift, somebody has been generous with our basket again. Please stop it."
by: "A note from the night shift, pinned to the handle"
---

The card had changed because the shift had changed. In the Dark Works it is always dark, and so the night shift begins when it likes, on most days after lunch. Each morning the day shift hangs a card with a 2 on the door, each noon the night shift takes it down and hangs up a 1, and both have been angry about it for years.

Behind the door lie the numbers of the form $a+bi$, for instance $3+2i$, with $i\cdot i=-1$. At school they are called complex numbers, and the night shift calls them turning numbers. It has a dial for them whose hand can grow and shrink, so that its tip may stand at any point of a plane. One such dial is enough, and so the card says 1.

The day shift does not know such dials. It counts with the usual real numbers, and for the same shelf it needs two dials. One says how far to the right and one says how far up. For $3+2i$ they stand at 3 and 2.

![Figure 1. At noon. The day shift brings a 2, the night shift brings a 1, and there is only one nail.](figs/01-en.svg)

Worst of all was the basket beside the door, in which the basis of the shelf is kept. In the evening there was one jar in it, with the label 1. In the morning the day shift put a jar $i$ beside it. At noon the night shift took it out again. Oliver knew at once who was to blame. In the dark one counts badly, so the night shift had overlooked something.

Which of the two shifts has made a mistake?

## Two notes on one basket

![Figure 2. The same number 3 + 2i, on the one dial of the night shift and on the two dials of the day shift.](figs/02-en.svg)

Alice first asked the night shift to fetch $3+2i$ with the jar 1 alone. That took a moment. One takes the amount $3+2i$ of it, for $(3+2i)\cdot1=3+2i$. In this way one gets each number on the shelf, and a second jar would be too many. The jar $i$ adds nothing, because it is $i$ times the jar 1.

Then she asked the day shift the same. It may take 3 times the jar 1, or a half, or $-2$ times. But all that stays on one line, and $3+2i$ does not lie on it. The jar $i$ is no multiple of the jar 1 here, because $i$ is not among the numbers that the day shift has. With both jars it reaches everything: $3\cdot1+2\cdot i$. And $a\cdot1+b\cdot i$ is 0 only if $a$ and $b$ are both 0, so the two are independent.

![Figure 3. What can be reached with the jar 1 alone. The night shift reaches the whole plane, the day shift only one line.](figs/03-en.svg)

| Shift | Numbers allowed as amounts | Basis | Dimension |
|---|---|---|---|
| night | all $a+bi$ | 1 | 1 |
| day | the real numbers | 1 and $i$ | 2 |

Nobody had made a mistake. The things on the shelf are the same, and they are added in the same way. Only fewer numbers are allowed as amounts, and with fewer amounts one needs more jars. So a space has its dimension over a field, and one writes the field below:

$$\dim_{\mathbb C}\mathbb C=1,\qquad\dim_{\mathbb R}\mathbb C=2$$

Going over from the large field to the smaller one is called **restriction of scalars**. Scalars are the numbers that serve as amounts. None of the eight rules can break by it, because what holds for all $a+bi$ holds for the real numbers among them.

::: {.verse}
**Two Notes on One Basket**

| "One jar too many," wrote the night,
|     "For i is i times one."
| "One jar too few," the day would write,
|     "The work is half undone."
|
| The jars were good, the sums were right,
|     And neither told a lie.
| The day shift lacks what helps the night:
|     The numbers with an i.
:::

If $n$ jars are enough for the night shift, then the day shift puts beside each jar $e$ the jar $ie$. So the pairs of complex numbers, $\mathbb C^2$, have the day basis

$$(1,0),\quad(i,0),\quad(0,1),\quad(0,i),$$

and $(1+i,2)$ has the day amounts 1, 1, 2, 0. The dimension $n$ by night is $2n$ by day. Computers belong to the day shift. They store each complex number as two usual ones, and for a signal of 1000 complex numbers they keep 2000 places free.

## A machine that only one shift knows

The night shift has a machine that multiplies by $1+i$. Its plate has one single entry, $1+i$. The day shift looks at what becomes of its two jars: 1 becomes $1+i$, and $i$ becomes $i\cdot(1+i)=-1+i$. These are the two columns of the day plate:

$$\begin{pmatrix}1&-1\\1&1\end{pmatrix}$$

It turns everything by 45 degrees and stretches it by $\sqrt2$, for $1+i$ lies on the diagonal of a square with side 1. For the factor $a+bi$ one finds in the same way the plate with the rows $a,\ -b$ and $b,\ a$.

![Figure 4. Times 1 + i. The dashed square with the corners 0, 1, 1 + i and i is turned by 45 degrees and made larger.](figs/04-en.svg)

On such a plate the lower row repeats the upper one, in another order and with one sign changed. But the day shift may write on a plate whatever it likes. Therefore it has machines that the night shift does not accept. The best known is the mirror. It turns $a+bi$ into $a-bi$, and its day plate has the rows $1,\ 0$ and $0,\ {-1}$. It keeps sums, and it keeps multiples with real numbers.

The night shift makes the test with its own number $i$. The mirror turns 1 into 1. So if it were linear for the night, it would have to turn $i\cdot1$ into $i$ times 1, that is, into $i$. But it turns $i$ into $-i$. So the mirror is linear over $\mathbb R$ and not over $\mathbb C$. What is linear for the night is linear for the day as well, but the other way round this does not hold.

![Figure 5. Two ways from z = 3 + 2i. First times i and then the mirror leads to the lower left, first the mirror and then times i leads to the upper right.](figs/05-en.svg)

## Jars out of jars

The same happens with the lengths from tale 1.4. Here too one can think of shifts, each with more numbers than the one before. The numbers $a+b\sqrt2$ with fractions $a$, $b$ are a field, $\mathbb Q(\sqrt2)$. Over the fractions it has the basis $1,\sqrt2$ and the dimension 2. Now take the numbers $u+v\sqrt3$, where $u$ and $v$ may come from $\mathbb Q(\sqrt2)$. Over that field the basis is $1,\sqrt3$. For $\sqrt3$ is not already in it: $(a+b\sqrt2)^2=a^2+2b^2+2ab\sqrt2$ is 3 only if $ab=0$, for otherwise $\sqrt2$ would be a fraction. Then $3=a^2$ or $3=2b^2$, which no fraction can do. The numbers $u+v\sqrt3$ are a field again. One can divide by them, because $(u+v\sqrt3)(u-v\sqrt3)=u^2-3v^2$ lies in $\mathbb Q(\sqrt2)$ and is 0 only for $u=v=0$.

And over the fractions? There each amount $u$ must itself be mixed, from 1 and $\sqrt2$. So one needs the products:

| times | $1$ | $\sqrt2$ |
|---|---|---|
| $1$ | $1$ | $\sqrt2$ |
| $\sqrt3$ | $\sqrt3$ | $\sqrt6$ |

Four jars. They reach everything, for $u+v\sqrt3$ falls apart into them. And they are independent: if a mixture of them is 0, one sorts it by 1 and $\sqrt3$. The bracket before each of the two is a number from $\mathbb Q(\sqrt2)$ and must be 0. Then in each bracket both amounts are 0.

![Figure 6. A tower of three fields. Each step has the dimension 2, and the whole tower has the dimension 2 · 2.](figs/06-en.svg)

Nothing in this was special to $\sqrt2$. Let a small field lie in a larger one, which has dimension $k$ over it, and take a space with $n$ jars over the larger field. Each vector is mixed from the $n$ jars, and each amount in it is itself mixed from $k$ numbers. So the $k\cdot n$ products reach everything. They are independent for the same reason as above: one sorts by the $n$ jars first and then looks into each bracket. So the space has dimension $k\cdot n$ over the small field. This is the **tower law**. With 2 and 2 one cannot see whether one has to multiply or to add. With $\mathbb C^3$ one sees it: 3 by night, and by day 6 and not 5.

## An order for six

Towards evening somebody ordered a field with six numbers. Forsolk did not even look it up.

In a field with finitely many numbers, $1$, $1+1$, $1+1+1$ and so on cannot all be different. So its characteristic is not 0, and by tale 1.1 it is a prime $p$: if one adds 1 again and again, 0 comes after $p$ steps. So the clock with $p$ hours is inside the field. Restrict the scalars to this clock. Then the field is a space over it, with some finite dimension $n$, and as in tale 1.5 it has $p^n$ members. But 6 is no power of a prime, and neither is 10.

The number 4 is one, $2^2$. So a field with four members would be a space of dimension 2 over the clock with two hours, with the basis $1,w$ and the members $0,1,w,w+1$. Only one thing is missing, namely what $w\cdot w$ is. There are four members to choose from. In a field, two numbers that are not 0 never have the product 0, so $w\cdot w=0$ is out. With $w\cdot w=w$ one would get $w\cdot(w+1)=w+w=0$, and with $w\cdot w=1$ one would get $(w+1)\cdot(w+1)=1+w+w+1=0$, for on this clock $1+1=0$. Only $w\cdot w=w+1$ is left, and that works:

| times | $1$ | $w$ | $w+1$ |
|---|---|---|---|
| $1$ | $1$ | $w$ | $w+1$ |
| $w$ | $w$ | $w+1$ | $1$ |
| $w+1$ | $w+1$ | $1$ | $w$ |

In each row there is a 1, so one can divide by everything except 0. The other rules of a field hold as well, which one can check case by case. This is the field with four members from tale 1.1. That there is one for each power of a prime we take on trust. The proof needs more about recipes, and it is in A4.

![Figure 7. The field with four members. Times w leads round in a circle, from 1 to w, to w + 1 and back to 1.](figs/07-en.svg)

## The road so far

![Figure 8. The road of this tale. The things stay, and the numbers for the amounts change.](figs/08-en.svg)

::: {.verse}
**An Order for Six**

| "A field with six, please, if you can."
|     The storeman shook his head.
| "Take four, take five," the answer ran,
|     "Or seven, sir, instead.
|
| It's twos with twos, it's threes with threes,
|     Each prime with its own kind.
| But six wants both. Go where you please,
|     Such fields you will not find."
:::

Since that evening there has been a new card on the nail, written by Alice: *1 over the complex numbers, 2 over the real numbers.* Both shifts read it, and both nodded. Forsolk belongs to neither shift, or to both, for his stool stands on the threshold. He pushed the crank of the old lock across the counter, and with it three coins and a sheet of squared paper. Who would like to try it all without him?

## The mathematical secret

> Let $K$ be a field, $F$ a smaller field inside it, and $V$ a vector space over $K$.
>
> **Restriction of scalars:** the same set $V$ with the same addition, where only numbers from $F$ are allowed as amounts. It is a vector space over $F$. Each $K$-linear map is $F$-linear, but not always the other way round.
>
> **Degree:** $[K:F]=\dim_FK$.
>
> **Tower law:** if $a_1,\dots,a_k$ is a basis of $K$ over $F$ and $v_1,\dots,v_n$ is a basis of $V$ over $K$, then the products $a_iv_j$ are a basis of $V$ over $F$. So $\dim_FV=[K:F]\cdot\dim_KV$.
>
> **Example:** $\dim_{\mathbb R}\mathbb C^n=2n$, with the basis $e_1,ie_1,\dots,e_n,ie_n$.
>
> **Finite fields:** a finite field has $p^n$ members, where the prime $p$ is its characteristic and $n$ is its dimension over the clock $\mathbb F_p$.

How to read the signs: $\mathbb R$ is the field of the real numbers, $\mathbb C$ the field of the complex ones, and $\mathbb Q$ the field of the fractions. The sign $[K:F]$ is read "degree of $K$ over $F$" and has nothing to do with a division. $K$-linear means that numbers from all of $K$ may be taken out of the map.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dimension over a field | One nail, two cards | To say with a dimension also which numbers are allowed |
| Restriction of scalars | The same shelf on the next shift | To calculate with real numbers in a complex space |
| $K$-linear and $F$-linear | The mirror that only the day accepts | To ask of a map for whom it is linear |
| Tower law | Jars out of jars | To find a dimension in two steps |
| $p^n$ members | An order for six | To know which finite fields cannot exist |

## Think about it

1. Which four amounts does the day shift need for $(2-i,3i)$ in $\mathbb C^2$? And which dimension has $\mathbb C^5$ by day?
2. What does the day plate for "times $2-3i$" look like? Check it with the number $1+i$.
3. Can a field with 8 members contain the field with 4 members?

::: {.answers}
**Answers.** 1. In the basis $(1,0),(i,0),(0,1),(0,i)$ the amounts are $2,-1,0,3$. By day $\mathbb C^5$ has the dimension $2\cdot5=10$. 2. The number 1 becomes $2-3i$, and $i$ becomes $3+2i$, so the plate is $\begin{pmatrix}2&3\\-3&2\end{pmatrix}$. For $1+i$, which is $(1,1)$ by day, it gives $(5,-1)$, and indeed $(2-3i)(1+i)=5-i$. 3. No. The field with 8 members would be a space over the field with 4, of some dimension $n$, and would have $4^n$ members. But $4^1=4$ and $4^2=16$.
:::

## History notes

**Couples and triplets.** On 4 November 1833 William Rowan Hamilton read a paper to the Royal Irish Academy in which he wrote complex numbers as pairs of real numbers. So he put two dials in the place of one. After that he wanted to multiply triples as well. Every morning his children asked him whether he could do it yet, and he had to answer that he could only add and subtract them. On 16 October 1843 he found a way with four numbers. These are the quaternions, and in them it matters which factor comes first.

**Three does not divide four.** Can one draw the side of a cube with twice the volume, using only ruler and compasses? In 1837 Pierre Wantzel was the first to prove that one cannot. In the language of this tale: each step with ruler and compasses leads at most to a field of dimension 2 over the one before, so after all steps the dimension is a power of 2. But $\sqrt[3]2$ belongs to a field of dimension 3, and by the tower law 3 would have to divide this power. It does not. The details are in A5.

*Source: J. J. O'Connor and E. F. Robertson, "William Rowan Hamilton" and "Pierre Laurent Wantzel", MacTutor, University of St Andrews.*
