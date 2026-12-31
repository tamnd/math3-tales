---
title: How Far from the Middle?
form: 2
quote: "Both rods had the same middle. Only one of them had my hat."
by: "Oliver, after the experiment"
---

"Ten pennies," said the first customer. "Ten pennies," said the second, and they sat down side by side in front of Mr Edmund, pleased that they agreed.

The first wanted to insure his toast. There is a slice every morning, and somebody always burns it. Over a month it costs him either 8 pennies or 12, as he had seen in his books, and one is as frequent as the other. The second lived below a staircase on which a piano was to be carried up. In 19 cases of 20 a piano arrives at the top. In one case of 20 it arrives at the bottom, together with the staircase, and then the damage is 200 pennies.

Both had calculated their fair price, and both had done it well:

$$\tfrac12\cdot8+\tfrac12\cdot12=10\qquad\text{and}\qquad\tfrac{19}{20}\cdot0+\tfrac1{20}\cdot200=10$$

Mr Edmund signed the first paper at once. Over the second his pen stopped in the air. Whoever sells the toast paper for 10 pennies will lose 2 at the end of the month, or win 2. Whoever sells the piano paper will probably win 10, but he may lose 190. The fair price does not know this difference. So the price is not all that one must know about a table. What is missing?

![Figure 1. Two rods with the same balance point. The weights of the toast hang close to it, and one weight of the piano hangs far away.](figs/01-en.svg)

## The distances cancel

A second number is needed, which says how far the values lie from the mean. Oliver took this at its word. For each value he wrote its distance from 10, to the left with a minus and to the right with a plus, and took the mean:

| Paper | Value | Weight | Distance from 10 | Weight times distance |
|---|---:|---:|---:|---:|
| Toast | 8 | $\frac12$ | $-2$ | $-1$ |
| | 12 | $\frac12$ | $+2$ | $+1$ |
| Piano | 0 | $\frac{19}{20}$ | $-10$ | $-9.5$ |
| | 200 | $\frac1{20}$ | $+190$ | $+9.5$ |

For the toast he got 0, and for the piano 0 again. He need not have calculated. The mean is the point where the left pull and the right pull are equal, and so the distances with their signs *always* cancel. That was the whole idea of 4.1.

So the signs must go. One way is to leave out every minus. Then the mean distance is 2 for the toast and $\frac{19}{20}\cdot10+\frac1{20}\cdot190=19$ for the piano. That is a sensible number. Another way is to square the distances, for a square is never below 0. Mr Edmund prefers the second way, and he did not explain it with a formula. He took both rods out into the yard.

## The drum major

Anybody can hold these two rods level, one as easily as the other. But try to turn them! Oliver was to spin each of them once round his finger like the baton of a drum major. The rod with the toast went round without trouble. The rod with the piano did not want to start, and then it did not want to stop. Its long end came round the yard, took Oliver's hat along, then the postman's hat, and opened a window on the ground floor.

![Figure 2. The rods while they turn. Double the distance means a double way for each turn, and also a double lever.](figs/02-en.svg)

Why is a far weight so stubborn? Hang a weight twice as far out. In each turn it has to travel twice as far, so it must become twice as fast. And the hand moves it by a lever that is twice as long, so each push arrives only half as strong. Twice and twice again makes four times. Three times as far, nine times the effort. A turning rod counts the **square** of the distance. (This is a law of mechanics, and we borrow it.)

So let us measure as the rod does: square each distance, and take the mean with the weights.

$$\text{toast:}\quad\tfrac12\cdot2^2+\tfrac12\cdot2^2=4$$

$$\text{piano:}\quad\tfrac{19}{20}\cdot10^2+\tfrac1{20}\cdot190^2=95+1805=1900$$

These numbers have the name **variance**, and we write $\operatorname{Var}(X)$. If $\mu$ is the mean of $X$, then $\operatorname{Var}(X)=\mathbb{E}[(X-\mu)^2]$. (The sign $\mu$ is a Greek m, read "mew".) The square keeps an eye on the rare thing that lies far away. Of the 1900 of the piano, 1805 come from the one case in twenty.

