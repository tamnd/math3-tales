---
title: Terms That Are Not Alike
form: 2
quote: "They weighed me with three hundred apples and said that the apples did not matter. The apples were hurt."
by: "The fat cow"
---

In the middle of the market lies a scale as large as a barn door, and every cart that goes to the fair must drive over it. The next cart carried 300 apples, 40 lamps and 60 fish. The little bridge to the fair ground holds 120 kilograms of goods, and it says so on a board; the cart and the man who pushes it are already allowed for, and the scale shows the goods alone. The market master had no time to weigh four hundred things one by one, so he asked for the hill. But the hill of 11.1 was made for wheels, and each turn of a wheel has the same law. A fish is not a lamp, and even the lamps had come from three countries. May one add up apples, lamps and fish and still expect a hill?

![Figure 1. The large scale with a cart of apples, lamps and fish. Four hundred things press on it, and they have three different laws.](figs/01-en.svg)

We know a little about each kind: the mean weight and the spread of one piece. We assume that the pieces are independent. That is reasonable here, because no fish becomes heavier when a lamp does. Means are added, and for independent things variances are added too. Neither of these rules asks whether the laws are alike.

| Goods | Mean of one | Spread of one | Mean of all | Variance of all |
|---|---:|---:|---:|---:|
| 300 apples | 0.15 kg | 0.03 kg | 45 kg | 0.27 |
| 40 lamps | 1 kg | 0.2 kg | 40 kg | 1.60 |
| 60 fish | 0.5 kg | 0.3 kg | 30 kg | 5.40 |
| the cart | | | 115 kg | 7.27 |

So the spread of the cart is $\sqrt{7.27}=2.70$ kilograms. Up to 120 kilograms there is room for 5 kilograms, and that is $5/2.70=1.85$ spreads. If the total has nearly the law of the hill, such a load is too heavy with the chance 0.032, and the bridge creaks for one cart in 31.

## When no piece is important

But may we say "if"? In 1922 Jarl Lindeberg gave a condition for terms with different laws. It asks for two things, and the first is easy to keep: **no single term may matter**. On our cart one fish has the variance $0.3^2=0.09$, and this is about one part in 80 of the variance of the cart. The second comes with the parcel below.

What happens if one term does matter? Alice found out, for behind the cart a cow had stepped on it too. The market has two cows, a thin one of 300 kilograms and a fat one of 340, and in the evening fog one cannot tell which of them it is. We give each the chance 1/2. Now the scale carries 401 things. The mean is $115+320=435$ kilograms, and the cow alone brings the variance $20^2=400$, which is 98% of the whole. A hill with this mean and spread would have its top at 435. But the scale hardly ever shows 435. It shows about 415 or about 455.

![Figure 2. The cart with a cow. The law of the total has two narrow hills, one for each cow. The dashed curve is the hill with the right mean and spread, and it is wrong.](figs/02-en.svg)

"So many terms are not enough," said Alice, and she was right. If one term makes nearly the whole variance, the sum has nearly the shape of this term.

It is harder to see when the important term is always a new one. A toy donkey walks on a line and throws a coin before each step: heads to the right, tails to the left. If its steps have the lengths 1, 2, 4 and 8, each longer than all before it together, then there are 16 ways to throw four coins, and they end at the 16 places $-15,-13,\dots,13,15$, each at another one. Each place has the chance 1/16. The result is as flat as a board. With more steps the board becomes longer, but it never bends into a hill, because the last step always keeps three quarters of the variance. If the lengths are 1, 2, 3, 4 and so on, the steps grow too, but the last one becomes less and less important.

| Steps | Share of the last one: 1, 2, 3, 4, ... | Share of the last one: 1, 2, 4, 8, ... |
|---:|---:|---:|
| 4 | 53% | 75% |
| 10 | 26% | 75% |
| 100 | 3% | 75% |

(For 1, 2, 3, 4 one calculates $16/(1+4+9+16)=16/30$, for 1, 2, 4, 8 it is $64/85$.)

![Figure 3. The donkey after ten steps of the lengths 1 to 10, and after four steps of the lengths 1, 2, 4 and 8. The first law has a hill, the second is a flat board. The two pictures have different scales.](figs/03-en.svg)

The second thing is about rare large jumps. Here the parcel of 11.4 returns in another form. On day $k$ it comes with the chance $1/k^2$, and it brings a gain or a loss of $k$ coins, equally likely. Its variance is $k^2\cdot\frac1{k^2}=1$ each day, so all days have equal shares. And nevertheless there is no hill, because after day 100 the chance that any parcel comes at all is less than 0.01. Nearly all the variance sits in jumps that hardly ever happen. Lindeberg therefore asks how large the jumps are beside the spread of the whole sum. Let us call a jump large if it is more than a tenth of this spread, and compare the parcel with a coin that gives 1 or $-1$ each day.

