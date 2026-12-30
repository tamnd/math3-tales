---
title: The Fraction That Walks in a Ring
form: 2
quote: "We play for food, for money, or for ever. Please choose before we begin."
by: "The seven musicians, on their visiting card"
---

One gold coin cannot be shared among seven musicians, but one can try for a long time.

Professor Abel tried it on a strip of paper. One coin is a hundred pennies. Each musician gets 14, that makes 98, and 2 pennies are left. The man with the triangle found this unfair and wanted his part exactly. So the division had to go on behind the decimal point, and Oliver took over the pencil.

One divides 1 by 7 in small steps. What is left gets a zero at its end, then one looks how often 7 goes into it, writes this digit down, and keeps the remainder. 1 becomes 10, that is once 7, and 3 are left. 3 becomes 30, that is four times 7, and 2 are left. After six digits the remainder is 1 again, as at the beginning. From there on the same must happen again, for the division sees nothing but the remainder.

$$1:7=0.142857\,142857\,142857\ldots$$

Oliver did not notice this, because he was concentrating. The strip went through the kitchen door, over the yard and around the pear tree, and the musicians followed it with their instruments, reading.

::: {.verse}
**The Price of Music**

| One coin for seven! Who can share?
| He wrote the digits, row on row,
| Across the yard and round the pear,
| And still he had some way to go.
|
| The flute, the drum, the violin
| Came after him with patient feet,
| And every time they settled in
| The same six digits would repeat.
:::

## Who comes home on the strip?

The block of digits that comes again and again is called the period, and its length is the **decimal period** of $\tfrac17$. It is six. Professor Abel did not look at the digits, though. He looked at the remainders: 1, 3, 2, 6, 4, 5, and then 1 again.

![Figure 1. The strip of paper. Each remainder gets a zero, sevens are thrown away, and the next remainder is left.](figs/01-en.svg)

To write a zero at the end is to multiply by 10. To take away sevens is to throw away full rounds on a dial with seven stones. So this is the dance of the school, danced on paper. The dancer has the number 10 on his back, he starts on stone 1, and he comes home when the remainder is 1 again. The digits are only the counters of what is thrown away: 1 round, 4 rounds, 2 rounds, 8, 5, 7.

That explains the six. The number of steps until a dancer is home is his **order**, and dancer 10 has the order 6 on the dial of seven. In the same way it goes for each denominator $n$ that has no factor 2 and no factor 5:

$$\text{period of }\tfrac1n=\operatorname{ord}_n(10).$$

The other shares are on the same ring. For three coins one starts at the remainder 3, and gets $3:7=0.428571\ldots$, the same digits, only begun one place later. The six fractions from $\tfrac17$ to $\tfrac67$ are six ways to join one round dance.

![Figure 2. The ring of the division by 7. On the stones are the remainders, at the arrows the digits. Whoever divides 3 by 7 gets on at stone 3.](figs/02-en.svg)

## A large number and a short ring

Oliver now expected that large denominators have long periods. For 101 he had already laid out a second strip.

| Denominator | Fraction | Period | Largest possible |
|---:|---|---:|---:|
| 7 | $0.142857\ldots$ | 6 | 6 |
| 11 | $0.09\,09\ldots$ | 2 | 10 |
| 13 | $0.076923\ldots$ | 6 | 12 |
| 17 | $0.0588235294117647\ldots$ | 16 | 16 |
| 37 | $0.027\,027\ldots$ | 3 | 36 |
| 101 | $0.0099\,0099\ldots$ | 4 | 100 |

The second strip was not needed. There are only $n-1$ remainders that are not 0, so a ring cannot be longer than that. But it can be much shorter. On a prime dial with $p$ stones the order of dancer 10 divides $p-1$. For 101 this leaves 1, 2, 4, 5, 10, 20, 25, 50 and 100. After one step he is on stone 10, and after two steps on stone 100, so 1 and 2 are out. The next number in the list is 4, and it is the right one.

What decides, then? Let us ask the other way round: which primes have the period 2? After two steps dancer 10 has reached 100, and he is home if $100-1=99$ can be divided by $p$. For the period 6 it is $10^6-1=999999$. So one only has to take apart the numbers that are made of nines.

| Steps | The nines, taken apart | Home after so many steps | Home for the first time |
|---:|---|---|---|
| 1 | $9=3\cdot3$ | 3 | 3 |
| 2 | $99=9\cdot11$ | 3, 11 | 11 |
| 3 | $999=27\cdot37$ | 3, 37 | 37 |
| 4 | $9999=9\cdot11\cdot101$ | 3, 11, 101 | 101 |
| 5 | $99999=9\cdot41\cdot271$ | 3, 41, 271 | 41, 271 |
| 6 | $999999=27\cdot7\cdot11\cdot13\cdot37$ | 3, 7, 11, 13, 37 | 7, 13 |

