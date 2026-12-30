---
title: Three Out of Four
form: 2
quote: "One! It is one! Now I would like to hear the question, please. I never got as far as that."
by: "The number 2047, at the window"
---

The strip of paper from the waste basket was so long that Alice carried it out to the stairs of the hill. There she laid it down, one number on each stair. The left machine had printed it for the old question, when it still took the whole exponent, on the day when $561$ got its badge. On the top stair stood $263$, below it $166$, then $67$, then $1$, and on the last stair once more $1$.

Each number was the square of the one above, always as a remainder modulo $561$. The guard had only ever read the bottom stair. It said $1$, and that had been enough for him. Oliver wanted to know what anybody could see on the other stairs. They were only on the way there.

What does a number give away on the way, if at the end it says the right thing?

![Figure 1. The strip of 561 on the stairs. Each remainder is the square of the one above it.](figs/01-en.svg)

## Down the stairs

The old question was $2^{560}$. Now $560$ can be cut in half several times: $560$, $280$, $140$, $70$, $35$. The $35$ is odd, so there it stops. We read it backwards. First calculate $2^{35}$, and then square four times: each square doubles the exponent, from $35$ to $70$, to $140$, to $280$ and to $560$. That is another order than the one of Alice on the first evening, but the price is the same.

| Exponent | 35 | 70 | 140 | 280 | 560 |
|---|---:|---:|---:|---:|---:|
| $561$ says | 263 | 166 | **67** | 1 | 1 |

After the first $1$ nothing more can happen, since $1\cdot1=1$. The interesting stair is the one before it. There stands $67$, and its square is $1$. Can a prime do that?

## Who has the square 1?

We ask it first at a smaller table. A place $x$ with $x^2\equiv1$ is called a **square root of 1**. Among the usual numbers there are only two of them, $1$ and $-1$. On a table with $p$ places, where $p$ is an odd prime, it stays like that. $p$ divides $x^2-1=(x-1)(x+1)$, so it divides one of the two parts, and $x$ is $1$ or $-1$.

But now $15$ places. $4\cdot4=16$ leaves $1$. $11\cdot11=121=8\cdot15+1$ leaves $1$ too. So here $1$ has four roots: $1$, $4$, $11$ and $14$. Where do the two additional ones come from? Look at the parts $3$ and $5$, each with its small table. On each of them a root of $1$ can only stand on $1$ or on $-1$. That makes two choices on the left and two on the right.

![Figure 2. The four square roots of 1 modulo 15. Each one chooses 1 or −1 on the table with 3 places and on the table with 5 places.](figs/02-en.svg)

If both small tables say $1$, it is the number $1$. If both say $-1$, it is $14$, which is $-1$. In the two others the small tables do not agree: $4$ is $1$ on the left and $-1$ on the right, and $11$ is the other way round. We call a root like $4$ or $11$, which is neither $1$ nor $-1$, a **false root**. A prime has no false roots.

A false root gives away even more. Because $4$ stands on $1$ at the table with $3$ places, $3$ divides $4-1$. Because it stands on $-1$ at the table with $5$ places, $5$ divides $4+1$. So $\gcd(3,15)=3$ and $\gcd(5,15)=5$ are the parts themselves.

Now back to the stairs. $67$ is neither $1$ nor $560$, and still its square is $1$. So $561$ is not prime. And

$$66\cdot68=4488=8\cdot561$$

$561$ divides the product, but neither of the factors. So the prime parts of $561$ are spread over both. The greatest common divisor is found quickly, by dividing with remainders: $561=8\cdot66+33$, and $33$ divides $66$. So $\gcd(66,561)=33$, and likewise $\gcd(68,561)=17$. And $33\cdot17=561$. So the $67$ on the strip shows that $561$ is composite, and with two greatest common divisors it also gives two parts of it.

![Figure 3. 67 squares to 1, so 561 divides 66 · 68. One part of 561 is in 66 and the other in 68.](figs/03-en.svg)

## What a prime may show

So a prime has a strict rule for its strip. At the bottom stands $1$, as with Fermat. And before the first $1$ stands $-1$, unless the strip begins with $1$ at once. Let us look at $577$, which is prime. Here $576=2^6\cdot9$, so there are seven stairs.

| Exponent | 9 | 18 | 36 | 72 | 144 | 288 | 576 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $577$ says | 512 | 186 | 553 | **576** | 1 | 1 | 1 |