One thing about 1900 is odd: it is measured in square pennies, and nobody has ever seen one. So we take the root and are back in pennies. The root is called **standard deviation**, or here for short the **spread**. It is written $\sigma$, a Greek s, read "sigma". For the toast it is $\sqrt4=2$ pennies, and for the piano $\sqrt{1900}\approx43.6$ pennies.

The spread is not the mean distance. For the piano the mean distance was 19. The square listens more to the far values, and therefore the spread is larger here. It tells about how large the distances are, and it is not a limit: 200 is much more than $43.6$ away from 10.

::: {.verse}
**The Drum Major**

| Two rods on a finger lie level and still.
| Now turn them, and notice that one has a will.
| A weight that is near follows round like a lamb.
| A weight that is far goes wherever it can.
|
| So measure the distance from middle to weight,
| And square it, for two becomes four, three gives eight
| Plus one that makes nine. Take the mean of them all,
| And then take the root, and beware of the hall.
:::

## The short way

To find the variance one does not need the distances at all. Take the square with the toast, $(X-10)^2$, and multiply it out: $X^2-20X+100$. The means may be added one by one, as we know from 4.4. The mean of $X$ is 10, so we get

$$\mathbb{E}[X^2]-20\cdot10+100=\mathbb{E}[X^2]-100$$

With any other mean $\mu$ the same thing happens, and $\mathbb{E}[X^2]-\mu^2$ is left: **the mean of the square minus the square of the mean.** We check it with the piano. Its square is 0 or $40{,}000$, with the mean $\frac1{20}\cdot40{,}000=2000$. Subtract $10^2=100$, and there is the $1900$.

## Shift it, double it, hand it to a cousin

If Mr Edmund adds 3 pennies for the stamp to a policy, all values move to the right by 3, and so does the mean. No distance changes. **The variance stays the same.**

If he doubles the policy, the toast costs 16 or 24, and the mean is 20. Each distance is now 4, and each square is 16. The spread is double, but **the variance is four times as large**, and not twice.

![Figure 3. If all distances double, the squares over them become four times as large.](figs/03-en.svg)

And here is a trap. Two policies on the *same* toast have together the variance 16, although each alone has 4. But suppose that Mr Edmund has a cousin who signs the opposite paper: whenever Mr Edmund must pay, the cousin gives him the same amount. The cousin's paper also has the variance 4. Together the two papers cost 0 in each case. The variance of the sum is 0! So variances are not simply added as means are. It depends on how the two numbers hang together, and that is the subject of Chapter 7.

| Paper | Values | Mean | Variance | Spread |
|---|---:|---:|---:|---:|
| The toast | 8, 12 | 10 | 4 | 2 |
| with the stamp | 11, 15 | 13 | 4 | 2 |
| doubled | 16, 24 | 20 | 16 | 4 |
| the cousin's | $-8$, $-12$ | $-10$ | 4 | 2 |
| toast and cousin | 0, 0 | 0 | 0 | 0 |

## A ruler of one's own

Is a value of 12 pennies far from the mean? For the piano it would be nothing. For the toast it is the farthest place there is. So measure the distance in steps of the length $\sigma$:

$$\text{toast, 12:}\quad\frac{12-10}2=1\qquad\text{piano, 200:}\quad\frac{200-10}{43.6}\approx4.36$$

This is called **standardizing**. Subtract the mean, divide by the spread. The new number has the mean 0 and the variance 1, since a shift does not matter and a division by $\sigma$ divides the variance by $\sigma^2$. It works for minutes, pennies and centimetres alike, and says how unusual a value is by the measure of its own table. The one condition is that $\sigma$ is not 0.

![Figure 4. Each table with a ruler of its own. One step is one spread.](figs/04-en.svg)

There are also tables for which this ruler does not exist. Take a board that begins at 1 and has the thickness $\frac2{x^3}$. It has a mean, and it is 2. But for the mean of the square we have to add up $x^2\cdot\frac2{x^3}=\frac2x$, and this is the trouble from the wall in 4.2: from 1 to 10, from 10 to 100, from 100 to 1000, each stretch adds the same amount, about $4.6$. The mean of the square is infinite. Such a rod can be balanced, but no hand can turn it.

## The road so far

![Figure 5. The way from two equal prices to a second number.](figs/05-en.svg)

