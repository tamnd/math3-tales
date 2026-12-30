---
title: Small Steps That Go Far
form: 2
quote: "I ordered a bridge. I did not order a mountain."
by: "The mayor of the village, on reading the bill of Dolsemm"
---

Dolsemm sells by the flat stone, and she has never asked a customer how many he needs. She is a mason, broad and calm, with white dust in her eyebrows. Her stones are $2$ metres long and $5$ centimetres thick. She uses no mortar and no nails. She lays one stone on another, lets the upper one hang out over the river, and goes to lunch, and the stone stays where it is.

Alice and Oliver watched her on the bank where the unfinished bridge begins. The top stone hung out by $1$ metre over the second. The second hung out by $\frac12$ metre over the third, the third by $\frac13$, the fourth by $\frac14$. Each new stone went in at the bottom. How she lifted the pile to do that was, she said, included in the price.

![Figure 1. Five stones on the bank. From the top down, the steps are 1, 1/2, 1/3, 1/4 and 1/5 metre.](figs/01-en.svg)

If each step is smaller than the one above it, how far over the river can such a pile reach?

## Oliver bets his dessert

"It stops before three metres," said Oliver. He had good reasons. He knew a walker who walks one half of the rest each day, and the walks $\frac12+\frac14+\frac18+\cdots$ never add up to more than $1$. The steps of the stones shrink too. So they must stop somewhere, he thought.

He bet his dessert on it. Alice added the steps.

| Stones in the pile | It hangs out by, m |
|---:|---:|
| 1 | 1.000 |
| 2 | 1.500 |
| 3 | 1.833 |
| 4 | 2.083 |
| 11 | 3.020 |
| 31 | 4.027 |
| 83 | 5.002 |

With $4$ stones the pile hangs out by more than $2$ metres. So the whole top stone is over the water. No part of the bank is under it, and only the other stones hold it up. With $11$ stones Oliver lost his dessert. He bet the one of the next day on four metres, and then the one of the day after on five.

![Figure 2. How far the pile hangs out, up to 90 stones. Each metre costs many more stones than the metre before.](figs/02-en.svg)

But three lost desserts are not a proof. The curve becomes flatter and flatter, and perhaps it stops before six. A table can only make us suspicious. We need a reason.

## Why the stones stay

First, why does the pile not fall? A thing stays on an edge if its centre of weight is not beyond the edge. For one stone the centre is in the middle, $1$ metre from its end. So one stone may hang out by $1$ metre, and then it is just balanced. (In practice Dolsemm pulls it back by the width of a finger.)

If several things have the same weight, their common centre is the mean of their places. Two equal children on a seesaw balance in the middle between them. Now take a pile of three stones that is just balanced on the edge of a fourth. The common centre of the three lies exactly above this edge. The fourth stone has its own centre $1$ metre behind the edge. Measure all the places from the edge backwards. Of four equal weights, three are at $0$ and one is at $1$. The mean is $\frac{0+0+0+1}4=\frac14$. The common centre of all four lies $\frac14$ metre behind the edge, and the fourth stone may hang out by just that much.

![Figure 3. Three stones have their common centre above the edge of the fourth. The centre of the fourth is 1 metre behind it. The centre of all four is 1/4 metre behind it.](figs/03-en.svg)

With $n$ stones it is the same: one of $n$ weights is $1$ metre behind, so the step is $\frac1n$. The pile of $n$ stones hangs out by

$$s_n=1+\frac12+\frac13+\cdots+\frac1n .$$

This series is called the **harmonic series**. The question of the river is now a question about its partial sums $s_n$, the running totals: do they stay below some number, or not?

## Counting in bundles

Do not look at one step. Look at a bundle of steps, and let each bundle have twice as many as the one before. After the first two steps come two more, $\frac13+\frac14$. Both are at least $\frac14$, so together they are at least $\frac24$, which is one half. Then come four, $\frac15+\frac16+\frac17+\frac18$. Each is at least $\frac18$, so together they are at least $\frac48$, one half again. Then come eight, each at least $\frac1{16}$.

![Figure 4. Three bundles of steps. In each bundle the lowest step, taken as often as there are steps, already gives one half.](figs/04-en.svg)

| Bundle | How many steps | The smallest | So at least | In fact about |
|---|---:|---:|---:|---:|
| 1/2 | 1 | 1/2 | 1/2 | 0.500 |
| 1/3 to 1/4 | 2 | 1/4 | 1/2 | 0.583 |
| 1/5 to 1/8 | 4 | 1/8 | 1/2 | 0.635 |
| 1/9 to 1/16 | 8 | 1/16 | 1/2 | 0.663 |
| 1/17 to 1/32 | 16 | 1/32 | 1/2 | 0.678 |

