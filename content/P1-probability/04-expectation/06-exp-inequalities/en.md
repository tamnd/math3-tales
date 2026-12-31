---
title: A Promise from Two Numbers
form: 2
quote: "Kindly send us the table. If there is no table, kindly send us the person who threw it away."
by: "The big office, in a letter to Mr Edmund"
---

An insurance office can have bad luck too, and so it is insured itself, at a bigger office in the capital. From there came a letter, two weeks late, and Mr Edmund complained about the post before he had read it. The big office wrote that it would pay all damage from 100 pennies upwards. For this it wished to know one thing about each policy: *What is the chance that the damage of a month is 100 pennies or more?*

The first policy in the pile was that of the flowerpots, which fall from balconies in Garden Street. On it stood two numbers: mean 20, spread 10. The table had been in the cupboard. The clerk who had made the cupboard so tidy looked at the floor.

"Then we write that we do not know," said Oliver.

"Two numbers are not nothing," said Alice. "Can the chance be one half? Can it be nine tenths? If we know what is impossible, that is an answer too."

![Figure 1. All that is left of the table: two numbers and an empty cupboard.](figs/01-en.svg)

## A hundred slips and 2000 pennies

At first take only the mean, 20 pennies. We also know that damage is never below 0, for no flowerpot has ever repaired a head.

Think of the whole chance as 100 slips of paper, one slip for each hundredth. On each slip stands a damage. We do not know which ones, but the mean is 20, and this means that the hundred damages together make 2000 pennies. For example, there could be 20 on every slip, or 100 on 20 slips and 0 on the other 80.

How many of the slips can carry 100 pennies or more? If there were 21 of them, these alone would need 2100 pennies, and there are only 2000. The other slips cannot help, because none of them is below 0. So there are at most 20 such slips, and the chance is **at most $\frac{20}{100}=\frac15$**.

That is a promise about a table that nobody has seen. And we cannot promise less, as long as we know only the mean, for the 20 slips with 100 and the 80 slips with 0 do reach the $\frac15$.

What about a damage of $a$ pennies, and any mean? Slips are fine for hundredths, but a table may also have other weights, or it may be a board without gaps. The thought stays the same. In every case that brings at least $a$, write down only $a$. In every other case write down 0. By this no value gets larger, and so the mean does not get larger either. But the new table is easy: its mean is $a$ times the chance that we look for. Therefore

$$a\cdot\mathbb{P}(X\ge a)\le\mathbb{E}[X],\qquad\text{and so}\qquad\mathbb{P}(X\ge a)\le\frac{\mathbb{E}[X]}a$$

This is **Markov's inequality**. The number on the right is called an **upper bound**: the chance may be less, but not more. For $a=100$ it gives $\frac{20}{100}$ again.

![Figure 2. An example with the mean 20. Each slip of at least 100 is cut to 100, and each smaller one to 0. What is left cannot be more than before.](figs/02-en.svg)

Do not forget the condition! Suppose that a policy brings either a loss of 140 pennies or a gain of 100, each with the chance $\frac12$. The mean is $\frac12\cdot140-\frac12\cdot100=20$. Yet the chance of a loss of 100 or more is one half, and not at most one fifth. With gains on the rod, something on the left can pay for the weights on the right, and the promise is void.

## The second number joins

One fifth seemed a lot to Mr Edmund. "I shall look ridiculous," he said. But we have not used the spread yet, and there is a trick for that.

The spread is 10, so the variance is 100. That is again a mean, the mean of $(X-20)^2$. And a square is never below 0! So Markov's promise applies to the squared distance.

Take the question whether the damage lies at least 30 pennies away from 20, on one side or the other. This is the same as to say that the squared distance is at least $30^2=900$. Its mean is 100. Thus

$$\mathbb{P}(\lvert X-20\rvert\ge30)=\mathbb{P}\bigl((X-20)^2\ge900\bigr)\le\frac{100}{900}=\frac19$$

For any mean $\mu$ and any distance $d>0$ it goes in the same way: the variance, divided by the square of the distance.

