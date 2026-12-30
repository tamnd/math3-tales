---
title: The Houses on the Left Side
form: 2
quote: "One stone in three on the left side is mine. Nobody has ever invited me over."
by: "House 3, right side"
---

If one side of the road ran out of houses, Tullakarr would not have to cross it with her ladder any more, and she would not complain. Oliver would complain, if it was the left one. He is left-handed, and he had just founded the Club of the Left Side. In the evening he went out to invite the members, with a pile of cards and a whole cake.

The left side has the stones that leave 1 when one divides them by 4: 5, 9, 13, 17, 21 and so on. The right side has the stones that leave 3: 3, 7, 11, 15, 19. (The even stones lie in the middle, and only the 2 has a house.) At stone 9 there was nobody. Oliver put it down to the holidays. Then he came to stone 21.

::: {.verse}
**The Club of the Left Side**

| He had a card for every door
|     Along the left-hand way:
| "The Left Side Club will meet at four.
|     Here is some cake. Good day."
|
| House five was glad to get a card,
|     House thirteen shook his hand.
| At twenty-one he knocked so hard
|     The stone could hardly stand.
|
| Two neighbours came across the street,
|     A seven and a three.
| "This stone is ours. We like it sweet.
|     Is that the cake for tea?"
:::

![Figure 1. Both sides of the road. Stone 21 lies on the left side, and its two owners live on the right.](figs/01-en.svg)

## Whose stones lie on the left

Stone 21 is $3\cdot7$, so it belongs to the houses 3 and 7. Both are on the right. How can two houses on the right own a stone on the left? A number on the right is one less than a multiple of 4. If one multiplies two of them, the two minus signs meet, and $(-1)\cdot(-1)=1$:

$$(4a-1)(4b-1)=4(4ab-a-b)+1.$$

So the product stands on the left. It is the same table as for plus and minus:

| times | left | right |
|---|---|---|
| **left** | left | right |
| **right** | right | left |

For the right side this little table is all we need. Let us begin there.

## The right side never ends

Suppose that somebody says that 3, 7 and 11 are all the houses on the right. Multiply them, take four times the product, and subtract 1:

$$4\cdot3\cdot7\cdot11-1=923=13\cdot71.$$

The number 923 is one less than a multiple of 4, so it stands on the right. Can all its prime factors come from the left? No, since left times left stays left. At least one of them must be on the right. Here it is 71. And it cannot be on the list, because 3, 7 and 11 divide the next number, $924$, and so they do not divide 923. So the list was not complete, and it is the same for each other finite list. This is the old proof of Euclid with a small change.

Oliver wanted the same for the left side at once. Four times the product, plus 1! His first list had only the 5 on it, and $4\cdot5+1$ is 21.

There he stood again, at the stone with the wrong neighbours. A number on the left does not need a prime from the left, since two from the right will do as well.

## A number that lets nobody else in

So for the left side one needs numbers of a better kind, which no house on the right can divide. Alice tried squares plus 1, with even numbers to be squared:

| $a$ | $a^2+1$ | Its primes |
|---:|---:|---|
| 2 | 5 | 5 |
| 4 | 17 | 17 |
| 8 | 65 | 5 and 13 |
| 12 | 145 | 5 and 29 |
| 18 | 325 | 5, 5 and 13 |

No 3, no 7, no 11. All of these primes live on the left. Is this luck?

Let us ask a dancer. (There was a whole school of them in Chapter 2.) She wears the number $a$ and dances on a round dial with $p$ marks. She starts at 1, and each step multiplies the mark on which she stands by $a$. Only the remainder modulo $p$ counts. The number of steps until she is back at 1 for the first time is the order of $a$ modulo $p$.

Now let $p$ be an odd prime that divides $a^2+1$. Then $a^2$ is one less than a multiple of $p$. So after two steps the dancer is at the last mark, $p-1$, which one may also call $-1$. This is not the mark 1, as $p$ is not 2. After four steps she is at $(-1)\cdot(-1)=1$. Could she have been there before? If one step were a round, she would be at 1 after two steps too. If three steps were a round, the fourth step would take her from 1 to 1, and then one step would be a round. So her round has exactly four steps.

![Figure 2. The dancer on the dial with 13 marks, with a = 5, since 13 divides 5² + 1 = 26. She is at 12, that is at −1, after two steps, and at home after four.](figs/02-en.svg)

On the dial with 13 marks she is at home after 4, 8 and 12 steps, and 12 is $13-1$. Fermat's little theorem says that this always happens: after $p-1$ steps each dancer is at home, whatever number she wears, as long as $p$ does not divide it. Since each round of ours has four steps, $p-1$ is a multiple of 4. So $p$ leaves 1 when one divides it by 4. A house can only divide $a^2+1$ if it is on the left side (or if it is the 2).

The rest is Euclid once more. Take the left houses of a list, multiply them, take twice the product and square it, and add 1. From 5 and 13 one gets $130^2+1=16{,}901$. All prime factors of such a number are on the left, and none of them is on the list. So the left side never ends either, and Tullakarr must go on crossing the road.

