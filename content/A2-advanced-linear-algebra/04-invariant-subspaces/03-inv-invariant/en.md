---
title: Chalk on the Floor
form: 2
quote: "A shut door is only an opinion until something bumps into it."
by: "Dunmirra, forewoman of the Dark Works"
---

Dunmirra has one rule about doors, and it hangs in all the halls: *A door may be closed only if nothing inside bumps into it while the machine runs.* It was written after an afternoon of which nobody likes to speak.

In the third hall a machine moves crates. It has long arms and works in the dark, and at each beat every crate goes to a new place at once. A place here has three numbers: right, forward, and height above the floor. The lamp stands on the floor, at $(0,0,0)$. The crate that stood at $\mathbf v$ stands at $T\mathbf v$ after the beat, and Oliver copied the plate of $T$:

$$T=\begin{bmatrix}1&-1&1\\1&1&0\\0&0&2\end{bmatrix}$$

The fire doors in this hall can be set around any line and any plane through the lamp. Is there one that may stay closed while the machine runs?

One crate looks like another. So Alice took a piece of chalk.

## Following a mark

She marked the crate at $(1,0,0)$ and let the machine make three beats.

| Beat | The mark is at | Height |
|---:|---|---:|
| 0 | $(1,0,0)$ | 0 |
| 1 | $(1,1,0)$ | 0 |
| 2 | $(0,2,0)$ | 0 |
| 3 | $(-2,2,0)$ | 0 |

The mark goes round the lamp and gets farther from it, and it is never twice at one place. But look at the last column. It never leaves the floor.

![Figure 1. The chalk mark after 0, 1, 2 and 3 beats, seen from above. It moves at each beat and stays on the floor.](figs/01-en.svg)

Is this true for ever, or only for three beats? The last row of the plate answers. It is $0\ \ 0\ \ 2$, so the new height is $0\cdot x+0\cdot y+2z$, twice the old height. Twice nothing is nothing. A crate on the floor stays on the floor, whichever crate it is and however long the machine runs.

Such a subspace is called **invariant** under $T$: each vector of it goes to a vector of it. The word sounds as if everything in there stood still, and this is wrong. Every crate on this floor moves, and only the room stays the same.

::: {.verse}
**A Safe Room**

| I marked a crate with yellow chalk
|     And let the engine run.
| It moved, and moved, and passed the chairs,
|     And passed by everyone.
|
| It turned about the middle lamp,
|     And wider at each beat.
| But all the chalk it ever dropped
|     Lay flat beneath our feet.
|
| So shut the door and let it run
|     As wildly as it will.
| A room is safe if things stay in.
|     They need not all stand still.
:::

## Oliver closes a door

Oliver wanted a door of his own. He chose the sheet of all places with first number 0, which stands upright in the hall. There he marked the crate at $(0,1,1)$. One beat, and it stood at $(0,1,2)$. The first number was still 0. Oliver closed the door.

At the next beat there was a bang. The crate had gone to $(1,1,4)$, and the door had been in between.

