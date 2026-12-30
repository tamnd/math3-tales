---
title: A Letter That Anyone Can Check
form: 2
quote: "We have received your word of honour. It has been weighed and put on the shelf beside the others."
by: "The lock factory, in its reply to Oliver"
---

The parcel came back from the lock factory with the morning post. In it lay $577$ in its straw, unharmed, and still with the badge. On the lid somebody had written a single word in red pencil: "Almost?"

Oliver took this personally. He had watched while $577$ answered ten questions. So he sat down on the stairs, took the best paper and wrote that $577$ was prime, on his word of honour, and he signed it twice. The answer was back before supper. It was polite, and it asked for something that one can check without knowing Oliver.

For a composite number this is easy. One writes $561=33\cdot17$, and everybody can multiply. But how does one write on a piece of paper that something does **not** come apart?

![Figure 1. What came back from the factory: 577 with its badge, and one word on the lid.](figs/01-en.svg)

## A walk that leaves out nobody

Professor Abel cleared a round table with $7$ places. He put a cup on $1$ and said that each step multiplies by $3$. The cup went to $3$, then to $9$, which is $2$, then to $6$, $4$, $5$, and with the sixth step back to $1$. It had been at each place except $0$.

Then he took the table with $9$ places. Alice tried each step that comes back to $1$ at all, and none of them made the full round. The best ones, like the step "times $2$", came to six of the eight places. The $3$ and the $6$ were always left out.

| Table | Step | Walk | Visited, without 0 |
|---:|---|---|---:|
| 7 | times 3 | 3, 2, 6, 4, 5, 1 | 6 of 6 |
| 7 | times 2 | 2, 4, 1 | 3 of 6 |
| 9 | times 2 | 2, 4, 8, 7, 5, 1 | 6 of 8 |
| 9 | times 4 | 4, 7, 1 | 3 of 8 |

![Figure 2. On the table with 7 places, "times 3" visits all places except 0. On the table with 9 places, "times 2" leaves out 3 and 6.](figs/02-en.svg)

Is that bad luck, or is there something wrong with the $3$ on a table with $9$ places? Put the cup on it. Multiply by $2$: $6$. Again: $12$, so $3$. Multiply by $5$, by $7$, by whatever you like. You always stand on $0$, $3$ or $6$. These are the multiples of $3$. If you multiply one of them, it stays a multiple of $3$, and if you take $9$ away, it stays one too, because $9$ is itself a multiple of $3$.

![Figure 3. On the table with 9 places there is a way into the room of the multiples of 3, and no way out.](figs/03-en.svg)

It is a room with a door that opens only inwards. A walk that enters it never comes to $1$ again.

Now we turn that round. Let $n$ be any number, and suppose that somebody shows us a walk at the table with $n$ places that visits every place except $0$ and ends on $1$. Could $n$ have a divisor $d$, apart from $1$ and $n$? Then $d$ would be one of the places. The walk would have to visit it. From there on it would be locked in with the multiples of $d$, and it could not end on $1$. But it did end on $1$. So there is no such $d$, and $n$ is prime.

Here nothing is "almost". A full walk is a **proof** that $n$ is prime.

## Three calculations instead of 576 steps

For $577$ the full walk has $576$ steps. Nobody in the factory would count them, and for a number with $300$ digits it would not be possible at all. But the whole list is not needed. We only need to know that the walk does not come back to $1$ too early.

We try it first with $13$. There a full walk has $12$ steps.

| Step | Round | Steps in one round | Rounds in $12$ steps |
|---|---|---:|---:|
| times 3 | 3, 9, 1 | 3 | 4 |
| times 5 | 5, 12, 8, 1 | 4 | 3 |
| times 2 | 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7, 1 | 12 | 1 |

From $1$ the same round begins again. With "times $3$" there are $4$ rounds in the $12$ steps. Half of them are $2$ rounds, so the walk stands on $1$ at the half of the way, after $6$ steps. With "times $5$" there are $3$ rounds, so it stands on $1$ at the third of the way, after $4$ steps. And in general? The number of rounds is a divisor of $12=2\cdot2\cdot3$. If it is more than $1$, it can be divided by $2$ or by $3$. So a walk that comes back too early stands on $1$ at the half or at the third.

With $577$ it is the same. If the walk stands on $1$ after $576$ steps, the number of rounds is a divisor of $576=2\cdot2\cdot2\cdot2\cdot2\cdot2\cdot3\cdot3$. So again it is enough to look at two moments: the half, after $288$ steps, and the third, after $192$ steps!