$576$ is the place just before $0$, so it is $-1$. Everything is in order. This is the **Miller-Rabin test**: take the odd part of $n-1$, calculate one power, square until the end, and look at the place before the first $1$. A number passes if the strip begins with $1$ or if $-1$ stands somewhere before the last stair. If not, it is composite.

It costs no more than Fermat's test. In this order the squares have to be calculated anyway, and until now they were thrown away. The second machine is not needed either, and the guard gave it a holiday. The left one, they say, noticed nothing.

The strip of the door had only two stairs, for $2{,}021{,}026=2\cdot1{,}010{,}513$, and $1{,}010{,}513$ is odd. On it stood $504{,}366$ and $414{,}493$. No $1$ comes there at all. So the door is composite, but we get no part of it for free. A part drops out only if the strip reaches $1$ by way of a false root.

## The number that shouted

Oliver said that then one could keep to the base $2$, for with $2$ even $561$ had been caught. The next one in the queue was $2047$. Before the guard had opened his mouth, it shouted that it was one, one, one. Oliver praised it for its speed.

::: {.verse}
**The Quick Pupil**

| It shouted "One!" before he spoke,
|     It shouted "One!" again.
| The guard, who did not like the joke,
|     Took up a longer pen.
|
| "And three?" he asked. The hall grew still.
|     It looked from left to right.
| It would have known the two at will,
|     For it had learned all night
|
| One answer for the question two,
|     One answer, and no more.
| So ask a number something new,
|     Not what it heard before.
:::

$2047$ has a reason to be quick. $2^{11}=2048=2047+1$, so $2^{11}$ leaves $1$. The odd part of $2046$ is $1023$, and $1023=93\cdot11$. So $2^{1023}$ is $2^{11}$ multiplied by itself $93$ times, and that leaves $1$ too. The strip begins with $1$, and the number passes. But $2047=23\cdot89$. With the base $3$ the strip is $1565$, $1013$, and that is the end of the shouting. $2047$ is the smallest odd composite number that passes with the base $2$.

A composite number that passes with the base $a$ is called a **strong pseudoprime** to the base $a$. So here too the guard must not keep to one base. He draws it by chance when the number stands at the window.

## How many are still fooled?

We have now asked $561$ three questions, one after the other, each with all $320$ bases that have no common divisor with it.

![Figure 4. Of 320 bases for 561, the first question was fooled by all, the second by 80, the third by 10.](figs/04-en.svg)

Ten remain. They are $1$, $50$, $101$, $103$, $256$ and the same five with a minus sign: $560$, $511$, $460$, $458$, $305$, for $560$ is $-1$, $511$ is $-50$, and so on. For the old question $561$ was the hardest case that there is, because each of the $320$ bases was fooled. For the new one it is easy. Here are the numbers of fooled bases for some composite numbers. This time all bases from $1$ to $n-1$ are counted.

| $n$ | Fooled bases | Of all $n-1$ | Share |
|---:|---:|---:|---|
| 9 | 2 | 8 | exactly a quarter |
| 15 | 2 | 14 | exactly a seventh |
| 49 | 6 | 48 | exactly an eighth |
| 91 | 18 | 90 | exactly a fifth |
| 561 | 10 | 560 | less than a fiftieth |

A quarter is the worst case in the table, and it stays the worst. For every odd composite $n$ at most a quarter of the bases from $1$ to $n-1$ are fooled. Michael Rabin and Louis Monier proved this. We do not show the proof here, we take it on trust. The first step would be the pairs that we know from the two machines, and they give one half. The way to a quarter needs a careful count on each small table.

So at least three quarters of the bases tell the truth. Each random question lets a composite number through with a chance of at most $\frac14$, and with independent questions the chances are multiplied.

![Figure 5. The squares are cut into four parts each time. The orange part is what a composite number can still hope for.](figs/05-en.svg)

After five questions that is at most $\frac1{1024}$, and after ten less than one in a million. The two machines needed twenty questions for that. For numbers that are not too long there is even a fixed list: an odd number between $37$ and $3\cdot10^{23}$ that passes with all the primes from $2$ to $37$ as bases is prime. Jonathan Sorenson and Jonathan Webster proved this with the help of computers. They could not try all these numbers one by one, but they could show that only numbers of a special form had to be tried. Up to that border the test is a proof. Above it a doubt remains.

## The road so far

![Figure 6. From the strip in the waste basket to three out of four.](figs/06-en.svg)

::: {.verse}
**On the Stairs**