## The new part

Are there also endlessly many houses that leave 1 when divided by 5? Or by 12? For this one needs numbers that let in only dancers with a round of 5 steps, or 12.

Where does $a^2+1$ come from? Give the dancer the number 10. On which dials is she back at 1 after four steps? On those where $p$ divides $10^4-1$. Take this number apart:

$$10^4-1=9999=9\cdot11\cdot101.$$

The 9 is $10-1$. On the dial with 3 marks she never leaves the 1, so one step is a whole round. The $9\cdot11$ is $99=10^2-1$. On the dial with 11 marks her round has two steps. Only the 101 is new. On the dial with 101 marks she goes from 1 to 10, to 100, to 91 and back to 1, and these are four steps. And 101 is $10^2+1$.

It is the same with other numbers in place of 4. Take $10^n-1$, and take out all parts that have come before with a smaller divisor of $n$. What is left is the **new part**. For 6, the divisors 1, 2 and 3 have brought the parts 9, 11 and 111 before. Then $999{,}999=9\cdot11\cdot111\cdot91$, and 91 is the new part.

![Figure 3. The numbers 10ⁿ − 1 as products. The orange part at the end of each row is new. All other parts stand in a row above.](figs/03-en.svg)

With a letter $x$ in place of 10 one gets formulas. The one for four is

$$x^4-1=(x-1)(x+1)(x^2+1).$$

The new part for $n$ is written $\Phi_n(x)$, with the Greek letter Phi. Here are five of them, with their values at 10:

| $n$ | New part $\Phi_n(x)$ | Value at 10 | Its primes |
|---:|---|---:|---|
| 3 | $x^2+x+1$ | 111 | 3 and 37 |
| 4 | $x^2+1$ | 101 | 101 |
| 5 | $x^4+x^3+x^2+x+1$ | 11,111 | 41 and 271 |
| 6 | $x^2-x+1$ | 91 | 7 and 13 |
| 12 | $x^4-x^2+1$ | 9,901 | 9,901 |

The 37 leaves 1 when divided by 3. The 41 and the 271 leave 1 when divided by 5, the 7 and the 13 when divided by 6, the 9,901 when divided by 12. Only the 3 in the first line does not fit. But 3 is a divisor of $n=3$. Only the divisors of $n$ can slip in like this. For each other prime factor $p$ of $\Phi_n(a)$ the dancer needs exactly $n$ steps (why, stands after the box), and so $p-1$ is a multiple of $n$, as it was with four.

With that, Euclid's proof works for each $n$: there are endlessly many primes that leave 1 when divided by $n$.

## Four doors

And the houses that leave something else? Sort them by their last digit, and you have ten doors. Behind the door 5 there is only house 5, behind the door 2 only house 2, and behind 0, 4, 6 and 8 there is nobody. All numbers that end in 5 have the divisor 5 in common with 10. A common divisor lets in one house at most.

![Figure 4. The houses below 1,000, sorted by their last digit. The doors 2 and 5 have one house each.](figs/04-en.svg)

The other four doors are open: 1, 3, 7 and 9. For the door 1 we have the new part $\Phi_{10}$. For some other doors people have found tricks, but none of them serves all doors. Still, it is true for all: if $a$ and $n$ have no common divisor except 1, then endlessly many primes leave $a$ when divided by $n$. Gustav Lejeune Dirichlet proved it in 1837. He gave each door a bowl of its own, like the one on Tullakarr's cart, and showed that none of them has an upper end. How he keeps the bowls apart needs more tools than we have here, so we take this theorem on trust.

In 1896 it was proved, too, that in the long run the open doors get equal shares. For the last digits this means a quarter each. For the two sides of the road it means a half each.

## The race

Equal shares in the long run still leave room for a small lead. Tullakarr has kept a book:

| Up to stone | Right side | Left side |
|---:|---:|---:|
| 100 | 13 | 11 |
| 1,000 | 87 | 80 |
| 10,000 | 619 | 609 |
| 100,000 | 4,808 | 4,783 |
| 1,000,000 | 39,322 | 39,175 |

The right side leads in each line. Oliver walked on until, at house 26,861, the left side was one ahead for the first time. He cheered. The next house, 26,863, was on the right, and it was even again. His next lead came at house 616,841.

![Figure 5. How many houses the right side is ahead, up to stone 30,000. After the first few hundred stones, the line comes back to zero only near 26,861.](figs/05-en.svg)

This does not disturb the equal shares. Up to a million the lead is 147, out of more than 78,000 houses. That is about two in a thousand.

## The road so far

![Figure 6. From the stone with the wrong neighbours to all open doors.](figs/06-en.svg)

At the first meeting of the club, Alice read the minutes:

::: {.verse}
**Minutes of the Club**

