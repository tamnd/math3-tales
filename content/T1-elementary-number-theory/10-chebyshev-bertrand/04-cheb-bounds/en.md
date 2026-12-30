---
title: Not Too Many, Not Too Few
form: 2
quote: "The gentleman was right in every line. We have not sold him anything since."
by: "The oil merchant's clerk"
---

The oil merchant knew lamp lighters, and he had long given up asking them for a number. His form had only two lines. "Certainly not more than ... cans." "Certainly not less than ... cans." Below them, in small letters, it said that both lines had to be true.

Tullakarr wanted oil for the first million stones. While she looked for her glasses, Oliver filled in the form. There cannot be more houses than stones, so he wrote: not more than 1,000,000. And there cannot be fewer than none, so he wrote: not less than 0. He signed it, and it went to the post before anybody else had read it. The merchant answered on the next day. He said thank you, and he would send something between no oil and a million cans.

![Figure 1. The form for a million stones. What Oliver wrote is true.](figs/01-en.svg)

::: {.verse}
**I Never Err**

| "The cat has more than minus one
|     And less than ninety tails.
| I'm somewhat smaller than the sun
|     And lighter than the whales.
|
| I've not been wrong in years," he said,
|     "Not once, by day or night."
| "And which of us has got ahead,"
|     We asked, "by being right?"
:::

A bound is a promise in one direction. It costs nothing if it is far away. So the question is how close one can bring the two lines to the truth without counting the houses. We have a tool for this from the last tale, the number in the middle, $\binom{2n}n$. We know that it is less than $4^n$ and at least $4^n/(2n)$, and we know which primes are in it. If we compare its size with its primes, we get both lines of the form.

## A lid on the upper half

First the line "not more than". Look at the houses between stone 500 and stone 1,000. All of them are in the number $\binom{1000}{500}$, each once. So their product divides this number, and it cannot be larger. The number itself is less than $4^{500}$. This is a lid, and all houses of this piece must fit under it, multiplied together.

And they are large. Each of them is more than 500. If there were 112 of them, their product would be more than $500^{112}$, and this is already larger than $4^{500}$. So there are at most 111 houses between stone 500 and stone 1,000. In truth there are 73. We did not need to look at a single one of them.

This is how one gets an upper bound for things that one has not seen. They must all fit into one box, the box has a known size, and no thing in it is small.

## Half of the road, and half again

What about the road before stone 500? It gets a lid too. The houses from 250 to 500 have a product below $4^{250}$, those from 125 to 250 a product below $4^{125}$, and so on down the road.

![Figure 2. The road is cut in halves again and again. Each piece has its own lid, and the exponents of all lids together stay below 1000. In the grey piece at the start the cutting goes on.](figs/02-en.svg)

If one multiplies all these products, one adds the exponents: $500+250+125+\dots$ However long one goes on, the sum stays below 1,000, because each new piece fills only half of what is still open. So the product of all houses up to stone 1,000 is less than $4^{1000}$. The halves do not always come out even, but with a little care this is true for each stone $n\ge1$:

$$\prod_{p\le n}p<4^n.$$

The sign on the left is a product over all primes up to $n$. The little care comes after the box at the end of the tale.

| Stone $n$ | Product of all houses up to $n$ | Lid $4^n$ |
|---:|---:|---:|
| 10 | 210 | 1,048,576 |
| 20 | 9,699,690 | $1.1\cdot10^{12}$ |
| 30 | 6,469,693,230 | $1.2\cdot10^{18}$ |

The lid sits rather high. But both columns grow in the same way: ten stones more give a few more digits, again and again. In the first tale we put a weight $\log p$ at each house. The sum of these weights is the logarithm of the product, so we now know that it stays below $n\log4\approx1.39\,n$.

![Figure 3. The blue stair is the sum of the weights of all houses up to stone n. It stays below the orange line, which belongs to the lid.](figs/03-en.svg)

## From weights to houses

Tullakarr does not need weights. She needs houses. The trouble is that small houses weigh little, and many of them could sit under the lid. But there cannot be many small numbers. Up to $\sqrt n$ there are at most $\sqrt n$ houses, even if one stood on each stone. All others are larger than $\sqrt n$, and $\log\sqrt n$ is half of $\log n$, because $\sqrt n\cdot\sqrt n=n$. For a million stones, for example, $\log1{,}000{,}000\approx13.8$ and $\log1000\approx6.9$. So each of these houses has a weight of more than $\frac12\log n$. If there are $k$ of them, then all weights together give

