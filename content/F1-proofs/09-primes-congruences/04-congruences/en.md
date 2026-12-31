---
title: The Clock with Seven Hours
form: 2
quote: "I have counted all night and am as wise as before."
by: "The clock over the yard door, if it could speak"
---

Beside the door to the yard there is a brass lever, and above the door hangs the clock with seven hours, from 0 to 6. Each parcel that goes out presses the lever, and the hand moves on by one. The cart holds seven parcels. When the hand comes back to 0, the driver calls "Full!" and drives off, and the next cart is pushed to the door.

On Thursday morning the postmistress looked up at the clock. It stood at 3, as on the evening before, and three parcels lay on the cart. All was in order. Only she was a little tired, because something had clicked under her bedroom all night long. On the lever hung a few black hairs.

::: {.verse}
**The Night Shift**

| Click, went the lever. The hand went on one.
| Click, went the lever. The cat thought it fun.
| Parcels by hundreds, and none of them there,
| Passed through the office that night in the air.
|
| Morning came in, and we looked at the clock:
| Three, as on Wednesday. It gave us no shock.
| Seven by seven had gone round the ring,
| And of those sevens it told not a thing.
:::

![Figure 1. The clock at the yard door. The hand shows how many parcels lie on the unfinished cart.](figs/01-en.svg)

How often had Euclid pressed? The clock could not say. If he had pressed 7 times, it would stand at 3, and with 70 times or with 700 also. But it did say that the number of times was a multiple of 7, or else the hand would be somewhere else.

## Numbers that the clock cannot tell apart

The cart with the three parcels was sent off, and the hand was put back to 0. Then Oliver had the job at the lever until noon. When the driver of the last cart asked how many parcels had gone out, Oliver looked up and said that there had been three. There had been 52, and $52=7\cdot7+3$. The clock had kept only the 3 that were not on a full cart.

So each hour stands for many numbers at once. At the hour 3 the clock stands after 3 parcels, after 10, 17, 24, and also after 52. From one of these numbers to another it is always a number of full rounds.

![Figure 2. Each hour collects its numbers. Two numbers on the same ray differ by full rounds of seven.](figs/02-en.svg)

There are two ways to say that the clock cannot tell two numbers apart. One can say that they leave the same remainder when they are divided by 7. Or one can say that their difference is a multiple of 7. Is it the same? If both leave 3, the 3 falls out when one subtracts, and only full sevens are left. And if the difference is made of full sevens, one gets from one number to the other by full rounds, and the hand ends where it was. So the two sentences always agree.

Such numbers are called **congruent modulo 7**. One writes $52\equiv3\pmod7$. The three lines instead of two are a reminder that the numbers need not be equal.

The clock also goes backwards. Suppose that it has just come to 0, and before the driver has left, somebody carries the last parcel back into the house. Then the hand goes back to 6. So $-1\equiv6\pmod7$, and the difference is 7, as it should be.

## Calculating with what is left

In the afternoon 40 more parcels went out. Alone they would bring an empty clock to 5, since $40=5\cdot7+5$. Before noon it had stood at 3. So Alice moved a finger from 3 on by 5, passed the 0, and landed on 1. And 92 is indeed $13\cdot7+1$. Nobody has to know how many full carts there were, since they add nothing to the hour.

But what about multiplying? A month has 27 working mornings. The postmistress wished to know where the hand would stand after 27 mornings with 52 parcels each, if it started at 0. Oliver calculated $52\cdot27=1404$ and divided. Remainder 4. Alice did not calculate 1404. The number 52 stands at 3, and 27 stands at 6, since $27=3\cdot7+6$. She multiplied these two hours, $3\cdot6=18$, and 18 stands at 4. That could be luck.

She drew the 1404 parcels as a rectangle, 52 long and 27 wide, and cut it where the full sevens end.

![Figure 3. 52 times 27 in four pieces. In three of them one side is made of full sevens. Only the small corner of 3 times 6 can leave a remainder.](figs/03-en.svg)

