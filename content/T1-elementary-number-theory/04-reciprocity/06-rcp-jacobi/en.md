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

| "Not yours," the keeper of the pear
|   said firmly from his door.
| "Not yours," said Alice from the stair,
|   as she had said before.
|
| "A no times no," said Oliver,
|   "is yes, as people know."
| He ate. And both of them aver
|   that each had told him no.
:::

## A dial with two masters

A number on the dial with $15$ marks is known if one knows where it stands on the dial of $3$ and on the dial of $5$. That was the Chinese remainder theorem. With squares it is the same. If $a$ stops at the place of $x^2$ on the large dial, then it does so on both small ones. And if it is a square on both small dials, the two roots can be put together to one root for $15$. So $a$ is a square for $15$ if both say yes, and only then.

Let us ask all numbers that have no common factor with $15$. A plus is a yes, a minus is a no, and we also multiply, as Oliver does.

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

There is Oliver's pear, in the rows of $2$ and $8$. Two noes have become a plus, and it is not true. But look at the minus signs. Where the product is $-1$, one of the two has said no, and one no is enough. So the product is a judge with an odd habit. Its no is certain. Its yes only means "perhaps".

![Figure 2. The dial with fifteen marks. For 2 and 8 the product says yes, but they are no squares.](figs/02-en.svg)

Professor Abel told them that the product has a name. For an odd number $n$, one asks each of its prime factors about $a$ and multiplies the answers. If a prime divides $n$ twice, it is asked twice. The result is called the **Jacobi symbol**, and it is written $\left(\frac an\right)$, just like the sign for primes. For a prime $n$ it is the old sign. It is no fraction either. If $a$ and $n$ have a common factor, it is $0$, because the prime that divides both answers $0$.

"And what does one want with a judge who is right only when he says no?" asked Alice.

## The law does not notice

To know the symbol by its definition, one has to take $n$ apart into primes. For a number with three hundred digits nobody can do that. But what if one could get the symbol without the primes?

Try to turn $\left(\frac{77}{15}\right)$ over. We have $77=7\cdot11$ and $15=3\cdot5$. The signs of products multiply, so four pairs of primes must be turned: $7$ with $3$, $7$ with $5$, $11$ with $3$, $11$ with $5$. A turn changes the sign only if both primes leave $3$ on division by four. That happens for $7$ with $3$ and for $11$ with $3$. Two changes cancel each other. So $\left(\frac{77}{15}\right)=\left(\frac{15}{77}\right)$.

In general, let there be $A$ primes above that leave $3$, and $B$ primes below. The sign changes $A\cdot B$ times, and that is odd only if $A$ and $B$ are odd. Now comes the point at which the primes can go home. Two numbers that leave $3$ have a product that leaves $1$, for $3\cdot3=9$. The threes cancel in pairs. So $A$ is odd exactly when the whole number on top leaves $3$, and $B$ is odd exactly when the whole number below leaves $3$. The sign changes if both numbers leave $3$ on division by four, and otherwise it does not. That is word for word the old law, and nobody has to know the primes.

![Figure 3. Four pairs of primes for 77 and 15. The sign changes twice, and so it stays.](figs/03-en.svg)

The rule for $2$ survives in the same way. On top of $n$ the number $2$ gives a plus if $n$ leaves $1$ or $7$ on division by eight, and a minus if it leaves $3$ or $5$. Two factors that give a minus have a product that leaves $1$ or $7$, since $3\cdot3=9$, $3\cdot5=15$ and $5\cdot5=25$.

## Down the stairs

On the first day we wanted to know if $219$ is a square for $383$, and we first had to take $219$ apart. Now a longer staircase: is $1001$ a square for the prime $9907$? We do three things, again and again. We take out the twos, turn over, and reduce.

| Symbol | What we do | Sign |
|:---|:---|:---:|
| $\left(\frac{1001}{9907}\right)$ | $1001$ leaves $1$: turn, and $9907$ stops at $898$ | $+$ |
| $\left(\frac{898}{1001}\right)$ | $898=2\cdot449$, and $1001$ leaves $1$ by eight | $+$ |
| $\left(\frac{449}{1001}\right)$ | $449$ leaves $1$: turn, and $1001$ stops at $103$ | $+$ |
| $\left(\frac{103}{449}\right)$ | turn, and $449$ stops at $37$ | $+$ |
| $\left(\frac{37}{103}\right)$ | turn, and $103$ stops at $29$ | $+$ |
| $\left(\frac{29}{37}\right)$ | turn, and $37$ stops at $8$ | $+$ |
| $\left(\frac{8}{29}\right)$ | $8=2\cdot2\cdot2$, and $29$ leaves $5$ by eight: three changes | $-$ |

The answer is no, $1001$ is no square for $9907$. At no step did anybody notice that $1001$ is $7\cdot11\cdot13$. The numbers shrink as they do when one looks for a common factor by dividing again and again. Even with three hundred digits there are only a few thousand steps, which a computer does before one has sat down.

