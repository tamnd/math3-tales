---
title: A Corner Full of Zeros
form: 2
quote: "There is nothing in that corner, and I advise you to read it carefully."
by: "Dunmirra, to a visitor with a plate"
---

Oliver was polishing a brass plate, and he had been at it since breakfast. It belonged to a small machine with two dials, and it said:

$$T=\begin{bmatrix}2&1\\1&2\end{bmatrix}$$

He had a good reason. On the plate of the crate machine two zeros had stood in the last row, and they had shown at once which door may be closed. This plate had no zero anywhere. But it was dirty. So the zero had to be under the dirt.

By ten o'clock the plate shone, and he could see his face in it, between the 2 and the 1. There was no zero.

Then does this machine have no room? Alice tried the mark $(1,1)$ and found that it goes to $(3,3)$. That is on the same line, so the line along $(1,1)$ may be closed. The machine has a room, and its plate says not a word about it. Why not?

## Put a rod into the room

A plate speaks about a machine *and two rods*. This one was written for the rods $(1,0)$ and $(0,1)$, and neither of them lies in the room. So the plate cannot see it.

Alice took other rods. The first, $\mathbf u=(1,1)$, she laid into the room. The second had to point somewhere else, and she took $\mathbf w=(0,1)$. Then she asked for each rod where it goes, and measured the answer with the new rods:

| Rod | Goes to | Measured with $\mathbf u$ and $\mathbf w$ |
|---|---|---|
| $\mathbf u=(1,1)$ | $(3,3)$ | $3\mathbf u+0\mathbf w$ |
| $\mathbf w=(0,1)$ | $(1,2)$ | $1\mathbf u+1\mathbf w$ |

The numbers for each rod are a column of the plate, as always (A1, Chapter 3):

$$\begin{bmatrix}3&1\\0&1\end{bmatrix}$$

There is the zero.

![Figure 1. The room is the line along u. The rod u goes to 3u and stays in it. The rod w goes to u + w and leaves its own line.](figs/01-en.svg)

One can read this plate aloud, column by column. First column: to answer for $\mathbf u$, the machine needs three $\mathbf u$ and no $\mathbf w$. Second column: to answer for $\mathbf w$, it needs one $\mathbf w$ and also one $\mathbf u$. The 0 in the lower corner is the door of the room. The 1 in the upper corner says that the other rod has no such door. From now on let us say that a rod *asks* another rod if its answer needs that rod. So $\mathbf w$ asks $\mathbf u$, and $\mathbf u$ does not ask $\mathbf w$.

::: {.verse}
**The Cloth and the Rods**

| He rubbed the plate, he rubbed it bright.
|     No nought came into view.
| There was a two, there was a one,
|     And then a one and two.
|
| She left the cloth. She took two rods
|     And laid one in the room.
| She wrote a column for each rod
|     And did not need a broom.
|
| And in the corner stood a nought,
|     As round as any ring.
| The dirt had never hidden it.
|     The rods are everything.
:::

## Who asks whom

With three rods the game becomes more interesting. Here is a plate for the rods $\mathbf e_1$, $\mathbf e_2$, $\mathbf e_3$:

$$\begin{bmatrix}1&2&0\\0&3&0\\4&5&6\end{bmatrix}$$

It has three zeros, and they lie about like the bucket and the broom. Which rods have a room? Each column tells whom its rod asks.

| Rod | Its answer | It asks |
|---|---|---|
| $\mathbf e_1$ | $\mathbf e_1+4\mathbf e_3$ | itself and $\mathbf e_3$ |
| $\mathbf e_2$ | $2\mathbf e_1+3\mathbf e_2+5\mathbf e_3$ | all three |
| $\mathbf e_3$ | $6\mathbf e_3$ | only itself |

A group of rods has a room if nobody in the group asks a rod outside. So $\mathbf e_3$ has a room of size 1. The rods $\mathbf e_1$ and $\mathbf e_3$ have a room of size 2, since $\mathbf e_1$ asks only the two of them. The rods $\mathbf e_1$ and $\mathbf e_2$ have none, because both of them ask $\mathbf e_3$. And $\mathbf e_2$ and $\mathbf e_3$ have none, because $\mathbf e_2$ asks $\mathbf e_1$.

Now write the same machine down again, with the rods in the order of the rooms: first $\mathbf e_3$, then $\mathbf e_1$, then $\mathbf e_2$. No number changes, each one only moves with its rods:

![Figure 2. On the left the arrows show who asks whom. On the right the same numbers in the order e3, e1, e2. Now all zeros stand in the lower left corner.](figs/02-en.svg)

The order matters, then. Had Alice put $\mathbf w$ before $\mathbf u$ in the first example, the zero would have gone to the upper right corner. People agree to put the rods of the room first, so that everybody looks for the zeros in the same corner.

## Four blocks

