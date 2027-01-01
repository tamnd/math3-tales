---
title: Put the Machine In
form: 2
quote: "A number without an x beside it means: do nothing, and do it that many times as loud."
by: "Pencil note on the back of a card"
---

At ten past nine Oliver tried to push a machine into a recipe card, and the card tore. The machine was the size of a coffee mill, and the $x$ was the size of a fly.

The draughtswoman glued the card without a word. What she had asked for was easier. In the place of $x$ goes one use of the machine, one beat. In the place of $x^2$ go two beats. The small machine on her table has two dials, and its plate is

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

A plate is a matrix, and it tells what a beat does. If the dials show $(a,b)$, then after one beat they show $(2a+b,\ a+2b)$. The card beside the machine said $x^2-4x+3$.

## Three readings and one sum

On the table there was also a wooden box with a wire to each dial. This was the hummer. It hums as long as one of the numbers in front of it is not 0, and it is quiet only if all of them are 0. One can also lay a sheet of paper on the box, and then it listens to the numbers on the paper. The draughtswoman needs quiet for her long lines, and so she loves each recipe that ends in it.

Alice gave the push $(1,0)$, which means that the first dial starts at 1 and the second at 0. She pressed the button twice and wrote down three readings. Then she did what the card says: 3 times the push itself, $-4$ times the reading after one beat, once the reading after two beats. She laid the sum on the box.

| Push | After one beat | After two beats | The recipe |
| --- | --- | --- | --- |
| $(1,0)$ | $(2,1)$ | $(5,4)$ | $(5,4)-4\,(2,1)+3\,(1,0)=(0,0)$ |
| $(0,1)$ | $(1,2)$ | $(4,5)$ | $(4,5)-4\,(1,2)+3\,(0,1)=(0,0)$ |

![Figure 1. The recipe x² − 4x + 3 for the push (1, 0). The three readings are multiplied by 3, −4 and 1, and the sum is silent.](figs/01-en.svg)

The hummer stayed quiet both times. Now nobody has to try any other push. Each push is a mixture of these two, for example $(5,2)=5\,(1,0)+2\,(0,1)$. A beat is linear: what it makes of this mixture is 5 times what it makes of $(1,0)$ plus 2 times what it makes of $(0,1)$. So the whole recipe gives $5\cdot0+2\cdot0$, and that is 0.

## The number without an x

Oliver wanted to do it for the whole plate at once. That is a good idea, because the recipe of a plate is a plate. Two beats are $A^2=\begin{pmatrix}5&4\\4&5\end{pmatrix}$, and $-4A$ is $\begin{pmatrix}-8&-4\\-4&-8\end{pmatrix}$. The sum of the two is $\begin{pmatrix}-3&0\\0&-3\end{pmatrix}$. "And now plus 3," said Oliver, and he added 3 to each of the four entries. He got $\begin{pmatrix}0&3\\3&0\end{pmatrix}$, and the hummer hummed.

"What does the 3 on the card do with the push?" asked Alice.

It takes the push as it is, three times. The machine that leaves each push as it is has the plate $I=\begin{pmatrix}1&0\\0&1\end{pmatrix}$, the identity. So the 3 on the card is the plate $3I$, with 3 on the main diagonal and 0 beside it. A recipe in $x$ becomes a recipe in $A$ like this:

$$p(x)=x^2-4x+3\qquad p(A)=A^2-4A+3I=\begin{pmatrix}0&0\\0&0\end{pmatrix}$$

![Figure 2. The last step twice. Oliver adds 3 to each entry, and the card means 3 times the identity.](figs/02-en.svg)

::: {.verse}
**The Number at the End**

| One x, one beat. Two x's, two.
| A number by itself means none:
| Take the first push, as fresh as new,
| And take it three times, and you're done.
:::

This is a **polynomial of an operator**. An operator $T$ is a linear map from a space to itself, and $p(T)$ is again an operator on the same space.

## Two factors at work

A recipe can be cut, and this one splits into $x^2-4x+3=(x-1)(x-3)$. In the machine the two factors are

$$A-I=\begin{pmatrix}1&1\\1&1\end{pmatrix}\qquad A-3I=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$$

