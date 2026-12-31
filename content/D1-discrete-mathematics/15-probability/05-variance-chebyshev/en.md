---
title: How Far from the Middle
form: 2
quote: "The pond is one foot deep on average. Kindly send a boat."
by: "A hen who trusted a letter"
---

Two islands wrote to the weather house on the same day, and each of them enclosed its average. Pell has two millimetres of rain a day, on average. Dray has, on average, two millimetres of rain a day. Both asked what one ought to wear.

The keeper took two cards and wrote "a light coat" on each. It saves ink to have equal islands. She was looking for the stamps when the door opened and the postman of Dray came in, in bathing trunks, with his cap on and his bag in a waterproof sheet.

"Nobody on Dray needs a coat," he said, and read the card with interest while he dripped on it. "Nine days in ten there's not a drop. On the tenth day it all comes down at once, twenty millimetres. Every street on Dray runs downhill to the post office. So on that day people stay in bed, and I swim."

Is that an average of two? Ten days bring $9\cdot0+1\cdot20=20$ millimetres, and that is $2$ a day. The letter had told no lie. On Pell, as a second letter soon explained, it rains every day: $1$ millimetre or $3$, and each as often as the other. That is $2$ a day as well, and there a light coat is exactly right.

![Figure 1. Pell and Dray on two beams. Both are level at 2, and their weights could hardly stand more differently.](figs/01-en.svg)

::: {.verse}
**The Postman of Dray**

| Nine days on Dray the streets are dry,
|     The dust lies on the quay.
| The tenth day empties half the sky
|     And floats the streets to sea.
|
| The average is neat and small:
|     Two millimetres deep.
| The postman does not mind at all,
|     He swims it half asleep.
|
| "Two millimetres," says the note,
|     "A puddle for a wren."
| He folds it in his rubber coat
|     And swims, one day in ten.
:::

What number should have been in the letters too?

## The minus eats the plus

The letters should have said how far the days lie from their mean. Alice wrote down the **deviation** of each day: its value minus the mean. On Pell it is $-1$ or $+1$, on Dray $-2$ or $+18$. Then she took the mean of the deviations, and on both islands it was zero.

$$-2\cdot0.9+18\cdot0.1=0$$

It always is. The mean is the place where the beam is level, so what pulls on the left is as strong as what pulls on the right. Minus and plus eat each other up.

"Then I'd just strike out the minus," said the postman. One can do that. The mean of the distances is $1$ on Pell and $2\cdot0.9+18\cdot0.1=3.6$ on Dray, and nothing is wrong with these numbers. But there is a second way to lose the minus: a square has none, $(-2)\cdot(-2)=4$. Take the squares of the deviations, and *then* their mean. That is the **variance**. It looks like the longer way, and it will pay as soon as we add days.

$$4\cdot0.9+324\cdot0.1=36$$

For Dray it is $36$, for Pell $1$. But $36$ what? Millimetres times millimetres, and nobody can wear those. The root brings the millimetres back: $\sqrt{36}=6$. It is called the **standard deviation**.

| Island | Mean | Deviations | Their squares | Variance | Standard deviation |
|---|---:|---:|---:|---:|---:|
| Pell | 2 | −1, +1 | 1, 1 | 1 | 1 mm |
| Dray | 2 | −2, +18 | 4, 324 | 36 | 6 mm |

![Figure 2. The squares of the deviations, drawn to scale. For Dray there are nine small ones and one huge one, and the mean square has the side 6.](figs/02-en.svg)

So the difference between a coat and bathing trunks is $1$ and $6$. These numbers are exact, if the islands are as the letters say.

## How often can it be so bad?

Most letters are shorter. Suppose that an island writes only "two millimetres on average", and not another word. How often can it have a day of $20$ millimetres or more?

One is inclined to say that nobody can know. But suppose that it is one day in five. These days alone would bring at least $20\cdot\frac15=4$ millimetres to the mean, and the mean is only $2$. The other days can't make it smaller again, because there is no negative rain. So one in five is too often. The weight of such days times $20$ must fit into the $2$:

$$\text{weight}\cdot20\le2,\qquad\text{weight}\le\frac1{10}$$

At most one day in ten, whatever the island is like. Dray does exactly that, so nobody can improve the bound without knowing more. For things that can go below zero, such as the temperature, the argument breaks, because there cold days could pay for the hot ones.

