---
title: The Head Count by Steps
form: 2
quote: "I had only one piece, but it was a piece of the kind that is called a quarter."
by: "Oliver, to the cook, who had not asked what it was called"
---

The cook had baked a cake for the twelve dancers and cut it into twelve slices, and three of them were gone. Oliver did not deny it. He had eaten one thing, he said, and it said so on the flag.

This was true, in a way. In each slice the cook had put a small paper flag that says how much of the cake one has eaten up to there: $\frac1{12}$, $\frac2{12}$, $\frac3{12}$ and so on, up to $\frac{12}{12}$ for the whole cake. Then Professor Abel came by with a pencil. He is a kind man, but he cannot see a fraction that could be shorter without making it shorter. When he left, the third flag no longer said $\frac3{12}$. It said $\frac14$, and Oliver had stopped there because he wanted to have just one.

![Figure 1. The cake after the visits of Professor Abel and Oliver. Each flag stands in lowest terms, and the first three slices are missing.](figs/01-en.svg)

The cook pulled out the flags to wipe off the cream, and to keep them in order she laid them down by the lower number. One flag with a 1 below. One with a 2. Two with a 3, two with a 4, two with a 6, and four with a 12.

Then she became pale, for this row was already on her blackboard.

## The same row twice

We know the other row. On the dial of thirteen stones each dancer multiplies by the number on the back at each beat, and the number of steps until the dancer is home on stone 1 is the **order** of that number. The cook had counted plates of soup and had written: one dancer needs one step, one needs two, two need three, two need four, two need six, four need twelve.

| Number $d$ | Flags with $d$ below | How many | Dancers with $d$ steps |
|---:|---|---:|---|
| 1 | $\frac11$ | 1 | 1 |
| 2 | $\frac12$ | 1 | 12 |
| 3 | $\frac13,\ \frac23$ | 2 | 3 and 9 |
| 4 | $\frac14,\ \frac34$ | 2 | 5 and 8 |
| 6 | $\frac16,\ \frac56$ | 2 | 4 and 10 |
| 12 | $\frac1{12},\ \frac5{12},\ \frac7{12},\ \frac{11}{12}$ | 4 | 2, 6, 7 and 11 |

What has a cake to do with a dance? Oliver suggested that the dancers had been told about the cake. But the cook had chalked up the soup a week before she baked.

Let us first understand the cake alone. Why do its flags have a pattern at all? A fraction in lowest terms has an upper number $j$ and a lower number $d$ with no common divisor except 1. How many such $j$ are there from 1 to $d$? We have met this number: it is $\varphi(d)$, read "phi of $d$". For $d=1$ the only flag is $\frac11$, the whole cake, so $\varphi(1)=1$. For $d=4$ they are 1 and 3, so $\varphi(4)=2$. For $d=12$ they are 1, 5, 7 and 11, so $\varphi(12)=4$.

Each flag has a divisor of 12 below. And no fraction of this kind is missing: $\frac34$ is on the cake, because $\frac34=\frac9{12}$, and in the same way each quarter, each sixth and each third is a number of twelfths. So the groups of flags have $\varphi(1)$, $\varphi(2)$, $\varphi(3)$, $\varphi(4)$, $\varphi(6)$ and $\varphi(12)$ members, and together they are the twelve flags. A cake with $n$ slices gives for the same reason

$$\sum_{d\mid n}\varphi(d)=n.$$

The large sign says: add up $\varphi(d)$ for all divisors $d$ of $n$. For ten slices the divisors are 1, 2, 5 and 10, and the sum is $1+1+4+4=10$.

![Figure 2. The twelve flags, sorted by the lower number. The towers have the heights 1, 1, 2, 2, 2 and 4.](figs/02-en.svg)

::: {.verse}
**Only a Quarter**

| Said Oliver, "I took just one,
| And one is hardly any.
| The flag says one, so I have done
| No harm, for one's not many."
|
| The cook looked at the empty plate,
| And at the crumbs beside it.
| "It's three," she said, "that someone ate,
| And one flag cannot hide it."
:::

## One ring and no other

Now the dancers. Two of them need four steps, 5 and 8. Why are there two, and why not five or none?

