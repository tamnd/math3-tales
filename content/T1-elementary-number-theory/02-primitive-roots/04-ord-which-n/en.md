---
title: The Dials That Have No Such Dancer
form: 2
quote: "It is not stuck. It has thought about it, and it says no."
by: "Professor Abel, about the silver key"
---

Oliver had put butter on the key, and it still did not turn.

The lock hangs in the hall of the dance school, and it has two round plates. On the left plate one lays a dial of the school, with only those stones that can be undone, the units. On the right plate one lays a clock with as many hours as there are units. Then one puts the silver key between them. The key turns if there is a dancer who makes the two plates go around together, one stone for each hour, until each unit has been visited. For the big yard with 13 stones dancer 2 does it: he visits twelve stones in twelve hours, and the key turns as if it had been waiting for this.

Such a dancer is a **primitive root** modulo $n$: his order, the number of steps until he is home on stone 1, is $\varphi(n)$, the number of all units.

Now Oliver had laid on the dial with eight stones. Its units are 1, 3, 5 and 7, so the clock has four hours. Dancer 3 went from 1 to 3, and then $3\cdot3=9$ is 1. After two hours he was home, and the clock was only half around. Dancers 5 and 7 did the same. That was when the butter came.

![Figure 1. The lock with the dial of eight. On the left dancer 3 is home after two steps. On the right two of the four hours stay empty.](figs/01-en.svg)

## Nineteen dials and one key

Lennadom, the tall mistress of the school, does not like butter on silver. She let them try all the dials from 2 to 20 in order, so that one might see what the key wants.

![Figure 2. The dials from 2 to 20. Below each number stands the longest way of a dancer and the number of units. Where the two are equal, the key turns.](figs/02-en.svg)

It refused five times: at 8, 12, 15, 16 and 20.

Oliver guessed that the key turns for primes. All the primes turn, that is true, but 4, 6, 9, 10, 14 and 18 turn as well. Then he guessed that it does not like numbers with many divisors. But 18 has as many divisors as 12 and more than 8. The rule is not about how many divisors there are. It is about which parts a dial can be taken into, and there are two different reasons for a refusal.

::: {.verse}
**The Key at Number Eight**

| He pushed the key, he turned it round,
| He pulled it out, he blew,
| He buttered it by half a pound,
| He did what one can do.
|
| "At seven," Oliver complained,
| "It turned, and so at nine!"
| The key said nothing and remained
| As upright as a pine.
:::

## One foot on each dial

The first reason can be seen at 15, which is 3 times 5. In Chapter 1 we learned that two small dials without a common divisor are as good as one large one: whoever knows the place on the dial of 3 and the place on the dial of 5 knows the place on the dial of 15. So a dancer on fifteen stones can just as well dance on both small dials at once, with the left foot on the dial of three and the right foot on the dial of five. It looks strange, but it is correct.

When is he home? When both feet are.

The left foot has only two units under it, 1 and 2. It is home every two beats at the latest. The right foot has four units, and it is home every four beats at the latest. So after four beats both feet are at home, whatever number is on the back. But fifteen stones have $\varphi(15)=2\cdot4=8$ units, and a primitive root would need eight steps. Nobody has so much time.

![Figure 3. Dancer 2 with one foot on the dial of three and one on the dial of five. At beat 4 both feet stand on 1.](figs/03-en.svg)

| Dial | Its two parts | Both feet home after | Needed |
|---:|---|---:|---:|
| 12 | 3 and 4: every 2 beats, every 2 beats | 2 | 4 |
| 15 | 3 and 5: every 2 beats, every 4 beats | 4 | 8 |
| 20 | 4 and 5: every 2 beats, every 4 beats | 4 | 8 |
| 18 | 2 and 9: every beat, every 6 beats | 6 | 6 |

The feet are too early because both numbers of units are even. If one foot is home after $2r$ beats and the other after $2s$ beats, then they are both home after $2rs$ beats, and $2r\cdot2s$ would be needed. That is at most half of the time.

And the number of units is even on each dial with more than two stones. The units come in pairs, $a$ and $n-a$: on the dial of five 1 goes with 4 and 2 with 3. So each dial that falls into two parts without a common divisor, both larger than 2, is lost.

The part 2 is the exception. A foot on a dial with two stones has only one unit to stand on, and it is always at home. It does not disturb the other foot. This is why the key turns at 6, 10, 14 and 18.

What is left? Dials that cannot be taken into two such parts. These are the powers of a prime and twice the powers of an odd prime.

