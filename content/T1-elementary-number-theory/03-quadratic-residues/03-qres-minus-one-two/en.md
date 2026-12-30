---
title: Two Special Gates
form: 2
quote: "A gate that leads to grass is a good gate. All the rest is carpentry."
by: "The oldest goat, to anyone who asks"
---

Since April the goats had been standing in the hall of 7 in front of gate 6. They did not push and they did not complain. Gate 6 is the last gate of that hall, and behind the last gate of each hall in this cave there is a passage to the meadow. One can smell the grass through the boards.

It was May when Gunnakarr came to ask what could be done about it. We remember the rule: in the hall $p$ one calls a number, the echo is the remainder of its square modulo $p$, and the gate with the number of the echo opens. Gate 6 had never opened for anybody. In the hall of 13 the last gate opens for $5$, and there the goats go in and out. He had made a list, with the last gate and also with gate 2, because the goats like the number 2.

| Hall | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 |
|---|---|---|---|---|---|---|---|---|---|---|
| Last gate | shut | open | shut | shut | open | open | shut | shut | open | shut |
| Gate 2 | shut | shut | open | shut | shut | open | shut | open | shut | open |

Is there an order in these two rows? If there is one, somebody should tell the goats.

![Figure 1. The goats wait in the hall of 7. Behind the last gate there is grass.](figs/01-en.svg)

::: {.verse}
**The Goats at Gate Six**

| They stood by gate six in the hall number seven
| From April until it was May.
| "There's grass," said the eldest, "as green as in heaven,
| One board and a half from the hay."
|
| A goat can stand still on four feet for a year
| And chew on the end of a coat.
| If ever a gate will swing open from here
| Is more than you learn from a goat.
:::

## The last gate

The last gate of the hall $p$ has the number $p-1$, and that is $-1$ on the dial. So the question is whether $-1$ is the remainder of a square. The last tale gave us a test for this: raise the number to the power $\frac{p-1}{2}$, half of the round, and see if it stops at $1$ or at $-1$. For most gates this is some work. For $-1$ it is none. If you multiply $-1$ by itself again and again, you get $1$ for an even number of factors and $-1$ for an odd number.

So we only ask whether half of the round is even. In the hall of 13 it is $6$, and the last gate opens. In the hall of 7 it is $3$, and the last gate stays shut. In general $\frac{p-1}{2}$ is even when $4$ divides $p-1$. **The last gate opens exactly in the halls that leave $1$ when they are divided by $4$.** An odd prime that is not of this kind leaves $3$. Look at the list again: $5$, $13$, $17$ and $29$ are the halls with an open last gate, and no others.

![Figure 2. Ten halls, sorted by the remainder after division by 4. A full circle is a hall whose last gate opens.](figs/02-en.svg)

The goats could have waited in the hall of 7 until the hill was worn away.

For the open halls one can even name a caller. In the hall of 13 multiply all twelve numbers. Each number has a partner with which it makes $1$: the twelve multiples of $2$ are all different modulo $13$, so one of them leaves $1$, and it is $2\cdot7=14$. The same goes for every other number. A number that is its own partner is a caller of gate 1, and gate 1 has only the callers $1$ and $12$. All the others stand in pairs. So the whole product is $1\cdot12\equiv-1$. Now write the upper half with a minus: $12$ is $-1$, $11$ is $-2$, and so on down to $7$, which is $-6$. The six minus signs cancel in pairs, and we have

$$-1\equiv(1\cdot2\cdot3\cdot4\cdot5\cdot6)^2\pmod{13}.$$

There is the caller: $1\cdot2\cdot3\cdot4\cdot5\cdot6=720$, and this leaves $5$. If half of the round is odd, as in the hall of 7, one minus sign is left over, and the trick finds no caller. It cannot find one, because there is none.

![Figure 3. The twelve numbers of the hall of 13 in two rows. Each number of the lower row is minus the one above it.](figs/03-en.svg)

## Primes that never run out

The rule for the last gate has a use far away from goats. Do the primes that leave $1$ modulo $4$ ever come to an end? Take the ones that you know, for example $5$ and $13$, and make the number $N=(2\cdot5\cdot13)^2+1=16901$. Let $q$ be any prime that divides $N$. In the hall of $q$ the square of $130$ is $-1$, so the last gate opens, and so $q$ leaves $1$ modulo $4$. But $q$ is not $5$ and not $13$, because $N$ leaves $1$ when it is divided by $5$ or by $13$. So $q$ is a new one. (Why is there a $2$ in the product? It makes $N$ odd. So $q$ is odd too, and the rule for the last gate holds for the hall of $q$.) With a longer list it works in the same way, and so there is no last prime of this kind.

## Gate 2, and a fold

For gate 2 Oliver expected the same rule once more. He asked for the remainder by $4$ and looked at the list. The halls 3 and 7 both leave $3$. In the hall of 3 gate 2 is shut, and in the hall of 7 it opens. So for gate 2 the remainder by $4$ cannot decide.

