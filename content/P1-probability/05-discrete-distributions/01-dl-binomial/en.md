---
title: How Often in Thirty Mornings?
form: 2
quote: "Our street is king quite often. It is just never on a day when there is cake in the house."
by: "The oldest inhabitant of Lantern Street"
---

The crown of this town hangs on a hook in the lot house, between an umbrella and last year's calendar. It is a size too large, so that it fits everybody equally badly. Nobody here is born a king. Each morning the clerk of the urn rolls up her sleeve, stirs a great brown urn, and takes out one wooden lot without looking. There are 500 lots in the urn, one for each person in the town. She reads the name aloud, puts the lot back, and hands over the crown. The person is king until the evening, and on the next morning it all begins again, with all 500 lots in the urn.

A king has only one duty, and he may pass it on. The street of the king bakes the crown cake for that day. It has three floors and has to feed the whole town.

Alice and Oliver were staying in Lantern Street, where ten people live. The street therefore has ten lots in the urn, and it also has a very small larder. At the beginning of a month, which in the lot house always has 30 mornings, the street has to order its flour. To have none in the house on a crown day would be a disgrace. To order for thirty cakes would be madness. The ten had been arguing since breakfast.

![Figure 1. The 500 lots in the urn. The ten orange ones belong to Lantern Street.](figs/01-en.svg)

Oliver settled it in his head. "Ten of 500 is one in fifty. Thirty mornings make thirty times one in fifty, and that is sixty in a hundred. So we have a chance of 60 per cent to get a crown this month." He bet the washing-up on it. His multiplication was right. Something else was not, and to find it we need a smaller urn.

## A teacup with three lots

The clerk of the urn never contradicts anybody before lunch. She only fetched a teacup and put three lots in it. One had a lantern on it, for Lantern Street, and the two others were for strangers. Then she drew four boxes in a row on a strip of paper, one for each morning. Stir, draw, make a mark if it is the lantern, put the lot back, and go to the next box.

First we say what can happen. On each morning there are three lots to choose from, so the four mornings can go in $3\cdot3\cdot3\cdot3=81$ ways. The lots feel the same, they are stirred each time, and nobody looks. So no way is favoured, and we give the same weight to all 81. This is an assumption about the cup, and it is the only one we make.

One such draw is called a **Bernoulli trial**. It has only two results. The one that we count is called a **success**, and the other is a **failure**. The words mean no more than that, and whoever has to bake the cake may see it differently. The chance of a success is called $p$. In the teacup, $p=\frac13$.

In how many of the 81 ways do we get two crowns? They can stand in different boxes, and there are six strips:

![Figure 2. The six strips with two crowns in four boxes. Each of them stands for four of the 81 ways.](figs/02-en.svg)

Take the first strip. A box with a crown can be filled in one way, by the lantern lot. A box without one can be filled in two ways. This gives $1\cdot1\cdot2\cdot2=4$ ways, and in the other strips the same factors stand in another order. So six strips have four ways each, and that makes 24.

| Crowns | Strips | Ways for each strip | Ways of the 81 |
|---:|---:|---:|---:|
| 0 | 1 | 16 | 16 |
| 1 | 4 | 8 | 32 |
| 2 | 6 | 4 | 24 |
| 3 | 4 | 2 | 8 |
| 4 | 1 | 1 | 1 |
| **Sum** | **16** | | **81** |

![Figure 3. The 81 ways, one square for each. They stand in a column with their number of crowns.](figs/03-en.svg)

The chance of two crowns is $\frac{24}{81}$, which is about $0.296$. We can also find it without counting ways. A crown has the chance $\frac13$ and an empty box has $\frac23$. The lot goes back and the cup is stirred, so the trials are **independent**: what came before does not change the chances of the next draw. For independent trials we may multiply. One strip with two crowns has the chance $(\frac13)^2(\frac23)^2=\frac4{81}$, and there are six of them.

This recipe works for each fixed number $n$ of independent trials with the same $p$. Mathematicians write $\binom nk$, read "$n$ choose $k$", for the number of strips of $n$ boxes with exactly $k$ crowns. If $X$ is the number of successes, then

$$\mathbb{P}(X=k)=\binom nk\,p^k(1-p)^{n-k}$$

The complete list of the values of $X$ with their chances is its **distribution**, or law. Such a law gives no orders. It only says how likely each value is. A law of this form is the **binomial distribution** $\operatorname{Bin}(n,p)$. The chances add up to 1, because each way has some number of crowns and is counted in exactly one line.

## Sixty per cent of what?

For Lantern Street $p=\frac{10}{500}=\frac1{50}$ and $n=30$. There is one strip without any crown, and it has the chance $(\frac{49}{50})^{30}\approx0.545$. The other lines come from the same formula. To see them as months, imagine 1000 months that are divided exactly as the chances say. No real calendar promises to be so tidy.

