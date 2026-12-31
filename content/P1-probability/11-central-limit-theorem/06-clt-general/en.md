---
title: Terms That Are Not Alike
form: 2
quote: "They weighed me with three hundred apples and said that the apples did not matter. The apples were hurt."
by: "The fat cow"
---

In the middle of the market lies a scale as large as a barn door, and every cart that goes to the fair must drive over it. The next cart carried 300 apples, 40 lamps and 60 fish. The little bridge to the fair ground holds 120 kilograms, and it says so on a board. The market master had no time to weigh four hundred things one by one, so he asked for the hill. But the hill of 11.1 was made for wheels, and each turn of a wheel has the same law. A fish is not a lamp, and even the lamps had come from three countries. May one add up an apple, a lamp and a fish and still expect a hill?

![Figure 1. The large scale with a cart of apples, lamps and fish. Four hundred things press on it, and they have three different laws.](figs/01-en.svg)

We know a little about each kind: the mean weight and the spread of one piece. We assume that the pieces are independent. That is reasonable here, because no fish becomes heavier when a lamp does. Means are added, and for independent things variances are added too. Neither of these rules asks whether the laws are alike.

| Goods | Mean of one | Spread of one | Mean of all | Variance of all |
|---|---:|---:|---:|---:|
| 300 apples | 0.15 kg | 0.03 kg | 45 kg | 0.27 |
| 40 lamps | 1 kg | 0.2 kg | 40 kg | 1.60 |
| 60 fish | 0.5 kg | 0.3 kg | 30 kg | 5.40 |
| the cart | | | 115 kg | 7.27 |

So the spread of the cart is $\sqrt{7.27}=2.70$ kilograms. Up to 120 kilograms there is room for 5 kilograms, and that is $5/2.70=1.85$ spreads. If the total has nearly the law of the hill, such a cart is too heavy with the chance 0.032, and the bridge creaks for one cart in 31.

## When no piece is important

But may we say "if"? In 1922 Jarl Lindeberg gave the condition, and in words it is easy to keep. Terms with different laws give a hill, if the total spread is made by many small contributions and **no single term matters**. On our cart one fish has the variance $0.3^2=0.09$, and this is about one part in 80 of the variance of the cart. There is no king among the fish. The theorem itself is a statement about more and more terms, and its proof is taken on trust here; it stands in Volume P3.

What happens if somebody important climbs on the scale? Alice found out, for behind the cart a cow had stepped on it too. The market has two cows, a thin one of 300 kilograms and a fat one of 340, and in the evening fog one cannot tell which of them it is. We give each the chance 1/2. Now the scale carries 401 things. The mean is $115+320=435$ kilograms, and the cow alone brings the variance $20^2=400$, which is 98 of each 100 parts of the whole. A hill with this mean and spread would have its top at 435. But the scale hardly ever shows 435. It shows about 415 or about 455.

![Figure 2. The cart with a cow. The law of the total has two narrow hills, one for each cow. The dashed curve is the hill with the right mean and spread, and it is wrong.](figs/02-en.svg)

"So many terms are not enough," said Alice, and she was right. A sum with one important term has the face of this term.

It is harder to see when the important term is always a new one. A toy donkey walks on a line and throws a coin before each step: heads to the right, tails to the left. If its steps have the lengths 1, 2, 4 and 8, each longer than all before it together, then there are 16 ways to throw four coins, and they end at the 16 places $-15,-13,\dots,13,15$, each at another one. Each place has the chance 1/16. The result is as flat as a board. With more steps the board becomes longer, but it never bends into a hill, because the last step always keeps three quarters of the variance. If the lengths are 1, 2, 3, 4 and so on, the steps grow too, but the last one becomes less and less important.

| Steps | Share of the last one: 1, 2, 3, 4, ... | Share of the last one: 1, 2, 4, 8, ... |
|---:|---:|---:|
| 4 | 53% | 75% |
| 10 | 26% | 75% |
| 100 | 3% | 75% |

(For 1, 2, 3, 4 one calculates $16/(1+4+9+16)=16/30$, for 1, 2, 4, 8 it is $64/85$.)

