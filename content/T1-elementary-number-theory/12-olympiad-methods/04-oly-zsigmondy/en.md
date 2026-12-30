---
title: Each Year a New Face
form: 2
quote: "I believe what I see, and for that reason I never look twice."
by: "Pirrakarr, who hangs the portraits on the fourth landing"
---

On the fourth landing a year does not last long. It is over as soon as old Pirrakarr has plaited one rope, and then it is time for the guests. In year $n$ the prime factors of $2^n-1$ come to dinner. If a guest has never been there before, his portrait is hung on the wall. Pirrakarr was just driving in a nail for the sixth year, and on the frame he had already written *The new one*.

There was one more door on this landing, and on it was a question: *In which years does the guest 3 dine alone?* "In the second," said Pirrakarr. "I was there. After that somebody new came each year. Whether 3 will ever dine alone again, one must wait and see."

Alice looked at the wall, and up the stair, where there was room for a great many frames. How long is one to wait, if the question is about all years? And does a new face really come each time?

![Figure 1. The wall after the fifth year. The frame for the sixth year is already hanging.](figs/01-en.svg)

## Four portraits and a nail

Up to now this had happened. In the first year $2^1-1=1$, and since 1 has no prime factor, nobody came and nothing was cooked.

| Year $n$ | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| $2^n-1$ | 3 | 7 | 15 | 31 |
| Guests | 3 | 7 | 3, 5 | 31 |
| New face | 3 | 7 | 5 | 31 |

"Four years, four new faces," said Oliver. "That is a law." Pirrakarr nodded. He plaited, tied the end, and the sixth year was over. $2^6-1=63=3\cdot3\cdot7$. There was a knock, and in came 7, whom everybody knew. After him came 3, and after 3, with a different hat, 3 again.

Nobody new came. Pirrakarr stood before the empty frame for a while. "So it is over," he said. "Nobody new will come any more." He took down his hammer and gave the nails away. The cat Euclid got into the frame, which was just the right size, and stayed there.

::: {.verse}
**The Empty Frame**

| They hung a frame for someone new.
|     The six o'clock bell rang.
| There came a seven, a three, a three,
|     And empty it would hang,
|
| But Euclid, who is not a prime,
|     Climbed in and curled up tight.
| "At last," he thought, "a work of art
|     That sleeps here every night."
:::

![Figure 2. The sixth year. There are three guests and no new face, for one of the guests came twice.](figs/02-en.svg)

And the next evening somebody had to stoop in the doorway. It was 127, who is prime himself, and whom nobody had ever seen. "It goes on!" cried Pirrakarr. "Every year from now on!" In two evenings he had believed *always*, and then *never*, and then *always* again. Whoever only looks can do no better.

## When does a guest come back?

Let us ask each guest when he comes. On the first landing we walked round a dial by doubling. On the dial of 7 we go from 1 to 2, to 4 and back to 1, so 7 divides $2^n-1$ after 3 steps, after 6, after 9, and in no other year. The number of steps until the first return was called the order of 2. Here it is the year of the first visit.

![Figure 3. Six of the guests over the first twenty years. A guest who came first in year d comes again in each multiple of d. The first visit is drawn large.](figs/03-en.svg)

So each guest keeps his own time. The guest 3 comes every second year, 5 every fourth, 31 every fifth. A prime is a **new face** in year $n$ if the order of 2 on its dial is exactly $n$. In year 6 we would need a prime with a walk of six steps, and none was there.

The first landing also told us that the order of 2 divides $p-1$. So a new face in year $n$ is one more than a multiple of $n$. That helps us look for it. In year 11 the only possible faces are among 12, 23, 34, 45, 56, 67, 78, 89 and so on, and of these eight only 23, 67 and 89 are primes. We need not try 3, 5, 7 or 13 at all. And indeed $2^{11}-1=2{,}047=23\cdot89$, two new faces at once.

![Figure 4. Looking for the faces of year 11. A new face is one more than a multiple of 11, and a prime. Of the three that are left, two divide 2,047.](figs/04-en.svg)

## Divide out the old ones

One can see where a new face should be without knowing it. Take year 10. The old guests are those of the years that divide 10. Year 2 sends 3, year 5 sends 31. We divide them out:

$$1{,}023:3:31=11$$

Something is left, and here it is a new face. What is left when the shares of all earlier years that divide $n$ are divided out is called the *share* of year $n$. So we work from the first year up. The share of year 2 is 3, of year 3 it is 7, of year 4 it is $15:3=5$, and of year 6 it is $63:(3\cdot7)=3$, the second 3. The years 2, 3, 4 and 6 divide 12, and so the share of year 12 is $4{,}095:(3\cdot7\cdot5\cdot3)=13$.

