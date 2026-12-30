---
title: The Neighbour's Bill
form: 2
quote: "They come every evening to look at my bill. Nobody has ever asked how I am."
by: "The neighbour of Dolsemm, a baker"
---

Oliver had two coins in his pocket, and one of them was really his. He wanted to buy stone slabs for a terrace, and the mason Dolsemm sells them by area. A square slab with a side of $1$ metre costs $1$ coin. The side of the next one is $\frac12$ metre, so it costs $\frac14$ of a coin. The next has a side of $\frac13$ metre and costs $\frac19$. Oliver wanted them all, one of each size, without end.

Dolsemm wrote the bill: $1$, $\frac14$, $\frac19$, $\frac1{16}$, and so on. The paper hung down from the table, went across the yard and out through the gate. At the top she had written, "To be paid at once." Nobody could read the total, because there was no bottom line.

![Figure 1. The slabs with the sides 1, 1/2, 1/3, ... metre, and what each one costs.](figs/01-en.svg)

Are two coins enough for a bill that has no end?

## A total that nobody can name

Alice added the first lines.

| Lines paid | Total, coins |
|---:|---:|
| 1 | 1.000 |
| 2 | 1.250 |
| 3 | 1.361 |
| 4 | 1.424 |
| 10 | 1.550 |
| 100 | 1.635 |
| 1000 | 1.644 |

"It has nearly stopped," said Oliver, and he put the two coins on the table. Alice pushed them back. She had seen the stones of the bridge, with the steps $1,\frac12,\frac13,\ldots$. Their totals also looked as if they had nearly stopped, and they pass each number in the world. A table does not know what comes later.

"First tell me what the total is," she said. "Then we can see if it is less than two."

This sounds reasonable, but nobody at the table could do it. And here is the news of this day: one does not need to.

## A stair that only goes up

Look at the totals again. No line on this bill is negative, so the total never goes down. It is like a guest on a stair who only goes up. Now there are two cases. Either there is a ceiling, a number that no total ever passes. Or there is none, and then the totals pass each number that you name.

If there is a ceiling, the totals must come to rest. Why? Take the lowest ceiling of all and call it $S$. Now you ask for some nearness, say $\frac1{100}$. The number $S-\frac1{100}$ is lower than the lowest ceiling, so it is not a ceiling. So some total is above it. From there on the totals do not go down again, and they do not pass $S$. So they all lie in the last hundredth below $S$, and the same works for any nearness. So the totals go to $S$, and $S$ is the sum. (That there is a lowest ceiling is a property of the real numbers from an earlier chapter.)

![Figure 2. The totals of the first twenty lines. They only go up, and none of them passes the line at 2. So they must come to rest somewhere below it, or on it.](figs/02-en.svg)

So a bill without negative lines has a total exactly when there is a ceiling. We need not know where the totals come to rest. We only have to find a ceiling, and any ceiling will do.

## The bill next door

Next to Dolsemm lives a baker, and he too has a bill without an end. Its lines are $1$, then $\frac1{1\cdot2}$, $\frac1{2\cdot3}$, $\frac1{3\cdot4}$ and so on. This one can be added, because $\frac1{2\cdot3}=\frac12-\frac13$ and $\frac1{3\cdot4}=\frac13-\frac14$. What one line takes away, the next line gives back. After $n$ lines only the ends are left, and the total is $1+1-\frac1n=2-\frac1n$. It never passes $2$.

Now Alice and Oliver laid the two bills side by side on the baker's floor.

| Line | Dolsemm | The baker | Total Dolsemm | Total baker |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1.000 | 1.000 |
| 2 | 1/4 | 1/2 | 1.250 | 1.500 |
| 3 | 1/9 | 1/6 | 1.361 | 1.667 |
| 4 | 1/16 | 1/12 | 1.424 | 1.750 |
| 10 | 1/100 | 1/90 | 1.550 | 1.900 |

On line $n$ Dolsemm asks for $\frac1{n\cdot n}$ and the baker for $\frac1{(n-1)\cdot n}$. The baker divides by less, so he asks for more. This holds on each line after the first, not only on those in the table. So each total of Dolsemm is at most the same total of the baker, and that is less than $2$.

![Figure 3. The first six lines of both bills. No bar of Dolsemm is higher than the bar of the baker.](figs/03-en.svg)

Two coins are enough. The bill has a total, although we have never seen it. This is the **comparison test**: if each item is at least $0$ and at most as large as the item on the same line of a bill that has a total, then your bill has a total too.

