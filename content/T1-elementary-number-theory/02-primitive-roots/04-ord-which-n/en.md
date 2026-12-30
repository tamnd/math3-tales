---
title: The Dials That Have No Such Dancer
form: 2
quote: "It is not stuck. It has thought about it, and it says no."
by: "Professor Abel, about the silver key"
---

Oliver had put butter on the key, and it still did not turn.

The lock hangs in the hall of the dance school, and it has two round plates. On the left plate one lays a dial of the school, but only the stones that can be undone, the units. On the right plate one lays a clock with as many hours as there are units. A dancer starts on stone 1 at hour 0 and takes one step each hour. If he visits every unit while the clock goes around once, the silver key turns. For the yard with 13 stones dancer 2 does it: twelve hours, twelve stones.

Such a dancer is a **primitive root** modulo $n$: his order, the number of steps until he is home on stone 1, is $\varphi(n)$, the number of all units.

Now Oliver had laid on the dial with eight stones. Its units are 1, 3, 5 and 7, so the clock has four hours. Dancer 3 went from 1 to 3, and then $3\cdot3=9$ is 1. After two hours he was home, and the clock was only half around. Dancers 5 and 7 did the same. That was when the butter came.

![Figure 1. The lock with the dial of eight. On the left dancer 3 is home after two steps. On the right two of the four hours stay empty.](figs/01-en.svg)

## Nineteen dials and one key

Lennadom does not like butter on silver. She let them try all the dials from 2 to 20 in order, to see what the key wants.

![Figure 2. The dials from 2 to 20. Below each number stands the longest way of a dancer and the number of units. Where the two are equal, the key turns.](figs/02-en.svg)

It refused five times: at 8, 12, 15, 16 and 20.

Oliver guessed that the key turns for primes. All the primes turn, that is true, but 4, 6, 9, 10, 14 and 18 turn as well. Then he guessed that it does not like numbers with many divisors. But 18 has six divisors, as many as 12, and 8 has only four. What counts is the parts into which a dial can be taken, and there are two different reasons for a refusal.

::: {.verse}
**The Key at Number Eight**

| He pushed the key, he turned it round,
| He pulled it out, he blew,
| He buttered it by half a pound,
| He did what one can do.
|
| "It turned at seven and at nine,
| So why not now, at eight?"
| The butter ran in one thin line
| And dripped from plate to plate.
:::

## One foot on each dial

The first reason can be seen at 15, which is 3 times 5. In Chapter 1 we learned that two small dials without a common divisor are as good as one large one: whoever knows the place on the dial of 3 and the place on the dial of 5 knows the place on the dial of 15. So a dancer on fifteen stones can just as well dance on both small dials at once, with the left foot on the dial of three and the right foot on the dial of five. He is home when both feet are home.

The left foot has only two units under it, 1 and 2, so it is home every two beats at the latest. The right foot has four units, and it is home every four beats at the latest. So at beat 4 both feet are at home, whatever number is on the back. But fifteen stones have $\varphi(15)=2\cdot4=8$ units, and a primitive root would need eight steps.

![Figure 3. Dancer 2 with one foot on the dial of three and one on the dial of five. At beat 4 both feet stand on 1.](figs/03-en.svg)

| Dial | Its two parts | Both feet home after | Needed |
|---:|---|---:|---:|
| 12 | 3 and 4: every 2 beats, every 2 beats | 2 | 4 |
| 15 | 3 and 5: every 2 beats, every 4 beats | 4 | 8 |
| 20 | 4 and 5: every 2 beats, every 4 beats | 4 | 8 |
| 18 | 2 and 9: every beat, every 6 beats | 6 | 6 |

The feet are too early because both numbers of units are even. Say that there are $2r$ units under one foot and $2s$ under the other. At beat $2rs$ the first foot has gone around $s$ times and the second one $r$ times, so both are home. But there are $2r\cdot2s=4rs$ units, twice as many.

And the number of units is even on each dial with more than two stones, because the units come in pairs, $a$ and $n-a$. On the dial of five, 1 goes with 4 and 2 with 3. If $b$ undoes $a$, then $n-b$ undoes $n-a$, since two minus signs cancel. And $a$ is never its own partner: then $n$ would be $2a$, and a stone that divides $n$ can be undone only if it is 1. So each dial that falls into two parts without a common divisor, both larger than 2, is lost.

The part 2 is the exception. A foot on a dial with two stones has only one unit to stand on, and it is always at home. This is why the key turns at 6, 10, 14 and 18.

What is left? Dials that cannot be taken into two such parts. These are the powers of a prime and twice the powers of an odd prime.

## Two towers

