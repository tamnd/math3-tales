---
title: The Order for the Great Fair
form: 2
quote: "Out of a hundred guests, ten want no bun. I should like to meet these ten and ask what is the matter with them."
by: "The baker's assistant"
---

The order form of the bakery has a box for the number of buns, and the box is small. One cannot write "quite a lot" into it, and there is no room for "it depends". By the evening the market master had to fill in two such forms, one for the cups of the tea tent and one for the honey buns. Ten thousand guests were to come, and nobody had ever seen them. On his slate stood the hill with its two numbers, the mean and the spread. For the wheel and the coin he knew them. But who knows the mean of a guest?

![Figure 1. The market master and two order forms with small boxes.](figs/01-en.svg)

## Half a cup

He began with the tea, because there he did know something. In each hour about a hundred guests pass the tent, and in all the years every second one has wanted tea. The cups are washed once an hour. So the number of cups for one hour behaves like the number of heads among 100 coins: the mean is 50 and the spread is 5, if the guests decide independently of each other. The tent owns 59 cups. How probable is it that they are not enough, that is, that 60 guests or more want tea?

Sixty is two spreads to the right of the mean, and to the right of 2 the hill has the area 0.0228. The exact sum of 11.3 gives 0.0284. The hill is too low by a fifth, and for this the hill is not to blame. A cup is a whole thing. If we draw the chance of 60 cups as a box, it is one wide, and so it reaches from 59.5 to 60.5. Whoever cuts the hill at 60 has cut this box through the middle and has thrown one half of it away. One must cut at 59.5.

![Figure 2. The boxes for 60 cups and more, and the hill. The right cut is at 59.5, where the first box begins.](figs/02-en.svg)

| Guests who want tea | Hill, cut at the number | Hill, cut half a cup earlier | Exact |
|---|---:|---:|---:|
| 55 or more | 0.1587 | 0.1841 | 0.1841 |
| 60 or more | 0.0228 | 0.0287 | 0.0284 |
| 65 or more | 0.0013 | 0.0019 | 0.0018 |

This is the **half step** at the edge, in the books called the continuity correction. It removes almost the whole error. With 59 cups there are too few in one hour of 35. The market master found this acceptable and wrote 59 into the first box.

## A hundred guests

With the buns he knew nothing at all. So Alice and Oliver went out and asked a hundred guests how many buns they would eat at the fair. They did not choose them. They asked every tenth visitor at the gate, and we assume that these hundred are like independent draws from all guests of the Great Fair. This is a real assumption: they are visitors of today's market, and perhaps other people come to the fair.

| Buns | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Guests | 10 | 20 | 25 | 22 | 14 | 6 | 3 |

Together that makes 240 buns, so the mean of the asked guests is 2.4. For the spread one takes the squares of the distances to 2.4. Their sum is 224, one divides by 99 and takes the root, and this gives about 1.5. (One divides by 99 and not by 100. The 2.4 was made from these same answers, so they lie a little closer to it than to the true mean, and the 99 makes up for this. With a hundred guests one hardly sees the difference.)

"Then I have the order," said Oliver. Ten thousand guests want 24 000 buns on average, and the spread of the sum is $1.5\cdot\sqrt{10\,000}=150$. Under the hill the area to the right of 1.645 is 5%. So with $24\,000+1.645\cdot150=24\,247$ buns the bakery has enough in 95% of all cases. The market master already had his chalk on the box. Then he asked whether the 2.4 was true.

It was not. It was the mean of a hundred people. A hundred others would have said 2.3 or 2.6, and with ten thousand guests a tenth of a bun is a thousand buns.

## How wrong is a mean?

Here the hill helps a second time. The mean of $n$ independent numbers has a spread that is $\sqrt n$ times smaller than the spread of one number. For a hundred guests this is $1.5/10=0.15$, and it is called the **standard error**. By the theorem the mean of the asked guests has nearly the law of the hill. In the middle of the hill, between $-1.96$ and $1.96$, lies the area 0.95. (Why not 1.645 again? With the buns only one side was bad, the side of too few, and the whole 5% lay there. A mean can be wrong on both sides, so the 5% are divided into 2.5% on the left and 2.5% on the right, and for this one must go out to 1.96.) So in about 95% of all cases the mean of the asked guests lies no further than $1.96\cdot0.15=0.29$ from the true mean, that is, from the mean of all guests.

And if I am at most 0.29 away from you, then you are at most 0.29 away from me. We do not know the true mean, but we can lay a net around our own: from $2.4-0.29$ to $2.4+0.29$, so from 2.11 to 2.69. This is a **confidence interval** with the level 95%.

