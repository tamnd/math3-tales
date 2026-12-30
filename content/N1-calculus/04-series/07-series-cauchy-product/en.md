---
title: A Table without Edges
form: 2
quote: "Oliver is paying for the first row. The first row has no end. Please keep his tea warm."
by: "A note on the kitchen door of Dolsemm"
---

The mayor had ordered a floor of $2$ metres by $2$ metres for the toll house, and he had made it difficult. He wanted the strips of the floor to get narrower: the first $1$ metre wide, the next $\frac12$, then $\frac14$, and so on, in both directions. So the floor consists of slabs, and there is no last one.

Dolsemm asks for $1$ coin for a square metre, and she wants to be paid slab by slab. With a piece of chalk she wrote the prices on the kitchen table, but after four columns the table had an edge and the prices had none. "Begin at the top left," she told Oliver, and she went to put the kettle on.

![Figure 1. The floor. The strips are 1, 1/2, 1/4, ... metre wide in both directions. Each slab costs as many coins as it has square metres.](figs/01-en.svg)

The whole floor has $4$ square metres. But in which order must one pay, so that each slab has its turn and the money comes to $4$ coins?

## Not back for tea

Number the strips from $0$. Strip number $i$ is $\frac1{2^i}$ metre wide. The slab in row $i$ and column $k$ then has the price $\frac1{2^i}\cdot\frac1{2^k}$.

| | Column 0 | Column 1 | Column 2 | Column 3 |
|---|---:|---:|---:|---:|
| Row 0 | 1 | 1/2 | 1/4 | 1/8 |
| Row 1 | 1/2 | 1/4 | 1/8 | 1/16 |
| Row 2 | 1/4 | 1/8 | 1/16 | 1/32 |
| Row 3 | 1/8 | 1/16 | 1/32 | 1/64 |

Oliver began with row $0$, as one reads a page. He paid $1$, $\frac12$, $\frac14$, $\frac18$. The money for this row comes nearer and nearer to $2$ coins, but the row has no last slab. He never comes to row $1$. The tea got cold, and most of the floor was still not paid.

His second plan was shorter. He multiplied the first by the first, the second by the second, the third by the third: $1+\frac14+\frac1{16}+\cdots$. That makes $\frac43$, and not $4$. Alice showed him on the table what he had paid: only the slabs on the stair that goes down from the corner. To multiply two sums, each number of the one must meet each number of the other. This is true for $(1+2)(3+4)$, and it is true here.

## Along the slant

Alice laid her ruler on the table, not straight but slanted. It went through row $0$ column $2$, row $1$ column $1$, and row $2$ column $0$. "This way each line has an end," she said.

On such a line the number of the row and the number of the column always have the same sum, here $0+2=1+1=2+0=2$. So call it line number $2$. It has three slabs, line number $3$ has four, and line number $n$ has $n+1$. No line is endless. And no slab is forgotten: the slab in row $20$ and column $30$ has its turn on line $50$, once and never again.

![Figure 2. The slanted lines. On line n the number of the row and the number of the column add up to n. Each line has an end.](figs/02-en.svg)

| Line | Slabs | Price of the line | Paid in all |
|---:|---|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 1/2 + 1/2 | 1 | 2 |
| 2 | 1/4 + 1/4 + 1/4 | 3/4 | 2.75 |
| 3 | 4 times 1/8 | 1/2 | 3.25 |
| 4 | 5 times 1/16 | 5/16 | 3.5625 |
| 5 | 6 times 1/32 | 3/16 | 3.75 |

Now the same with letters. Let the one sum be $a_0+a_1+a_2+\cdots$ and the other $b_0+b_1+b_2+\cdots$. The price of line $n$ is

$$c_n=a_0b_n+a_1b_{n-1}+a_2b_{n-2}+\cdots+a_nb_0.$$

The new series $c_0+c_1+c_2+\cdots$ is called the **Cauchy product** of the two.

::: {.verse}
**The Slanted Way**

