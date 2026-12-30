---
title: The Large Number in the Middle
form: 2
quote: "There were two of us upstairs and two of us downstairs, and now I have the whole evening free."
by: "A seven"
---

Tullakarr once had twenty lamps on her cart and oil for ten, and as she likes to do a thing properly, she decided to try all the ways. Each evening she would light another ten of the twenty. She told this to Alice as an old plan which had come to nothing. There are $184{,}756$ ways, the binomial coefficient $\binom{20}{10}$, so it would have taken her 506 years, and after the first week her knees had objected.

It was this number that had surprised Alice at the end of the last tale. Its primes are

$$184{,}756=2^2\cdot11\cdot13\cdot17\cdot19,$$

and between stone 10 and stone 20 there are exactly the houses 11, 13, 17 and 19. All of them are in the number, and each of them once. The houses 3, 5 and 7, who are so much nearer, are missing. If this was not an accident, the number is a list of houses that nobody has had to write.

## How large is it?

Before one lets a number do a job, one should know its size. Alice wrote down the whole row to which it belongs: the ways to light 0 lamps of 20, 1 lamp, 2 lamps and so on up to 20.

![Figure 1. The 21 numbers of row 20. They grow up to the middle and become small again in the same way.](figs/01-en.svg)

The number for ten lamps is the largest. Why? Take $k$ lamps that burn and light one more. There are $20-k$ dark lamps for this. But each set of $k+1$ lamps comes up $k+1$ times in this way, because any of its lamps can be the last one lit. So, from one number of the row to the next, one multiplies by $20-k$ and divides by $k+1$. As long as fewer than half of the lamps burn, more is multiplied than divided. After the middle it is the other way round.

And the sum of the whole row is known without a sum. Each of the twenty lamps is on or off, which makes $2^{20}=4^{10}=1{,}048{,}576$ pictures of the cart. So the number in the middle is smaller than $4^{10}$. But it cannot be much smaller. The first and the last number of the row are both 1. Put these two together as one part. Then the 21 numbers have become 20 parts. The largest part is at least the average, so it is at least $4^{10}/20$, about $52{,}429$.

There was nothing special about 20. For $2n$ lamps the same sentence gives

$$\frac{4^n}{2n}\le\binom{2n}n<4^n.$$

| Lamps $2n$ | At least | The number in the middle | Less than |
|---:|---:|---:|---:|
| 6 | 10.7 | 20 | 64 |
| 20 | 52,429 | 184,756 | 1,048,576 |
| 60 | $1.9\cdot10^{16}$ | $1.18\cdot10^{17}$ | $1.2\cdot10^{18}$ |

The factor $2n$ between the two sides looks like a lot, but beside $4^n$ it is small change. Four to the power of 30 has nineteen digits, and 60 has two.

## Upstairs and downstairs

Now to the inhabitants. The number is a fraction,

$$\binom{20}{10}=\frac{1\cdot2\cdot3\cdots20}{(1\cdot2\cdots10)\cdot(1\cdot2\cdots10)},$$

and Alice drew it as a house. Upstairs live the numbers 1 to 20. Downstairs there are two flats, and in each of them live the numbers 1 to 10. When somebody from upstairs meets the same prime from downstairs on the stairs, they bow to each other and both are gone. This is called cancelling. Whoever meets nobody stays, and the product of those who stay is our number.

![Figure 2. The fraction as a house. The orange primes are only upstairs and stay. The seven is there twice, but it also lives in both flats. The 15 with the dashed ring comes down as a 3 and a 5.](figs/02-en.svg)

Take 13. Upstairs it is there once, in the number 13 itself. The next multiple of it would be 26, and this is too large for the house. Downstairs there is no 13 at all, because each flat goes only up to 10. So 13 meets nobody, and stays. The same is true for 11, 17 and 19, and for each prime $p$ between $n$ and $2n$: it is upstairs, its double is not, and downstairs there is no multiple of it. Such a prime is in $\binom{2n}n$ exactly once. The list of houses was no accident.

Oliver now expected 15 to be in the number too, since it lives between 10 and 20 like the others. But $184{,}756$ cannot be divided by 15. He looked for it on the stairs and found out what had happened. It had come down as a 3 and a 5, separately, and each of them had met somebody. That can happen only to a composite number. A prime cannot be taken apart, so it can only be cancelled by itself.

## The seven who met themselves

There was one house that Alice had looked forward to, and that was 7. It is a prime, it is near, and it is upstairs twice, in 7 and in 14. She waited for it, and nobody came.

::: {.verse}
**Four Sevens**

