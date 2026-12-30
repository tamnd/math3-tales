---
title: The Dancer Who Visits Everyone
form: 2
quote: "I have been everywhere, and I have swept it."
by: "The broom, to the feather duster that had only been to the piano"
---

On Saturdays the yard of the dance school is swept by dancing. One dancer gets the broom, starts on stone 1, and sweeps each stone that comes under his feet. When he is home again, there is soup and the work is over.

This morning dancer 3 was the quickest to take the broom. He multiplied by 3 at each beat, as he always does, and full rounds of thirteen were thrown away. He swept stone 1, stone 3 and stone 9. Then $9\cdot3=27$, which is 1 on this dial, and he bowed and leaned the broom against the kitchen door. The whole thing had lasted three beats. Nine stones were as dirty as before.

Next Saturday it was the turn of dancer 2. He swept 1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10 and 7. Only then was he home. There was no leaf left on any of the twelve stones, and on stone 0 slept the cat Euclid, whom nobody sweeps.

![Figure 1. On the left the yard after dancer 3, on the right after dancer 2. Each blue stone is swept, each grey one is still dirty.](figs/01-en.svg)

The number of steps until a dancer is home is his **order**. Dancer 2 needs twelve steps, and before that no stone comes twice. Twelve different stones are all the stones there are. Nobody can reach stone 0: 13 is a prime, and a product of two numbers from 1 to 12 is never a multiple of 13. So whoever has the largest possible order sweeps everything. Such a number has a name: 2 is a **primitive root** modulo 13. For a dial with $n$ stones the units, the numbers that can be undone, are counted by $\varphi(n)$, and

$$g\text{ is a primitive root modulo }n\text{ exactly when }\operatorname{ord}_n(g)=\varphi(n).$$

The word "primitive" misled Oliver at once. He took it to mean simple, or good for beginners, and sent for dancer 1. But 1 sweeps one stone. The word is meant as in "the first one, from which the others come": all the other units are powers of $g$, as branches come from a root. 11 looks less simple than 3, and yet 11 sweeps the whole yard and 3 does not.

::: {.verse}
**The Sweeper Number Three**

| "Give me the broom!" said Number Three,
| "There's nobody as quick as me!"
| He swept the One, the Three, the Nine,
| And said, "The yard is looking fine."
|
| But leaves lay thick on Two and Four,
| On Five and Six and five stones more.
| He leaned the broom beside the door
| And did not count them any more.
:::

## Two looks at forty stones

Does each dial have such a dancer? If the number of stones is a prime $p$, yes. We have counted this in the cloakroom: exactly $\varphi(p-1)$ dancers need all the $p-1$ steps, and this is never zero. But the cloakroom does not say who they are.

Now the school had also bought a large yard, with 41 stones. Forty of them must be swept. To try a dancer, one would have to follow him for up to forty beats, and it was getting dark.

Alice thought about it in another way. On a prime dial the order of a dancer divides $p-1$, here 40. So the only possible orders are 1, 2, 4, 5, 8, 10, 20 and 40. A dancer who does not sweep everything has one of the first seven. And he is home not only once, but at each multiple of his order. So he can be caught later, too.

Oliver saw what follows, or most of it. A dancer who comes home too early is home at half-time as well, he said. So one goes out at beat 20 and looks once.

They went out at beat 20. Dancer 2 stood on stone 1 and had been caught. Dancer 3 stood on stone 40, not at home, and Oliver handed him the broom. In the evening eight stones were clean.

| Dancer | Stone at beat 8 | Stone at beat 20 | What one has learned |
|---:|---:|---:|---|
| 2 | 10 | **1** | home too early |
| 3 | **1** | 40 | home too early |
| 4 | 18 | **1** | home too early |
| 5 | 18 | **1** | home too early |
| 6 | 10 | 40 | sweeps everything |

Dancer 3 goes 1, 3, 9, 27, 40, 38, 32, 14, and then $14\cdot3=42$ is 1. His order is 8. He is home at 8, 16, 24, 32 and 40, but not at 20. Half-time does not catch him. Which looks are enough, then?

In forty beats dancer 3 does $40:8=5$ rounds. A fifth of the forty beats is one full round, so he is home at beat $40:5=8$. Dancer 4 has the order 10 and does $40:10=4$ rounds. Half of the forty beats is two full rounds, so he is home at beat $40:2=20$.

