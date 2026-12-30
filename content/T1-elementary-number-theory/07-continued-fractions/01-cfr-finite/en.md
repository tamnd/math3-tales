---
title: What Is Left Over Is Divided Again
form: 2
quote: "Sooner or later it all comes to me, and nobody has ever asked me what I make of it."
by: "The bucket for leftovers"
---

Urradom cuts gears in the highest village of the Bell Hills, and she counts teeth with her thumb while she talks, so one never knows whether "twenty-nine" is an answer or a tooth. She wears her red hair in a knot and a magnifying glass on her forehead, and wheels hang on all four walls of her workshop. That morning two brass wheels lay on her bench. They had run in the chimes of the village for two hundred years, so faithfully that no teeth were left, only two smooth discs, a large one and a small one.

Urradom was to cut two new wheels with the old numbers of teeth. She had laid a strip of paper once round each disc and cut it off where it met its own beginning. On wheels that run together, a tooth and the gap beside it take up the same length of the edge. Let us call this length a step. The long strip was as many steps long as the large wheel had had teeth, and the short strip as many as the small one. (Worn wheels are really a little too small. Here we let the strips be exact.) But nobody could say how long a step had been, and the only ruler in the workshop held the window open.

How can one find two numbers of teeth from two strips of paper with nothing on them?

## The short strip measures the long one

The only measure in the house was the other strip. So Oliver laid the short strip along the long one. It fitted twice, and a bit of the long strip was left over. "Two and a bit," he said, tore off the bit and dropped it into the bucket. The bucket had a label, LEFTOVERS, SUNDAY, and it was full of bits.

Urradom took her thumb off the wheel, which she did only in emergencies, and fetched the bit out again. Hundreds of pairs of wheels, she said, can say "two and a bit". What is special about this pair is in the bit.

But how long is the bit? The short strip cannot tell, because it is longer. So turn the question round, and ask how many times the bit goes into the short strip. The bit fitted three times, and a second bit was left over, smaller than the first.

![Figure 1. The short strip measures the long one, and then the bit measures the short strip.](figs/01-en.svg)

The second bit has to work too. It measures the first one, four times, and a third bit is left. That one measures the second, twice, and nothing is left over. The bucket got nothing at all that day.

| What is measured | With what | How often | What is left over |
|---|---|---:|---|
| the long strip | the short strip | 2 | the first bit |
| the short strip | the first bit | 3 | the second bit |
| the first bit | the second bit | 4 | the third bit |
| the second bit | the third bit | 2 | nothing |

## From the last bit upwards

The table has no lengths in it, and yet all lengths follow from it. Alice began at the bottom. Call the length of the third bit $1$. Then the second bit is $2$ long. The first bit is four second bits and one third bit, $4\cdot2+1=9$. The short strip is $3\cdot9+2=29$ long, and the long strip is $2\cdot29+9=67$.

![Figure 2. The staircase of the lengths. One goes down by measuring and comes up again by multiplying and adding.](figs/02-en.svg)

In a drawer in which she kept things for luck, Urradom found a splinter of the old rim with one tooth and one gap. The third bit was exactly as long as this step. So the wheels had had $67$ and $29$ teeth.

Without the splinter she would have known less. If the third bit had been two steps long, the wheels would have had $134$ and $58$ teeth, and the table would have been the same. The strips know only the *ratio* $\frac{67}{29}$. For the chimes this is the main thing. It says how many times the small wheel turns while the large one turns once.

The third bit is also the longest measure that goes exactly into both strips. For such a measure also goes exactly into what is left when the short strip is taken away twice, and that is the first bit. By the same step it goes into the second bit and into the third, so it cannot be longer than the third. With whole numbers this is the method of Euclid: the last leftover that is not zero is the greatest common divisor, the largest number that divides both. For $67$ and $29$ it is $1$.

## A tower that is built from the roof down

To keep the ratio, one needs only the four numbers $2,3,4,2$. The long strip is two short strips and a bit, so

$$\frac{67}{29}=2+\frac{9}{29}.$$

To turn the question round means, in numbers, that $\frac{9}{29}$ is $1$ divided by $\frac{29}{9}$. And $\frac{29}{9}$ is again a whole number and a bit, $3+\frac29$. With this bit we do the same once more:

$$\frac29=\frac{1}{\displaystyle\frac92}=\frac{1}{\displaystyle 4+\frac12}.$$

Put one into the other, and all four numbers hang under each other:

$$\frac{67}{29}=2+\frac{1}{\displaystyle 3+\frac{2}{9}}=2+\frac{1}{\displaystyle 3+\frac{1}{\displaystyle 4+\frac{1}{2}}}$$

Such a tower of fractions is called a **continued fraction**. It is built from the roof down, and each new floor is hung under the last one. In short one writes $[2;3,4,2]$, with a semicolon after the roof. We count the floors from the roof, which is floor $0$. So floor $2$ of this tower has the number $4$. The numbers on the floors are called the **partial quotients**, because each is the quotient, the "how often", of one of the divisions.

![Figure 3. The tower of 67/29. The orange numbers stand on the floors 0 to 3.](figs/03-en.svg)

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
|     You may put down your strips. You are through.
:::

One can see the whole tower at a glance. Draw a rectangle that is $67$ long and $29$ wide, and cut off the largest square, again and again. The first squares are $29$ wide, and there is room for two. A piece of $9$ by $29$ remains. Then come three squares of $9$, four of $2$, and two of $1$. To ask how many squares fit is to ask how often the short side goes into the long one, so the numbers of squares are the numbers on the floors.