![Figure 3. Each island with the mean 2 has an area of 2 to spend. A block of height 20 can be one tenth wide at most.](figs/03-en.svg)

If you know the standard deviation too, you can use the same idea once more, with the squares of the deviations. They are never negative either. On Dray their mean is $36$. How often can a day be $18$ millimetres or more away from the mean? That is three standard deviations. Its square is $324$ or more, so

$$\text{weight}\cdot324\le36,\qquad\text{weight}\le\frac{36}{324}=\frac19$$

The true weight is $\frac1{10}$. Now take $k$ standard deviations instead of three, that is $6k$ millimetres. The square is at least $k^2\cdot36$, and

$$\text{weight}\le\frac{36}{k^2\cdot36}=\frac1{k^2}$$

The $36$ has cancelled. Any other variance would cancel too, so it does not matter which island it is:

| At least so far from the mean | At most this weight | Pell | Dray |
|---|---:|---:|---:|
| 2 standard deviations | 1/4 | 0 | 1/10 |
| 3 standard deviations | 1/9 | 0 | 1/10 |
| 10 standard deviations | 1/100 | 0 | 0 |

This bound holds for every distribution. If you know more about an island, the true weight can turn out far smaller.

![Figure 4. The bound for all distributions, and the true weights on Pell and on Dray. No point lies above the curve. At 3 Dray is only just below it: 0.100 and 0.111.](figs/04-en.svg)

## When days are added

There was still a question open from the first evening. The keeper has $100$ rainy mornings in her $1000$, and she tells the mayor "one in ten". How far can such a share wander off from the true chance, by mere accident? A share is a sum divided by a number of days, so first we need the variance of a sum. Take two independent days on Pell.

| First day | Second day | Sum | Deviation from 4 | Its square |
|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | −2 | 4 |
| 1 | 3 | 4 | 0 | 0 |
| 3 | 1 | 4 | 0 | 0 |
| 3 | 3 | 6 | +2 | 4 |

Four rows of equal weight, and the mean of the squares is $\frac84=2$. That is $1+1$. **For independent random variables, the variances add.** In two of the four rows a day of $3$ meets a day of $1$, and their deviations cancel. If the second day only copied the first one, the sum would be $2$ or $6$, never $4$, and the variance would be $4$. So independence is necessary here.

And this is why the squares are worth their trouble. The mean distance is $1$ for one day and $\frac{2+0+0+2}4=1$ for the sum of two, so the distances don't add. The standard deviations don't add either: $\sqrt2$ is about $1.41$, not $2$. Only the variances do.

So the sum of a hundred independent days on Dray has the variance $100\cdot36=3600$ and the standard deviation $\sqrt{3600}=60$. The average is this sum divided by $100$, and each deviation is divided by $100$ with it. So its standard deviation is $\frac{60}{100}=0.6$. For one day it was $6$. A hundred days have made it ten times smaller, because the root of $100$ is $10$.

![Figure 5. The standard deviation of the average of 1, 4, 16 and 64 independent days on Dray. Four times the days make it half as large.](figs/05-en.svg)

Whoever wants to be twice as exact needs four times as many days. The postman, who had sworn to count one more summer, sat down.

## How good is one in ten?

Now the keeper's share. Give each morning a $1$ for rain and a $0$ for no rain. Suppose that the true chance is $0.1$. Then the variance of one morning is

$$0.9^2\cdot0.1+(-0.1)^2\cdot0.9=0.09$$

and its standard deviation is $0.3$. For the share in $1000$ independent mornings, divide by $\sqrt{1000}$. That makes about $0.0095$. Three times that is a little less than $0.03$. By the bound, a share that is three standard deviations or more away has at most the weight $\frac19$. So the share lies between $0.07$ and $0.13$ with a chance of at least $1-\frac19=\frac89$. This holds if the mornings are independent. Real mornings are not, because a wet one is often followed by another, and then the share can wander further. So "one in ten" is a good estimate, but even its second decimal is not safe.

## The road so far

![Figure 6. From two equal averages to the worth of a thousand mornings.](figs/06-en.svg)

The keeper wrote the second card again. "A boat, one day in ten," it now said, and the postman put it into his waterproof sheet, next to the verses that Alice had written for the school of Dray:

::: {.verse}
**The Stride**

