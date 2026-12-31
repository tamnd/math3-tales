---
title: How Many Crossings Are Enough?
form: 2
quote: "I do not need the truth. I need a number, how wrong it may be, and how often."
by: "The harbour clerk, uncapping the red pen"
---

The harbour clerk owned three pens, and two of them were red. Next evening she came on board with Arthur's paper, sat down in the cabin as if it were her office, and opened a register that was as thick as a loaf.

"A coin that steers a ferry has to be entered," she said, "with its chance of heads."

"One half," said Arthur.

"Says who?" asked the clerk. The old logbook she would not accept, because it had been in the water twice. The coin had to be thrown again, and the number of throws had to be fixed before the first one. How near? The entry may be wrong by less than one hundredth. How certain? An entry that is worse than this may happen at most once in twenty such counts. How late? There she had left a gap, and she laid the pen beside it.

![Figure 1. The three red questions. Two of them have an answer already.](figs/01-en.svg)

## Five thousand nights

Nobody knows the chance of heads of this coin, so Alice called it $p$. They will throw $n$ times and write down the share of heads. The promise of tale 10.2 holds for every coin: the share is at least $d$ away from $p$ with a chance of at most

$$\frac1{4n\,d^2}$$

For $d=\frac1{100}$ that is $\frac{2500}n$. It has to be at most $\frac1{20}$, so $n$ has to be at least $50\,000$. Arthur makes ten crossings a night. That is 5000 nights, or more than thirteen years.

Arthur had no other plans. The clerk had: in thirteen years she would no longer work there.

## What the old promise does not see

A promise may be true and still far too careful. Alice tested it with a fair coin, where all chances can be counted exactly. She chose a larger distance, one tenth. For 100 throws this means at least 60 heads or at most 40.

![Figure 2. The exact chances of the number of heads in 100 throws of a fair coin. The orange bars, 40 or less and 60 or more, have the sum 0.057. The old promise says only: at most 0.25.](figs/02-en.svg)

For 1000 throws the promise is ten times smaller, $0.025$. The exact chance is about 3 in 10 billion. The promise walks down a staircase, and the truth has fallen off a cliff.

The reason is what the promise is made of. It uses only the variance, the mean square of a distance. It does not know that a thousand throws are ten independent hundreds. For a share of $0.6$ in all of them together it is not enough that one hundred goes wrong. Many of the ten have to lean the same way, and the chances of independent things are multiplied. So Alice looked for something that multiplies.

## The slate

The clerk lent them the slate on which she counts boats. They wrote a $1$ on it. For each head the number on the slate is multiplied by $1.5$. For each tail it stays as it is.

::: {.verse}
**The Slate**

| "A head?" The slate grew half again.
|     "A tail?" It stayed the same.
| Her chalk went squeaking now and then,
|     And Arthur called the game.
|
| "If sixty heads come up," she said,
|     "This slate must hold a tower."
| And Alice slowly shook her head
|     And wrote it as a power.
|
| "The mean is small, the tower tall.
|     Divide, and you will know
| How seldom, if it comes at all,
|     A tower like that will grow."
:::

![Figure 3. The slate during three throws. After three throws of a fair coin the mean of the slate is 1.25 × 1.25 × 1.25, about 1.95.](figs/03-en.svg)

The mean of one factor is $\frac{1+1.5}2=1.25$. The throws are independent, and then the mean of a product is the product of the means, as in Chapter 4. After 100 throws the mean of the slate is $1.25^{100}$. But with at least 60 heads the slate shows at least $1.5^{60}$.

Now the plainest promise of Chapter 4 does the work: a number that is never negative is at least $a$ with a chance of at most its mean divided by $a$. So for at least 60 heads in 100 throws the chance is at most

$$\frac{1.25^{100}}{1.5^{60}}\approx0.134$$

For at least 600 heads in 1000 throws both exponents are ten times as large. The promise is the tenth power of the first one: $0.134$ multiplied by itself until it stands there ten times, about 2 in 1 billion. With ten times the throws the old promise is only divided by ten.

Too many tails are exactly as likely as too many heads. For both sides together we double the promise of the slate:

| Throws | Share off by 0.1 or more: exact | Old promise | Slate, both sides |
|---:|---:|---:|---:|
| 100 | 0.057 | 0.25 | 0.27 |
| 1000 | 3 in 10 billion | 0.025 | 4 in 1 billion |

For 100 throws the slate is no better. For 1000 it is far better.

## Which factor?

Why $1.5$? Any factor larger than $1$ gives a true promise. They tried four of them for 60 heads in 100 throws:

| For each head times | Mean of the slate divided by the tower |
|---:|---:|
| 1.2 | 0.24 |
| 1.5 | 0.13 |
| 2 | 0.35 |
| 3 | 30 |

