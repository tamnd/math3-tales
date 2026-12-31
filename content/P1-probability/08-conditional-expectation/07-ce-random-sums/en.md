---
title: Nobody Knows How Many Baskets
form: 2
quote: "They have calculated my strength for one apple tree, and she is already looking at the jars of plums."
by: "The shelf in the cook's cellar"
---

The cook wanted a shelf with one board for each tree. Until the guests leave, the harvest of a drawn tree is to stand on its board. She had asked how strong a board must be, and nobody could tell her. How many baskets a tree gives depends on the tag. And the weight is uncertain too. The weaver's new baskets are only for picking. In the cellar the apples are poured into the cook's old ones, and of these there are two kinds. A full one made of wicker weighs $17$ kilograms, a full one with iron hoops weighs $23$, although the same amount of apples goes in. Alice always takes wicker and Oliver always takes iron, because he thinks it looks more like work. Before each basket they toss a coin to see who fills it.

![Figure 1. One board, an unknown number of baskets, and for each of them an unknown weight.](figs/01-en.svg)

So chance decides twice, about how many and about how heavy. What can one say about the sum?

## Four times twenty

A basket weighs $17$ or $23$ kilograms, each with the chance $1/2$, and its mean is $20$. A tree gives $4$ baskets on average. Oliver multiplies and gets $80$. But when the apples were sold in the third tale, this kind of multiplying went wrong. The mean price and the mean number gave $18$, and the right answer was $14.5$. There the trees with few baskets had the high price. The price was tied to the number.

Here a coin decides about each basket, and it knows nothing of the tree. If the number is known, say $6$, the mean weight is $6\cdot20=120$. The mean of a sum is the sum of the means, as we know from Chapter 4. Alice sorted the twenty trees by the number of their baskets.

| Baskets | 1 | 2 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Trees | 2 | 7 | 3 | 2 | 3 | 1 | 1 | 1 |
| Mean weight in kg | 20 | 40 | 80 | 100 | 120 | 140 | 160 | 180 |

![Figure 2. For each number of baskets the dots show the possible weights, and the blue line shows their mean. All the blue lines lie on one straight line.](figs/02-en.svg)

Let $N$ be the number of baskets and $S$ the weight on the board. The card for $S$ says $E[S\mid N]=20N$. By the tower rule the mean of the card is the mean of $S$, and so

$$E[S]=E[20N]=20\cdot4=80$$

Oliver was right. The reason is that the weight of a basket does not depend on how many there are.

## Where does the spread come from?

May the board be made for $80$ kilograms? The harvest may lie above the mean. Oliver was afraid of the iron baskets. Let us see what they do. If a tree always gave exactly four baskets, each would have the variance $9$, because $17$ and $23$ both lie $3$ from $20$. The coins are independent, so the variances add up to $4\cdot9=36$. The standard deviation is $6$ kilograms, and even four iron baskets weigh only $92$.

But the number changes too, and the fourth tale can deal with that. The variance is the mean of the variances inside the groups plus the variance of the means. A group is now all trees with the same number $N$. Inside it the variance is $9N$, and its mean is $20N$.

$$\operatorname{Var}(S)=E[9N]+\operatorname{Var}(20N)=9\cdot4+20^2\cdot5.5=36+2200$$

The $5.5$ is the variance of the baskets of a drawn tree, which we know, and in the variance the factor $20$ is squared.

| What changes? | Variance | Standard deviation in kg |
|---|---:|---:|
| only the weights, always four baskets | 36 | 6 |
| only the number, each basket 20 kg | 2200 | 46.9 |
| both | 2236 | 47.3 |

![Figure 3. The weight on the board in three cases. The iron baskets change the picture only a little, the number of baskets changes it a lot. The scale of the last row is stretched.](figs/03-en.svg)

For the spread the iron hoops hardly matter. The uncertainty comes from the tree. A board for $100$ kilograms would be enough for four baskets of any kind, but six of the twenty trees give six baskets or more, and six baskets already weigh at least $6\cdot17=102$. If the cook wants to be on the safe side with each tree of the book, she must count on nine baskets, and all of them may be iron. Here the hoops do count, for that makes $9\cdot23=207$ kilograms instead of $180$. She had the board made for that.

An insurance company calculates in the same way. It knows neither how many claims will come next year nor how large each will be. If nothing ties the sizes to the number, two means are enough for the mean of the total, and for its variance one needs the two variances as well. After a big storm that is no longer true. Then there are many claims, and at the same time large ones.

