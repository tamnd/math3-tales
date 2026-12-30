---
title: Numbers with a Street and a Lane
form: 2
quote: "I have walked these hills for thirty years, and nobody has ever lived at a sum."
by: "The postman, handing back a parcel"
---

The parcel had come back for the third time, and by now it leaked.

There was a pot of glue in it, a birthday present from Rennagrun to his sister. She lived in a village where nobody had ever found time to think of names for the streets. So the houses had numbers, and hers was written on the lid: *2 + i*. The postman had tried to work it out and had given up at the plus sign. Under the number there was a second line in small letters, and it had made him angry: *If I am out, please multiply by i.*

"She is always out," said Rennagrun sadly. "She has three friends who take in her parcels."

Alice turned the parcel round until the glue ran the other way. An address with a plus in it, and one was even supposed to multiply it. What kind of number does a postman have to take with him, if he wants to get rid of a pot of glue?

## Two along the street, one up the lane

In that village the well stands in the middle and has the number $0$. The streets run from west to east, and the lanes run from south to north. From the well you go so many crossings along the street, and then so many up the lane. For lane steps the villagers write an $i$. So $2+i$ means: two crossings along the street and one up the lane. For steps the other way there are minus signs.

Such an address, $a+bi$ with whole numbers $a$ and $b$, is called a **Gaussian integer**. Adding is walking on. Now for the second line on the lid. To multiply by $i$ means a *quarter turn* round the well, to the left. The house $1$ in the street goes to $i$ in the lane, and this agrees with $1\cdot i=i$. The house $i$ goes on to $-1$.

![Figure 1. The village with the well in the middle. Each multiplication by i takes the postman a quarter turn further, from the sister to her three friends and back to her.](figs/01-en.svg)

| The house | One quarter turn further |
|---|---|
| $2+i$ | $(2+i)\cdot i=-1+2i$ |
| $-1+2i$ | $(-1+2i)\cdot i=-2-i$ |
| $-2-i$ | $(-2-i)\cdot i=1-2i$ |
| $1-2i$ | $(1-2i)\cdot i=2+i$ |

Do it twice and you have a half turn. A half turn makes $1$ into $-1$. So

$$i\cdot i=-1$$

Oliver had heard of this as something terrible, a number that does not exist. Here it was a turn in a village. With this one rule you can multiply any two addresses, just as you multiply brackets at school, and wherever $i\cdot i$ comes up you write $-1$:

$$(2+i)(3+2i)=6+4i+3i+2\,i\cdot i=4+7i$$

The carter with the bent wheel had stopped at that house: a step of two forward and one to the side, three times, then a quarter turn and twice more. So the step had been a number all along, and the drive had been a multiplication.

## Every load that is good has an address

For each address there is one plain whole number, the square of its distance from the well. By Pythagoras it is $a^2+b^2$. It is called the **norm** $N(a+bi)$. The norm of $2+i$ is $5$, and the norm of $4+7i$ is $65$. The product rule of tale 6.3 now becomes very short: *the norm of a product is the product of the norms.*

A load of tiles is good exactly when it is the norm of an address. So whoever knows how addresses fall apart into factors knows the loads.

And they do fall apart where you do not expect it. "Five is prime," said Oliver. "Five has always been prime." It is, in the street. But with the lanes there is

$$(2+i)(2-i)=4-2i+2i-i\cdot i=4+1=5$$

![Figure 2. The multiples of 2 + i are the corners of a tilted grid. Its tiles have area 5. The house 5 lies on a corner, and the house 3 does not.](figs/02-en.svg)

Does each prime break like that? If $3$ is a product of two addresses, the two norms multiply to $N(3)=9$. The cheap way is $1\cdot9$. The norm is $1$ only for the four houses $1$, $i$, $-1$ and $-i$ next to the well. They are called **units**, and to multiply by one of them is only a turn. A true break of $3$ needs norms $3\cdot3$, and $3$ is no sum of two squares. So $3$ stays in one piece.

An address that is not $0$, is no unit, and breaks only in the cheap way is a **Gaussian prime**. An address and its three turns count as one prime in four positions.