That a chance is at most $30$ is true, and it helps nobody. One may choose the factor freely, so one takes the one that gives the smallest promise. For this distance it is $1.5$.

![Figure 4. The promise for at least 60 heads in 100 throws, for each factor. The lowest point is at 1.5.](figs/04-en.svg)

## One promise for all coins

Arthur's coin may be unfair, and then the best factor is a different one. Wassily Hoeffding found a single promise that covers all of them. It needs only this: the numbers are independent, they have the same mean $m$, and each of them lies between $0$ and $1$. Then the chance that the average of $n$ numbers is at least $d$ away from $m$ is at most

$$2\,e^{-2\,n\,d^2}$$

Here $e$ is $2.718\ldots$. In words: take $2$ times $n$ times the square of $d$, and raise $e$ to minus this number. The $2$ in front stands for the two sides. Try it on 60 heads in 100 throws. There $2\cdot100\cdot0.1^2$ is $2$, and for one side we get $e^{-2}\approx0.135$. The slate with its best factor gave $0.134$.

We take this promise on trust; section 10.3 of the Math3 Handbook has the proof. It uses a slate too. A number between $0$ and $1$ strays most when it is always at one of the two ends, as a throw is. So the mean of its slate cannot grow faster than for a throw.

For the clerk the numbers are $1$ for heads and $0$ for tails, and their mean is $p$. With $d=\frac1{100}$ the promise is $2\,e^{-n/5000}$. It is at most $\frac1{20}$ when $e^{n/5000}$ is at least $40$. Now $e^3$ is about $20$ and $e^4$ about $55$, so the exponent has to lie between $3$ and $4$. The exponent that gives exactly $40$ is called the **natural logarithm** of $40$, and it is about $3.6889$. So $\frac n{5000}$ has to be at least $3.6889$, and $n$ at least $18\,445$. The clerk wrote this number into the gap.

![Figure 5. The nights that the two promises ask for, with ten crossings a night.](figs/05-en.svg)

That is 1845 nights, a little more than five years. The better promise saves more than eight.

## Sure is cheap, near is dear

The clerk now wanted to know what other entries would cost.

| Wrong by less than | Except at most | Old promise | Hoeffding's promise |
|---:|---:|---:|---:|
| 0.03 | 1 in 20 | 5556 | 2050 |
| 0.01 | 1 in 20 | 50,000 | 18,445 |
| 0.01 | 1 in 1000 | 2,500,000 | 38,005 |
| 0.001 | 1 in 20 | 5,000,000 | 1,844,440 |

Compare the second row with the third one. To be wrong fifty times less often costs fifty times the throws with the old promise. With the new one it costs about twice the throws. Now compare the second row with the last one. To be ten times nearer costs a hundred times the throws in both columns. No clever promise has changed that.

One can also read the promise backwards. Fix the number of throws and ask how near the share will be. For 10,000 throws and one failure in twenty the answer is $0.0136$. The old logbook had the share $0.5043$. If it had stayed dry, the clerk could have entered: between $0.4907$ and $0.5179$, by a method that fails at most once in twenty counts.

The coin's number is fixed, and chance moves the strip. If forty helpers each throw the same coin 1000 times, they get forty strips. On average at most two of them miss the coin's number. In a single evening it may be more.

![Figure 6. Forty helpers with 1000 throws each, from a computer with a fixed start. Each strip reaches 0.043 to both sides of a share. The red strip ends at 0.49995 and just misses the true number one half.](figs/06-en.svg)

## The patient cheat

Oliver would have liked the coin to be crooked. A crooked coin is a better story. He had a plan, and he saw nothing wrong with it. He would work out the strip each morning. As soon as it did not contain one half, he would stop the count and run to the harbour office.

Take a fair coin and 1000 nights. Whoever looks only once, after the last night, finds one half outside the strip with a chance of $0.0067$. Whoever looks each morning and may stop finds it outside on some morning with a chance of $0.117$. That is nearly one in eight. He has a thousand chances to be fooled.