$$\mathbb{P}(\lvert X-\mu\rvert\ge d)\le\frac{\operatorname{Var}(X)}{d^2}$$

This is **Chebyshev's inequality**. It is often said in spreads. Thirty pennies are 3 spreads, and $\frac19$ is $\frac1{3^2}$. If $d$ is $k$ spreads, then $d^2=k^2\sigma^2$, and the variance is $\sigma^2$. Divide, and $\sigma^2$ is gone: at most $\frac1{k^2}$ of the weight lies $k$ spreads or more away.

| Distance from the mean | At most this chance outside | At least this chance inside |
|---|---:|---:|
| 1 spread | 1 | 0 |
| 2 spreads | $\frac14$ | $\frac34$ |
| 3 spreads | $\frac19$ | $\frac89$ |
| 5 spreads | $\frac1{25}$ | $\frac{24}{25}$ |
| 10 spreads | $\frac1{100}$ | $\frac{99}{100}$ |

The first line says nothing, for every chance is at most 1. From two spreads onwards there is something to hold on to.

![Figure 3. The promise in steps of one spread. At least three quarters of the whole weight lie inside two spreads, and at least eight ninths inside three.](figs/03-en.svg)

And now the letter. From 20 to 100 there are 80 pennies, that is 8 spreads. So the chance is at most $\frac1{8^2}=\frac1{64}$. This number counts both sides, and therefore it holds all the more for one of them.

::: {.verse}
**To the Big Office**

| We looked for the table. It cannot be found.
| Two numbers are left us, and these are still sound.
| The first is the mean, and the second the spread,
| And here is a promise to use in its stead.
|
| Go out by three spreads, to the right and the left:
| No more than a ninth of the weight can be left.
| This promise is careful, and often too wide,
| But there is no table for which we have lied.
:::

## Is the promise too careful?

Oliver liked neither the $\frac14$ nor the word "at most". "Perhaps it is always much less," he said. So they looked for a table that reaches the promise exactly. It must have as much weight as possible exactly at the line, and the rest in the middle, where it costs nothing:

$$0\ \text{with}\ \tfrac18,\qquad20\ \text{with}\ \tfrac34,\qquad40\ \text{with}\ \tfrac18$$

The mean is 20. The variance is $\frac14\cdot20^2=100$, and so the spread is 10. The chance to be at least 2 spreads away is $\frac18+\frac18=\frac14$. Nobody can improve the $\frac14$ for all tables at once, because for this one it would be false.

![Figure 4. A table that reaches the promise for two spreads: one quarter of the weight lies exactly at the two lines.](figs/04-en.svg)

For a single table that we do know, the promise is mostly much too large. We still have the table of the ferry, which is up to an hour late and has the mean 20. The mean of its square is 600, so the variance is $600-400=200$, and the spread is about $14.1$. What is the chance of 50 minutes or more?

| What one knows of the ferry | The answer |
|---|---:|
| the mean only (Markov) | at most $\frac{20}{50}=0.4$ |
| the mean and the spread (Chebyshev) | at most $\frac{200}{30^2}\approx0.22$ |
| the whole board | $\frac1{36}\approx0.03$ |

So if you have a table, calculate with the table. The promise is for the days when it is gone.

![Figure 5. The same question about the ferry with three amounts of knowledge.](figs/05-en.svg)

## How much money in the drawer?

For Mr Edmund the promise is useful in the other direction as well. He wants to keep so much money in the drawer that the flowerpots of a month empty it with a chance of at most $\frac1{100}$.

With the mean alone he must write $\frac{20}a=\frac1{100}$ and lay 2000 pennies into the drawer. With the spread he goes 10 spreads to the right, because $\frac1{10^2}=\frac1{100}$, and comes to $20+10\cdot10=120$ pennies. The second number on the policy saves him 1880 pennies in the drawer.

