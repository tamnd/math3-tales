---
title: One Bell for the End of the Dance
form: 2
quote: "I ring once. Whoever is hungry before that has the wrong number."
by: "The cook, on a card beside the bell"
---

Forty-eight bowls of soup stood on the long table, and the cook stood beside them with a bell in her hand and did not know when to ring it.

Outside, forty-eight children were dancing on the dial with 65 stones, one child for each unit. The dance was the usual one: start on stone 1, multiply by the number on the back at each beat, throw away full rounds of 65. Stone 1 is home. The number of beats until a child is home for the first time is its **order**, and after that the child is home again at each multiple of this order. The bell should ring when all forty-eight are at home at the same beat.

Oliver was sent out to see and to call when it was time. At beat 4 he saw a crowd on stone 1 and rang. Sixteen children came in, and sixteen children can empty forty-eight bowls if nobody stops them.

::: {.verse}
**The Bell at Number Four**

| He rang the bell at number four.
| Sixteen came running through the door,
| And sixteen children, left alone,
| Eat forty-eight bowls to the bone.
|
| "Who ate my soup?" the others cried.
| "The bell was early," he replied.
| The cook said nothing, took the bell,
| And rang it by his ear as well.
:::

While new soup was being cooked, he defended himself with a theorem. In Chapter 1 we have seen that at beat $\varphi(n)$ each unit is at home, and $\varphi(65)=48$. So one should have waited until beat 48, he said, and then nothing can go wrong. That is true. But the cook asked if it was also true that one must wait so long. Soup does not get better in forty-eight beats.

## Who is home at which beat

Alice went from child to child and wrote down the orders.

| Order | 1 | 2 | 3 | 4 | 6 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Children | 1 | 3 | 2 | 12 | 6 | 24 |

Nobody needs more than twelve beats, and each of the six orders divides 12. So at beat 12 the last child comes home, and all the others happen to be there too, some of them for the second or the sixth time.

![Figure 1. One line for each order. A full dot means that these children are at home. At beat 12 the whole column is full, and again at beat 24.](figs/01-en.svg)

The first beat at which all units are at home has a name of its own. It is called **Carmichael's function** and is written $\lambda_C(n)$, with the Greek letter lambda. So $\lambda_C(65)=12$, and $\varphi(65)=48$ is only a later stroke of the same bell, the fourth one.

How does one find it? A bell that is right for a child of order 4 must ring at a multiple of 4, and one that is right for a child of order 6 at a multiple of 6. For all of them it must be a common multiple of all the orders, and the first such beat is their **least common multiple**. This holds on each dial.

## Is there always a child who needs it all?

At 65 the bell rings for the slowest child. One could think that this is always so: wait for the slowest one and then ring. But take only two dancers on the small dial with thirteen stones. Dancer 3 is home every 3 beats, dancer 5 every 4 beats. The slower one is home at beat 4, but then the other one is just out. They meet at home only at beat 12. A group may have to wait longer than its slowest member.

All the units together are a special group, however. If dancers 3 and 5 are among them, then their product is there as well, and $3\cdot5=15$ is dancer 2. How long does he need?

Dancer 2 is home at beat $k$ if $3^k\cdot5^k\equiv1$. Suppose he is. Then he is also home at four times this beat. Dancer 5 is home at each fourth beat, so his part can be left out, and dancer 3 must be home at beat $4k$ on his own. So 3 divides $4k$, and since 3 and 4 have no common divisor, 3 divides $k$. In the same way one takes three times the beat, dancer 3 falls out, and 4 divides $3k$, so 4 divides $k$. Therefore $k$ is a multiple of 12. The product has the order 12, exactly the beat at which the two of them meet.

![Figure 2. Dancer 3 is home every 3 beats, dancer 5 every 4 beats. Their product, dancer 2, is home only when both of them are.](figs/02-en.svg)

The two orders must have no common divisor. Dancers 5 and 8 both need 4 beats, and $5\cdot8=40$ is dancer 1, who never leaves home.