$$k\cdot\tfrac12\log n<n\log4,\qquad\text{so}\qquad k<2\log4\cdot\frac n{\log n}.$$

Here both sides were multiplied by 2 and divided by $\log n$. With the small houses added, the first line of the form is ready:

$$\pi(n)<\sqrt n+2\log4\cdot\frac n{\log n}.$$

The constant $2\log4$ is about 2.77. For a million stones this gives at most 201,686 houses. Oliver's line said 1,000,000.

## Nobody carries more than 2n

Now the second line, "not less than". Here one has to show that there are many houses, and a lid cannot help. But the same number can.

Think of $\binom{2n}n$ as a heavy load that is delivered to the road. The primes have to carry it together, and each prime $p$ takes its own power $p^k$, the one that is in the number. From the last tale we know the rule of the porters: this power is at most $2n$. Even the 2 may carry no more than the others.

![Figure 4. The load for n = 30. Each of the twelve porters carries a power of his prime, and none of them carries more than 60.](figs/04-en.svg)

And the load is large, at least $4^n/(2n)$. If nobody can take more than $2n$, there must be many porters. There are at most as many of them as there are houses up to stone $2n$, that is $\pi(2n)$. So

$$\frac{4^n}{2n}\le\binom{2n}n\le(2n)^{\pi(2n)}.$$

For $2n=1000$ the load is a little more than $10^{298}$. A porter may carry at most $1000=10^3$, so 99 porters can carry at most $10^{297}$, and that is not enough. There must be at least 100 of them. Logarithms do the same sum for each $n$. Put $x=2n$, so that $4^n=2^x$, and multiply both ends of the line above by $x$. Then $2^x\le x^{\pi(x)+1}$, and the logarithms of the two sides are $x\log2$ and $(\pi(x)+1)\log x$. For $x=1000$ this says that $693.1$ is at most $6.908$ times $\pi(x)+1$. So $\pi(x)+1$ is at least $100.3$, and $\pi(x)$ is at least $99.3$, which means 100. For each even $x$ in the same way:

$$\pi(x)\ge\log2\cdot\frac x{\log x}-1.$$

What would break here if the powers had no limit? Then the 2 alone could carry everything, and one house would be enough for any load.

## Two fences

The form can be filled in now, and both lines have the same shape: a constant times $x/\log x$, and a small remainder.

| Stones $x$ | Certainly not less than | Houses | Certainly not more than |
|---:|---:|---:|---:|
| 100 | 15 | 25 | 70 |
| 1,000 | 100 | 168 | 432 |
| 1,000,000 | 50,171 | 78,498 | 201,686 |

![Figure 5. The number of houses up to stone x between its two fences.](figs/05-en.svg)

The column in the middle is Alice's count from the first tale, and the fences were found without it. Tullakarr sent the two fences of the last row to the merchant. He wrote back that this was the first form in thirty years from which he had learnt something.

The two fences say more than two numbers do. In the first tale Alice had seen in a table that there are about $x/\log x$ houses. A table ends, but the fences hold for each stone, so $x/\log x$ is the right measure on the whole road. In particular the share of the stones with a house goes to zero. The upper fence, divided by $x$, is $1/\sqrt x+2\log4/\log x$, and both parts become as small as one likes. At the same time the lower fence grows without end. So the houses never stop, and still they become a smaller and smaller part of the stones.

![Figure 6. The share of the stones that have a house, from a hundred stones to a million million, between the two fences. It sinks to zero, but slowly.](figs/06-en.svg)

And what do the fences not say? They do not say that the number of houses, divided by $x/\log x$, settles down. A sleepwalker between two fences stays on the road, and for all we know he may go from one side to the other until the end of the world. That he walks towards one definite line is a different theorem, and a much harder one. We will come back to him at the end of the chapter.

## The road so far

![Figure 7. One number gives both lines of the form.](figs/07-en.svg)

On the back of the merchant's letter there was some space, and Alice used it:

::: {.verse}
**Two Fences**

