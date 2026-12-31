---
title: The Law of the Rare
form: 2
quote: "I have written to the king only once in my life. How was I to know that others would write on the same day?"
by: "The owner of the pear tree"
---

"Dear King, my neighbour's pear tree leans over our fence, and I should like to know who owns the pears."

"Dear King, your crown was crooked on Tuesday."

"Dear King, please decree that it is Sunday."

These three letters came on the morning on which the crown hung ready again. Whoever is king for the day reads the letters of the day, and answers as well as he can. Until he comes, each letter hangs on a hook of its own beside the crown. For this there are three hooks in the lot house. On some mornings two of them stay empty. On others the last letters lie on the floor, and Euclid the cat, who likes warm paper, sits on them until noon.

The clerk of the urn has kept count for years. There are 500 people in the town, and on any morning each of them writes to the king with the chance $\frac1{200}$. "That makes a mean of $\frac{500}{200}=2.5$ letters," said Oliver. "So there are two letters in the morning, or three. Three hooks are enough, and I bet the washing-up on it."

The clerk looked at the cat, and then at the clock. It was not yet lunch.

![Figure 1. A morning with five letters and three hooks. Euclid has taken care of the rest.](figs/01-en.svg)

## Towns with the same mean

First the model. Each of the 500 people writes or does not write, with the chance $\frac1{200}$ for a letter. We assume that nobody asks the others first, so we have 500 independent trials. Then the number of letters is binomial, $\operatorname{Bin}(500,\frac1{200})$. That is correct, and it is no pleasure. For three letters alone one needs $\binom{500}3$ and a power with the exponent 497.

Alice had another idea. Let us try smaller towns first, but leave the mean at 2.5. In a hamlet of 10 people each writes with the chance $\frac14$, in a village of 50 with $\frac1{20}$. And because we are at it, we add a city of 5000 with $\frac1{2000}$. The table shows how 1000 mornings would be divided if the chances were kept exactly.

| Letters | 10 people | 50 people | 500 people | 5000 people |
|---:|---:|---:|---:|---:|
| 0 | 56.3 | 76.9 | 81.6 | 82.0 |
| 1 | 187.7 | 202.5 | 205.0 | 205.2 |
| 2 | 281.6 | 261.1 | 257.0 | 256.6 |
| 3 | 250.3 | 219.9 | 214.4 | 213.8 |
| 4 | 146.0 | 136.0 | 133.8 | 133.6 |
| 5 | 58.4 | 65.8 | 66.7 | 66.8 |
| 6 | 16.2 | 26.0 | 27.7 | 27.8 |
| 7 | 3.1 | 8.6 | 9.8 | 9.9 |

Read it from left to right. At first the numbers move, then they only tremble, and between the last two columns hardly anything happens. The city is ten times as large as our town, each person in it writes ten times less often, and the clerk of the city would need just the same hooks.

![Figure 2. The chances for 10, 50 and 500 people with the mean 2.5. The black marks are the same in all three pictures: they show where the bars are going.](figs/02-en.svg)

So there seems to be a last column, towards which all these towns run. It no longer knows how many people there are, and it no longer knows how seldom they write. It has kept one number only, the mean. This mean is usually called $\lambda$, a Greek l, read "lambda". The law in the last column is the **Poisson distribution** $\operatorname{Poisson}(\lambda)$, named after the French mathematician Siméon Denis Poisson. Now we have to find it.

## A morning without letters

We begin with the first line. No letter comes if all $n$ people do not write. If the mean is $\lambda$, each of them writes with the chance $\frac\lambda n$, and the chance of an empty morning is

$$\Bigl(1-\frac\lambda n\Bigr)^n$$

Two things pull at this number. The more people there are, the more factors it has, and that makes it smaller. But each factor comes closer to 1, and that makes it larger. We have met this quarrel in N1, where interest was paid in smaller and smaller steps, and it ends in a draw: the number tends to $e^{-\lambda}$, with $e\approx2.718$. For letters this is $e^{-2.5}\approx0.0821$. On about 82 mornings of 1000 the king has nothing to read.

![Figure 3. The chance of a morning without letters, for more and more people with the mean 2.5. It climbs towards the dashed line.](figs/03-en.svg)

## One step, one factor

Now up the stairs, as in the first tale of this chapter. How does one get from $k-1$ letters to $k$? One more person has to write, and there are $n-k+1$ who have not written yet. In this way each group of $k$ writers is made $k$ times, once from each of its members. And one factor $1-p$ is exchanged for a $p$. So the chance is multiplied by

$$\frac{n-k+1}{k}\cdot\frac{p}{1-p}$$

For 500 people and the first letter that is $\frac{500}{199}\approx2.513$. Now let the town grow, with $p=\frac\lambda n$. Then $n-k+1$ people are nearly $n$ people, $1-p$ is nearly 1, and $n\cdot p$ is $\lambda$. The factor tends to

$$\frac\lambda k$$

