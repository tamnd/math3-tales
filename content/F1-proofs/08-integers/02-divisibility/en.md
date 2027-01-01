---
title: What Goes In without a Rest
form: 2
quote: "Rod 7 begs to say that it is not difficult. It is particular."
by: "A label on the rack in the shed"
---

The rods on the rack in the mason's shed have characters. Rod 1 gets on with everybody. Rod 2 is good company for every second stone. Rod 5 is choosy, and rod 7 is choosier still. Each rod is as many fingers long as its number says, and it is used in one way only: it is laid along a stone, end to end, again and again. If it comes out exactly at the end of the stone, the mason nods. If not, he hangs it up.

Alice had put a stone of $24$ fingers and a stone of $36$ fingers on the grass. In the evening the two were to lie in the wall as one row of $60$ fingers. She had tried eight rods on the first stone and eight on the second, and her knees were green. Now the same was waiting for her with the row.

Must she really crawl along the row again, or do the two stones already know the answer?

## A rod and a stone

First a small stone of $12$ fingers. Rod 3 fits, because it ends at $3$, $6$, $9$ and $12$. That is four times, and $12=3\cdot4$. Rod 5 ends at $5$ and $10$, and then it sticks out. For rod 5 to fit, there would have to be a whole number between $2$ and $3$, and we know from 8.1 that there is none.

![Figure 1. Seven rods beside a stone of 12 fingers. Only rod 5 leaves a gap at the end.](figs/01-en.svg)

If $a$ fits into $b$ without a rest, one says that **$a$ divides $b$**, or that $a$ is a **divisor** of $b$ and that $b$ is a **multiple** of $a$. All this means one thing: $b=a\cdot k$ for some integer $k$. The $k$ says how many times the rod was laid down.

One writes $3\mid12$, and with a stroke through it $5\nmid12$. The sign looks a little like a fraction, but it is not one. $\frac{12}3$ is a number, namely $4$. But $3\mid12$ is a sentence, namely "$3$ divides $12$", and a sentence can only be true or false. Whoever writes $3\mid12=4$ has said that a sentence is equal to four.

## The lightest rod in the shed

Oliver found the rods heavy, and in the lunch break he made one of his own. It had the length $0$.

::: {.verse}
**The Lightest Rod**

| I've fashioned a rod that has no length at all.
| It never gets stuck in the door or the hall.
| I laid it ten times, and I laid it some more,
| And still I was standing where I'd stood before.
:::

Into which stones does rod 0 fit? $0\cdot k$ is $0$, whatever $k$ may be. So it fits only into a stone of length $0$. The other way round everything is easy. Each rod fits into the stone of length $0$, since you lay it down zero times and are finished: $0=a\cdot0$. So each number divides $0$, but $0$ divides only $0$.

![Figure 2. Rod 0 is laid down again and again and does not leave its place.](figs/02-en.svg)

A divisor may also be below $0$, though no rod has such a length. Here only the equation counts: $12=(-3)\cdot(-4)$, so $-3$ divides $12$. If $3$ divides a number, so does $-3$, and nobody needs to look for it separately.

And rods that are too long can stay on the rack. If the stone is not of length $0$ and the rod fits, the rod goes in at least once. So it is not longer than the stone. For the stone of $12$ fingers it is therefore enough to test rods $1$ to $12$. Its positive divisors are $1,2,3,4,6$ and $12$, and there cannot be any others.

## Two stones in a row

Back to the grass. The columns for the two stones are what Alice had found on her knees. The last two columns were filled in later. The last one is for what the long stone has more than the short one.

| Rod | Stone of $24$ | Stone of $36$ | Row of $60$ | Difference $12$ |
|---:|:---:|:---:|:---:|:---:|
| $2$ | fits | fits | fits | fits |
| $3$ | fits | fits | fits | fits |
| $4$ | fits | fits | fits | fits |
| $5$ | no | no | **fits** | no |
| $6$ | fits | fits | fits | fits |
| $8$ | fits | no | no | no |
| $9$ | no | fits | no | no |
| $12$ | fits | fits | fits | fits |

