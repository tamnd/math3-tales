---
title: The First Prime Gives It Away
form: 2
quote: "There is no such thing as a cake. There are only slices that have not been told."
by: "Domgrun, the cook, at breakfast"
---

There are riddles that fit none of the tools in the box. The people of the Bell Hills keep them in the clock tower, one on each landing of the stair, and each of these riddles is a lock. At the top hang the ropes of all twelve bells. The stair begins in the kitchen of Domgrun the cook, behind the flour. Domgrun could not see a thing without dividing it. She cut her newspaper into eight parts before she read it, and she had cut the stair carpet too, so that each step now had a piece of its own.

On the door behind the flour was a brass plate with number wheels, and over the wheels stood this:

*Set me to the number of your guests, which must be more than one. Begin with one lump of dough and double it once for each guest. Give one bun to the cat. Share out the rest, and let nothing be left over.*

"That's only cooking," said Oliver. "How many guests would you like?"

"Any number," said Domgrun. "I have been trying since my wedding."

Which number of guests opens the lock?

## A recipe with a cat in it

Let us cook for three. One lump of dough becomes two, then four, then eight, because there are three guests and so three doublings. One bun goes to Euclid the cat. Seven are left for the table. Each guest gets two, and there is one bun over.

![Figure 1. The recipe for three guests. After three doublings there are 8 buns, the cat gets 1, and 7 buns cannot be shared by 3.](figs/01-en.svg)

For $n$ guests we multiply $n$ twos together, which is written $2^n$, and take one away. The question of the lock is whether $n$ can divide $2^n-1$.

| Guests | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Buns to share | 3 | 7 | 15 | 31 | 63 | 127 | 255 | 511 | 1,023 |
| Left over | 1 | 1 | 3 | 1 | 3 | 1 | 7 | 7 | 3 |

There is a pattern in the last row. With 2, 3, 5 and 7 guests, one bun is left over. These are the primes, the numbers that only 1 and they themselves divide. For the other numbers it is more than one. A $0$ does not appear at all.

Oliver was not worried. Large numbers are divided by many more things than small ones, he said, so somewhere among the large ones the $0$ must be waiting. He wanted to see it with real buns. For eleven guests he baked 2,047. For twelve he baked 4,095, and when the shelves were full he used the drawers, the coal box and Domgrun's other hat. Three buns were left over. Euclid had been given a bun for each attempt, which made eleven so far, and he was very much in favour of going on.

::: {.verse}
**The Cat's Share**

| She doubled dough for every guest,
|     As careful bakers do,
| And gave the cat a single bun,
|     And cut the rest up, too.
|
| With ten of us, with twelve of us,
|     It never came out right.
| We sat and ate what would not share
|     Till very late at night.
|
| The guests went home. The cat lay down
|     Beside the last warm bun.
| His share had come out every time,
|     For he divides by one.
:::

Eleven failures are not a reason. Nobody had tried thirty-five guests, and nobody was going to, because that takes 34,359,738,367 buns. If there was a reason, it had to be found without baking.

## The walk on a dial

Alice took fifteen guests and did not work out the buns. She put the guests at five tables of three. If fifteen people can share a heap with nothing over, then the heap is a multiple of 15. So it is also a multiple of 3. The number 3 alone can therefore forbid the whole party, and 3 is easy to ask.

She drew a dial with the places 0, 1 and 2. On it only the remainder after division by 3 counts. The dough starts at 1. Doubled, it stands at 2. Doubled again it is 4, and 4 is one full turn and 1 more, so it is back at 1. From there it goes to 2 and to 1 for ever. The cat takes one bun, so nothing is left over for 3 exactly when the dough stands at 1. That is so after 2, 4, 6 and each other even number of doublings. Fifteen is odd. The party of fifteen is forbidden, and it does not matter that it would have had 32,767 buns.