That is all. The first line is $e^{-\lambda}$, and the step to line $k$ is a multiplication by $\frac\lambda k$. For the letters we multiply by $\frac{2.5}1$, then by $\frac{2.5}2$, then by $\frac{2.5}3$, and the whole table of the clerk fits on the back of a stamp.

| Letters | Factor of the step | Chance | This many or fewer |
|---:|---:|---:|---:|
| 0 | | 0.0821 | 0.0821 |
| 1 | 2.500 | 0.2052 | 0.2873 |
| 2 | 1.250 | 0.2565 | 0.5438 |
| 3 | 0.833 | 0.2138 | 0.7576 |
| 4 | 0.625 | 0.1336 | 0.8912 |
| 5 | 0.500 | 0.0668 | 0.9580 |
| 6 | 0.417 | 0.0278 | 0.9858 |
| 7 | 0.357 | 0.0099 | 0.9958 |
| 8 | 0.313 | 0.0031 | 0.9989 |

After $k$ steps there are $k$ factors $\lambda$ on top and $1\cdot2\cdots k=k!$ below. So

$$\mathbb{P}(X=k)=e^{-\lambda}\,\frac{\lambda^k}{k!}$$

![Figure 4. The table as stairs. Each arrow carries its factor. As long as the factor is above 1, the bars grow.](figs/04-en.svg)

And the hooks? Three hooks are enough with the chance 0.7576. On nearly every fourth morning at least one letter is on the floor, and Oliver has to wash up. The mean of 2.5 is right. But two or three letters come only on 47 mornings of 100, and on the others there are more or fewer. With six hooks there would be too few on about 14 mornings of 1000, and with eight on about one.

::: {.verse}
**The Stamp**

| Five hundred may write, and they none of them say,
|     And each of them once in a while.
| You ask who it was that has written today?
|     It could have been anyone's style.
|
| But hold back the names, and the streets, and the town,
|     And how seldom each one takes the pen:
| Two and a half is the one thing kept down,
|     And it gives you the table again.
:::

## Does it add up?

The new law has a line for each whole number, and there is no last one. So we must check that all the chances together make 1. Without the common factor $e^{-\lambda}$ the lines are $1$, $\lambda$, $\frac{\lambda^2}{2!}$, $\frac{\lambda^3}{3!}$ and so on. This is the series of the function $e^\lambda$, which we know from N1. And $e^{-\lambda}\cdot e^\lambda=1$.

The mean should be $\lambda$, but we have built the law by a limit, and it is better to look. For the mean each chance is multiplied by its number of letters. Now line $k$ was made from the line before by the factor $\frac\lambda k$. If we multiply by $k$, the $k$ below disappears:

$$k\cdot\mathbb{P}(X=k)=\lambda\cdot\mathbb{P}(X=k-1)$$

On the left are the parts of the mean, and on the right is the old table, moved by one line and multiplied by $\lambda$. The old table adds up to 1. So the mean is $\lambda$.

![Figure 5. Above are the chances. Below is each chance multiplied by its number of letters, and that is the same row, one place further and 2.5 times as high.](figs/05-en.svg)

If we move the table by two places in the same way, we find the variance, and it is $\lambda$ too. Here the mean and the variance are the same number. That is a mark by which one can recognise this law, or rather a mark by which one sees that it is not there. For the letters, the standard deviation is $\sqrt{2.5}\approx1.58$.

![Figure 6. The law for the means 1, 2.5 and 10. The larger the mean, the wider the bars are spread and the more even the two sides.](figs/06-en.svg)

## What the last column does not know

Our town has 500 people and not infinitely many. How wrong is the clerk's table? We take the differences of all lines between $\operatorname{Bin}(500,\frac1{200})$ and $\operatorname{Poisson}(2.5)$, add them up and take one half, and get about 0.0013. No question about the letters can have two answers that differ by more than this. There is a bound that is always valid and easy to remember: the distance is at most $np^2$, and here that is 0.0125. The mathematician Lucien Le Cam proved it, and we take it on trust.

The bound also shows when the table is worth nothing. For the hamlet with $p=\frac14$ it is 0.625. The chance of each one must be small. That all the chances are the same is not needed, by the way. If one person writes often and another seldom, it is enough that each chance is small.

Something else is needed much more. Suppose that the streets start to write together: on a morning either all ten people of a street write or none, with the chance $\frac1{200}$ for each street. Each person still writes with $\frac1{200}$, and the mean is still 2.5.

| Letters in the morning | 0 | 10 | 20 | 30 |
|---|---:|---:|---:|---:|
| Chance, if whole streets write | 0.778 | 0.196 | 0.024 | 0.002 |

![Figure 7. The same mean, once with people who write alone and once with streets that write together.](figs/07-en.svg)

On most mornings all the hooks are empty, and on 22 of 100 not even eight would be enough. The variance is now about 24.9 and has nothing to do with 2.5 any more. So only the mean is left, but it is left of many trials that are independent, and each of them must have a small chance.

