---
title: What Is Left Over Is Divided Again
form: 2
quote: "Sooner or later it all comes to me, and nobody has ever asked me what I make of it."
by: "The bucket for leftovers"
---

Urradom cuts gears in the highest village of the Bell Hills, and she counts teeth with her thumb while she talks, so one never knows whether "twenty-nine" is an answer or a tooth. She is about fifty. She wears her red hair in a knot and a magnifying glass on her forehead, and she has wheels on all four walls of her workshop and on the ceiling too. That morning two brass wheels lay on her bench. They had run in the chimes of the village for two hundred years, and they had run so faithfully that they had no teeth left. They were two smooth discs, a large one and a small one.

Urradom was to cut two new wheels with the old numbers of teeth. She had already laid a strip of paper once round the edge of each disc and cut it off where it met its own beginning. Wheels that run together have teeth of the same width, so a wheel with more teeth has a longer edge. The long strip was as long as the large wheel had tooth widths, and the short strip as long as the small one had. But nobody could say how wide a tooth had been, and there was no ruler in the workshop. There had been one, but it had opinions.

How can one find two numbers of teeth from two strips of paper with nothing on them?

## The short strip measures the long one

The only measure in the house was the other strip. So Oliver laid the short strip along the long one. It fitted twice, and a bit of the long strip was left over. "Two and a bit," he said, tore off the bit and dropped it into the bucket under the bench. The bucket had a label, LEFTOVERS, MONDAY, and it was full of bits.

Urradom took her thumb off the wheel, which she did only in emergencies, and fetched the bit out again. Hundreds of pairs of wheels, she said, can say "two and a bit". What makes this pair different from all the others is in the bit.

But how long is the bit? You cannot say how many times the short strip goes into it, because it is shorter than the short strip. So turn the question round, and ask how many times the bit goes into the short strip. That is more than once, and one can count it. The bit fitted three times, and a second bit was left over, smaller than the first.

![Figure 1. The short strip measures the long one, and then the bit measures the short strip.](figs/01-en.svg)

Now you know what to do with the second bit. It measures the first one, four times, and there is a third bit. The third bit measures the second, twice, and this time nothing is left over. The bucket got nothing at all that day.

| What is measured | With what | How often | What is left over |
|---|---|---:|---|
| the long strip | the short strip | 2 | the first bit |
| the short strip | the first bit | 3 | the second bit |
| the first bit | the second bit | 4 | the third bit |
| the second bit | the third bit | 2 | nothing |

## From the last bit upwards

The table has no lengths in it, and yet all lengths follow from it. Alice began at the bottom. Call the length of the third bit $1$. Then the second bit is $2$ long. The first bit is four second bits and one third bit, $4\cdot2+1=9$. The short strip is $3\cdot9+2=29$ long, and the long strip is $2\cdot29+9=67$.

![Figure 2. The staircase of the lengths. One goes down by measuring and comes up again by multiplying and adding.](figs/02-en.svg)

Urradom went through a drawer in which she kept things for luck, and there she found one tooth of the old chimes, the last of its kind. The third bit was exactly as wide as this tooth. So the wheels had had $67$ and $29$ teeth.

Without the tooth she would have known less. If the third bit had been two teeth wide, the wheels would have had $134$ and $58$ teeth, and the table would have been the same. The strips know only the *ratio* $\frac{67}{29}$. For the chimes the ratio is the main thing, because it says how many times the small wheel turns while the large one turns once.

The third bit is special in one more way. It is the longest measure that goes exactly into both strips. For if a measure goes exactly into the long and into the short strip, it goes exactly into what is left when the short one is taken away twice, and that is the first bit. By the same step it goes into the second bit and into the third, so it cannot be longer than the third. With whole numbers this is the method of Euclid: the last leftover that is not zero is the greatest common divisor. For $67$ and $29$ it is $1$.

## A tower that is built from the roof down

To keep the ratio, one needs only the four numbers $2,3,4,2$. Here is how they hang together. The long strip is two short strips and a bit, so

$$\frac{67}{29}=2+\frac{9}{29}.$$

We turned the question round, and in numbers this means that $\frac{9}{29}$ is $1$ divided by $\frac{29}{9}$. And $\frac{29}{9}$ is again a whole number and a bit, $3+\frac29$. So under the $1$ one can go on in the same way:

$$\frac{67}{29}=2+\frac{1}{\displaystyle 3+\frac{2}{9}}=2+\frac{1}{\displaystyle 3+\frac{1}{\displaystyle 4+\frac{1}{2}}}$$