| Piece | How large | Full carts? |
|---|---:|---|
| 49 · 21 | 1029 | yes |
| 49 · 6 | 294 | yes |
| 3 · 21 | 63 | yes |
| 3 · 6 | 18 | two full carts, and 4 parcels are left |

In the first three pieces there is a side that is a multiple of 7, so the whole piece is one too. What the clock sees is the corner, and the corner is the product of the two remainders. This does not depend on 52 and 27. Each number is full sevens and a remainder, and so each product falls into four such pieces. One may take the remainders **before** one adds or multiplies.

## The printer's bill

Towards evening the printer sent his bill. He had delivered 2026 sheets of stamps at 38 pennies each, and he asked for 76998 pennies. The postmistress knows her printer. It was he who had made the stamps with the 1. But she had no wish to multiply again after the envelope of Tuesday.

The clock over the door has a drawer with other dials. Alice took the one with nine hours. She had chosen it because of our way to write numbers. A ten is one more than nine, a hundred is one more than 99, a thousand is one more than 999. So on this clock 10, 100 and 1000 all stand at 1.

![Figure 4. The 2026 on the clock with nine hours. From each thousand, each hundred and each ten only 1 is left over. That is the sum of the digits.](figs/04-en.svg)

The number 2026 is two thousands, no hundred, two tens and six. On the clock with nine hours that makes $2+0+2+6=10$, and 10 is 1. To know where a number stands, one adds its digits. In the same way 38 gives $3+8=11$, and that is 2. So the right product must stand at $1\cdot2=2$. And the bill? For 76998 the sum is 39, then $3+9=12$, then 3.

The hand of the bill stands at 3, and the true one stands at 2. So the bill is wrong. Nobody had multiplied 2026 by 38, and still it was certain.

The printer apologised and sent a new one. Now it was 76898 pennies. Its digits give 38, then 11, then 2. Oliver reached for the pen to write "correct" on it. The clock had agreed, had it not?

Alice put the dial with seven hours back. There 2026 stands at 3, because $2026=289\cdot7+3$, and 38 stands at 3 too. The product stands at 9, which is 2. But $76898=10985\cdot7+3$ stands at 3.

| | Must stand at | First bill 76998 | Second bill 76898 |
|---|---:|---:|---:|
| Nine hours | 2 | 3 | 2 |
| Seven hours | 2 | 5 | 3 |

![Figure 5. The second bill on two clocks. The nine hours find nothing, the seven hours find a mistake.](figs/05-en.svg)

The second bill was wrong as well. The right number is 76988. The printer had swapped two digits, an 8 and a 9, and the sum of the digits does not notice that.

If two numbers stand at different hours, they are different. If they stand at the same hour, they may be equal, or they may differ by full rounds. So a clock can prove that a bill is wrong, but no clock proves that it is right.

## One thing that does not work

One can add, subtract and multiply on each clock. Oliver supposed that one can also cancel. If $2\cdot a$ and $2\cdot b$ stand at the same hour, must $a$ and $b$ stand at the same hour? On the dial with six hours $2\cdot3=6$ stands at 0, and $2\cdot0$ stands at 0. But 3 and 0 are different hours. To be a multiple of 6, the number $2\cdot(a-b)$ needs a factor 2 and a factor 3. The 2 in front has brought the 2 already, so $a-b$ only has to bring the 3. It need not be a multiple of 6.

![Figure 6. Six hours. Twice 3 and twice 0 land on the same hour.](figs/06-en.svg)

On the clock with seven hours this 2 does no harm. If 7 goes into $2a-2b=2\cdot(a-b)$, then by Euclid's lemma (tale 9.1) it goes into 2 or into $a-b$, and into 2 it does not go. So $a$ and $b$ stand at the same hour. One may cancel a number if the clock has a prime number of hours and the number does not stand at 0.

## The road so far

![Figure 7. What lies on what. From one sentence about full rounds come the calculating, the test by nines and its limits.](figs/07-en.svg)

::: {.verse}
**What a Clock Knows**

| A clock forgets the size of things
|     And keeps what's left alone.
| Yet take a product, and it brings
|     The hour that is its own.
|
| If bill and clock do not agree,
|     Then send the bill away.
| If they agree, there still may be
|     A fault. It will not say.
:::