| Number | Norm | In the village |
|---|---:|---|
| $2$ | $4$ | $(1+i)(1-i)$, the same prime twice, up to a turn |
| $3$ | $9$ | stays whole |
| $5$ | $25$ | $(2+i)(2-i)$ |
| $7$ | $49$ | stays whole |
| $13$ | $169$ | $(3+2i)(3-2i)$ |

## The remainder is never far away

So far these are old facts in new words. To learn more, we must know one thing: does a number always break into the same pieces? If $5$ also broke into quite different primes, nothing could be concluded from them. In the street a number has only one factorization into primes. The reason was in Chapter 1: one can divide with a remainder that is smaller than the divisor, and from this come Euclid's algorithm and everything else.

Can you divide $5+3i$ by $2+i$ with a remainder? The multiples of $2+i$ are the corners of the tilted grid. The house $5+3i$ is on no corner, but it lies in some tile, and a tile has four corners. Take the nearest one. It is $6+3i=3\,(2+i)$, and the way from there to the house is the remainder $-1$:

$$5+3i=3\,(2+i)+(-1)$$

![Figure 3. The house 5 + 3i in the tilted grid. The nearest corner is 6 + 3i. The worst place in a tile is its middle.](figs/03-en.svg)

How far can the nearest corner be? The worst place is the middle of a tile. From there it is half a diagonal to each corner. If the side is $s$, then the square of half a diagonal is $\left(\tfrac s2\right)^2+\left(\tfrac s2\right)^2=\tfrac{s^2}2$. So the norm of the remainder is at most half the norm of the divisor. This is all that Euclid needs. Divide, take the remainder as the new divisor, divide again. The norms are whole numbers that get smaller each time, so it stops, and the last divisor is the greatest common one.

The rest is as in Chapter 1. Here it is with numbers. Suppose that the prime $2+i$ divides the product $3B$, where $B$ is some address that we do not know. Divide $3$ by $2+i$:

$$3=(1-i)(2+i)+i$$

The remainder is $i$, a unit. Now multiply everything by $B$ and bring one piece to the other side:

$$i\,B=3B-(1-i)(2+i)B$$

Both pieces on the right are multiples of $2+i$. So $iB$ is one too, and $B$ is only $iB$ in another position. The prime $2+i$ divides $B$.

It goes like this for each Gaussian prime and each address that it does not divide. They have only units in common, so Euclid ends at a unit, perhaps after more steps. *A prime that divides a product divides one of the factors.* If a number has two factorizations, each prime of the one therefore divides a prime of the other, and is the same prime up to a turn. One can cancel them pair by pair. So the factorization is unique, up to order and turns.

## The village with the long blocks

Is that not so everywhere? Behind the hill there is a village where the lanes are longer. One lane step there is $w$ with $w\cdot w=-5$. An address $a+bw$ has the norm $a^2+5b^2$, norms multiply there too, by the same calculation, and yet look at the house $6$:

$$6=2\cdot3=(1+w)(1-w)$$

The four factors have the norms $4$, $9$, $6$ and $6$, and $4\cdot9=6\cdot6$. To break one of them you would need a norm $2$ or $3$, and $a^2+5b^2$ is never $2$ or $3$. So none of them breaks. The units there are only $1$ and $-1$, so $1+w$ is not a turned $2$ or $3$. The house $6$ has two factorizations with nothing in common.

![Figure 4. The corners are the multiples of 2, and each circle has the radius 2. In the village with square blocks the circles cover everything. With long blocks a gap is left, and 1 + w lies in it.](figs/04-en.svg)

What is broken? Try to divide $1+w$ by $2$. The multiples of $2$ are corners again, and $1+w$ lies in the middle between four of them: $0$, $2$, $2w$ and $2+2w$. From each corner the remainder has the norm $1+5=6$. But the divisor $2$ has only the norm $4$. No remainder is smaller than the divisor, and Euclid's algorithm cannot go on. With square blocks this never happens.

## Thirteen meets a product

Now the reward. Take a prime $p$ that leaves $1$ when it is divided by $4$. From Chapter 3 we know that there is an $a$ for which $p$ divides $a^2+1$. For $13$ it is $a=5$, since $26=2\cdot13$. In the village it is a product:

$$26=5^2+1=(5+i)(5-i)$$

Is $13$ a Gaussian prime? Then it would have to divide one of the factors. But the multiples of $13$ have two coordinates that are both multiples of $13$, and in $5+i$ and $5-i$ the lane number is $1$ and $-1$. So $13$ divides the product and neither factor. It is no Gaussian prime, and it breaks into two pieces that are no units. Their norms multiply to $169$, and so each of them has norm $13$. A piece $x+yi$ with norm $13$ is a floor: $x^2+y^2=13$.

Thirteen was only an example. *Each prime that leaves $1$ is a sum of two squares.* It is the third proof in this chapter, after the chairs and the windmills.

It also gives the full list of the Gaussian primes: $1+i$, the primes that leave $3$, and two addresses $x+yi$ and $x-yi$ for each prime that leaves $1$, all of them with their turns.

![Figure 5. The 316 Gaussian primes with norm below 400. On the street and the main lane there are only primes that leave 3, in orange.](figs/05-en.svg)

The proof even tells you where to look. The piece that $13$ has in common with $5+i$ is the greatest common divisor of the two, and Euclid's algorithm finds that quickly. Take the prime $1069$. It divides $249^2+1$. (The power $2^{267}$ leaves $820$, where $267$ is a quarter of $1068$, and $249$ is $1069-820$. The secret below gives this method.)

| Divide | by | Remainder | Its norm |
|---|---|---|---:|
| $1069$ | $249+i$ | $73-4i$ | $5345$ |
| $249+i$ | $73-4i$ | $30+13i$ | $1069$ |
| $73-4i$ | $30+13i$ | $0$ | $0$ |

So $1069=30^2+13^2$, after three divisions. Because the norm falls at least by half each time, a prime with a hundred digits needs only some hundreds of divisions.

And the count from tale 6.3 has a reason at last. Why has $65$ sixteen points on its circle? An address with norm $65$ is made of one piece of $5$ and one piece of $13$. There are two choices for each, and then four turns.

![Figure 6. From each of the two primes one piece is chosen. This gives four addresses with norm 65, and each has four positions.](figs/06-en.svg)

$2\cdot2\cdot4=16$. Because the factorization is unique, no two choices give the same house.

## The road so far

![Figure 7. A square tile makes the remainder small, and from this comes everything else.](figs/07-en.svg)

The postman took the parcel a fourth time. At $2+i$ nobody opened. He multiplied by $i$, very carefully, with his lips moving, and at $-1+2i$ a friend took in what was left of the glue. On the way home he hummed something, and Alice wrote it down:

::: {.verse}
**The Postman's Turn**

| One step along the street is one.
|     A quarter turn, and it is i.
| Another, and the half is done:
|     Now minus one is walking by.
|
| And five, that never broke before,
|     Goes up a lane and falls in two.
| But three is still behind its door,
|     As whole as when the hills were new.
:::

Only Rennagrun was not content. The primes that stay whole, he said, were exactly his bad primes. The village of seven had written again and had sent a cake. No street and no lane would ever put seven people on two square floors. Was there nothing at all that he could do for them?

## The mathematical secret

> **Definition.** The **Gaussian integers** are the numbers $a+bi$ with $a,b\in\mathbb Z$ and $i^2=-1$. The **norm** is $N(a+bi)=(a+bi)(a-bi)=a^2+b^2$, and $N(\alpha\beta)=N(\alpha)N(\beta)$. The **units** are $1,i,-1,-i$.
>
> **Division with remainder.** For $\alpha$ and $\beta\ne0$ there are $\kappa$ and $\rho$ with $\alpha=\kappa\beta+\rho$ and $N(\rho)\le\tfrac12N(\beta)$. So each Gaussian integer that is not $0$ and no unit is a product of Gaussian primes, uniquely up to order and units.
>
> **Theorem (the Gaussian primes).** Up to units they are $1+i$, the prime numbers $q\equiv3\pmod4$, and for each prime number $p=a^2+b^2\equiv1\pmod4$ the two numbers $a+bi$ and $a-bi$.
>
> **Method.** For a prime $p\equiv1\pmod4$ take a number $c$ that is not a quadratic residue modulo $p$, and let $a$ be the remainder of $c^{(p-1)/4}$. Then $p$ divides $a^2+1$, and a greatest common divisor $x+yi$ of $p$ and $a+i$ gives $p=x^2+y^2$.