Let us build towers. In the first tower the floors are the dials 3, 9, 27 and so on, in the second tower 2, 4, 8, 16 and so on. In the first tower the key turns on each floor, in the second one only on the two lowest. Why should 2 be worse than 3?

Follow dancer 2 up the first tower. On the dial of three he is home at beat 2, for $2^2=4=1+3$. When is he home on the dial of nine? Nine stones are three rounds of three, so whoever is home on nine is also home on three. His order on nine is therefore a multiple of 2. It also divides 6, the number of units. So it is 2 or 6. At beat 2 he stands on 4, and that is not home. So it is 6.

From beat 2 to beat 6 he takes three times as many beats, and that means that $2^2$ is multiplied by itself three times. It is cubed. Try some cubes: $4=1+3$ becomes $64=1+9\cdot7$, and $7=1+3\cdot2$ becomes $343=1+9\cdot38$. A number that is home on 3 has become one that is home on 9. Can a cube do more, and take him to 27 at once? Letters answer for all numbers of the form $1+3u$.

$$(1+3u)^3=1+9u+27u^2+27u^3$$

The last two terms are multiples of 27. So everything depends on $9u$, and that is a multiple of 27 only if 3 divides $u$. For 4 and 7, where $u$ is 1 and 2, it does not. So cubing takes a dancer up one floor, and never two. The next cube begins with $1+9u$, and the same happens one floor higher.

| Beat | Dancer 2 has reached | Home on 3 | Home on 9 | Home on 27 |
|---:|---|---|---|---|
| 2 | $4=1+3\cdot1$ | yes | no | no |
| 6 | $64=1+9\cdot7$ | yes | yes | no |
| 18 | $262144=1+27\cdot9709$ | yes | yes | yes |

Each floor costs three times as many beats as the one below. And each floor has three times as many units as the one below: 2, 6, 18. So dancer 2 is a primitive root on each floor.

The powers of 5, of 7 and of each odd prime $p$ work in the same way, with the $p$-th power instead of the cube. For 5 it is $(1+5u)^5=1+25u+250u^2$ and so on. The term $25u$ takes him up one floor, and from 250 on everything is a multiple of 125, so it cannot disturb.

In the second tower one squares. Now the last term does disturb.

$$(1+2u)^2=1+4u+4u^2=1+4u(u+1)$$

The $4u^2$ is as important as the $4u$ before it, and together they make $4u(u+1)$. One of the two neighbours $u$ and $u+1$ is even. So the square of each odd number is 1 more than a multiple of **8**: $9=1+8$, $25=1+24$, $49=1+48$. One squaring takes everybody from the floor of 2 past the floor of 4 to the floor of 8. The dial of eight has four units, but at beat 2 all the dancers are at home.

From then on, each further floor costs at most one more squaring, twice the time for twice the units, so the time never catches up with the units again. On 16 everybody is home at beat 4, and 8 were needed. On 32 it is beat 8, and 16 were needed.

![Figure 4. In the tower of 3 the longest way is as long as the list of units on each floor. In the tower of 2 it is only half as long from 8 on.](figs/04-en.svg)

## What is left at sixteen

Where the key does not turn, there is still some order. On the dial of sixteen the eight units are 1, 3, 5, 7, 9, 11, 13 and 15. Dancer 5 goes 1, 5, 9, 13, and then he is home. The other four stones are the same stones seen from the other side of 0: $16-1=15$, $16-5=11$, $16-9=7$ and $16-13=3$.

![Figure 5. The units of the dial of sixteen. In blue the way of dancer 5. The dashed line through 0 is a mirror, and in orange stands what the mirror shows.](figs/05-en.svg)

So each unit is a power of 5 or the negative of one, and this holds on each floor from 8 on. One dancer is not enough there. One dancer and a mirror are.

## Good on five, bad on twenty-five

Then Oliver laid the dial of twenty-five on the left plate and sent for dancer 7. On the dial of five this dancer is a primitive root, for there 7 is 2, and he goes 1, 2, 4, 3. But on twenty-five he was home at beat 4, for $7^4=2401=96\cdot25+1$, and twenty were needed.

Dancer 2 came home on 3 at beat 2, and he was not yet home on 9. Dancer 7 is home on 5 and on 25 at the same beat, and he keeps this lead of one floor on all the floors above.

The repair is cheap. Take $7+5=12$. On the dial of five 12 is the same dancer, but $12^4=20736$ is 11 on the dial of twenty-five, not 1. So he needs all twenty beats there, and then he is a primitive root on 125, on 625 and on each floor above. If a dancer $g$ fails on the second floor, then $g+p$ does not fail.

For twice such a dial one takes an odd number. Dancer 2 sweeps the dial of 9, but on 18 he cannot be undone. There one takes $2+9=11$.

## The road so far