Dancer 5 has the way 1, 5, 12, 8 and then 1 again. These are the powers $5^0$, $5^1$, $5^2$ and $5^3$. Now take a number from one of these four stones and sew it on a back, say the 8. Since $8=5^3$, one step of dancer 8 is three steps of dancer 5. After four beats he has done $4\cdot3=12$ steps of dancer 5, and that is three full rounds. So he is home. With 12, which is $5^2$, it is $4\cdot2=8$ steps, two full rounds. In this way all four numbers solve the equation

$$x^4\equiv1\pmod{13}.$$

Here a fact from Chapter 1 does the work. The degree of an equation is its highest exponent, here 4. On a dial with a prime number of stones, an equation of degree $d$ has at most $d$ solutions. For each solution $s$ takes a factor $x-s$ out of the equation, degree $d$ has room for only $d$ such factors, and on a prime dial a product is 0 only if one of its factors is 0.

We already have four solutions. The list is full. Anybody who is home after four beats is on the ring of dancer 5, and there is no second ring in some corner of the yard.

So to find all dancers of order 4, we only look at one ring.

| Dancer | is dancer 5 with | His way | Order |
|---|---|---|---:|
| $5^1=5$ | 1 step at a time | 1, 5, 12, 8 | 4 |
| $5^2=12$ | 2 steps at a time | 1, 12 | 2 |
| $5^3=8$ | 3 steps at a time | 1, 8, 12, 5 | 4 |
| $5^4=1$ | 4 steps at a time | 1 | 1 |

With two steps at a time one skips every second stone and is home too early, because 2 and 4 have a common divisor. By the jump rule of the last tale, the jumps that visit all four stones are 1 and 3. And these are the upper numbers of the flags with a 4 below, $\frac14$ and $\frac34$. That is how the cake got into the dance: both ask which numbers from 1 to 4 have no common divisor with 4.

![Figure 3. The ring of dancer 5 with jumps of one, two and three steps. A jump of two steps misses half of the ring.](figs/03-en.svg)

Nothing here was special about 4. If there is a dancer of order $d$, then his ring has $d$ stones, these are all the solutions of $x^d\equiv1$, and the dancers of order $d$ are the jumps without a common divisor with $d$. So there are $\varphi(d)$ of them. If there is one dancer of order $d$, there are exactly $\varphi(d)$.

If there is one. We have not shown that there is one. Perhaps on some prime dial nobody needs four steps, or twelve.

## The cloakroom

Lennadom settled this with coats. In her cloakroom each number of steps has a board with its own hooks: one hook on the board "1 step", one on the board "2 steps", two on the board "3 steps", and on each board $d$ as many hooks as $\varphi(d)$. Each dancer hangs up his coat on the board with his order.

How many hooks are there? The cake has told us: twelve. How many coats are there? Twelve, one for each stone from 1 to 12. Does each coat find its board? Yes, for the order divides 12, and each divisor of 12 has a board. Can there be more coats on a board than hooks? No, we have just seen that a board gets either $\varphi(d)$ coats or none.

Now let one board be empty, say the board "4 steps" with its two hooks. Then only ten hooks are left for twelve coats, no hook carries two, and two dancers stand there with their coats over their arms. But each of them has a board. So this cannot happen, and no board is empty.

![Figure 4. Above, the full cloakroom. Below, what would happen if the board "4 steps" stayed empty: two coats have no hook.](figs/04-en.svg)

Lennadom has not watched a single dance. She counted the same twelve in two ways, and from this she knows that there is somebody of each length, although she cannot say who.

The same goes for a dial that nobody has built yet. Take 31 stones. It is a prime, and $30$ has eight divisors.

| Steps | 1 | 2 | 3 | 5 | 6 | 10 | 15 | 30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Dancers | 1 | 1 | 2 | 4 | 2 | 4 | 8 | 8 |

The cook can lay the table for thirty people before the first of them has arrived. Eight of them will come home only at beat 30, after a visit to each stone from 1 to 30.

## Three coats on one hook

In the small yard there is a dial with eight stones. The units there, the numbers that can be undone, are 1, 3, 5 and 7. Four dancers, so Lennadom put up the boards for the divisors of 4: one hook for one step, one hook for two steps, two hooks for four steps.

Then came the coats. Dancer 1 needs one step. But $3\cdot3=9$, $5\cdot5=25$ and $7\cdot7=49$ are all 1 on this dial. Three coats hung on one hook, two hooks stayed empty, and the board came off the wall.

![Figure 5. The boards of the dial with eight stones. The hooks and the coats are both four in number, and still it goes wrong.](figs/05-en.svg)