The test asks for $2^{(p-1)/2}$. In the hall of 13 that is $2^6$, and there is a way to find it without working it out. Take the lower half of the numbers, $1$ to $6$, and double each of them:

$$2,\;4,\;6,\;8,\;10,\;12.$$

Three of them have landed in the upper half. Now fold the paper in the middle, between $6$ and $7$, so that each number $x$ of the upper half lies on $13-x$. The number $8$ lies on $5$, $10$ on $3$ and $12$ on $1$. After the fold we have $2$, $4$, $6$, $5$, $3$, $1$. These are the numbers from $1$ to $6$ again, each of them once. Each number that changes its place is one fold, and here there are three.

![Figure 4. The doubles of 1 to 6 in the hall of 13. Three of them are above the fold, and folding brings them to the empty places 5, 3 and 1.](figs/04-en.svg)

A fold is a minus sign, for $13-x\equiv-x$. So let us multiply the six doubles in two ways. As doubles, they make $2^6\cdot(1\cdot2\cdot3\cdot4\cdot5\cdot6)$. As folded numbers, they make the same product $1\cdot2\cdot3\cdot4\cdot5\cdot6$ with three minus signs. That product can be cancelled on both sides, because $13$ does not divide it:

$$2^6\equiv(-1)^3=-1\pmod{13}.$$

Gate 2 stays shut in the hall of 13. To find this for another hall, we need no multiplication at all. We only count the folds.

This is **Gauss's lemma**, and it works for each gate $a$ in the hall of an odd prime $p$ that does not divide $a$. Take $a$ times the numbers of the lower half, and count how many remainders land in the upper half. If the count is even, gate $a$ opens, and if it is odd, the gate stays shut. Why does the fold always give each number of the lower half once? If two numbers $k$ and $m$ landed on the same place, then $ka\equiv ma$ or $ka\equiv-ma$. Divide by $a$: then $k$ and $m$ are equal, or they are mirror images. But two numbers of the lower half are never mirror images.

## Counting by eights

For gate 2 one counts fast. The doubles are all the even numbers from $2$ to $p-1$, and there are $\frac{p-1}{2}$ of them. How many land in the lower half? The double $2k$ is below the middle $\frac p2$ exactly when $4k$ is smaller than $p$. So we count the multiples of $4$ below $p$. In the hall of 13 these are $4$, $8$ and $12$, that is three, and three doubles stay, $2$, $4$ and $6$. The other $6-3=3$ are folded.

Now let the hall grow by $8$. Then there are $4$ more even numbers. There are also $2$ more multiples of $4$, so $2$ more doubles stay in the lower half, and the other $2$ are folded. The number of folds grows by $2$. Whether it is even or odd does not change! The halls 3, 11 and 19 have $1$, $3$ and $5$ folds, and in all of them gate 2 is shut.

![Figure 5. The even numbers in the halls 3, 11 and 19. The full ones lie above the middle and are folded. Each time there are two more.](figs/05-en.svg)

So only the remainder by $8$ counts, and four small halls decide for all the others.

| Remainder by 8 | A hall | Folds | Gate 2 |
|---|---|---|---|
| 1 | 17 | 10, 12, 14, 16 | open |
| 3 | 3 | 2 | shut |
| 5 | 5 | 4 | shut |
| 7 | 7 | 4, 6 | open |

**Gate 2 opens exactly in the halls that leave $1$ or $7$ when they are divided by $8$.** On a dial with eight places these are the two neighbours of $0$.

![Figure 6. One dial for each question. For the last gate the remainder by 4 counts, for gate 2 the remainder by 8. The place 0 and the other even places are not used, because p is odd.](figs/06-en.svg)

And what about gate $p-2$, which is $-2$? Its sign is the product of the two signs that we know. They agree if $p$ leaves $1$ (both open) or $3$ (both shut) by $8$, and then the product is $1$. So $-2$ opens in these halls.

All of this needs a prime, because the test with half of the round holds only for primes. The number $21$ leaves $1$ by $4$, but in the hall of 21 nobody opens the last gate. And $15$ leaves $7$ by $8$, but in the hall of 15 nobody opens gate 2.

## A factor without a search

Is $2^{11}-1=2047$ a prime? One can divide it by $3$, by $5$, by $7$ and so on. Or one looks at the hall of 23. There $23=2\cdot8+7$, and so gate 2 opens. By the test, $2$ is back at $1$ after half of the round, and half of the round is $11$. So $2^{11}\equiv1\pmod{23}$, and $23$ divides $2^{11}-1$. Indeed $2047=23\cdot89$. In the same way $47$ divides $2^{23}-1$, a number with seven digits, and we know it without having seen the number.

![Figure 7. The powers of 2 in the hall of 23. After 11 steps they are back at 1, and so 23 divides 2047.](figs/07-en.svg)