![Figure 6. Which dials are refused, and which ones remain.](figs/06-en.svg)

::: {.verse}
**Two Towers**

| The Tower of Three is fair and slow:
| One cube will take you up one floor.
| However high you want to go,
| It's three times what it was before.
|
| The Tower of Two has stairs as well,
| But on the first of them, beware:
| You square but once, and hear the bell
| Two floors above, and soup is there.
:::

Alice wiped the butter off the key and turned it once more at 13, because she liked the sound. Then she looked at the right plate. Under each hour there was now a stone: under hour 1 the stone 2, under hour 5 the stone 6, under hour 9 the stone 5. It was a list. Two hours can be added. What happens to the stones below them, if one adds the hours?

## The mathematical secret

> **Which moduli have a primitive root.** Let $n\ge2$. There is a primitive root modulo $n$ exactly when $n$ is one of
>
> $$2,\quad4,\quad p^k,\quad2p^k\qquad(p\text{ an odd prime},\ k\ge1).$$
>
> **Two parts.** If $n=m_1m_2$, where $m_1,m_2>2$ are coprime, then each unit has $a^L\equiv1\pmod n$ with $L=\operatorname{lcm}(\varphi(m_1),\varphi(m_2))\le\varphi(n)/2$.
>
> **The towers.** Let $g$ be a primitive root modulo an odd prime $p$. (Here $p^2$ is the second floor.) If $g^{p-1}\not\equiv1\pmod{p^2}$, then $g$ is one modulo all $p^k$. Otherwise $g+p$ is one. Modulo $2^k$ with $k\ge3$ each unit has $a^{2^{k-2}}\equiv1$, and the units are the numbers $\pm5^j$ with $0\le j<2^{k-2}$.

Coprime numbers have no common divisor except 1, and lcm is the least common multiple. Why does $g+p$ work when $g$ does not? Modulo $p^2$ one has $(g+p)^{p-1}\equiv g^{p-1}+(p-1)g^{p-2}p$, and the added term is not a multiple of $p^2$. The sign $\pm$ says that one takes $5^j$ and also $-5^j$, which is the stone $2^k-5^j$ after full rounds are thrown away. On a power of 2 from 8 on, the largest order is $2^{k-2}$, and $\varphi(2^k)=2^{k-1}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The four kinds of dials | The lock with two plates | Knowing at once if a primitive root exists |
| Two parts larger than 2 | One foot on each dial | Why 12, 15 and 20 are refused |
| Cubing $1+3u$ | Even stairs, one floor at a time | Why 9, 27, 81 have one |
| Squaring $1+2u$ | The first step passes a floor | Why 8, 16, 32 have none |
| One look at $p^2$ | Dancer 7 on twenty-five | One $g$ for the whole tower |

## Think about it

1. For which of the dials 25, 28, 50, 54 and 100 does the key turn?
2. A dancer on the dial of 35 has one foot on 5 and one on 7. After how many beats are both feet home at the latest, and how many would be needed?
3. Write the stone 7 on the dial of sixteen as a power of 5 or as the negative of one.

::: {.answers}
**Answers.** 1. It turns for $25=5^2$, $50=2\cdot5^2$ and $54=2\cdot3^3$. It does not for $28=4\cdot7$ and $100=4\cdot25$, because both parts are larger than 2. 2. The feet are home every 4 and every 6 beats at the latest, so both after 12. There are $4\cdot6=24$ units, so 24 would be needed. 3. $16-7=9$, and $9=25-16$ is $5^2$. So 7 is $-5^2$.
:::

## History notes

**Eight triangles and one.** That the square of an odd number is one more than a multiple of 8 was known in ancient Greece. Plutarch says it in his "Platonic Questions" with triangles: each triangular number, taken eight times and with one added, becomes a square. A triangular number is 1, 3, 6, 10, the count of stones in a triangle with full rows, and it is half of $u(u+1)$. So eight of them make $4u(u+1)$, and with one stone more one has $(2u+1)^2$.

*Source: Plutarch, "Platonic Questions", question V, in "Essays and Miscellanies", Project Gutenberg, no. 3052.*

**The random numbers that came home early.** Computers need numbers that look like chance. An old program, RANDU, took the dial with $2^{31}$ stones and let dancer 65539 run on it. The stones he stepped on were used as if they were dice. There are $2^{30}$ units on this dial, but in the tower of 2 nobody goes further than $2^{29}$ steps, and the handbook of the GNU Scientific Library says exactly this: the period "was only $2^{29}$". It adds that RANDU has become a textbook example of a poor generator, for other reasons too. No other dancer would have lasted longer on this dial.

*Source: GNU Scientific Library Reference Manual, chapter "Random Number Generation", section "Other random number generators".*