What broke? The cake is still right: $1+1+2=4$. The fault is in the other half. The equation $x^2\equiv1$ has the degree 2, but here it has four solutions, 1, 3, 5 and 7. Eight is not a prime. For $x=3$ the product $(x-1)(x+1)$ is $2\cdot4=8$, which is 0 on this dial, although neither 2 nor 4 is 0. On a dial with a prime number of stones a product is 0 only if one of its factors is 0, and that was the reason for the short list of solutions.

So the boards promise something only for prime dials. On other dials one must look. With nine stones the count happens to be right: the six units there need 1, 2, 3, 3, 6 and 6 steps.

## The road so far

![Figure 6. Two counts of the same twelve, and what one gets from them.](figs/06-en.svg)

::: {.verse}
**Twelve Hooks and Twelve Coats**

| Twelve hooks are waiting on the wall,
| Twelve coats are coming through the hall.
| No hook may carry two, I fear,
| Though someone tries it every year.
|
| So if one little hook stays bare,
| A coat must hang upon the air.
| And since a coat has never flown,
| No hook will spend the night alone.
:::

In the evening Lennadom stood for a long time in front of the last board. It has the hooks for the longest way, and on each prime dial at least one coat hangs there. It belongs to a dancer who visits each stone except 0 before he comes home. That such a dancer exists she now knew for certain. But the boards do not say his name. How does one find him, without following all of them through the whole yard?

## The mathematical secret

> **The sum of the cake.** For each $n\ge1$
>
> $$\sum_{d\mid n}\varphi(d)=n,$$
>
> because the fractions $\frac1n,\frac2n,\dots,\frac nn$ in lowest terms have the divisors $d$ of $n$ as denominators, and each $d$ occurs $\varphi(d)$ times.
>
> **The count by orders.** Let $p$ be a prime and $d$ a divisor of $p-1$. Then exactly $\varphi(d)$ units modulo $p$ have the order $d$. In particular there is a unit of order $p-1$.
>
> **Why.** If there is one of order $d$, then its $d$ powers are all the solutions of $x^d\equiv1\pmod p$, and $\varphi(d)$ of them have the order $d$. The sum over all $d$ is $p-1$ on both sides, so no $d$ is missing.

Here $\varphi(d)$ is the number of integers $j$ from 1 to $d$ whose only common divisor with $d$ is 1, and $d\mid n$ under the sum sign means that $d$ runs through all divisors of $n$. A unit is a number with an inverse on the dial. If $p$ is not a prime, the second statement can be false.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum of $\varphi(d)$ | The flags of a cake in lowest terms | A total that is known in advance |
| One ring for each $d$ | A full list of solutions | Finding all dancers of an order from one of them |
| Jumps without a common divisor | Three steps at a time on a ring of four | Counting them: there are $\varphi(d)$ |
| Two counts of one total | Twelve hooks, twelve coats | Knowing that something exists before one has found it |
| Eight stones | Three coats on one hook | A warning: the count needs a prime |

## Think about it

1. Sort the flags of a cake with 20 slices by the lower number. How many are in each group?
2. The dial with 7 stones has six dancers. How many of them need 1, 2, 3 and 6 steps? Check it with dancer 3.
3. On the dial with 15 stones the dancers 4, 11 and 14 all need two steps. Which part of the argument breaks?

::: {.answers}
**Answers.** 1. The divisors 1, 2, 4, 5, 10 and 20 have 1, 1, 2, 4, 4 and 8 flags, together 20. 2. $\varphi(1)$, $\varphi(2)$, $\varphi(3)$ and $\varphi(6)$ are 1, 1, 2 and 2. Dancer 3 goes 1, 3, 2, 6, 4, 5 and needs six steps, and with five steps at a time he is dancer 5, the other one with six. 3. The equation $x^2\equiv1$ has the four solutions 1, 4, 11 and 14, and not at most two. Fifteen is not a prime: for $x=4$ the product $(x-1)(x+1)=3\cdot5$ is 0 there, although neither factor is.
:::

## History notes

**A name for the count.** The number $\varphi(n)$ got its English name late. In 1879 J. J. Sylvester proposed one in the second volume of the American Journal of Mathematics. The function "of any number I shall here and hereafter designate as its $\tau$ function and call its *Totient*", he wrote. The letter was not taken up, but the word was: in English $\varphi(n)$ is called "totient" to this day.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor History of Mathematics Archive, entry "Totient".*