Each rod that fits into both stones also fits into the row and into the difference. Is that luck? Eight rods are not all rods, and a table of eight lines proves nothing about the ninth. But look at rod 6. It goes into the short stone $4$ times and into the long one $6$ times. If they lie in a row, it simply goes on where it has stopped, and in the end it has been laid down $4+6=10$ times:

$$24+36=6\cdot4+6\cdot6=6\cdot(4+6)$$

This is Rule 3 from the board, read from right to left. For the difference you take the four away again: $36-24=6\cdot(6-4)$.

![Figure 3. Rod 6 fits into both stones. At the joint it has just come to an end, so it can go on along the row.](figs/03-en.svg)

The six was not needed for this. Let $a$ be any rod with $b=a\cdot k$ and $c=a\cdot m$. Then

$$b+c=a\cdot(k+m),\qquad b-c=a\cdot(k-m),$$

and $k+m$ and $k-m$ are whole numbers again. **What divides two numbers divides their sum and their difference.** One can even take several stones of each kind. In $5$ short stones and $3$ long ones, each rod goes in that goes into one of each, because $5b+3c=a\cdot(5k+3m)$.

## The rod that tells a lie

And rod 5? It fits into the row, but into neither of the stones. Oliver had a proof that this is impossible.

| Line | What Oliver wrote |
|---|---|
| 1 | $5$ divides $24+36$. |
| 2 | So $24+36=5\cdot12$. |
| 3 | So $24=5\cdot k$ and $36=5\cdot m$ with two whole numbers $k$ and $m$, and $k+m=12$. |
| 4 | So $5$ divides $24$, and $5$ divides $36$. |

The table says that line 4 is false, so there must be a hole above it. Lines 1 and 2 are right. It is line 3. It assumes that rod 5 comes to an end at the joint, and nobody has promised that. It ends at $20$ and at $25$, and it lies across the joint at $24$. Four of its fingers are in the short stone, and one is in the long stone.

![Figure 4. Rod 5 fits into the row of 60, but it lies across the joint. In neither stone does it come out at the end.](figs/04-en.svg)

So the sentence may only be read in one direction. From the two stones you can go to the row, but not from the row to the stones.

The two stones can also tell you that a rod does **not** fit into the row. Rod 8 fits into the short stone but not into the long one. Could it fit into the row all the same? If it did, it would fit into $60$ and into $24$, and so into their difference. But that is $36$, and there it does not fit. So **a rod that fits into one stone and not into the other never fits into the row**. In the column for the row, seven of the eight lines therefore follow from the two columns before it. Rod 5 fits into neither stone. Then nothing follows for the row, and only for this rod did Alice have to crawl.

## What it saves

Does $7$ go into $749$? Nobody has to crawl along $749$ fingers. $749$ is $700+49$, and $7$ goes into both. Does it go into $752$? That is $749+3$, where it fits into the first part and not into the second. So it does not. So from a large number one first takes away a multiple that one knows, like $700$, and looks only at the rest.

The largest saving comes from two stones whose lengths differ by one finger, for example $24$ and $25$. Which rods fit into both? Such a rod also fits into the difference, and that is $1$. A rod that fits into $1$ is not longer than $1$. So it is rod 1, and it was not necessary to test a single one. This holds for $1000$ and $1001$ just as well, and for any two numbers that are neighbours.

![Figure 5. A rod that fits into 24 and into 25 has to fit into the one finger that is left.](figs/05-en.svg)

Rods can also be measured by rods. Rod 3 goes into rod 6, and rod 6 goes into the stone of $24$ fingers. So rod 3 goes into the stone too: $24=6\cdot4$ and $6=3\cdot2$, and that makes $24=3\cdot(2\cdot4)$. Whoever divides a divisor is a divisor.

## The road so far

![Figure 6. Everything here lies on one line, b = a · k. The orange box is the way that does not go back.](figs/06-en.svg)

"Goes in without a rest" became a short equation, $b=a\cdot k$. Because of Rule 3 it can be added and taken away, and so one learns something about large numbers from small ones.

::: {.verse}
**What Goes In**