![Figure 4. Three walks on the table with 577 places, with a dot for each return to 1. A walk that returns too early stands on 1 at the half or at the third of the way.](figs/04-en.svg)

Oliver was allowed to choose the step, and he chose $2$. At the half stood a $1$. He put down the pencil and announced that $577$ was composite after all, and that he took back his honour. But a walk that is too short says nothing against the number. On the table with $7$ places "times $2$" was too short as well, and $7$ is prime. One has to look for another step. With $3$ there was a $1$ at the half and at the third. With $5$ it worked.

| Question to the step "times 5" | Calculation modulo $577$ | Good? |
|---|---|---|
| Is it on $1$ at the end? | $5^{576}\equiv1$ | yes |
| Is it not on $1$ at the half? | $5^{288}\equiv576$ | yes |
| Is it not on $1$ at the third? | $5^{192}\equiv363$ | yes |

So the walk makes its first return after $576$ steps. Before that it never stands twice on the same place. For here a step can be undone: $576$ steps change nothing, so $575$ further steps lead back to the place before. If the walk stood on one place after $10$ steps and again after $30$ steps, we could undo ten steps of both, and it would stand on $1$ after $20$ steps. But it does not. It never stands on $0$ either, for from there nobody comes back. That makes $576$ different places, and there are no more. It has visited them all.

Now the letter can be written, and it fits on a postcard: "$577$. Take $5$. $576$ is made of $2$ and $3$ only." Whoever receives it calculates three powers, which is a small item on the price list of the guard. He does not need to trust anybody. In mathematics such a letter is called a **certificate** of primality. It needs no stamp of an office, because everybody can check it.

::: {.verse}
**The Postcard**

| No seal of wax, no famous name,
|     No uncle at the court.
| It tells you how to check the claim,
|     And it is rather short.
|
| So take your pencil, take your cup,
|     And check it at your ease.
| You need not look the writer up
|     Or trust his guarantees.
:::

## Letters in the envelope

The factory was pleased, but thorough. It asked who had said that $2$ and $3$ are prime. For $2$ and $3$ anybody can see it, but with larger numbers it is a good question. For if somebody calls a part "prime" that is not, we look at the wrong moments. So each part needs its own letter, and the parts in that letter need letters again.

![Figure 5. The family of the letter for 10,007. Under each prime $q$ stand the primes that make up $q-1$. Beside $q$ stands a step with a full walk.](figs/05-en.svg)

Does that ever stop? Yes, and soon. For a prime $n$ from $5$ on, $n-1$ is even, so each prime in it is at most half as large as $n$. After a few generations everybody arrives at $2$. One thing we take on trust: each prime has at least one step with a full walk. So each prime has a letter, and even with all the letters inside it is short, compared with the size of the number.

Such a letter is easy to read, but it can be hard to write. The writer must know the parts of $n-1$. For a prime with $300$ digits that somebody has found by chance, it may be that nobody knows them. The factory has a way out. It reads the family from the bottom upwards and builds its primes itself:

$$2\cdot41\cdot61+1=5003\qquad 2\cdot5003+1=10{,}007$$

It multiplies primes that have their letters already, adds $1$ and lets the guard ask. Mostly the result is composite, and then one takes other parts. If it passes, the parts of $n-1$ are known already, and the letter can be written.

## Numbers with a letter of their own

Some numbers need no family at all. Take $2^p-1$ with an odd prime $p$, for example $2^7-1=127$. Here the parts of $n+1$ are known, for $n+1$ is a power of $2$, and there is a short rule. Begin with $4$. Square, take $2$ away, and calculate modulo $127$. Do this $p-2$ times, so here five times.

| Step | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Number modulo $127$ | 4 | 14 | 67 | 42 | 111 | **0** |

If there is a $0$ at the end, the number $2^p-1$ is prime, and if there is none, it is composite. This is the **Lucas-Lehmer test**, and we take it on trust. $2047=2^{11}-1$ had heard of it, and came to the window once more. After nine steps it stood on $1736$. It said that this was nearly $0$.

With this rule people hunt for very large primes. In October 2024 they found $2^{136279841}-1$, a number with $41{,}024{,}320$ digits. At the end of 2026 we had read of no larger one.

Since 2002 there is also a test for all numbers that needs neither a coin nor a letter. It is called AKS, after Manindra Agrawal, Neeraj Kayal and Nitin Saxena. In practice it is much slower than the guard with his coin, so he kept the coin.