## When the baskets decide

In the evening some more baskets were filled from the heap of windfalls in the yard, and now there was another rule. After an iron basket Oliver has to sit down. So they stop as soon as he has filled one, and in any case after three baskets.

![Figure 4. The four rows that are possible under this rule. The coin decides about each basket.](figs/04-en.svg)

Now the number depends on the weights. The means are easy to get from the four rows. The number is $\tfrac12\cdot1+\tfrac14\cdot2+\tfrac18\cdot3+\tfrac18\cdot3=1.75$ on average. Is the weight on average $20\cdot1.75=35$, or more, or less? Guess before you read on. With the chance $7/8$ the last basket is an iron one.

Oliver was sure that it had to be more. The four rows say

$$\tfrac12\cdot23+\tfrac14\cdot40+\tfrac18\cdot57+\tfrac18\cdot51=35$$

It is exactly $20$ for each basket. The long rows have the iron one at their end, but to become long they first need wicker. To see the reason one should count basket by basket. The first is filled in any case. The second is filled if the first was wicker, with the chance $1/2$, and the third with the chance $1/4$. When it is decided that a basket will be filled, its own coin has not been tossed yet. So each basket that is filled has the mean $20$. Altogether that is $20\cdot(1+\tfrac12+\tfrac14)=20\cdot1.75$.

## Peeking at the coin

On the second evening Oliver grew clever. He tossed the coin first, and if it was his turn, he was tired before the iron basket.

![Figure 5. The rule that looks first. No iron basket is filled, and on half of the evenings no basket at all.](figs/05-en.svg)

| Rule | Mean number | 20 times that | Mean weight |
|---|---:|---:|---:|
| stop after the first iron basket | 1.75 | 35 | 35 |
| stop before the first iron basket | 0.875 | 17.5 | 14.875 |

The second row comes from $\tfrac14\cdot17+\tfrac18\cdot34+\tfrac18\cdot51=14.875$. Now $20$ times the number is wrong, for each basket that is filled weighs $17$.

What is the difference between the two rules? Two wicker baskets are full. Will there be a third one? With the first rule the answer is already yes. With the second rule one must toss the third coin before one can answer, and that is peeking. In the words of the sixth tale, "Will the third basket be filled?" must be a question that can be answered from the first two baskets.

## A rule that needs patience

The next evening Alice wanted more than $20$ per basket, and without peeking. Her rule was to go on until the total is exactly three kilograms more than $20$ times the number of baskets. If the first basket is iron, the total is $23=20+3$, and she stops at once. If it is wicker, she has $17$ and needs luck. With two iron ones after it she comes to $17+23+23=63=3\cdot20+3$ and may stop.

That she can stop some day, with the chance $1$, we take on trust. Then the total is always $20N+3$, and its mean is $20\cdot E[N]+3$. But counted basket by basket it ought to be $20\cdot E[N]$. For a finite number $E[N]$ both cannot be true. So for this rule the mean number of baskets is infinite. On most evenings she is done soon, but some evenings are so long that no finite mean is enough for them. So one more condition is needed for "20 per basket": the mean number must be finite.

## The road so far

![Figure 6. The harvest of two guests. Two baskets are missing on one side, and on the other side two are left over.](figs/06-en.svg)

On the day of the harvest the gardener read out the tags. Alice's tree was the one beside the well. It gave four baskets of apples, and at the weaver's she had two baskets waiting. Oliver's tree stood at the end of the wall and gave five. For him seven baskets had been woven. Both had ordered what the card said, and both had missed by two. Oliver looked at his two empty baskets, looked at Alice's two heaps in the grass, and carried the baskets over to her.

![Figure 7. From two unknown numbers to the harvest.](figs/07-en.svg)

::: {.verse}
**The Cellar Board**

| How many come? The tag must say.
| How heavy each? A penny's play.
| And yet the mean is quickly found:
| It's eighty, hooped or wicker-bound.
|
| The hoops can shift it six or so,
| The tree decides how far we go.
| So build for nine and not for four,
| Two hundred kilograms and more.
|
| And if you stop when one is done,
| The mean stays twenty, one by one.
| But if you peek before you fill,
| The twenty tumbles down the hill.
:::

The cook praised the board and then asked for something that nobody had ready. For picture 3 Alice had collected fifty different weights and the chance of each. "And if I hang up a second board?" asked the cook. "Is there no shorter way to get all the chances of a sum?"

