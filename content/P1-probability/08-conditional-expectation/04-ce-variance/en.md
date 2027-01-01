---
title: Between the Soils and inside Them
form: 2
quote: "He looked at me, then at my neighbour, then at the saw, and I stood as straight as I could."
by: "The third tree on the loam"
---

The gardener stood in his orchard with a rake in one hand and a saw in the other. Every tree should give the same number of baskets, he said, then nobody in the hotel would have to envy anybody. With the rake he could bring earth from the wall to the sand and from the sand to the wall, until all three soils were one. With the saw he could go from tree to tree, cut back the strong ones and nurse the weak ones. There was time for one of the two before the summer. "Both!", said Oliver, who did not have to do it.

A tree on the sand gives $1$ basket and another one on the loam gives $9$. Is it the soils that differ so much, or the trees on the same soil? Before the gardener puts one of his tools away, he would like to know what each of them can do.

![Figure 1. Two ways to a more even orchard. The rake works on the soils, the saw on the single trees.](figs/01-en.svg)

## One number for "uneven"

In Chapter 4 the variance measured how far a random number lies from its mean. One takes the distances, squares them, and takes the mean of the squares. For the twenty trees with the mean $4$ the squares add up to $110$ (a table below shows them for each soil), and $110/20=5.5$. This is the variance of the baskets of a drawn tree.

Look at one tree, the best on the loam, with $9$ baskets. It lies $5$ above the mean of all. This way can be walked in two steps. From $4$ one goes to the mean of the loam, $7$, and from there to the tree. So $5=3+2$.

![Figure 2. The way to the tree with nine baskets. The first step belongs to the soil, the second to the tree itself.](figs/02-en.svg)

The first step is the same for all trees on the loam. The rake would take it away. The second step is the tree's own, and there the saw would help. Steps simply add up, if a step up counts plus and a step down counts minus. For the tree with $4$ baskets on the sand the steps are $-2$ and $+2$, and together they are $0$. Oliver now wanted to do the same with the squares, and that went wrong at once: $5^2=25$, but $3^2+2^2=13$. A piece of $12$ is missing.

## Where the missing piece goes

From school we know $(3+2)^2=3^2+2^2+2\cdot3\cdot2$. The missing piece is the cross product $2\cdot3\cdot2=12$. Alice took all five trees on the loam at once. The first step is $3$ each time. The second steps are $-2$, $-1$, $0$, $1$ and $2$.

![Figure 3. Inside the loam two trees lie below the mean and two above. The steps cancel.](figs/03-en.svg)

The cross products are $-12$, $-6$, $0$, $6$ and $12$, and their sum is $0$. That is no luck. The mean is the balance point, so the second steps of the five trees add up to $0$. Each of them is multiplied by the same number, $2\cdot3$, and so the products add up to $0$ too. It happens on each soil. For the single tree with nine baskets the squares did not add up. For the whole soil they do.

| Soil | Squares from the mean of all, 4 | Between: trees times (first step)² | Inside: squares from the soil's own mean |
|---|---:|---:|---:|
| sand | 46 | 10 · 4 = 40 | 6 |
| clay | 9 | 5 · 1 = 5 | 4 |
| loam | 55 | 5 · 9 = 45 | 10 |
| together | 110 | 90 | 20 |

In each line the first number is the sum of the other two. Divided by the twenty trees, the last line says

$$5.5=4.5+1$$

![Figure 4. The sums of the squares, cut into two parts. Most of it lies between the soils.](figs/04-en.svg)

Both parts are known to us. The $4.5$ comes from an orchard in which each tree carries the number of the weaver's card, $2$, $5$ or $7$. It is the variance of the best guess, $\operatorname{Var}(E[Y\mid X])$. The $1$ comes from the spread that is left when the soil is known. For each soil it is a variance of its own, taken round the soil's own mean. This is called the **conditional variance**. For sand it is $6/10=0.6$, for clay $4/5=0.8$ and for loam $10/5=2$. Its mean, with the chances of the soils, is $\tfrac12\cdot0.6+\tfrac14\cdot0.8+\tfrac14\cdot2=1$.

