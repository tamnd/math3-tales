---
title: The Stairs Come Back
form: 2
quote: "I cut my own hair. One side is always longer, so I cut the other one, and that is how I came to hats."
by: "A gentleman who does not take his hat off"
---

The shears on the wall of the pattern store are as long as Oliver's arm and older than the pattern maker. They cut brass plates into smaller plates, said a card beside them, but only where a plate can be cut. Oliver laid a plate between the blades and leant on the handle. He hung on the handle. He took off both shoes and stood on it. The shears did not move, and Oliver came down again on the other side. The plate had not even a scratch.

The day before, Number Eight had got a drawer with a block of size 7 in it. From Chapter 6 we know that there is a stair with three steps in this machine. If the shears can cut out the stair, where does one have to put them, and why do they refuse some plates?

## A plate that can be cut

Alice looked for a plate that the shears like. She took the companion matrix of $x^2-5x+6$, with the rows $0,-6$ and $1,5$. The shears gave a snip, and two small plates lay on the bench. One had a $2$ on it, the other a $3$.

The recipe is a product, $x^2-5x+6=(x-2)(x-3)$. But the blades do not cut a recipe. They cut a machine, and there must be a reason in the machine. In 7.2 it had been the machine that doubles its first dial and triples its second one, and the block was the room of the knock $v=(1,1)$. So Alice tried both factors on this knock:

| Recipe | Applied to $(1,1)$ | Which part is left |
|---|---|---|
| $x-3$ | $(2,3)-3\,(1,1)=(-1,0)$ | The part that doubles |
| $x-2$ | $(2,3)-2\,(1,1)=(0,1)$ | The part that triples |

Each factor clears one part away and leaves the other. And nothing gets lost, for the difference of the two recipes is $(x-2)-(x-3)=1$. So the difference of the two parts is the whole knock: $(0,1)-(-1,0)=(0,1)+(1,0)=(1,1)$. The knock falls apart into two knocks, and the room falls apart into two rooms, one for $x-2$ and one for $x-3$.

![Figure 1. The knock (1, 1) is the sum of a part that only doubles and a part that only triples.](figs/01-en.svg)

This works whenever a recipe is a product of two parts without a common factor. For then one can make a $1$ out of multiples of the two parts, as with whole numbers. With $x-2$ and $x-3$ the difference did it at once. With $x-1$ and $x-4$ the difference is $3$, and one divides by $3$. With $x^2+1$ and $x$ no number is enough, but one may also multiply by a recipe: $1\cdot(x^2+1)-x\cdot x=1$.

The $1$ does two things. It puts the two parts of the knock together again, so the two rooms fill the whole room. And an arrow that lies in both rooms is emptied by both recipes, so also by their $1$. But $1$ changes nothing, and so that arrow is $\mathbf 0$. The two rooms share nothing else, and the cut is clean.

## A plate that refuses

Then what had Oliver tried to cut? His plate had the recipe $x^2-4x+4$. That is a product too, he said, $x-2$ times $x-2$. Two parts, one cut.

But with $x-2$ and $x-2$ one cannot make a $1$. Whatever one adds, the common factor stays in. And the machine says the same. Let us suppose that the plate could be cut into two plates with one number each. Each of these numbers would have to be a $2$, for the recipe has no other root. Then both dials would double, and $x-2$ alone would empty each parcel. But this machine has the shortest recipe $(x-2)^2$. So it is not the fault of the shears, and not of Oliver's weight.

It is the same with higher powers. If a block with the recipe $(x-2)^3$ could be cut, each part would have fewer than three dials, and $(x-2)^2$ would empty both of them. But the shortest recipe of the block is $(x-2)^3$.

What is in the plate that holds it together? Take the knock $v$ and the arrow $u=(x-2)\,v$, which one gets by a beat minus two copies. After one beat, $v$ has become $2v+u$, and $u$ has become $2u$, since $x-2$ applied once more gives $\mathbf 0$. On the dials $u$, $v$ the plate has the rows $2,1$ and $0,2$. That is a stair of two steps, the one from Chapter 6. The steps of a stair hang on one another, and no blade comes between them.

![Figure 2. Two blocks under the shears. On the left the two arrows have nothing to do with each other, on the right v hands something to u at each beat.](figs/02-en.svg)

::: {.verse}
**The Shears**

