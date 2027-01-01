---
title: A Thousand Coins by Hand
form: 2
quote: "I have been the first prize twice. Nobody could count that far, so I went home again."
by: "A grey goose at the market"
---

A thousand coins lay on the table, and beside them sat a goose. The market master had emptied his till, because he had thought of a game for the Great Fair, and the goose was the first prize. He had already written it on the slate: *Throw a thousand coins. Exactly five hundred heads win a goose.* He had to know beforehand how many geese to order. If forty people play each evening, how many of them will go home with a goose under one arm?

Our model: each coin shows a head with the chance 1/2, and the coins are independent. Before you read on, make a guess yourself: how large is the chance of exactly 500 heads? Oliver said one half, for what else should happen with so many fair coins? Alice pointed out that there are 1001 possible numbers of heads, from 0 to 1000, and she said one in 1001. The goose said nothing and looked at the other geese.

![Figure 1. The game for the Great Fair. Forty players each evening, a thousand coins for each player, and a prize that wants to stay.](figs/01-en.svg)

## A strip of paper round the cheese stall

We know from the pin board how such a chance is found. All rows of a thousand heads and tails have the same chance, and there are $2^{1000}$ of them. So we count the rows with exactly 500 heads and divide:

$$\frac{1000!}{500!\cdot500!}\cdot\frac1{2^{1000}}.$$

The sign $1000!$ is the product of all whole numbers from 1 to 1000. The first fraction counts in how many ways one can choose the 500 coins that show heads. The market master fetched a roll of paper and began to multiply. $1000!$ has 2568 digits, and the strip went once round the cheese stall. $500!$ still has 1135 digits, and $2^{1000}$ has 302. All three are giants, but we want a small number between 0 and 1.

Professor Abel, who had come for the cheese, pushed a slip over the table. It held the formula that bears the name of James Stirling. It tells how large a product $1\cdot2\cdots m$ is without multiplying it:

$$m!\approx\sqrt{2\pi m}\left(\frac me\right)^m.$$

One can read it like this. The product is nearly as large as if each of the $m$ factors were $m/e$, which is a bit more than a third of $m$, and the root in front repairs the rest. We take the formula on trust; its proof is in the book on calculus (N1, chapter 12). But we can test it.

| m | m! | Stirling's formula | Formula as a part of m! |
|---:|---:|---:|---:|
| 1 | 1 | 0.9 | 92.2% |
| 2 | 2 | 1.9 | 96.0% |
| 5 | 120 | 118.0 | 98.3% |
| 10 | 3 628 800 | 3 598 695.6 | 99.2% |

The last line is wrong by thirty thousand. But as a part of the whole the error becomes smaller and smaller, and we want to divide, so only the part matters. Now put the formula in at all three places. The large product gives $(1000/e)^{1000}=2^{1000}\cdot(500/e)^{1000}$. The two small products give $(500/e)^{500}$ twice, so this part cancels. The $2^{1000}$ cancels with the number of all rows. Only the three roots are left:

$$\frac{\sqrt{2\pi\cdot1000}}{\sqrt{2\pi\cdot500}\cdot\sqrt{2\pi\cdot500}}=\frac1{\sqrt{500\pi}}\approx0.0252.$$

![Figure 2. The numbers of digits of the giants. They tell only a rough size, so one cannot calculate with them. After the cancelling a number that is a little more than 1/40 is left.](figs/02-en.svg)

This is one in 39.6. A machine that takes the trouble with all digits finds one in 39.6 as well. So 500 is the most probable number of heads, and nevertheless it comes only about once in forty games. One goose for each evening will do on average. Oliver had thought that the most probable thing is a probable thing. Alice had thought that a thousand and one possible numbers must have equal chances, and that was the old mistake with the thirteen boxes.

::: {.verse}
**A Goose for Five Hundred**

| "Five hundred heads will win a goose,"
|     The slate said, large and plain.
| They threw and got five hundred two,
|     And threw them all again.
|
| They got four hundred ninety-one,
|     Then ninety-nine, so near,
| And each of these had smaller odds
|     Than what they wanted here.
|
| The geese sat by and did the sum:
|     With forty guests a day,
| The number with the best of odds
|     Takes one of them away.
:::

## Odd steps

What about 501 heads, or 510? We need no new giants for them. We go down from the middle step by step and ask how much of the chance each step takes away.

Try it with four coins first. There are 6 rows with two heads, and in each of them we can turn over one of the two tails. These are $6\cdot2=12$ turns, and each leads to a row with three heads. But we reach each such row three times, once for each of its heads: HHHT comes from THHT, from HTHT and from HHTT. So there are only $12/3=4$ rows with three heads, and the factor is $\frac23$. With a thousand coins each row with 500 heads has 500 tails to turn over, and we reach each row with 501 heads 501 times. The factor is $\frac{500}{501}$. For the next step it is $\frac{499}{502}$, then $\frac{498}{503}$, and so on. Above the line one is lost each time, and below the line one is won, so the differences are 1, 3, 5 and 7:

$$1-\frac1{501},\qquad1-\frac3{502},\qquad1-\frac5{503},\qquad1-\frac7{504}.$$

The numbers below the line are all nearly 500, as long as we do not go far. And for a small number $u$ we know from calculus that $1-u$ is nearly $e^{-u}$, where $e$ is the number $2.718\ldots$ For example, $1-0.01=0.99$, and $e^{-0.01}=0.99005$. If one multiplies such powers, one adds the exponents:

$$e^{-1/500}\cdot e^{-3/500}\cdot e^{-5/500}\cdots=e^{-(1+3+5+\cdots)/500}.$$

After $d$ steps the sum in the bracket goes up to the $d$-th odd number, and such a sum is always a square, $d\cdot d$.

![Figure 3. One, three, five, seven: each odd number is a corner that makes the square larger by one. So 1 + 3 + 5 + 7 = 16.](figs/03-en.svg)

So the bar that stands $d$ steps from the middle is about $e^{-d^2/500}$ times as high as the middle bar. We compare this with the exact products:

| Heads | Steps d | Exact part of the middle bar | The formula |
|---:|---:|---:|---:|
| 501 | 1 | 0.9980 | 0.9980 |
| 510 | 10 | 0.8189 | 0.8187 |
| 516 | 16 | 0.5996 | 0.5993 |
| 532 | 32 | 0.1291 | 0.1290 |
| 550 | 50 | 0.0067 | 0.0067 |

Look at it now with the ruler of 11.1. The number of heads has the variance $1000\cdot\frac14=250$, because one coin has the variance 1/4, and so its spread is $\sqrt{250}\approx15.81$. A place $x$ spreads from the middle has $d^2=250x^2$, and $d^2/500$ becomes $x^2/2$. We have come to $e^{-x^2/2}$, and this is the hill. The square in it comes from the sum of the odd numbers, and the $\pi$ comes from Stirling's formula.

![Figure 4. The bars from 450 to 550 heads and the hill. The middle bar is 1/39.6 high.](figs/04-en.svg)

## From bars to boards

The market master wanted to be kinder now. He asked what would happen if everybody with 490 to 510 heads got a goose. This is a sum of 21 bars. Each bar is one head wide, so it is a board, and its chance is the area of the board. The boards stand from 489.5 to 510.5, and that is $10.5/15.81=0.664$ spreads to each side. The area under the hill between $-0.664$ and $0.664$ is 0.4934. The exact sum of the bars is 0.4933. Nearly every second player would win.

![Figure 5. The boards from 490 to 510 heads. Together they are nearly the area under the hill between 489.5 and 510.5.](figs/05-en.svg)

In 11.1 we only claimed that coins lead to the hill. Here is the reason. On the ruler of spreads the boards for $n$ coins are $1/\sqrt{n/4}$ wide. For more coins they become thinner, and a sum of many thin boards under a curve becomes the area under it. That is what an integral is. The bars far outside, where our formula fails, have so little chance together that they do not spoil anything. This follows from the rule of Chebyshev in chapter 10.

The coin need not even be fair. If it shows heads with the chance $p$ and tails with $q=1-p$, the middle is $np$ and the variance is $npq$, and the same calculation leads to the same hill. For $p=0.3$ and 100 throws no bar differs from the curve by more than 0.0018, and the largest bars are about 0.087 high.

## A coin on its edge

Then the market master tried out his game, and one of the thousand coins remained standing on its edge. He was enchanted. *Eight coins on their edge win ten geese*, he wrote. Suppose that a coin does this with the chance 0.002, or twice in a thousand throws. Then the mean is $1000\cdot0.002=2$ and the spread is $\sqrt{1000\cdot0.002\cdot0.998}\approx1.41$. He asked the hill for the chance of eight or more, that is, for the area to the right of 7.5, where the board of the 8 begins. The hill said: once in 20 000 games.

The true answer is once in about 930 games. It comes from the exact bars, and they have nothing of a hill.

| Coins on their edge | 0 | 1 | 2 | 3 or more |
|---|---:|---:|---:|---:|
| Chance | 0.135 | 0.271 | 0.271 | 0.323 |

![Figure 6. The number of coins that stand on their edge. The curve with the same mean and spread has some area to the left of 0. In the window all heights are 120 times as large: there the curve is much too low.](figs/06-en.svg)