![Figure 4. The rectangle 67 by 29 falls into 2, 3, 4 and 2 squares.](figs/04-en.svg)

## The recipe without paper

You do not need strips. Take any number, write down its whole part and keep the rest. If there is a rest, divide $1$ by it, and begin again with the number that you get.

| Number | Whole part | Rest | $1$ divided by the rest |
|---:|---:|---:|---:|
| $\frac{67}{29}$ | $2$ | $\frac{9}{29}$ | $\frac{29}{9}$ |
| $\frac{29}{9}$ | $3$ | $\frac{2}{9}$ | $\frac{9}{2}$ |
| $\frac{9}{2}$ | $4$ | $\frac{1}{2}$ | $2$ |
| $2$ | $2$ | $0$ | stop |

The second column is the tower again. A rest is always smaller than $1$, so $1$ divided by it is more than $1$. That is why only the roof can have a number below $1$. For $\frac{29}{67}$ it is $0$, because the long strip does not go into the short one at all, and the old tower hangs one floor lower: $\frac{29}{67}=[0;2,3,4,2]$.

Take care when the number is negative. Oliver tried the recipe on $-\frac73$, wrote $-2$, and was left with a rest of $-\frac13$. But no bit of paper is shorter than nothing. The whole part here is the nearest whole number *at or below* the given one. That is $-3$. The rest is $\frac23$: $-\frac73=[-3;1,2]$.

![Figure 5. The whole part of −7/3 is −3, the whole number on its left. The rest goes to the right and is 2/3.](figs/05-en.svg)

## Does it always end?

Oliver took it for good luck that nothing was left. But the strips were $67$ and $29$ steps long, so all the bits were whole numbers of steps too: $9$, $2$, $1$. Each bit is shorter than the strip or the bit that measured it. A staircase of whole numbers that only goes down must come to $0$. So the tower of each fraction $\frac ab$ ends.

The opposite is true as well. If a tower ends, begin on its lowest floor and work your way up. You only turn fractions over and add whole numbers, so a fraction comes out at the top. Therefore a tower ends exactly when its number is a fraction of whole numbers, which one calls a **rational** number. For any other number the measuring would go on for ever.

The last floor of our tower has the number $2$. "But $2$ is $1+\frac11$," said Oliver, who likes to be difficult, and hung a floor $4$ under it: $[2;3,4,1,1]$. This tower has the same value. So each fraction has two towers: one whose last floor under the roof is greater than $1$, and one in which this last number is split. There is no third one, and the mathematical secret says why. (A whole number is all roof. The towers of $3$ are $[3]$ and $[2;1]$, and here the roof alone may be $1$, or $0$, or less.)

## The road so far

![Figure 6. From two strips to a tower.](figs/06-en.svg)

What is left over measures what was there before. The counts, written one under the other, hold the ratio with nothing lost.

::: {.verse}
**How to Build Downwards**

| Take the whole part. Let it stay.
| Nothing left? Then go and play.
| Something left? Then turn it round,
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

Why is there no third tower? Suppose that somebody gives $\frac{67}{29}$ the roof $1$. Then $\frac{38}{29}$ must hang under it, which is more than $1$. But what hangs under a roof is $1$ divided by a number that is at least $1$, and this is never more than $1$. So the roof has to be $2$, and the same holds on each floor below. It is exactly $1$ only if a lone $1$ hangs there, and that is Oliver's second tower.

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
3. Two strips give the numbers $2,3,4,2$, and the last bit is five steps long. How many teeth did the wheels have? What stayed the same, and what did not?

::: {.answers}
**Answers.** 1. Two squares of $19$, three of $5$, one of $4$ and four of $1$. So $\frac{43}{19}=[2;3,1,4]$. 2. $3+\frac14=\frac{13}4$, then $2+\frac4{13}=\frac{30}{13}$, then $1+\frac{13}{30}=\frac{43}{30}$. 3. They had $5\cdot67=335$ and $5\cdot29=145$ teeth. The tower and the ratio stay the same. The greatest common divisor is $5$ and not $1$.
:::

## History notes

**How the thing got its name.** Fractions that go on under the line were in use before there was a word for them. John Wallis of Oxford wrote in Latin of a fraction with a denominator that is "continue fractum", continually broken. In his *Treatise of Algebra* of 1685 he put it into English: "a fraction still fracted continually". The name that we use, "continued fraction", stands in an English algebra book by Nathaniel Hammond of 1742. It is a good name for what Urradom does. She breaks the unit, keeps the broken bit, and breaks again.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor History of Mathematics Archive.*

**Gears of a very old clockwork.** The Antikythera Mechanism, an ancient Greek machine that calculated the sky with gears, was discovered in 1901 and is broken into $82$ pieces. Its inscription gives the number $462$ for the planet Venus. Researchers read it as a pair of periods, $289$ and $462$. The Babylonian pair was $720$ and $1151$, and $1151$ is prime, so it would need a wheel with $1151$ teeth. But $289=17\cdot17$ and $462=2\cdot3\cdot7\cdot11$ can be made with small wheels. As ways that lead from the large pair to the small one, the researchers name continued fractions and Euclid's algorithm. They prefer another way for the maker of the machine, since continued fractions do not give the pair for Saturn.

*Source: T. Freeth and others, "A Model of the Cosmos in the ancient Greek Antikythera Mechanism", Scientific Reports 11 (2021), article 5821.*