$$\operatorname{Var}(Y)=\operatorname{Var}(E[Y\mid X])+E[\operatorname{Var}(Y\mid X)]$$

The first part is the variance **between** the groups, the second the mean of the variances **inside** them.

## The rake wins

Now the tools can be compared. If all three soils had the mean $4$ and the trees kept only their own steps, the variance would fall from $5.5$ to $1$. If the saw made all trees of the same soil alike and the soils stayed as they are, it would fall to $4.5$. The gardener leaned the saw against the shed.

![Figure 5. The orchard now, after the rake, and after the saw. Each dot is a tree, yellow on sand, red on clay and brown on loam. The numbers beside the rows are the variances.](figs/05-en.svg)

It is a pretty calculation, and it holds only as far as the rake does what we have assumed. Of the variance, $4.5/5.5$ or about $82$ percent lies between the soils. That is a statement about groups. It does not say that the earth is the reason. The loam lies along the wall, and the wall keeps the wind away. If the trees there owe their apples to the wall, the gardener may push his wheelbarrow for a month and change nothing.

Oliver wanted to say the result in baskets instead of squared baskets, and took the roots. The standard deviation of all is $\sqrt{5.5}\approx2.35$. Between the soils it is $\sqrt{4.5}\approx2.12$ and for the inside part it is $\sqrt1=1$. But $2.12+1$ is $3.12$. The cross products cancel for squares, and after the roots are taken nothing cancels any more. So one adds variances and takes the root at the very end.

## What is a word worth?

There is another way to read the same line. Before the gardener says anything, the best guess is $4$, and the mean square of the miss is $5.5$. After the word one guesses the number on the card, and the mean square of the miss is $1$. The word "sand", "clay" or "loam" is worth $4.5$ to Oliver, on average.

This also shows the two ends. If the card says the same number for each group, like the card of the pears, the part between is $0$ and the word is worth nothing for the guess. If the word tells the number of baskets itself, then nothing is left inside, and the whole variance lies between.

So one might think that each word makes a guess more certain. In the orchard next door stand eighteen young trees with $5$ baskets each and two old ones, one with $0$ and one with $10$. The mean is $5$, and the variance is $(25+25)/20=2.5$. Now somebody says "it is an old tree".

![Figure 6. Eighteen trees that one can rely on, and two that one cannot.](figs/06-en.svg)

| What is known | Best guess | Variance after the word |
|---|---:|---:|
| nothing | 5 | 2.5 |
| "young" | 5 | 0 |
| "old" | 5 | 25 |

The word "old" has made the variance ten times as large. Whoever hears it knows more and is less sure of the number. The rule has not been broken. The mean of the last two lines, with the chances $18/20$ and $2/20$, is $0+2.5=2.5$, and the part between is $0$. Since a variance is never below $0$, the rule promises that on average the spread is not larger after the word. About a single word it says nothing.

The same division is used when one compares schools. Suppose the marks in a country have the variance $100$, and of this $10$ lies between the schools and $90$ inside them. (The numbers are invented.) Then the standard deviation of a child's mark is $10$ if one knows nothing. If all schools have about the same spread, it is still about $9.5$ inside each of them, the root of $90$. Two children from the same school may differ nearly as much as two children from anywhere. The schools may well be different, but the name of the school says little about a single child.

## The road so far

![Figure 7. The way from uneven trees to the worth of a word.](figs/07-en.svg)

::: {.verse}
**Rake or Saw**

| From four to nine, the way is five:
| Go three, and at the soil arrive.
| Go two, and there the tree will stand
| With nine full baskets close at hand.
|
| But square the steps, and you will find
| That twelve has somehow stayed behind.
| Ask all five trees upon the loam,
| And plus and minus send it home.
|
| The rake wipes out the soil's own share,
| The saw the steps of each tree there.
| Add up the squares, then take the root.
| The other way will bear no fruit.
:::

