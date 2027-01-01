---
title: How Wrong Is the Mean?
form: 2
quote: "Breakfast will be served at eight o'clock, give or take breakfast."
by: "Blackboard in the hotel of Bodmur"
---

Ten thousand bowls of milk are a lot for one kitchen, but on paper they cost only ink. A bowl stands in the garden for three nights. If the tiger is in the garden on at least one of them, the milk is drunk. In how many of $1000$ such cases will it be drunk?

Alice could have said it. In Chapter 12 they had calculated this chance exactly. She wrote it on a slip of paper, closed the slip in an envelope and laid the envelope under the sugar bowl. A new scale, too, is first tested with a weight that one knows.

## Ten thousand times three nights

For this question it does not matter in which place outside the garden the tiger is, because it comes back to the garden from each of the four with the same chance $\frac13$. So a round needs three fair numbers, and a small number always means "garden":

- on the first night if it is below $0.4$, for in the long run the tiger spends $\frac25$ of the nights in the garden,
- after a night in the garden if it is below $\frac12$,
- after a night elsewhere if it is below $\frac13$.

| Round | Three fair numbers | Garden nights | Milk drunk |
|---:|---|---:|---:|
| 1 | 0.0164, 0.2294, 0.7712 | 2 | 1 |
| 2 | 0.1653, 0.8112, 0.8143 | 1 | 1 |
| 3 | 0.7937, 0.6159, 0.5225 | 0 | 0 |
| 4 | 0.8551, 0.3544, 0.7744 | 0 | 0 |
| 5 | 0.0272, 0.6014, 0.2694 | 2 | 1 |
| 6 | 0.3704, 0.4137, 0.1662 | 3 | 1 |

![Figure 1. The first six rounds. An orange field is a night in the garden.](figs/01-en.svg)

A drunk bowl counts $1$ and a full one $0$. Then the mean of the last column is the share of the drunk bowls. After $100$ rounds it was $0.73$, after $1000$ rounds $0.744$, after $10\,000$ rounds $0.7307$.

That such a mean comes nearer and nearer to the chance is the law of large numbers of Chapter 10. It holds with probability $1$, if the rounds are independent. But the law does not say how near one is now. "It is $0.7307$," said Oliver and wanted to go to bed. "Give or take what?" asked Alice.

## Give or take

One round gives $1$ or $0$, and it is off from its mean by a certain amount. For a chance $p$ the variance is $p(1-p)$. The true $p$ is in the envelope, so they put in what they had after $100$ rounds: $0.73\cdot0.27=0.197$. The root, $0.444$, is the standard deviation of a single round.

For independent rounds the variances add up. The sum of $n$ rounds has $n$ times the variance. For the mean one divides by $n$, so its variance is divided by $n^2$, and $\frac{1}{n}$ of the variance of one round is left. The mean is therefore usually off by

$$ \frac{0.444}{\sqrt n}. $$

By Chapter 11 the errors of such a mean follow the hill, nearly, if $n$ is large. On the hill $95$ of $100$ values lie within $1.96$ standard deviations. So they wrote behind each mean $1.96$ times its standard deviation, and this is what "give or take" means from now on. It puts a little fence round the mean. For $0.73$, give or take $0.087$, the fence goes from $0.643$ to $0.817$.

| Rounds | Mean | Give or take |
|---:|---:|---:|
| 100 | 0.73 | 0.087 |
| 1000 | 0.744 | 0.027 |
| 10 000 | 0.7307 | 0.0087 |

![Figure 2. The mean after more and more rounds. The band is the fence. Each step on the scale below means ten times as many rounds.](figs/02-en.svg)

From the first line to the last there are $100$ times as many rounds, and the error is only $10$ times smaller. That is the root in the denominator. Whoever wants $0.01$ after the "give or take" can calculate the rounds beforehand: $1.96\cdot0.444$ divided by $\sqrt n$ should be $0.01$, so $n=\left(\frac{1.96\cdot0.444}{0.01}\right)^2=7573$. For $0.001$ it would be $100$ times as many.

::: {.verse}
**Give or Take**

| A number came to tea alone
|     And looked extremely wise.
| "How wrong are you?" the hostess asked.
|     It lowered both its eyes.
|
| So never let a mean come in
|     Without its give or take:
| A little fence on either side
|     For honest counting's sake.
|
| And if you want the fence to stand
|     Ten times as near the post,
| A hundred times the rounds you'll need:
|     The last steps cost the most.
:::

## The fence has gaps

What exactly is promised by such a fence? Alice cut the $10\,000$ rounds into $100$ packets of $100$ rounds. Each packet got its own mean and its own give or take, as if a hundred Alices had calculated on a hundred evenings and none had known of the others. Then she took the envelope from under the sugar bowl. In it was $\frac{11}{15}=0.7333$, for the milk stays only if the tiger is away three times, and $1-\frac35\cdot\frac23\cdot\frac23=\frac{11}{15}$.

