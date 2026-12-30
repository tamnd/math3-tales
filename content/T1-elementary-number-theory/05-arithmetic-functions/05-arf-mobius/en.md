---
title: Plus, Minus, Nothing
form: 2
quote: "I went straight across. If they had wanted me to walk round it, they should have said so on the page."
by: "The cat, about page 6"
---

The answer came in the next morning on four purple paws. During the night the office cat had slept on the ink pad of the fifth counter. Then he had got up, stretched himself, and walked across a book that lay open on the table.

The registrar was so upset that her slippers squeaked. It was not one of the old books. It had been ordered by the bead seller of the Bell Hills, who came for it at noon.

![Figure 1. The bead seller's book in the morning. The cat did not see anything wrong with it.](figs/01-en.svg)

The bead seller threads beads on strings, blue ones and orange ones. A string with six beads costs twice as much as one with three. But whoever buys the pattern blue, blue, orange, blue, blue, orange has been cheated. That is only blue, blue, orange, written twice. The seller called a string honest if it is not a shorter one, written several times. His book says on page $n$ how many honest strings with $n$ beads there are.

| Page | All strings | Honest strings |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 4 | 2 |
| 3 | 8 | 6 |
| 4 | 16 | 12 |
| 5 | 32 | 30 |
| 6 | 64 | a paw |

The numbers in the middle can be had without a book. Each bead has two colours to choose from, so with six beads there are $2\cdot2\cdot2\cdot2\cdot2\cdot2=2^6=64$ strings. But how many of them are honest?

## Too much is taken away

Oliver was sure that this would take a minute. From the 64 strings one takes away the dishonest ones. Some of these are a string of three, written twice. There are 8 strings of three, so 8 go away. The others are a string of two, written three times, and so 4 more go away. That leaves 52.

Alice wrote down the eight and the four, to be on the safe side. The string with only blue beads was in the first list. It was also in the second.

![Figure 2. The dishonest strings with six beads. The two strings with a single colour lie in both rings.](figs/02-en.svg)

Blue, blue, blue, twice, is the same as blue, blue, three times. The two strings with a single colour have been taken away two times each. One must give them back once:

$$64-8-4+2=54$$

::: {.verse}
**The All-Blue String**

| "I'm three and three," the blue string cried,
|     "And I am two and two and two!
| They struck me off from either side,
|     And once, I think, would surely do.
|
| You owe me one. So put it back
|     And mark it with a plus this time.
| One purple plus upon the black,
|     And I'll forgive you for the crime."
:::

Are there no others in both lists? Close such a string to a ring. If it is made of threes, it looks the same after a turn by three beads. If it is made of pairs, it looks the same after a turn by two. So if it is in both lists, one may turn it by three beads forwards and then by two beads back, and it still looks the same. All in all it has moved by one bead. So each bead has the colour of its neighbour, and there is only one colour.

Fifty-four could be written over the paw. But Alice was looking at the signs. The 64 has a plus, the 8 a minus, the 4 a minus, the 2 a plus. She fetched yesterday's bookmark: 1, $-1$, $-1$, 0, $-1$, 1. And then the clerk of the fifth counter came past with her three stamps, and they were wet with purple ink.

## The stamps of the fifth counter

One remembers her rule. If a suitcase has two equal blocks, she stamps nothing, $0$. If all blocks are different, she counts them: an even number gets plus, an odd number gets minus. So 1 gets a plus, 2 and 3 a minus, 4 nothing, 5 a minus, and 6, with the blocks 2 and 3, a plus. That is the bookmark. It seems that the undoing book of yesterday is $\mu$.

Six pages prove nothing. What does the undoing book have to do? If one adds up its values at all divisors of $n$, the sum must be 1 for $n=1$ and $0$ for all others. So one has to show that the stamps of all bags of a number cancel each other. Why should there always be just as many plus stamps as minus stamps?

Alice packed the bags of 30. In the suitcase are 2, 3 and 5. She laid the bags without a 2 in the upper row: 1, 3, 5, 15. Below each bag she laid the same bag with the 2 in it.

![Figure 3. The bags of 30 in pairs. The lower bag has one block more, and therefore the opposite stamp.](figs/03-en.svg)

One block more turns even into odd and odd into even. So in each pair there is one plus and one minus, and nothing is left. This does not depend on the number 30. Any number larger than 1 has some prime in its suitcase. Take one of them, and pair each bag without it with the bag in which it is added. And what about bags with equal blocks, such as 4 and 12 in the suitcase of 12? They get a $0$ and need no partner. Only the number 1 has no block for the pairing. It has a single bag, the empty one, with a plus that nobody cancels.

$$\sum_{d\mid n}\mu(d)=\begin{cases}1&\text{for }n=1\\0&\text{for }n>1\end{cases}$$

This is the same as $\mu*1=\varepsilon$. So the undoing book is $\mu$, and the clerk with the stamps had been writing it all the time without knowing it.

## From the sums back to the book

Now it is clear what the stamps are for. Suppose that somebody has written on page $n$ of a book $g$ the sum of all $f(d)$ for the divisors $d$ of $n$. That is $g=f*1$. If one mixes $g$ with the book of stamps, the book $1$ and the book $\mu$ cancel each other, and $f$ is left:

$$f(n)=\sum_{d\mid n}\mu(d)\cdot g\!\left(\frac nd\right)$$

This is **Möbius inversion**. Put into words: take page $n$, go through its divisors $d$, open $g$ at the partner $n/d$ each time, and let the stamp of $d$ say if the number is added, taken away or left out.

With the beads it is like this. Every string is an honest one, written once or several times, and the length of the honest one divides $n$. So the 64 strings with six beads are the honest ones of the lengths 1, 2, 3 and 6 together: $2+2+6+54$. The book of all strings is the book of sums, and it can never be spoilt, because on page $n$ stands $2^n$. The divisors 1, 2, 3 and 6 have the stamps plus, minus, minus and plus, and their partners are 6, 3, 2 and 1. That gives $2^6-2^3-2^2+2^1$, Alice's sum with the string of one colour that came back.

The stamps give back other books in the same way. For page 12 one needs only four pages of the book of sums. The divisors 4 and 12 have two equal blocks, and so they do not take part.

| Book of sums $g$ | Page 12 with stamps: $g(12)-g(6)-g(4)+g(2)$ | The book $f$ comes back |
|---|---|---|
| $\sigma$, sum of the divisors | $28-12-7+3=12$ | $\mathrm{id}$, the number itself |
| $\tau$, how many divisors | $6-4-3+2=1$ | $1$ |
| $\mathrm{id}$, the number itself | $12-6-4+2=4$ | $\varphi$, the strangers |
| $2^n$, all strings | $4096-64-16+4=4020$ | the honest strings |

## The strangers come back

Look at the third row again. The strangers of all the divisors of $n$ add up to $n$, so the third counter is hidden in the most ordinary of all books, the one with $n$ on page $n$. The stamps fetch it out. With the lamps one can watch how.

![Figure 4. The lamps from 1 to 12. The multiples of 2 are switched off, then the multiples of 3. The lamps 6 and 12 were switched off twice, so 2 is given back in the sum. The four strangers of 12 are left.](figs/04-en.svg)

Six lamps go out because of the 2 and four because of the 3. The lamps 6 and 12 were counted at both, and so one gives back 2. One can also put it as a product. Half of the lamps survive the 2. These are 1, 3, 5, 7, 9, 11, and each third one of them is a multiple of 3. So two thirds of them survive the 3:

$$\varphi(12)=12\cdot\left(1-\tfrac12\right)\cdot\left(1-\tfrac13\right)=4$$

If you multiply out the brackets, you get $12-6-4+2$. For 1000, with the primes 2 and 5, there are $1000\cdot\frac12\cdot\frac45=400$ strangers, and nobody has to look at a thousand lamps.

## Rings

At noon the bead seller came. He was content with 54, but he sells rings too. He closes a string, and then nobody can see where it began. A ring may be turned round, but not turned over, because his beads are painted on one side only. How many honest rings with six beads are there? One wants to say: 64 strings, six places to begin, so $64\div6$. This is 10 and a remainder of 4.

![Figure 5. One honest ring, cut open in six places. It gives six different strings.](figs/05-en.svg)

An honest ring can be cut open in six places, and all six strings are different. If two of them were equal, the ring would look the same after a turn by fewer than six beads. Then it would be made of equal pieces and would not be honest. So the 54 honest strings lie in heaps of exactly six, and there are $54\div6=9$ rings. The dishonest ones do not give full heaps. The all-blue ring gives the same string at each cut. That is why $64\div6$ goes wrong.

![Figure 6. The nine honest rings with six beads. Rings that are mirror images count as two, because a ring may not be turned over.](figs/06-en.svg)

One thing more comes out of this. The number of honest strings with $n$ beads can always be divided by $n$, for each number of colours. If $n$ is a prime $p$, only the strings of one colour are dishonest. With $a$ colours these are $a$ strings. So $a^p-a$ can be divided by $p$ for every prime $p$. This is Fermat's little theorem. For $p=7$ and two colours, $128-2=126=7\cdot18$.

People use it to test large numbers. For 4 one gets $16-2=14$, which cannot be divided by 4, so 4 is not a prime. But the test can only say "not a prime". The number $341=11\cdot31$ is no prime, and still $2^{341}-2$ can be divided by it.

## The road so far

![Figure 7. From a paw on page 6 to the book of strangers.](figs/07-en.svg)

The page with the paw was not thrown away. It hangs over the fifth counter, and the clerk sings under it when the registrar is at lunch:

::: {.verse}
**Song of the Fifth Counter**

| One block, and down the minus comes,
|     And two blocks make it plus,
| But two alike, and I put down
|     A nothing, without fuss.
|
| The bags come in by two and two,
|     And one has one block more.
| A plus, a minus: out they go,
|     They cancel at the door.
|
| But when the number 1 comes in,
|     With one bag, light as air,
| He gets a plus, and no one comes
|     To take it off his chair.
:::

The registrar had become thoughtful. If one cat can spoil one book, then all books should be written again for safety, a hundred pages each. For page $n$ one needs a stamp for each divisor of $n$, even if it is the stamp for nothing. She looked at the ink pad, which was small and rather hairy. How much purple ink does one need for the whole year?

## The mathematical secret

> **The sum of the stamps.** $\sum_{d\mid n}\mu(d)=1$ for $n=1$ and $=0$ for $n>1$. In short, $\mu*1=\varepsilon$.
>
> **Theorem (Möbius inversion).** For arithmetic functions $f$ and $g$,
>
> $$g(n)=\sum_{d\mid n}f(d)\ \text{ for all }n$$
>
> if and only if
>
> $$f(n)=\sum_{d\mid n}\mu(d)\,g(n/d)\ \text{ for all }n.$$
>
> **Strangers.** $\varphi(n)=\sum_{d\mid n}\mu(d)\,\frac nd=n\prod_{p\mid n}\left(1-\frac1p\right)$.
>
> **Strings.** With $a$ colours there are $P_a(n)=\sum_{d\mid n}\mu(d)\,a^{n/d}$ **primitive** strings of length $n$. The number $n$ divides $P_a(n)$, and there are $P_a(n)/n$ primitive rings.

How to read the signs: $\sum_{d\mid n}$ adds over all divisors $d$ of $n$, and $\prod_{p\mid n}$ multiplies over all primes $p$ that divide $n$, each one once. "Primitive" is the word in the books for "honest". The proof of the theorem is one line in each direction: if $g=f*1$, then $g*\mu=f*(1*\mu)=f*\varepsilon=f$, and if $f=g*\mu$, then $f*1=g*(\mu*1)=g$. The theorem needs the sums for all divisors of $n$. A single page of $g$ is not enough.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\mu*1=\varepsilon$ | Bags in pairs, with and without the 2 | See why the stamps cancel |
| Möbius inversion | A paw on page 6 | Get a book back from its sums |
| Giving back | The all-blue string | Do not take away twice |
| $\varphi(n)=n\prod(1-\frac1p)$ | Twelve lamps | Count strangers without a list |
| Primitive strings and rings | A ring, cut in six places | Divide by $n$ without a remainder |
| $p$ divides $a^p-a$ | Only strings of one colour are left out | Show that a number is not a prime |

## Think about it

1. Add up the stamps of all divisors of 60. Then use the stamps to find $\varphi(60)$.
2. With three colours, how many honest strings with four beads are there, and how many honest rings?
3. In the suitcase of $n$ there are three different primes, some of them perhaps several times. How many divisors of $n$ have a stamp that is not $0$?

::: {.answers}
**Answers.** 1. The sum is $0$, as for each number larger than 1. $\varphi(60)=60-30-20-12+10+6+4-2=16$. 2. $3^4-3^2=81-9=72$ strings, since the stamp of 4 is $0$. That makes $72\div4=18$ rings. 3. Only bags without equal blocks count, so each prime is in or out: $2\cdot2\cdot2=8$. Four have a plus and four have a minus.
:::

## History notes

**The lecture that cost nothing.** August Ferdinand Möbius, the only child of a dancing teacher, became professor of astronomy in Leipzig in 1816. He was not a good lecturer, and paying students stayed away. So he had to announce that his lectures were free of charge before anybody thought them worth taking. In 1832 there appeared his paper on turning series back into the ones they came from, and in it is the function that bears his name. He had no sign for it. Franz Mertens gave it the letter $\mu$ in 1874.

*Source: MacTutor History of Mathematics, J. J. O'Connor and E. F. Robertson, "August Ferdinand Möbius"; Jeff Miller, "Earliest Uses of Symbols of Number Theory".*

**Very probable, and false.** One can also add up the stamps in the order of the visitors, from 1 on. Up to 100 this sum stays between $-4$ and 2. In 1897 the same Mertens calculated much further. The sum up to $x$, taken without its sign, was always smaller than $\sqrt x$, and he called it "very probable" that this never changes. An important guess about the primes, the Riemann hypothesis, would have followed from it. In 1985 A. M. Odlyzko and H. J. J. te Riele proved that he was wrong. Somewhere the sum becomes too large, but their proof does not say where.

*Source: MathWorld, E. W. Weisstein, "Mertens Conjecture"; MacTutor History of Mathematics, "Franz Mertens".*