The last column says more than any strip could. Among all the primes, however far one goes, only 41 and 271 have a period of five digits, and only 7 and 13 have one of six.

The nines also give the block itself, for $999999:7=142857$. A million is 999999 and 1 more, so a million sevenths are 142857 whole ones and one seventh more:

$$1000000\cdot\tfrac17=142857+\tfrac17.$$

To multiply by a million is to move the point by six places. Behind the point there is then $\tfrac17$ again, with the same digits as at the beginning. So the block must repeat.

## A road with a tail

Oliver now counted the helpers too, four men who had carried the piano and a boy who had turned the pages. That made twelve to pay. He divided 1 by 12 and got

$$1:12=0.08333\ldots$$

Here the 0 and the 8 never come again. The remainders are 1, 10, 4, 4, 4 and so on. The dancer leaves home, goes to 10 and to 4, stays there, and never comes back to 1. How can that be? On the dial of the school each dancer comes home who can be undone, because no stone has two arrows that arrive at it. But 10 and 12 have the common divisor 2. On the dial of twelve the step of dancer 10 cannot be undone, and stone 4 is reached from 10 and also from 4 itself.

![Figure 3. On the left the remainders for 12: a tail of two steps and then a ring of one stone. On the right those for 7: one ring and no tail.](figs/03-en.svg)

How long is the tail? Let us begin with $1:6=0.1666\ldots$. Since $6=2\cdot3$, the dancer has one foot on the dial of 2 and the other on the dial of 3. After one step he is at 10. This is an even number, so the foot on the dial of 2 stands on stone 0, and from stone 0 no dancer gets away. From now on only the other foot dances, and it makes the ring. The tail has one digit.

For 12 the feet are on the dials of 4 and 3. The first foot goes from 1 to 10, which is stone 2, and then to 100, which is stone 0. So it needs two steps, and the tail has two digits. For $40=8\cdot5$ one looks at 10, 100 and 1000. All of them can be divided by 5, but only 1000 can be divided by 8. The tail has three digits, and then both feet stand on 0. There is no ring, the division stops: $1:40=0.025$.

So one takes the factors 2 and 5 out of $n$. Each step brings $10=2\cdot5$, one factor of each kind. Therefore the tail is as long as the larger of the two exponents: $40=2^3\cdot5^1$ needs 3 steps. The ring belongs to what is left of $n$.

So each fraction ends in a ring or stops, because there are only finitely many remainders. A number like $\pi$ is not a fraction of whole numbers, as one can prove in another way. And a ring always comes from a fraction, as one sees with the nines: the ring of 142857 is $\tfrac{142857}{999999}$. So the digits of $\pi$ never settle into a ring.

## How many good dials are there?

For 7 and 17 the period is as long as it can be. There dancer 10 visits all the stones except 0. He is a **primitive root**, as such a dancer was called when he swept the yard. Up to 100 this happens for nine primes: 7, 17, 19, 23, 29, 47, 59, 61 and 97.

![Figure 4. The primes from 3 to 97 without 5. The white column is $p-1$, the coloured part is the period. The nine orange columns are full.](figs/04-en.svg)

Does the list go on without end? The computer finds more and more. Of the 9592 primes below 100000, dancer 10 visits all the stones on 37.7 percent, and dancer 2 on 37.6 percent. The share hardly moves any more.

