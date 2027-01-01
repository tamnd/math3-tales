---
title: Multiply by a Recipe
form: 2
quote: "Say what you want it multiplied by. 'A lot' is not an answer."
by: "Printed on every order slip of the pattern store"
---

An order slip at the pattern store has three lines: *what*, *times what*, and *by when*. The store is a long vault in the Dark Works, with shelves up to the ceiling, and on the shelves stand brass plates, a plate for each machine of the house. The pattern maker, who looks after them, wears a lamp on her hat and trusts slips more than people. So when Oliver asked what the machine on her bench was good for, she pushed a slip across to him. On the first line he wrote an arrow, $(1,0)$, and on the last he wrote "soon". On the line in the middle there should have been a number. Oliver was thinking of something else and wrote $3+2x$.

Alice said that this was not a number but a recipe. The pattern maker read the slip twice, found every line filled in, stamped it and went to work.

What do you get if you multiply an arrow by a recipe?

## An x is a beat

The machine on the bench has two dials, and the numbers on them are its arrow. One use of a machine is called a beat, and at each beat this machine gives its arrow a quarter turn to the left. So $(a,b)$ becomes $(-b,a)$.

The pattern maker had to find a meaning for the letter, and she took the only thing on the bench that was waiting for work. An $x$ on a slip is one beat. So $x$ times $(1,0)$ is the arrow after one beat, $(0,1)$, and $x^2$ times it is the arrow after two beats, $(-1,0)$. A plain number does what it has done since school: $3$ times an arrow is three copies of it, and the machine stands still. A whole recipe is worked off term by term, and the results are added. For Oliver's slip that is three copies of the arrow, and two copies of what it is after one beat:

$$(3+2x)\cdot(1,0)=3\,(1,0)+2\,(0,1)=(3,2)$$

![Figure 1. The slip and what it orders: three copies of the arrow, then two copies of the arrow after one beat.](figs/01-en.svg)

| On the slip | What is done | Delivered for the arrow (1, 0) |
|---|---|---|
| $3$ | three copies, no beat | $(3,0)$ |
| $x$ | one beat | $(0,1)$ |
| $x^2$ | two beats | $(-1,0)$ |
| $1+x$ | one copy now, one after a beat | $(1,1)$ |
| $3+2x$ | three copies now, two after a beat | $(3,2)$ |

In the handbooks a recipe is a **polynomial**. In Chapter 5 a machine was put into a recipe in the place of $x$, and out came another machine. The slip does the same and then sends the arrow through.

## Has it earned the dot?

Alice did not like the dot between the recipe and the arrow. Anybody can write a dot. If this is to be called multiplying, it must behave like multiplying. When you multiply by $2$ and then by $5$, that is the same as once by $10$. So she handed in two slips, one after the other, with $1+x$ on each, and Oliver handed in one slip with the product, $(1+x)^2=1+2x+x^2$.

Alice's first slip made $(1,1)$ out of $(1,0)$. Her second one took $(1,1)$ and added the same arrow after a beat, which is $(-1,1)$. She got $(0,2)$. For Oliver the pattern maker added one copy of $(1,0)$, two of $(0,1)$ and one of $(-1,0)$. He got $(0,2)$ as well.

![Figure 2. Two slips with 1 + x, one after the other, or one slip with their product. Both roads end at (0, 2).](figs/02-en.svg)

This was no luck. Three beats after two beats are five beats, just as $x^3\cdot x^2=x^5$. And the machine is linear, so a beat of a sum is the sum of the beats. When you multiply two recipes out, you use nothing more than these two facts. So the old rules hold for each pair of recipes and each machine that is linear. It does not matter whether you add before or after, or multiply in one step or in two.

A space of arrows that you multiply by the numbers of a field is a vector space. A space that you multiply by recipes in this way has a name of its own: it is a **module** over the polynomials. The word only says that the multipliers may be added and multiplied, but that you cannot count on dividing by them. Why not? Oliver was about to find out.

## The parcel

It behaves like multiplying, said Oliver, so I shall treat it like multiplying. With numbers, a product is $0$ only if one of the factors is $0$. He wrote $x^2+1$ on a slip, took the arrow $(3,2)$ from the last delivery, and wrote "today" on the third line.

The parcel came with a ribbon round it. Inside the paper was a box, inside the box was tissue paper, and inside the tissue paper was $(0,0)$.

The pattern maker, who does not take back deliveries, worked it out for him on the lid. Two quarter turns are a half turn, so $x^2$ makes $(-3,-2)$ out of $(3,2)$. The $1$ in the recipe adds the old arrow, and $(-3,-2)+(3,2)=(0,0)$. It is the same for each arrow $(a,b)$, because the half turn of it is $(-a,-b)$. So $x^2+1$ times any arrow is the vector $\mathbf 0$. Yet the recipe is not $0$, and the arrow is not $\mathbf 0$ either.