Alice told the goats about the hall of 7. They thought it over for one more day. Then they walked to the hall of 13, and $5$ was called for them, and nobody has seen them wait since.

## The road so far

![Figure 8. The steps of the tale.](figs/08-en.svg)

::: {.verse}
**By Four and by Eight**

| One more than a four, and the last gate swings wide,
| Three more, and it never will do.
| The half of the round is the thing to decide:
| If it's even, the goats can go through.
|
| For two, make your steps from the wall to the wall
| And fold back the half that is far.
| Then count what you folded, and that will be all:
| If it's even, the gate is ajar.
|
| Leaves one, or leaves seven: it opens all right.
| Leaves three, or leaves five: it will not.
| Take eight for the two, and take four for a bite
| Of grass on the green meadow plot.
:::

Gunnakarr is content for the moment. He can say in any hall if the last gate opens and if gate 2 opens. But in the hall of 23 gate 2 opens, and he stands there and does not know for whom. How does one get from an echo back to its caller?

## The mathematical secret

> **The number −1.** For an odd prime $p$, $\left(\frac{-1}{p}\right)=(-1)^{(p-1)/2}$. So $-1$ is a quadratic residue modulo $p$ exactly when $p\equiv1\pmod4$. Then $\left(\frac{p-1}{2}\right)!$ is a root of $x^2\equiv-1\pmod p$.
>
> **Gauss's lemma.** Let $p$ be an odd prime that does not divide $a$. Let $\mu$ be the number of the products $a,2a,\dots,\frac{p-1}{2}a$ whose remainder modulo $p$ is larger than $\frac p2$. Then $\left(\frac ap\right)=(-1)^\mu$.
>
> **The number 2.** $2$ is a quadratic residue modulo $p$ exactly when $p\equiv1$ or $p\equiv7\pmod8$. The number $-2$ is one exactly when $p\equiv1$ or $p\equiv3\pmod8$.
>
> **Primes.** There are infinitely many primes $p\equiv1\pmod4$.

The Legendre symbol $\left(\frac ap\right)$ is $1$ if gate $a$ opens and $-1$ if it stays shut. It is not a fraction. The sign $!$ means the product of all whole numbers from $1$ up to that number, and $\mu$ is the Greek letter mu, here the number of folds.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The last gate | Grass in the halls that leave 1 by 4 | To know if $x^2\equiv-1$ has a solution |
| The half product | 1 · 2 · 3 · 4 · 5 · 6 leaves 5 in the hall of 13 | To name a caller of the last gate |
| New primes from old | 130 times 130 and one more | To see that the primes 4k + 1 have no end |
| Gauss's lemma | Fold the strip and count | To find a sign by counting |
| Gate 2 | The neighbours of 0 on the dial of 8 | To know if $x^2\equiv2$ has a solution |

## Think about it

1. Does the last gate open in the hall of 61? Does gate 2 open there? And in the hall of 71?
2. Find the sign of $3$ in the hall of 7 with Gauss's lemma.
3. Gate 2 and the last gate both open in the hall $p$. What does $p$ leave after division by $8$? Find such a hall in the list.

::: {.answers}
**Answers.** 1. $61=15\cdot4+1$, so the last gate opens, and $61=7\cdot8+5$, so gate 2 stays shut. $71=17\cdot4+3=8\cdot8+7$, so there the last gate stays shut and gate 2 opens. 2. The products $3$, $6$, $9$ leave $3$, $6$, $2$. Only $6$ is above $3.5$. There is one fold, so the sign is $-1$. 3. It leaves $1$, because it leaves $1$ by $4$ and $1$ or $7$ by $8$. The hall of 17 is one.
:::

## History notes

**The number 2047.** Numbers like $2^n-1$ have led careful people into mistakes. In 1536 Hudalricus Regius showed that $2^{11}-1=2047$ is not a prime, but $23\cdot89$. In 1603 Pietro Cataldi had correct results for the exponents $17$ and $19$, and then he wrote that $23$, $29$, $31$ and $37$ also give primes. Fermat showed in 1640 that he was wrong about $23$ and $37$, and Euler showed in 1738 that he was wrong about $29$. For the exponent $23$ the hall of 47 is enough, and gate 2 opens there.

*Source: The PrimePages, "Mersenne Primes: History, Theorems and Lists".*

**A race between two kinds of primes.** In a letter of 1853 Pafnuty Chebyshev wrote that among the primes there are more of the form $4n+3$ than of the form $4n+1$. Both kinds have no end, but if one counts them in order of size, the first kind is ahead for a long time. The kind with grass behind the last gate takes the lead for the first time at $26\,861$. The next prime is $26\,863$, it belongs to the other kind, and the lead is gone at once.

*Source: Andrew Granville and Greg Martin, "Prime Number Races", arXiv math/0408319.*