![Figure 2. The walk of the doubled dough on three dials. The number of steps back to 1 is 2 on the dial of 3, 4 on the dial of 5 and 3 on the dial of 7.](figs/02-en.svg)

On the dial of 5 the walk goes 1, 2, 4, 3 and is home after four steps. On the dial of 7 it goes 1, 2, 4 and is home after three. The places 3, 5 and 6 are never visited. The number of steps until the first return to 1 is called the **order** of 2 modulo 7. "Modulo 7" means that only the remainder after division by 7 counts. The word has nothing to do with tidiness. It is the length of a walk.

After the first return everything repeats. So the walk is at 1 after each multiple of the order, and at no other step.

![Figure 3. A lamp burns at each step at which the walk is back at 1. Read the columns 15, 21 and 35 downwards.](figs/03-en.svg)

In column 15 the lamp of 3 is dark, so 15 guests cannot share. In column 35 the lamp of 5 is dark, because 35 is not a multiple of 4, and that saves a great deal of flour.

One more thing about these walks will soon do all the work.

| Prime $p$ | 3 | 5 | 7 | 11 | 13 | 17 | 31 | 73 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Order of 2 modulo $p$ | 2 | 4 | 3 | 10 | 12 | 8 | 5 | 9 |

The order is always smaller than the prime. The dial of $p$ has $p$ places. The walk never stands on $0$, because a number made of twos is not a multiple of an odd prime. So at most $p-1$ places can be visited. And the walk cannot run into its own middle and go round there. For that, two different places would have to be doubled to the same place. On the dial of 7 the places 0 to 6 are doubled to 0, 2, 4, 6, 1, 3 and 5, and all of these are different. It is so on each dial of an odd prime. If two places had the same double, then $p$ would divide twice their difference. Since $p$ is odd, it would divide the difference itself. But the difference is smaller than $p$, so this is impossible. The walk can close only where it began, at 1, after at most $p-1$ steps.

## The first prime

Now let a large party come, with 77 guests. The number of buns has 24 digits. We do not need any of them. The smallest prime that divides 77 is 7, for $77=7\cdot11$, and we ask only 7.

If the 77 guests can share, then the heap is a multiple of 7. So the walk on the dial of 7 is at 1 after 77 steps, and the order divides 77. What divides 77? Only 1, 7, 11 and 77. But the order is smaller than 7. So the only one left is 1.

![Figure 4. The order must be a divisor of 77, and it must be smaller than 7. Only the number 1 is both.](figs/04-en.svg)

An order of 1 would mean that the dough is back at 1 after a single doubling, so that 2 and 1 are the same place. On the dial of 7 they are not. The party cannot share.

Nothing in this was special to 77. Let $n$ be any number of guests, more than one, and suppose that they can share. The heap $2^n-1$ is odd, so $n$ is odd too. Let $p$ be the smallest prime that divides $n$.

1. The heap is a multiple of $n$ and so also of $p$. The walk on the dial of $p$ is at 1 after $n$ steps, and the order divides $n$.
2. The order is smaller than $p$.
3. Each divisor of $n$ except 1 has a prime factor, and this prime divides $n$ too. No such prime is smaller than $p$. So no divisor of $n$ lies between 1 and $p$, and the order is 1.
4. Order 1 means that $2$ and $1$ are the same place on the dial of $p$. Then $p$ divides $2-1=1$, and no prime does that.

So there is no such number of guests, not among the numbers with two digits and not among those with a million. Alice and Oliver began to laugh. However large and learned a number looks, its first prime gives it away.

Why must it be the first? With 21 guests the prime 3 objects, but look at the lamp of 7 in Figure 3. It burns in column 21, because the walk of 7 has three steps and 21 is a multiple of 3. Indeed $2^{21}-1=2{,}097{,}151$ is $7\cdot299{,}593$. A larger prime can get the length of its walk from a smaller prime factor of $n$. The first prime has nobody below it from whom to get one.