From one line to the next the smallest step is half as large, but there are twice as many steps. The table goes on in the same way for ever, and each line brings one half metre or more. Now count the stones. The first stone and the first bundle are $2$ stones. The second bundle makes $4$ of them, the third makes $8$, for each bundle has as many stones as all that came before it. After $k$ bundles there are $2^k$ stones, and

$$s_{2^k}\ge1+\frac k2 .$$

You want $10$ metres? Take $18$ bundles, and you have at least $1+9=10$. You want to cross the river, or the sea? Name the distance, and I name the number of bundles. We say that the harmonic series **diverges**, and that its totals go to infinity.

::: {.verse}
**The Mason's Rule**

| One stone hangs out, and then one more,
| Then two of them, then after, four.
| Then eight go in, sixteen, and still
| Each lot puts one half on the bill.
|
| "They shrink!" the thrifty mayor cries.
| Each lot has steps of half the size
| And twice as many as before,
| And so it brings one half, or more.
:::

## Far, and slow

"Then build it to the other bank," said Oliver. Dolsemm wrote the bill. For $10$ metres it had $12{,}367$ stones, and that pile is about $618$ metres high.

The bundles also tell why it is so slow. For this, cut the steps in another way, so that the bundles begin with $\frac12$, $\frac14$, $\frac18$. Now the first step of each bundle is its largest: $\frac12+\frac13$ is at most $\frac22$, and $\frac14+\frac15+\frac16+\frac17$ is at most $\frac44$. So a bundle never brings more than $1$ metre, while the number of stones doubles. To pass $100$ metres you need at least $2^{100}$ stones, a number with $31$ digits. The pile can cross each river, but the world has not enough stones.

This is why no table and no computer can decide the question by adding. After a billion steps the total is only about $21$, and it looks as if it had come to rest.

## Where shrinking steps help, and where they do not

So is it worth nothing that the steps shrink to $0$? It is worth something in the other direction. Suppose that a series has a sum $S$. Then the totals come as near to $S$ as you ask, and stay there. Two neighbouring totals $s_{n-1}$ and $s_n$ are then both near $S$, so they are near each other. But their difference is the term $a_n$. So if there is a sum, the terms must go to $0$.

This gives a quick test, but it can only say no.

| The terms | Do they go to 0? | Is there a sum? |
|---|---|---|
| $\frac12,\frac23,\frac34,\ldots,\frac n{n+1},\ldots$ | No, they go to 1 | No, and the test has shown it |
| $\frac12,\frac14,\frac18,\ldots$ | Yes | Yes, but the test does not say it |
| $1,\frac12,\frac13,\ldots$ | Yes | No, and the test does not notice |

## Alice asks the blocks

A test that can say yes must look at whole blocks of terms. Take a **block**: all terms after the $n$-th, up to some later one. Added up, it is the difference of two totals. If there is a sum, all the late totals are near it. So all the late blocks are small, however long they are. Now look at the stones. The block from $\frac1{n+1}$ to $\frac1{2n}$ has $n$ terms, each at least $\frac1{2n}$, so it is at least one half, however late it begins.

![Figure 5. The totals of the harmonic series on a ruler. The block from stone n + 1 to stone 2n is at least one half each time.](figs/05-en.svg)

So the harmonic series has no sum. And blocks can also say yes. Alice took the walks $\frac12,\frac14,\frac18,\ldots$ and tossed a coin for each one: forwards or backwards. Where does such a walk end? All the walks after the $n$-th together are never longer than $\frac1{2^n}$, with any signs. You ask for blocks below $\frac1{100}$? After the seventh walk all of them are, for $\frac1{2^7}=\frac1{128}$. You ask for $\frac1{1000}$? After the tenth.

One such answer proves nothing. There must be an answer for each nearness that you can ask for, and here there is one, because $\frac1{2^n}$ falls below each number. Then the totals crowd together. On the number line there is no hole into which they could fall, so there is a number where they go. This is **Cauchy's test**. Alice's walk has a sum, whatever the coin says, and nobody knows it before the last toss, which never comes. That the line has no holes is a fact about the real numbers that we take from an earlier chapter.

## What the stones have to do with stickers

Oliver collects pictures of bridges. An album has places for $50$ different ones, each packet holds one, and all are equally frequent. How many packets does one need on the average for a full album?

The first packet always helps. At the end, when one picture is missing, only one packet in $50$ helps. Among a thousand packets there are about $20$ that help, and from one of them to the next it is $50$ packets on the average. So long does one wait. When two are missing, it is $\frac{50}2$ packets, for three it is $\frac{50}3$, and so on. Added up, this is $50\,(1+\frac12+\cdots+\frac1{50})$, and that is about $225$ packets.