## The mathematical secret

> **Sum with a random number of terms.** Let $W_1,W_2,\dots$ be independent, all with the same distribution, with the mean $\mu$ and the finite variance $\sigma^2$. Let $N$ take the values $0,1,2,\dots$, be independent of the $W_i$ and have $E[N^2]<\infty$. For $S=W_1+\dots+W_N$
> $$\begin{aligned}E[S]&=\mu\,E[N]\\ \operatorname{Var}(S)&=\sigma^2E[N]+\mu^2\operatorname{Var}(N)\end{aligned}$$
>
> **Wald's identity.** The first line also holds if $N$ depends on the $W_i$, as long as $E[N]<\infty$ and for each $i$ the question "$N\ge i$?" can be answered from $W_1,\dots,W_{i-1}$.

Here $\mu$ and $\sigma^2$ are read mu and sigma squared. In the cellar $W_i$ is the weight of the basket with the number $i$, with $\mu=20$ and $\sigma^2=9$. If $N=0$, the sum is $0$. For the first part one takes the tower rule and the variance formula with $E[S\mid N]=\mu N$ and $\operatorname{Var}(S\mid N)=\sigma^2N$.

For Wald's identity one counts basket by basket, as in the tale. "$N\ge i$" says that basket $i$ is filled. Take $W_i$ times $1$ if it is filled, and times $0$ if not. All these terms together make $S$. Whether basket $i$ is filled is known before its own coin is tossed. So the factor is independent of $W_i$, and the term has the mean $\mu P(N\ge i)$. The chances $P(N\ge1)$, $P(N\ge2)$ and so on add up to $E[N]$ (Chapter 4), as $1+\tfrac12+\tfrac14=1.75$ did above. There may be infinitely many terms, and their means may safely be added if $E[N]<\infty$.

The variance formula does not hold for such rules. For the rule with the iron basket the four rows give the variance $170.75$, and the formula would give $290.75$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| First the number | Twenty trees sorted by their baskets | $E[S\mid N]=20N$ |
| Mean of the sum | 4 times 20 | Works if the weights do not depend on the number |
| Two spreads | 36 and 2200 | See where the uncertainty comes from |
| Stop after iron | Four rows, 1.75 and 35 | The number may depend on what is already there |
| Peeking | Tired before the iron basket | When $20$ per basket is wrong |
| Finite mean | Stop at $20N+3$ | A condition that one forgets easily |

## Think about it

1. You throw a die, and then as many dice as it shows. What are the mean and the standard deviation of the sum of the second throw? The variance of one die is $35/12$.
2. In a village the number of children in a family has the mean $2$, and each child is a girl with the chance $1/2$, independent of all else. How many girls does a family have on average? In the next village each family stops after its first girl. How many children does a family have there on average?
3. Oliver proposes a rule: "We fill three baskets, and if the last one is iron, we put it back." Does $20$ per basket hold for what stays on the board?

::: {.answers}
**Answers.** 1. The mean is $3.5\cdot3.5=12.25$. The variance is $\tfrac{35}{12}\cdot3.5+3.5^2\cdot\tfrac{35}{12}=\tfrac{735}{16}\approx45.9$, and the standard deviation is about $6.8$. 2. In the first village it is $\tfrac12\cdot2=1$ girl. In the next one each family ends up with exactly one girl. The rule does not peek, and so $1=\tfrac12E[N]$. A family there has $2$ children on average, if nobody stops earlier and the mean is finite. 3. No. Whether the third basket stays depends on its own coin. On the board there are $2$ or $3$ baskets, on average $2.5$, and the weight is $40+\tfrac12\cdot17=48.5$ on average instead of $50$.
:::

## History notes

**Stop when you know enough.** During the Second World War factories wanted to test their goods with fewer samples. Up to then one usually fixed the number of samples beforehand. Abraham Wald, a mathematician from Kolozsvár, today Cluj in Romania, who had come to the United States, worked out tests in which one decides after each piece whether to stop or go on. The number of samples is then random and depends on what one has seen, like the baskets after an iron one. For this he needed the mean of a sum with such a number of terms. In 1950 India invited him to lecture on statistics. He and his wife died there in a plane crash.

*Source: MacTutor History of Mathematics Archive, "Abraham Wald"; Encyclopedia of Mathematics, "Wald identity".*
