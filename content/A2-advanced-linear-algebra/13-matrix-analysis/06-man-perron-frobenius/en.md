---
title: No Minus Signs in Here
form: 2
quote: "I was told that I would be handed back at the end of the visit."
by: "A minus sign, number 14 on the coat ticket"
---

Beside the door stood an umbrella stand, and it was full of minus signs. Some were short and some were long, and one had a silver handle. A card above it said: *Kindly leave them here. They may be called for on the way out.*

Dunmirra, the forewoman of the Dark Works, emptied her pockets without being asked. She shuts her eyes when she listens to a machine, and she wished to hear what the plate behind the door does when nothing in the hall can be taken away. Oliver, who likes to be first, handed in two. Alice, who likes to know why, had a question instead: does a plate without minus signs promise something? Old Professor Abel held the door open for her.

## Two starts and one direction

A plate is a matrix. It takes a push, here a pair of numbers for two dials, and answers with a new push. In this hall the answer goes in again at the next beat. The plate of the day has only positive numbers, and the two dials may not show less than $0$:

$$A=\begin{pmatrix}1&2\\4&3\end{pmatrix}$$

How one ends depends on how one begins, said Oliver, and he was ready to prove it. He put everything on the first dial and began with $(1,0)$. Alice had to put everything on the second and begin with $(0,1)$. Two starts cannot lie further apart.

| Beat | Oliver's push | Share of his first dial | Alice's push | Share of her first dial |
|---:|---|---:|---|---:|
| 0 | $(1,\,0)$ | 1 | $(0,\,1)$ | 0 |
| 1 | $(1,\,4)$ | 0.2 | $(2,\,3)$ | 0.4 |
| 2 | $(9,\,16)$ | 0.36 | $(8,\,17)$ | 0.32 |
| 3 | $(41,\,84)$ | 0.328 | $(42,\,83)$ | 0.336 |
| 4 | $(209,\,416)$ | 0.334 | $(208,\,417)$ | 0.333 |

The share is the first number divided by the sum of both, for example $9/25=0.36$. It does not say how strong a push is. It says only in which direction it points. After four beats nobody could have told the two pushes apart without a label, and both shares were near to one third.

![Figure 1. The share of the first dial, for both starts. The two lines swing round one third and come nearer at each beat.](figs/01-en.svg)

A push with the share one third is $(1,2)$. The plate makes $(5,10)$ of it, which is $5$ times the same push. So $(1,2)$ is an eigenvector, a push that keeps its direction, and its eigenvalue is $5$. Both numbers in it are positive. Such a direction, and the number that belongs to it, is what a plate without minus signs promises. It is the subject of the **theorem of Perron**: a plate with positive entries has exactly one direction with positive entries that it keeps. Every start without minus signs comes to it in the end, except the push $(0,0)$.

For this plate one can look behind the curtain, since the other eigenvector is $(1,-1)$ with the eigenvalue $-1$. Oliver's start is $\frac13(1,2)+\frac23(1,-1)$. The first part grows by $5$ at each beat, and the second only changes its sign. After four beats the push is $\frac{625}3(1,2)+\frac23(1,-1)=(209,416)$. But for a plate with a thousand dials nobody knows the eigenvectors. Why should there be a positive one at all?

![Figure 2. All pushes without minus signs fill the corner between the axes. After one beat they lie in the wide wedge between (1, 4) and (2, 3), and after two beats in the narrow one.](figs/02-en.svg)

## Two numbers that close in

Alice divided instead. Take a push with positive numbers, let the plate answer, and divide the answer by the push, each dial for itself. She followed Oliver's pushes from beat 1 on. For $(1,4)$ the answer is $(9,16)$. The first dial has become $9$ times as large, and the second $4$ times.

| Push | Answer | Least quotient | Largest quotient |
|---|---|---:|---:|
| $(1,\,4)$ | $(9,\,16)$ | 4 | 9 |
| $(9,\,16)$ | $(41,\,84)$ | 4.56 | 5.25 |
| $(41,\,84)$ | $(209,\,416)$ | 4.95 | 5.10 |
| *another start:* $(1,\,1)$ | $(3,\,7)$ | 3 | 7 |