| The second half has houses large,
|     And over them a lid.
| Too many would have pushed it off,
|     And so they never did.
|
| Then halve the road, and halve again,
|     And put on lids like these.
| Add all the exponents: the sum
|     Fits in two $n$ with ease.
|
| Each house can lift two $n$ at most,
|     And when a load comes round
| As large as this, it takes a host
|     To lift it off the ground.
|
| Two fences now, to left and right,
|     Go with us on our way.
| A constant times $x$ over log
|     Is all they have to say.
:::

The merchant was content. But the oil was not the only thing Tullakarr had to carry. At night she walks from lamp to lamp with a lantern, and the lantern does not care how many houses there are up to a million. It wants to know how far it is to the next one. Is there always a lamp before the lantern goes out?

## The mathematical secret

> **Upper bound for the product:** for each integer $n\ge1$, $\ \displaystyle\prod_{p\le n}p<4^n$, so $\theta(n)<n\log4$.
>
> **Chebyshev's bounds:** for each integer $n\ge2$,
>
> $$\frac{\log2}2\cdot\frac n{\log n}\le\pi(n)<4\cdot\frac n{\log n}.$$
>
> It follows that $\pi(n)/n\to0$. It does not follow that $\pi(n)\big/\dfrac n{\log n}$ has a limit.

How to read the signs: $\pi(n)$ counts the primes up to $n$, and $\theta(n)$ is the sum of their logarithms, as in tale 10.1. The constants in the box are wider than those in the story, but they need no remainder. Above, $\sqrt n$ is less than $0.74\cdot\frac n{\log n}$ for each $n\ge2$, and $2\log4+0.74$ is less than 4. Below, half of the main term is enough to pay for the $-1$ as soon as $n$ is 8 or more, and the smaller cases one can check by hand. For an odd $n$ one takes the even number before it.

Now the little care for the product. We go up from small $n$ to larger ones. For $n=1$ and $n=2$ the claim says $1<4$ and $2<16$. An even $n>2$ is no prime, so the product is the same as for $n-1$. For an odd $n=2m+1$ take the number $\binom{2m+1}m$. It stands twice in its row, whose sum is $2\cdot4^m$, so it is at most $4^m$. All primes from $m+2$ to $2m+1$ are in it, for the same reason as before: they are above the line and not below. The primes up to $m+1$ have a product below $4^{m+1}$, because we have been there already. Together this is less than $4^m\cdot4^{m+1}=4^n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Upper bound by a box | A lid of size $4^n$ over large houses | Show that there are not too many |
| Halve again and again | Lids for 500, 250, 125 and so on | Go from half of the road to all of it |
| Lower bound by loads | Porters who carry at most $2n$ | Show that there must be many |
| Two fences | The form with two true lines | Know the order of size without a count |
| Share goes to 0 | Houses lost among empty stones | See that primes are rare in the long run |

## Think about it

1. Why does the upper bound need the primes between $n$ and $2n$ to be large, and what would go wrong with a lid over the small ones alone?
2. The lower fence grows without end. Which old theorem does that prove once more?
3. Suppose somebody finds a number with the same primes as $\binom{2n}n$ and of the same size, but whose porters may carry $(2n)^2$. What happens to the lower fence?

::: {.answers}
**Answers.** 1. From the size of the product one gets the number of factors only if each factor is at least some known size. Many small factors could fit under the same lid. This is why the primes up to $\sqrt n$ are counted separately, with the plain remark that there are not more than $\sqrt n$ of them. 2. That there are endlessly many primes. And it says more, since it also says how many there are at least up to each stone. 3. Each porter takes off twice as many digits, so only half as many are needed. The fence keeps its shape, and its constant becomes half as large.
:::

## History notes

**A better pair of fences.** Pafnuty Chebyshev wrote about prime numbers around 1850, and his long memoir came out in a French journal in 1852. He did not use $\binom{2n}n$ but a larger fraction of factorials, with $30n$ above the line. So his fences are much closer than ours. For the sum of the weights $\psi(x)$ his constants are $0.921$ and $1.106$. He also proved that if the number of houses divided by $x/\log x$ has a limit at all, then the limit is 1. That it has one he could not prove. It was done in 1896, two years after his death. The sleepwalker between the fences had to wait that long for his line.

*Source: P. Tchebichef, "Mémoire sur les nombres premiers", Journal de mathématiques pures et appliquées 17, 1852 (Numdam), and J. J. O'Connor and E. F. Robertson, "Pafnuty Lvovich Chebyshev", MacTutor.*