![Figure 3. Above, the hill of all means that a hundred guests could give, around the true mean. Below, the interval around the mean that they did give. Both arms are 0.29 long.](figs/03-en.svg)

"So the true mean lies between 2.11 and 2.69 with the chance 0.95," said Alice. Professor Abel asked her where the true mean was yesterday, and where it would be tomorrow. Alice thought about it. The true mean stands still. Chance has a part only in the net: another hundred guests would have given another net. So 0.95 is the chance that a net, before it is thrown, will catch the true mean.

To see this one needs a case in which the truth is known, and many throws. The market wheel has the mean 1. The market master sent fifty clerks to it one after another. Each watched a hundred turns, calculated an interval from them and hung it on the fence. (A machine played the clerks for us, with a fixed start.)

![Figure 4. The fence with the intervals of fifty clerks. The line shows the true mean 1. The nets of the clerks 6, 12 and 42 have missed it.](figs/04-en.svg)

Forty-seven had caught the 1, three had not. None of the three had made a mistake in the calculation, and none of them could notice anything. The 95% belong to the method and not to the net of a single clerk. For the wheel and a hundred turns the method catches the mean in only 94.3% of all cases, if one calculates exactly. The 95% are a limit: one comes nearer to them when $n$ grows.

::: {.verse}
**Fifty Clerks**

| Fifty clerks with fifty nets
|     Went out to catch the mean.
| Each one came home and said to us,
|     "It's where my net has been."
|
| Forty-seven had it there,
|     And three had let it go,
| And none of all the fifty clerks
|     Had any way to know.
:::

## The order

Now the second form can be filled in. The number of buns that ten thousand guests want differs from ten thousand times our 2.4 for two reasons. The guests vary: one wants more than the mean and another less, and most of this cancels out. So their spread grows only with the root, $1.5\cdot\sqrt{10\,000}=150$, as Oliver said. And our mean is wrong. This error is the same for each guest, and nothing cancels: if the true mean is 2.5, then ten thousand times a tenth of a bun is missing. So here the spread is multiplied by the whole number of guests, $0.15\cdot10\,000=1500$. The guests that we asked and the guests that will come are independent, so the variances are added:

$$\sqrt{150^2+1500^2}=1507.5$$

One can draw this as a right-angled triangle, and one sees which side matters: the one that comes from our not knowing the mean.

![Figure 5. Two spreads make a right-angled triangle. The short side comes from the guests, and the long side comes from us.](figs/05-en.svg)

So the order is $24\,000+1.645\cdot1507.5$, about 26 480 buns. With Oliver's number the buns would have run out in 43% of such cases, and not in 5%. More than two thousand buns are the price for having asked only a hundred people. If the mean stays at 2.4, then this comes out (the orders are rounded up to tens):

| Guests asked | Standard error | Interval for the mean | Order |
|---:|---:|---:|---:|
| 100 | 0.15 | 2.4 ± 0.29 | 26 480 |
| 400 | 0.075 | 2.4 ± 0.15 | 25 260 |
| 900 | 0.05 | 2.4 ± 0.10 | 24 860 |
| 2500 | 0.03 | 2.4 ± 0.06 | 24 560 |

For half the error one must ask four times as many guests. This is the square root of 11.1.