| Days | Spread of the sum | A tenth of it | Share of large jumps, coin | Share of large jumps, parcel |
|---:|---:|---:|---:|---:|
| 25 | 5 | 0.5 | 100% | 100% |
| 400 | 20 | 2 | 0% | 99.5% |
| 10 000 | 100 | 10 | 0% | 99.9% |

After 400 days only the parcels of day 1 and day 2 are small, and the other 398 days have large ones. The condition is this: **the share of the variance that comes from large jumps must go to 0**, and not only for a tenth, but also for a hundredth and for each other part. The coin passes, and the parcel fails. If all jumps stay below one fixed size while the spread of the sum grows without end, all is well, and so it is with our goods. The proof stands in Volume P3, and we take it on trust.

::: {.verse}
**The Scale**

| Three hundred apples and forty lamps
|     And sixty fish in a pan
| Weigh what they weigh, and nobody asks
|     Where any of them began.
|
| A cow came up in the evening fog
|     And stood on the scale to rest.
| The apples were just as heavy as ever,
|     But nobody was impressed.
|
| It takes a crowd to build up a hill,
|     A crowd of the small and the slow.
| If one is a cow and the others are plums,
|     The cow is all that you know.
:::

## Riders for the empty hook

On the wall of the office there still hung the hook with nothing on it. It belonged to the law in which a number is larger than $x$ with the chance $1/x^3$. It has a mean and a variance, but no hanger, because $e^{tx}$ makes large numbers too heavy. Is there no hill then for sums of such numbers?

Professor Abel led Alice and Oliver to the carousel, set it to a slow turn and put the fields of the market wheel on it. The field with $x$ buns rides through the angle $t\cdot x$. A field with 0 stays at the gate, a 1 rides a little way, and a 4 rides four times as far. Then one looks where the riders are and takes the mean of their places. For the angle of 45 degrees, three riders stand at $(1,0)$, one stands at $(0.71,\,0.71)$ and one at $(-1,0)$. Their mean place is $(0.54,\,0.14)$.

![Figure 4. The market wheel on the carousel, at t = 45 degrees. Three riders are still at the gate. The mean place lies inside the circle.](figs/04-en.svg)

This is the **characteristic function**. It does the same work as the hanger, and it too belongs to one law only. The rider of a sum $x+y$ rides through the angle $tx$ and then through $ty$, so for sums the angles are added. Complex numbers are multiplied in just this way: the angles are added and the distances from the middle are multiplied. So for independent numbers one multiplies the mean places. And there is one great advantage. However large $x$ is, its rider never leaves the carousel, and the mean place always lies in the circle. So each law has a characteristic function, also the one with the empty hook. In the proof of 11.5 only the parts with $s$ and $s^2$ were left at the end, and for these two it is enough that the mean and the variance are finite. So the sums of the empty hook have a hill too. This general theorem we take on trust (P3).

## The lantern that has no mean

Is there a law whose sums never have a hill? At the end of the market a lantern hangs one step in front of a long wall. The wind turns it, and it stops in some direction, each one as likely as another. If it looks away from the wall, we take the light at its back, for it has two windows. The spot of light falls on the wall at the place $x$, measured in steps from the point opposite. For angles up to 45 degrees to either side, $x$ lies between $-1$ and 1, and this is one half of all angles. But if the lantern looks nearly along the wall, the spot lies thousands of steps away. This is the law of Cauchy. The far places are so probable that it has no mean and no finite variance.

![Figure 5. The lantern in front of the wall. Equal angles give pieces of the wall that become longer and longer.](figs/05-en.svg)

Alice and Oliver had learned in chapter 10 that means settle down. So they write down the spots and take the mean of all of them so far. They also note the median, the one in the middle of the row if all spots are put in order. In the table stands one long night of trials, played by a machine with a fixed start.

| Number of trials | Mean of the spots | Median of the spots | Mean of the wheel |
|---:|---:|---:|---:|
| 1 | −0.15 | −0.15 | 4.00 |
| 10 | 0.73 | −0.11 | 2.20 |
| 100 | 0.91 | −0.15 | 1.12 |
| 1000 | 3.28 | −0.05 | 0.94 |

![Figure 6. The mean of the first n numbers. The wheel settles down at 1. The lantern is thrown off its way again and again by a single far spot.](figs/06-en.svg)

The mean of the wheel settles down at 1, but the mean of the spots does not settle anywhere. One can calculate it with the carousel. The mean place of one spot is known to be $(e^{-|t|},\,0)$. In the mean of $n$ spots each has the angle $n$ times smaller, and the product of $n$ factors $e^{-|t|/n}$ is $e^{-|t|}$ again. So the mean of $n$ spots has exactly the same law as a single spot. With the chance 1/2 it lies further than 1 from the point opposite, whether $n$ is 1 or a million. Whoever measures with such an instrument must not take the mean. The median does better: one far spot cannot drag it away, and for many spots it comes near to 0.

