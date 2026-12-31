---
title: Once and for All
form: 2
quote: "The night had no end. That was agreeable, for I had not brought a plan for the morning."
by: "Arthur, at the wheel"
---

The clerk had gone home, but her last unanswered question had stayed on board. Professor Abel took the small bell from the cabin door and hung it over the wheel.

"We need a night that never ends," he said. "Arthur throws and crosses, throws and crosses, and nobody strikes the gong. After each crossing we look at the share of heads. If it is off from one half by a tenth or more, the bell rings."

They were waiting for the last ring. But is there one?

## The bell

The jetties make the rule easy. After $n$ crossings the ferry is at jetty $D$, which is heads minus tails. The share of heads is $\frac12+\frac D{2n}$, so it is off by a tenth or more when $D$ or $-D$ is at least $\frac n5$. After ten crossings two jetties are enough for a ring. After a thousand it takes two hundred.

They tried the bell on the old logbook. It rang after the crossings 1, 3, 4, 5, 8 and 20.

![Figure 1. The start of the logbook. The bell rings when the share lies on the edge of the band or outside it.](figs/01-en.svg)

After that it did not ring again in ten thousand rows. Was the ring after crossing 20 the last one? The book cannot know. A book has a last row, and a night without an end has none.

::: {.verse}
**The Bell**

| The bell was busy at the start:
|     It rang at one and three,
| At four and five, a nervous heart,
|     And then it let them be.
|
| At eight it rang, at twenty too,
|     And then, its last note sung,
| For all the rows the logbook knew
|     It hung and held its tongue.
|
| "Was that the last?" "There is a last,
|     It's almost sure," he said.
| "But nobody, when it has passed,
|     Can know that none's ahead."
:::

## A column is not a row

Oliver thought that they knew this already, since the weak law says that a late ring is rare.

It does say so. Take one late crossing, say the hundredth, and look at all the nights that could be. The bell rings there with the chance $0.057$. At crossing 1000 the chance is about 3 in 10 billion. This is a question about a **column**: one crossing, all nights.

Arthur asked about a **row**: one night, all crossings. The two are different, and Oliver himself had seen it. In tale 10.1 the lamp on the shore found his boat ever more seldom, and still it came back in each round for ever. A small chance has endlessly many occasions in an endless night.

![Figure 2. Twelve nights of 200 crossings, from a computer with a fixed start. Each stroke is a ring, and strokes that stand close together look like one block. The weak law looks down one column. Arthur looks along one row.](figs/02-en.svg)

The same computer played 1000 nights with 2000 crossings each:

| A ring still came after crossing | in so many of 1000 nights |
|---:|---:|
| 10 | 894 |
| 50 | 280 |
| 100 | 77 |
| 200 | 10 |
| 300 | 2 |
| 500 | 0 |

This looks like a yes. But the computer stopped at 2000, and an endless night does not stop.

## Count the rings

Alice proposed to count the rings of a whole night. For each crossing write $1$ if the bell rings and $0$ if not, and add. The mean of such a $1$ or $0$ is just the chance of a ring. Means may be added, even without independence. So the mean number of rings in a night is the sum of the chances of a ring at crossing 1, at crossing 2, and so on without end.

If this sum is a finite number, the matter is settled. Suppose that the nights in which the bell rings for ever had together some chance above $0$. Then they alone would make the mean number of rings infinite. So they have the chance $0$. This is the rule of tale 2.5: if the sum of the chances is finite, then almost surely only finitely many of the things happen.

Is it finite? Chebyshev's promise for the distance $\frac1{10}$ is $\frac{25}n$. But the sum $1+\frac12+\frac13+\frac14+\dots$ passes every number. The terms $\frac13$ and $\frac14$ make together more than $\frac12$, the next four make more than $\frac12$, the next eight again.

| Terms | Sum of $\frac1n$ | Sum of $\frac1{n^2}$ |
|---:|---:|---:|
| 10 | 2.93 | 1.55 |
| 100 | 5.19 | 1.635 |
| 1000 | 7.49 | 1.644 |
| 10,000 | 9.79 | 1.645 |

This does not mean that the bell rings for ever. Chebyshev's promise is only too weak to rule it out.

![Figure 3. The first two hundred partial sums. The upper sum goes on climbing for ever. The lower one never passes 2.](figs/03-en.svg)

A promise with $n^2$ below the line would do. For $\frac14$ is less than $1-\frac12$, $\frac19$ is less than $\frac12-\frac13$, $\frac1{16}$ is less than $\frac13-\frac14$. In such a chain all the middle parts cancel, and the sum of all $\frac1{n^2}$ stays below $2$.

## Sixteen products

Hoeffding's promise of tale 10.3 would be small enough. But we took it on trust, and here one can do it with one's own hands. Chebyshev used the square of a distance. Alice took the fourth power.

The jetty $D$ is a sum of $n$ steps, and each step is $1$ or $-1$ with equal chances. If one multiplies out $D\cdot D\cdot D\cdot D$, there are many products of four steps. Which of them have a mean that is not $0$? Call two of the steps $a$ and $b$, and look at two products.