There will even be some change. About $0.355$ of a coin is left, because the total is $\frac{\pi^2}6$, which is about $1.645$. Leonhard Euler found this number. The baker's bill cannot tell it to us: a neighbour says that you have a total, not what it is.

::: {.verse}
**To the Neighbour**

| Dear baker, may we see your bill?
|     We do not want to pay it.
| We only want to hold it still
|     And next to ours to lay it.
|
| If ours is less on every line
|     And yours stays under two,
| We cannot tell what ours will be,
|     But two of ours will do.
:::

## Which way does it work?

The test also works upwards. If your items are at least as large as those of a bill whose total passes each number, then your total passes each number too. But the test has a wrong side, and Oliver found it at once. He showed that $\frac1{n^2}$ is less than $\frac1n$, that the stones with $\frac1n$ have no total, and that therefore the slabs have none.

| What you know | What follows |
|---|---|
| My bill is below one that has a total | Mine has a total |
| My bill is above one that has none | Mine has none |
| My bill is below one that has none | Nothing |
| My bill is above one that has a total | Nothing |

To be poorer than a rich man does not make you poor. Both $\frac1{n^2}$ and $\frac1{2n}$ are below $\frac1n$. The first bill has a total, and the second has none, for it is half of the stones.

![Figure 4. The totals of three bills. Two of them lie below the bill with 1/n. One comes to rest and the other does not.](figs/04-en.svg)

And it matters that no item is negative. A bill that takes $1$ coin off on each line has items $-1,-1,-1,\ldots$. They are all less than $\frac14$, $\frac19$ and so on, but the total runs down without end. The stair has to go up.

## Slabs in a room

Dolsemm had not spoken all this time. Now she took the slabs and laid them down in a room that is $2$ metres long and $1$ metre wide. The first slab fills one half of the room. The slabs $\frac12$ and $\frac13$ stand in a column that is $\frac12$ wide. The next four, from $\frac14$ to $\frac17$, stand in a column that is $\frac14$ wide, and the next eight in one of $\frac18$. A column with twice as many slabs is half as wide.

![Figure 5. All the slabs lie in a room of 2 metres by 1 metre. Each column holds twice as many slabs as the one before and is half as wide.](figs/05-en.svg)

Do they fit from top to bottom? In the column that begins with $\frac14$ there are four slabs, and none is higher than $\frac14$. So together they are at most $1$. It is the same in each column. And the widths $1+\frac12+\frac14+\cdots$ make $2$. So here is a second proof, and this one needs no neighbour, only a broom.

It also shows what happens for other powers. Let the item on line $n$ be $\frac1{n^p}$ with a fixed number $p$. For the slabs $p=2$, for the stones $p=1$. The bundle from line $2^k$ to line $2^{k+1}-1$ has $2^k$ items, and none is larger than $\frac1{2^{kp}}$. So the bundle is at most $2^k\cdot\frac1{2^{kp}}=(2^{1-p})^k$. Each bound is the one before times $2^{1-p}$.

| $p$ | The factor $2^{1-p}$, about | Is there a total? |
|---:|---:|---|
| 3 | 0.250 | Yes |
| 2 | 0.500 | Yes |
| 1.1 | 0.933 | Yes, at most about 15 |
| 1 | 1.000 | No, these are the stones |
| 0.5 | 1.414 | No, each item is at least as large as that of the stones |

If $p$ is greater than $1$, the factor is less than $1$, and the bounds have a total. So your bill has one. If $p$ is $1$ or less, then $\frac1{n^p}$ is at least $\frac1n$, and there is no total. The border runs exactly along the stones of the bridge.

## Neighbours who are only alike

Many bills look wild and are like a neighbour in the long run. Take $\frac{2n+1}{n^3+n}$. For large $n$ the ones hardly count, so this is about $\frac{2n}{n^3}=\frac2{n^2}$. If you divide by $\frac1{n^2}$, you get $1.5$, $2$, $2.1$ on the first three lines, $2.079$ on line $10$ and $2.010$ on line $100$. The ratio goes to $2$. So from some line on, each item is less than $3$ slabs, and three times a bill with a total has a total. The lines before that are only finitely many, and they cost what they cost.

![Figure 6. The item of the wild bill divided by the item of the slabs. The ratio goes to 2, so from some line on it stays below 3 and above 1.](figs/06-en.svg)

In general, if the ratio of two bills with positive items goes to a number that is greater than $0$, then both have a total or neither has one. This is the **limit comparison test**, and it saves you from looking for clever inequalities.