![Figure 3. One hundred packets with 100 rounds each. The vertical line is the exact chance 11/15. Two intervals miss it.](figs/03-en.svg)

$98$ of the $100$ intervals contain the true value, and two miss it. These two did nothing wrong. They had means of $0.83$ and $0.84$, and such luck exists. The true value is always the same, but each packet has another interval. The $95$ promises only that the method catches the true value in about $95$ of $100$ cases. In ordinary life one has a single interval and no envelope, and nobody says whether it is one of the unlucky ones.

There is something else that the fence does not say. Oliver had calculated one night for himself, but on the first night he had asked whether the number was below $0.5$, not $0.4$. He got $0.7745$, give or take $0.0082$. That is a neat and narrow interval, and the truth lies far outside. The "give or take" measures only luck. It knows nothing of a wrong rule, and with more rounds one only becomes more certain of the wrong number.

## Twins with opposite luck

Bodmur rubbed his arm. Could one get a smaller error without more turning? The first idea came from Alice: use each fair number twice. If $u$ is fair, then $1-u$ is fair as well. So each tiger got a twin who walked with $1-u$. In round $3$ the numbers were $0.7937$, $0.6159$ and $0.5225$, and the tiger never came to the garden. The twin had $0.2063$, $0.3841$ and $0.4775$. It was there on all three nights.

If one of them has bad luck, the other tends to have good luck, and in the mean of the two a part of the luck cancels. Both miss the milk only if the first number lies between $0.4$ and $0.6$ and the two others between $\frac13$ and $\frac23$. This has the chance $\frac15\cdot\frac13\cdot\frac13=\frac1{45}$, about $22$ of $1000$ pairs. With two independent tigers it would be $\frac4{15}\cdot\frac4{15}$, about $71$ of $1000$.

![Figure 4. One thousand pairs of tigers. The dark field shows how often both of them miss the milk.](figs/04-en.svg)

$5000$ pairs gave $0.7315$, give or take $0.0075$, with only half of the turning. One must be careful with the calculation here. Two twins are not independent, so each pair counts as one single value, namely its mean. The error is calculated from the $5000$ pair means.

Twins do not always help. If one asks whether a fair number is more than $0.4$ away from the middle $\frac12$, then $u$ and $1-u$ always give the same answer. In that case two twins are worth no more than one tiger.

## A mean that one knows already

The second idea came from Bodmur, who as a hotel keeper counts nights. In the long run each of the three nights is a garden night with the chance $\frac25$. So a round has $3\cdot\frac25=1.2$ garden nights on the average. For this sum nothing needs to be independent, as they knew from Chapter 4. But their $10\,000$ rounds had only $11\,926$ garden nights, so $1.1926$ for each round. That is a little too few.

If the tiger was in the garden too seldom, then too few bowls were drunk, probably. How do the two hang together? Mark a point for each round, with its garden nights to the right and its bowl, $0$ or $1$, upwards. For the straight line that fits these points best there is a rule in Chapter 8, and it climbs by about $0.36$ bowls for each garden night. So the mean is corrected:

$$ 0.7307+0.36\cdot(1.2-1.1926)=0.7334. $$

![Figure 5. Garden nights and drunk bowls. The size of a dot shows how frequent the case is, and the line fits the dots best. It shows only the trend, so for 0 nights it need not pass through the dot at 0 bowls.](figs/05-en.svg)

The correction is $0$ on the average, so it spoils nothing. But it takes luck away. Look at two single rounds. In round $3$ the tiger had no garden night, $1.2$ fewer than the mean, and the bowl stayed full. Its value $0$ becomes $0+0.36\cdot1.2=0.432$. In round $6$ it had three garden nights, $1.8$ more than the mean. Its value $1$ becomes $1-0.36\cdot1.8=0.352$. The two values were $1$ apart, and now they are $0.08$ apart. For all rounds together only $41$ percent of the variance is left; a computer has calculated this from the exact chances.

| The way | Estimate | Give or take | As good as so many plain rounds |
|---|---:|---:|---:|
| 10 000 plain rounds | 0.7307 | 0.0087 | 10 000 |
| 5000 pairs of twins | 0.7315 | 0.0075 | about 13 300 |
| 10 000 corrected rounds | 0.7334 | 0.0056 | about 24 200 |

![Figure 6. Three ways to the same number. The line stands at 11/15.](figs/06-en.svg)

That $0.7334$ lies so close to $0.7333$ is luck. What the correction gives for certain is a narrower fence.

## The road so far

![Figure 7. From one round to a number with its error.](figs/07-en.svg)