| Year $n$ | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $2^n-1$ | 63 | 127 | 255 | 511 | 1,023 | 2,047 | 4,095 |
| Old shares divided out | 3, 7 | none | 3, 5 | 7 | 3, 31 | none | 3, 7, 5, 3 |
| Share of the year | 3 | 127 | 17 | 73 | 11 | 2,047 | 13 |
| New face | none | 127 | 17 | 73 | 11 | 23, 89 | 13 |

![Figure 5. The numbers of the years 6, 10 and 12 as blocks. The grey blocks are the shares of earlier years. The coloured block is the share of the year itself. It is orange if a new face is in it. In year 6 it is blue, for there is only an old guest in it.](figs/05-en.svg)

In year 6 something is left too, namely 3. But it is an old guest. How could he get into the share of a later year? Karrdom's rule on the second landing knows it. The three sits once in $2^2-1$. If we go from year 2 to year $2\cdot3$, the exponent gets a three, so the depth grows by one. This second 3 belongs to no earlier year, and it falls into the share of year 6.

Let us watch the guest 7. He first came in year 3, with one seven.

1. He comes again in the years 6, 9, 12, 15 and 18. The exponent $n$ has no factor 7 there, so the depth stays one. That one seven already belongs to the share of year 3, and nothing of it is left over.
2. In year $3\cdot7=21$ the exponent gets a factor 7, and the depth grows to two. The second seven belongs to no earlier year. So it falls into the share of year 21.
3. The count agrees: $2^{21}-1=7\cdot7\cdot127\cdot337$. Divide out the 7 of year 3 and the 127 of year 7, and the share $7\cdot337$ is left. The old guest is in it once, and 337 is new.

It is the same for each old guest $p$ who first came in year $d$. He slips in only in the years $d\cdot p$, $d\cdot p\cdot p$ and so on, and each time only once. And since $d$ divides $p-1$, all the primes in $d$ are smaller than $p$. So $p$ is the *largest* prime factor of the year. A year has only one largest prime factor, so no more than one old guest can slip in.

## Too large for one old guest

Now we know what a year without a new face must look like. Its share would have to be a single old guest, the largest prime factor of $n$. In year 6 this is just what happened: the share is 3, and the largest prime factor of 6 is 3. If the share is larger than that, something else must be in it, and this can only be a new face.

![Figure 6. The share of each year beside the largest prime factor of the year, up to 30. The scale counts doublings, so five lines up means 32 times as much. Only in year 6 are the two equal.](figs/06-en.svg)

The shares go up and down, but on the whole they shoot up, while the largest prime factor of $n$ is never larger than $n$ itself. The share of year 7 is 127 against 7. The share of year 29 is above five hundred million against 29. The smallest share after year 6 is the 11 of year 10, and there the old guest would be 5. Up to 30 the picture shows it. That the share wins in *all* later years was proved in 1886 by the Danish mathematician Bang. His estimate is long, and we take it from him on trust. We take one more thing on trust, namely that the old shares divide out without a remainder in every year. Up to year 30 a computer has tried both.

So the wall has a law, and the law has a hole: a new face comes in each year from the second on, except in year 6.

Now the door can be answered, and nobody has to wait. After the second year 3 is no longer new. In each later year but the sixth somebody new sits at the table, so 3 is not alone. In the sixth year 7 is there. The guest 3 dines alone only in year 2. In signs: $2^n-1=3^k$ with $k\ge1$ happens only for $2^2-1=3$. Alice wrote *2* on the door, and it opened. And as a present on top we get this: the primes never come to an end, for otherwise there would one day be nobody left who could be new.

## Other houses, other holes

Is it the same if one dines by $3^n-1$, or by $5^n-3^n$? Take two numbers $a>b$ without a common prime factor, and invite the prime factors of $a^n-b^n$. The answer was found by Karl Zsigmondy in 1892. There is a new face in each year from the second on, with only two kinds of holes. The one is our $2^6-1$. The other can occur only in year 2.

| Year 2 | Splits into | New face |
|---|---|---|
| $4^2-1=15$ | $3\cdot5$ | 5 |
| $5^2-2^2=21$ | $3\cdot7$ | 7 |
| $3^2-1=8$ | $2\cdot4$ | none |
| $5^2-3^2=16$ | $2\cdot8$ | none |
| $7^2-1=48$ | $6\cdot8$ | none |

The reason can be seen in the middle column. We have $a^2-b^2=(a-b)(a+b)$, and $a-b$ is the number of year 1. A new face can only come from $a+b$. If this is a power of 2, such as 4 or 8, it has only the prime 2 to offer. Then $a$ and $b$ are both odd, their difference is even, and 2 was there in year 1. If there is an odd prime in $a+b$, it is new, for if it divided $a-b$ too, it would divide both $a$ and $b$.

"Then I was right," said Pirrakarr. "Somebody new, always." "Except," said Alice. "Except," he admitted, and wrote it on the frame under the cat.