In the drawer there lay one more thing, a small crank with the label "times". One screws it to the back of the clock, and then the hand no longer goes on by one. With each turn the hour is multiplied by a fixed number. Oliver set the crank to 3 and the hand to 1. If one turns and turns, where does the hand go, and does it ever come back to 1?

## The mathematical secret

In the second part of the box, $a'$ is a second number that may take the place of $a$, as 3 took the place of 52.

> **Congruence.** Let $n\ge1$ be a natural number. Two integers $a$ and $b$ are congruent modulo $n$ if $n\mid a-b$. One writes $a\equiv b\pmod n$. This holds exactly when $a$ and $b$ leave the same remainder when divided by $n$.
>
> **Calculating.** If $a\equiv a'$ and $b\equiv b'\pmod n$, then $a+b\equiv a'+b'$, $a-b\equiv a'-b'$ and $a\cdot b\equiv a'\cdot b'\pmod n$. So also $a^k\equiv(a')^k\pmod n$ for each natural number $k$.

One reads $a\equiv b\pmod n$ as "$a$ is congruent to $b$ modulo $n$". The number $n$ is the number of hours.

For the product one needs one line:

$$ab-a'b'=a\cdot(b-b')+(a-a')\cdot b'.$$

Both brackets are multiples of $n$, so the whole right side is one. In Chapter 6 an equivalence relation was a relation that sorts things into classes, so that each thing lies in exactly one. Congruence is one, and its classes are the hours, each with all its numbers.

**The rule of nines.** Since $10\equiv1\pmod9$, each power of ten is congruent to $1$. So each number is congruent modulo $9$ to the sum of its digits.

**A warning.** From $c\cdot a\equiv c\cdot b\pmod n$ it does not follow that $a\equiv b\pmod n$. It does follow if $c$ and $n$ have no common divisor except $1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Congruent modulo 7 | Three parcels on the cart, whatever the cat has done | Only what is left over counts |
| Same remainder or multiple of 7 | From one number to the other by full rounds | Two ways to say one thing |
| Remainders before multiplying | The small corner of 3 times 6 | Large products without large numbers |
| The sum of the digits | From each ten and each hundred 1 is left over nine | A quick test for a calculation |
| A passed test is not a proof | The bill with two swapped digits | Same hour: right or wrong by full rounds |

## Think about it

1. What is the last digit of $7^{100}$, that is, of a hundred sevens multiplied together? Which clock helps here?
2. Somebody says that $4372\cdot59=257848$. Test it by nines.
3. On the clock with seven hours 10 and 3 stand at the same place. May one replace the exponent 10 in $2^{10}$ by 3? Calculate both powers and compare the hours.

::: {.answers}
**Answers.** 1. The last digit is the hour on a clock with ten hours. There $7\cdot7=49$ stands at 9, and $9\cdot9=81$ stands at 1. So four sevens give 1, and a hundred sevens are 25 groups of four. The last digit is 1. 2. The number 4372 has the digit sum 16, so 7. The number 59 has 14, so 5. The product must stand at $35$, that is 8. But 257848 has the sum 34, so 7. It is wrong. (Right is 257948.) 3. No. $2^3=8$ stands at 1, and $2^{10}=1024=146\cdot7+2$ stands at 2. The exponent is not an hour. It counts how often one multiplies.
:::

## History notes

**Eight, kept aside.** The test by nines is old. The Italian Fibonacci uses it in his book "Liber abaci" of 1202. He has divided 13976 by 23 and has got 607 with 15 left over. Is it right? The 13976 gives 8 by nines, and he tells the reader to keep the 8 aside. The 607 gives 4, and the 23 gives 5. Their product is 20, and that is 2. Then come the 15 that were left over, and $2+15=17$ gives 8 again, as was kept aside.

*Source: Jeff Miller and contributors, "Earliest Known Uses of Some of the Words of Mathematics (C)", entry "Casting out nines", MacTutor History of Mathematics Archive.*
