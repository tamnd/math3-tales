---
title: So Far Out, How Rare Is It?
form: 2
quote: "I asked if the cupboard had treated me fairly. The answer was 'probably'. I have framed it."
by: "The baker, to everybody who comes for bread"
---

A hundred letters lay on the table in ten piles, and the archivist tossed a coin for each of them. For heads he used the stamp "probably", for tails the stamp "probably not". He knew that this was no way to answer a letter. But it was fair, and it was fast. Many people wrote again at once, so the next day there would be a hundred new letters, and the day after next as well.

One thing troubled him. The pad for "probably" holds the ink for $74$ prints, and it is filled again only in the morning. On average it needs $50$. But what if the coin likes heads one evening, and the seventy-fifth letter must stay without an answer?

How often will that happen? Every month, every year, or never in his life?

![Figure 1. A hundred letters, one coin, two stamps. The pad on the left holds the ink for 74 prints.](figs/01-en.svg)

## Oliver orders fourteen pads

Let $X$ be the number of heads in one evening. The tosses are independent, and each gives heads with the chance $\frac12$. So $X$ is a binomial count (chapter 5), with the mean $50$ and the variance $100\cdot\frac12\cdot\frac12=25$. We look for the chance of $75$ or more.

First make a guess of your own. Three of four letters with "probably": how many years must one wait for such an evening?

Oliver did not guess. He remembered the promise of chapter 4, which needs only the mean and the variance. The chance to lie at least $d$ away from the mean is at most the variance divided by $d^2$. This is **Chebyshev's inequality**. Here $d$ is $25$:

$$\frac{25}{25^2}=\frac1{25}=0.04$$

That is at most one evening in $25$. In a year this could be $365\cdot0.04=14.6$ evenings. So Oliver wrote an order for $14$ extra pads.

The promise is true. But it says "at most", and it does not know what $X$ is. It holds for each number with this mean and this variance, so it must be careful enough for the worst of them. We know much more. We know the whole table of $X$, and it hangs on one hanger.

## Heavier tickets far out

Could we add up the chances of $75$, $76$ and so on up to $100$? That is correct, and the calculating machine of the archivist can do it. By hand it means $26$ terms, and the first one has a numerator with $24$ digits. We are looking for something that fits on one line.

For a small case we take the umbrellas of tale 9.1 once more, with the tickets $0.2$, $0.4$, $0.1$ and $0.3$ on the pegs $0$ to $3$. How likely are three or more? We see it: $0.3$. But suppose that we know only the function and may put in one value of $s$. We take $s=2$. Each ticket is then multiplied by its factor:

| Number $k$ | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Chance | 0.2 | 0.4 | 0.1 | 0.3 |
| Factor $2^k$ | 1 | 2 | 4 | 8 |
| Product | 0.2 | 0.8 | 0.4 | 2.4 |

The sum is $G(2)=3.8$. All products are positive, so the last one is at most the whole: $8$ times the chance we look for is at most $3.8$. Divide by $8$, and the chance is at most $0.475$. This is true, and it is a little rough.

The same works for each count and each border. If $s$ is larger than $1$, the factors grow from peg to peg. On all pegs from $a$ on, the factor is at least $s^a$. So the far tickets alone bring at least $s^a$ times their chance, and that is at most the whole sum $G(s)$. **The chance of $a$ or more is at most**

$$\frac{G(s)}{s^a}\qquad\text{for each }s>1$$

We may choose the $s$ ourselves. This way of bounding a far piece has the name **Chernoff bound**.

![Figure 2. The umbrellas before and after the factor for s = 2. The far tickets become heavy, but never heavier than the whole.](figs/02-en.svg)

## Which s is the best one?

One toss has the hanger $\frac12+\frac12s$. A hundred independent tosses have the product $\left(\frac{1+s}2\right)^{100}$ (tale 9.2). Take $s=2$:

$$\frac{1.5^{100}}{2^{75}}\approx\frac{4.07\cdot10^{17}}{3.78\cdot10^{22}}\approx0.0000108$$

This is one evening in about $93{,}000$. With one evening each day it takes more than $250$ years. Oliver took his order back.

Then he wanted to do still better. If $s=2$ is so good, a larger $s$ must push the far tickets out even more. He put in $s=10$ and got $0.11$. That was worse than the promise of chapter 4. Alice tried the values between:

| $s$ | 1.5 | 2 | 3 | 4 | 10 |
|---|---:|---:|---:|---:|---:|
| At most one evening in | 3,280 | 93,000 | 480,000 | 229,000 | 9 |

All five statements are true. The best of them is the one with the rarest evenings, and it stands at $s=3$.

![Figure 3. The bound for each s. Each mark on the left is ten times lower than the one above it.](figs/03-en.svg)

Why is it $3$? A small $s$ hardly makes the far tickets heavier. A large $s$ does too much. With $s=10$ most of the weight lies around peg $91$, far beyond our border, and $G(s)$ is large because of it. The best $s$ puts the weight where our border is. Look at one toss: after the factor, tails weighs $\frac12$ and heads weighs $\frac12s$. For $s=3$ these are $1$ part and $3$ parts. That is how a coin would look that shows heads in three of four tosses, and a hundred tosses of it have the mean $75$. In tale 9.4 the factor moved the hill. Here it moves the middle from $50$ to exactly $75$.

![Figure 4. Blue: a hundred tosses of the fair coin. Orange: the same table after the factor for s = 3, divided by its sum. Its middle is at 75.](figs/04-en.svg)

The derivative says the same. (If you do not know the sign $\ln$, skip this paragraph.) The logarithm $\ln$ undoes the exponential function, it turns products into sums, and the slope of $\ln s$ is $\frac1s$. A quotient is smallest where its logarithm is smallest. Here that is $100\ln(1+s)-75\ln s$ plus a constant. Its slope is $0$ where $\frac{100}{1+s}=\frac{75}s$. This gives $100s=75+75s$, so $s=3$. The bound is then $\frac{2^{100}}{3^{75}}\approx0.0000021$.

::: {.verse}
**A Hundred Stamps**

| The coin came down. He read its face
| And pressed a stamp in its right place.
| For heads a hopeful word in red,
| For tails the other stamp instead.
| At midnight he had done them all.
| The ink was low, the pile was tall.
| A hundred people, still in doubt,
| Will read tomorrow what came out.
:::

## How fast it falls

The archivist then let his machine add the far terms after all. Here are the three answers for three borders, and the last column comes from the machine:

| Border | Promise of chapter 4 | Best bound | Exact |
|---:|---:|---:|---:|
| 60 | 1 evening in 4 | 1 evening in 7.5 | 1 evening in 35 |
| 75 | 1 evening in 25 | 1 in 480,000 | 1 in 3,500,000 |
| 90 | 1 evening in 64 | 1 in $9.7\cdot10^{15}$ | 1 in $6.5\cdot10^{16}$ |

The promise counts both sides, too few heads and too many. Here the sides are equally likely, so one may halve it, and the column of the promise becomes $8$, $50$ and $128$. Near the middle the new bound is then no better than the old promise. Far out it is much better. For $75$ the new bound is about $7$ times too large. The promise in the table is about $142{,}000$ times too large, and half of it is still about $71{,}000$ times too large.

![Figure 5. The chance of a or more heads, and the two bounds. Each mark on the left is a hundred times lower than the one above it.](figs/05-en.svg)

The reason becomes clear if we take more letters, and ask again for three quarters or more with "probably". The promise for $n$ letters is the variance $\frac n4$ divided by $\left(\frac n4\right)^2$, so $\frac4n$. Ten times as many letters make it ten times smaller. In the new bound, $n$ letters give $\left(\frac{1+s}2\right)^n$, divided by $s$ to the power $\frac34n$. So each letter brings one factor of its own, $\frac{1+s}2$ divided by $s^{3/4}$. For $s=3$ this is about $0.877$. Each further letter multiplies the bound by $0.877$ once more. For $100$ letters we get $0.0000021$, and for $1{,}000$ letters we get the tenth power of it: at most one evening in a number with $57$ digits.

## The evening with one coin

The product came from independence. One evening the archivist was so tired that he tossed one coin for all hundred letters together. Each letter alone still got "probably" with the chance $\frac12$. But now $X$ was $100$ or $0$, and the pad was empty with the chance $\frac12$. The way through $\frac{G(s)}{s^a}$ is still allowed, but $G$ is another function, $\frac12+\frac12s^{100}$. For $a=75$ no $s$ makes the bound smaller than $\frac12$, since it may not be smaller than the truth.

