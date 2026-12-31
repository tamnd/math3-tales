---
title: The Mean Gets Quiet
form: 2
quote: "I have never been lost. I have only been a hundred jetties from where I was expected."
by: "Arthur, to the harbour office"
---

A ferry that is steered by a coin needs no map, and Arthur had never missed one. When the fog was thin enough, he took the wheel at nine, while the ferryman slept, and crossed the bay ten times before morning. Nobody could go ashore at night, so it did not matter much where he arrived.

Both shores had jetties, all at the same distance from each other and numbered from the middle: 1, 2, 3 to the right and −1, −2, −3 to the left. Before each crossing he threw his coin. Heads meant one jetty further to the right on the other shore, and tails meant one jetty further to the left.

![Figure 1. The first twelve crossings. The number of the jetty is the number of heads minus the number of tails. The ferry is at 0, then at −1, 0, 1, 2, 1, 0, 1, 2, 1, 0, 1, 0.](figs/01-en.svg)

He had done this for a thousand nights, and each throw stood in the logbook of the ferry. In the morning after the night at anchor Alice and Oliver asked to see it. (The real book had fallen into the water twice. The numbers printed here come from a computer that played a fair coin and began with the start number 1713.)

## Two questions to one book

"Where is one after so many crossings?" asked Oliver. "How many of them were heads?" asked Alice. They thought that this was the same question.

| Crossings | Heads | Share of heads | Jetty |
|---:|---:|---:|---:|
| 10 | 5 | 0.5000 | 0 |
| 100 | 59 | 0.5900 | 18 |
| 1000 | 502 | 0.5020 | 4 |
| 10,000 | 5043 | 0.5043 | 86 |

The last two columns behave differently. The jetty comes and goes, and on one night the ferry had been as far as 163 jetties from the middle. The share began with large steps and then became quiet, close to one half.

![Figure 2. The same ten thousand throws, asked in two ways. Above, the jetty strays. Below, the share of heads settles down.](figs/02-en.svg)

## Is tails due?

Oliver had an explanation. After 100 crossings heads had fallen 59 times, which is 9 times too many. Later the share was nearly a half. So the coin must have paid its debt with tails, and somebody who waits for a few heads and then bets on tails should do well. He bet an evening of washing-up on it.

::: {.verse}
**Tails Is Due**

| Three heads had fallen in a row,
|     And Oliver said, "Wait!
| The coin owes tails, and it will know
|     That payment's running late."
|
| The coin has neither ear nor eye,
|     It keeps no book of debt.
| It turned three times against the sky
|     And managed to forget.
|
| He read through all the book to see
|     What followed such a run.
| The heads had won by only three,
|     And payment there was none.
:::

The logbook could judge. Three heads in a row, with another throw after them, stood in it 1245 times. The next throw was heads 624 times and tails 621 times.

![Figure 3. What came after three heads in a row. Heads and tails did not notice.](figs/03-en.svg)

This does not prove that a coin forgets. That is what we assume: the throws are **independent**, so what has fallen tells nothing about what will fall. The book only shows no trace against it.

But how did the share come back to a half, if nothing was paid back? Alice gave the coin a future without any debt. Suppose that after the first 100 crossings heads and tails came exactly equally often. The 9 heads too many are still there.

![Figure 4. The nine heads too many are never taken away. They become a smaller part of a larger number. In the last row they are too thin to see.](figs/04-en.svg)

After 1000 crossings the share is $\frac{59+450}{1000}=0.509$. After 10,000 it is $\frac{59+4950}{10\,000}=0.5009$. The surplus stays and is thinned, like a spoon of syrup in a jug that somebody keeps filling with water.

## How wide does it stray?

In truth the later throws add new surpluses, now of heads and now of tails. The question is which one grows faster, the surplus or the number of throws.

Write $1$ for heads and $0$ for tails. The mean of one throw is $\frac12$, and both results lie $\frac12$ away from it. So the variance of one throw, the mean square of the distance from the mean, is $\frac14$. For independent throws the variances add, as in Chapter 4, so the number of heads in $n$ throws has the variance $\frac n4$. Its square root, the standard deviation of Chapter 4, is $\frac{\sqrt n}2$. We call it the **usual stray**. For 100 throws it is $5$ heads. For the share we divide the number of heads by $n$, and the stray is divided by $n$ too. That leaves $\frac1{2\sqrt n}$.