But this condition can always be reached. If the bell rings at beat 12, then $12=4\cdot3$, and some order brought the 4 and some order brought the 3. Take a child of order 12 and let it make three steps at once. Its new number is its cube, and it is home after 4 such jumps. So there is a child of order exactly 4, and with jumps of four one gets a child of order exactly 3. On dial 65 these are, for example, child 8 and child 16. Their product is $128$, which is child 63, and it needs all 12 beats. On each dial one collects the prime powers of the bell like this, one child for each, and multiplies them. So there is always a child for whom alone the bell must wait as long as it does, and $\lambda_C(n)$ is not only the least common multiple of the orders but also the **largest order**.

## Three small dials for a large one

To write down forty-eight orders is still a lot of work. It can be done more cheaply, with one foot on each small dial, as in the tale of the lock: 65 is 5 times 13, and a child on 65 stones dances with one foot on the dial of 5 and with the other on the dial of 13. The left foot has its own bell at beat 4, for on a prime dial there is always somebody who needs all the $p-1$ beats. The right foot has its bell at beat 12. The whole child is home when both feet are, so the large bell rings when both small bells ring together for the first time.

| Dial | Its parts | Their bells | Bell of the dial | Units |
|---:|---|---|---:|---:|
| 15 | 3 and 5 | 2, 4 | 4 | 8 |
| 65 | 5 and 13 | 4, 12 | 12 | 48 |
| 105 | 3, 5 and 7 | 2, 4, 6 | 12 | 48 |
| 100 | 4 and 25 | 2, 20 | 20 | 40 |
| 24 | 8 and 3 | 2, 2 | 2 | 8 |

![Figure 3. The dial of 105 has three small dials with bells at 2, 4 and 6 beats. At beat 12 all three ring together for the first time.](figs/03-en.svg)

For the parts one needs only the towers. A power of an odd prime has a primitive root, so its bell rings at $\varphi$. The dials 2 and 4 have one too. From 8 on, the tower of 2 is one floor ahead, and the bell rings at half of $\varphi$. After that, one looks for the least common multiple.

The last line of the table made the cook unhappy. On the dial with 24 stones the bell rings at beat 2, before the spoons are on the table. Each of the eight children there goes one step out and one step back, so each number is its own inverse: $5\cdot5=25$, $7\cdot7=49$ and $11\cdot11=121$ are all 1.

## The guest with the good papers

In the evening Lennadom, the tall mistress of the school, gave a party for prime dials. At the door one had to show a paper. On a prime dial with $p$ stones all units are at home at beat $p-1$. So a guest with $n$ stones is asked if all of its units are at home at beat $n-1$.

Number 15 was refused at once. Its bell rings at 4, 8, 12 and 16, and 14 is not among them. At beat 14 child 2 stood on stone 4.

Then number 561 came. All of its 320 units were at home at beat 560, each single one, and the paper was stamped. Only the cat Euclid went around the guest once and sat down in front of its coat. For $561=3\cdot11\cdot17$. The three small bells ring at 2, 10 and 16, the large one at $\lambda_C(561)=80$, and

$$560=7\cdot80.$$

![Figure 4. The paper of the number 561. Its bell rings at beat 80, and the seventh stroke falls exactly on beat 560.](figs/04-en.svg)

So the paper says something true, but it does not say "prime". All primes pass this test. Not everybody who passes is a prime. With $\varphi(561)=320$ one would not have understood the case, for 320 does not divide 560. It is the smaller number, the first stroke of the bell, that shows how the guest got in.

::: {.verse}
**Six Thin Legs**

| "I'm prime," he said, and showed a note
| With stamp and seal, as good as new.
| But underneath his overcoat
| Were six thin legs in place of two.
|
| For three, eleven, seventeen
| Stood on each other, very tall,
| And looked as honest and as clean
| As any prime there in the hall.
:::

## A lock that opens at the second bell

The early bell is also of use for locks. The cook wants to send the number of peppercorns in her soup to her sister, and nobody else may read it. The number is 2. She lets dancer 2 dance five beats on the dial of 65 and writes down only where he is then: $2^5=32$. Her sister takes 32 as a dancer and lets him dance five beats as well. That is twenty-five beats of dancer 2, and

$$25=12+12+1.$$

At beat 24 the bell has rung twice and he is at home, whoever he is. One beat later he stands on his own number. So the sister reads 2, and it would work for each other unit in the same way.