| $a$ | $b$ | $a\cdot a\cdot a\cdot b$ | $a\cdot a\cdot b\cdot b$ |
|---:|---:|---:|---:|
| $1$ | $1$ | $1$ | $1$ |
| $1$ | $-1$ | $-1$ | $1$ |
| $-1$ | $1$ | $-1$ | $1$ |
| $-1$ | $-1$ | $1$ | $1$ |

In the first product $b$ stands only once. It makes the product as often positive as negative, and the mean is $0$. This is so whenever some step stands in a product just once. In the second product each step stands twice. The signs cancel, and the product is always $1$. With the same step four times it is $1$ too.

![Figure 4. Two crossings, with the steps a and b. Of the 16 products of four steps, the 8 orange ones are always 1. The mean of the others is 0.](figs/04-en.svg)

For two crossings 8 products are left, so the mean of $D\cdot D\cdot D\cdot D$ is $8$. One can test it: $D$ is $2$ or $-2$ in half of the cases, with the fourth power $16$, and otherwise it is $0$. For $n$ crossings there are $n$ products with four equal steps. And two different steps can each stand twice in six orders: $aabb$, $abab$, $abba$, $baab$, $baba$, $bbaa$. There are $\frac{n(n-1)}2$ pairs of steps, which gives $6\cdot\frac{n(n-1)}2=3n^2-3n$ products. The mean of $D^4$ is therefore

$$n+3n^2-3n=3n^2-2n$$

and this is less than $3n^2$. Now again the plainest promise of Chapter 4, for the number $D^4$, which is never negative. The bell rings when $D^4$ is at least $\left(\frac n5\right)^4$, and the chance of that is at most

$$\frac{3n^2}{\left(\frac n5\right)^4}=\frac{3\cdot625}{n^2}=\frac{1875}{n^2}$$

Now $n^2$ stands below the line. The mean number of rings in an endless night is less than $1875\cdot2=3750$. That is a very careful number, since the exact mean is about $26$. But it is finite, and so there is almost surely a last ring.

## All the bells

Oliver found a tenth rather coarse for a bell. So they hung up a finer one that rings for a hundredth. The number $1875$ becomes much larger, but $n^2$ still stands below it, and the sum is still finite. The same holds for a thousandth, and for each further place of decimals.

Each of these bells falls silent for good, except on nights which have together the chance $0$. The bells can be numbered: first, second, third. What about all these exceptions together? A chance of $0$ is smaller than every number. So the exceptions of the first bell have a chance below $\frac1{2000}$, those of the second below $\frac1{4000}$, those of the third below $\frac1{8000}$, and so on. Together that is less than $\frac1{1000}$. The same can be done with a millionth in place of a thousandth, or with any other number. So all of them together have the chance $0$ too. Almost surely all the bells fall silent, each at its own time. When the bell for a tenth is silent, the share stays within a tenth of one half. When the next one is silent, it stays within a hundredth. The share comes nearer than any distance, and it stays there.

This is the **strong law of large numbers**: with the chance $1$ the share of heads converges to $\frac12$.

![Figure 5. Five nights from a computer, up to 10,000 crossings. Each mark on the lower axis has ten times as many crossings as the one before. The wide blue band belongs to the bell for a tenth, the narrow yellow one to the bell for a hundredth.](figs/05-en.svg)

The proof works for any independent numbers with the same distribution, if their fourth powers have a finite mean. Andrey Kolmogorov showed that it is enough if the numbers themselves have a mean. We take this on trust; more about it is in section 10.4 of the Math3 Handbook.

## Nights that do not settle

Oliver concluded that the share must come to a half. Almost surely it does, and that is not the same as surely. The coin is free to fall heads for ever, and then the share is always $1$. It is free to repeat heads, heads, tails without end, and then the share settles at $\frac23$. Each such night, fixed in advance, has the chance $0$, since its first $n$ throws alone have the chance $\frac1{2^n}$. The law says more: all the nights that do not settle at one half have together the chance $0$.

There is a place where one can see such nights. Write a number between $0$ and $1$ in binary digits. The first digit says in which half it lies, the second in which half of this half, and so on. If a point is dropped on the stretch from $0$ to $1$, all places equally likely, each new digit is a fair throw and independent of those before it. So each number is an endless night of zeros and ones. For $\frac13$ it begins like this: it lies in the left half, digit $0$; in the right part of that half, digit $1$; then left again, then right again. The digits are $0101\ldots$ without end.

![Figure 6. Three numbers as nights. Orange is the digit 1.](figs/06-en.svg)

The number $\frac13$ settles at one half, $\frac14$ at $0$ and $\frac17$ at $\frac13$. There are endlessly many exceptions. Still, for almost every number the share of ones settles at one half. Is $\pi$ one of them? Nobody has proved it.

## What the bell does not tell

The law gives no date. When the bell has been silent for an hour, nobody can say if the last ring has been. How late is late enough, that was a question for tale 10.3.

And the law speaks of a model: independent throws, always with the same chance. Whether Arthur's coin is like that, no endless night can prove, for the logbook always has a last row.

## The road so far