About 4% of the area under the curve lies to the left of $-0.5$, where no number of coins can be. A thousand coins are thrown, but on average only two of them add something to the sum. For rare things there is another law, the law of Poisson from chapter 5. The hill needs a middle that is many spreads away from both ends, and a common rule says: use it if $npq$ is at least 10. Here $npq$ is less than 2, and the market master wiped the slate clean.

## The road so far

![Figure 7. The way from a thousand coins to the hill.](figs/07-en.svg)

::: {.verse}
**Odd Steps**

| From the middle the hill goes down by one,
|     And then it goes down by three,
| By five and by seven, and so it runs on,
|     As odd as a hill can be.
|
| Put three round the one: it is two times two.
|     Put five, and you have got nine.
| Put seven, and four times four comes in view,
|     And squares are the hill's design.
|
| The giants have gone, both the large and the small,
|     That made such a noise in the till.
| A root and a square and a pi, that is all
|     That is left of them now in the hill.
:::

With coins one can go down the hill on foot, because we know a formula for each bar. But for the wheel with 0, 0, 0, 1 and 4 there is no such formula, and its bars go up and down like a saw. The market master wanted to compare whole laws without opening them, as one compares two locked boxes by their weight. Is there something to weigh?

## The mathematical secret

> **The theorem of de Moivre and Laplace.** Let $S_n$ be the number of heads in $n$ independent throws of a coin with $\mathbb P(\text{head})=p$, where $0<p<1$ and $q=1-p$. Let $x_k=\dfrac{k-np}{\sqrt{npq}}$.
>
> **One bar.** When $n$ is large, for all $k$ within a fixed number of spreads from the middle:
>
> $$\mathbb P(S_n=k)\approx\frac1{\sqrt{npq}}\,\varphi(x_k),\qquad\varphi(x)=\frac1{\sqrt{2\pi}}e^{-x^2/2}.$$
>
> The quotient of the two sides tends to 1.
>
> **Many bars.** For all $a<b$:
>
> $$\mathbb P\left(a\le\frac{S_n-np}{\sqrt{npq}}\le b\right)\ \to\ \int_a^b\varphi(x)\,dx.$$

How to read the signs: $x_k$ is the place of the number $k$ on the ruler of spreads. The first formula says how high the bar at $k$ is: as high as the normal curve, divided by the spread, because the bar is one head wide and the ruler counts in spreads. For the fair coin and $k=500$ it gives $\frac{1}{15.81}\cdot\frac1{\sqrt{2\pi}}=0.0252$, which we know. The second formula adds the bars as boards. The story has shown the way for $p=\frac12$; for another $p$ one uses Stirling's formula in the same manner.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The most probable number has a small chance | One goose for forty players | Do not expect the middle exactly |
| Stirling's formula | Giants that cancel each other | Calculate with numbers that no strip can hold |
| The steps down from the middle | 1, 3, 5, 7 make a square | See where the square in the hill comes from |
| Bars are boards | 21 boards from 490 to 510 | Turn a long sum into an area |
| npq at least 10 | A coin on its edge | Know when the hill is the wrong law |

## Think about it

1. A hundred coins are thrown. About how large is the chance of exactly 50 heads? Use the formula for one bar.
2. How many coins must be thrown so that the chance of the exact middle is only half as large as for a thousand coins?
3. A gardener sows 5000 seeds. Each one becomes a white poppy with the chance 0.001. May he use the hill for the number of white poppies?

::: {.answers}
**Answers.** 1. The spread is $\sqrt{100\cdot\frac14}=5$, and at the middle the curve is $\frac1{\sqrt{2\pi}}=0.399$ high, so the chance is about $0.399/5=0.080$, or one in 12 or 13. The exact value is 0.0796. 2. Four times as many, 4000, because the spread stands below the line and grows like the root of the number. 3. No. Here $npq=5000\cdot0.001\cdot0.999$ is about 5, and that is less than 10. The law of Poisson with the mean 5 is the better choice.
:::

## History notes

**An inquiry and a friend.** Abraham de Moivre lived in London as a private tutor of mathematics and also taught in the coffee houses. The normal curve as a neighbour of the binomial chances appears in his Latin pamphlet of 1733, which the source below dates 13 November. For the constant in the formula for factorials he gives credit to another: he had stopped, he writes, "till my worthy and learned friend Mr James Stirling, who had applied after me to that inquiry" found that it is the root of $2\pi$. Stirling had also written to him about errors in his table of the logarithms of factorials. Newton is said to have sent people who asked him about his Principia to de Moivre, with the words "he knows these things better than I do".

*Source: J. J. O'Connor and E. F. Robertson, Abraham de Moivre, and James Stirling, MacTutor, University of St Andrews.*
