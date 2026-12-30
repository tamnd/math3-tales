---
title: What a Multiplication Costs
form: 2
quote: "Small steps are cheap. It is the second one, and the ten thousand after it, that I have to charge for."
by: "The guard, about his price list"
---

The door stood in the side of a hill, and instead of a keyhole it had a number: $2{,}021{,}027$. Under the number was a brass plate. *If I am prime, knock. If I am not prime, tell me the smaller one of my two parts. I listen to one answer each evening.* Beside the door, next to a kitchen chair, stood a guard. Inside the hill people made locks, he said, and the door of a lock factory should not have a common keyhole.

Alice and Oliver looked at the number. A prime is a number above $1$ that only $1$ and itself divide. This one could be prime, or it could be a product of two smaller numbers. A wrong answer would cost a whole evening. A slow method would cost evenings too. So before they began, they wanted to know the price of each way.

How do you find out what a calculation costs before you have done it?

![Figure 1. The door, its number and the guard. The plate allows one answer for each evening.](figs/01-en.svg)

## A price list for small steps

The guard had a price list, because he had a price list for everything. It had one unit, the **small step**: multiply two single digits, or add two of them, and keep in mind what is carried. Everybody can do that, and a machine can do it too.

A sum of two numbers with $7$ digits goes along the row once, so it costs about $7$ small steps. In a product every digit of the first number must meet every digit of the second one. Lay the meetings out as tiles, and you get a square floor with $7\times7=49$ tiles.

Now Oliver wanted the price for numbers that are twice as long. Twice as long, he said, is twice the work. For the sum he was right. But the floor becomes twice as long and also twice as wide.

![Figure 2. Each tile is one meeting of two digits. The floor for 14 digits has room for four floors for 7 digits.](figs/02-en.svg)

The tiles show why the price depends on the **length** of a number and not on its size. A number with $14$ digits is ten million times as large as one with $7$ digits, but the floor is only four times as large.

## The staircase of squares

In this land one often needs a power, such as $3^{13}$, and of the power one needs only what is left when a number $n$ divides it. We write $a\equiv b\pmod n$, read "a is congruent to b modulo n", if $a$ and $b$ leave the same remainder. Remainders sit at a round table with $n$ places. A product may be sent to its place at once, before one goes on. For whoever takes a multiple of $n$ away from a factor takes away only whole rounds of the table from the product, and whole rounds change no place.

Oliver wanted to multiply by $3$ again and again, which takes $12$ products. Alice squared instead. Each square doubles the exponent: from $3^1$ to $3^2$, to $3^4$, to $3^8$. Then she took the stairs that she needed, because $13=8+4+1$.

| Stair | $3^1$ | $3^2$ | $3^4$ | $3^8$ |
|---|---:|---:|---:|---:|
| Remainder modulo $101$ | 3 | 9 | 81 | 97 |
| Needed for $13$ | yes | no | yes | yes |

$$97\cdot81\equiv80,\qquad 80\cdot3=240\equiv38\pmod{101}$$

So $3^{13}$ leaves $38$. That took three squares and two more products, five in all. The number $3^{13}$ itself is $1{,}594{,}323$, and it never had to appear. This way of climbing is called **repeated squaring**.

![Figure 3. Two ways to the exponent 13. Above, each arrow doubles the exponent, and each stair is as high as its exponent. The orange stairs 8, 4 and 1 together are 13. Below, one goes in steps of the same size.](figs/03-en.svg)

Each new stair doubles what we can reach, so twenty stairs reach past a million. For the exponent $2{,}021{,}026$, which is the number of the door less one, there are $20$ squares and at most as many further products. In this case it is $11$, so there are $31$ products. Each product has $49$ tiles. To find its remainder one must divide by a number with $7$ digits. The answer of this division has up to $7$ digits, and each of them is multiplied by the $7$ digits of the divisor, so that is up to $49$ tiles more. That makes $31\cdot98=3038$ small steps. At three seconds for each step and three hours for an evening, Alice could do $3600$ steps before bedtime. So one power fits into one evening.

What such a power would tell them about the door, nobody had said yet. But now they knew what it cost.

## The honest search

The other way needs no cleverness. Divide the number by $2$, by $3$, by $5$, by $7$ and so on, and see whether a remainder is left. This is **trial division**. The search has an end: if $n=a\cdot b$, the smaller part is never above $\sqrt n$. If both parts were above $\sqrt n$, their product would be above $n$.