The gardener was still looking for his wheelbarrow when a man in a hat stopped at the gate. He bought fruit in the whole valley and wanted to know now what each tree would give in autumn. He would pay for the forecast, he said, but he would take something off for each mistake, and for a large one much more than for a small one. He had already seen the weaver's card. "Why should I believe that there is no better one?"

## The mathematical secret

> **Conditional variance.** Let $E[Y^2]<\infty$ and $g(X)=E[Y\mid X]$. Then
> $$\operatorname{Var}(Y\mid X)=E\bigl[(Y-g(X))^2\mid X\bigr]$$
>
> **Law of total variance.**
> $$\operatorname{Var}(Y)=\operatorname{Var}(E[Y\mid X])+E[\operatorname{Var}(Y\mid X)]$$
> So $E[\operatorname{Var}(Y\mid X)]\le\operatorname{Var}(Y)$. For a single value $x$ the number $\operatorname{Var}(Y\mid X=x)$ can be larger than $\operatorname{Var}(Y)$.

The right side of the first formula says: in each group take the mean of the squares round the group's own mean. Like the best guess, the conditional variance is a random variable, with the values $0.6$, $0.8$ and $2$ in our orchard. The reason for the law is the one of the text. Let $\mu=E[Y]$. One writes $Y-\mu=(g(X)-\mu)+(Y-g(X))$ and squares. In each group $g(X)-\mu$ is a known number and may be taken out, and the mean of $Y-g(X)$ is $0$ there. So the cross product has the mean $0$. This needs only that $Y^2$ has a finite mean, and it holds for densities too.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two steps | From 4 to 7, from 7 to 9 | To the group, then to the single case |
| Cross products | Five trees that cancel round the 7 | Why squares add up for a whole group |
| Between | The variance of the numbers on the card | What the groups differ by |
| Inside | The mean of 0.6, 0.8 and 2 with their chances | What is left when the group is known |
| Roots | 2.12 and 1 are not 2.35 | Add variances, take the root at the end |
| "It is an old tree" | Eighteen fives, a 0 and a 10 | A word helps on average, not each time |

## Think about it

1. Two dogs weigh $10$ and $12$ kilograms, two cats $2$ and $4$. One of the four animals is drawn. Work out the variance of its weight, the part between the kinds and the part inside them.
2. In a class each child has either $3$ or $5$ pencils, and boys and girls have the same mean. How large is the part between boys and girls?
3. A farmer says: "$82$ percent of the variance lies between my soils, so $82$ percent of my apples come from the soil." What is wrong with that?

::: {.answers}
**Answers.** 1. The mean of all is $7$, and the squares $9$, $25$, $25$ and $9$ add up to $68$, so the variance is $17$. The kinds have the means $11$ and $3$, each $4$ away from $7$, so the part between is $16$. Inside each kind both animals lie $1$ from their mean, so the part inside is $1$. 2. It is $0$. All of the variance is inside. 3. The $82$ percent are a share of the variance, of the mean square distance from the mean. They do not count apples. And even for the differences they do not name a reason, since the soils may also differ in wind, water and care.
:::

## History notes

**Between and inside, as a trade.** In 1919 Ronald Fisher was offered two posts at the same time. One was at the Galton laboratory in London, the other at the agricultural station in Rothamsted. He went to the fields. There he studied how one should plan experiments with plants, and he worked out the analysis of variance. It cuts the spread of a harvest into parts, one for the manure, one for the place in the field, and one for what is left inside the plots. Because equally treated plots also differ, one can compare the parts and judge whether the manure did anything. His book of 1925, Statistical Methods for Research Workers, carried the method into laboratories of all kinds.

*Source: MacTutor History of Mathematics Archive, "Ronald Aylmer Fisher".*