| "This plate," said Oliver, "is two,
| It says so twice: a pair."
| He leant, he hung, his face went blue.
| The shears did not much care.
|
| With two and three they gave a snip
| And went through like a breeze.
| No common factor, no hard grip:
| The halves came off with ease.
:::

## Until nothing more can be cut

So one cuts each block between factors that have no common factor. In the end each piece belongs to a power of one single recipe that cannot be split any further. These powers are called the **elementary divisors** of the machine, one for each piece.

Number Eight is the machine with eight dials at the bottom of the Dark Works. Its label from 7.5 has the entries $x$ and $m=x^3(x^2+1)(x^2+x+1)$. The first block is so small that there is nothing to cut. In the second one no two of the three factors have a common factor. So the shears cut twice, and four pieces lie on the bench:

$$x,\qquad x^3,\qquad x^2+1,\qquad x^2+x+1$$

![Figure 3. Number Eight before and after the shears. The block of size 7 falls into pieces of sizes 3, 2 and 2.](figs/03-en.svg)

There are the stairs. The piece $x^3$ has the size 3, and its recipe says that three beats empty it and two do not. That is the stair with three steps for the number $0$. The piece $x$ is the single step. In the block of size 7 the stair had been there all the time, but the dials of that block mix all three pieces.

And this holds in general. A piece with the recipe $(x-\lambda)^k$ is a stair with $k$ steps for the number $\lambda$, and one finds the steps as above: a knock, and then $x-\lambda$ applied again and again. If all pieces have this shape, one gets the Jordan form of Chapter 6 back, by a different way.

## The way back

At six the pattern maker wanted her shelves in order, and the four pieces had to become blocks again. Oliver joined $x$ with $x^2+1$ and $x^2+x+1$, and left $x^3$ as a block of its own. The machine ran, and it was Number Eight. But on the label there would now have been two recipes, with degrees $5$ and $3$, and neither divides the other. Such a list belongs in no drawer.

How must one join them so that each block divides the next? The last block has to be a multiple of all others. So of each kind it needs the largest piece. The block before it takes the second largest of each kind, if there is one, and so on. The pattern maker had a tray for this, with one row for each kind.

| Kind | Last block | Block before it |
|---|---|---|
| $x$ | $x^3$ | $x$ |
| $x^2+1$ | $x^2+1$ | |
| $x^2+x+1$ | $x^2+x+1$ | |
| Product | $m$ | $x$ |

Two pieces of one kind never go into the same block. A block for $x^3\cdot x=x^4$ needs four beats until it is empty. But $x^3$ and $x$ side by side are empty after three.

A second try, with a machine that has five dials and the pieces $(x-2)^2$, $x-2$, $x-3$, $x-3$. The last block gets $(x-2)^2$ and $x-3$, the one before it $x-2$ and $x-3$. So the label is $(x-2)(x-3),\ \ (x-2)^2(x-3)$, with the degrees $2+3=5$. From the label one gets the pieces, and from the pieces the label. So the list of pieces, too, tells exactly which machine it is.

![Figure 4. The tray. Each kind has a row, the largest piece lies on the right, and each column is a block.](figs/04-en.svg)

## What one hears

What are the pieces good for, if the label says the same? From a block of size 7 one could not see what the machine does. From the pieces one can, for each of them runs by itself.

| Piece | What it does | Beats |
|---|---|---|
| $x$ | It is gone at once | 1 |
| $x^3$ | At each beat all goes one step down, then it is gone | 3 |
| $x^2+1$ | A quarter turn, back at the start again and again | 4 |
| $x^2+x+1$ | Three places in a ring | 3 |

For $x^2+1$ divides $x^4-1$, and so four beats leave everything as it was. In the same way $x^2+x+1$ divides $x^3-1$. Four and three first meet at $12$. So without any further calculation Alice could say what Number Eight does to every knock: after three beats the stairs are empty, and from then on everything comes back after $12$ beats. She went down and listened. Oliver counted aloud, and at $12$ he was proud, as though he had done it.

![Figure 5. The four pieces beat by beat. Dark means as at the start, pale means on the way, white means empty. After twelve beats both rings are back together.](figs/05-en.svg)

## What can be cut depends on the pocket

There is a trap in the word "split". Over the real numbers $x^2+1$ cannot be split, for no real number has the square $-1$. Whoever has the number $i$ in the pocket writes $x^2+1=(x-i)(x+i)$, and the shears go through. In the same way $x^2+x+1$ has two complex roots, $\omega$ and $\bar\omega$. Over $\mathbb C$ Number Eight has six pieces, and all of them are stairs, five of them with a single step.