On the wheels of the lock there was one more sign after the 9, a small flat line, which Oliver had taken for dirt. Alice turned all the wheels to the line. This meant "none", and the door opened.

## When the dough grows faster

Domgrun had another dough, which became four times as large instead of twice. She cooked for three with it. Three times fourfold makes 64, the cat took one, and each guest got 21 buns with nothing over.

What happened to the proof? It runs as before until the last step. Order 1 now means that 4 and 1 are the same place on the dial of $p$, so $p$ divides $4-1=3$. That is possible, for $p=3$. So the proof does not forbid the party. It tells us whom to look for.

| The dough grows | One less | The first prime of $n$ must be | A party that works |
|---:|---:|---|---|
| 2 times | 1 | none is possible | none |
| 3 times | 2 | 2 | 2 guests, 8 buns |
| 4 times | 3 | 3 | 3 guests, 63 buns |
| 5 times | 4 | 2 | 2 guests, 24 buns |
| 6 times | 5 | 5 | 5 guests, 7,775 buns |

The number 2 is special for a humble reason: 1 is the only whole number above zero without a prime factor. Notice also the word "must". With the fourfold dough, 15 guests have the right first prime 3, and still three buns are left over. The right first prime is necessary, but it is not enough.

And if the cat brings a bun instead of taking one? Then three guests share $2^3+1=9$ buns, and nine guests share $2^9+1=513$, with nothing over. The proof still knows the first prime. The heap $2^n+1$ is odd, so $n$ is odd, and its first prime $p$ is at least 3. After $n$ steps the walk stands one place before $0$. We call this place $-1$. After $2n$ steps it stands at $(-1)\cdot(-1)=1$. So the order divides $2n$ and is smaller than $p$. Below $p$ the number $2n$ has only the divisors 1 and 2, because $n$ itself has none there but 1. The order is not 1, since 2 and 1 are different places on the dial of $p$. So it is 2. Then $2^2$ and $1$ are the same place, $p$ divides $3$, and the first prime is 3.

## One trial instead of many

The length of a walk can also take a number apart. Is $2^{11}-1=2{,}047$ a prime? Its root is a little more than 45, so one would try all the primes up to 45, one after another.

Ask the walk first. If a prime $p$ divides 2,047, then the order of 2 divides 11. Now 11 is a prime, so the order is 1 or 11. It is not 1, so it is 11. And in Chapter 1 we saw that $p-1$ steps always lead back to 1 on the dial of a prime. This is the little theorem of Fermat. So 11 divides $p-1$, and $p$ is one more than a multiple of 11.

![Figure 5. The numbers up to 45. Only 12, 23, 34 and 45 are one more than a multiple of 11, and of these only 23 is a prime.](figs/05-en.svg)

There is one prime to try, and $23\cdot89=2{,}047$. It went so fast because 11 is a prime. For $2^{10}-1$ the order may also be 2 or 5, and then we have more to try.

## The road so far

![Figure 6. The way from a giant to its first prime.](figs/06-en.svg)

It was late when they had eaten the last attempt. Alice wrote this on a paper bag:

::: {.verse}
**Ask the First Prime**

| A number came in hat and coat,
|     A hundred digits long,
| And said, "I share those buns with none
|     Left over. Prove me wrong."
|
| We did not work it out at all.
|     We asked its smallest prime
| How long it walked from one to one,
|     And it replied in rhyme:
|
| "My walk is shorter than my dial,
|     And must divide you, too.
| What else so small divides you? One,
|     And one will never do."
|
| The number blushed from end to end
|     And bolted through the door.
| It left its hat, its coat, and all
|     Its digits on the floor.
:::

Behind the door the stair went up to the second landing. From there came a slow voice, which counted: one three, two threes, three threes. Alice thought of the cat that brings a bun. For three guests there were 9 buns, for nine guests 513, and the threes in these heaps seemed to grow. How many threes sit in a number that is far too large to write down?