| Throws | Usual stray of the number of heads | Usual stray of the share |
|---:|---:|---:|
| 100 | 5 | 0.05 |
| 10,000 | 50 | 0.005 |
| 1,000,000 | 500 | 0.0005 |

For a hundred times as many throws the number of heads strays ten times as far, and the share ten times less. The jetty is heads minus tails. One head more in place of a tail moves it by 2, so it strays twice as far as the number of heads: usually 10 jetties after 100 crossings and 100 after 10,000. That is why the ferry gets lost while the share becomes quiet. And to come ten times nearer with the share, one needs a hundred times the throws.

![Figure 5. The chances for the share of heads after 10, 100 and 1000 throws of a fair coin. The bars of each row have the sum 1. Each row is drawn to the same height, so compare only the widths.](figs/05-en.svg)

## The law

Now Alice could make a promise. Chebyshev's promise of tale 4.6 says: the chance that a number is at least $d$ away from its mean is at most its variance divided by $d^2$. The share has the variance $\frac1{4n}$, the square of its usual stray. So the chance that the share of heads is at least $d$ away from a half is at most

$$\frac1{4n\,d^2}$$

Choose $d=0.1$. For 100 throws the promise is $\frac14$, for 1000 it is $\frac1{40}$, for 10,000 it is $\frac1{400}$. For $d=0.01$ the same three numbers are 25, $\frac52$ and $\frac14$. A promise above 1 says nothing, but this one goes to $0$ too, only later. So it is for every $d$. This is what Alice had asked of the lamp in tale 10.1: at a late moment, almost certainly near. The share of heads converges in probability to $\frac12$.

![Figure 6. The share in the logbook, and the band of twice the usual stray around one half. Each mark on the lower axis has ten times as many crossings as the one before.](figs/06-en.svg)

The same steps work for more than coins. Take any numbers $X_1,X_2,\dots$ that are independent and follow the same distribution, with a mean $m$ and a variance $s^2$: dice, parcels, the minutes that one waits for the kettle. The average of $n$ of them has the mean $m$ and the variance $\frac{s^2}n$, and the chance that it is at least $d$ away from $m$ is at most $\frac{s^2}{n\,d^2}$. That is the **weak law of large numbers**: the average of $n$ independent cases converges in probability to the mean of one case.

## Two ways to break it

Oliver had to do the washing-up, and to save time he copied. He threw once, got heads, and wrote heads into all the rows of the next night. His share is $1$ after ten crossings, after a thousand and for ever. Each row alone is as fair as before, but the rows are not independent. A thousand copies tell no more than one throw.

The other way is harder to see, because everything is independent. A small lantern hangs on the anchored ferry, 100 metres from a straight shore. It is spun and stops in a chance direction towards the shore, all directions equally likely. We write down where its light meets the shore. Straight ahead is $0$, to the right is positive, and $1$ is 100 metres.

![Figure 7. Nine directions with equal angles between them. The light that goes nearly along the shore meets it far away.](figs/07-en.svg)

Half of the spots lie between $-1$ and $1$. But the others can lie very far off:

| Distance of the spot, on either side | Chance | It adds to the mean distance at least |
|---|---:|---:|
| from 10 to 20 | 0.0316 | 10 × 0.0316, about 0.32 |
| from 100 to 200 | 0.00318 | 100 × 0.00318, about 0.32 |
| from 1000 to 2000 | 0.000318 | 1000 × 0.000318, about 0.32 |

The table goes on without end, and each line adds about $0.32$ again. So the mean distance is infinite. Do left and right not cancel, so that the place of the spot has the mean $0$? Each side alone is endless, and endless minus endless is no number: the result depends on how one counts. Go equally far to both sides, and it is $0$. Go always twice as far to the right as to the left, and it comes to about $0.22$. So the place of the spot has no mean, and there is nothing to which its average could go. In fact the average of $n$ spots has the same distribution as one single spot. We take this on trust; the reason is in section 11.6 of the Math3 Handbook.

![Figure 8. Two averages over 10,000 cases, from a computer with a fixed start. The dice settle down. The lantern is thrown off its line by a single spot.](figs/08-en.svg)

Without a mean the law has no number to name. With a mean it always holds: Khinchin showed that the variance may even be infinite. This, too, we take on trust; the proof is among the exercises of Chapter 10 of the Math3 Handbook.

## The road so far

![Figure 9. From the throws to the law. Each condition stands above the step that needs it.](figs/09-en.svg)

::: {.verse}
**The Share and the Shore**