| Crowns in the month | Chance | Of 1000 months | Crowns in these months |
|---:|---:|---:|---:|
| 0 | 0.545 | 545 | 0 |
| 1 | 0.334 | 334 | 334 |
| 2 | 0.099 | 99 | 198 |
| 3 | 0.019 | 19 | 57 |
| 4 | 0.003 | 3 | 12 |
| 5 or more | 0.0003 | 0 | 0 |
| **Sum** | **1** | **1000** | **601** |

So 455 months of 1000 have a crown, and not 600. In more than half of the months the street gets nothing at all.

Where is Oliver's 60? Look at the last column. The thousand months have about 600 crowns, but some months take two or three of them, and what they take is missing elsewhere. Oliver had found $0.6$, and it is the **mean** number of crowns in a month. He took it for the chance of getting at least one. A second test shows the difference. In 100 mornings his method would give a chance of 200 per cent, while a mean of 2 crowns is perfectly healthy.

![Figure 4. The 601 crowns of the table fall into 455 months. The rest of the months stay empty.](figs/04-en.svg)

::: {.verse}
**Six Tenths of a Crown**

| They promised the street six tenths of a crown,
|     So the baker got out his rule,
| And he wondered which part of a crown would come down,
|     The rim or the points or the jewel.
|
| But a crown never comes to a street by the slice:
|     It is whole, or it isn't there.
| Most months bring us none, and a few bring it twice,
|     And six tenths is the average share.
:::

The mean needs no table. A single morning brings 1 crown with the chance $\frac1{50}$ and 0 crowns otherwise, so its mean is $\frac1{50}$. The mean of a sum is the sum of the means, as in Chapter 4, and so 30 mornings have the mean $30\cdot\frac1{50}=0.6$. In general the mean is $np$. This step does not even need independence, which is a great comfort when one has forgotten to stir.

## Up the stairs and down again

Why do the lines of the table shrink so fast? Go from no crown to one. The empty strip becomes 30 different strips, since the crown can stand in any box. But in each of them one factor $\frac{49}{50}$ has become $\frac1{50}$, so each has only $\frac1{49}$ of the old chance. Together that is the factor $\frac{30}{49}\approx0.61$, and $545\cdot0.61$ is about 334.

From one crown to two there are 29 free boxes. But each strip with two crowns is made twice in this way, once from each of its crowns, so the factor is $\frac{29}{2}\cdot\frac1{49}\approx0.30$. After $k$ crowns there are $30-k$ free boxes and each new strip is made $k+1$ times. The factor of the step is

$$\frac{30-k}{k+1}\cdot\frac1{49}$$

With each step the top gets smaller and the bottom gets larger, so the factor goes down all the time. As long as it is above 1 the bars grow, and after that they shrink. A binomial law can therefore climb to one highest place, and after that it only descends. If a factor is exactly 1, two neighbouring bars share the first place. For Lantern Street the first factor is already below 1. If half of the town belonged to one street, the $\frac1{49}$ would become 1, and the bars would climb up to 15 crowns.

![Figure 5. Three streets of different size and the same 30 mornings. One tenth of the lots means 50 lots, and one half means 250.](figs/05-en.svg)

## How far from the mean?

Chapter 4 measured how far a number usually lies from its mean by the variance and its root, the standard deviation. For one morning the variance is $p(1-p)$, and for independent mornings the variances add up to $np(1-p)$. For one month that is $30\cdot\frac1{50}\cdot\frac{49}{50}=0.588$, and the root is about $0.77$. With more mornings something curious happens:

| Mornings | Mean number of crowns | Standard deviation of the number | Standard deviation of the share |
|---:|---:|---:|---:|
| 30 | 0.6 | 0.77 | 0.0256 |
| 120 | 2.4 | 1.53 | 0.0128 |
| 3000 | 60 | 7.7 | 0.0026 |

The share is the number of crowns divided by the number of mornings, and its mean is always $\frac1{50}=0.02$. A hundred times as many mornings make the spread of the number ten times as large, because the root of 100 is 10. The spread of the share is then ten times smaller. So the street knows less and less about the number of its crowns, and more and more about its share.

![Figure 6. The band of one standard deviation on both sides of the mean, on the left for the number and on the right for the share.](figs/06-en.svg)

## What the urn must promise

The binomial law has asked for a fixed number of trials, the same chance each time, and independence. Each of these can be missing.

| We count | What is missing |
|---|---|
| Crowns of the street, but the lots stay outside | The chance changes with each draw: after one crown it is $\frac9{499}$ |
| Rainy mornings in a month | Rain today says something about tomorrow, so the trials are not independent |
| Mornings until the first crown | The number of trials is not fixed |

The urn of the lot house keeps all three promises. Lantern Street looked at the table once more. With flour for one cake it would be safe in $545+334=879$ of 1000 months, and with flour for two cakes in 978. It ordered for two.

