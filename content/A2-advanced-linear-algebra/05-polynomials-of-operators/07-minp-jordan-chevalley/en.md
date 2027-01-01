---
title: A Cut in the Wrong Place
form: 2
quote: "The good scissors are for paper. They are not for doors, sleeves, or plates with a 1 and a 2."
by: "Label on a pair of scissors"
---

Somebody had lent Oliver the good scissors. By ten o'clock he had cut a card for the door, a collar for Euclid and the plate of a machine, and the last cut was a success.

$$\begin{pmatrix}2&1\\0&2\end{pmatrix}=\begin{pmatrix}2&0\\0&2\end{pmatrix}+\begin{pmatrix}0&1\\0&0\end{pmatrix}$$

This plate $B$ had failed the test of 5.6, because its recipe has the factor $x-2$ twice. It was the single 1 that spoiled it. Now the 1 lay on a piece of paper of its own. Left of it was $2I$, a doubling, and nothing is easier to use than that.

![Figure 1. Oliver with the good scissors. The plate falls into a doubling and a part with a single 1.](figs/01-en.svg)

## Ten beats for the stoker

The stoker needed the plate for ten beats and asked if the cut was good for anything. Alice called the right piece $N$. It moves the second number to the first place and puts 0 in the second. Do it twice, and nothing is left: $(a,b)$ goes to $(b,0)$ and then to $(0,0)$. So $N^2=0$.

Now $B^{10}=(2I+N)^{10}$ is a product of ten brackets. From each bracket one takes either the $2I$ or the $N$. If one takes $N$ twice, the product is 0. So there remain the product without $N$, which is $2^{10}I$, and ten products with one $N$, each of them $2^9N$:

$$B^{10}=1024\,I+10\cdot512\,N=\begin{pmatrix}1024&5120\\0&1024\end{pmatrix}$$

| Beats | On the diagonal | At the top right |
| --- | --- | --- |
| 1 | $2$ | $1$ |
| 2 | $4$ | $2\cdot2=4$ |
| 3 | $8$ | $3\cdot4=12$ |
| 10 | $1024$ | $10\cdot512=5120$ |

The stoker was content and took the paper with him. An operator like $N$, for which some power is 0, is called **nilpotent**. It dies after a few beats, whatever push one gives it.

## The same line once more

On the table lay another plate, and Oliver still had the scissors.

$$C=\begin{pmatrix}1&1\\0&2\end{pmatrix}=\begin{pmatrix}1&0\\0&2\end{pmatrix}+\begin{pmatrix}0&1\\0&0\end{pmatrix}=D+N$$

On the left the diagonal, on the right the 1. He did two beats by the rule that had worked before: $D^2$, and twice $DN$, and $N^2=0$. That gave $\begin{pmatrix}1&2\\0&4\end{pmatrix}$. The stoker had pressed the button twice and read off something else:

$$C^2=\begin{pmatrix}1&1\\0&2\end{pmatrix}\begin{pmatrix}1&1\\0&2\end{pmatrix}=\begin{pmatrix}1&3\\0&4\end{pmatrix}$$

A 3 instead of a 2. Where does it come from? If one multiplies out $(D+N)(D+N)$, one gets $DN$ once and $ND$ once. Alice sent the push $(0,1)$ through both.

| Order | After the first | After the second |
| --- | --- | --- |
| first $N$, then $D$ | $(1,0)$ | $(1,0)$ |
| first $D$, then $N$ | $(0,2)$ | $(2,0)$ |

$N$ carries the push from dial 2 to dial 1. On dial 1 the diagonal multiplies by 1, on dial 2 by 2. So it matters if the push is multiplied before the move or after it. In $B$ there was a 2 in both places, and it did not matter. "The 1 that you cut off stands between a 1 and a 2," said the draughtswoman. "Then the order counts."

![Figure 2. The push (0, 1) on two ways through D and N. The ends are different.](figs/02-en.svg)

And there was no need for the scissors at all. The plate $C$ has the characteristic polynomial $(x-1)(x-2)$, two different factors, so by 5.6 it is diagonalizable. On the line of $(1,0)$ a beat multiplies by 1, and on the line of $(1,1)$ by 2, because $(1,1)$ goes to $(2,2)$. No part of it dies. The right cut is $C=C+0$.

