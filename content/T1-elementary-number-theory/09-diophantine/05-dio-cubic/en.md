---
title: A Square, a Two and a Cube
form: 2
quote: "Everybody admires the cube. Nobody asks after the one in the middle."
by: "The block in the middle"
---

Nobody can chase a cube across a table, and Euclid the cat did not try. He sat down beside the blocks and washed a paw. So Oliver had to look for the next one himself. He had a square of twenty-five blocks, and with two more it had become a cube of twenty-seven. Now he took the cube of four apart, put two blocks aside and tried to lay the other sixty-two as a square. He built the cube of five, of six, of seven. After the cube of ten there were no blocks left in the house, and there was no cat either. (He was found inside, asleep. It had been a rather roomy cube of ten.)

Is there another square that becomes a cube with two blocks more, or is this the only one?

## The long search

Call the side of the square $y$ and the side of the cube $x$. Then we are looking for whole numbers with

$$y^2+2=x^3.$$

Alice wrote down how near Oliver had come.

![Figure 1. A square of 25 blocks and 2 blocks more make a cube of 27.](figs/01-en.svg)

| Side of the cube | Cube without 2 blocks | Nearest square | What is wrong |
|---:|---:|---:|---|
| 2 | 6 | 4 | 2 too many |
| 3 | 25 | 25 | nothing |
| 4 | 62 | 64 | 2 too few |
| 5 | 123 | 121 | 2 too many |
| 6 | 214 | 225 | 11 too few |
| 7 | 341 | 324 | 17 too many |
| 8 | 510 | 529 | 19 too few |
| 9 | 727 | 729 | 2 too few |
| 10 | 998 | 1024 | 26 too few |

The misses jump about. At side nine it was a matter of two blocks once more. But large squares stand far apart. From $1000^2$ to $1001^2$ there are $2001$ steps, so a hit becomes rare. Oliver concluded that ten cubes were enough. We let a computer go on to cubes of side $10\,000$, and it found nothing either. So the matter seemed settled.

It is not. Turn the question round a little. This time the blocks are added to the cube, and there are seventeen of them: when is $x^3+17$ a square? (Here $x$ may also be negative.) The search finds $x=-2,-1,2,4,8,43,52$. Then comes nothing at a hundred, nothing at a thousand, nothing at five thousand. And then:

$$5234^3+17=378661^2$$

Whoever stopped at five thousand was sure, and wrong. A search can find an answer. That there is none behind the last number tried, it can never say. For this we need a reason.

![Figure 2. The sides x for which x³ + 17 is a square. Seven answers stand close together at the left end, and the eighth is far away. It is known that there is no ninth, but the proof is too hard for this tale.](figs/02-en.svg)

## A number that did not exist

If something multiplies to a cube, that is a strong hint, as we shall see. But $y^2+2$ is a sum. With ordinary numbers it does not fall into two factors with $y$ in them. So Professor Abel took a new number into the house. It is written $\sqrt{-2}$, and only one thing is asked of it: its square is $-2$. Everything else is done as usual. The new numbers have the form $a+b\sqrt{-2}$, where $a$ and $b$ are whole numbers, for example

$$(1+\sqrt{-2})^2=1+2\sqrt{-2}-2=-1+2\sqrt{-2}.$$

And now the sum does fall into two factors, for the middle parts cancel:

$$(y+\sqrt{-2})(y-\sqrt{-2})=y^2+2=x^3$$

We also need a size for the new numbers. The **norm** of $a+b\sqrt{-2}$ is the ordinary number $a^2+2b^2$. It has one good habit: the norm of a product is the product of the norms. (The norm is the number times its twin $a-b\sqrt{-2}$, and the twin of a product is the product of the twins.) So $1+\sqrt{-2}$ has norm $3$, and its square has norm $1+2\cdot4=9$.

## Why each factor is a cube

Look at an ordinary cube, $216=6^3$. Each of its primes comes three times: $2,2,2,3,3,3$. Now share these six primes between two baskets, so that the two baskets have no prime in common. Then all the twos must go into one basket and all the threes into one. In each basket the primes come in threes, so each basket is a cube by itself: $8\cdot27$. With common primes it can go wrong. $8=4\cdot2$ is a cube, and neither $4$ nor $2$ is one.