| Go along the first straight row:
|     You will not be back for tea.
| Take the slanted lines, and so
|     Every slab is paid, you see.
|
| One, and two, and three, and four:
|     Every line will have an end.
| Each has one slab more, no more,
|     And the last one is your friend.
:::

## Two squares and a triangle

The last column of the list goes up, but does it go to $4$? Who has paid all lines up to number $8$ has paid a triangle of slabs. In this triangle lies the square of the rows $0$ to $4$ and the columns $0$ to $4$, because $4+4=8$. This square has the side $1+\frac12+\frac14+\frac18+\frac1{16}=\frac{31}{16}$ metres, and so it costs about $3.754$ coins. On the other side the triangle lies in the whole floor, which costs $4$. So the money for the triangle is caught between $3.754$ and $4$. (It is $3.957$.)

![Figure 3. The triangle of the lines 0 to 8 holds the square of 5 rows and 5 columns, and it lies in the whole floor. The slabs are drawn with equal size.](figs/03-en.svg)

Take more lines, and the square in the triangle grows too. Its side goes to $2$, its price goes to $2\cdot2=4$, and the triangle between them has no choice. This is the whole reason, and it needs no special numbers. If all $a_i$ and $b_k$ are positive and the sums are $A$ and $B$, the Cauchy product has the sum $A\cdot B$.

And if there are minus signs? Then look at what is still missing outside the triangle. Each missing slab has a row or a column with a high number. If both sums converge absolutely, which means that they converge also without their signs, then all these missing slabs together come to as little as you like, even if none of them helps to cancel another. So the answer is again $A\cdot B$.

## You have done this before

You have used slanted lines since you learned to multiply. In $23\cdot14$ the digits make a small table with $2$ rows and $2$ columns. Its slanted lines are the hundreds, the tens and the ones: $2\cdot1=2$, then $2\cdot4+3\cdot1=11$, then $3\cdot4=12$. That makes $200+110+12=322$. The tens are a line because tens times ones and ones times tens are the same kind of thing.

Two dice do it too. Write the points of the one at the side and of the other at the top. All throws with the total $7$ lie on one slanted line, and it is the longest: $6$ of the $36$ fields. So $7$ is the most frequent total.

![Figure 4. Left, 23 times 14 with its three slanted lines. Right, the 36 throws of two dice. The total 7 has the longest line.](figs/04-en.svg)

And there is a series that is made for it. Let

$$E(x)=1+x+\frac{x^2}{1\cdot2}+\frac{x^3}{1\cdot2\cdot3}+\cdots$$

Multiply $E(x)$ by $E(y)$. Line $1$ is $x+y$. Line $2$ is $\frac{x^2}2+xy+\frac{y^2}2$, and that is $\frac{(x+y)^2}2$. It goes on like this, and each line is just the next term of the series for $x+y$. So $E(x)\cdot E(y)=E(x+y)$. For example $E(1)=2.718\ldots$, and its square $7.389\ldots$ is $E(2)$. A later chapter will show what this $E$ is good for: it is the law of money at interest, if the interest is added at every moment. To grow for $x$ years and then for $y$ years is to grow for $x+y$ years.

## The floor that does not work

Oliver now wanted to know when it goes wrong. He took strips of $1,\frac1{\sqrt2},\frac1{\sqrt3},\frac1{2},\ldots$ with plus and minus in turn:

$$1-\frac1{\sqrt2}+\frac1{\sqrt3}-\frac1{\sqrt4}+\cdots$$

This sum exists. It is a gate that swings to and fro, a little less each time, and it comes to rest at about $0.605$. But without the signs it grows beyond each number, so it does not converge absolutely. Now multiply it by itself along the slants. On line $n$ all slabs have the same sign. There are $n+1$ of them, and no side is shorter than $\frac1{\sqrt{n+1}}$, so each slab is at least $\frac1{n+1}$. So the whole line is at least $1$.

![Figure 5. The sizes of the lines 0 to 12. On the floor of the mayor they go to 0. On the floor of Oliver they never fall below 1.](figs/05-en.svg)