| When right meets right, the product stands
|     Upon the other side.
| When left meets left, it never lands
|     Across. And so we tried
|
| Four times the lot and one less: there
|     A right-hand house must be.
| And one more than an even square
|     Gives left-hand houses, free.
|
| The dancer's back where she began
|     In four steps, and no more.
| So take one from the prime: you can
|     Divide the rest by four.
|
| And every door that is not barred
|     By a divisor's hand
| Stays open. But the proof is hard.
|     Tonight we let it stand.
:::

"About half of all houses belong to us," said Oliver, and he was content. For the great dinner of the club he sent cards to the other half too, because of the cake. On the cards stood: "Come at about seven." Tullakarr turned her card over and over. What exactly does one promise when one says "about"?

## The mathematical secret

> **The new part:** $\displaystyle x^n-1=\prod_{d\mid n}\Phi_d(x)$. $\Phi_n$ is called the $n$th cyclotomic polynomial.
>
> **Its primes:** if a prime $p$ divides $\Phi_n(a)$ and does not divide $n$, then $a$ has order $n$ modulo $p$, and $p\equiv1\pmod n$.
>
> **It follows:** for each $n\ge1$ there are infinitely many primes $p\equiv1\pmod n$.
>
> **Dirichlet's theorem (not proved here):** if $\gcd(a,n)=1$, there are infinitely many primes $p\equiv a\pmod n$.

How to read the signs: $p\equiv a\pmod n$ says that $p$ and $a$ leave the same remainder when divided by $n$. "Cyclotomic" means "circle-dividing", because the $n$ solutions of $x^n=1$ in the complex numbers divide a circle into equal parts, like the hours of a dial. Exact definition: $\Phi_n(x)$ is the product of all $x-\zeta$, where $\zeta$ needs exactly $n$ steps to come back to 1. All its coefficients are integers. Up to $n=104$ they are only $0$, $1$ and $-1$, and at $n=105$ a $-2$ appears.

Why is the dancer not at home earlier? If she had come home after $d<n$ steps, $a$ would be a zero modulo $p$ of an old part and of the new part at the same time. So it would be a double zero of $x^n-1$. At a double zero the derivative $nx^{n-1}$ is zero too. But $p$ divides neither $n$ nor $a$. For the endless list one puts in a multiple of $n\,p_1p_2\cdots p_r$ that is large enough. The value of $\Phi_n$ then leaves $1$ or $-1$ when divided by $n$ and by each prime on the list, because the last coefficient of $\Phi_n$ is $1$ or $-1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $4N-1$ | Left times left stays left | Find a new house on the right |
| $a^2+1$ | A dancer with a round of four steps | Find a new house on the left |
| New part $\Phi_n$ | The last part in the row, which no row above has | Find primes that leave 1 when divided by $n$ |
| Dirichlet's theorem | A door is open unless a common divisor shuts it | Know which progressions contain endlessly many primes |
| Equal shares | The race with a small lead | Tell shares from numbers |

## Think about it

1. Why does $6N-1$ give new primes that leave 5 when divided by 6, and why does $6N+1$ not do the same for those that leave 1? Look at 25.
2. $\Phi_6(5)=21=3\cdot7$. The 3 does not leave 1 when divided by 6. Does this break the rule?
3. How many houses leave 6 when one divides them by 9?

::: {.answers}
**Answers.** 1. Except for 2 and 3, primes leave 1 or 5 when divided by 6. A product of numbers that all leave 1 leaves 1 again, so $6N-1$ needs at least one prime that leaves 5. But two that leave 5 make a number that leaves 1, for example $25=5\cdot5$. 2. No. The rule speaks only of primes that do not divide $n$, and 3 divides 6. The 7 leaves 1, as it should. 3. None. Such a number is divisible by 3, and the only prime that is divisible by 3 is the 3 itself, which leaves 3.
:::

## History notes

**A simple theorem without a proof.** Adrien-Marie Legendre said in 1785 that each open door has endlessly many primes behind it, but he gave no proof. On 27 July 1837 Gustav Lejeune Dirichlet read one to the Academy in Berlin. "No proof existed for this simple theorem until now", he wrote in his paper. He works with infinite sums over the primes, one for each door, and shows that none of them stays finite. The bowl on Tullakarr's cart is the simplest case of his method.

*Source: P. G. Lejeune Dirichlet, "There are infinitely many prime numbers in all arithmetic progressions with first term and difference coprime", translation by R. Stephan, arXiv 0808.1408, and MacTutor, "Adrien-Marie Legendre".*

**The letter about the race.** On 23 March 1853 Pafnuty Chebyshev wrote to Paul Fuss that there is "a notable difference in the splitting of the prime numbers between the two forms $4n+3$, $4n+1$". The first form, he said, contains a lot more than the second. Andrew Granville and Greg Martin tell of the race that has been run ever since. The left team is ahead for the first time at 26,861, and with the very next prime the score is even. The equal shares show only in the long run.

*Source: A. Granville and G. Martin, "Prime Number Races", arXiv math/0408319.*