The clerk hung up six hooks, two rows of three. Then she sat down, because by now it was after lunch, and wrote a letter herself. "Dear King, for about one morning in seventy I should need a seventh. I shall not ask for it. The cat has got used to his seat."

## The road so far

![Figure 8. The steps of this tale, from 500 people to one number.](figs/08-en.svg)

::: {.verse}
**One Number**

| Start with the morning when nothing has come,
|     Then multiply step after step:
| The mean over one, over two, over three,
|     That's the ladder on which the bars crept.
|
| They climb while the number is under the mean,
|     And they sink when it's over and past.
| How many could write, and how seldom they do,
|     Has all been forgotten at last.
:::

A few days later the crown came to Lantern Street at last. The oldest of the ten was king, and Alice and Oliver stirred the raisins into the cake. On the next morning a single letter hung in the lot house, and it was angry. "Dear King, in my piece of the crown cake there was not one raisin. My sister had five. Can nobody in Lantern Street count?" A raisin has no name and writes no letters. Can a cake obey the same law?

## The mathematical secret

> **Poisson law.** Let $\lambda>0$. The number $X$ has the law $\operatorname{Poisson}(\lambda)$, if for $k=0,1,2,\dots$
>
> $$\mathbb{P}(X=k)=e^{-\lambda}\,\frac{\lambda^k}{k!}$$
>
> These chances add up to 1, and $\mathbb{E}[X]=\operatorname{Var}(X)=\lambda$.
>
> **The law of rare events.** Let $X_n$ have the law $\operatorname{Bin}(n,p_n)$, and let $np_n$ tend to $\lambda>0$ as $n$ grows. Then for each fixed $k$
>
> $$\lim_{n\to\infty}\mathbb{P}(X_n=k)=e^{-\lambda}\,\frac{\lambda^k}{k!}$$
>
> **How good it is (Le Cam).** For each $n$ and $p$ and for each set $A$ of whole numbers, the chances of $A$ under $\operatorname{Bin}(n,p)$ and under $\operatorname{Poisson}(np)$ differ by at most $np^2$.

How to read the signs: $k!$ is $1\cdot2\cdots k$, and $0!=1$. $\lim$ means the value that is approached as closely as we like. The proof is in the tale: the first line tends to $e^{-\lambda}$, and each step tends to $\frac\lambda k$. For a fixed $k$ these are finitely many steps, so the limits may be multiplied. We calculated with $p_n=\frac\lambda n$ exactly, and the handbook shows that $np_n\to\lambda$ is enough. The bound of Le Cam is taken on trust.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Poisson law | Letters from many people who seldom write | Count rare things when only the mean is known |
| First line $e^{-\lambda}$ | A morning with empty hooks | The chance that nothing happens |
| Factor $\frac\lambda k$ | Stairs with $\frac{2.5}1$, $\frac{2.5}2$, $\frac{2.5}3$ | Write down the table without large powers |
| Mean = variance = $\lambda$ | The table, moved by one place | Test whether counts can be of this kind |
| Independent and each one small | A street that writes all together spoils it | Know when the law must not be used |

## Think about it

1. A page of a book has on average 2 misprints, and their number follows the Poisson law. What is the chance of a page without a misprint, and of a page with at least two?
2. For the mean $\lambda=3$ there are two numbers that share the first place. Which are they, and how can one see it from the factors?
3. In a hotel guests complain seldom, but if the hot water fails, all of them complain. Is the number of complaints in a day a case for the Poisson law?

::: {.answers}
**Answers.** 1. Without a misprint: $e^{-2}\approx0.135$. One misprint has the chance $2e^{-2}$, so at least two have $1-3e^{-2}\approx0.594$. 2. The factor of the step to $k$ is $\frac3k$, and for $k=3$ it is exactly 1. So 2 and 3 have the same chance, about 0.224. Before that the factors are larger than 1, and after it they are smaller. 3. No. The guests do not decide independently, because the water fails for all of them. The days on which it fails could be such a case, if there are many days and a small chance for each.
:::

## History notes

**A law with several finders.** Poisson published the limit in a paper of 1830 on the births of girls and boys, and again in 1837 in his book on the judgments of courts. He did not discuss the properties of the law or its uses. Abraham de Moivre had come very close to it already in 1712. In Britain it was so little known at the beginning of the twentieth century that a man who signed his papers "Student" found it once more in 1907, in a paper about the counting of cells.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor.*

**A sad table that fits.** In 1898 Ladislaus von Bortkiewicz published a small book with the title "The Law of Small Numbers". One of its tables counts the soldiers of the Prussian army who were killed by the kick of a horse, in ten army corps over twenty years. These are 200 reports of one corps in one year, with 122 deaths in all, a mean of 0.61. In 109 reports there was no death, in 65 one, in 22 two, in 3 three and in one four. The law of Poisson with this mean gives 108.7, 66.3, 20.2, 4.1 and 0.6.

*Source: L. von Bortkiewicz, "Das Gesetz der kleinen Zahlen", Teubner, Leipzig 1898, paragraph 12.*