![Figure 6. How many packets one waits on the average, when so many pictures are missing. The bars are 50 times the steps of the stones.](figs/06-en.svg)

Here the harmonic series has a use that is not a bridge. It says how long it takes until each of many things has come at least once. And it says when an aunt who pays for the packets loses her patience. The last picture alone takes $50$ packets, more than a fifth of the whole.

## The road so far

![Figure 7. What small steps say about the sum, and what they do not say.](figs/07-en.svg)

In the evening Alice wrote on the back of the bill:

::: {.verse}
**On the Back of the Bill**

| If terms refuse to go to nought,
|     There is no sum: be on your way.
| But if they shrink the way they ought,
|     The matter is not closed today.
|
| Then ask of blocks, however wide:
|     Do all the late ones fade and fall?
| If yes, the totals must abide.
|     If no, there is no sum at all.
:::

Dolsemm put her pencil behind her ear. Most bills, she said, are not like halves of a road, and nobody can tell you their exact total. Then she wrote a new one: $1$ for the first line, $\frac14$ for the second, $\frac19$ for the third, and so on without end. How can one know that such a bill has a total, if nobody can name it?

## The mathematical secret

> **Terms.** If $\displaystyle\sum_{k=1}^\infty a_k$ converges, then $a_n=s_n-s_{n-1}\to0$. So if the terms do not go to $0$, the series diverges. The converse is false.
>
> **Harmonic series.** $\displaystyle\sum_{k=1}^\infty\frac1k$ diverges, for $s_{2^k}\ge1+\dfrac k2$ for each $k\ge0$.
>
> **Cauchy's test.** A series of real numbers converges if and only if for each $\varepsilon>0$ there is an $N$ such that $\lvert a_{n+1}+a_{n+2}+\cdots+a_m\rvert<\varepsilon$ for all $m>n\ge N$.

Here $a_n$ is the $n$-th term and $s_n$ the total of the first $n$ terms. The arrow $\to0$ is read "goes to $0$". In the test, $\varepsilon$ is the nearness that you ask for, and $N$ is the place that I name after you have spoken. A block of one term gives the first statement again. The order of the words matters: first $N$, and then the test must hold for blocks of all lengths. In the harmonic series a block of ten terms is as small as you like if it begins late enough. But the block from $n+1$ to $2n$ becomes longer and longer, and it always stays at one half or more.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Terms go to $0$ | Two neighbouring totals near the same place | Show quickly that a series has no sum |
| Harmonic series | Flat stones over the river | The warning that small steps can go far |
| Bundles | Half as large, twice as many | Find a growth that a table does not show |
| Cauchy's test | All late blocks are short | Know that there is a sum without knowing it |

## Think about it

1. Dolsemm uses only the steps $\frac12,\frac14,\frac16,\frac18,\ldots$, with even numbers below. Does this pile stop somewhere?
2. A series has the terms $\frac1{1000},\frac2{1001},\frac3{1002},\ldots$, that is, $\frac n{n+999}$. The first ones are tiny. Is there a sum?
3. Oliver says: "Each block of ten terms of the harmonic series goes to $0$, so by Cauchy's test it has a sum." Where is the mistake?

::: {.answers}
**Answers.** 1. No. Each step is one half of a step of the old pile, so each total is one half of the old total. Half of something that passes all bounds passes all bounds. It is only slower: for $2$ metres you need $31$ stones and not $4$. 2. No. The terms go to $1$ and not to $0$. The first ones do not matter. 3. The test speaks of all blocks after $N$, of any length. Blocks of ten do go to $0$, for they are at most $\frac{10}n$. But the block from $\frac1{n+1}$ to $\frac1{2n}$ is always at least one half.
:::

## History notes

**An old proof that got lost.** The proof with the bundles is by the French scholar Nicole Oresme and dates back to about 1350. Then it seems to have disappeared until after the Middle Ages. In 1650 Pietro Mengoli in Bologna showed in a book that the harmonic series has no sum. He took the steps in threes, not in bundles that double. Two American teachers have collected twenty proofs in one article, and they put the proof of Oresme first. It needs nothing that Alice did not have on the river bank: in each bundle twice as many steps, and the smallest of them half as large as in the bundle before.

*Source: S. J. Kifowit and T. A. Stamps, "The Harmonic Series Diverges Again and Again", The AMATYC Review, 2006; J. J. O'Connor and E. F. Robertson, "Pietro Mengoli", MacTutor.*