![Figure 3. The primes of 216 in two baskets. If the baskets have no prime in common, each of them holds a cube. The cube 8 shows how it fails when they share a prime.](figs/03-en.svg)

Do our two factors $y+\sqrt{-2}$ and $y-\sqrt{-2}$ have a common divisor? First, $y$ is odd. For if $y$ were even, $y^2+2$ would leave $2$ when divided by $4$, and an even cube leaves $0$. Now a common divisor also divides the difference $2\sqrt{-2}$, which has norm $8$. So its norm divides $8$. It also divides the norm of the first factor, $y^2+2$, and that is odd. What remains is norm $1$, and only $1$ and $-1$ have it. So nothing is shared, and each factor must be a cube. (A factor $-1$ does no harm, for $-1$ is itself the cube of $-1$.)

$$y+\sqrt{-2}=(a+b\sqrt{-2})^3$$

Take the smallest try, $a=b=1$. We have its square already. Once more times $1+\sqrt{-2}$, and out comes $-5+\sqrt{-2}$. Its norm is $25+2=27$. There is Oliver's cube! The number $1+\sqrt{-2}$ has norm $3$, and three of them multiplied have the norm $3\cdot3\cdot3=27$.

And are there others? Multiply out in general, first the square:

$$(a+b\sqrt{-2})^2=(a^2-2b^2)+2ab\sqrt{-2}$$

Now once more times $a+b\sqrt{-2}$. Before the root we get $(a^2-2b^2)\cdot b$ and $2ab\cdot a$, together $3a^2b-2b^3$. Without a root we get $(a^2-2b^2)\cdot a$ and $2ab\cdot b\cdot(-2)$, together $a^3-6ab^2$. So

$$(a+b\sqrt{-2})^3=(a^3-6ab^2)+(3a^2b-2b^3)\sqrt{-2}.$$

This has to be $y+\sqrt{-2}$, with exactly one $\sqrt{-2}$. So $y=a^3-6ab^2$ and $3a^2b-2b^3=1$, or

$$b\,(3a^2-2b^2)=1.$$

A product of two whole numbers is $1$ only if both are $1$ or both are $-1$. With $b=1$ we need $3a^2=3$, so $a=1$ or $a=-1$. With $b=-1$ we need $3a^2=1$, and that is impossible. So there are two choices. They give $y=1-6=-5$ and $y=-1+6=5$, and $x$ is $3$ both times. No search to the end of all numbers is needed. The endless question has shrunk to a product that is one.

![Figure 4. The number b(3a² − 2b²) for small a and b. It must be 1, and this happens only twice.](figs/04-en.svg)

::: {.verse}
**Oliver Builds**

| He built with four. It would not do.
| The square of eight was short by two.
| He built with five, and on the floor
| He had a square, and two blocks more.
| He built with ten. It took till night,
| And Euclid had been lost from sight.
| "Where is the cat?" The cubes were dumb,
| But one of them began to hum.
:::

## The step that nobody may skip

One sentence above was too quick. "All the twos must go into one basket" is safe if a number falls into primes in one way only. For ordinary numbers this is true. But who has promised it for the new ones?

Try the same with $26$ blocks instead of two, $y^2+26=x^3$, and with $\sqrt{-26}$. The method runs through without a complaint. From $b(3a^2-26b^2)=1$ it finds $b=1$ and $a=3$ or $a=-3$, and so $y=207$ and $x=35$. That is correct, $207^2+26=35^3$. But a child can see one more: $1+26=27$. The method has overlooked the smallest answer! Why? Look at the two ways to split $27$:

$$27=3\cdot3\cdot3=(1+\sqrt{-26})(1-\sqrt{-26})$$

None of these pieces can be split further. (Such a part would have norm $3$ or $9$. No number here has norm $3$, and only $3$ and $-3$ have norm $9$, and they do not divide $1+\sqrt{-26}$.) So the baskets are different from the ones we know, and $1+\sqrt{-26}$ is no cube although nothing is shared.