The lines are about $1$, $1.414$, $1.655$, $1.816$ in size, with plus and minus in turn. Items that do not go to $0$ have no sum. So here the two sums can be multiplied as numbers, but not along the slants. How much is needed? It is enough if one of the two sums converges absolutely and the other one just converges. Mertens proved this, and here we take it on trust.

## The road so far

![Figure 6. How to multiply two sums without an end.](figs/06-en.svg)

::: {.verse}
**One of the Two**

| Count the column, count the row,
|     Add the two: that is the line.
| Each slab has one place to go,
|     Nought and two, and five and nine.
|
| Let one bill at least be tame,
|     With its signs all put away:
| Then the product is the same
|     As the sum the slants will pay.
:::

Oliver paid line after line, and after line $5$ only $\frac14$ of a coin was missing. Dolsemm let him off the rest of the endless work and took the four coins at once. His tea was cold, but there was a cake. She pushed her books aside to make room, and one of them slid out over the edge of the table and did not fall. They all looked at it. How far can a pile of books hang out over an edge, if each one lies loose on the next?

## The mathematical secret

> Let $\sum a_n=A$ and $\sum b_n=B$ converge absolutely, and let
>
> $$c_n=\sum_{k=0}^n a_kb_{n-k}.$$
>
> Then $\sum c_n$ converges absolutely, and its sum is $A\cdot B$.

All sums start at number $0$. In $c_n$ the letter $k$ runs from $0$ to $n$. It is the number of the row, and $n-k$ is the number of the column. The theorem of Mertens asks for less: one series must converge absolutely, and the other must converge. Then $\sum c_n$ still has the sum $A\cdot B$, but it need not converge absolutely.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Each with each | A floor with slabs in both directions | Multiply two sums |
| Cauchy product | Slanted lines, each with an end | Pay for an endless floor in a real order |
| The squeeze | A square in a triangle in the floor | See why the total is $A\cdot B$ |
| $E(x)E(y)=E(x+y)$ | Grow for $x$ years, then for $y$ years | Growth, and later the number $e$ |
| When it fails | Lines that never fall below $1$ | Check that one sum converges absolutely |

## Think about it

1. What does line number $6$ of the mayor's floor cost, and how much has been paid after it?
2. Another floor has the lengths $1,\frac12,\frac14,\ldots$ and the widths $1,\frac13,\frac19,\ldots$. How large is it? What do the lines $0$, $1$ and $2$ cost?
3. For a number $x$ between $0$ and $1$ one knows $1+x+x^2+\cdots=\frac1{1-x}$. Multiply this series by itself along the slants. What do you get for $1+2x+3x^2+4x^3+\cdots$, and how much is it for $x=\frac13$?

::: {.answers}
**Answers.** 1. Seven slabs of $\frac1{64}$, so $\frac7{64}$ of a coin. After line $5$ it was $3.75$, and now it is $3.75+\frac7{64}$, about $3.859$. 2. The length is $2$ and the width is $\frac32$, so the floor has $3$ square metres. The lines cost $1$, then $\frac13+\frac12=\frac56$, then $\frac19+\frac16+\frac14=\frac{19}{36}$. 3. On line $n$ stand $n+1$ slabs, and each is $x^n$. So the sum is $\frac1{(1-x)^2}$. For $x=\frac13$ this is $\frac94$.
:::

## History notes

**Sums on sticks.** In 1617 the Scot John Napier published the book Rabdologia. In it he explained a set of rods with which one can multiply by adding only. On each rod stand the multiples of one digit. Each square is cut by a diagonal, with the tens above it and the ones below it. If you lay the rods side by side, you add along the slanted lines. William Leybourne translated the title in 1667 as "speaking rods". This was a mistake: he took a Greek word for "collection" to be the word for "word". But the rods do say something. They say that a product is added along the slant.

*Source: "Napier's rods", MacTutor, University of St Andrews.*