For larger spaces one draws the plate with a cross. Let $U$ be a subspace of size $m$. Choose a basis of $U$, put these rods first, and add other rods, which span some complement $W$. The cross separates the two groups, and for any $U$ there are four blocks:

$$\begin{bmatrix}A&B\\C&D\end{bmatrix}$$

Block $A$ says how the rods of $U$ ask each other, and block $D$ says it for the other rods. Block $B$ says how much the others ask of $U$. Block $C$ says how much $U$ asks of the others. In the first plate of Oliver, with $(1,0)$ as the rod of $U$, this $C$ is a 1, and the line along $(1,0)$ is no room. So $C$ is full of zeros if and only if $U$ is invariant. Then $A$ is the machine inside $U$, its restriction.

![Figure 3. The four blocks when U is a room: the block C is full of zeros. The first rows count how much of the rods of U an answer needs.](figs/03-en.svg)

And if $B$ is full of zeros too? Then nobody in $W$ asks for $U$, and $W$ is a room as well. For the polished machine this is possible with a better second rod. Take $(1,-1)$, which goes to $(2-1,\,1-2)=(1,-1)$, to itself. With the rods $(1,1)$ and $(1,-1)$ the plate is

$$\begin{bmatrix}3&0\\0&1\end{bmatrix}$$

Do not count on it. The machine with the rows $1\ 1$ and $0\ 1$ sends $(x,y)$ to $(x+y,\,y)$. The line along $(1,0)$ is a room of it. Suppose that another line is a room too, and take a vector $(x,y)$ on it. Here $y$ is not 0. The second number stays $y$, so the line can only be stretched by 1, and $(x,y)$ would have to stay where it is. But the first number changes from $x$ to $x+y$. So there is no second line, whichever rod one tries, and the corner $B$ can never be emptied.

![Figure 4. Black: some rods. A dotted grey line leads from the tip of a rod to the tip of its answer. An orange answer has left the line of its rod, green lines are rooms, and the green arrow is the answer 3u.](figs/04-en.svg)

## The rest, if one does not look into the room

Block $A$ is a machine of its own. Is $D$ one too? The rods of $W$ do not keep to themselves, so $D$ is not a restriction. But suppose that somebody does not care about $U$ at all. Two places that differ only by a vector of $U$ look the same to him. In Chapter 2 such places lay together on one slat, and the slats were the vectors of a new space, the quotient $V/U$. One slat holds all the places that differ only by vectors of $U$.

For the polished machine the slats run along $(1,1)$. The places $(0,1)$ and $(1,2)$ lie on one slat. After a beat they stand at $(1,2)$ and $(4,5)$. These differ by $(3,3)$, so they are on one slat again. A whole slat goes to a whole slat, and so the machine also works on slats.

It works because $U$ is a room. If two places differ by a vector of $U$, their answers differ by the answer to this vector, and that stays in $U$. Try it with slats along $(1,0)$, which is no room. The places $(0,1)$ and $(1,1)$ lie on one slat. They go to $(1,2)$ and $(3,3)$, and these differ by $(2,1)$. The slat has been torn, and there is no machine on slats.

![Figure 5. Two marks on one slat. On the left the slats run along the room, and the marks share a slat again; the orange one starts where the blue one arrives. On the right the slats run along (1, 0), and the marks are separated.](figs/05-en.svg)

The slat of $\mathbf w$ goes to the slat of $\mathbf u+\mathbf w$, and this is the slat of $\mathbf w$ again. So on slats the machine stretches by 1, and that is the number in block $D$. It is always like this: $D$ is the plate of the **quotient operator**, the machine as somebody sees it who does not look into the room.

## What one can calculate now

A large machine has become two smaller ones, $A$ and $D$. Inside the room the volume is multiplied by $\det A$, across the slats by $\det D$, and altogether by both numbers. (A number between 0 and 1 makes it smaller, and a minus sign turns it over.) So

$$\det\begin{bmatrix}A&B\\0&D\end{bmatrix}=\det A\cdot\det D$$

and $B$ has no part in it: it only moves things along the slats, and this changes no volume. For the polished machine this gives $3\cdot1=3$, and the old plate says $2\cdot2-1\cdot1=3$. The characteristic polynomial of A1, Chapter 8, is a determinant too, that of $xI-T$. This plate has the same corner of zeros: $x$ stands only on the main diagonal, which does not run through the corner, and $0-0=0$. So the polynomial falls into two factors. Here they are $(x-3)(x-1)$, one for the room and one for the slats.

| Machine | Room | Its factor | Factor of the slats |
|---|---|---|---|
| The polished one | line along $(1,1)$ | $x-3$ | $x-1$ |
| The three rods | $\mathbf e_1$ and $\mathbf e_3$ | $(x-6)(x-1)$ | $x-3$ |
| The crates of tale 4.3 | the floor | $x^2-2x+2$ | $x-2$ |