And the function must be finite. For values without steps one writes $s=e^t$ and bounds with $e^{-ta}M(t)$, by the same thought. The town council of tale 9.4 has no finite $M(t)$ for $t>0$, so this way gives no bound. That fits: the chance that its answer needs more than $1{,}000$ days is one in a thousand, and this is far from impossible.

## The road so far

![Figure 6. From a promise to a bound that knows the whole table.](figs/06-en.svg)

That evening the coin gave $52$ heads. The archivist hung the hanger of the hundred stamps on the curtain rail, beside the umbrellas and the bell. From one function he could now read a chance, a mean and a spread, multiply it for a sum, and bound what lies far out. In chapter 10 the same bound will tell how many crossings of a ferry are enough. In chapter 11 the functions of this chapter will show why the hill appears wherever many small parts add up. And for the council, volume P3 has a relative of $M(t)$ that is finite for each law.

Alice had cleared the table, but she had kept the eight cards with the factors of the two dice. If one lays them in front of somebody who does not know the answer, will he find the second pair by himself?

## The mathematical secret

> **Bound for a count:** let $X$ have values in $0,1,2,\dots$ and the generating function $G$. For each $s>1$ and each $a$,
>
> $$\mathbb P(X\ge a)\le\frac{G(s)}{s^a}.$$
>
> **Bound in general (Chernoff):** for each random variable $X$ and each $t>0$,
>
> $$\mathbb P(X\ge a)\le e^{-ta}\,M_X(t).$$
>
> Each $t>0$ gives a true bound, and one chooses the $t$ that makes it smallest. If $M_X(t)$ is infinite, the line says nothing.
>
> **Many tosses:** let $X$ be the number of heads in $n$ independent tosses of a fair coin, and let $a$ be more than $\frac n2$ and less than $n$. The best choice is $s=\dfrac a{n-a}$.

How to read the signs: with $s=e^t$ the first bound is the second one for a count. The reason is the same in both: from $a$ on, the factor $e^{tX}$ is at least $e^{ta}$, and before $a$ it is still positive. The relative that is finite for each law is $\mathbb E[e^{itX}]$ with the imaginary number $i$, the characteristic function (P3, chapter 6).

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Make the far tickets heavier | The umbrellas with $s=2$ | Bound a far piece without adding it up |
| Choose $s$ yourself | The bowl with its lowest point at $3$ | Get the best bound |
| Move the middle | The hill from $50$ to $75$ | Know why this $s$ is best |
| One factor per letter | $0.877$ once more each time | See how fast far values become rare |
| The promise of chapter 4 | Oliver's fourteen pads | Use it if one knows only mean and variance |
| Two conditions | One coin for all, and the council | Know when the bound does not help |

## Think about it

1. A count has the hanger $e^{s-1}$, so it is a Poisson count with the mean $1$. Use $s=4$ to bound the chance of four or more.
2. The archivist can buy a cheaper pad with ink for $68$ prints. He accepts one bad evening in a thousand. Is the pad good enough? (A bad evening has $69$ or more heads. The best $s$ is $\frac{69}{31}$, and there the bound is about $0.0006$.)
3. The wait for the bell has $M(t)=\frac1{1-3t}$ for $t<\frac13$. Bound the chance of a wait of $15$ hours or more with $t=\frac4{15}$. The exact chance is $e^{-5}\approx0.007$. Does this agree?

::: {.answers}
**Answers.** 1. $G(4)=e^3\approx20.1$, and $4^4=256$. The chance is at most $\frac{20.1}{256}\approx0.078$. The exact value is about $0.019$. 2. Yes. The chance is at most $0.0006$, less than one in a thousand, and the exact value is smaller still. 3. $M\left(\frac4{15}\right)=\frac1{1-\frac45}=5$, and $e^{-15\cdot\frac4{15}}=e^{-4}\approx0.0183$. The bound is $5\cdot0.0183\approx0.092$. The exact chance is below it, as it must be.
:::

## History notes

**A bound with the wrong name.** The bound is named after Herman Chernoff, who used it in an article of 1952. He himself gave the credit to a colleague, Herman Rubin. In a conversation that was printed in 1996 he told how Rubin had shown him a short proof, after he had worked hard on a longer one. The bound, he said, "is certainly Rubin's". The first report had mentioned Rubin's help. In the article he left it out, because the step was "so trivial" to him, and he never thought that it would make him famous among engineers.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", page C, "Chernoff bound", MacTutor History of Mathematics, University of St Andrews.*