![Figure 3. What was in the parcel. The half turn of an arrow and the arrow itself cancel.](figs/03-en.svg)

::: {.verse}
**The Parcel**

| It came with ribbon, came with bows,
| And tissue, layer on layer.
| He looked inside, he poked his nose
| Right in, but nought was there.
|
| "But I had two and I had three,
| And where," he said, "are they?"
| "You had two quarter turns," said she,
| "And those took both away."
|
| "Then send me something that will mend
| What this one did!" he cried.
| "Whatever slip you choose to send,
| It still is nought inside."
:::

If $5v=\mathbf 0$ for a number $5$, you multiply by $\frac15$ and see that $v$ was $\mathbf 0$ all the time. For $x^2+1$ no slip can do this. Each recipe makes $\mathbf 0$ out of $\mathbf 0$ and not $(3,2)$. It also follows that these arrows have no basis, if recipes are the multipliers. In a basis, a mixture gives $\mathbf 0$ only if all its multipliers are $0$. Here a single arrow gives $\mathbf 0$ with the multiplier $x^2+1$.

There is a good side to it. On this machine $x^2$ does the same as $-1$, and long orders become short. Take $x^{10}+3x$, which asks for ten beats. Now $x^{10}=(x^2)^5$ works as $(-1)^5=-1$, so the slip says no more than $-1+3x$, and one beat is enough. The arrow $(1,0)$ becomes $(-1,3)$.

![Figure 4. The powers of x on the quarter turn. After four of them one is back at 1, so each long slip can be shortened.](figs/04-en.svg)

For each machine this is a division. One divides the long recipe by the shortest recipe that empties every parcel, here $x^2+1$, and only the remainder has to be done. The shortest one was called the **minimal polynomial** in Chapter 5. A recipe empties every parcel exactly when it is a multiple of that one. For otherwise a remainder is left, and if the remainder emptied every parcel, it would be a shorter recipe still.

## The fourth line

The next customer wanted the same order, $3+2x$, for the arrow $(1,1)$. But in the meantime the pattern maker had changed the plate. Now each beat doubles the first dial and triples the second one. So one beat makes $(2,3)$ out of $(1,1)$, and the delivery is $3\,(1,1)+2\,(2,3)=(7,9)$. On the quarter turn it would have been $3\,(1,1)+2\,(-1,1)=(1,5)$.

![Figure 5. One slip and one arrow, but two machines. The deliveries differ.](figs/05-en.svg)

The pattern maker compared the two machines in a table. In its last line, a room is a part of the space that the machine never leaves, an invariant subspace.

| | The quarter turn | Dial 1 times 2, dial 2 times 3 |
|---|---|---|
| $(3+2x)\cdot(1,1)$ | $(1,5)$ | $(7,9)$ |
| Shortest recipe that empties every parcel | $x^2+1$ | $(x-2)(x-3)=x^2-5x+6$ |
| Rooms of the machine, over the real numbers | only $\mathbf 0$ and the whole plane | the two axes as well |

On the new machine the second line is quick to check. The first dial only knows the number $2$ and the second one only $3$, so a recipe $p$ sends $(a,b)$ to $(p(2)\,a,\ p(3)\,b)$. With $x-2$ the first dial gets $0$, with $x-3$ the second one does, and with the product both do.

And the rooms? Beats, copies and sums do not lead out of a room, so no recipe does. In the language of modules it is a **submodule**. The quarter turn has only two rooms, because an arrow and its quarter turn stand at a right angle and together reach the whole plane. On the new machine $(a,b)$ becomes $(2a,3b)$. If neither number is $0$, that is a new direction, and the two arrows reach the whole plane as well. So there only the axes are added.

A slip has to say which machine it means. With the same arrows and the same recipes each machine makes another module. The pattern maker sighed and printed a fourth line on her slips: *on which machine*.

## The dials on the wrong side

When Oliver carried the quarter turn back to its shelf, both dials fell off. He screwed them on again, the left one on the right and the right one on the left. The arrow $(3,2)$ now read $(2,3)$, and the plate had to be written anew, for at each beat $(a,b)$ became $(b,-a)$. New numbers stood on the plate. Was it a new machine?

They tried the slip $3+2x$ once more. The old arrow $(1,0)$ now read $(0,1)$. One beat makes $(1,0)$ out of that, so the delivery was $3\,(0,1)+2\,(1,0)=(2,3)$. This was the old answer $(3,2)$, read from swapped dials.

![Figure 6. First the beat and then the swap, or first the swap and then the beat. Both roads meet, so the two plates show one machine.](figs/06-en.svg)