![Figure 4. The divisors of 36 come in pairs, and the two hands of a pair hold each other across 6. So a search from the left can stop at the square root.](figs/04-en.svg)

The square root of the door is a little more than $1421$. The number is odd, so only odd numbers can divide it, and from $3$ to $1421$ there are $710$ of them. A division costs at most $16$ small steps: if the divisor has $4$ digits, the answer has $4$ digits too, and that gives $4\times4$ tiles. A shorter divisor needs no more. So the search costs at most $710\cdot16=11{,}360$ steps, a little more than three evenings. One can pay that.

It was Oliver who asked whether a larger door would be much worse. The guard turned his chair round. On the back somebody had painted a number with $30$ digits, an old door that had never been opened. Oliver thought it over. The search goes only up to the square root, and the root of a number with $30$ digits has only $15$. Half the digits is half the work, he said, and fifteen is not much. He fetched a chair and a thermos flask and began with $3$.

::: {.verse}
**An Evening's Work**

| He took a chair, he took a flask,
|     A pencil and a bun,
| And said, "It's not a heavy task,
|     And soon I shall be done."
|
| He tried the three, the five, and then
|     The seven and the nine.
| Each left a rest, and once again
|     He started a new line.
|
| The bun was gone, the flask ran dry,
|     The moon rose past the hill.
| When forty million years go by
|     He will be trying still.
:::

The poem is polite. Below a number with $15$ digits there can be $500$ million million odd numbers. Let us be generous and give Oliver only three seconds for a whole division. Even then he needs more than forty-seven million years. What counts for the search is how *large* the root is, and half the digits do not make half the size. If two digits are added to the number, the root gets one more digit, and there are ten times as many divisors to try.

## What happens when the number gets longer

The four prices can now stand in one table. The question is what each of them does when the number gets twice as long, from $7$ digits to $14$. The table does not speak of our door, but of the worst case for each length. The largest numbers with $7$ digits need $24$ squares and up to $24$ further products, so a power can cost $48\cdot98=4704$ steps.

| Work | With $7$ digits | With $14$ digits | Grows about |
|---|---:|---:|---:|
| One sum | 7 | 14 | 2 times |
| One product | 49 | 196 | 4 times |
| One power modulo $n$, at most | 4,704 | 36,848 | 8 times |
| Trial division, odd divisors | 1,580 | 5,000,000 | 3,165 times |

Why $8$ times in the third line? A number that is twice as long needs twice as many products, and each of them costs four times as much, and $2\cdot4=8$. The last line grows far more. With $28$ digits it would be multiplied by ten million once more.

"Then we need a faster machine," said Oliver, whose thermos flask was empty.

Let us give him one. It does a thousand million small steps in each second. We even let it do a whole division in a single step.

| Digits | One power, at most | Trial division, at most |
|---|---:|---:|
| 20 | 0.0001 seconds | 5 seconds |
| 30 | 0.0004 seconds | 6 days |
| 40 | 0.0009 seconds | 1,600 years |
| 50 | 0.0017 seconds | 160 million years |
| 600 | 3 seconds | a number of years with 284 digits |

![Figure 5. The time for both ways on the same machine. One mark upwards means ten times longer. The blue line is nearly flat, the orange line climbs without a rest.](figs/05-en.svg)

If the machine becomes a thousand times faster, trial division gains six digits: the same patience now reaches $36$ digits instead of $30$. The power gains far more, because numbers that are ten times as long cost it only about a thousand times as much.

The search needs all this time only in the unlucky case. If the number is divisible by $3$, it is done in a second, and a sensible person always tries the small primes first.

## One tile for free

Is the square floor the lowest price of a product? Look at $23\cdot14$. In the four corners stand $2\cdot1$, $2\cdot4$, $3\cdot1$ and $3\cdot4$. The two middle ones are only needed together, as $8+3=11$.

![Figure 6. The product 23 · 14 with four tiles. The two orange tiles are only needed as a sum, and one product gives both.](figs/06-en.svg)

And their sum can be had with one product. Multiply $(2+3)\cdot(1+4)=25$. All four corners are in it. Take away the two that we know already, $2$ and $12$, and $11$ is left. So $23\cdot14=200+110+12=322$, with three products instead of four and a few more sums. If the parts are long numbers and not digits, one can save again inside each part, and so on. For $1024$ digits one can cut in half ten times, and each time three products do the work of four. So the $4^{10}=1{,}048{,}576$ tiles become $3^{10}=59{,}049$. For short numbers the additional sums eat up what was saved, so on the guard's list the old price stayed.