| It fits in the one, and it fits in the other.
| Then lay the one stone in a row with its brother:
| It fits in the pair, and what's more, it will stay
| A fit for the rest, if you take one away.
|
| But some fit the row that fit neither alone,
| So the row cannot tell you a thing of one stone.
:::

Most rods do not fit into most stones, and then something is left over. So far we have only said "no" and hung them up. But the piece that is left over is a number as well. What happens if one takes it seriously?

## The mathematical secret

> **Definition.** Let $a$ and $b$ be integers. $a$ **divides** $b$, written $a\mid b$, if there is an integer $k$ with $b=a\cdot k$. Then $a$ is a **divisor** of $b$, and $b$ is a **multiple** of $a$. If there is no such $k$, one writes $a\nmid b$.
>
> **Zero and signs.** $a\mid0$ and $1\mid a$ for each $a$. $0\mid b$ only if $b=0$. If $a\mid b$, then also $-a\mid b$ and $a\mid -b$.
>
> **Chains.** If $a\mid b$ and $b\mid c$, then $a\mid c$.
>
> **Sums.** If $a\mid b$ and $a\mid c$, then $a\mid bx+cy$ for all integers $x$ and $y$.
>
> **Size.** If $a\mid b$ and $b\ne0$, then $\lvert a\rvert\le\lvert b\rvert$. If $a\mid b$ and $b\mid a$, then $a=b$ or $a=-b$.

How to read the signs: $a\mid b$ is read "$a$ divides $b$". The divisor stands on the left, and it is usually the smaller number. The number $bx+cy$ is made from $x$ copies of $b$ and $y$ copies of $c$, and a negative $y$ takes copies away. The last line about size is right because $b=ak$ and $a=bm$ give $a=a\cdot km$. If $a$ is not $0$, then $km=1$, and so $k$ is $1$ or $-1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $a\mid b$ | A rod comes out exactly at the end | Say "goes in without a rest" as an equation |
| $0$ and divisors | The rod that never leaves its place | Get the case $0$ right |
| Sum and difference | The rod goes on at the joint | Test large numbers in parts |
| No way back | Rod 5 lies across the joint | Do not draw conclusions from the sum about the parts |
| Neighbours | The one finger that is left | See that two numbers share only $1$ |

## Think about it

1. $6$ divides $4\cdot9$. Does $6$ have to divide $4$ or $9$?
2. Which positive rods fit into a stone of $30$ fingers and also into one of $32$?
3. A friend says: "$0\mid0$ cannot be right, because one must not divide by $0$." What do you answer?

::: {.answers}
**Answers.** 1. No. $4\cdot9=36=6\cdot6$, but $6$ goes neither into $4$ nor into $9$. The $4$ brings one part of the six, a $2$, and the $9$ brings the other, a $3$. 2. Such a rod fits into the difference $2$, so only rods 1 and 2 are possible, and both do fit. 3. $0\mid0$ says that there is a $k$ with $0=0\cdot k$, and that is true, for example with $k=7$. It is a sentence about multiplying. It does not say that the fraction $\frac00$ is a number, and it is not one.
:::

## History notes

**A number that is a part.** In the seventh book of his *Elements*, Euclid explained what we call a divisor. He wrote that a number is a part of a number, the less of the greater, when it measures the greater, and that the greater is a multiple of the less when it is measured by the less. He drew numbers as lengths, and to measure meant to lay the short one along the long one again and again. So for Euclid $3$ was a part of $12$, but $5$ was not. For the numbers that do not measure he had another word, "parts". The mason would have understood him at once.

*Source: Euclid, "Elements", Book VII, Definitions 3 to 5, with the guide of D. E. Joyce, Clark University.*

**A brick is made for rows.** A standard brick in Britain is $215$ millimetres long, $102.5$ wide and $65$ high. These numbers look odd until one adds the mortar. A joint is $10$ millimetres thick. A length with its joint is then $225$. Two widths with their joints are $225$ as well, and so are three heights with theirs. So $112.5$ goes into $225$ twice and $75$ goes in three times, and a bricklayer can turn the bricks round without a gap in the wall. The odd sizes of the brick come from the lengths that have to go in without a rest.

*Source: Designing Buildings, The Construction Wiki, "Brick sizes".*