## The road so far

![Figure 7. From the empty frame to the law with its hole.](figs/07-en.svg)

::: {.verse}
**What Is Left**

| Divide the shares of old years out
|     And see what still is there.
| If it is more than one old guest,
|     There's someone on the stair.
|
| He may be small, he may be tall,
|     You need not know his name.
| But leave the sixth year on the wall:
|     The cat has got the frame.
:::

Pirrakarr took his nails back. On the other side of the door it smelled of oil and brass. "Three over," said a deep voice. "Again three over." Alice stopped. Here she had learnt that somebody must always come. Is there also a way to see that something can *never* come, however long one tries?

## The mathematical secret

> **New face.** Let $a>b\ge1$ be integers with $\gcd(a,b)=1$. A prime $p$ is a **primitive prime divisor** of $a^n-b^n$ if $p\mid a^n-b^n$ but $p\nmid a^k-b^k$ for each $k$ with $1\le k<n$.
>
> **When it comes.** For $b=1$ this says that the order of $a$ modulo $p$ is exactly $n$. Then $n\mid p-1$, that is $p\equiv1\pmod n$. The prime $p$ divides $a^m-1$ exactly when $n\mid m$.
>
> **Zsigmondy's theorem.** For $n\ge2$ the number $a^n-b^n$ has a primitive prime divisor, except in these cases:
>
> $$\begin{gathered}
> a=2,\quad b=1,\quad n=6\\
> n=2\ \text{ and }\ a+b\ \text{ is a power of }2
> \end{gathered}$$

How to read the signs: $\gcd(a,b)=1$ says that $a$ and $b$ have no common prime factor, and $p\nmid N$ says that $p$ does not divide $N$. The word *primitive* means here "for the first time".

The share of year $n$ has a name too. It is $\Phi_n(2)$, the value at 2 of the $n$-th cyclotomic polynomial, and $2^n-1$ is the product of the $\Phi_d(2)$ over all divisors $d$ of $n$, where $\Phi_1(2)=1$. In the tale we showed that at most one old prime divides $\Phi_n(2)$, that it divides it only once, and that it is the largest prime factor of $n$. We did not show that $\Phi_n(2)$ is larger than this prime for all $n>6$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| New face | A large first dot in a row | To speak of the first time a prime comes |
| Rhythm of a guest | Dots at equal distances | To know who comes in year $n$ |
| One more than a multiple of $n$ | 23, 67, 89 in year 11 | To look for prime factors in few places |
| The share of a year | Grey blocks divided out | To see that something new is left |
| The old guest who comes twice | 3 with another hat | To understand the hole in year 6 |
| The list of exceptions | The cat in the frame | To name them each time the theorem is used |

## Think about it

1. Which prime is new in $3^4-1$? The earlier years are $3^1-1$, $3^2-1$ and $3^3-1$.
2. The guest 73 came first in year 9. In which years up to 30 does he come? Is 73 one more than a multiple of 9?
3. Find the share of year 14 and the new face. The guests of year 2 and year 7 are known.

::: {.answers}
**Answers.** 1. $3^4-1=80=2^4\cdot5$. The earlier numbers are 2, 8 and 26, and 5 divides none of them. So 5 is new. 2. In the years 9, 18 and 27. Yes, $73=8\cdot9+1$. 3. $2^{14}-1=16{,}383$. Dividing out 3 and 127 leaves 43, which is a prime and one more than $3\cdot14$.
:::

## History notes

**Bang and Zsigmondy.** A. S. Bang published his theorem in 1886 in a Danish journal: with the one exception $2^6-1$, for exponents above 2 there is always a prime factor that has not come before. Karl Zsigmondy proved it in 1892 for $a^n-b^n$. In 1904 George Birkhoff and Harry Vandiver found the general theorem again, and to them is due the name "primitive divisor". Leonard Dickson gave another proof in 1905. So the same wall was looked at four times within twenty years, and each time there was one frame with nobody in it.

*Source: L. E. Dickson, "History of the Theory of Numbers", vol. I, 1919, chapter XVI; E. W. Weisstein, "Zsigmondy Theorem", MathWorld.*

**Forty-seven at the door.** In 1603 Pietro Cataldi wrote that $2^n-1$ is a prime for $n=17$, $19$, $23$, $29$, $31$ and $37$. He was right about 17, 19 and 31, and wrong about 23, 29 and 37. In 1640 Pierre de Fermat found the mistakes at 23 and 37, and in 1738 Leonhard Euler found the one at 29. For 23 one can find it with the rule of this tale. The number is $8{,}388{,}607$, but a new face must be one more than a multiple of 23. The first such numbers are 24 and 47, and 47 is a prime and divides it. One has to try one number only.

*Source: C. Caldwell, "Mersenne Primes: History, Theorems and Lists", The PrimePages.*