And the bad habit? On the way there are numbers that are not prime, such as $1001$ below in the second row. This does no harm. We never say there that something is a square. We only say that one symbol is equal to the next. At the end we have the symbol with which we began, and it stands over a prime. There a yes is a yes.

![Figure 4. The staircase from 9907 down to 8. Each step is a turn and a reduction.](figs/04-en.svg)

## What a wrong answer is good for

Pirrakarr said that he would like a judge better who could be caught when he was wrong. Oliver, who had some experience with being caught, had an idea.

There is a second way to ask a prime $n$ about $a$. By Euler's criterion the power $a^{\frac{n-1}2}$ stops at $1$ or at $-1$, and that is the sign. This too can be calculated quickly, by squaring again and again. If $n$ is prime, the staircase and the power must give the same. So if they do not, $n$ is not prime! Let us look at $15$, where $\frac{n-1}2=7$ and $-1$ is the place $14$.

| $a$ | Symbol by the staircase | $a^7$ stops at | |
|:---:|:---:|:---:|:---|
| 2 | $1$ | 8 | caught |
| 4 | $1$ | 4 | caught |
| 7 | $-1$ | 13 | caught |
| 14 | $-1$ | 14 | not caught |

Take $893$. The symbol of $2$ is $-1$, and that is the place $892$. But $2^{446}$ stops at $747$. So $893$ is not prime, and we know this without knowing a single factor. One question may fail, as $14$ shows. But if $n$ is not prime, then at least half of all numbers without a common factor with $n$ catch it. This we take on trust here, and its proof belongs to a later chapter. Whoever asks twenty numbers chosen at random overlooks a number that is not prime at most once in a million times.

![Figure 5. Two ways to ask 893 about the number 2. For a prime they would agree.](figs/05-en.svg)

Then the professor took out a sheet with four fields. If $n$ is the product of two different odd primes, he said, each pair of answers appears equally often. In half of all cases the symbol is $1$, and only in half of these is there a square. Who knows the two primes can tell the true yes from the false one at once. Who does not know them has the symbol and nothing else. Until this year, 2026, nobody has found a quick way, and there are secret codes that rely on it.

![Figure 6. The 828 numbers without a common factor with 893 = 19 times 47. The symbol cannot tell the two blue fields apart.](figs/06-en.svg)

## The road so far

![Figure 7. The road so far.](figs/07-en.svg)

::: {.verse}
**Turn It Over**

| Turn it over, make it small,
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

The primes $p_1,\dots,p_r$ need not be different: for $n=9$ the prime $3$ is asked twice. Each symbol on the right is $1$ for a square on the dial of that prime and $-1$ for a number that is none. It is not a fraction.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Multiply the answers | Oliver's pear | Makes one symbol for a number that is not prime |
| No is certain | One no is enough | Lets us trust $-1$ |
| Yes is "perhaps" | $2$ and $8$ on the dial with 15 marks | Warns us of $1$ |
| Threes cancel in pairs | Two changes for $77$ and $15$ | Keeps the law without the primes |
| Twos out, turn, reduce | The staircase from $9907$ to $8$ | Finds the symbol quickly |
| Two ways to ask | $747$ instead of $892$ | Shows that a number is not prime |

## Think about it

1. Find $\left(\frac{21}{55}\right)$ with the staircase, without taking a number apart, except for the twos. Is $21$ a square for $55$?
2. Is $5$ a square on the dial with $21$ marks? What does the symbol say, and what do $3$ and $7$ say?
3. For $n=9$ the symbol is $1$ for each $a$ without a common factor. Why? Which of these numbers are squares for $9$?

::: {.answers}
**Answers.** 1. $21$ leaves $1$, so turn: $55$ stops at $13$, and we have $\left(\frac{13}{21}\right)$. Turn: $21$ stops at $8$, and we have $\left(\frac8{13}\right)$. As $13$ leaves $5$ on division by eight, the sign changes three times. The symbol is $-1$, and a no is certain. 2. The symbol is $1$. But $5$ stops at $2$ on the dial of $3$, and that is no square, and on the dial of $7$ the squares are $1$, $2$ and $4$. Both say no, so $5$ is no square for $21$. 3. The prime $3$ is asked twice and gives the same answer twice, and a sign times itself is $1$. The squares are only $1$, $4$ and $7$. So $2$, $5$ and $8$ get a false yes.
:::

## History notes

**An agreeable relief.** Carl Gustav Jacob Jacobi introduced this symbol in a paper in the autumn of 1837. Gauss had already found that a sign can be calculated by a chain of divisions. Jacobi remarked that this way does not need primes at all: it still works if the two numbers are only free of common factors. He made similar symbols for cubes and fourth powers as well, and wrote that the use of symbols generalized in this way "affords, with some practice, agreeable relief". That was meant for people with a pen. A computer that asks a number of three hundred digits is relieved of the same work: nobody has to take the number apart.

*Source: E. Bach and B. Sandlund, "On Euclidean Methods for Cubic and Quartic Jacobi Symbols", arXiv 1807.07719, 2018, section 3, which quotes Jacobi's paper of 1837.*