![Figure 7. From the ring to the strong law. Independence stands above the step that needs it. Below stands what turns one bell into all bells: every distance.](figs/07-en.svg)

::: {.verse}
**Once and for All**

| To say, "a late ring will be rare",
| Leaves room for more rings everywhere.
| But add the chances, every one:
| If finite is the sum when done,
| Then almost every night must hold
| A final ring, a last one tolled.
| One over n will never do,
| But square the n, and you are through.
| You will not learn the last ring's date,
| Just that it comes, or soon or late.
:::

Professor Abel hung the bell back on the cabin door. In the quiet they heard something that did not keep a beat: a drop fell on the deck, and another beside the boat. One made a tap, and the other a plop. Alice listened for a while. "If one only counts the plops," she asked, "can one find out how large the water is?"

## The mathematical secret

> **Strong law of large numbers (Kolmogorov).** Let $X_1,X_2,\dots$ be independent with the same distribution and a finite mean $\mu$, and let $\overline X_n$ be the average of the first $n$. Then
>
> $$\mathbb P\Bigl(\lim_{n\to\infty}\overline X_n=\mu\Bigr)=1 .$$
>
> **The part that we proved** is the case of a fair coin. The same steps work if the mean fourth power of the distance, $K=\mathbb E[(X_1-\mu)^4]$, is finite. Then for each $\varepsilon>0$
>
> $$\mathbb P\bigl(|\overline X_n-\mu|\ge\varepsilon\bigr)\le\frac{3K}{\varepsilon^4n^2},\qquad \sum_{n=1}^\infty\frac{3K}{\varepsilon^4n^2}<\infty ,$$
>
> and by the first Borel-Cantelli lemma $|\overline X_n-\mu|\ge\varepsilon$ happens almost surely only for finitely many $n$.

How to read the signs: $\lim_{n\to\infty}$ is the value to which the averages settle down, and $\sum_{n=1}^\infty$ is the sum over all $n$ from $1$ on. $\mathbb P(\ldots)=1$ is read "almost surely". The Greek letters are $\mu$, mu, for the mean of one case, and $\varepsilon$, epsilon, for the distance at which the bell rings.

For a throw written as $1$ or $0$, each distance from the mean is $\frac12$, so $K=\frac1{16}$. With $\varepsilon=\frac1{10}$ the bound is $\frac{3}{16}\cdot\frac{10\,000}{n^2}=\frac{1875}{n^2}$, as in the story.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Column and row | One crossing of all nights, all crossings of one night | Tell the weak law from the strong one |
| Count the rings | Add up the chances | Finite sum: almost surely a last ring |
| $\frac1n$ and $\frac1{n^2}$ | A sum that climbs, a sum below 2 | See why a better promise is needed |
| The fourth power | 16 products, 8 of them are left | Get $n^2$ below the line |
| A bell for each decimal place | Each one falls silent | From "near" to "converges" |
| Almost surely | The night of heads only | Possible, and still with the chance 0 |

## Think about it

1. Somebody has a promise of $\frac{100}{n\sqrt n}$ for a ring at crossing $n$. The sum of all $\frac1{n\sqrt n}$ is finite. Is there almost surely a last ring?
2. Arthur throws his coin for ever. How often does he get a row of ten heads: never, finitely often, or endlessly often? Does it disturb the strong law? (Cut the night into blocks of ten throws.)
3. The binary digits of $\frac15$ are $0011$, repeated for ever. Where does the share of ones settle? And for a number whose digits are $1$ in the first place, then two zeros, four ones, eight zeros, sixteen ones, and so on?

::: {.answers}
**Answers.** 1. Yes. Only the finite sum matters, not the form of the terms. 2. Endlessly often, almost surely. A block is all heads with the chance $\frac1{1024}$, and the share of such blocks settles at $\frac1{1024}$, by the strong law itself. In a long night ten heads are too thin a part to move the share. 3. For $\frac15$ at one half. In the second number the share never settles. After each long block of ones it is above $\frac12$, and after each long block of zeros it is below: it goes on swinging between about $\frac23$ and $\frac13$.
:::

## History notes

**The law in the digits.** The strong law was first stated not for coins but for numbers. In 1909 Émile Borel looked at the binary digits of a number between 0 and 1 and showed that the share of ones comes to one half for almost all of them. Francesco Cantelli gave a condition for independent variables in 1917, and he used fourth powers, as Alice does in this tale. The name "strong law of large numbers" is due to Aleksandr Khinchin. The condition for equal distributions that needs only a mean was found by Andrey Kolmogorov.

*Source: Encyclopedia of Mathematics, "Strong law of large numbers".*

**Normal numbers.** Borel's theorem says even more. For almost every number each digit, and each group of digits, appears as often as in fair throws, in base two, in base ten and in every other base. Such numbers are called normal. It is hard to point at one. The number 0.123456789101112 and so on, in which all whole numbers are written one after the other, is normal in base ten, but it was built for this purpose. For $\pi$ the digits that have been computed look like fair throws. A proof that $\pi$ is normal does not exist.

*Source: Wolfram MathWorld, "Normal Number".*