The milk was settled, and the crank could cool down. There was only one guest left without a bed. For any two rooms of his hotel Bodmur can say how many times better loved the one is than the other. But he does not know the sum of all these weights, for at the end of the corridor he keeps finding new rooms. A chance is a weight divided by the sum. How does one draw a room with the right chance if nobody knows the sum?

## The mathematical secret

One round gives a value $X$ with the mean $m$ and the standard deviation $\sigma$. There are $n$ independent rounds, and $\overline X$ is the mean of their values.

> **The estimate:** $\overline X$ has the mean $m$, and with probability $1$ it tends to $m$.
>
> **The error:** the standard deviation of $\overline X$ is $\frac{\sigma}{\sqrt n}$. For large $n$ the interval
>
> $$ \overline X\pm1.96\,\frac{\sigma}{\sqrt n} $$
>
> contains the true $m$ in about $95$ of $100$ cases.
>
> **The rounds:** for an error $\varepsilon$ one needs $n=\left(\frac{1.96\,\sigma}{\varepsilon}\right)^2$.
>
> **Less luck:** take pair means if twins tend to err in opposite directions, or correct by a companion $C$ whose mean $c$ is known: $X-b\,(C-c)$.

Read $\pm$ as "give or take". In books this fence is called a *confidence interval* of $95$ percent. Because $\sigma$ is not known, one estimates it from the same rounds; for large $n$ this changes little. All this needs a finite variance. For a law like that of Cauchy in Chapter 6, which has no mean, the fence is worthless. If the twins have the correlation $\rho$, the variance of a pair mean is $1+\rho$ times what it would be with two independent rounds. Here $\rho=-\frac14$. The best $b$ is the covariance of $X$ and $C$ divided by the variance of $C$, as for the best line in Chapter 8. We took the hill here from Chapter 11. How well it fits with only $100$ rounds one must try, as they did with the packets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Give or take | A fence round each mean | To say how sure one is |
| The root of n | 100 times the rounds, 10 times nearer | To know the price beforehand |
| 95 of 100 | The packets and the envelope | To know what the interval promises |
| Twins | $u$ and $1-u$ | To let luck cancel |
| Known companion | The garden nights | To correct a mean without new rounds |

## Think about it

1. $400$ rounds of another question have the mean $3.2$, and the standard deviation of one round is $2$. Which interval belongs to it? How many rounds does one need for a give or take of $0.02$?
2. A newspaper writes: "The chance lies in this interval with $95$ percent certainty." What is wrong with this sentence, if the interval is already printed?
3. In $1000$ rounds an accident never happened. Oliver writes $0$, give or take $0$. Show with the chance $0.003$ that this is too bold. You may use $0.997^{1000}=0.05$.

::: {.answers}
**Answers.** 1. The standard deviation of the mean is $\frac{2}{\sqrt{400}}=0.1$, so the interval is $3.2\pm0.196$. For $0.02$ one needs $\left(\frac{1.96\cdot2}{0.02}\right)^2=196^2=38\,416$ rounds. 2. The true value does not jump, and the printed interval does not either. It contains the value or it does not. The $95$ percent belong to the method: of $100$ intervals which are made in this way, about $95$ contain their true value. 3. If the accident had the chance $0.003$, then $1000$ independent rounds without an accident would still come in $5$ of $100$ cases. So a chance up to about $0.003$ fits what one has seen. The formula with $\sigma$ fails here, since the estimate for $\sigma$ is $0$.
:::

## History notes

**A game of patience.** In 1946 the mathematician Stanislaw Ulam was recovering from an illness and played solitaire. He asked himself how likely it is that a Canfield solitaire with $52$ cards comes out. He spent a lot of time on calculations with combinations. Then he wondered whether it would not be more practical to lay out the game a hundred times and simply count. His colleague Nicholas Metropolis later told how the method got its name: he suggested it because Ulam had an uncle who used to borrow money from relatives since he "just had to go to Monte Carlo".

*Source: Roger Eckhardt, Stan Ulam, John von Neumann, and the Monte Carlo Method, and Nicholas Metropolis, The Beginning of the Monte Carlo Method, both in Los Alamos Science, Special Issue 1987, mcnp.lanl.gov.*

**Three thousand cards.** In 1908 a man who signed as "Student" wanted to know how wrong the mean of a very small sample is. Before he found the law by calculation he had tried it by drawing, and later the same draws tested the law. He used a table with the body height and the length of the left middle finger of $3000$ criminals. The numbers were written on $3000$ pieces of cardboard, thoroughly shuffled and drawn one by one. Each four cards in a row made a sample. So he had $750$ samples of four, without any machine.

*Source: Student, The Probable Error of a Mean, Biometrika 6 (1), 1908, pages 1 to 25, york.ac.uk.*