## The road so far

![Figure 7. From the small step to the choice of the way.](figs/07-en.svg)

::: {.verse}
**The Price List**

| A sum goes once along the row,
|     A product fills a square.
| To reach a power, up you go
|     And double every stair.
|
| But he who tries each part by hand
|     Will wish he had not tried:
| Two digits more, and you will stand
|     Ten times as long outside.
:::

So the two friends had a plan for their evenings. The search through $710$ divisors could wait, for it would be there tomorrow and the day after too. For tonight there was one power to be had, at the price of $31$ products. The guard folded his list, and then he said something odd: he did it every day, and he could tell a great deal about a number from a single power, although he had never found a divisor in his life. What can a power tell about a number if it finds no divisor?

## The mathematical secret

> We count **digit operations**: one product or sum of two single digits, with the carry. Let $n$ have $k$ digits, and let $a$ and $b$ be smaller than $n$. Then the usual methods need
>
> a number of steps in proportion to $k$ for a sum, and to $k^2$ for the remainder of $a\cdot b$ modulo $n$.
>
> **Repeated squaring** finds the remainder of $a^e$ modulo $n$ with at most $2\log_2e$ products. For $e<n$ this is in proportion to $k^3$.
>
> **Trial division:** a composite number $n$ has a prime factor $p\le\sqrt n$. In the worst case the search needs about $\frac12\sqrt n\approx\frac12\cdot10^{k/2}$ divisions by odd numbers.

How to read the signs: $\log_2e$ is the number of times that you must double, starting from $1$, to reach $e$. "In proportion to $k^3$" means at most a fixed number times $k^3$, and the fixed number depends on how you count, but not on $n$. A price such as $k^3$, with a fixed exponent, is called **polynomial**. A price such as $10^{k/2}$, with the length in the exponent, is called **exponential**. In the end the second kind overtakes each price of the first kind.

A product of whole numbers can cost less than $k^2$. If it is cut into halves again and again, as with $23\cdot14$, the price is in proportion to $k^{1.585}$, where $1.585$ is $\log_23$, because each cut makes three products of half the length.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Length, not size | Four tiled floors in a large one | Know what grows, and how quickly |
| Repeated squaring | Stairs that double, and some of them are orange | Find a remainder of a huge power |
| Remainder after each product | A place at the round table with $n$ places | Keep the numbers short |
| Stop at the square root | Hands that hold each other across $6$ | End an honest search as early as possible |
| Two kinds of growth | A flat line and a steep line | Choose the method before the machine |
| Three products for four | One tile for free | Multiply long numbers more cheaply |

## Think about it

1. How many products does Alice need for $3^{16}$ modulo $101$, and how many for $3^{15}$? Why does the smaller exponent cost more?
2. The factory wants a new door with $7$ digits that keeps a trial division busy for as long as possible. Should its two prime parts be about equal, or should one be small?
3. A machine becomes a million times faster. How many more digits does trial division reach in the same time? What if the machine is only a hundred times faster?

::: {.answers}
**Answers.** 1. For $16$ there are $4$ squares and nothing else, so $4$ products. For $15=8+4+2+1$ there are $3$ squares and $3$ more products, so $6$. What counts is how many stairs are needed. 2. About equal. The search ends at the smaller part, and this is largest when both are near the square root. A door with the part $7$ is open after three divisions. 3. A million is the square root of $10^{12}$, so it gains $12$ digits. A hundred is the square root of $10^4$, so it gains $4$.
:::

## History notes

**One week in autumn.** Is the square floor the lowest price for a product? In 1956 the mathematician Andrei Kolmogorov supposed that it is, because people have multiplied like this for thousands of years, and somebody would have found a better way. In the autumn of 1960 he said it again in a seminar at Moscow University. Anatoly Karatsuba sat there and wanted to prove it. Within a week he had found the opposite: a way that needs fewer steps, with an exponent of about $1.585$. Kolmogorov told the seminar about it himself, and with that the seminar was at an end. In 1962 he wrote a short article on the method and had it printed under the names of Karatsuba and Yuri Ofman. Karatsuba learned of the article when he was given the copies.

*Source: A. A. Karatsuba, "The Complexity of Computations", Proceedings of the Steklov Institute of Mathematics 211 (1995), 169 to 183.*
