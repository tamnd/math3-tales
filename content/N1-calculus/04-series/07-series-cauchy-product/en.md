---
title: A Table without Edges
form: 2
quote: "Oliver is paying for the first row. The first row has no end. Please keep his tea warm."
by: "A note on the kitchen door of Dolsemm"
---

The mayor had ordered a floor of $2$ metres by $2$ metres for the toll house, and he had made it difficult. He wanted the strips of the floor to get narrower: the first $1$ metre wide, the next $\frac12$, then $\frac14$, and so on, in both directions. So the floor consists of slabs, and there is no last one.

Dolsemm asks for $1$ coin for a square metre, and she wants to be paid slab by slab. With a piece of chalk she wrote the prices on the kitchen table. After four columns she came to the edge of the table, but not to the end of the prices. "Begin at the top left," she told Oliver, and she went to put the kettle on.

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

His second plan was to multiply the first strip by the first, the second by the second, the third by the third: $1+\frac14+\frac1{16}+\cdots$. That makes $\frac43$, and not $4$. To show him what was wrong, Alice drew a smaller floor, for $(1+2)(3+4)$. That is $3\cdot7=21$.

| | 3 | 4 |
|---|---:|---:|
| **1** | 3 | 4 |
| **2** | 6 | 8 |

All four fields together make $3+4+6+8=21$. By Oliver's plan one pays only $3+8=11$, the fields on the diagonal. To multiply two sums, each number of the one must meet each number of the other. On the floor of the mayor it is the same.

## Along the slant

Alice laid her ruler on the table at a slant. It went through row $0$ column $2$, row $1$ column $1$, and row $2$ column $0$. "This way each line has an end," she said.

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
| Go by slanted lines, for so
|     Every slab will have its fee.
|
| One, then two, then three, then four:
|     Every line comes to an end.
| Each new line has one slab more,
|     And you know what you must spend.
:::

## Two squares and a triangle

The last column of the list goes up, but does it go to $4$? If you have paid all lines up to number $8$, you have paid a triangle of slabs. In this triangle lies the square of the rows $0$ to $4$ and the columns $0$ to $4$, because $4+4=8$. This square has the side $1+\frac12+\frac14+\frac18+\frac1{16}=\frac{31}{16}$ metres, and so it costs about $3.754$ coins. On the other side the triangle lies in the whole floor, which costs $4$. So the money for the triangle is caught between $3.754$ and $4$. (It is $3.957$.)

![Figure 3. The triangle of the lines 0 to 8 holds the square of 5 rows and 5 columns, and it lies in the whole floor. The slabs are drawn with equal size.](figs/03-en.svg)

Take more lines, and the square in the triangle grows too. Its side goes to $2$, its price goes to $2\cdot2=4$, and so the money for the triangle goes to $4$ too. This works for other lengths as well. If all $a_i$ and $b_k$ are positive and the sums are $A$ and $B$, the Cauchy product has the sum $A\cdot B$.

And if there are minus signs? Then look at what is missing outside the triangle. After line $8$ each missing slab has a row or a column with a number of at least $5$, for $4+4$ is only $8$. On the mayor's floor all rows from number $5$ on are together $\frac1{16}$ metre wide and $2$ metres long, so they cost $\frac18$. The columns from number $5$ on cost $\frac18$ too. So at most $\frac14$ is missing. With more lines these two edges get as narrow as you like.

A minus on some slabs cannot make the missing part larger than the total of the sizes. So if both sums converge absolutely, which means that they converge also without their signs, the missing part goes to $0$ again, and the answer is again $A\cdot B$.

## You have done this before

You have used slanted lines since you learned to multiply. In $23\cdot14$ the digits make a small table with $2$ rows and $2$ columns. Its slanted lines are the hundreds, the tens and the ones: $2\cdot1=2$, then $2\cdot4+3\cdot1=11$, then $3\cdot4=12$. That makes $200+110+12=322$. Tens times ones and ones times tens both give tens, and so they stand on the same line.

Two dice do it too. Write the points of the one at the side and of the other at the top. All throws with the total $7$ lie on one slanted line, and it is the longest: $6$ of the $36$ fields. So $7$ is the most frequent total.