| Go down and look at every stair,
|     And stop before the one.
| If minus one is standing there,
|     No harm has yet been done.
|
| But if another number stands
|     Whose square is one as well,
| It holds two parts in its two hands,
|     And both of them will tell.
:::

$577$ had been at the window since noon. It had answered ten questions, drawn with the coin, and each of its strips was in order. The guard gave it a badge, packed it in a box with straw and sent it down to the lock factory. Alice asked whether he was sure now. Almost, said the guard. He said it in a low voice, and wrote it on no paper. In the factory somebody would open the box, turn the number round and look for a signature. Who can sign that a number is prime, if all the questions in the world only say "almost"?

## The mathematical secret

> **Square roots of 1:** if $p$ is an odd prime and $x^2\equiv1\pmod p$, then $x\equiv1$ or $x\equiv-1\pmod p$.
>
> **Miller-Rabin test:** let $n>1$ be odd, $n-1=2^sd$ with $d$ odd, and $1\le a\le n-1$. The number $n$ passes with the base $a$ if $a^d\equiv1\pmod n$, or if $a^{2^rd}\equiv-1\pmod n$ for some $r$ with $0\le r<s$. Each prime passes with each such base. If $n$ does not pass, it is composite.
>
> **Theorem of Rabin and Monier:** an odd composite $n$ passes with at most $\frac{n-1}4$ of the bases $1,\dots,n-1$. So it passes $t$ independent random tests with probability at most $4^{-t}$.
>
> **A divisor for free:** if $x^2\equiv1\pmod n$ and $x\not\equiv\pm1\pmod n$, then $\gcd(x-1,n)$ is a divisor of $n$ that is neither $1$ nor $n$.

How to read the signs: $s$ says how many times one can halve $n-1$, and $d$ is the odd rest. The exponents $d,2d,4d,\dots,2^sd$ are the stairs from top to bottom. $\pm1$ means "$1$ or $-1$", and $-1$ is the place $n-1$.

Why must a prime pass? At the bottom stands $1$ by Fermat. Go up from there. As long as a $1$ stands on a stair, the stair above it is a root of $1$, so it is $1$ or $-1$. Either you meet a $-1$, or you arrive at the top and still have $1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Square root of 1 | Two small tables that do not say the same | Know why $15$ has four roots and a prime only two |
| Miller-Rabin test | A strip of paper on the stairs | Unmask a number with the squares that one had anyway |
| False root | $67$ on the stair before the $1$ | Get a divisor for free |
| Strong pseudoprime | $2047$ shouts before the question | Remember to draw the base by chance |
| A quarter at most | A square cut into four again and again | Know after how many questions the doubt is small enough |

## Think about it

1. For $1105$ and the base $2$ the strip says $967, 259, 781, 1, 1$. Which stair gives it away, and which parts do you get from it?
2. Which roots of $1$ are there modulo $9$? The number $9$ is composite, so why does it have no divided root?
3. What would happen if one started the strip at $a^{n-1}$ and simply left out the other stairs, because the last line is the only one that counts?

::: {.answers}
**Answers.** 1. The $781$, since its square is $1$ and it is neither $1$ nor $1104$. $\gcd(780,1105)=65$ and $\gcd(782,1105)=17$, and $65\cdot17=1105$. 2. Only $1$ and $8$. For a false root an odd number needs two different small tables, and $9=3\cdot3$ has only the part $3$. Numbers like $9$ are caught in another way: with most bases their strip does not end in $1$. 3. That is Fermat's test again, and $561$ gets through with $320$ bases instead of $10$. The price would be the same.
:::

## History notes

**An assumption is thrown out.** In 1975 Gary Miller found a test that gives a certain answer and is quick. But it leaned on a famous guess, the extended Riemann hypothesis, which nobody has proved up to today, in 2026. A little later Michael Rabin changed the test: instead of the guess he took random bases. Now the answer could be wrong with a small, known probability, but no unproved statement was needed any more. Miller's test was certain only if the guess is true. Rabin's bound on the error is proved. The Miller-Rabin test has its name from both of them, and it reads the strip that the machine printed anyway.

*Source: M. Agrawal, N. Kayal and N. Saxena, "PRIMES is in P", introduction. M. O. Rabin, "Probabilistic algorithm for testing primality", Journal of Number Theory 12 (1980), 128 to 138. J. Sorenson and J. Webster, "Strong pseudoprimes to twelve prime bases", Mathematics of Computation 86 (2017), 985 to 1003.*