![Figure 3. The plate C keeps two lines, one with the number 1 and one with the number 2. Nothing in it dies.](figs/03-en.svg)

::: {.verse}
**Snip**

| Two and two: the scissors glide.
| The part that dies is put aside.
| One and two: the same straight line
| Has cut what was already fine.
:::

## Ask the rooms

So the numbers on the diagonal do not show where to cut. The rooms from 5.5 do. Each room has one number. The first part $S$ should do nothing in this room but multiply by its number. What is then left over is the part that dies.

The draughtswoman took a plate in which both kinds of 1 stand:

$$A=\begin{pmatrix}2&1&1\\0&2&0\\0&0&3\end{pmatrix}$$

First the rooms. Take a push $(a,b,c)$ and let $A-2I$ work on it. It leaves $(b+c,0,c)$, and the second time $(c,0,c)$. This is 0 exactly if $c=0$. So the room for 2 has the pushes $(a,b,0)$. One time is not enough there, because $(0,1,0)$ leaves $(1,0,0)$. What the two steps leave is a multiple of $(1,0,1)$, and $A$ sends $(1,0,1)$ to $(3,0,3)$. So this line is the room for 3, and the recipe is $(x-2)^2(x-3)$.

We want a plate $S$ that multiplies by 2 in the first room and by 3 in the second. So $S$ doubles the whole push and then adds the share in the second room once more, because $2+1=3$.

How does one get this share? By a recipe, as in 5.5. The factor $(x-2)^2$ silences the first room. In the second it multiplies by $(3-2)^2=1$. So it gives the share we need:

$$(A-2I)^2=\begin{pmatrix}0&0&1\\0&0&0\\0&0&1\end{pmatrix}\qquad S=2I+(A-2I)^2=\begin{pmatrix}2&0&1\\0&2&0\\0&0&3\end{pmatrix}$$

What is left is $N=A-S$, and it has a single 1, at the top in the middle. Of the two 1s above the diagonal one belongs to $N$ and the other to $S$. Oliver would have cut off both.

| Push | $A$ | $S$ | $N$ |
| --- | --- | --- | --- |
| $(1,0,0)$ | $(2,0,0)$ | $(2,0,0)$ | $(0,0,0)$ |
| $(0,1,0)$ | $(1,2,0)$ | $(0,2,0)$ | $(1,0,0)$ |
| $(1,0,1)$ | $(3,0,3)$ | $(3,0,3)$ | $(0,0,0)$ |

These three pushes are a basis. $S$ only multiplies each of them, so $S$ is diagonalizable, and $N^2=0$.

![Figure 4. A is S plus N. One of the two 1s belongs to S, the other to N.](figs/04-en.svg)

Does the order count, this time? Alice sent $(0,1,0)$ through both parts. First $N$, then $S$ gives $(1,0,0)$ and $(2,0,0)$. First $S$, then $N$ gives $(0,2,0)$ and again $(2,0,0)$. This is so for each push. Multiplied out, $S$ is $A^2-4A+6I$. So $S$ is a recipe in $A$, and $N=A-S$ is one too. By 5.2 two recipes in the same machine commute.

It is the same with each plate whose characteristic polynomial splits into factors $x-c$. $S$ multiplies each room by its number. For this one takes 2 times the one share, 3 times the other, and so on, and the shares are recipes. The rest $N=A-S$ acts in the room of $c$ as $A-cI$, and there some power of this is 0. So each such plate is a part that only multiplies plus a part that dies, and the two commute. There is only one cut of this sort.

::: {.verse}
**What the Rooms Say**

| Go and ask the rooms, not me.
| One says two and one says three.
| What is left when this is done
| Dies in two beats, or in one.
:::

The stoker wanted to know if he could now have a hundred beats of $A$. He could. Because the parts commute, the rule of the ten brackets holds again, and $A^{100}=S^{100}+100\,S^{99}N$. The push $(0,1,0)$ goes to $(100\cdot2^{99},2^{100},0)$. The exponential function of a plate from 9.5 of A1 becomes short in the same way. For the plate $B$ it is $e^{tB}=e^{2t}(I+tN)$, because the series for $e^{tN}$ stops after two terms.