That month brought no crown at all. The flour was not a mistake, because the street had bought it against a chance and not against a certainty, and there were pancakes for weeks. Oliver washed up. He would have been wise not to bet even in a month with three crowns.

## The road so far

![Figure 7. The steps of this tale, from one draw to the promises.](figs/07-en.svg)

::: {.verse}
**Strips**

| How many strips have two crowns on?
|     What does one of them weigh?
| Multiply these, and you have the part
|     Of months that go that way.
|
| How many crowns will the average be?
|     You need no strip at all.
| Add up the share of every day,
|     Though every share is small.
|
| But put the lot back when it's read,
|     And stir it, come what may,
| Or else the strips have other weights,
|     And all of this goes astray.
:::

Thirty mornings were fixed, and the crowns were counted. Oliver, with his arms in the water, thought it should be the other way round. He wanted one crown, his own, and he wished to count the mornings. How long does one have to wait to be king?

## The mathematical secret

> **Bernoulli trial.** A trial with two results. $X=1$ (success) has the chance $p$, and $X=0$ (failure) has the chance $1-p$. Then $\mathbb{E}[X]=p$ and $\operatorname{Var}(X)=p(1-p)$.
>
> **Binomial law.** Let $X$ be the number of successes in $n$ independent trials that all have the chance $p$. Then $X$ has the law $\operatorname{Bin}(n,p)$, and for $k=0,1,\dots,n$
>
> $$\mathbb{P}(X=k)=\binom nk p^k(1-p)^{n-k}$$
>
> **Mean and variance.** $\mathbb{E}[X]=np$ and $\operatorname{Var}(X)=np(1-p)$. The share $X/n$ has the mean $p$ and the standard deviation $\sqrt{p(1-p)/n}$.
>
> **One step.** For $0<p<1$ and $k<n$
>
> $$\frac{\mathbb{P}(X=k+1)}{\mathbb{P}(X=k)}=\frac{n-k}{k+1}\cdot\frac p{1-p}$$
>
> The law rises while this factor is above $1$ and falls when it is below $1$.

How to read the signs: $\mathbb{P}(X=k)$ is the chance that the number $X$ has the value $k$. The number $\binom nk$ says in how many ways one can choose $k$ of $n$ boxes, and it is $\frac{n!}{k!\,(n-k)!}$ with $n!=1\cdot2\cdots n$ and $0!=1$. The letter $\mathbb E$ stands for the mean, which is also called the expected value. Nobody has to expect it, and a month never has $0.6$ crowns.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Bernoulli trial | One lot is drawn, crown or no crown | Take a count apart into small pieces |
| Binomial law | Six strips, each with the same four ways | Count successes in a fixed number of trials |
| Mean $np$ | 600 crowns in 1000 months | Know what comes on average |
| Factor of a step | Stairs that go up once and down once | See where the most likely number is |
| Spread | The number strays more, the share strays less | Judge whether a count is odd |

## Think about it

1. In the teacup, what is the chance of at least one crown in four mornings? And what is the mean number of crowns?
2. The next street has 25 lots. What is its mean number of crowns in 30 mornings, and what is the chance of an empty month?
3. A box holds 100 tickets, and 20 of them win. Somebody takes five tickets out together. Is the number of winning tickets among them binomial?

::: {.answers}
**Answers.** 1. In 16 of the 81 ways there is no crown, so the chance is $\frac{65}{81}\approx0.80$. The mean is $4\cdot\frac13=\frac43$, and no chance can be that large. 2. Now $p=\frac{25}{500}=\frac1{20}$. The mean is $30\cdot\frac1{20}=1.5$, and the chance of an empty month is $(\frac{19}{20})^{30}\approx0.215$. 3. No. The five tickets are taken out together and none goes back, so each ticket changes the box for the others. The mean is still $5\cdot\frac{20}{100}=1$. Tale 5.3 is about such draws.
:::

## History notes

**Newton and the dice of Mr. Pepys.** In November 1693 Samuel Pepys asked Isaac Newton about a bet. What is the most likely: at least one six with 6 dice, at least two with 12 dice, or at least three with 18 dice? The mean number of sixes is just 1, 2 and 3. Pepys believed in the third. Newton calculated about $0.665$ for the first and $0.619$ for the second, and said that the third would be still less. It is about $0.597$. The historian Stephen Stigler has shown that Newton's counting was correct, while the short reason that he gave beside it does not hold.

*Source: S. M. Stigler, "Isaac Newton as a Probabilist", Statistical Science 21 (2006), 400 to 403.*

**A book that came eight years late.** The name of the trial with two results comes from Jacob Bernoulli of Basel. His book on chance, *Ars Conjectandi*, "The Art of Conjecture", was printed in 1713, eight years after his death. It was not finished when he died. It looks at many games and asks what a player should expect to win, and it also asks what a probability really is. One answer in it is a measurable degree of certainty.

*Source: MacTutor History of Mathematics Archive, "Jacob (Jacques) Bernoulli".*