![Figure 5. Five beats to lock, five times five beats to open. After two bells there is one beat left, and it shows the number.](figs/05-en.svg)

The two exponents, here 5 and 5, must be inverse to each other modulo the beat of the bell. Whoever calculates with $\varphi(65)=48$ instead finds 29 as the way back, since $5\cdot29=145=3\cdot48+1$. That opens the lock too, only with a longer walk. In real locks $n$ is the product of two very large primes $p$ and $q$. Then everybody may know $n$ and the first exponent. But the bell rings at the least common multiple of $p-1$ and $q-1$, and to know this one needs the two primes. Whoever has only $n$ hears no bell.

## The road so far

![Figure 6. From the orders of all the children to one bell, and what the bell is good for.](figs/06-en.svg)

The new soup was served at beat 12, hot. Then there was still the music to pay: one gold coin for seven musicians. Professor Abel tore a strip from the paper roll in the kitchen and began to divide 1 by 7. After six digits he stopped, looked at what remained, and it was 1 again. He put down the pencil and listened. It looked as if somebody had come home on the strip of paper. Who?

## The mathematical secret

> **Carmichael's function.** For $n\ge2$ let $\lambda_C(n)$ be the least $e\ge1$ with $a^e\equiv1\pmod n$ for **all** units $a$. It is the least common multiple of the orders of all units, it divides $\varphi(n)$, and some unit has exactly this order.
>
> **How one calculates it.**
>
> $$\begin{gathered}\lambda_C(p^k)=p^{k-1}(p-1)\quad(p\text{ odd})\\\lambda_C(2)=1,\quad\lambda_C(4)=2,\quad\lambda_C(2^k)=2^{k-2}\ (k\ge3)\\\lambda_C(mn)=\operatorname{lcm}(\lambda_C(m),\lambda_C(n))\ \text{ if }\gcd(m,n)=1\end{gathered}$$
>
> **Product of two units.** If the orders of $a$ and $b$ have no common divisor except 1, then the order of $ab$ is the product of the two orders.

The sign lcm is the least common multiple. The dial $n$ has a primitive root exactly when $\lambda_C(n)=\varphi(n)$. A composite number $n$ for which $\lambda_C(n)$ divides $n-1$ is called a **Carmichael number**, and 561 is the smallest one. Most books write $\lambda(n)$. The small C stands here because another function in this book has the same letter.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\lambda_C(n)$ | One bell for all the children | The first beat that is right for everybody |
| Coprime orders multiply | Dancers 3 and 5 make dancer 2 | There is a child who needs it all |
| Least common multiple of the parts | A small bell for each foot | Finding the bell without dancing |
| 561 | Three in one overcoat | Passing the test does not mean prime |
| Exponents modulo $\lambda_C(n)$ | Two bells and one beat | Locking and opening |

## Think about it

1. At which beat does the bell ring on the dial with $1001=7\cdot11\cdot13$ stones?
2. On the dial of thirteen, dancer 12 needs 2 beats and dancer 3 needs 3 beats. What is their product, and how long does it need?
3. Number 1105 is $5\cdot13\cdot17$. Does it get into the party?

::: {.answers}
**Answers.** 1. The small bells ring at 6, 10 and 12, so the large one at 60. There are 720 units. 2. $12\cdot3=36$ is dancer 10, and he needs $2\cdot3=6$ beats. 3. The small bells ring at 4, 12 and 16, the large one at 48. And $1104=23\cdot48$. So yes, it gets in with a good paper, although it is not a prime.
:::

## History notes

**How many guests in an overcoat?** Robert Carmichael was an American number theorist. In 1910 he found the first number of this kind, 561, and since then such numbers carry his name. For a long time nobody knew if there are infinitely many of them or if the list ends somewhere. It was settled only in 1994, by W. R. Alford, A. Granville and C. Pomerance, and the title of their paper is the answer: "There are infinitely many Carmichael numbers". So Lennadom's rule for the door does not become safe for large numbers either. However late the evening is, there is always another guest with a true paper, a long coat and too many legs.

*Source: J. J. O'Connor and E. F. Robertson, "Robert Daniel Carmichael", MacTutor History of Mathematics Archive.*