Such a tower of fractions is called a **continued fraction**. It is the only kind of tower that is built from the roof down, and each new floor is hung under the last one. As it takes up a good deal of wall, one writes it in short as $[2;3,4,2]$. The semicolon stands after the top floor. The numbers on the floors are called the **partial quotients**.

![Figure 3. The tower of 67/29. The orange numbers are its four floors, and above each fraction line there is a 1.](figs/03-en.svg)

::: {.verse}
**The Bit in the Bucket**

| Don't sweep up the bit that is left on the bench,
|     And don't let it go in the bin.
| Just ask of the strip that was measuring it
|     How often the bit will go in.
|
| And if there's a bit of a bit after that,
|     Then ask it the same thing anew.
| The day that the bucket gets nothing at all
|     Is the day that the measuring's through.
:::

There is a way to see the whole tower at one glance. Draw a rectangle that is $67$ long and $29$ wide, and cut off the largest square, again and again. The first squares are $29$ wide, and there is room for two. A piece of $9$ by $29$ remains. It has room for three squares of $9$, then come four squares of $2$, and in the end two squares of $1$. To ask how many squares fit is to ask how many times the short side goes into the long one, and so the numbers of the squares are the numbers of the floors.

![Figure 4. The rectangle 67 by 29 falls into 2, 3, 4 and 2 squares.](figs/04-en.svg)

## The recipe without paper

You do not need strips. Take any number, write down its whole part and keep the rest. If there is a rest, divide $1$ by it, and begin again with the number that you get.

| Number | Whole part | Rest | $1$ divided by the rest |
|---:|---:|---:|---:|
| $\frac{67}{29}$ | $2$ | $\frac{9}{29}$ | $\frac{29}{9}$ |
| $\frac{29}{9}$ | $3$ | $\frac{2}{9}$ | $\frac{9}{2}$ |
| $\frac{9}{2}$ | $4$ | $\frac{1}{2}$ | $2$ |
| $2$ | $2$ | $0$ | stop |

The second column is the tower again. A rest is always smaller than $1$, so $1$ divided by it is more than $1$. That is why each floor under the roof has at least the number $1$. Only the roof can be smaller. For $\frac{29}{67}$ it is $0$, because the long strip does not go into the short one at all, and then the old tower follows one floor lower: $\frac{29}{67}=[0;2,3,4,2]$.

Take care with the words "whole part" when the number is negative. Oliver tried the recipe on $-\frac73$, wrote $-2$, and was left with a rest of $-\frac13$. But a bit of paper cannot be shorter than nothing. The whole part, in this recipe, is the nearest whole number *at or below* the given one. Here that is $-3$. The rest is $\frac23$, and everything goes on as usual: $-\frac73=[-3;1,2]$.

![Figure 5. The whole part of −7/3 is −3, the whole number on its left. The rest goes to the right and is 2/3.](figs/05-en.svg)

## Does it always end?

The bucket had been empty at the end, and Oliver took this for good luck. It was no luck. The strips were $67$ and $29$ tooth widths long, so all the bits were whole numbers of tooth widths too: $9$, $2$, $1$. Each bit is shorter than the strip or the bit that measured it. A staircase of whole numbers that only goes down must come to $0$, and it cannot take longer than the number of steps that it started with. In this way the tower of each fraction $\frac ab$ ends.

The opposite is true as well. If a tower ends, begin on its lowest floor and work your way up. You only turn fractions over and add whole numbers, so at the top there is a fraction. Therefore a tower ends exactly when its number is a fraction of whole numbers, which one calls a **rational** number. For a number that is not rational, the measuring would go on for ever, and there would be work for the bucket every day.

There is one more thing that Oliver found out, by being difficult. The last floor of our tower is $2$. "But $2$ is $1+\frac11$," he said, and hung a fifth floor under it: $[2;3,4,1,1]$. He was right. Each fraction has exactly two towers: one that ends with a number greater than $1$, and one in which this last number is split in this way. If we agree that the last floor under the roof must not be a $1$, only one is left. For what hangs under the roof is then a number between $0$ and $1$, so the roof has to be the whole part. There is no choice, on this floor or on any floor below it.

On a real bench no cut is quite exact. After the last bit, when there should be nothing, there may remain a hair of paper, and the hair will go into the last bit some hundreds of times. A floor with a number like that is a sign that the tower ended one floor above it.

## The road so far

![Figure 6. From two strips to a tower.](figs/06-en.svg)

The bit looked like dirt, and it was the exact half of the answer. As long as something is left over, it measures what was there before. The number of times is written down, and the written numbers hold the ratio with nothing lost.

::: {.verse}
**How to Build Downwards**