From beat to beat the quotients close in on $5$, and the $5$ always lies between them. There is a reason. If each dial becomes at least $4$ times as large, the answer is at least $4$ times the push, dial by dial. Now send both in again. The plate only multiplies by positive numbers and adds, so the larger push gives the larger answer, and there are at least $4$ times $4$ after two beats, and $4^k$ after $k$ beats. So the long run cannot grow by less than $4$ for each beat. In the same way it cannot grow by more than $9$.

A single minus sign would spoil this, for it turns "larger" into "smaller". That is what the umbrella stand is for.

![Figure 3. The least and the largest quotient. The three upper bars belong to Oliver's pushes after beats 1, 2 and 3. The bar below belongs to another start, (1, 1). Each bar holds the 5.](figs/03-en.svg)

These are the **bounds of Collatz and Wielandt**. They say at each beat how much one can still be wrong. The last row of the table is a start of its own. For the push $(1,1)$ the quotients are the sums of the rows, here $3$ and $7$. So the number lies between the least and the largest row sum, and one sees that much without a single beat.

## The push that cannot be improved

Now the reason for the positive direction. Give each push a mark, its least quotient. (A dial at $0$ is left out, since one cannot divide by it. So $(1,0)$ with the answer $(1,4)$ has the mark $1$, and $(0,1)$ with the answer $(2,3)$ has the mark $3$.) Which push has the best mark?

![Figure 4. The quotients of both dials over the share of the first dial. The thick line is the smaller of the two, the mark of the push. Its top lies at one third, where both quotients are 5.](figs/04-en.svg)

Take $(1,1)$ with the mark $3$. The answer is $(3,7)$. Three times the push would have been $(3,3)$, so there is a surplus of $(0,4)$, all of it on the second dial. Send the surplus through the plate, and it becomes $(8,12)$. All numbers of the plate are positive, so one beat spreads the surplus over both dials. This means that the push $(3,7)$ has a surplus over $3$ on each dial. Its quotients are $5.67$ and $4.71$, and its mark is better than $3$.

This works for each size of a positive plate. As long as there is a surplus on any dial, one beat spreads it over all dials and the mark goes up. So the push with the best mark $s$ has no surplus at all. Its answer is exactly $s$ times itself, and it is an eigenvector. And its numbers are all positive, because a positive plate makes a positive answer of each push that is not the vector 0.

What about the other eigenvectors? Let $\mathbf w$ be a push with plus signs and minus signs, and let the plate multiply it by $\lambda$. In each row something cancels. Now take all minus signs away from $\mathbf w$. Nothing cancels any more, and each dial of the answer becomes larger in size than before. Before, it was $\lvert\lambda\rvert$ times as large as the dial of the push. So now all quotients are above $\lvert\lambda\rvert$, and the mark, which is one of them, is above $\lvert\lambda\rvert$ too. But no mark is above $s$. Hence $\lvert\lambda\rvert<s$. With complex numbers it is the same, since arrows that point in different directions add up to less than their lengths. So the other parts of a start fall behind, and the positive direction is left.

## When a 0 is in the plate

Oliver looked at the card again. It said nothing of a $0$. He tried three plates:

$$\begin{pmatrix}0&1\\1&0\end{pmatrix}\qquad\begin{pmatrix}1&1\\0&1\end{pmatrix}\qquad\begin{pmatrix}0&1\\1&1\end{pmatrix}$$

The first exchanges the two dials. His $(1,0)$ became $(0,1)$, then $(1,0)$, and so on until tea. It has the positive eigenvector $(1,1)$ with the eigenvalue $1$, but $(1,-1)$ belongs to $-1$, and this is just as large in size. So no part falls behind.

With a $0$ in the plate one needs a map, which books call a directed graph. Draw a dot for each dial, and an arrow from dial $j$ to dial $i$ if the entry $a_{ij}$ is positive, so if dial $j$ feeds dial $i$.

![Figure 5. The maps of the three plates. An arrow goes from a dial to each dial that it feeds.](figs/05-en.svg)

| Plate | Every dial reached from every dial? | Also all in the same number of beats? | What becomes of a push |
|---|---|---|---|
| The swap | yes | no, they take turns | it changes for ever |
| The street with one direction | no, never from 1 to 2 | no | the share of the second dial fades away |
| The loop | yes | yes, in two beats | one positive direction |

If each dial can be reached from each dial, the plate is called **irreducible**. Then there is still one positive direction and no second one, for in time the surplus visits every dial, though perhaps not all at the same time. (The notes below say how the proof gets round this.) But another eigenvalue can be just as large in size. If some number of beats is enough for all pairs at once, so if some power of the plate has positive entries only, the plate is called **primitive**. Then everything holds as for a positive plate. The loop on the second dial makes the difference, for there a part of the push may wait for one beat.

![Figure 6. The share of the first dial for both starts, under each of the three plates. Orange starts with (1, 0), blue with (0, 1). Only the last plate brings the two lines together at a share between 0 and 1.](figs/06-en.svg)

## What people count with it

Many things that people count are never negative, such as animals and visitors. The last plate is a family of moles, who live under the Valley of Engines too. The first dial counts the young ones and the second the grown ones. Each grown mole has one young one in a year and lives on, and each young one grows up. The numbers run $(1,0)$, $(0,1)$, $(1,1)$, $(1,2)$, $(2,3)$, $(3,5)$. In the long run they grow by the factor $1.618$ a year, the positive solution of $\lambda^2=\lambda+1$, and $38$ of a hundred are young, whatever the family looked like at the start.

| What the dials count | What the plate says | What the positive direction tells |
|---|---|---|
| Animals of each age | Who has young ones, who lives on | The share of each age in the long run |
| Visitors of web pages | Where the links lead | The share of the visitors on each page, by which a search can order the pages |

## The road so far

![Figure 7. From an umbrella stand to one direction for all.](figs/07-en.svg)

::: {.verse}
**Two Starts**

| Who starts with one, who starts with none,
|     Is soon no longer known.
| The plate has mixed them into one
|     Direction of its own.
|
| But if a nought is in the way,
|     Look where the arrows go:
| A swap just swaps from day to day
|     And answers to and fro.
:::

On the way out everybody took his minus signs back. One was left in the stand, and nobody would own it. Alice turned it round and found the label: it belonged to $(1,-1)$. That is where it had been all the time. The other directions that a positive plate keeps cannot do without one, unless they are complex, because there is only one positive direction.

Oliver counted back in the table. Four beats had been enough to forget who had started where, at least for the eye. Was that few or many? What does it depend on, how long one must wait?

## The mathematical secret

> **Perron.** Let all entries of the real $n\times n$ matrix $A$ be positive, and let $s=\rho(A)$ be the largest size of an eigenvalue. Then $s>0$ is an eigenvalue of multiplicity 1, with an eigenvector $\mathbf x$ that has positive entries only. Each eigenvector without negative entries is a multiple of $\mathbf x$, and each other eigenvalue has $\lvert\lambda\rvert<s$.
>
> **Irreducible and primitive.** Let the entries of $A$ be at least $0$. Draw an arrow from $j$ to $i$ if $a_{ij}>0$. $A$ is **irreducible** if arrows lead from each $j$ to each $i$, and **primitive** if some power $A^m$ with $m\ge1$ has positive entries only. For an irreducible $A$ all of Perron's theorem holds except the last claim. For a primitive $A$ all of it holds (**Perron and Frobenius**).
>
> **Collatz and Wielandt.** For an irreducible $A$ and each $\mathbf x$ with positive entries:
> $$\min_i\frac{(A\mathbf x)_i}{x_i}\le\rho(A)\le\max_i\frac{(A\mathbf x)_i}{x_i}$$

How to read the signs: $(A\mathbf x)_i$ is dial $i$ of the answer, $x_i$ is dial $i$ of the push, and $\min_i$ means the least of these quotients. For $n=1$ one counts a way from dial 1 to itself only if the single entry is positive.

Three things are still owed. That a push with the best mark exists is taken here on trust. The proof is in section 13.6 of the volume on advanced linear algebra in the Math 3.0 handbook. Why is there no second positive direction $\mathbf y$? By the bounds it would belong to $s$ too. Take away from $\mathbf x$ as much of $\mathbf y$ as one can without a minus sign. Then a push with a $0$ on some dial is left. It belongs to $s$ as well, but the plate makes a positive answer of it, and this does not fit.

And why is the multiplicity 1? Since there is only one direction for $s$, a second copy of $s$ would have to stand in a Jordan block with $s$ twice on the diagonal and a $1$ beside it. The powers of such a block have the entry $k\,s^{k-1}$, so for some push the answer after $k$ beats, divided by $s^k$, would grow without end. But each push is smaller in size, dial by dial, than some multiple $c\,\mathbf x$. After $k$ beats it is still smaller than $c\,s^k\,\mathbf x$, so it cannot grow like that.

For an irreducible plate one sends the surplus through $(I+A)^{n-1}$ in the place of $A$. The $I$ lets a part of the surplus wait on each dial, and no way needs more than $n-1$ steps, so now it stands on all dials at the same time.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Perron's theorem | Two starts, one direction | Know the long run without the start |
| Least and largest quotient | A bar that closes in on 5 | Know how wrong one can still be |
| The best mark | A surplus that spreads over all dials | See why a positive eigenvector exists |
| Irreducible | A map with a way from everywhere to everywhere | Check a plate that has zeros |
| Primitive | A loop where a push may wait | Be sure that nothing swings for ever |
| The swap | Two dials that take turns | Know a plate that never settles |

## Think about it

1. The plate has the rows $1$, $1$ and $2$, $2$. What do the row sums say about its largest eigenvalue? Find the positive direction.
2. Three dials stand in a ring. Dial 1 feeds only dial 2, dial 2 only dial 3, and dial 3 only dial 1. Is the plate irreducible? Is it primitive? What changes if dial 1 also feeds itself?
3. A positive plate has the row sums $6$, $6$ and $6$. What is its largest eigenvalue, and why does one not need the entries?

::: {.answers}
**Answers.** 1. It lies between $2$ and $4$. The answer to $(1,2)$ is $(3,6)$, so the direction is $(1,2)$ and the eigenvalue $3$. 2. It is irreducible, since one can walk round the ring. It is not primitive: after each number of beats, a push on one dial is again on one dial only. With a loop at dial 1 a push may wait there, and after some beats it has reached all three dials at once, so the plate is primitive. 3. It is $6$. For the push $(1,1,1)$ all quotients are $6$, and the eigenvalue lies between the least and the largest.
:::

## History notes

**The largest number is 1.** Oskar Perron, whose name the theorem bears, is also known for a paradox. Suppose that the largest natural number is $N$. If $N$ were larger than $1$, then $N^2$ would be larger than $N$, which cannot be. Hence $N=1$. The joke shows what can go wrong if a proof takes for granted that a largest thing exists. In his holidays he went to the mountains, and he climbed the Totenkirchl, 2200 metres high, more than twenty times, the last time when he was 74.

*Source: J. J. O'Connor and E. F. Robertson, "Oskar Perron", MacTutor History of Mathematics, University of St Andrews.*

**From vibrations to a shorter proof.** Georg Frobenius studied matrices without negative entries towards the end of his career. He introduced the concept of irreducibility for matrices, in papers that he wrote around 1910. In 1942 Helmut Wielandt was attached to an institute for aerodynamics at Göttingen and had to work on vibration problems. His task was to estimate eigenvalues, and he was surprised how difficult it was to calculate real numbers and how responsible one felt for them. Among his later contributions is a shorter proof of the theorem of Perron and Frobenius.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Frobenius" and "Helmut Wielandt", MacTutor History of Mathematics, University of St Andrews.*