The label, on the other hand, came from tidying with the four tools, and nothing was split there. So the pieces depend on the numbers that one allows. Does the label depend on them too?

![Figure 6. The same machine with two pockets. Over the real numbers it has four pieces, over the complex numbers six.](figs/06-en.svg)

## The road so far

![Figure 7. From the block to the pieces and back again.](figs/07-en.svg)

::: {.verse}
**Twelve Beats**

| In three beats all the steps are gone,
| The stairs lie still and bare.
| The turning dials carry on,
| They never knew the stair.
|
| One pair comes home at every fourth,
| One pair at every third.
| At twelve they both are home at once,
| And that is what she heard.
:::

The pattern maker hung the shears back on the wall, a little higher than before. Alice was still thinking about the number $i$. Abroad, in the land of the complex numbers, one can cut what stays whole at home. And there are more keys abroad, since one can set $i$ on their bits. Could two plates be one machine abroad and two machines at home?

## The mathematical secret

> Let $A$ be a square matrix over a field $F$ with the invariant factors $d_1,\dots,d_s$.
>
> 1. **Cutting.** If $p=q\,r$ and $q$, $r$ have no common factor, then $C(p)$ is similar to the block matrix with the blocks $C(q)$ and $C(r)$. If $q$ is irreducible, $C(q^k)$ cannot be cut into smaller blocks.
> 2. **Elementary divisors.** Write each $d_i$ as a product of powers $q^k$ of different irreducible polynomials with leading coefficient $1$. The list of all these powers, for all $i$, is the list of the elementary divisors. Two matrices are similar over $F$ exactly when they have the same list.
> 3. **Way back.** The product of the highest power of each $q$ is $d_s$, the product of the second highest powers is $d_{s-1}$, and so on.
> 4. **Stairs.** $C\big((x-\lambda)^k\big)$ is similar to the Jordan block with $k$ steps for $\lambda$. If $\chi_A$ is a product of factors $x-\lambda$ over $F$, the elementary divisors give the Jordan form.
>
> **Reason for 1.** Without a common factor there are polynomials $a$, $b$ with $a\,q+b\,r=1$. So $v=a(A)q(A)\,v+b(A)r(A)\,v$. The first part is emptied by $r$, the second one by $q$.

How to read the signs: irreducible means that the polynomial cannot be written as a product of two polynomials of lower degree over $F$. $C(p)$ is the companion matrix of $p$, and $\chi_A$ is the characteristic polynomial. In our small example $q=x-2$, $r=x-3$, $a=1$ and $b=-1$. If one power occurs in two entries $d_i$, it is written twice in the list.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cut | $(x-2)-(x-3)=1$ | Take a knock apart without loss |
| No cut | Oliver on the handle | $(x-2)^2$ is a stair and stays whole |
| Elementary divisors | Four pieces on the bench | Hear what a machine does |
| Way back | The tray, largest piece last | From the pieces to the label |
| Which field | The number $i$ in the pocket | Say over which numbers one cuts |

## Think about it

1. A machine has the pieces $(x-1)^2$, $x-1$, $x-1$ and $x+2$. How many dials does it have, and what is on its label?
2. The label of a machine has the one entry $x^4-1$. Which pieces are there over the real numbers? What do four beats do?
3. Why is there no piece with the recipe $x^2-1$ in any list over the real numbers?

::: {.answers}
**Answers.** 1. $2+1+1+1=5$ dials. The last block takes $(x-1)^2$ and $x+2$, and then $x-1$ is left twice. The label is $x-1,\ x-1,\ (x-1)^2(x+2)$. 2. $x^4-1=(x-1)(x+1)(x^2+1)$, so there are three pieces with these recipes. Four beats leave everything as it was. 3. $x^2-1=(x-1)(x+1)$, and the two factors have nothing in common. So the shears would still cut it.
:::

## History notes

**A name from the gym teacher.** Karl Weierstrass was for many years a teacher at two schools in Prussia. Besides mathematics he had to teach physics, botany, geography, history, German, handwriting and even gymnastics. Later he spoke of the "unending dreariness and boredom" of those years. According to the book of Maxime Bôcher, he was the first to use the term elementary divisor, in German. In English it is found in April 1893, in a paper by J. W. A. Young on groups.

*Source: MacTutor History of Mathematics, "Karl Weierstrass", and J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (E)".*