With numbers a product is 0 only if one of the factors is 0. Here neither factor is a plate of zeros. Yet one after the other they silence each push. Alice followed the push $(5,1)$. The machine makes $(11,7)$ of it, so $A-I$ gives $(11,7)-(5,1)=(6,6)$. The machine makes $(18,18)$ of $(6,6)$, so $A-3I$ gives $(18,18)-(18,18)=(0,0)$.

![Figure 3. The push (5, 1) goes through both factors. Each arrow is a push: A − I makes (6, 6) of (5, 1), and A − 3I makes (0, 0) of (6, 6).](figs/03-en.svg)

It had to be so. The first factor turns $(a,b)$ into $(a+b,\ a+b)$, and this lies on the line of $(1,1)$. On this line the machine is "times 3", and so $A-3I$ gives 0 there. So the second factor silences whatever the first one lets through.

## In which order?

Alice exchanged the two factors, and the hummer was quiet again. This is no luck. If one multiplies out $(A-I)(A-3I)$, only $A$ meets $A$ and $I$, and it is the same whether one says "first $A$, then $A$" or the other way round. So one may calculate with $A$ as with $x$: first multiply the recipes and then put the machine in, or first put it in and then multiply. For any two recipes $p$ and $q$ and one operator $T$,

$$p(T)\,q(T)=(pq)(T)=q(T)\,p(T)$$

With two different machines this is not allowed. Take $B=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ as well.

| First $B$, then $A$ | First $A$, then $B$ |
| --- | --- |
| $AB=\begin{pmatrix}2&3\\1&3\end{pmatrix}$ | $BA=\begin{pmatrix}3&3\\1&2\end{pmatrix}$ |

![Figure 4. The factors of one recipe in one machine may change places. Two different machines in general may not.](figs/04-en.svg)

So $(A+B)(A-B)$ is not $A^2-B^2$. The two middle parts $-AB$ and $BA$ do not cancel.

## Where a machine is a number

There are pushes on which one hardly has to calculate. The machine makes $(3,3)$ of $(1,1)$ and leaves $(1,-1)$ as it is. These are eigenvectors, which A1 called the arrows that would not turn, with the eigenvalues 3 and 1. On $(1,1)$ one beat is "times 3", two beats are "times 9", and so each recipe is the number that it gives at 3.

Take another card, $p(x)=x^2-3x+1$. We have $p(3)=9-9+1=1$ and $p(1)=1-3+1=-1$. So $p(A)$ must keep $(1,1)$ and turn $(1,-1)$ around, into $(-1,1)$. The plate says the same:

$$p(A)=A^2-3A+I=\begin{pmatrix}0&1\\1&0\end{pmatrix}$$

This is the swap of the two dials. Nobody would have looked for it in this machine.

![Figure 5. The recipe x² − 3x + 1 of the machine A is the swap. It keeps (1, 1) and turns (1, −1) around, because p(3) = 1 and p(1) = −1.](figs/05-en.svg)

## What a silent push tells

The last machine of the morning had three dials with real numbers: a quarter turn on the first two, and the third stands still. One beat makes $(-y,x,z)$ of $(x,y,z)$, and two beats make $(-x,-y,z)$. The card $x^2+1$ gives $(-x,-y,z)+(x,y,z)=(0,0,2z)$. It silences exactly the pushes with $z=0$. The card $x-1$ gives $(-y-x,\ x-y,\ 0)$, and it silences exactly the pushes $(0,0,z)$: if $x+y$ and $x-y$ are both 0, then $x$ and $y$ are 0.

The first set is the floor of the turn, the second its axis. Neither of them is ever left. They are two rooms, in the sense of Chapter 4: **invariant subspaces**.

![Figure 6. The quarter turn with a still axis. The recipe x² + 1 silences the floor, and x − 1 silences the axis. Both are rooms.](figs/06-en.svg)

Does a recipe always point at a room? Suppose that $p(T)$ silences the push $v$. One beat later the push is $Tv$, and $p(T)\,Tv=T\,p(T)v=T0=0$, because $p(T)$ and $T$ may change places. So $Tv$ is silenced too. What $p(T)$ silences, its kernel, is a room of $T$. It can be the smallest room, with nothing but 0 in it, or the whole house.