It is the same for everybody who comes home too early. In forty beats he does more than one round, say $r$ rounds, and $r$ divides 40. The only primes in $40=2\cdot2\cdot2\cdot5$ are 2 and 5, so one of them divides $r$. If it is 2, then half of the beats are full rounds, and he is home at beat 20. If it is 5, then a fifth of the beats are full rounds, and he is home at beat 8. There is no third case. Whoever is away at both beats does only one round, and his order is 40.

![Figure 2. The eight divisors of 40. Whoever is home at beat 20 is in the blue field, whoever is home at beat 8 in the orange one. Only 40 is in neither.](figs/02-en.svg)

The same works for each number of units: one look for each prime that divides $\varphi(n)$. For 40 these are two looks instead of forty.

One need not even wait for beat 20. If a dancer stands on stone $s$ after some beats, he stands on $s\cdot s$ after twice as many. For dancer 6, beat 2 is stone 36, beat 4 is stone 25, beat 8 is stone 10, beat 16 is stone 18. Beat 20 is beat 16 and four more: $18\cdot25=450$, and that is $410+40$, stone 40. That took five multiplications.

![Figure 3. Dancer 6 on the dial with 41 stones. Each arrow doubles the number of beats, and beat 20 is put together from 16 and 4.](figs/03-en.svg)

There is one weak place. One must know the primes in $p-1$. For forty this is no trouble, but for a number with hundreds of digits it can be the hardest part of the whole work.

## One of them knows the others

Back to thirteen stones. Dancer 2 sweeps everything. How many others can do it, and must we test them all again?

No. Since dancer 2 comes to each stone, each dancer is dancer 2 with some fixed number of steps at a time. Let us write the twelve stones on his step clock, in the order in which he visits them. Dancer 6 is on hour 5, because $2^5=32$, which is 6. So dancer 6 is dancer 2 with five steps at a time. Does he meet every hour of the clock? The jump rule from the first tale says yes: 5 has no 2 and no 3 in it, so only after twelve jumps are the steps a multiple of $12=2\cdot2\cdot3$. Dancer 8 is on hour 3. With three steps at a time he meets the hours 3, 6, 9 and 0, and is home after four beats.

![Figure 4. The step clock of dancer 2, with the hour outside and the stone inside. Jumps of five hours meet all the stones, jumps of three meet four of them.](figs/04-en.svg)

The good jumps are 1, 5, 7 and 11, and the sweepers are $2^1=2$, $2^5=6$, $2^7=11$ and $2^{11}=7$. In the large yard it is dancer 6 from whom one gets the others, for example $6^3=216$, which is 11 there. In all there are $\varphi(40)=16$ sweepers for the forty stones, two dancers in five. So one does not have to look for long.

## Who is the first?

On a new dial Lennadom tries 2, then 3, and so on, always with a few looks. How far must she go? The school catalogue has all the prime dials with 3 to 97 stones.

| First sweeper | Prime dials below 100 |
|---:|---|
| 2 | 3, 5, 11, 13, 19, 29, 37, 53, 59, 61, 67, 83 |
| 3 | 7, 17, 31, 43, 79, 89 |
| 5 | 23, 47, 73, 97 |
| 6 | 41 |
| 7 | 71 |

![Figure 5. The 24 prime dials with 3 to 97 stones, piled up by their first sweeper. For 4 there is no dial, and there never is one.](figs/05-en.svg)

On half of these dials the first try is a success. Why does 4 never appear? Dancer 4 is dancer 2 with two steps at a time, and $p-1$ is even for each prime from 3 on. So 2 divides the jump and the number of hours, and he misses at least half of the yard.

Up to 1000 stones the longest search ends at dancer 21, on the dial with 409 stones. But the table does not show a rule. Nobody has a formula for the first sweeper. That he always comes early, even on enormous dials, is what everybody expects. As of December 2026 no checked proof of it is known.

## The road so far

![Figure 6. From a dirty yard to the list of all sweepers.](figs/06-en.svg)

::: {.verse}
**Two Looks**