| The mean will tell you where to stand,
|     But not how wide to look.
| So take the gaps, each one in hand,
|     And square them in your book.
|
| The mean of squares, its root: the stride.
|     Go ten strides left or right.
| One hundredth, at the most, can hide
|     Beyond that, out of sight.
|
| If days are strangers, count some more,
|     And closer comes your mean.
| But you must take the days times four
|     To halve the gap between.
:::

At the door he turned round once more. He had nearly forgotten the list for the kitchen: the birthdays of the twenty-three guests at the head table. The mayor wanted each of them to get a cake on his or her day, and the baker had one cake tin. Twenty-three days in a year of three hundred and sixty-five, thought Alice, that leaves plenty of room. Does it? How many guests can there be before two of them are likely to want the tin on the same day?

## The mathematical secret

> The **variance** of a random variable $X$ with the mean $\mu=E(X)$ is
>
> $$V(X)=E\big((X-\mu)^2\big)=E(X^2)-\mu^2$$
>
> and its **standard deviation** is $\sigma=\sqrt{V(X)}$.
>
> **Markov's inequality:** if $X\ge0$ and $t>0$, then $P(X\ge t)\le\dfrac{E(X)}t$.
>
> **Chebyshev's inequality:** if $\sigma>0$ and $k>0$, then $P(|X-\mu|\ge k\sigma)\le\dfrac1{k^2}$.
>
> **Sums:** if $X$ and $Y$ are independent, then $V(X+Y)=V(X)+V(Y)$. The average of $n$ independent values with the same mean $\mu$ and the same standard deviation $\sigma$ has the mean $\mu$ and the standard deviation $\sigma/\sqrt n$.

How to read the signs: $\mu$ (say "mu") is the mean and $\sigma$ ("sigma") the standard deviation. $|X-\mu|$ is the distance from the mean, without its sign. The second form of the variance is often faster: on Dray $E(X^2)=400\cdot0.1=40$, and $40-2^2=36$. It comes from $(X-\mu)^2=X^2-2\mu X+\mu^2$, whose mean is $E(X^2)-2\mu^2+\mu^2$. Why the variances add: for the deviations $A$ and $B$ of $X$ and $Y$, $(A+B)^2=A^2+2AB+B^2$, and by the product rule of the last tale the middle part has the mean $2\cdot0\cdot0=0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Deviation | −2 and +18 | How far a value lies from the mean |
| Variance | One huge square and nine small ones | A measure that adds, if the days are independent |
| Standard deviation | Coat 1, bathing trunks 6 | The same thing in millimetres |
| Markov | A block of height 20 in an area of 2 | A bound from the mean alone, if nothing is negative |
| Chebyshev | No point above the curve | A bound for all, from the standard deviation |
| Average of n days | Four times the days, half as far | To know how far to trust a count |

## Think about it

1. A third island has no rain on three days of four, and $8$ millimetres on the fourth. Find its mean, its variance and its standard deviation. What would you write on its card?
2. An island writes only that its mean is $2$ millimetres. How often can it have $10$ millimetres or more? Invent an island on which it happens exactly so often.
3. Oliver throws a fair coin $100$ times and writes down the share of heads. The standard deviation of one throw is $0.5$. What is it for the share? How many throws does he need to halve it?

::: {.answers}
**Answers.** 1. The mean is $8\cdot\frac14=2$, once more. The variance is $4\cdot\frac34+36\cdot\frac14=12$, and the standard deviation about $3.46$ millimetres, between Pell and Dray. On the card one could write: a coat, one day in four. 2. The weight times $10$ is at most $2$, so at most one day in five. It is reached by $10$ millimetres on one day of five and nothing on the others. 3. $0.5/\sqrt{100}=0.05$. For $0.025$ he needs $400$ throws, four times as many.
:::

## History notes

**Two men and one inequality.** The bound with $k^2$ carries the name of the Russian Pafnuty Chebyshev, who published it in 1867, in Russian and in French. The Frenchman Irénée-Jules Bienaymé had it in a paper of 1853. The two knew each other, and Bienaymé had translated a work of Chebyshev from Russian. When a journal in Paris printed the article of Chebyshev, it put the old paper of Bienaymé directly before it. The reason for the bound is the one in the tale: the squares of the deviations cannot be negative, so only a small weight can lie on the large ones.

*Source: J. J. O'Connor and E. F. Robertson, "Irénée-Jules Bienaymé", MacTutor History of Mathematics Archive, University of St Andrews.*