## The road so far

![Figure 6. From "almost" to a letter that needs no trust.](figs/06-en.svg)

::: {.verse}
**The Full Round**

| The cup goes round from chair to chair
|     And does not leave one out.
| If each of them has seen it there,
|     Then there is no more doubt.
|
| But if n had a part, the cup
|     Would reach it on its way,
| And then the journey would be up,
|     For there it has to stay.
:::

The next morning a card came from the factory. It said "Prime", without a question mark, and below it: "Please send a second one. A lock needs two." In the evening Alice sat in front of the door with the postcard in her hand. For a prime there was now a letter that everybody could check. For the door one would need a much shorter one, with a single number on it, the smaller of the two parts. Everybody could check it with one division. Only who was going to write it?

## The mathematical secret

> **Lucas's test:** let $n\ge2$. If there is an $a$ with $a^{n-1}\equiv1\pmod n$ and $a^{(n-1)/q}\not\equiv1\pmod n$ for each prime $q$ that divides $n-1$, then $n$ is prime.
>
> **Certificate:** the number $a$ together with the primes $q$ in $n-1$, and a certificate for each of these $q$. Each prime has one.
>
> **Lucas-Lehmer test:** let $p$ be an odd prime, $M=2^p-1$, $s_0=4$ and $s_{k+1}=s_k^2-2$. Then $M$ is prime exactly if $M$ divides $s_{p-2}$.

How to read the signs: $a$ is the step of the walk, and $a^k$ is the place after $k$ steps. The number of steps until the first return to $1$ is called the **order** of $a$ modulo $n$. $(n-1)/2$ is the half of the way, and $(n-1)/3$ is the third. $s_k$ is the number after $k$ steps of the rule "square and take $2$ away".

Why does the first rule hold? The order divides $n-1$. If it were smaller, it would also divide one of the numbers $(n-1)/q$, and there would be a $1$ there. So the order is $n-1$, the walk visits all $n-1$ places except $0$, and a divisor $d$ with $1<d<n$ would have locked it in. The rule of Lucas and Lehmer, and that each prime has a certificate, we have used without proof.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Full walk | The cup that visits each place except $0$ | Prove that a number is prime |
| Multiples of a divisor | The room with a door that opens only inwards | Understand why a composite number has no full walk |
| Half and third | Look at the clock at two moments only | Replace $576$ steps by three powers |
| Certificate | A letter without a stamp | Convince somebody who does not know you |
| Lucas-Lehmer test | Square, take $2$ away, hope for $0$ | Check numbers like $2^p-1$ |

## Think about it

1. Write the letter for $97$ with the step $5$. We have $96=2\cdot2\cdot2\cdot2\cdot2\cdot3$, $5^{48}\equiv96$ and $5^{32}\equiv35\pmod{97}$. What else must one check?
2. Why is the step $3$ no good for $97$, where $3^{48}\equiv1$, and what does that tell us about $97$?
3. What would go wrong if somebody wrote in a letter that $n-1$ is made of $2$ and $15$, and nobody noticed that $15$ is not prime?

::: {.answers}
**Answers.** 1. "$97$. Take $5$. $96$ is made of $2$ and $3$." One must still check that $5^{96}\equiv1$, and this follows at once, since $96$ is $-1$ and its square is $1$. At the half and at the third there is no $1$, so the walk is full. 2. Its walk is back on $1$ after $48$ steps at the latest. That tells us nothing about $97$, only that one must take another step. 3. One would look at the half and at the fifteenth part of the way, but not at the third or the fifth. A walk that goes round exactly three times would not be noticed there, so the letter would prove nothing.
:::

## History notes

**Thirty-nine digits by hand.** In 1876 Édouard Lucas proved that $2^{127}-1$ is prime. It is a number with $39$ digits, and until the age of the electronic computer nobody knew a larger prime. Lucas had seen how to turn Fermat's question round, so that the answer is a proof. Derrick Henry Lehmer refined his method in 1930, and today it carries both names. Almost a hundred years after Lucas the question changed a little. In 1974 Vaughan Pratt noticed that each prime number has a short certificate that can be checked quickly. The walk with the three looks is such a certificate.

*Source: MacTutor History of Mathematics, "François Édouard Anatole Lucas" and "Prime numbers". M. Agrawal, N. Kayal and N. Saxena, "PRIMES is in P", introduction. GIMPS, notice of 21 October 2024.*