## Two towers

Let us build towers. In the first tower the floors are the dials 3, 9, 27 and so on, in the second tower 2, 4, 8, 16 and so on. Primes stand at the bottom of both. In the first tower the key turns on each floor, in the second one only on the two lowest. Why should 2 be worse than 3?

Follow dancer 2 up the first tower. On the dial of three he is home after two beats, for $2^2=4=1+3$. On the dial of nine, 4 is not home. When does he come home there? He is on a stone of the form $1+3u$ at each second beat, so we must ask what happens to such a number when one takes three times as many beats, that is, when one cubes it.

$$(1+3u)^3=1+9u+27u^2+27u^3$$

This line decides everything. There is a 1, then $9u$, and all the rest has the factor 27. If 3 does not divide $u$, then the cube is 1 more than a multiple of 9, but not 1 more than a multiple of 27. So cubing takes a dancer up exactly one floor. It never gives him two.

| Beat | Dancer 2 has reached | Home on 3 | Home on 9 | Home on 27 |
|---:|---|---|---|---|
| 2 | $4=1+3\cdot1$ | yes | no | no |
| 6 | $64=1+9\cdot7$ | yes | yes | no |
| 18 | $262144=1+27\cdot9709$ | yes | yes | yes |

Each floor costs three times as many beats as the one below. And each floor has three times as many units as the one below: 2, 6, 18. The dancer needs exactly as long as there are units, on this floor and on all the floors above it. This works in the same way for the powers of 5, of 7 and of each odd prime $p$, with the $p$-th power instead of the cube, because there, too, all the terms after the second one have a factor $p$ to spare.

Now the second tower. Here one squares.

$$(1+2u)^2=1+4u+4u^2=1+4u(u+1)$$

The last term $4u^2$ has no factor to spare. It is as important as the term before it, and together they make $4u(u+1)$. One of the two neighbours $u$ and $u+1$ is even. So the square of each odd number is 1 more than a multiple of **8**: $9=1+8$, $25=1+24$, $49=1+48$. One squaring takes everybody from the floor of 2 to the floor of 8, past the floor of 4. The dial of eight has four units, but after two beats all of them are at home.

From then on, each further floor costs one more squaring, twice the time for twice the units. But the lead of one floor is never lost. On 16 everybody is home after 4 beats, and 8 were needed, on 32 after 8, and 16 were needed.

![Figure 4. In the tower of 3 the longest way is as long as the list of units on each floor. In the tower of 2 it is only half as long from 8 on.](figs/04-en.svg)

## What is left at sixteen

One must not think that where the key does not turn, there is chaos. On the dial of sixteen the eight units are 1, 3, 5, 7, 9, 11, 13 and 15. Dancer 5 goes 1, 5, 9, 13, and then he is home. The other four stones are the same stones seen from the other side of 0: $16-1=15$, $16-5=11$, $16-9=7$ and $16-13=3$.

![Figure 5. The units of the dial of sixteen. In blue the way of dancer 5, in orange the stones opposite, on the other side of 0.](figs/05-en.svg)

So each unit is a power of 5 or the negative of one. This holds on each floor from 8 on. One dancer is not enough there, but one dancer and one change of side are.

## Good on five, bad on twenty-five

There is still a trap in the first tower, and Oliver stepped into it. Dancer 7 is a primitive root on the dial of five, for there he is dancer 2 and goes 1, 2, 4, 3. So Oliver laid the dial of twenty-five on the left plate and sent for dancer 7. After four beats he was home, for $7^4=2401=96\cdot25+1$, and twenty were needed.

What was missing? We have said that a dancer needs three times as long for the second floor, if he is not at home there already when he arrives at the first. Dancer 2 was not, since 4 is not 1 on the dial of nine. Dancer 7 is so unlucky that he comes home on 5 and on 25 at the same beat, and then he has the lead of one floor forever.

The repair is cheap. Take $7+5=12$ instead. On the dial of five 12 is the same dancer, but $12^4=20736$ is 11 on the dial of twenty-five. He is a primitive root there, and then on 125, 625 and all the floors above. One look at the second floor is enough for the whole tower: if $g$ fails there, $g+p$ does not.

And for twice such a dial one takes the odd one. Dancer 2 sweeps the dial of 9, but on 18 he cannot be undone. There one takes $2+9=11$.

## The road so far

![Figure 6. Which dials are refused, and which ones remain.](figs/06-en.svg)