Swapping is a translation $S$ from old arrows to new ones. It is linear and loses nothing. It also keeps step with the machine: translating after a beat gives the same as a beat after translating. If that is right for one beat, it is right for two and for ten, and for copies and sums, so for each recipe. The two modules then differ only in what their arrows are called, and one says that they are **isomorphic**. The other way round, each translation between two modules keeps step with the slip $x$, and that slip is one beat. So isomorphic modules come from plates of one machine. Such plates are called **similar**. In Chapter 6 of A1 this meant one map in two bases.

## The road so far

![Figure 7. From a slip that was filled in wrongly to machines that are one and the same.](figs/07-en.svg)

::: {.verse}
**What to Write on the Slip**

| A number makes copies, an x makes a beat.
| Then add what you have, and the job is complete.
| Two slips in a row are but one in the end:
| Their product is all that you needed to send.
|
| But do not divide, though the rules look the same:
| A parcel with nothing was all that once came.
| And name the machine: for one slip, on one day,
| Two plates sent two different arrows our way.
:::

And Chapter 6 had left a question. Each of its stairs belongs to a root of the characteristic polynomial. What do you do with the quarter turn, if no number in your pocket is a root of $x^2+1$? On these slips nobody asked for one. Copies, beats and sums were enough. This is how the whole chapter will work.

Oliver looked at his first delivery again. With $3+2x$ he had got $(3,2)$ out of $(1,0)$, and with $5-4x$ he would get $(5,-4)$. So from the one arrow $(1,0)$ the slips reach every arrow of the plane. Has each machine such an arrow, one that is enough for everything?

## The mathematical secret

> Let $V$ be a vector space over a field $F$ and $T\colon V\to V$ a linear map. For a polynomial $p=c_0+c_1x+\dots+c_kx^k$ with coefficients in $F$ and a vector $v$ put
>
> $$p\cdot v=p(T)v=c_0v+c_1Tv+\dots+c_kT^kv.$$
>
> **The rules.** $p(u+v)=pu+pv$, $\ (p+q)v=pv+qv$, $\ (pq)v=p(qv)$, $\ 1v=v$. With them $V$ is a **module** over $F[x]$, written $V_T$.
>
> **The dictionary.** The submodules of $V_T$ are the invariant subspaces of $T$. If $V$ has finite dimension, the polynomials that send each $v$ to $\mathbf 0$ are the multiples of the minimal polynomial $m_T$.
>
> **The same machine.** For two $n\times n$ matrices $A$ and $B$ over $F$, the modules $V_A$ and $V_B$ are isomorphic if and only if there is an invertible $S$ with $SA=BS$. This says that $A$ and $B$ are **similar**.

How to read the signs: $F[x]$ is the collection of all polynomials with coefficients in $F$. The letter $T$ is the machine, and $T^k$ is $k$ beats of it. In $p(T)$ the constant $c_0$ stands for $c_0$ copies without any beat. $V_A$ is the space of all lists of $n$ numbers from $F$, with the plate $A$ as its machine. The equation $SA=BS$ is read from the right: first a beat of $A$ and then the translation gives the same as first the translation and then a beat of $B$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Recipe times vector | Three copies now, two after a beat | Calculate with a machine as with numbers |
| Module | The stamped slip | One set of rules for all machines |
| Product $\mathbf 0$ | The parcel with the ribbon | A warning: no dividing, no basis |
| Multiples of the minimal polynomial | Ten beats become one | Shorten long orders |
| Submodule | A room that the machine never leaves | Take a machine apart |
| Isomorphic modules | Dials on the wrong side | See that two plates are one machine |

## Think about it

1. The quarter turn is on the bench. What does the slip $1+x$ deliver for the arrow $(2,1)$?
2. On the quarter turn, shorten the slip $x^7$. What does it deliver for $(1,0)$?
3. A machine moves the second number to the first dial and puts $0$ on the second: $(a,b)$ becomes $(b,0)$. What does $5+3x$ deliver for $(4,7)$? Which short recipe empties every parcel here?

::: {.answers}
**Answers.** 1. One copy, $(2,1)$, and one after a beat, $(-1,2)$. Together $(1,3)$. 2. $x^7=(x^2)^3\cdot x$ works as $(-1)^3\cdot x=-x$. It delivers $(0,-1)$. 3. Five copies are $(20,35)$, and three times the arrow after a beat is $3\,(7,0)=(21,0)$. The sum is $(41,35)$. After two beats everything is $\mathbf 0$, so $x^2$ empties every parcel.
:::

## History notes

**Too many calculators.** In 1933 the Nazis dismissed Emmy Noether from the university in Göttingen because she was Jewish. In February 1934 she began to lecture every week in Princeton. In a letter to Helmut Hasse of 6 March 1934 she wrote that she had started with representation modules. The audience, she added, was used to calculating with explicit things, and she had already driven a few of them away with her approach.

*Source: MacTutor History of Mathematics, "Emmy Noether".*