## The mathematical secret

> **Order.** Let $p$ be a prime that does not divide $a$. The order $d=\operatorname{ord}_p(a)$ is the smallest $d\ge1$ with $a^d\equiv1\pmod p$.
>
> **Back at 1.** $a^n\equiv1\pmod p$ if and only if $d\mid n$. In particular $d\mid p-1$, so $d<p$.
>
> **Theorem.** Let $n>1$ divide $a^n-1$, and let $p$ be the smallest prime factor of $n$. Then $p\mid a-1$.
>
> **Corollary.** No $n>1$ divides $2^n-1$.
>
> **Prime factors.** If $q$ is a prime and the prime $p$ divides $2^q-1$, then $p\equiv1\pmod q$.

How to read the signs: $d\mid n$ says that $d$ divides $n$. The line $a^d\equiv1\pmod p$ says that $a^d$ and $1$ are the same place on the dial of $p$, so $p$ divides their difference. $\operatorname{ord}_p(a)$ is one name for one number, the length of the walk of $a$.

Why is the walk at 1 only after multiples of $d$? Take $n$ steps as whole rounds of $d$ and a rest of fewer than $d$ steps. The rounds change nothing. So the rest alone leads to 1, and since $d$ is the first return, the rest is $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A divisor of the party | Tables of three among fifteen guests | One small prime can forbid a large number |
| Order | The walk on a dial from 1 back to 1 | Know when a power leaves 1 |
| Multiples of the order | The lamps that burn at equal distances | Read a huge exponent at once |
| The first prime | Nobody below it from whom to get a length | Show that there is no solution |
| One less than the base | The table of the fast doughs | See which first prime is possible |
| Prime factors of $2^{11}-1$ | One prime among 45 numbers | Take a number apart with few trials |

## Think about it

1. Can 91 guests share in the first recipe? Name the first prime, the length of its walk, and the reason.
2. Domgrun uses a dough that becomes three times as large. Can an odd number of guests, more than one, share with nothing over?
3. The root of $2^{13}-1=8{,}191$ is a little more than 90. Which primes must you try, if you use the walk?

::: {.answers}
**Answers.** 1. No. $91=7\cdot13$, so 7 is the first prime. Its walk has three steps, and 91 is not a multiple of 3. 2. No. The first prime of $n$ would have to divide $3-1=2$, so it would be 2, and an odd number has no factor 2. 3. A prime factor is one more than a multiple of 13. Up to 90 these are 14, 27, 40, 53, 66 and 79, and only 53 and 79 are primes. Neither divides 8,191, so 8,191 is a prime.
:::

## History notes

**A belief that lasted.** Dickson's history of the theory of numbers says that very many early writers believed $2^p-1$ to be a prime for each odd prime $p$. The beginning looks good: 7, 31 and 127 are primes. In 1536 Hudalricus Regius noted that $2^{11}-1=2{,}047$ is $23\cdot89$. He also took $2^9-1=511$ apart into $7\cdot73$. Both factors of 2,047 are one more than a multiple of 11, as they must be. The walk on the dial needs only one trial to find what the belief had missed.

*Source: L. E. Dickson, "History of the Theory of Numbers", volume I, 1919, preface and chapter I; the PrimePages, "Mersenne Primes: History, Theorems and Lists".*

**The number 641.** In a paper written in 1732 Leonhard Euler announced that $2^{32}+1=4{,}294{,}967{,}297$ is not a prime, because 641 divides it. The paper gives no clue how he found this. In a later paper he studied which divisors such numbers can have, and used the result to show it again. With our walk one sees why the search is short. The order of 2 must be 64, so a prime factor is one more than a multiple of 64. The primes of this kind are 193, 257, 449, 577 and 641. The fifth trial succeeds.

*Source: The Euler Archive, pages on E26 and E134, "Theoremata circa divisores numerorum".*