There were still the umbrellas from the party, 50 of them, each with the chance $\frac1{10}$ to break on the way home. In both kinds of wind the mean is 5. Mr Edmund now calculated the second number too.

* **One gust for all.** With the chance $\frac1{10}$ all 50 break. The mean of the square is $\frac1{10}\cdot2500=250$, the variance is $250-25=225$, and the spread is **15**.
* **Many little puffs.** Each umbrella has its own luck, and the luck of one says nothing about the others. A machine has calculated the table for this. The variance is $4.5$, and the spread is about **2.1**.

![Figure 6. The number of broken umbrellas in the two winds. The mean is 5 in both, and the grey band shows one spread to each side. The heights in the two charts have different scales.](figs/06-en.svg)

He would gladly sign the second paper. For the first one he would like a cousin.

From now on he wrote two numbers on each policy, the mean and the spread. It looked so tidy that one of his clerks began to throw the tables away, to save room in the cupboard. Was that wise? If a table is gone, and only its mean and its spread are left, what can one still know about it?

## The mathematical secret

> Let $X$ be a chance number with $\mathbb{E}[X^2]<\infty$. Then it also has a mean. Call it $\mu$.
>
> **Variance:**
>
> $$\operatorname{Var}(X)=\mathbb{E}[(X-\mu)^2]=\mathbb{E}[X^2]-\mu^2$$
>
> **Standard deviation (the spread):** $\sigma=\sqrt{\operatorname{Var}(X)}$.
>
> **Shift and scale:** $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$ for fixed numbers $a$ and $b$. The spread is multiplied by $\lvert a\rvert$.
>
> **Standardizing:** if $\sigma>0$, then $\dfrac{X-\mu}\sigma$ has the mean 0 and the variance 1.
>
> **Two examples:** a number that is 1 with the chance $p$ and otherwise 0 has the variance $p(1-p)$. A number that lies evenly between $a$ and $b$ has the variance $\dfrac{(b-a)^2}{12}$.

The first example comes from the short way: the square of 1 is 1 and the square of 0 is 0, so $\mathbb{E}[X^2]=p$. The mean of $X^k$ is called the **moment** of order $k$. So the mean is the first moment. The third moment tells about a rod that is not the same on both sides, and the fourth about far weights. If the mean of $\lvert X\rvert^k$ is finite, then all moments of lower order exist too.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The same mean, another risk | Toast and piano | Ask for a second number |
| Variance: the mean of the squared distances | A rod that does not want to turn | Measure how far the values lie |
| Spread: the root of it | Square pennies become pennies | Compare it with the values themselves |
| Double the paper, four times the variance | Squares over the distances | Do not add variances without thinking |
| Standardizing | Each table has its own ruler | Say how unusual a value is |

## Think about it

1. A die shows 1 to 6. The mean of the square is $\frac{91}6$. Find the variance and the spread.
2. Water temperatures have the mean 20 degrees Celsius and the spread 5 degrees. In degrees Fahrenheit one calculates $\frac95$ times the temperature plus 32. What are the mean, the spread and the variance there?
3. Can a variance be 0? What does the table look like then?

::: {.answers}
**Answers.** 1. The mean is $3.5$, so the variance is $\frac{91}6-\frac{49}4=\frac{35}{12}\approx2.92$, and the spread is about $1.71$. 2. The mean is $\frac95\cdot20+32=68$. The spread is $\frac95\cdot5=9$, for the 32 only shifts. The variance is 81, and before it was 25. 3. Yes. Then no weight lies away from the mean, so the value is the mean with the chance 1. A policy that pays 10 pennies in every case is such a table, and its rod has one single hook.
:::

## History notes

**A word for a square.** The standard deviation was in use before the variance had a name. In 1918 R. A. Fisher wrote about the causes that make living things differ from each other. He found it desirable "to deal with the square of the standard deviation as the measure of variability", and he went on: "We shall term this quantity the Variance". The reason is practical. If several causes work independently of each other, their variances may be added, and each cause gets its share of the whole. Standard deviations cannot be added in this way.

*Source: MacTutor, University of St Andrews: Earliest Known Uses of Some of the Words of Mathematics, entry "Variance".*