And when would the mean alone be enough, 20 pennies in the drawer and not one more? Only if the spread is 0. Put the variance 0 into the rule, and it gives $\frac0{d^2}=0$ for each distance $d$. So the chance to be 1 penny away or more is 0, and also a tenth of a penny, and a hundredth, and so on. All these cases together still have the chance 0. The value is the mean with the chance 1, or, as one says, **almost surely**.

## The road so far

![Figure 6. The way from a lost table to a promise.](figs/06-en.svg)

"At most one in sixty-four," wrote Mr Edmund to the capital, and beneath it: *This holds for every table with these two numbers, so it holds for ours, wherever it may be.* The lost table was found after tea, under the teapot. In one half of all months the flowerpots cost 10 pennies, and in the other half 30. A damage of 100 pennies was not possible at all.

"So we were right," said Alice, "only very politely." At the next desk two clerks were quarrelling over a bill for square window panes. One had taken the mean first and then the square. The other had taken the squares first and then the mean. Does the order matter, and if so, who gets more?

## The mathematical secret

> The mean is the expected value $\mathbb{E}[X]$, also called $\mu$.
>
> **Markov's inequality:** if $X\ge0$ and $a>0$, then
>
> $$\mathbb{P}(X\ge a)\le\frac{\mathbb{E}[X]}a$$
>
> **Chebyshev's inequality:** if $X$ has the mean $\mu$ and a finite variance, then for each distance $d>0$
>
> $$\mathbb{P}(\lvert X-\mu\rvert\ge d)\le\frac{\operatorname{Var}(X)}{d^2}$$
>
> If the spread $\sigma$ is not 0, then $d=k\sigma$ gives $\mathbb{P}(\lvert X-\mu\rvert\ge k\sigma)\le\dfrac1{k^2}$ for each $k>0$.
>
> **Spread zero:** $\operatorname{Var}(X)=0$ holds exactly when $\mathbb{P}(X=\mu)=1$.

The first promise needs only the mean, but it needs values that are never negative. The second allows all values, but it needs a finite variance. Markov says nothing if $a$ is not larger than the mean, and Chebyshev says nothing up to $k=1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Markov | 2000 pennies on 100 slips | A promise from the mean alone |
| No values below 0 | A gain that pays for a loss | Check it before you promise |
| Chebyshev | Markov for the squared distance | A promise from mean and spread |
| Three weights | 0, 20 and 40 | See that $\frac14$ cannot be improved |
| At most, not about | The table under the teapot | Read a promise correctly |

## Think about it

1. A letter needs 10 days on average, and its time is never below 0. What can you promise about 30 days or more? What can you add if the spread is 10 days?
2. A mean is 100 and a spread is 20. What can be promised about the values strictly between 60 and 140?
3. Why can Markov's inequality not promise anything about a damage of 15 pennies or more if the mean is 20?

::: {.answers}
**Answers.** 1. Markov: at most $\frac{10}{30}=\frac13$. From 10 to 30 there are 2 spreads, so by Chebyshev the chance is at most $\frac14$. If the time has the exponential board, the true chance is about $0.05$. 2. The two ends are 2 spreads away from 100. At least $\frac34$ of the whole weight lies strictly between them. 3. The bound is $\frac{20}{15}$, which is more than 1. And in fact the damage could be 20 in every case, and then the chance is 1.
:::

## History notes

**Whose promise is it?** In 1853 the French civil servant Irénée-Jules Bienaymé had the second inequality in a paper about the method of least squares. Pafnuty Chebyshev in St Petersburg proved it too, and published it in 1867 in his work on mean values. The two men knew each other, and Bienaymé had translated work of Chebyshev into French. In 1867 Bienaymé's old paper was printed again as well. Andrei Markov, a pupil of Chebyshev, wrote of "Chebyshev's inequality" in a book of 1912, and that name stayed. The inequality that has Markov's own name was published by him in 1900.

*Source: MacTutor, University of St Andrews: Irénée-Jules Bienaymé; Earliest Known Uses of Some of the Words of Mathematics, entries "Chebyshev's inequality" and "Markov's inequality".*