You use the comparison each time you write a number with endlessly many digits. What does $0.d_1d_2d_3\ldots$ mean, if somebody throws the digits with a die? It is the bill $\frac{d_1}{10}+\frac{d_2}{100}+\frac{d_3}{1000}+\cdots$. No digit is greater than $9$, so it lies below $\frac9{10}+\frac9{100}+\frac9{1000}+\cdots=1$. So each row of digits is a number, whether it has a rule or not.

## The road so far

![Figure 7. How to find out that there is a total without knowing it.](figs/07-en.svg)

When Oliver had paid, Alice wrote on the wrapping paper:

::: {.verse}
**Under the Ceiling**

| The total climbs and can't come down.
| Is there a roof? Then it must stay.
| No roof? Then over house and town
| It climbs and climbs and gets away.
|
| So hold your bill below a bill
| That has a total: that will do.
| Above one that goes on uphill,
| Your own will climb for ever too.
:::

But already Dolsemm was writing a new one. The river was rising, and she needed more help each day: one mason on the first day, two on the second, three on the third. On day $n$ each of the $n$ masons got $\frac1{2^n}$ of a coin. Alice went from door to door, and nobody in the village had a bill like that. What do you do if there is no neighbour?

## The mathematical secret

> **Ceiling.** Let $a_k\ge0$ for all $k$. Then $\displaystyle\sum_{k=1}^\infty a_k$ converges if and only if the partial sums $s_n$ are bounded above.
>
> **Comparison.** Let $0\le a_k\le b_k$ for all $k\ge K$. If $\sum b_k$ converges, then $\sum a_k$ converges. If $\sum a_k$ diverges, then $\sum b_k$ diverges.
>
> **Limit comparison.** Let $a_k>0$, $b_k>0$ and $\dfrac{a_k}{b_k}\to c$ with $0<c<\infty$. Then $\sum a_k$ converges if and only if $\sum b_k$ converges.
>
> **Powers.** $\displaystyle\sum_{k=1}^\infty\frac1{k^p}$ converges if and only if $p>1$.

"Bounded above" means that there is a ceiling $M$ with $s_n\le M$ for all $n$. The number $K$ says that the comparison may begin late: the first lines change the total, but not the fact that there is one. In the limit comparison it is important that $c$ is not $0$. If the ratio goes to $0$, then your bill is far below the other, and only one direction is left.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Totals that only rise | A guest on a stair under a ceiling | Know that there is a sum without knowing it |
| Comparison | Two bills side by side on the floor | Use a series that you know |
| The wrong side | Poorer than a rich man | Do not conclude anything there |
| Limit comparison | The wild bill is about two slabs per line | Throw away what does not count |
| $\sum\frac1{k^p}$ | Slabs in a room, columns that become narrower | A row of neighbours for all cases |

## Think about it

1. Has the bill with the items $\frac1{n^2+5}$ a total? And the one with $\frac1{\sqrt n}$?
2. Oliver loses the first million lines of the bill of the slabs. Does the rest still have a total? Is it large?
3. The ratio of your items to those of the stones $\frac1n$ goes to $\frac1{1000}$. Oliver is glad that you pay so little. Is he right?

::: {.answers}
**Answers.** 1. The first has one, for $\frac1{n^2+5}$ is less than $\frac1{n^2}$. The second has none, for $\frac1{\sqrt n}$ is at least $\frac1n$. Here $p$ is one half. 2. Yes. If one takes away finitely many lines, there is still a ceiling. The rest is less than the rest of the baker's bill, and that is $2-(2-\frac1{1000000})$, one millionth. 3. No. The number $\frac1{1000}$ is greater than $0$, so your bill behaves like the stones and has no total. Your totals are only about a thousand times smaller at each moment, and a thousandth of something without a ceiling has no ceiling.
:::

## History notes

**The bill without a nine.** The bill with $1,\frac12,\frac13,\ldots$ has no total. In 1914 A. J. Kempner took out all the fractions with a digit $9$ in the number below the line, such as $\frac19$, $\frac1{19}$ and $\frac1{92}$. He proved that what is left has a sum, and that it is less than $90$. The sum itself is about $22.92$. A ceiling can be found with the bundles of this tale. There are $8\cdot9^{d-1}$ numbers with $d$ digits and no nine, and each of their items is at most $\frac1{10^{d-1}}$. So the bundle is at most $8\cdot(\frac9{10})^{d-1}$, and all the bundles together stay under $80$. Here too one knows that there is a total before anybody can say what it is.

*Source: R. Baillie, "Summing the curious series of Kempner and Irwin", arXiv 0806.4410.*