In the last row the slats are the heights. Whoever sees only how high a crate stands sees a machine with a single number, and that number is 2.

## The road so far

![Figure 6. From a plate without zeros to two smaller machines.](figs/06-en.svg)

Oliver hung the plate back on its nail. It said $2\ 1$ over $1\ 2$, as before. This machine has two lines, and with a rod on each of them it falls into two single numbers, 3 and 1. The other machine was still on the bench, the one with $1\ 1$ over $0\ 1$. What does one do with a machine that has only one line to offer?

## The mathematical secret

> Let $T$ be an operator on a space $V$ of dimension $n$. Let $U$ be a subspace of dimension $m$ with $0<m<n$. Let $\mathcal B$ be a basis of $V$ that starts with a basis of $U$, and let $W$ be the span of the other basis vectors.
>
> $U$ is invariant under $T$ if and only if
>
> $$[T]_{\mathcal B}=\begin{bmatrix}A&B\\0&D\end{bmatrix}$$
>
> with a block $A$ of size $m\times m$. Then $A$ is the matrix of the restriction $T|_U$. The complement $W$ is invariant as well if and only if also $B=0$.
>
> **Quotient operator.** If $U$ is invariant, $T/U$ sends the coset $\mathbf v+U$ to $T\mathbf v+U$. This does not depend on the choice of $\mathbf v$ in the coset, and $D$ is the matrix of $T/U$.
>
> **Products.** $\det T=\det A\cdot\det D$, and the characteristic polynomial of $T$ is the product of those of $T|_U$ and $T/U$.

$[T]_{\mathcal B}$ is the plate of $T$, written with the rods of $\mathcal B$. A coset $\mathbf v+U$ is a slat: all vectors that differ from $\mathbf v$ by a vector of $U$. The 0 in the plate is a whole block of zeros, with $n-m$ rows and $m$ columns.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rods of the room first | The first rod lies in the room, and a zero appears | To see an invariant subspace on the plate |
| Block of zeros | $U$ never asks the others | A door that one can read |
| Block $B$ | The others ask $U$ | To see whether the rest is a room too |
| Order of the rods | The same numbers, moved into a corner | To collect scattered zeros |
| Quotient operator | Whole slats go to whole slats | The rest of the machine, without a look into the room |
| Products | One factor for the room, one for the slats | To find the eigenvalues in small steps |

## Think about it

1. A plate has the rows $4\ 1$ and $2\ 3$. Show that the line along $(1,1)$ is a room, and write the plate for the rods $(1,1)$ and $(0,1)$. What are the eigenvalues?
2. A plate for $\mathbf e_1,\mathbf e_2,\mathbf e_3$ has the rows $1\ 0\ 2$, then $3\ 4\ 5$, then $0\ 0\ 6$. Who asks whom? Put the rods into an order that brings all zeros below the main diagonal.
3. Run the polished machine twice. With the rods $(1,1)$ and $(0,1)$, does the zero stay in its corner? Answer first without a calculation.

::: {.answers}
**Answers.** 1. $(1,1)$ goes to $(5,5)$, so the line is a room. $(0,1)$ goes to $(1,3)=1\cdot(1,1)+2\cdot(0,1)$. The plate has the rows $5\ 1$ and $0\ 2$, and the eigenvalues are 5 and 2. 2. $\mathbf e_1$ asks itself and $\mathbf e_2$, $\mathbf e_2$ asks only itself, $\mathbf e_3$ asks all three. The order is $\mathbf e_2$, $\mathbf e_1$, $\mathbf e_3$, and the plate has the rows $4\ 3\ 5$, then $0\ 1\ 2$, then $0\ 0\ 6$. 3. It stays. What does not leave the room in one beat does not leave it in two. The calculation agrees: the square of the plate has the rows $9\ 4$ and $0\ 1$.
:::

## History notes

**Not new, he said.** A machine on slats is part of a larger family of ideas: one takes a thing apart into a part inside and a quotient. For groups (the motions that bring a square back onto itself are an example) Otto Hölder wrote about the quotient in the Mathematische Annalen in 1889. It is the first place where the notion itself appears in print. Hölder did not claim it for himself. He said that it was neither new nor difficult, but not appreciated enough.

*Source: J. J. O'Connor and E. F. Robertson, "Otto Ludwig Hölder", MacTutor, University of St Andrews.*

**Rooms in a ship.** The Titanic was divided by 15 walls across the ship, and doors in them could be shut from above. The ship was meant to float with any two neighbouring rooms full of water. On the night of 14 April 1912 the ice opened six rooms near the bow. One more thing stands in the report of the inquiry: the door of a coal bunker held the water back for about an hour, until the water stood too high behind it, and then the door gave way.

*Source: British Wreck Commissioner's Inquiry, "Report on the Loss of the Titanic", 1912, in the Titanic Inquiry Project.*