![Figure 4. Left, 23 times 14 with its three slanted lines. Right, the 36 throws of two dice. The total 7 has the longest line.](figs/04-en.svg)

The third example is an old bill. The maker of fireworks had asked for $\frac{10^n}{n!}$ on line $n$. Put any number $x$ in the place of $10$, and call the total $E(x)$:

$$E(x)=1+x+\frac{x^2}{1\cdot2}+\frac{x^3}{1\cdot2\cdot3}+\cdots$$

Alice paid $E(x)$ times $E(y)$ along the slants. Line $1$ is $x+y$. Line $2$ is $\frac{x^2}2+xy+\frac{y^2}2$, and that is $\frac{(x+y)^2}2$. Line $3$ is $\frac{x^3}6+\frac{x^2y}2+\frac{xy^2}2+\frac{y^3}6$, and that is $\frac{(x+y)^3}6$. These are the terms of the series for $x+y$. That it goes on like this on each line is the binomial theorem, and here we take it on trust. So $E(x)\cdot E(y)=E(x+y)$. For example $E(1)=2.718\ldots$, and its square $7.389\ldots$ is $E(2)$. A later chapter will use this $E$ for things that grow: to grow for $x$ years and then for $y$ years is to grow for $x+y$ years.

## The floor that does not work

Oliver now wanted to know when it goes wrong. He took strips of the widths $1,\frac1{\sqrt2},\frac1{\sqrt3},\frac1{2},\ldots$ and gave them plus and minus in turn:

$$1-\frac1{\sqrt2}+\frac1{\sqrt3}-\frac1{\sqrt4}+\cdots$$

A strip with a minus is as wide as before. The sign only says who pays: for a slab with a minus Dolsemm pays Oliver. This sum exists. It is a gate that swings to and fro, a little less each time, and it comes to rest at about $0.605$. But it does not converge absolutely, for $\frac1{\sqrt n}$ is at least $\frac1n$, and $1+\frac12+\frac13+\cdots$ passes each number.

Now multiply it by itself along the slants. The rows $0,2,4,\ldots$ have a plus, the rows $1,3,5,\ldots$ a minus, and so have the columns. Minus times minus is plus. So a slab has a plus if row and column are both even or both odd, and then its line has an even number. On the lines with odd numbers all slabs have a minus. So on one line nothing cancels.

And the lines are not small. Line $n$ has $n+1$ slabs, and no side is shorter than $\frac1{\sqrt{n+1}}$, so each slab is at least $\frac1{n+1}$. Together they make at least $1$.

![Figure 5. The sizes of the lines 0 to 12. On the floor of the mayor they go to 0. On the floor of Oliver they never fall below 1.](figs/05-en.svg)

The lines are about $1$, $1.414$, $1.655$, $1.816$ in size, with plus and minus in turn. Items that do not go to $0$ have no sum. So here the two sums can be multiplied as numbers, but not along the slants. How much is needed? It is enough if one of the two sums converges absolutely and the other one just converges. Mertens proved this, and here we take it on trust.

## The road so far

![Figure 6. How to multiply two sums without an end.](figs/06-en.svg)

::: {.verse}
**One of the Two**

| Take the column and the row,
|     Add the numbers: that's the line.
| Row four, column five will go
|     With nine others to line nine.
|
| Both bills have a sum, and one
|     Has one with its signs away:
| Then the slanted lines will run
|     To the product, as they pay.
:::

Oliver paid line after line, and after line $5$ only $\frac14$ of a coin was missing. Dolsemm let him off the rest of the endless work and took the last quarter at once. His tea was cold, but there was a cake. She pushed her books aside to make room, and one of them slid out over the edge of the table and did not fall. They all looked at it. How far can a pile of books hang out over an edge, if each one lies loose on the next?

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

**Sums on sticks.** In 1617 the Scot John Napier published the book Rabdologia. In it he explained a set of rods with which one can multiply by adding only. On each rod stand the multiples of one digit. Each square is cut by a diagonal, with the tens above it and the ones below it. If you lay the rods side by side, you add along the slanted lines. William Leybourne translated the title in 1667 as "speaking rods". This was a mistake: he took a Greek word for "collection" to be the word for "word".

*Source: "Napier's rods", MacTutor, University of St Andrews.*