![Figure 5. The share of the primes on whose dial dancer 10 visits everything, counted up to each place. The scale begins at 30 percent. The dashed line is Artin's guess.](figs/05-en.svg)

The computer shows a pattern, but it gives no reason. In 1927 Emil Artin said what he believed: each whole number $a$ is a primitive root for infinitely many primes, if $a$ is not $-1$ and not a square. He could even say how large the share should be, for 10 and for 2 about 37.4 percent. One sees why the exceptions are needed. On a dial with $p$ stones the number $-1$ is stone $p-1$, and this dancer is home after two steps, because $(-1)\cdot(-1)=1$. And dancer 4 is dancer 2 in jumps of two, so on each odd prime dial he is home at half-time at the latest.

A proof is much harder. In 1967 Christopher Hooley proved the conjecture, but he had to assume a second one that nobody has proved, the Riemann hypothesis in a wider form. In 1986 Roger Heath-Brown needed no assumption. He showed that among the primes $a$ at most two can fail. So at least one of the dancers 2, 3 and 5 sweeps infinitely many prime dials, but he could not say which one.

In October 2026 a preprint appeared that claims a proof for every $a$ that Artin allowed. How large the share is, it does not say. A preprint is a text that no journal has checked yet. Others have written this proof out for a computer program that checks each step, and they report that the program accepts it. We know of no journal that has printed it yet.

## The road so far

![Figure 6. The strip, the ring, the nines, the tail and the open question.](figs/06-en.svg)

::: {.verse}
**What the Pencil Does**

| You write a nought, and dancer Ten
| Has taken one more step outside.
| You write a digit down, and then
| Some rounds of stones are set aside.
|
| And if the One comes back, you know
| That he is home. Now look once more:
| The digits, standing in a row,
| Begin again just as before.
:::

In the end each musician got 14 pennies, and the man with the triangle got the 2 that were left, because his part had been the most difficult one. When they had gone, it was quiet, and one could hear the clock on the wall. Its hand went around in twelve steps, always one hour further. Outside on the dial with the thirteen stones dancer 2 still went around, also in twelve steps, and always twice as far. Alice looked from one to the other. Could it be that the two dances are the same?

## The mathematical secret

> **The period is an order.** Let $n\ge2$ have no common divisor with 10 except 1. Then the digits of $\tfrac1n$ repeat from the first digit on, and the length of the shortest period is
>
> $$\operatorname{ord}_n(10),\quad\text{the least }k\ge1\text{ with }n\mid10^k-1.$$
>
> If $10^k-1=n\cdot c$, then $c$, written with $k$ digits, is the block that repeats.
>
> **The longest period.** For a prime $p\ne2,5$ the period divides $p-1$. It is equal to $p-1$ exactly when 10 is a primitive root modulo $p$.
>
> **Artin's conjecture.** Each integer $a$ that is not $-1$ and not a square is a primitive root modulo infinitely many primes. A proof was announced in October 2026. We know of no journal that has printed it yet.

The sign $n\mid m$ means that $n$ divides $m$. The block may begin with zeros: for $n=13$ one has $999999:13=76923$, and written with six digits this is 076923. In another number system with the base $b$ the period of $\tfrac1n$ is $\operatorname{ord}_n(b)$, if $n$ and $b$ have no common divisor.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Remainders of $1:n$ | Dancer 10 on a strip of paper | Why the digits repeat |
| Period $=\operatorname{ord}_n(10)$ | The ring that one can join anywhere | Knowing the length without dividing |
| $10^k-1$ | Rows of nines, taken apart | Finding all primes with a given period |
| Factors 2 and 5 | A road with a tail | Why $\tfrac1{12}$ starts with other digits |
| Artin's conjecture | A curve that hardly moves | A pattern is not a proof |

## Think about it

1. $21=3\cdot7$. How long is the period of $\tfrac1{21}$, and why not twice as long as that of $\tfrac17$?
2. What do the digits of $\tfrac1{14}$ look like: how long is the tail, how long is the ring?
3. The twelve fractions from $\tfrac1{13}$ to $\tfrac{12}{13}$ have the period 6. How many different rings are there, and which remainders are on the ring of $\tfrac2{13}$?

::: {.answers}
**Answers.** 1. With one foot on the dial of 3 dancer 10 is home at each beat, on the dial of 7 every 6 beats. Both feet are home after 6, so the period is 6. In fact $\tfrac1{21}=0.047619\ldots$. 2. $14=2\cdot7$, so the tail has one digit and the ring six: $0.0\,714285\,714285\ldots$. 3. There are two rings of six. On that of $\tfrac2{13}$ are the remainders 2, 7, 5, 11, 6 and 8, and the digits are 153846.
:::

## History notes

**The conjecture in a diary.** Emil Artin told his conjecture to the mathematician Helmut Hasse on 27 September 1927. We know the day because Hasse wrote it down in his diary. Artin would have been good company for the seven musicians, too: he played the flute, the harpsichord and the clavichord, and it is said that he loved music as much as mathematics.

*Source: J. J. O'Connor and E. F. Robertson, "Emil Artin", MacTutor History of Mathematics Archive. For the results of 1967 and 1986: S. Li and C. Pomerance, "Primitive roots: a survey". For 2026: OpenAI, "Primitive roots for every admissible integer base", preprint of 4 October 2026, and "Artin's Second Conjecture", Wolfram MathWorld.*

**The man who wrote even longer.** William Shanks lived at a private boarding school in the north of England and used his free hours for calculating digits. In the morning he calculated new ones, and in the afternoon he checked them. In 1873 he printed $\pi$ with 707 places. Much later it was found that he had left out two terms and that only the first 527 places were right. With $\pi$ no ring comes to help, so nobody can see from the digits before that something is wrong. Oliver on his strip would have noticed an error after six places, if he had looked up once.

*Source: J. J. O'Connor and E. F. Robertson, "William Shanks", MacTutor History of Mathematics Archive.*