## The road so far

![Figure 5. Where the cut goes: in each room, between its number and the rest.](figs/05-en.svg)

A plate whose recipe splits is a sum of a part that only multiplies and a part that dies. Both are recipes in the plate, and so they commute. If a plate has only 0 below the diagonal, one may cut along the diagonal as Oliver did, but only if each number above it stands between two equal numbers of the diagonal. In all other cases one asks the rooms.

Oliver gave the scissors back before lunch. Euclid wore his collar until the afternoon, and then it was in two pieces. The drawer is in order now, and everything in this chapter was done with a button, a few cards and a pencil. How much of it can one do at home, with two bowls and some beans?

![Figure 6. Euclid and his collar, in the afternoon.](figs/06-en.svg)

## The mathematical secret

> **Nilpotent.** An operator $N$ is nilpotent if $N^k=0$ for some $k\ge1$.
>
> **Theorem (Jordan and Chevalley).** Let $T$ be an operator on a space of finite dimension over $F$, and let its characteristic polynomial split over $F$ into factors $x-c$. Then there is exactly one pair $S$, $N$ with
>
> 1. $T=S+N$,
> 2. $S$ diagonalizable and $N$ nilpotent,
> 3. $SN=NS$.
>
> Both $S$ and $N$ are polynomials in $T$.

Why only one pair: let $S'$, $N'$ be a second one. Both commute with $T$, and so with $S$ and $N$, which are polynomials in $T$. Then $S-S'=N'-N$. The left side is diagonalizable and the right side is nilpotent, because the parts commute. This step we take on trust. The proof is in the handbook, section 5.7. An operator that is both has only 0 as an eigenvalue and a basis of eigenvectors, so it is 0. Without the third condition the theorem is false: $C=D+N$ and $C=C+0$ are two cuts.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| Nilpotent | $(a,b)$, $(b,0)$, $(0,0)$ | Know which products are 0 |
| $B=2I+N$ | Ten brackets, one $N$ at most | Powers without ten products |
| A false cut | A 3 instead of a 2 | Test if $SN=NS$ |
| The true cut | The number of each room | Find $S$ and $N$ |
| $S=A^2-4A+6I$ | Two beats and three numbers | Be sure that the parts commute |

## Think about it

1. Cut the plate $\begin{pmatrix}3&1\\-1&1\end{pmatrix}$, whose recipe is $(x-2)^2$, into $S$ and $N$, and find its square with the two parts.
2. Oliver cuts $\begin{pmatrix}2&1&0\\0&2&0\\0&0&5\end{pmatrix}$ along the diagonal. Is this cut right?
3. What are $S$ and $N$ if the machine itself is nilpotent? And if it is a projection?

::: {.answers}
**Answers.** 1. There is one room and its number is 2. So $S=2I$ and $N=\begin{pmatrix}1&1\\-1&-1\end{pmatrix}$ with $N^2=0$. The square is $4I+4N=\begin{pmatrix}8&4\\-4&0\end{pmatrix}$. The diagonal numbers 3 and 1 play no part. 2. Yes. The single 1 connects dials 1 and 2, and both have the number 2 there. So the order does not matter, and $SN=NS=2N$. 3. If $T$ is nilpotent, its only eigenvalue is 0, so $S=0$ and $N=T$. A projection is diagonalizable, so $S=T$ and $N=0$.
:::

## History notes

**A fine hand.** In 1870 Benjamin Peirce had finished his *Linear Associative Algebra*, and the National Academy of Sciences could not pay for the printing. People of the Coast Survey helped. They found a lady without mathematical training who could read his terrible handwriting, and she wrote the whole text on the stones for the printer, 12 pages at a time. A hundred copies were made. In it stands a new word for things of which some power is 0: nilpotent. The theorem of this tale carries the names of Camille Jordan and of Claude Chevalley, who lived two generations later.

*Source: J. J. O'Connor and E. F. Robertson, "Benjamin Peirce", MacTutor History of Mathematics Archive.*