![Figure 2. Oliver's mark, seen from the front. After one beat it is still in the sheet, after two beats it has left.](figs/02-en.svg)

One good mark is no proof. How many marks does one need? There are endlessly many places in a sheet, and nobody has so much chalk. But the machine is linear. If $\mathbf v=a\,\mathbf u+b\,\mathbf w$, then $T\mathbf v=a\,T\mathbf u+b\,T\mathbf w$. So if two rods span a room and both of them arrive in the room again, then everything does. For the floor one tests two vectors:

$$T(1,0,0)=(1,1,0),\qquad T(0,1,0)=(-1,1,0)$$

Both are on the floor, and the test is over. For the sheet of Oliver one tests $(0,1,0)$ and $(0,0,1)$. The first goes to $(-1,1,0)$ and the second to $(1,0,2)$, and both are outside. His crate at $(0,1,1)$ was the sum of the two, and in the first beat the $-1$ of the one and the 1 of the other had cancelled.

## A line that keeps itself

A plane was found. Is there also a line? A line has only one rod $\mathbf v$, so there is one thing to test: $T\mathbf v$ must lie on the line again, which means $T\mathbf v=\lambda\mathbf v$ for some number $\lambda$. This is an old friend, the eigenvector of A1, Chapter 8. The invariant lines of a machine are the lines along its eigenvectors.

On the floor there is none. There $(x,y)$ goes to $(x-y,\,x+y)$. Suppose that this is $\lambda(x,y)$. Then $x-y=\lambda x$ and $x+y=\lambda y$. Multiply the first equation by $y$ and the second by $x$. Now both right sides are $\lambda xy$, so the left sides are equal:

$$xy-y^2=x^2+xy$$

Take away $xy$ on both sides, and $x^2+y^2=0$ is left. For real numbers this happens only at the lamp. The picture says the same: at each beat the mark turns by an eighth of a full turn.

Above the floor the height doubles, so $\lambda$ can only be 2. The second row then asks for $x+y=2y$, so $x=y$. The first row asks for $x-y+z=2x$, so $z=2x$. This gives $(1,1,2)$, and indeed

$$T(1,1,2)=(2,2,4)=2\cdot(1,1,2)$$

Dunmirra had a narrow door set around this line, and nothing ever bumped into it.

![Figure 3. The two rooms of the machine: the floor, in which marks turn, and the line along (1, 1, 2), on which they move outwards.](figs/03-en.svg)

## The smallest room for one mark

Alice turned the question round. Take a mark first. What is the smallest room around it that may be closed?

A room that contains $\mathbf v$ and may be closed must contain $T\mathbf v$ as well, and $T^2\mathbf v$, and all the later places. So one puts these vectors into a bag, one after another. When may one stop? As soon as a new one can be mixed from those that are in the bag already. For the mark $(1,0,0)$ this happens at the third:

$$(0,2,0)=2\cdot(1,1,0)-2\cdot(1,0,0)$$

Now $(1,0,0)$ and $(1,1,0)$ span a room, both of them arrive in it, and by the test with the rods nothing else can leave it. So the room has size 2, and it is the floor.

| Mark | Its places | Smallest room | Size |
|---|---|---|---:|
| $(1,1,2)$ | $(1,1,2)$, $(2,2,4)$ | the line | 1 |
| $(1,0,0)$ | $(1,0,0)$, $(1,1,0)$, $(0,2,0)$ | the floor | 2 |
| $(0,0,1)$ | $(0,0,1)$, $(1,0,2)$, $(3,1,4)$ | all of the space | 3 |

The mark at $(0,0,1)$, straight above the lamp, wanders. Its first three places are independent, so no door at all may be closed around it, except the door of the whole hall.

![Figure 4. Put the places of a mark into a bag until a new one can be mixed from the old ones. The size of the bag is the size of the room.](figs/04-en.svg)

## In, but not out

All doors in the Dark Works open inwards. Whatever comes from outside pushes such a door open and is in. Only what is inside bumps into it. So the rule forbids things to leave, and it does not forbid them to come in. The derivative is a machine of this kind. It takes polynomials and lowers the degree: $x^3$ goes to $3x^2$, then to $6x$, then to 6, then to 0. All polynomials of degree at most 2 form a room. Nothing leaves it, but $x^3$ comes in from outside with the first beat. All polynomials of degree at most 1 form a smaller room inside it, and the constants a still smaller one.

![Figure 5. The derivative and its rooms, one inside the other. All arrows lead inwards.](figs/05-en.svg)

Some rooms come with each machine, and one need not search for them.

| Room | Why nothing leaves it |
|---|---|
| Only $\mathbf 0$, or the whole space | $\mathbf 0$ goes to $\mathbf 0$, and there is nothing outside the whole space |
| The kernel | Its vectors go to $\mathbf 0$, and $\mathbf 0$ lies in the kernel |
| The image | Whatever goes in, what comes out lies in the image |
| An eigenspace | $\mathbf v$ goes to $\lambda\mathbf v$, a multiple of itself |

With two rooms $U$ and $W$ one gets two more. What they have in common is a room: a vector that lies in both arrives in $U$ and arrives in $W$, so it arrives in both. Their sum is a room too: $\mathbf u+\mathbf w$ goes to $T\mathbf u+T\mathbf w$, which is again a vector of $U$ plus a vector of $W$.

What is a closed door good for? Behind it the machine is a machine of its own, and a smaller one. On the floor the third number is always 0, so one can leave it out. What remains is called the **restriction** of $T$ to the floor, and its plate has two rows instead of three:

$$\begin{bmatrix}1&-1\\1&1\end{bmatrix}$$

Whoever wants to know what happens on the floor may forget the rest of the hall.

## A knock on dial 5

This was the question that had brought them down here. Number Eight is a machine with eight dials that stands in the Dark Works, and one beat turns the eight numbers on its dials into eight new ones by a linear rule. Nobody knows what it is for. Has it a part that never asks the others anything?

They set all dials to 0, put a 1 on a single dial and watched which dials moved.

| Beat | After a knock on dial 5 | After a knock on dial 3 |
|---:|---|---|
| 0 | dial 5 shows 1 | dial 3 shows 1 |
| 1 | dial 6 shows 1 | dial 2 shows 1 |
| 2 | dial 5 shows −1 | dial 1 shows 1 |
| 3 | dial 6 shows −1 | all dials show 0.00 |
| 4 | dial 5 shows 1 | all dials show 0.00 |

After the knock on dial 5 only the dials 5 and 6 ever moved, and after four beats everything was as at the start. "Then this is a room," Oliver said, and this time he had tested the rods: dial 5 goes to dial 6, and dial 6 goes back to dial 5 with a minus sign.

![Figure 6. The dials of Number Eight after a knock on dial 5. The filled dials take part, the others show 0.00.](figs/06-en.svg)

Dunmirra did not close the door yet. A dial shows hundredths, and "0.00" may hide a thousandth. She wanted to see the rule in writing.

## The road so far

![Figure 7. From a chalk mark to a door that may be closed.](figs/07-en.svg)

On the way back they passed the plate of the crate machine once more. Alice stopped. They had crawled over the floor with chalk, and the answer had been in the last row all the time: two zeros, and then a 2. Can one always read the rooms from the plate? And what about a plate that has no zeros at all?

## The mathematical secret

> Let $T\colon V\to V$ be an operator. A subspace $U$ of $V$ is **invariant** under $T$ if $T\mathbf u\in U$ for each $\mathbf u\in U$.
>
> **Test.** If $\mathbf u_1,\dots,\mathbf u_m$ span $U$, then $U$ is invariant if and only if all $T\mathbf u_i$ lie in $U$.
>
> **Lines.** For $\mathbf v\ne\mathbf 0$ the line along $\mathbf v$ is invariant if and only if $\mathbf v$ is an eigenvector of $T$.
>
> **The smallest invariant subspace with $\mathbf v$.** Let $V$ have finite dimension and let $\mathbf v\ne\mathbf 0$. Let $d$ be the smallest positive whole number for which $T^d\mathbf v$ is a combination of $\mathbf v,T\mathbf v,\dots,T^{d-1}\mathbf v$. These $d$ vectors are a basis of an invariant subspace, and each invariant subspace that contains $\mathbf v$ contains it.
>
> **Always invariant:** $\{\mathbf 0\}$, $V$, $\ker T$, $\operatorname{im}T$, each eigenspace. If $U$ and $W$ are invariant, then so are $U+W$ and $U\cap W$.
>
> If $U$ is invariant, the operator $T|_U\colon U\to U$ with $T|_U(\mathbf u)=T\mathbf u$ is called the **restriction** of $T$ to $U$.

$T^2\mathbf v$ means $T(T\mathbf v)$, the place after two beats, and $T^d\mathbf v$ the place after $d$ beats. Read $T|_U$ as "$T$ on $U$ only".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Invariant subspace | A door that nothing bumps into | To find parts of a machine that need nobody |
| Test with a spanning set | Chalk on the rods of the room | To replace endlessly many tests by a few |
| Invariant line | The crate moves out along its own line | Another way to see an eigenvector |
| Smallest room of a mark | A bag for the places, until a new one is a mixture | To build a room around any vector |
| In, but not out | $x^3$ comes in, nobody goes out | To know what the rule does not promise |
| Restriction | The machine behind the closed door | To work with a smaller machine |

## Think about it

1. Is the line along $(1,1)$ invariant for the plate with the rows $2\ 1$ and $1\ 2$? And for the plate with the rows $1\ 2$ and $0\ 1$?
2. A machine exchanges the first two numbers and trebles the third. Find the smallest room of the mark $(1,0,0)$ and of the mark $(1,0,1)$.
3. A machine turns the space by a quarter turn about an upright axis through the lamp. Which line and which plane may be closed? Does anything stand still in them?

::: {.answers}
**Answers.** 1. For the first plate yes: $(1,1)$ goes to $(3,3)$. For the second no: $(1,1)$ goes to $(3,1)$, and this is not a multiple of $(1,1)$. 2. The mark $(1,0,0)$ goes to $(0,1,0)$ and then back to $(1,0,0)$, so its room is the floor, of size 2. The mark $(1,0,1)$ goes to $(0,1,3)$ and then to $(1,0,9)$. If the third were $a(1,0,1)+b(0,1,3)$, then $a=1$ and $b=0$, and the last number would be 1 and not 9. So the three are independent, and the room is the whole space. 3. The axis may be closed, and everything on it stands still. The plane through the lamp at a right angle to the axis may be closed too, and in it everything moves except the lamp.
:::

## History notes

**A word from 1851.** James Joseph Sylvester brought the word "invariant" into mathematics, in a paper in the Philosophical Magazine of 1851. He was writing about canonical forms, that is, about the simplest shape into which one can bring a formula.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor, University of St Andrews.*

**Has each machine a room?** In spaces without a finite basis one asks for rooms that are *closed*. This word has nothing to do with doors here: a closed room contains the limits of its sequences. Per Enflo built a bounded operator, that is, a continuous one, on a Banach space, and it has no closed room except $\{\mathbf 0\}$ and the whole space. His work went round from the middle of the 1970s and was printed in 1987. For Hilbert spaces, where one can measure angles, the question stayed open longer. In December 2026 Terence Tao put an article on arXiv about a recent negative answer. Its summary says that the answer is a bounded operator on a Hilbert space without such a room, and that the article explains the ideas behind it. The article is new, and arXiv shows articles without the review of a journal. This note was written in January 2027.

*Source: T. Tao, "A motivated explanation of the negative solution to the invariant subspace problem", arXiv 2612.21477, December 2026.*