And with $\sqrt{-2}$? There it is safe, and the reason can be drawn. Put the numbers $a+b\sqrt{-2}$ on a grid, $a$ to the right and $b$ up, with rows at the distance $\sqrt2$. When you divide one number by another, the result falls somewhere into the grid. Take the nearest grid point as the quotient. If it is always less than $1$ away, the remainder is smaller than the divisor. Then one can divide again and again, as Euclid did with ordinary numbers (the Greek, not the cat), down to the greatest common divisor. From this it follows that a prime which divides a product divides one of its factors, and then there is one splitting only. The worst place is the middle of a box, half a step to the right and half a row up. Its distance has the square $\frac14+2\cdot\frac14=\frac34$, less than $1$. With $\sqrt{-26}$ the same place has the square $\frac14+26\cdot\frac14=\frac{27}4$, much too far.

![Figure 5. A box of the grid for √−2 and one for √−26. Around each grid point is a circle of radius 1. On the left the circles cover the box, on the right a large part stays free.](figs/05-en.svg)

## Sometimes no new number is needed

Hollakarr, who was watching, wanted to know about a cube and seven blocks more: $y^2=x^3+7$. Here $8,15,34,71,132$ come out, and no square. This time ordinary remainders are enough. If $x$ is even, $y^2$ leaves $7$ when divided by $8$, but squares leave only $0$, $1$ or $4$. So $x$ is odd. Now add $1$ on both sides, for $x^3+8$ falls into two factors:

$$y^2+1=(x+2)(x^2-2x+4)$$

| $x$ | $y^2+1$ would be | A prime that leaves 3 when divided by 4 |
|---:|---|---|
| $3$ | $5\cdot7$ | $7$ |
| $5$ | $7\cdot19$ | $19$ |
| $7$ | $9\cdot39$ | $3$, from $39=3\cdot13$ |
| $9$ | $11\cdot67$ | $67$ |

The second factor is $(x-1)^2+3$, and since $x$ is odd it leaves $3$ when divided by $4$. If all its primes left $1$, the product would leave $1$ too. So one of them leaves $3$. But such a prime never divides a number $y^2+1$. (Squares never leave $6$ when divided by $7$, never $10$ when divided by $11$, and so it goes for each prime of this kind. That is an old theorem about squares, and we use it here.) So there is no answer, however far you search.

If we count only the remainders by a prime, the same equation has plenty of answers. By $11$, for example, $x=2$ and $y=2$ will do, since $4$ and $15$ leave the same.

## What is known

Louis Mordell proved that $y^2=x^3+k$ has only finitely many whole answers for each $k$ except $0$. So the list always ends, but the theorem alone does not tell us where.

One last pair. $8$ and $9$ are neighbours, and both are powers, $2^3$ and $3^2$. Is there a second pair like that? Eugène Catalan said no in 1844, and could not prove it. It stayed a guess until 2002, when Preda Mihăilescu proved it.

![Figure 6. All squares, cubes and higher powers up to 150. The neighbours 8 and 9 stand side by side, and 25 and 27 have one number between them.](figs/06-en.svg)

## The road so far

![Figure 7. From the sum to the product, and from the product to one small equation.](figs/07-en.svg)

The blocks went back into their box. Nine sat on each layer, and one in the middle that nobody had seen all evening.

::: {.verse}
**The New Ones at School**

| The numbers with roots came to school for the day,
| And all of them promised to split in one way.
| The root of less two kept its word like a friend:
| One number, one splitting, right through to the end.
| But twenty-six came with its hat in its hand
| And took twenty-seven apart on demand:
| In three equal threes, or in two, and this pair
| Has nothing to do with the threes that are there.
| So ask a new number, before you rely,
| "How many ways, please?" And then ask it why.
:::

Hollakarr put her pencils back behind her ears. Each box for her barn was a cube of one metre, she said, and she liked to stack them as large cubes. Two squares together can make a square, every rope with twelve knots knows that. Then two cubes should be able to make a cube. Or not?

## The mathematical secret