| Far down the shore the ferry strays,
| And may stray more in later days.
| But count the heads as part of all:
| The part grows still, its steps grow small.
| No tails come early, just to pay
| For heads that fell the other day.
| They stay. But as the number grows,
| They drown among the newer throws.
| Ten times as near will cost you more:
| A hundred throws for one before.
:::

Arthur was so pleased with his law that he sent it to the harbour office: at a late moment, almost certainly near. The paper came back the same evening. Somebody had added three questions in red ink. How late? How certain? How near?

## The mathematical secret

> Let $X_1,X_2,\dots$ be independent with the same distribution, with mean $\mu$ and variance $\sigma^2<\infty$, and let $\overline X_n=\dfrac{X_1+\dots+X_n}n$. Then
>
> $$\mathbb E[\overline X_n]=\mu,\qquad \operatorname{Var}(\overline X_n)=\frac{\sigma^2}n .$$
>
> **Weak law of large numbers.** For each $\varepsilon>0$:
>
> $$\mathbb P\bigl(|\overline X_n-\mu|\ge\varepsilon\bigr)\le\frac{\sigma^2}{n\varepsilon^2}\longrightarrow0 .$$
>
> For the share of heads of a coin, $\sigma^2\le\frac14$, so the bound is at most $\dfrac1{4n\varepsilon^2}$.
>
> **Khinchin:** the convergence in probability holds also without a finite variance, if the mean $\mu$ exists.

How to read the signs: $\overline X_n$, "X bar", is the mean of the first $n$ numbers. The Greek letters are $\mu$, mu, for the mean of one case (our $m$), $\sigma^2$, sigma squared, for its variance (our $s^2$), and $\varepsilon$, epsilon, for the distance that one fixes (our $d$). $\mathbb E$ is the mean of a chance number, and $\operatorname{Var}$ is its variance.

Why $\sigma^2\le\frac14$ for each coin? With the chance $p$ of heads the variance is $p(1-p)$, and this product is largest for $p=\frac12$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The share and the surplus | A quiet line below, a straying ferry above | Know which of the two settles down |
| A coin has no memory | 624 and 621 strokes | Do not bet on what is "due" |
| Thinning | Syrup in a jug that is filled with water | See how the share comes home without a debt |
| Usual stray (standard deviation) | One ten times smaller for a hundred times the work | Know the price of a better number |
| Weak law | A late moment, almost certainly near | Trust an average of many independent cases |
| No mean, no law | The lantern on the ferry | Ask first if there is a mean |

## Think about it

1. In 100 throws of a fair coin there were 60 heads. How many heads do you expect in the next 100?
2. One die has the mean $3.5$ and the variance $\frac{35}{12}$. What does the bound of the law promise for the mean of 600 dice and the distance $0.5$?
3. Alice asks the same passenger a thousand times how much he weighs, and she takes the mean. Is it now likely to be close to the mean weight of all passengers?

::: {.answers}
**Answers.** 1. The mean number is 50. The first 100 throws do not matter for it. 2. $\frac{35/12}{600\cdot0.25}\approx0.019$. The mean lies between $3$ and $4$ with a chance of at least $98$ percent. 3. No. The answers are copies and not independent cases, as in Oliver's night. She knows the weight of one passenger better, and nothing more about the others.
:::

## History notes

**The law came out late.** Jacob Bernoulli proved the first law of large numbers, for things that either happen or do not happen. He did not see it in print. His book *Ars Conjectandi*, the art of guessing, appeared in Basel in 1713, eight years after his death, with a preface by his nephew Nicolaus. Bernoulli did not stop at the limit: he also asked how many cases are enough. The short way with the variance is younger. Bienaymé published it in 1853, and Chebyshev's paper on mean values followed in 1867.

*Source: MacTutor History of Mathematics, "Jacob Bernoulli" and "Pafnuty Chebyshev"; E. Seneta, "A Tricentenary history of the Law of Large Numbers", Bernoulli 19 (2013), arXiv 1309.6488.*

**Is a real coin fair?** A group of researchers threw real coins 350,757 times and wrote down each result. If it was left to chance which side was on top at the start, heads came with the share 0.500, and the study gives the interval from 0.498 to 0.502. But a coin landed a little more often on the side on which it had started: the share was 0.508, with the interval from 0.506 to 0.509. So a coin has no memory of the last throw, and still a small preference in the hand.

*Source: F. Bartoš and others, "Fair coins tend to land on the same side they started", arXiv 2310.04153.*