![Figure 7. The chance that a fair coin has been called crooked, if one looks each morning. It passes the clerk's one in twenty in the fortieth morning.](figs/07-en.svg)

The promise was made for one number of throws, named in advance. "First the number in the gap," said the clerk, "then the first throw. That is why there is a gap."

There are two more things that she had to ask. Are the cases independent? A promise that multiplies chances is worth nothing without it. And are there bounds that one knows before the count? For heads and tails they are $0$ and $1$. For parcels between $0$ and $20$ kilograms one takes $20$ kilograms as the unit. A distance of $1$ kilogram is then $d=\frac1{20}$. For the lantern of tale 10.2, whose light can fall as far away as it likes, there is no promise of this kind.

## The road so far

![Figure 8. From the slate to the number in the gap. The condition stands above the step that needs it.](figs/08-en.svg)

::: {.verse}
**Three Questions in Red**

| How near? How sure? You have to say
| Before you throw, and not halfway.
| To be more sure costs little ink,
| And fewer throws than you would think.
| To be more near costs, every time,
| A longer, steeper hill to climb:
| One decimal more, and you must do
| A hundred throws for one you threw.
| But if you stop where it looks best,
| The promise will not stand the test.
:::

The clerk stamped the page. She was already on the gangway when Arthur called after her. "In five years, then, the share is almost certainly near. That is one evening. What about the evening after it, and all the others, on a night that never ends? Will it stay?"

The clerk looked at her pens. She had no colour for that.

## The mathematical secret

> **The slate (Chernoff's bound).** For a random variable $X$ and each $t\ge0$:
>
> $$\mathbb P(X\ge a)\le e^{-ta}\,\mathbb E\bigl[e^{tX}\bigr] .$$
>
> **Hoeffding's inequality.** Let $X_1,\dots,X_n$ be independent with values in $[a,b]$ and the same mean $\mu$, and let $\overline X_n$ be their average. For each $\varepsilon>0$:
>
> $$\mathbb P\bigl(|\overline X_n-\mu|\ge\varepsilon\bigr)\le2\exp\!\left(-\frac{2n\varepsilon^2}{(b-a)^2}\right) .$$
>
> **How many?** The right side is at most $\delta$ when
>
> $$n\ge\frac{(b-a)^2}{2\varepsilon^2}\,\ln\frac2\delta .$$

How to read the signs: $\exp(x)$ is another way to write $e^x$. The factor of the slate is $e^t$; for our slate $e^t=1.5$, and $X$ is the number of heads. The Greek letters are $\varepsilon$, epsilon, for how near (our $d$), $\delta$, delta, for how seldom it may fail, and $\mu$, mu, for the mean (our $m$). $[a,b]$ are the known bounds, and $\ln$ is the natural logarithm.

The first line is the promise "mean divided by $a$" for the slate $e^{tX}$: if $X\ge a$, the slate is at least $e^{ta}$. In the last line $\delta$ stands inside a logarithm and $\varepsilon$ stands as a square. That is why sure is cheap and near is dear.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Three questions before the count | The gap in the register | Know how many cases to collect |
| Divide or raise to a power | A staircase and a cliff | See why the old promise is too careful |
| The slate | Times 1.5 for each head | Turn a sum of cases into a product |
| Free choice of the factor | The lowest point of a curve | Take the best of many true promises |
| Sure is cheap, near is dear | Twice the throws, a hundred times the throws | Plan a count |
| One look, fixed in advance | Oliver running to the harbour office | Do not stop when the result looks nice |

## Think about it

1. In the table, a share may be wrong by less than $0.03$, except once in twenty, and Hoeffding asks for 2050 cases. About how many does he ask for if it may be wrong by less than $0.015$?
2. For 100 throws and the distance $0.1$ Hoeffding's formula gives $2\,e^{-2}\approx0.27$. The old promise gives $0.25$. Can both be true? Which one do you use?
3. A tea house asks 2050 guests if they like the new cake. All of them came with the same excursion boat of the bakers' club. What does the promise say about all guests of the year?

::: {.answers}
**Answers.** 1. Twice as near costs four times the cases, about 8200. 2. Both are true, since the exact chance is $0.057$. One uses the smaller promise, here the old one. 3. Nothing. The guests were not chosen independently from all guests of the year, and the promise needs that. A large number does not repair it.
:::

## History notes

**Tossing before theory.** Wassily Hoeffding, born in 1914, began to study economics in Berlin in 1933, and he soon found it too vague for him. Chance caught his interest. "I performed series of random tossings and recorded their outcomes before I knew much about probability theory", he remembered later. In 1934 he changed to mathematics. After the war he went to the United States and worked at the University of North Carolina in Chapel Hill. His paper with the inequality of this tale appeared in 1963. Hoeffding wrote there about sums of independent random variables with known bounds.

*Source: MacTutor History of Mathematics, "Wassily Hoeffding"; W. Hoeffding, "Probability inequalities for sums of bounded random variables", Journal of the American Statistical Association 58 (1963).*

**Bernoulli's own order.** Jacob Bernoulli also asked how many cases are enough, and he put in numbers. Take a thing that happens in 3 of 5 cases. The share may be wrong by one fiftieth, and it may fail once in 1001 counts. His own estimate was much larger than necessary, because his proof had to be careful at each step. With a computer one can now work out the exact chances. They do not fall evenly from one number to the next: 6491 cases will do, and 6519 will not. From 6520 on every number is enough. Hoeffding's formula, which does not know that the chance is 3 in 5, asks for 9503.

*Source: E. Seneta, "A Tricentenary history of the Law of Large Numbers", Bernoulli 19 (2013), arXiv 1309.6488, section 9. The numbers from 6491 on are computed for this book.*