![Figure 6. The order for ten thousand guests, against the number of guests asked. The dashed line is Oliver's 24 247, the order for somebody who knows the true mean.](figs/06-en.svg)

A diligent clerk brought 400 further answers within ten minutes. They had the mean 4.1 and the spread 1.2, so the net was very narrow: from 3.98 to 4.22. That would have been an order of about 42 000. Alice asked him where he had found so many guests so quickly. In the queue in front of the bakery, said the clerk. It was warm there.

![Figure 7. The narrow net from the queue and the wide net from the gate. A narrow net in the wrong place catches nothing.](figs/07-en.svg)

The formula knows nothing about queues. It measures only the errors that chance makes, and a thousand more questions in the same queue would have made the net narrower around the wrong place.

## The road so far

![Figure 8. The way from half a cup to the order.](figs/08-en.svg)

::: {.verse}
**Before You Write the Number Down**

| Ask at the gate, not in the queue,
|     Ask many, and ask them all the same.
| Then take the mean, and after the mean
|     Put down how far it may miss its aim.
|
| The guests have their whims, but the whims of a crowd
|     Will nearly cancel out.
| It is the few that you asked today
|     Who leave you the greater doubt.
:::

The market master wrote 26 480 into the small box and carried both forms to the post himself. On the way back he looked at his slate, and there, between the hill and the number, stood a word that he had written nine times in these days and had never examined. It was the word "about". With a hundred guests the law is *about* the hill, and 94.3 is *about* 95. Tomorrow is the eve of the fair. How much is "about"?

## The mathematical secret

> **Half step.** If $S$ takes whole numbers and has nearly the normal law with mean $\mu$ and spread $\sigma$, then for whole numbers $a\le b$ use
>
> $$\mathbb P(a\le S\le b)\approx\Phi\left(\frac{b+\frac12-\mu}{\sigma}\right)-\Phi\left(\frac{a-\frac12-\mu}{\sigma}\right).$$
>
> **Confidence interval.** Let $X_1,\dots,X_n$ be independent with the same law, with mean $\mu$ and finite variance $\sigma^2>0$. Let $\overline X_n=S_n/n$ and $s_n^2=\frac1{n-1}\sum_{k=1}^n(X_k-\overline X_n)^2$. Then
>
> $$\mathbb P\left(|\overline X_n-\mu|\le1.96\,\frac{s_n}{\sqrt n}\right)\to0.95.$$
>
> (That one may write $s_n$ for the unknown $\sigma$ is proved in Volume P3.)
>
> **Order for $N$ further guests.** If they are independent of the asked ones and have the same law, then their sum minus $N\overline X_n$ has the mean 0 and the variance $N\sigma^2+\dfrac{N^2\sigma^2}n$.

How to read the signs: $\Phi(x)$ is the area under the hill to the left of $x$. $\overline X_n$ is the mean of the asked ones, a number that depends on chance, and $\mu$ is the true mean, which stands still. $s_n$ is the spread as one estimates it from the same answers, and $s_n/\sqrt n$ is the standard error. The arrow says that 0.95 is a limit for many answers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cut the hill half a step earlier | Half a cup | Better numbers for things that one counts |
| A mean has a spread too | 2.4, or 2.3, or 2.6 | See how much a sample can be wrong |
| The level belongs to the method | Fifty nets on the fence | Read "95%" in the newspaper correctly |
| The error of the mean is the same for each guest | The long side of the triangle | Orders, plans, forecasts |
| Half the error costs four times the questions, a third costs nine times | 100, 400, 900, 2500 | Plan how many to ask |
| A bad sample stays bad | The queue at the bakery | Ask first how the data were found |

## Think about it

1. A newspaper wants to know which part of the voters likes the new bridge, with an error of at most 3 percentage points, at the level 95%. A yes-or-no answer has at most the spread 1/2. How many voters must it ask?
2. The tea tent expects 400 guests in the first hour, each wants tea with the chance 1/2. How many cups does it need so that they are not enough with a chance of about 0.05?
3. A clerk says: "I shall take the level 100%, then I am never wrong." What does his net look like?

::: {.answers}
**Answers.** 1. We need $1.96\cdot\frac{1}{2\sqrt n}\le0.03$, so $\sqrt n\ge32.7$ and $n\ge1067.1$. That makes 1068 voters, and a large town needs no more of them than a small one, if they are drawn at random. 2. The mean is 200 and the spread $\sqrt{400}/2=10$. With the half step, $200+1.645\cdot10-0.5=215.95$, so 216 cups. 3. Under the hill the whole area is reached only from $-\infty$ to $\infty$. From such a net one learns nothing about the mean.
:::

## History notes

**The word "confidence".** Statements of the form "the unknown number lies between these two" are old: Laplace made some in 1774, and Lagrange in 1776. The modern theory began with Jerzy Neyman. In a paper of 1934 in the Journal of the Royal Statistical Society he described how one determines certain intervals, "which I propose to call the confidence intervals". The probability of being wrong is chosen in advance, before one looks at the data. The paper has 68 pages, and its title is "On the Two Different Aspects of the Representative Method".

**A name on a beer barrel.** William Gosset was a chemist, and from 1899 he worked for the Guinness brewery in Dublin. There one had to judge from few samples. He found the right law for small samples, partly by calculation and partly by experiments with random numbers. He published under the name "Student", and for this reason his own name is less well known than his results.

*Source: J. Miller and others, Earliest Known Uses of Some of the Words of Mathematics, entry "Confidence interval"; J. J. O'Connor and E. F. Robertson, William Sealy Gosset, MacTutor, University of St Andrews.*