> **Two blocks.** The only integer solutions of $y^2+2=x^3$ are $x=3$ with $y=5$ or $y=-5$.
>
> **Why.** The numbers $a+b\sqrt{-2}$ with integers $a,b$ have the **norm** $a^2+2b^2$, division with remainder, and therefore **unique factorization**. The factors $y+\sqrt{-2}$ and $y-\sqrt{-2}$ have no common divisor except $1$ and $-1$, so each of them is a cube.
>
> **Seven blocks.** $y^2=x^3+7$ has no integer solution.
>
> **Mordell's theorem.** For each integer $k\neq0$ the equation $y^2=x^3+k$ has only finitely many integer solutions.
>
> **Catalan's conjecture, now Mihăilescu's theorem.** For integers $x,y\geq1$ and $p,q\geq2$ the equation $x^p-y^q=1$ has only the solution $3^2-2^3=1$.

How to read the signs: $\sqrt{-2}$ is a number whose square is $-2$, and $k\neq0$ means that $k$ is not $0$. *Unique factorization* means that a number splits into primes in one way only, if we do not count the order and factors $-1$. The last two theorems are not proved here. We take them from the handbook.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Search | A cat lost among cubes | Find answers, but never prove that there are no more |
| $\sqrt{-2}$ | A guest with one condition | Turn a sum into a product |
| Norm | A measure for the new numbers | See what can divide what |
| Cubes in baskets | Primes in threes | Two factors, nothing shared: each is a cube |
| Unique factorization | $27$ in two ways with $\sqrt{-26}$ | Check it before you use it |
| Remainders first | $y^2=x^3+7$ | Sometimes a small test is enough |

## Think about it

1. Oliver puts $1$ and $3$ into the box for $a$ and $b$. What stands before $\sqrt{-2}$ in $(1+3\sqrt{-2})^3$? Can it be a $y+\sqrt{-2}$?
2. In the proof for two blocks, where did we use that $y$ is odd?
3. Someone has tried all $x$ up to a million for $y^2=x^3+6$ and found nothing. What does he know, and what does he not know?

::: {.answers}
**Answers.** 1. $b(3a^2-2b^2)=3(3-18)=-45$. No, for before $\sqrt{-2}$ there must be exactly $1$. 2. For the common divisor. Its norm divides $8$ and also $y^2+2$. Only because $y^2+2$ is odd does norm $1$ remain. 3. He knows that there is no answer up to a million. About larger numbers he knows nothing from his search. Only Mordell's theorem tells him that there are not endlessly many.
:::

## History notes

**A challenge without a proof.** Pierre de Fermat, a lawyer from Toulouse, set two problems to the mathematicians of Britain in the seventeenth century: a square and $2$ that make a cube, and a square and $4$ that make a cube. He said that he could solve them by infinite descent, and gave no details. The way through new numbers like $a+b\sqrt{-2}$ goes back to an idea of Leonhard Euler. So the find that Oliver made with blocks after supper was once a challenge from one country to another.

*Source: K. Conrad, "Examples of Mordell's equation", University of Connecticut; MacTutor History of Mathematics, "Fermat's last theorem", University of St Andrews.*

**A modest letter.** The guess about $8$ and $9$ was printed in the journal of August Crelle in 1844. Catalan asked the editor to announce a theorem that he believed true, "although I have not yet succeeded in completely proving it; perhaps others will be more successful." They were, but it took them more than a century and a half. Mihăilescu's proof appeared in 2004 in the same journal. A guess and its proof thus stand in one row on the shelf, with some five hundred volumes between them.

*Source: MacTutor History of Mathematics, "Eugène Charles Catalan"; P. Mihăilescu, "Primary cyclotomic units and a proof of Catalan's conjecture", Journal für die reine und angewandte Mathematik 572 (2004).*

**Seven more, and a coin.** The standard for the signatures of Bitcoin describes its points in one line: they lie on the curve with the equation $y^2=x^3+7$ over the integers modulo $p$. The prime $p$ is $2^{256}-2^{32}-977$. In whole numbers the curve has no point at all, as we have shown for Hollakarr. In remainders it has so many that nobody could ever write them all down.

*Source: Bitcoin Improvement Proposal 340, "Schnorr Signatures for secp256k1"; Certicom Research, "SEC 2: Recommended Elliptic Curve Domain Parameters", version 2.0, 2010.*
