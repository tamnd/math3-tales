---
title: Tall Fathers, Less Tall Sons
form: 2
quote: "They stand very straight when they are measured. On the way out each of them is a little shorter."
by: "A door post with pencil marks"
---

"A hundred and eighty-nine," said the kite maker, and made a pencil mark on the door post. The man who stood there was a ship's cook, and the kite was not for him. His son was at sea and would come home on Monday. By then a kite should hang ready for him, exactly as high as he is, as all her kites for customers are. How high that is, the father could not say. "Tall," he said, and held his hand somewhere in the air.

The spar had to be cut today. "189," said Oliver. "Tall father, tall son." He bet a week of washing-up on it.

What would you have cut?

![Figure 1. The father is 189 centimetres tall. The height of the kite for his son is still open.](figs/01-en.svg)

## A thousand pairs

One son proves little, so they agreed first what should count. In the drawer lay a list of a thousand pairs, each a father and his grown son, who had come to be measured in the last forty years. They would look up the fathers who were about as tall as the cook, and the mean height of their sons should decide the bet.

Call the height of the father $X$ and the height of the son $Y$, in centimetres. Each pair is one point. In this list both heights have the mean 175 and the standard deviation 7, and their correlation, the number of the fifth tale that says how much two things go up together, is $\rho=0.5$. (The list is made for this tale.) The points form a cloud like an egg that lies at a slant.

| Fathers from ... to | Pairs | Mean height of these sons |
|---|---:|---:|
| 159 to 163 | 33 | 168.0 |
| 166 to 170 | 138 | 171.8 |
| 173 to 177 | 243 | 174.7 |
| 180 to 184 | 142 | 178.2 |
| 187 to 191 | 34 | 182.1 |

Oliver read the last line twice and went to look for an apron.

The fathers of the last line are about 14 centimetres above the mean, their sons only about 7. In the first line the fathers are 14 below, the sons 7. The sons of tall fathers are tall, but on the average only half as far from the middle. Of the cook's son one should therefore expect about 182.

So the best line through this cloud goes through the point of the means, and it rises by half a centimetre for each centimetre of the father. It is called the **regression line**, and we read its name as "the line that goes back", back towards the mean.

![Figure 2. The thousand pairs. In the strip of the fathers from 187 to 191 the middle of the sons lies on the lower line.](figs/02-en.svg)

## Why not along the egg?

Oliver had not guessed blindly. His line, son as tall as father, is the long axis of the egg, and it looks like the right one. But the question about the cook asks for an upright strip of the cloud. In the strip at 189, 31 of the 34 points lie below Oliver's line. Each upright strip cuts a piece out of the egg, and the mean of the sons is in the middle of that piece. Further to the right the pieces get shorter. The last one is a single point, where the edge of the egg is upright, and so the best line has to go through it.

One can also compute it. Count both heights from the mean, in units of the standard deviation: the cook has $x=2$. Now $X$ and $Y$ have the mean 0 and the variance 1, and their covariance is $\rho$. Now compare all rules of this kind: take the father's number times $t$. Oliver's rule is $t=1$, and whoever does not ask the father at all has $t=0$. The mean of the squared error is, as in the fifth tale,

$$\begin{aligned}E[(tX-Y)^2]&=t^2-2\rho t+1\\&=(t-\rho)^2+1-\rho^2.\end{aligned}$$

A square is never negative. So the error is smallest for $t=\rho$, and one needs only the correlation for it. The cloud need not look like an egg. Times 49 it is in square centimetres:

| Rule | For the cook's son | Mean squared error | Its root |
|---|---:|---:|---:|
| as tall as the father | 189 | 49 | 7.0 cm |
| always 175 | 175 | 49 | 7.0 cm |
| half as far from 175 | 182 | 36.75 | 6.1 cm |

On this list Oliver's rule is no better than not asking the father at all.

![Figure 3. The mean squared error for each slope t, in units of the variance. It is smallest at 0.5.](figs/03-en.svg)

## Where the egg comes from

"Does the son get half of the father, then?" asked Alice. The list cannot say how people grow. But there is a recipe that makes such lists, whatever the true cause may be. Draw two independent standard normal numbers $Z_1$ and $Z_2$. Write $X=Z_1$ in the column of the fathers, and in the column of the sons