| You need not follow every beat
| To see if any stones are missed.
| At Eight and then at Twenty, meet
| Beside stone One, and bring your list.
|
| If he is home, then take the broom,
| And thank him kindly, let him go.
| If he is not, then make him room:
| He sweeps it all, and now you know.
:::

What is a sweeper good for, when the yard is clean? With him each unit has become a power of one single number, and that is worth more than soup, as we shall see. Oliver wanted to put one on each dial of the school. He wrote names on little cards, a card for five stones, a card for seven, a card for nine. When he came to the dial with eight stones, he tried 1, 3, 5 and 7, and the card stayed white. Is that dial broken, or are there more of its kind?

## The mathematical secret

> **Primitive root.** Let $g$ and $n$ be coprime. Then $g$ is a primitive root modulo $n$ if $\operatorname{ord}_n(g)=\varphi(n)$. In this case each unit modulo $n$ is one of $1,g,g^2,\dots,g^{\varphi(n)-1}$.
>
> **On a prime dial.** Each prime $p$ has exactly $\varphi(p-1)$ primitive roots. If $g$ is one of them, all of them are the $g^k$ with $1\le k\le p-1$ and $\gcd(k,p-1)=1$.
>
> **The test.** $g$ is a primitive root modulo $n$ exactly when
>
> $$g^{\varphi(n)/q}\not\equiv1\pmod n\quad\text{for each prime }q\mid\varphi(n).$$

Coprime numbers have no common divisor except 1, and gcd is the greatest common divisor. The sign $\not\equiv$ says that the two numbers are on different stones, and $q\mid\varphi(n)$ says that $q$ divides $\varphi(n)$. The test does not say that there is a primitive root. It only tells whether a given $g$ is one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Primitive root | A dancer who sweeps each stone but 0 | All units are powers of one number |
| The count $\varphi(p-1)$ | The last board in the cloakroom | One knows that the search will end |
| The test | Two looks, at beat 20 and at beat 8 | Checking $g$ without following it |
| Doubling the beat | From stone $s$ to stone $s\cdot s$ | Coming to beat 20 in five multiplications |
| Good jumps | Five hours at a time on a clock of twelve | One primitive root gives the others |

## Think about it

1. Find all primitive roots modulo 7. How many must there be?
2. The dial with 29 stones has 28 units. At which beats must one look? Is dancer 2 a sweeper? You may use that $2^{14}$ is stone 28.
3. 3 is a primitive root modulo 17. Which jumps are good there, and how many sweepers are there?

::: {.answers}
**Answers.** 1. There must be $\varphi(6)=2$. Dancer 3 goes 1, 3, 2, 6, 4, 5 and is one, and with five steps at a time one gets $3^5=243$, which is 5. So 3 and 5. 2. The primes in 28 are 2 and 7, so one looks at the beats 14 and 4. At beat 14 he is on stone 28, at beat 4 on stone 16. He is not home at either, so he is a sweeper. 3. The number of units is 16, and only 2 divides it, so all odd jumps are good. There are $\varphi(16)=8$ sweepers.
:::

## History notes

**The thorny point.** The name comes from Leonhard Euler, and Carl Friedrich Gauss kept it in his "Disquisitiones Arithmeticae" of 1801. In article 56 he is polite and strict: before Euler nobody had tried to prove that such numbers exist, and Euler's own proof has two gaps. In article 73 he reports that Euler thought it extremely difficult to find them and counted them among the thorniest points of number theory. Gauss then shows how to get one by trying, with the prime 73 as his example. He begins with 2, which is home after nine steps.

*Source: C. F. Gauss, "Disquisitiones Arithmeticae", 1801, articles 56, 57, 73 and 74, English translation on Wikisource.*

**A tune without a pattern.** A piano has 88 keys, and 89 is a prime. The mathematician Scott Rickard let dancer 3 loose on it: begin with key 1, multiply by 3 again and again, and take away 89 as often as needed. Each key is struck once. For any two notes one can say how many beats and how many keys they are apart, and no other two notes are the same number of beats and of keys apart. So nothing in the piece repeats. The idea goes back to John Costas, an engineer who needed such a pattern for the sonar of ships in the 1960s. Michael Linville played the first performance, and Rickard presented it as the ugliest music in the world.

*Source: S. Rickard, "The beautiful math behind the world's ugliest music", TED talk, 2012.*