How to read the signs: $a,b\in\mathbb Z$ means that $a$ and $b$ are whole numbers. The Greek letters $\alpha$, $\beta$, $\kappa$ and $\rho$ (alpha, beta, kappa and rho) stand for addresses. A quadratic residue is the remainder of a square, as in Chapter 3.

Why is the list complete? A Gaussian prime $a+bi$ divides $(a+bi)(a-bi)=a^2+b^2$, an ordinary whole number, and so it divides one of its prime factors. All Gaussian primes are therefore found in the ordinary primes, and we have seen how those break. The formula for $r_2(n)$ follows as for $65$. If the prime $p\equiv1$ has the exponent $e$ in $n$, there are $e+1$ choices: $0,1,\dots,e$ pieces $a+bi$, and the rest $a-bi$. The primes that leave $3$ and the prime $2$ leave no choice. So $r_2(n)$ is $4$ times the product of all $e+1$, if $n$ is good. The difference $d_1(n)-d_3(n)$ is the same product, since the divisors with a prime that leaves $3$ cancel each other.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Gaussian integer $a+bi$ | Along the street, up the lane | Turn a point into a number |
| $i\cdot i=-1$ | Two quarter turns | Multiply addresses |
| Norm $a^2+b^2$ | The way to the well, squared | See loads as products |
| Division with remainder | The nearest corner of a tilted tile | Make factorization unique |
| Two factorizations of $6$ | The gap in the long block | Know that uniqueness needs a proof |
| $p$ divides $(a+i)(a-i)$ | Thirteen comes apart | Prove Fermat's theorem and find the squares |

## Think about it

1. Factor $3+4i$ into Gaussian primes. Its norm tells you where to look.
2. The numbers $2+i$ and $1+2i$ both have the norm $5$. Are they the same prime in two positions?
3. Why has $25$ exactly $12$ points on its circle, and not $16$ like $65$?

::: {.answers}
**Answers.** 1. The norm is $25=5\cdot5$, so there are two pieces of norm $5$. Try $(2+i)(2+i)=4+4i-1=3+4i$. It is a square. 2. No. The turns of $2+i$ are $-1+2i$, $-2-i$ and $1-2i$, and $1+2i$ is not among them. But it is a turn of the other piece: $(2-i)\cdot i=1+2i$. 3. Both pieces come from the same prime $5$, and the order does not matter. So there are three choices: $2+i$ twice, one of each, or $2-i$ twice. They give $3+4i$, $5$ and $3-4i$, and each has four turns.
:::

## History notes

**A bad name.** In 1832 Carl Friedrich Gauss wrote about these numbers, and he complained about their names. The subject, he said, had been "surrounded by mysterious obscurity", and he blamed "an ill adapted notation". If $1$, $-1$ and the square root of $-1$ had been called *direct*, *inverse* and *lateral* units, "instead of positive, negative and imaginary (or even impossible), such an obscurity would have been out of the question". Lateral means sideways. So he had seen the lane. The world went on saying "imaginary".

*Source: MacTutor, "Quotations: Carl Friedrich Gauss".*

**Can you walk to infinity?** Look at the map of the Gaussian primes as if they were stones in a lake. Start near the well and step from stone to stone. The steps may never be longer than some fixed length that you choose at the beginning. Can you walk as far as you like? In 1962 Basil Gordon asked this question. In the street the answer is no, because the gaps between ordinary primes become as large as you please. For the lake nobody knew it in 2014, when S. Prasad wrote about it. It is known only that small steps are not enough: with steps up to $6$ one is sooner or later stopped by a moat.

*Source: S. Prasad, "Walks on primes in imaginary quadratic fields", arXiv 1412.2310 (2014).*