$$Y=\rho\,Z_1+\sqrt{1-\rho^2}\,Z_2.$$

The first part comes from the number of the father, the second part is new. The variance is $\rho^2+(1-\rho^2)=1$, so the sons are spread as widely as the fathers. For the cook it gives $1+0.87\,Z_2$: in centimetres a hill round 182 with the standard deviation $6.1$.

Now the factor of the last tale does its work. Write $s$ for $\sqrt{1-\rho^2}$. The recipe goes from $(z_1,z_2)$ to $x=z_1$, $y=\rho z_1+sz_2$. In each upright strip it presses the heights together to $s$ times their length, and then it moves the strip up or down, which changes no area. So all areas become $s$ times as large, and the thickness is divided by $s$. (The matrix of this step has the determinant $s$.) The round cloud had the thickness $\frac1{2\pi}e^{-(z_1^2+z_2^2)/2}$. With $z_2=\frac{y-\rho x}s$ the sum of the squares becomes

$$x^2+\frac{(y-\rho x)^2}{s^2}=\frac{x^2-2\rho xy+y^2}{s^2},$$

because $s^2x^2+\rho^2x^2=x^2$. The cloud with this thickness follows the **bivariate normal law**. Its lines of equal thickness are ellipses, and for $\rho>0$ their long axis is the line $y=x$.

For $\rho=0$ the thickness is a product of a part with $x$ and a part with $y$. So in this law covariance 0 is enough for independence.