## The road so far

![Figure 7. Which sums have a hill, and which have none.](figs/07-en.svg)

::: {.verse}
**The Lantern**

| It turned in the wind, and it threw on the wall
|     A spot that was here, and then there.
| We added them up, and we took out the mean,
|     And the mean could be found anywhere.
|
| A thousand near spots may lie close to each other
|     And keep to the wall in our sight,
| But one that has flown for a hundred miles
|     Will carry the mean through the night.
:::

The bridge was still standing. The market master came back with a cart full of orders, because the Great Fair was in two days, and he had to say by the evening how many buns the baker needs for ten thousand guests and how many cups the tea tent needs. He had the hill, and he knew when he may trust it. But he knew the mean and the spread of his guests only from a hundred of them. How does one write an order from that?

## The mathematical secret

> **The central limit theorem.** Let $X_1,X_2,\dots$ be independent with the same law, with a finite mean $\mu$ and a finite variance $\sigma^2>0$. Then $\dfrac{S_n-n\mu}{\sigma\sqrt n}$ converges in distribution to the standard normal law. No moment generating function is needed. (Proof in P3, with $\psi(t)=\mathbb E\left[e^{itX}\right]$.)
>
> **Terms with different laws (Lindeberg).** Let $X_1,X_2,\dots$ be independent with means $\mu_k$ and variances $\sigma_k^2$, and let $B_n^2=\sigma_1^2+\dots+\sigma_n^2$. Suppose that for each $\varepsilon>0$ the jumps with $|X_k-\mu_k|>\varepsilon B_n$ bring together a share of the variance $B_n^2$ that tends to 0. Then
>
> $$\frac{S_n-(\mu_1+\dots+\mu_n)}{B_n}$$
>
> converges in distribution to the standard normal law. It is enough that all $|X_k-\mu_k|$ stay below one fixed number and that $B_n\to\infty$.
>
> **A law without a hill (Cauchy).** If $X_1,\dots,X_n$ are independent with the density $\dfrac1{\pi(1+x^2)}$, then the mean $\dfrac{S_n}n$ has the same density, for each $n$.

How to read the signs: $\psi$ (psi) is the mean place on the carousel, written as a complex number, and $e^{itX}$ is the place of the rider $X$. $B_n$ is the spread of the whole sum, and it is what we used for the cart. $\varepsilon$ (epsilon) is a small part of it, for example one tenth as in our table: a jump counts as large if it is more than this part of the whole spread.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Terms with different laws may have a hill | Apples, lamps and fish on one scale | Real sums of errors, weights and costs |
| No single term may matter | A cow in the fog | Look for the largest share before using the hill |
| Large jumps must have a share that goes to 0 | The parcel on day k | Small shares alone are not enough |
| Doubling steps give a flat board | The donkey with 1, 2, 4, 8 | Many terms alone are not enough |
| The characteristic function exists for each law | Riders on a carousel | A theorem that needs only mean and variance |
| Without a variance there may be no hill | The lantern at the wall | Do not trust each mean, try the median |

## Think about it

1. A sack holds 100 nuts with a spread of 1 gram each and one melon with a spread of 50 grams. Which share of the variance does the melon have? May one use the hill for the sack?
2. The bridge is to creak for only one cart in 1000. How many kilograms must it hold? The area to the right of 3.09 under the hill is 0.001.
3. The box with the crank from 11.5 takes two copies, adds and divides by $\sqrt2$. A second box divides by 2. What does this second box do with the law of the lantern?

::: {.answers}
**Answers.** 1. The melon has the variance 2500 and the nuts have together 100, so its share is $2500/2600$, about 96%. One may use the hill only if the melon itself has nearly this law. 2. $115+3.09\cdot2.70=123.3$ kilograms. 3. It gives the law back unchanged, because half of the sum of two spots is their mean, and the mean has the same law. The hill is not the only shape in the world that remains, but it is the only one with a finite variance.
:::

## History notes

**The witch and Cauchy.** The curve $1/(1+x^2)$ has been studied for about 300 years, and in its oldest form it bears the strange name "witch of Agnesi". Into the study of chance it was brought by Poisson, in a paper of 1824 on the means of observations. Cauchy took it up again in 1853, also in a paper on the means of observations, and it is his name that has remained. Paul Lévy wrote "la loi de Cauchy" in his book on probability of 1925.

*Source: J. Miller and others, Earliest Known Uses of Some of the Words of Mathematics, entry "Cauchy distribution", MacTutor, University of St Andrews.*