## The road so far

![Figure 7. From the beats to the rooms.](figs/07-en.svg)

One can put a machine into a recipe if the constant term becomes a multiple of the identity. In one machine all recipes can be added, multiplied and exchanged, and each of them silences a room.

::: {.verse}
**Two Hums**

| The first one hums if left alone,
| The second one hums too.
| But let the first one feed the next,
| And not a hum comes through.
|
| Whatever leaves the first of them
| Lies on one line alone,
| And on that line the second one
| Will never make a tone.
:::

It was quiet in the drawing office, and the draughtswoman used it for a line of two metres. Then she put her pencil down. The card $x^2-4x+3$ had been lying there ready, and somebody must have found it once. Does each machine have a recipe that silences it, and which is the shortest?

## The mathematical secret

> **A polynomial of an operator.** Let $T$ be an operator on a vector space $V$ over a field $F$, and $p(x)=a_0+a_1x+\cdots+a_kx^k$ a polynomial with coefficients in $F$. Then $p(T)=a_0I+a_1T+\cdots+a_kT^k$.
>
> **Rules.** $(p+q)(T)=p(T)+q(T)$ and $(pq)(T)=p(T)\,q(T)$. In particular $p(T)$ and $q(T)$ commute.
>
> **Eigenvectors.** If $Tv=\lambda v$, then $p(T)v=p(\lambda)\,v$.
>
> **Rooms.** For each polynomial $p$ the kernel of $p(T)$ is an invariant subspace of $T$.

"Commute" means that the order does not matter. The kernel is the set of all vectors that go to 0. The number $\lambda$ is the eigenvalue, and all this holds in spaces of any size, also in endless ones.

## Alice's notebook

| Idea | Picture to remember | What it is for |
| --- | --- | --- |
| $p(T)$ | Three readings, multiplied and added | Make a new machine from the beats of an old one |
| Constant term | 3 times the push as it is | Avoid Oliver's four threes |
| Zero product | Two plates that hum, and silence behind both | Do not cancel plates as numbers |
| Commuting | Only $A$ meets $A$ | Factor recipes also with a machine inside |
| $p(\lambda)$ | A line on which the machine is a number | Read off a recipe without a plate |
| Kernel of $p(T)$ | The floor and the axis | Find rooms with a button |

## Think about it

1. Compute $A^2+2I$ for the plate $A$ of this tale, and read off its eigenvalues from the eigenvalues 3 and 1 of $A$.
2. The pushes of the machine $D$ are the polynomials $a+bt+ct^2$ over the fractions, and one beat makes the derivative $b+2ct$ of it. Here $t$ is only a letter in the push, and $x$ still stands for a beat. Which recipe silences $D$?
3. A plate $C$ satisfies $C^2=I$. Must it be $I$ or $-I$?

::: {.answers}
**Answers.** 1. $A^2+2I=\begin{pmatrix}7&4\\4&7\end{pmatrix}$. On $(1,1)$ it is $3^2+2=11$ and on $(1,-1)$ it is $1^2+2=3$. A test: $(7+4,\ 4+7)=(11,11)$. 2. The recipe $x^3$. One beat gives $b+2ct$, two beats give $2c$, three beats give 0. The recipe $x^2$ is not enough, because it leaves $2c$. 3. No. The swap $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ satisfies it. We have $(C-I)(C+I)=0$, but a product of plates can be 0 while both factors work.
:::

## History notes

**A gunner who sorted the rules.** François-Joseph Servois was a priest in Besançon when he left the church in 1793 and joined the army. He became an officer of the artillery, and on the campaigns he spent his free time with mathematics. In 1814 he published a paper in Gergonne's journal in which he asked why one may calculate with operations such as the derivative as if they were numbers. For this he needed names for two rules, and he took "commutative" and "distributive". He also gave examples of operations that do not commute.

*Source: J. J. O'Connor and E. F. Robertson, "François-Joseph Servois", MacTutor History of Mathematics Archive.*