![Figure 4. An ellipse of equal thickness. Oliver's line is its long axis, the best line goes through the points furthest to the right and to the left.](figs/04-en.svg)

## A debt from the fourth tale

There we took on trust that the sum of two independent normal numbers is normal again. The formula of the cloud shows it. One may change $x$ and $y$ in it, and it stays the same. So $Y$ has the same law as $X$, and $Y$ is normal.

Take now two independent normal winds with the mean 0 and the standard deviations 3 and 4. Their sum has the variance $9+16=25$. Divided by 5 it is $0.6\,Z_1+0.8\,Z_2$, and this is the son in the recipe with $\rho=0.6$, because $0.6^2+0.8^2=1$. So the sum is 5 times a standard normal number. For other standard deviations one divides in the same way by the root of the sum of the variances.

## Read it from the sons

"Then the tall families die out," said Alice, "and in a hundred years everybody is 175."

The kite maker turned the list round. There were 35 sons between 187 and 191, and the mean height of their fathers was $182.4$. Tall sons have less tall fathers too. And above 189 there were 22 fathers and 21 sons. So the tall do not die out. Of these 21 sons, 16 have a father who does not reach 189. Fathers of the middle heights seldom have such a son, but there are so many of them.

::: {.verse}
**The Door Post**

| The father's mark is high, my son,
|     And yours is lower down.
| The next in line may pass us both,
|     The tallest in the town.
|
| So cut the spar at half the way,
|     It is the wisest guess.
| Then let him stand against the post:
|     It may be more, or less.
:::

How often is a son taller than his father? The difference $Y-X$ is made of $Z_1$ and $Z_2$ too, so it is normal, with the mean 0. The covariance is $0.5\cdot7\cdot7=24.5$, and the variance is $49+49-2\cdot24.5=49$. So the son is taller with the chance $\frac12$, and more than 7 centimetres taller with the chance $0.16$, because 7 is one standard deviation, and that much of the normal hill lies further out. In the list it is 494 and 161 of a thousand. The cook's son is another matter. To pass 189 he must lie 7 centimetres above 182, and that is $1.15$ of his standard deviations. A table of the normal law gives the chance $0.12$ for this.

## Two hills and no egg

May one always draw an egg if both heights at the edges are normal? Let a kite drift by a normal number $X$ to the right. For a second kite a coin decides whether it does the same or the opposite, so $Y=X$ or $Y=-X$. The hill is symmetric, so $Y$ is normal too, and the covariance is 0. Yet the cloud is a cross. Whoever knows $X$ knows $Y$ up to the sign, and $X+Y$ is 0 in half of all cases. So here too the inside of the table is not known from its edges.

![Figure 5. The drift of two kites with a coin. Both edges are normal, the covariance is 0, and the cloud is a cross.](figs/05-en.svg)

## The road so far

![Figure 6. From a father to a cloud.](figs/06-en.svg)

On Monday the cook's son came up the stairs, and the pencil mark was at 184. The kite had been cut at 182. He flew it over the harbour until evening and did not mention the two centimetres. Had he been 189, Oliver's spar would have fitted that day, and the washing-up would still have been his.

After supper three things lay on the round table: the straw from the broom, two strips of paper, and 36 cards for a new game of the kite maker's. What can one find out with them in a kitchen?

## The mathematical secret

> **The best line:** let $X$ and $Y$ have the mean 0, the variance 1 and the correlation $\rho$. Then for each number $t$
>
> $$E[(tX-Y)^2]=(t-\rho)^2+1-\rho^2,$$
>
> and this is smallest exactly for $t=\rho$.
>
> **Bivariate normal law:** let $-1<\rho<1$, and let $Z_1$ and $Z_2$ be independent and standard normal. The pair $X=Z_1$, $Y=\rho Z_1+\sqrt{1-\rho^2}\,Z_2$ has the density
>
> $$f(x,y)=\frac1{2\pi\sqrt{1-\rho^2}}\exp\Bigl(-\frac{x^2-2\rho xy+y^2}{2(1-\rho^2)}\Bigr).$$
>
> $X$ and $Y$ are standard normal, their correlation is $\rho$, and they are independent if and only if $\rho=0$. If $a$ and $b$ are not both 0, then $aX+bY$ is normal with the mean 0 and the variance $a^2+2ab\rho+b^2$.

We read $\exp(u)$ as "e to the power u". For other means and standard deviations one takes $\mu_1+\sigma_1X$ and $\mu_2+\sigma_2Y$, where $\mu$ ("mu") is the mean and $\sigma$ ("sigma") the standard deviation. The best line then has the slope $\rho\,\frac{\sigma_2}{\sigma_1}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Regression line | Fathers 14 above the mean, sons 7 | Guess one number from the other |
| Smallest error at $t=\rho$ | A bowl with its bottom at $0.5$ | Compare all rules at once |
| Bivariate normal law | A round cloud, pushed to an egg | Make pairs with a given correlation |
| Both directions | 22 fathers and 21 sons above 189 | Do not think that the tall die out |
| Two normal edges | A cross instead of an egg | Ask for the law of the pair |

## Think about it

1. Let $(X,Y)$ follow the bivariate normal law of the secret with $\rho=0.6$. Find the variance of $X+Y$ and the chance that $X+Y>2$.
2. For which number $a$ is the covariance of $X$ and $Y-aX$ equal to 0? Are the two then independent?
3. The ten children with the worst marks in a first test get private lessons. In a second test they are better on the average. Does this show that the lessons help?

::: {.answers}
**Answers.** 1. The variance is $1+2\cdot0.6+1=3.2$, and its root is about $1.79$. Now 2 is about $1.12$ standard deviations, so the chance is about $0.13$. 2. $\operatorname{Cov}(X,Y-aX)=\rho-a$, so $a=\rho$. With the recipe, $Y-\rho X=\sqrt{1-\rho^2}\,Z_2$, and this is independent of $X=Z_1$. For other laws only the covariance is certain to be 0. 3. No. Whoever was chosen for very bad marks lies nearer to the mean in the second test on the average, with or without lessons, if the marks form a cloud like that of the heights. One should give lessons to five of the ten, chosen by lot, and compare them with the other five. With so few children the answer is still uncertain.
:::

## History notes

**Ellipses in a table.** In 1886 Francis Galton published the heights of 928 grown children and of their 205 pairs of parents. He multiplied the heights of the women by $1.08$. On the average the children were only two thirds as far from the middle height of all people as their parents, and in the other direction it was one third. When he added the counts of each four neighbouring cells, the lines of equal value were ellipses with one centre. He gave the problem, without any reference to heredity, to the mathematician J. Hamilton Dickson in Cambridge, whose calculation led to the same ellipses. Galton called the effect "regression towards mediocrity", and the first of these words stayed with the line.

*Source: F. Galton, "Regression towards Mediocrity in Hereditary Stature", Journal of the Anthropological Institute 15, 1886, pages 246 to 263.*