| Two Sevens on the upper floor
|     Had dressed themselves to dine.
| Two other Sevens, down below,
|     Were looking just as fine.
|
| They met half-way and made a bow,
|     And vanished, four in all.
| The soup went cold. Eleven ate
|     With Thirteen in the hall.
|
| "How rude," Eleven said, "to go!"
|     "How lucky," Thirteen said,
| "That neither flat down there has got
|     A Thirteen in its bed."
:::

Two upstairs, and one in each flat: $2-1-1=0$. This will happen to each prime for which $p$ and $2p$ fit into $2n$, but $3p$ does not. If $3p$ is larger than $2n$, then $p$ is larger than $\frac23n$. So these are the primes between $\frac23n$ and $n$. If you think of the road up to stone $2n$, then this is the piece from one third of the road to one half of it. For $n\ge3$ no prime from this piece is in $\binom{2n}n$. (For $n=2$ there is a small quarrel, because then the 4 upstairs brings two twos, and $\binom42=6$ keeps one of them.)

So there are houses that are certainly in the number, and there are houses that are certainly not in it. This second part looks like a curiosity. In the tale after the next one, a whole proof will stand on it.

## Each row leaves nothing or one

What about the small primes? They come with their powers. In the tale of the gate we counted the twos in a factorial by rows: the multiples of 2, then the multiples of 4, of 8 and so on. Here we do this upstairs and downstairs.

| Prime | Upstairs, up to 20 | Downstairs, twice up to 10 | What stays |
|---:|---|---|---:|
| 2 | 10 + 5 + 2 + 1 | 10 + 4 + 2 + 0 | 2 |
| 3 | 6 + 2 | 6 + 2 | 0 |
| 5 | 4 | 4 | 0 |
| 7 | 2 | 2 | 0 |
| 11 | 1 | 0 | 1 |

Read the row of the 2, term by term. $10-10=0$, then $5-4=1$, then $2-2=0$, then $1-0=1$. Each time the difference is 0 or 1, and never more. This has a simple reason. Let $m$ be 2, 4, 8 or any other number, and count its multiples up to $n$. Suppose that there are $q$ of them, and that a piece is left over at the end which is shorter than $m$. Now lay this road twice, one after the other, to get the road up to $2n$. There are $2q$ whole pieces, and two ends. Two ends that are each shorter than $m$ may together give one more piece of length $m$, but they cannot give two.

![Figure 3. The road up to n twice, with pieces of length m. The two ends together can give one more piece, and never two.](figs/03-en.svg)

So each row gives at most one factor $p$. And how many rows are there? Only the powers $p,p^2,p^3$ and so on that are not larger than $2n$ have a multiple in the house. If the last of them is $p^r$, there are $r$ rows, and $p$ is in the number at most $r$ times. That means:

$$\text{if }p^k\text{ divides }\binom{2n}n,\text{ then }p^k\le2n.$$

The number $\binom{60}{30}$ has eighteen digits, and $2^{50}$ has sixteen, so by its size alone the number would have room for a power like that. It has only $2^4=16$, and we knew before we looked that it cannot have more than $2^5=32$. No prime can bring a large power into this number.

One more thing follows. If $p$ is larger than $\sqrt{2n}$, then already $p^2$ is too large, and there is only one row. Such a prime is there once or not at all.

## A map of the inhabitants

Now all houses up to stone $2n$ have their place on one map. Alice drew it for $n=30$.

![Figure 4. All primes up to 60, and what the number for 30 of 60 lamps does with them. The number in a full lamp says how often the prime is in it. An empty lamp says that it is not. The two shaded parts are the last third before 30 and the second half of the road.](figs/04-en.svg)

The number is $\binom{60}{30}=118{,}264{,}581{,}564{,}861{,}424$. Nobody has to try any divisor to find its primes. In the second half of the road, from 31 to 59, each house is there once. Between 20 and 30 there are the houses 23 and 29, and neither is in it. In the first third, each prime above $\sqrt{60}\approx7.7$ is there once or not at all, and one sees in its only row which it is. For the 2, 3, 5 and 7 the power is at most 60.

![Figure 5. The four parts of the road up to 2n. The dashed line is at the square root of 2n.](figs/05-en.svg)

What Alice liked most was that the two halves of the work were separate. She had found the size without a single prime, and the primes without working the number out. So the two results can be compared, and something new may come of it.

## The road so far

![Figure 6. One number, seen from two sides.](figs/06-en.svg)

Tullakarr lit ten of her twenty lamps, the same ten as always, and Oliver read aloud what he had written on the side of the cart:

::: {.verse}
**Who Is at Home**

| The middle number, large and stout,
| Has many primes, and leaves some out.
| Look at the road: the second half
| Is all at home. You hear them laugh.
|
| From one third to the half, they go
| In pairs with those who live below.
| The small ones bring their powers, and then
| No power goes beyond two n.
|
| Its size? Take fours, n in a row,
| And multiply. It stays below.
| Divide by two n, and compare:
| Our number is at least that share.
:::

The professor looked at the cart for a while. The number in the middle must be larger than all the houses in its second half multiplied together, he said, because they are all in it. And it is less than $4^n$. How many houses can one squeeze under such a lid?

## The mathematical secret

> For $n\ge1$ let $\displaystyle N=\binom{2n}n=\frac{(2n)!}{n!\,n!}$. Then $\dfrac{4^n}{2n}\le N<4^n$.
>
> For a prime $p$: $\ v_p(N)=\displaystyle\sum_{p^k\le2n}\Bigl(\Bigl\lfloor\frac{2n}{p^k}\Bigr\rfloor-2\Bigl\lfloor\frac n{p^k}\Bigr\rfloor\Bigr)$, and each bracket is 0 or 1.
>
> **1.** If $p^k$ divides $N$, then $p^k\le2n$.
>
> **2.** If $p>\sqrt{2n}$, then $p$ is in $N$ at most once.
>
> **3.** If $n<p\le2n$, then $p$ is in $N$ exactly once.
>
> **4.** If $n\ge3$ and $\frac23n<p\le n$, then $p$ does not divide $N$.

How to read the signs: $v_p(N)$ says how often the prime $p$ is in $N$, and $\lfloor x\rfloor$ rounds down. The sum is the formula of Legendre from tale 10.2, once for the upper floor and twice for the flats below.

In the fourth line, why is there only one row? If $p>\frac23n$ and $n\ge3$, then $p$ is larger than 2, so $p\ge3$. Hence $p^2\ge3p>2n$, and the row of $p^2$ is empty. This is the place where $n\ge3$ is needed. For $n=2$ and $p=2$ the square 4 still fits into $2n=4$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\binom{2n}n$ is the largest of its row | A cart with half of its lamps burning | Know its size without working it out |
| Primes between $n$ and $2n$ | Thirteen has no double downstairs | Each one is in it, once |
| Primes between $\frac23n$ and $n$ | Four sevens on the stairs | None of them is in it |
| 0 or 1 in each row | Two ends that make at most one piece | No prime power is larger than $2n$ |
| Prime, not composite | 15 comes down as 3 and 5 | Only primes are safe on the stairs |

## Think about it

1. Which primes are certainly not in $\binom{100}{50}$, by the fourth line of the box?
2. How large can the power of 3 in $\binom{100}{50}$ be at most?
3. Why does the map of Figure 4 say nothing certain about the prime 13 before one looks at its row?

::: {.answers}
**Answers.** 1. The primes between $33.3$ and 50, that is 37, 41, 43 and 47. 2. The powers up to 100 are 3, 9, 27 and 81, so it is at most $3^4=81$. The number does have this power. 3. It is above $\sqrt{60}$, so it can be there once at most, but it is below $\frac23\cdot30=20$, so neither the third nor the fourth line applies. Its row gives $4-2\cdot2=0$, so it is missing. For 11 the row gives $5-4=1$.
:::

## History notes

**A table with six rows.** The rows of these numbers are much older than any lamp on this road. The Chinese mathematician Jia Xian, who lived in the eleventh century, had a table up to the row 1, 6, 15, 20, 15, 6, 1, and he said how to make it: add the two numbers above. We know this because Yang Hui wrote about it in a book of 1261, and said from whom he had learnt it. The largest number of that last row is 20, the first middle number of our table.

*Source: J. J. O'Connor and E. F. Robertson, "Jia Xian" and "Yang Hui", MacTutor.*

**Who has no pair?** Paul Erdős asked whether the middle number $\binom{2n}n$ can be a product of primes that are all different. For $n=1$, $2$ and $4$ it is, with $2$, $6$ and $70$. He guessed that it never happens again for $n\ge5$. András Sárközy proved this in 1985 for all $n$ that are large enough, and Andrew Granville and Olivier Ramaré proved it in 1996 for all that were left. So each later middle number has a prime that comes at least twice, although our box shows that only primes up to $\sqrt{2n}$ can do this.

*Source: T. F. Bloom, "Problem 175", erdosproblems.com, and E. W. Weisstein, "Erdős Squarefree Conjecture", MathWorld.*