| Take the whole part. Write it down.
| Nothing over? Go to town.
| Something over? Turn it round,
| One floor closer to the ground.
|
| Every fraction has a floor
| Under which there are no more,
| For its leftovers must fall,
| Step by step, to none at all.
|
| Numbers that no fraction fits
| Always leave you with some bits.
:::

In the evening Urradom wrote the tower on a long strip of paper and hung it on the wall, with the roof near the ceiling and the last floor just above the ground. Nobody looked at the small round hole in the skirting board. What is a tower worth when somebody has taken away its lowest floors?

## The mathematical secret

> **Definition.** A finite continued fraction with whole numbers $a_0,a_1,\dots,a_n$, where $a_1,\dots,a_n\ge1$, is
>
> $$[a_0;a_1,\dots,a_n]=a_0+\frac{1}{\displaystyle a_1+\frac{1}{\displaystyle \ddots+\frac{1}{a_n}}}$$
>
> The numbers $a_k$ are the partial quotients.
>
> **The recipe.** Put $x_0=x$ and $a_k=\lfloor x_k\rfloor$. If $x_k\ne a_k$, put $x_{k+1}=\dfrac1{x_k-a_k}$. Stop if $x_k=a_k$.
>
> **Theorem.** The recipe stops if and only if $x$ is rational. For $x=\frac ab$ the numbers $a_k$ are the quotients of Euclid's algorithm for $a$ and $b$, and the last divisor is $\gcd(a,b)$. Each rational number has exactly two finite continued fractions: one with $a_n\ge2$ or $n=0$, and one that ends with $a_n-1,\,1$.

The sign $\lfloor x\rfloor$ is the whole part: the greatest whole number that is not greater than $x$. The small number at the foot of a letter says which floor is meant, and the roof has the number $0$. The number $x_k$ is what stands at floor $k$ before its whole part is taken off. And $\gcd(a,b)$ is the greatest common divisor of $a$ and $b$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Remainder | The bit measures the strip that has just measured | To find a ratio without a ruler |
| Continued fraction | A tower that hangs from its roof | To write a number as a short list of whole numbers |
| Partial quotient | How many squares of one size fit in the rectangle | To see a tower in a drawing |
| Whole part | The whole number on the left, or the number itself | To keep each rest between $0$ and $1$ |
| The tower ends | A staircase of whole numbers goes down to $0$ | To know that the number is a fraction |
| Two towers | The last $2$ becomes $1+\frac11$ | To agree on one of them |

## Think about it

1. Oliver has a rectangle of $43$ by $19$ and cuts off the largest square as long as he can. How many squares of each size does he get? What is the tower of $\frac{43}{19}$?
2. Work out $[1;2,3,4]$ from the bottom up.
3. Two strips give the numbers $2,3,4,2$, and the last bit is as wide as five teeth. How many teeth did the wheels have? What stayed the same, and what did not?

::: {.answers}
**Answers.** 1. Two squares of $19$, three of $5$, one of $4$ and four of $1$. So $\frac{43}{19}=[2;3,1,4]$. 2. $3+\frac14=\frac{13}4$, then $2+\frac4{13}=\frac{30}{13}$, then $1+\frac{13}{30}=\frac{43}{30}$. 3. They had $5\cdot67=335$ and $5\cdot29=145$ teeth. The tower and the ratio stay the same. The greatest common divisor is $5$ and not $1$.
:::

## History notes

**How the thing got its name.** Fractions that go on under the line were in use before there was a word for them. John Wallis of Oxford wrote in Latin of a fraction with a denominator that is "continue fractum", continually broken. In his *Treatise of Algebra* of 1685 he put it into English: "a fraction still fracted continually". The name that we use, "continued fraction", stands in an English algebra book by Nathaniel Hammond of 1742. It is a good name for what Urradom does. She breaks the unit, keeps the broken bit, and breaks again.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor History of Mathematics Archive.*

**Gears of a very old clockwork.** The Antikythera Mechanism, an ancient Greek machine that calculated the sky with gears, was discovered in 1901 and is broken into $82$ pieces. Its inscription gives the number $462$ for the planet Venus. Researchers read it as a pair of periods, $289$ and $462$. The Babylonian pair was $720$ and $1151$, and $1151$ is prime, so it would need a wheel with $1151$ teeth. But $289=17\cdot17$ and $462=2\cdot3\cdot7\cdot11$ can be made with small wheels. As ways that lead from the large pair to the small one, the researchers name continued fractions and Euclid's algorithm. They prefer another way for the maker of the machine, since continued fractions do not give the pair for Saturn. But the bits of Venus still fit.

*Source: T. Freeth and others, "A Model of the Cosmos in the ancient Greek Antikythera Mechanism", Scientific Reports 11 (2021), article 5821.*