::: {.verse}
**Two Towers**

| The tower of three has honest stairs,
| You climb one floor with each new cube,
| And nobody is unawares
| Shot past a floor as through a tube.
|
| The tower of two has stairs as well,
| But at the first of them, beware:
| You square but once, and hear the bell
| Two floors above, and soup is there.
:::

Alice wiped the butter off the key and turned it once more at 13, because she liked the sound. Then she looked at the right plate. Under each hour there was now a stone: under hour 1 the stone 2, under hour 5 the stone 6, under hour 9 the stone 5. It was a list, and one could copy it. Two hours can be added. What happens to the stones below them, if one adds the hours?

## The mathematical secret

> **Which moduli have a primitive root.** Let $n\ge2$. There is a primitive root modulo $n$ exactly when $n$ is one of
>
> $$2,\quad4,\quad p^k,\quad2p^k\qquad(p\text{ an odd prime},\ k\ge1).$$
>
> **Two parts.** If $n=m_1m_2$, where $m_1,m_2>2$ are coprime, then each unit has $a^L\equiv1\pmod n$ with $L=\operatorname{lcm}(\varphi(m_1),\varphi(m_2))\le\varphi(n)/2$.
>
> **The towers.** Let $g$ be a primitive root modulo an odd prime $p$. If $g^{p-1}\not\equiv1\pmod{p^2}$, then $g$ is one modulo all $p^k$. Otherwise $g+p$ is one. Modulo $2^k$ with $k\ge3$ each unit has $a^{2^{k-2}}\equiv1$, and the units are the numbers $\pm5^j$ with $0\le j<2^{k-2}$.

Coprime numbers have no common divisor except 1, and lcm is the least common multiple. The sign $\pm$ says that one takes $5^j$ and also $-5^j$, which is the stone $2^k-5^j$ after full rounds are thrown away. On a power of 2 from 8 on, the largest order is $2^{k-2}$, and $\varphi(2^k)=2^{k-1}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The four kinds of dials | The lock with two plates | Knowing at once if a primitive root exists |
| Two parts larger than 2 | One foot on each dial | Why 12, 15 and 20 are refused |
| Cubing $1+3u$ | Honest stairs, one floor at a time | Why 9, 27, 81 have one |
| Squaring $1+2u$ | The first step jumps over a floor | Why 8, 16, 32 have none |
| One look at $p^2$ | Dancer 7 on twenty-five | One $g$ for the whole tower |

## Think about it

1. For which of the dials 25, 28, 50, 54 and 100 does the key turn?
2. A dancer on the dial of 35 has one foot on 5 and one on 7. After how many beats are both feet home at the latest, and how many would be needed?
3. Write the stone 7 on the dial of sixteen as a power of 5 or as the negative of one.

::: {.answers}
**Answers.** 1. It turns for $25=5^2$, $50=2\cdot5^2$ and $54=2\cdot3^3$. It does not for $28=4\cdot7$ and $100=4\cdot25$, because both parts are larger than 2. 2. The feet are home every 4 and every 6 beats at the latest, so both after 12. There are $4\cdot6=24$ units, so 24 would be needed. 3. $16-7=9$, and $9=25-16$ is $5^2$. So 7 is $-5^2$.
:::

## History notes

**Eight triangles and one.** That the square of an odd number is one more than a multiple of 8 was table talk in ancient Greece. Plutarch says it in his "Platonic Questions" with triangles: each triangular number, taken eight times and with one added, becomes a square. A triangular number is 1, 3, 6, 10, the count of stones in a triangle with full rows, and it is half of $u(u+1)$. So eight of them make $4u(u+1)$, and with one stone more one has $(2u+1)^2$. He could have told Oliver why the butter would not help.

*Source: Plutarch, "Platonic Questions", question V, in "Essays and Miscellanies", Project Gutenberg, no. 3052.*

**The random numbers that came home early.** Computers need numbers that look like chance. An old program, RANDU, took the dial with $2^{31}$ stones and let dancer 65539 run on it. The stones he stepped on were used as if they were dice. There are $2^{30}$ units on this dial, but in the tower of 2 nobody goes further than $2^{29}$ steps, and the handbook of the GNU Scientific Library says exactly this: the period "was only $2^{29}$". It adds that RANDU has become a textbook example of a poor generator, for other reasons too. The dancer was not to blame for the length. The tower was.

*Source: GNU Scientific Library Reference Manual, chapter "Random Number Generation", section "Other random number generators".*