![Figure 3. The donkey after ten steps of the lengths 1 to 10, and after four steps of the lengths 1, 2, 4 and 8. The first law has a hill, the second is a flat board.](figs/03-en.svg)

There is one more trap. The parcel of 11.4 returns, in a tidier form. On day $k$ it comes with the chance $1/k^2$, and it brings a gain or a loss of $k$ coins, equally likely. Its variance is $k^2\cdot\frac1{k^2}=1$ each day, so all days have equal shares. And nevertheless there is no hill, because after day 100 the chance that any parcel comes at all is less than 0.01. All the variance sits in jumps that nearly never happen. So it is not enough that the shares are small. The large jumps, those that can be compared with the whole spread, must have together a share that goes to 0. For our goods this is no trouble: a fish weighs at most a few kilograms, and if all terms stay below a fixed size while the total spread grows without end, then there is a hill.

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

On the wall of the office there still hung the hook with nothing on it. It belonged to the law in which a number is larger than $x$ with the chance $1/x^3$. It has a mean and a variance, but the scale with the screw shows infinity for it, because $e^{tx}$ makes large numbers too heavy. Is there no hill then for sums of such numbers? Oliver had asked this for two days.

Professor Abel led Alice and Oliver to the carousel, set it to a slow turn and put the fields of the market wheel on it. The field with $x$ buns rides through the angle $t\cdot x$. A field with 0 stays at the gate, a 1 rides a little way, and a 4 rides four times as far. Then one looks where the riders are and takes the mean of their places. For the angle of 45 degrees, three riders stand at $(1,0)$, one stands at $(0.71,\,0.71)$ and one at $(-1,0)$. Their mean place is $(0.54,\,0.14)$.

![Figure 4. The market wheel on the carousel, at t = 45 degrees. Three riders are still at the gate. The mean place lies inside the circle.](figs/04-en.svg)

This is the **characteristic function**. It does the same work as the hanger: it carries the whole law, and a sum of independent numbers has the product of their mean places, if one multiplies places as complex numbers. But it has one great advantage. However large $x$ is, its rider never leaves the carousel. The mean place lies in the circle for each law, and nothing can become infinite. So each law has a characteristic function, also the one with the empty hook. The whole proof of 11.5 can be repeated with it, and at the end one needs only that the mean and the variance are finite. This general theorem we take on trust as well (P3). The empty hook gets its hill.

## The lantern that has no mean

Is there a law that gets none? At the end of the market a lantern hangs one step in front of a long wall. The wind turns it, and it stops in some direction, each one as likely as another. If it looks away from the wall, we take the light at its back, for it has two windows. The spot of light falls on the wall at the place $x$, measured in steps from the point opposite. For angles up to 45 degrees to either side, $x$ lies between $-1$ and 1, and this is one half of all angles. But if the lantern looks nearly along the wall, the spot lies thousands of steps away. This is the law of Cauchy. The far places are so probable that it has no mean and no finite variance.

![Figure 5. The lantern in front of the wall. Equal angles give pieces of the wall that become longer and longer.](figs/05-en.svg)

Alice and Oliver had learned in Chapter 10 that means settle down. So they write down the spots and take the mean of all of them so far. In the table stands one long night of trials, played by a machine with a fixed start.

| Number of trials | Mean of the spots | Mean of the wheel |
|---:|---:|---:|
| 1 | −0.15 | 4.00 |
| 10 | 0.73 | 2.20 |
| 100 | 0.91 | 1.12 |
| 1000 | 3.28 | 0.94 |

![Figure 6. The mean of the first n numbers. The wheel settles down at 1. The lantern is thrown off its way again and again by a single far spot.](figs/06-en.svg)

The wheel comes to rest, and the lantern does not. One can calculate it with the carousel: the mean of $n$ spots has exactly the same law as a single spot. A thousand nights at the lantern are no better than one glance. With the chance 1/2 the mean lies further than 1 from the middle, whether $n$ is 1 or a million. Whoever measures with such an instrument should measure once and go home.

## The road so far

![Figure 7. Which sums have a hill, and which have none.](figs/07-en.svg)

::: {.verse}
**The Lantern**

