---
title: The Quick Answer That May Be Wrong
form: 2
quote: "I asked two people, and both of them said no. I have never had such good permission."
by: "Oliver, about the last pear of the year"
---

The last pear of the year hung on Pirrakarr's tree, and Oliver asked if he might have it. "No," said Pirrakarr. "No," said Alice, who had seen it first. Oliver thought for a moment. In this valley a no was written as $-1$. He had two of them, and he multiplied. Then he ate the pear.

Pirrakarr had come out in order to help them with a question from the other hill: is $2$ a square on a dial with $15$ marks? The law speaks about primes only, and $15$ is $3\cdot5$. "So ask the $3$ and the $5$," he had just said, "and multiply what they answer." Now he looked at the stalk in Oliver's hand and was no longer sure of his advice.

May one multiply two noes and call it a yes?

![Figure 1. Two noes, and Oliver's way of dealing with them.](figs/01-en.svg)

::: {.verse}
**The Last Pear**

| "Not yours," the keeper of the tree
|   said firmly from his door.
| "Not yours," said Alice. "Can't you see
|   that I was here before?"
|
| He multiplied. "That makes a yes,"
|   he said, and took a bite.
| "There may be other rules, I guess,
|   but none that tastes so right."
:::

## A dial with two masters

A number on the dial with $15$ marks is known if one knows where it stands on the dial of $3$ and on the dial of $5$. That was the Chinese remainder theorem. With squares it is the same. If $a$ stops at the place of $x^2$ on the large dial, then it does so on both small ones. And if it is a square on both small dials, the two roots can be put together to one root for $15$. Take $4$. On the dial of $3$ it stops at $1$, which is $1\cdot1$, and on the dial of $5$ it is $2\cdot2$. Now look for a number that stops at $1$ on the dial of $3$ and at $2$ on the dial of $5$. That is $7$, and indeed $7\cdot7=49$ stops at $4$ on the dial of $15$. So $a$ is a square for $15$ if both say yes, and only then.

Let us ask all numbers that have no common factor with $15$. For the others, $3$ or $5$ would answer $0$, which is neither yes nor no. A plus is a yes, a minus is a no, and we also multiply, as Oliver does.

| $a$ | For $3$ | For $5$ | Multiplied | A square for $15$? |
|:---:|:---:|:---:|:---:|:---|
| 1 | $+$ | $+$ | $+$ | yes |
| 2 | $-$ | $-$ | $+$ | no |
| 4 | $+$ | $+$ | $+$ | yes |
| 7 | $+$ | $-$ | $-$ | no |
| 8 | $-$ | $-$ | $+$ | no |
| 11 | $-$ | $+$ | $-$ | no |
| 13 | $+$ | $-$ | $-$ | no |
| 14 | $-$ | $+$ | $-$ | no |

There is Oliver's pear, in the rows of $2$ and $8$. Two noes have become a plus, and it is not true. But look at the minus signs. Where the product is $-1$, one of the two has said no, and one no is enough. So the product is a judge with an odd habit. When it says no, that is certain, and when it says yes, that means "perhaps".

![Figure 2. The dial with fifteen marks. For 2 and 8 the product says yes, but they are no squares.](figs/02-en.svg)

Professor Abel told them that the product has a name. For an odd number $n$, one asks each of its prime factors about $a$ and multiplies the answers. If a prime divides $n$ twice, it is asked twice. The result is called the **Jacobi symbol**, and it is written $\left(\frac an\right)$, just like the sign for primes. For a prime $n$ it is the old sign. It is no fraction either. If $a$ and $n$ have a common factor, it is $0$, because the prime that divides both answers $0$.

"And what does one want with a judge who is right only when he says no?" asked Alice.

## The law does not notice

To know the symbol by its definition, one has to take $n$ apart into primes. There are numbers with three hundred digits that nobody has taken apart yet. But what if one could get the symbol without the primes?

Try to swap the numbers in $\left(\frac{77}{15}\right)$. We have $77=7\cdot11$ and $15=3\cdot5$. The signs of products multiply, so four pairs of primes must be swapped: $7$ with $3$, $7$ with $5$, $11$ with $3$, $11$ with $5$. A swap changes the sign only if both primes leave $3$ when they are divided by $4$. That happens for $7$ with $3$ and for $11$ with $3$. Two changes cancel each other. So $\left(\frac{77}{15}\right)=\left(\frac{15}{77}\right)$.

In general, let $A$ of the primes above and $B$ of the primes below leave $3$ when they are divided by $4$. The sign changes $A\cdot B$ times, and that is odd only if $A$ and $B$ are both odd.

Can one see without the primes whether $A$ is odd? Multiply the primes above one by one and watch the remainder. A prime that leaves $1$ does not change it. A prime that leaves $3$ changes $1$ into $3$, and $3$ into $1$, for $3\cdot3=9$. So after an odd number of threes the whole number leaves $3$, and after an even number it leaves $1$. The number $77$ has two threes and leaves $1$, and $15$ has one and leaves $3$. So the sign changes if both whole numbers leave $3$ when they are divided by $4$, and otherwise it stays. That is the old law, and nobody has to know the primes.

![Figure 3. Four pairs of primes for 77 and 15, with the remainders after division by 4. The sign changes twice, and so it stays.](figs/03-en.svg)

The rule for $2$ survives in the same way. Above $n$ the number $2$ gives a plus if $n$ leaves $1$ or $7$ when it is divided by $8$, and a minus if it leaves $3$ or $5$. Again one multiplies remainders. Two factors with a minus make a plus, since $3\cdot3=9$, $3\cdot5=15$ and $5\cdot5=25$ leave $1$ or $7$. A minus and a plus make a minus, since for example $3\cdot7=21$ leaves $5$.

## Down the stairs

On the first day we wanted to know if $219$ is a square for $383$, and we first had to take $219$ apart. Now a longer staircase: is $1001$ a square for $9907$? This number is prime. Oliver had divided it by all primes below $100$, and that is enough, because $100\cdot100$ is larger. We do three things, again and again. We take out the twos, swap, and reduce.

| Symbol | What we do | Sign |
|:---|:---|:---:|
| $\left(\frac{1001}{9907}\right)$ | $1001$ leaves $1$: swap, and $9907$ stops at $898$ | $+$ |
| $\left(\frac{898}{1001}\right)$ | $898=2\cdot449$, and $1001=8\cdot125+1$ | $+$ |
| $\left(\frac{449}{1001}\right)$ | $449$ leaves $1$: swap, and $1001$ stops at $103$ | $+$ |
| $\left(\frac{103}{449}\right)$ | $449$ leaves $1$: swap, and $449$ stops at $37$ | $+$ |
| $\left(\frac{37}{103}\right)$ | $37$ leaves $1$: swap, and $103$ stops at $29$ | $+$ |
| $\left(\frac{29}{37}\right)$ | $29$ leaves $1$: swap, and $37$ stops at $8$ | $+$ |
| $\left(\frac{8}{29}\right)$ | $8=2\cdot2\cdot2$, and $29=8\cdot3+5$: three changes | $-$ |

The answer is no, $1001$ is no square for $9907$. At no step did anybody notice that $1001$ is $7\cdot11\cdot13$. The numbers shrink as they do when one looks for a common factor by dividing again and again. Even with three hundred digits there are only a few thousand steps, which a computer does before one has sat down.

And the bad habit? On the way there are numbers that are not prime, such as $1001$ below in the second row. This does no harm. We never say there that something is a square. We only say that one symbol is equal to the next. At the end we have the symbol with which we began, and below it stands a prime. There one can also trust a yes.

![Figure 4. The staircase from 9907 down to 8. Each step is a swap and a reduction, or takes out a 2.](figs/04-en.svg)

## What a wrong answer is good for

Pirrakarr said that he would like a judge better who could be caught when he was wrong. Oliver, who had some experience with being caught, had an idea.

There is a second way to ask a prime $n$ about $a$. By Euler's test the power $a^{\frac{n-1}2}$ stops at $1$ or at $-1$, and that is the sign. This too can be calculated quickly, by squaring again and again. If $n$ is prime, the staircase and the power must give the same. So if they do not, $n$ is not prime! Let us look at $15$, where $\frac{n-1}2=7$ and $-1$ is the place $14$.

| $a$ | Symbol by the staircase | $a^7$ stops at | |
|:---:|:---:|:---:|:---|
| 2 | $1$ | 8 | caught |
| 4 | $1$ | 4 | caught |
| 7 | $-1$ | 13 | caught |
| 14 | $-1$ | 14 | not caught |

Take $893$. The symbol of $2$ is $-1$, because $893=8\cdot111+5$. If $893$ were prime, $2^{446}$ would stop at $-1$, that is, at the place $892$. But it stops at $747$. So $893$ is not prime, and we know this without knowing a single factor. One question may fail, as $14$ shows. But if $n$ is not prime, then at least half of all numbers without a common factor with $n$ catch it. This we take on trust here, and its proof belongs to a later chapter. Whoever asks twenty numbers chosen at random overlooks a number that is not prime at most once in a million times.

![Figure 5. Two ways to ask 893 about the number 2. For a prime they would agree.](figs/05-en.svg)

And how often is a yes false? If $n$ is the product of two different odd primes, said the professor, it is every second time. Who knows the two primes can tell the true yes from the false one. For all others no quick way has been published until this year, 2026, and there are secret codes that rely on it.

![Figure 6. The 828 numbers without a common factor with 893 = 19 times 47. The symbol cannot tell the two blue fields apart.](figs/06-en.svg)

## The road so far

![Figure 7. The road so far.](figs/07-en.svg)

::: {.verse}
**Swap and Reduce**

| Swap the two and make it small,
|   cast the twos away,
| and no factor, none at all,
|   need be found today.
|
| If the answer is a no,
|   it is no for good.
| If it's yes, then do not go
|   further than you should.
:::

Oliver gave Alice the stalk and the pips, which was all he had left, and she planted them. It would take about seven years, said Pirrakarr, and then the question of the pear could be put again.

He had thought about something else. All these days one dial had been asked about many numbers. On the other hill, at the back, there was said to be a door at which it was the other way round. Over it stood a single formula, $n^2+1$, and all sorts of primes came to it. Others had never been seen there. Which primes come, and who sends the others away?

## The mathematical secret

> **Jacobi symbol:** let $n=p_1p_2\cdots p_r$ be an odd positive integer, taken apart into primes. For an integer $a$
> $$\left(\frac an\right)=\left(\frac a{p_1}\right)\left(\frac a{p_2}\right)\cdots\left(\frac a{p_r}\right).$$
> It is $0$ if $a$ and $n$ have a common factor, and otherwise $1$ or $-1$.
>
> **What it says:** if $\left(\frac an\right)=-1$, then $a$ is not a square modulo $n$. If it is $1$ and $n$ is not prime, $a$ may be a square or not.
>
> **The law again:** for odd positive integers $m$ and $n$ without a common factor
> $$\begin{gathered}\left(\frac mn\right)\left(\frac nm\right)=(-1)^{\frac{m-1}2\cdot\frac{n-1}2},\\ \left(\frac{-1}n\right)=(-1)^{\frac{n-1}2},\qquad\left(\frac2n\right)=(-1)^{\frac{n^2-1}8}.\end{gathered}$$

The primes $p_1,\dots,p_r$ need not be different: for $n=9$ the prime $3$ is asked twice. Each symbol on the right is $1$ for a square on the dial of that prime and $-1$ for a number that is none. It is not a fraction. The exponent $\frac{n^2-1}8$ is even if $n$ leaves $1$ or $7$ when it is divided by $8$, and odd if it leaves $3$ or $5$. For $n=7$ it is $6$, and for $n=3$ it is $1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Multiply the answers | Oliver's pear | Makes one symbol for a number that is not prime |
| No is certain | One no is enough | Lets us trust $-1$ |
| Yes is "perhaps" | $2$ and $8$ on the dial with 15 marks | Warns us of $1$ |
| Threes cancel in pairs | Two changes for $77$ and $15$ | Keeps the law without the primes |
| Twos out, swap, reduce | The staircase from $9907$ to $8$ | Finds the symbol quickly |
| Two ways to ask | $747$ instead of $892$ | Shows that a number is not prime |

## Think about it

1. Find $\left(\frac{21}{55}\right)$ with the staircase, without taking a number apart, except for the twos. Is $21$ a square for $55$?
2. Is $5$ a square on the dial with $21$ marks? What does the symbol say, and what do $3$ and $7$ say?
3. For $n=9$ the symbol is $1$ for each $a$ without a common factor. Why? Which of these numbers are squares for $9$?

::: {.answers}
**Answers.** 1. $21$ leaves $1$ when it is divided by $4$, so we swap: $55$ stops at $13$, and we have $\left(\frac{13}{21}\right)$. We swap again: $21$ stops at $8$, and we have $\left(\frac8{13}\right)$. As $13$ leaves $5$ when it is divided by $8$, the sign changes three times. The symbol is $-1$, and a no is certain. 2. The symbol is $1$. But $5$ stops at $2$ on the dial of $3$, and that is no square, and on the dial of $7$ the squares are $1$, $2$ and $4$. Both say no, so $5$ is no square for $21$. 3. The prime $3$ is asked twice and gives the same answer twice, and a sign times itself is $1$. The squares are only $1$, $4$ and $7$. So $2$, $5$ and $8$ get a false yes.
:::

## History notes

**An agreeable relief.** Carl Gustav Jacob Jacobi introduced this symbol in a paper in the autumn of 1837. Gauss had already found that a sign can be calculated by a chain of divisions. Jacobi remarked that this way does not need primes at all: it still works if the two numbers are only free of common factors. He made similar symbols for cubes and fourth powers as well, and wrote that the use of symbols generalized in this way "affords, with some practice, agreeable relief". That was meant for people with a pen. A computer that asks a number of three hundred digits is relieved of the same work: nobody has to take the number apart.

*Source: E. Bach and B. Sandlund, "On Euclidean Methods for Cubic and Quartic Jacobi Symbols", arXiv 1807.07719, 2018, section 3, which quotes Jacobi's paper of 1837.*