| It turned in the wind, and it threw on the wall
|     A spot that was here, and then there.
| We measured them all, and we divided them up,
|     And the mean was, well, anywhere.
|
| A thousand of others would settle and rest,
|     And their errors grow small in the night.
| But one that has gone for a hundred miles
|     Can carry them all out of sight.
:::

The bridge was still standing. The market master came back with a cart full of orders, because the Great Fair was in two days, and he had to say by the evening how many buns the baker needs for ten thousand guests and how many cups the tea tent needs. He had the hill, and he knew when he may trust it. But he knew the mean and the spread of his guests only from a hundred of them. How does one write an order from that?

## The mathematical secret

> **The central limit theorem.** Let $X_1,X_2,\dots$ be independent with the same law, with a finite mean $\mu$ and a finite variance $\sigma^2>0$. Then $\dfrac{S_n-n\mu}{\sigma\sqrt n}$ converges in distribution to the standard normal law. No moment generating function is needed. (Proof in P3, with $\psi(t)=\mathbb E\left[e^{itX}\right]$.)
>
> **Terms with different laws (Lindeberg).** Let $X_1,X_2,\dots$ be independent with means $\mu_k$ and variances $\sigma_k^2$, and let $s_n^2=\sigma_1^2+\dots+\sigma_n^2$. Suppose that for each $\varepsilon>0$ the jumps with $|X_k-\mu_k|>\varepsilon s_n$ bring together a share of the variance $s_n^2$ that tends to 0. Then
>
> $$\frac{S_n-(\mu_1+\dots+\mu_n)}{s_n}$$
>
> converges in distribution to the standard normal law. It is enough that all $|X_k-\mu_k|$ stay below one fixed number and that $s_n\to\infty$.
>
> **A law without a hill (Cauchy).** If $X_1,\dots,X_n$ are independent with the density $\dfrac1{\pi(1+x^2)}$, then the mean $\dfrac{S_n}n$ has the same density, for each $n$.

How to read the signs: $\psi$ (psi) is the mean place on the carousel, written as a complex number, and $e^{itX}$ is the place of the rider $X$. $s_n$ is the spread of the whole sum, and it is what we used for the cart. $\varepsilon$ (epsilon) is a small part of it, for example one hundredth: a jump counts as large if it is more than this part of the whole spread.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Terms with different laws may have a hill | Apples, lamps and fish on one scale | Real sums of errors, weights and costs |
| No single term may matter | A cow in the fog | Look for the largest share before using the hill |
| Doubling steps give a flat board | The donkey with 1, 2, 4, 8 | Many terms alone are not enough |
| The characteristic function exists for each law | Riders on a carousel | A theorem that needs only mean and variance |
| Without a variance there may be no hill | The lantern at the wall | Do not trust each mean |

## Think about it

1. A sack holds 100 nuts with a spread of 1 gram each and one melon with a spread of 50 grams. Which share of the variance does the melon have? May one use the hill for the sack?
2. The bridge is to creak for only one cart in 1000. How many kilograms must it hold? The area to the right of 3.09 under the hill is 0.001.
3. The box with the crank from 11.5 takes two copies, adds and divides by $\sqrt2$. A second box divides by 2. What does this second box do with the law of the lantern?

::: {.answers}
**Answers.** 1. The melon has the variance 2500 and the nuts have together 100, so its share is $2500/2600$, about 96 parts in 100. One may use the hill only if the melon itself has nearly this law. 2. $115+3.09\cdot2.70=123.3$ kilograms. 3. It gives the law back unchanged, because half of the sum of two spots is their mean, and the mean has the same law. The hill is not the only shape in the world that remains, but it is the only one with a finite variance.
:::

## History notes

**The witch and Cauchy.** The curve $1/(1+x^2)$ has been studied for about 300 years, and in its oldest form it bears the strange name "witch of Agnesi". Into the study of chance it was brought by Poisson, in a paper of 1824 on the means of observations. Cauchy took it up again in 1853, also in a paper on the means of observations, and it is his name that has remained. Paul Lévy wrote "la loi de Cauchy" in his book on probability of 1925. In English the name "Cauchy distribution" came into use in the 1930s.

*Source: J. Miller and others, Earliest Known Uses of Some of the Words of Mathematics, entry "Cauchy distribution", MacTutor, University of St Andrews.*
