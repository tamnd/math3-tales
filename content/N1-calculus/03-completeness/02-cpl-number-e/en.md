---
title: The Number in Lock Two
form: 2
quote: "I asked for it every second, and I got a grain of rice more. The ink alone was dearer."
by: "Kolumm, on form 31,536,000"
---

One metre of water in lock two belongs to Kolumm, and the Harbour Office pays him interest on it. In a dry spring the office had needed that water badly, so the contract says one hundred percent for one year. The clerk who wrote it was in a good mood. He added that the keeper could have the interest in as many parts as he liked.

With one part it is soon told. On the last evening of the year one hundred percent of a metre is let in, and the water stands at two metres.

With two parts Kolumm gets fifty percent in the middle of the year and fifty percent at the end. In the middle the metre becomes $1.5$ metres. But at the end he gets half of what is in the lock *then*, and half of $1.5$ is $0.75$. So the water stands at $2.25$ metres. The extra quarter is interest on interest.

Now he had two forms in his hand and a new idea. What if he asked for four parts? For twelve? For one each day?

## How much each part brings

With $n$ parts each part is $\frac1n$ of what is in the lock. So each time the height is multiplied by $1+\frac1n$, and this happens $n$ times. At the end of the year the height in metres is

$$e_n=\Bigl(1+\frac1n\Bigr)^n.$$

| Parts | At each part the height is multiplied by | Height after one year (m) |
|---:|---:|---:|
| 1 | 2 | 2.0000 |
| 2 | 1.5 | 2.2500 |
| 4 | 1.25 | 2.4414 |
| 12 | 1.0833 | 2.6130 |
| 365 | 1.0027 | 2.7146 |

![Figure 1. One year in lock two, with 1, 2, 4 and 12 parts. More steps, and each step is smaller.](figs/01-en.svg)

The heights $e_1,e_2,e_3$ and so on are a sequence, as the chalk marks of lock one were. The first number in it says how high the water stands if there is one part, and the hundredth says it for a hundred parts. Each number is a whole year, and for the next one the year starts again.

Oliver looked at the last column and saw a flood coming. Each new part brings interest on interest, and there is no largest number of parts. He carried his breakfast up to the top of the wall.

The clerk, when he heard of it, wrote back quite calmly. With many parts the height is multiplied by $1.0027$, then by $1.0001$, in the end by hardly more than $1$. And $1$ times $1$ times $1$ is $1$, however often one does it. In his opinion Kolumm would get nothing at all.

The clerk had looked only at the number by which one multiplies. It goes down to $1$. Oliver had looked only at how often one does it, and that goes up without end. Each was right about his half. But which half wins?

![Figure 2. Two pulls. With more parts the multiplier gets nearer to 1, and one multiplies more often.](figs/02-en.svg)

## More parts always bring more

In lock one it was enough to know two things, that the marks rise and that something is above them. Then they come to rest. So Alice asked here for the same two things.

First, does each further part bring more? The table says so for five rows, and a table has never seen the sixth. We need a reason, and for it a small rule about interest.

*Interest on interest never brings less than plain interest.* Suppose that you get the part $x$ of what you have, $m$ times. Plain interest would bring $x$ each time, $mx$ in all. With interest on interest you get $x$ of something that has grown, so you have at least as much:

$$(1+x)^m\ge1+mx.$$

The rule holds for a loss as well. If you lose one ninth of what you have, three times, then the second ninth is taken from something that is already smaller, and it takes less away. So you have more left than $1-\frac39$. In numbers it is $0.702$ against $0.667$. It is called Bernoulli's inequality. It is good for every $x$ from $-1$ upwards, and $-1$ is the end because nobody can lose more than all that he has.

![Figure 3. A ninth is taken away three times. From what is left it takes less than from the whole.](figs/03-en.svg)

Now two parts against three. In numbers this is $2.25$ against about $2.37$. But we want a reason that will also do for a hundred parts. With two parts one multiplies by $\frac32$. With three parts one multiplies once more, but only by $\frac43$. That is one ninth less than $\frac32$, because $\frac32\cdot\frac89=\frac43$. So

$$e_3=\Bigl(\frac43\Bigr)^3=\Bigl(\frac32\Bigr)^3\Bigl(1-\frac19\Bigr)^3>\Bigl(\frac32\Bigr)^3\cdot\frac23=\Bigl(\frac32\Bigr)^2=e_2.$$

Read it slowly. The third part gives one more factor $\frac32$, but all three factors are a ninth smaller. By the small rule the three losses together leave more than $\frac23$. If they left exactly $\frac23$, nothing would be won or lost, because $\frac32\cdot\frac23=1$. They leave more, so three parts bring more than two.

From $n$ parts to $n+1$ it is the same calculation. First compare the two multipliers:

$$\frac{1+\frac1{n+1}}{1+\frac1n}=\frac{n\,(n+2)}{(n+1)^2}=1-\frac1{(n+1)^2}.$$

So each of the $n+1$ factors loses the part $\frac1{(n+1)^2}$. By the small rule, more than $1-\frac{n+1}{(n+1)^2}$ is left, which is $\frac n{n+1}$. The additional factor is $1+\frac1n$, which is $\frac{n+1}n$. The product of these two is exactly $1$, and we have more. So $e_{n+1}>e_n$, always.

::: {.verse}
**More Forms, Please**

| He asked for a part every day of the year,
|     And a hand was the height that he won.
| He asked every second. The ink cost him dear,
|     And he won but a crumb, and was done.
|
| The parts come more often, but each one is small,
|     And they pull at each other all day.
| It climbs, and it climbs, and it climbs on the wall,
|     And the three is a long way away.
:::

## A keeper who takes one part too many

Second, is there something above the heights? Here a mistake of Kolumm's helped. Among his forms there was a year with one part too many: twelve parts were agreed, and he had signed for thirteen. Each of them was a twelfth, so the thirteenth was water that nobody owed him. Such a dishonest year ends higher than an honest one. Let us write

$$f_n=\Bigl(1+\frac1n\Bigr)^{n+1}.$$

With $n=1$ this gives $4$, then $3.375$, then about $3.16$. The honest heights rise, and the dishonest ones *fall*. The reason is the small rule again, this time with a gain. For two parts the formula says $f_2=\left(\frac32\right)^3$. Since $\frac32=\frac43\cdot\frac98$,

$$f_2=\Bigl(\frac43\Bigr)^3\Bigl(1+\frac18\Bigr)^3>\Bigl(\frac43\Bigr)^3\cdot\frac43=f_3,$$

because three gains of an eighth bring at least $\frac38$, and that is more than $\frac13$. For each $n$ it goes the same way, with $n+1$ gains of $\frac1{n(n+2)}$. Together they bring at least $\frac{n+1}{n(n+2)}$. That is more than $\frac1{n+1}$, because $(n+1)^2$ is one more than $n(n+2)$.

Now there are two columns, and an honest height is always lower than the dishonest height beside it. The fifth dishonest height is $f_5\approx2.986$, and all later ones are lower. So from $n=5$ on each honest height is below $2.986$. The first four honest heights are lower than the fifth, because the honest ones rise. So no honest height ever reaches three metres. The sequence $e_n$ increases and is bounded above, and by the monotone convergence theorem it has a limit. Oliver could have had his breakfast downstairs.

| Parts | Honest, $e_n$ | One too many, $f_n$ | Gap |
|---:|---:|---:|---:|
| 1 | 2.0000 | 4.0000 | 2.0000 |
| 10 | 2.5937 | 2.8531 | 0.2594 |
| 100 | 2.7048 | 2.7319 | 0.0270 |
| 1000 | 2.7169 | 2.7196 | 0.0027 |

![Figure 4. The honest heights come up from below, the dishonest ones come down from above, and there is one number between them.](figs/04-en.svg)

How large is the gap? At the end of the honest year $e_n$ metres are in the lock. The one part too many is $\frac1n$ of that. And $e_n$ is less than $3$, so

$$f_n-e_n=\frac{e_n}n<\frac3n.$$

You name how near, and from some $n$ on the two are that near. So they close in on one and the same number. It is called $e$, and each row of the table holds it between its two columns:

$$e\approx2.71828.$$

Now the quarrel can be settled. The clerk's $1$ was wrong, and so was Oliver's flood. The water goes to a height that neither of them would have guessed.

## What a grain of rice costs

Kolumm had wanted to be thorough. From one part a month to one part a day the water rises by about ten centimetres. So he filled in a form for each second of the year, and that is $31\,536\,000$ forms. It brought him less than four millimetres more.

![Figure 5. The last stretch below e, drawn large. A great many forms and hardly any water. The columns are cut off below, so compare only their upper ends.](figs/05-en.svg)

The gap in the table shows why. It is about $2.7$ divided by $n$. So as a rule one more correct decimal costs about ten times as many parts. As a way to *calculate* $e$ this is a poor one. There are much quicker ways. The sum $1+1+\frac1{1\cdot2}+\frac1{1\cdot2\cdot3}+\cdots$ gives ten correct decimals after fourteen numbers, although nothing in lock two shows us why. But the forms show us what the number *is*.

It is good for more than water. Take the yeast in a dough. It does not wait for the end of a month to grow. While there is enough food, it grows at each moment, and the more yeast there is, the more is added. That is interest with more and more parts, and the result is the number to which the table goes. If the rate is one hundred percent for a day, then one gram becomes $e$ grams in that day, and three grams become $3e$. The amount at the start does not change the factor $e$. Nor does the length of time: a year with one hundred percent does the same.

## The road so far

![Figure 6. From a careless contract to a number.](figs/06-en.svg)

::: {.verse}
**A Number between Two Walls**

| One column climbs, the other falls.
| They are a pair of moving walls.
| Add further parts. The gap grows thin,
| With just one number left within.
| No wall will touch it, low or high,
| However many parts you try.
| It isn't two, it isn't three.
| It has one letter, and it's e.
:::

Kolumm wrote $e$ on the form for lock two, and the clerk asked how one spells that.

So far the water has made it easy. In lock one and in lock two everything kept one direction. But over lock six there is a gull. It lands on the wall, flies up, lands somewhere else, to the left, to the right, and it will do so for ever. It has no direction and no plan. Is there anything one can say for certain about such a bird?

## The mathematical secret

> **The number $e$.** The sequence $e_n=\left(1+\frac1n\right)^n$ increases, the sequence $f_n=\left(1+\frac1n\right)^{n+1}$ decreases, and $e_n<f_n$. Both converge to the same number
> $$e=\lim_{n\to\infty}\Bigl(1+\frac1n\Bigr)^n\approx2.71828.$$
>
> **For each $n$** one has $e_n<e<f_n$, and the gap is $f_n-e_n=\frac{e_n}n<\frac3n$.
>
> **Bernoulli's inequality.** For $x\ge-1$ and each natural number $m$, $(1+x)^m\ge1+mx$.

The line under $\lim$ says that $n$ grows without end. That $f_n$ has a limit too follows from the same theorem: it falls and stays above $2$. The two limits are equal, because the gap goes to $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\left(1+\frac1n\right)^n$ | A year with $n$ forms | Interest on interest, and all that grows by a part of itself |
| Two pulls | The clerk and Oliver | A warning: "$1$ to a very high power" is not always $1$ |
| Bernoulli's inequality | A ninth of what is left is less than a ninth of the whole | Compare powers without a calculator |
| Two columns | The honest year and the dishonest one | A limit held from both sides, with a known error |
| Gap $\frac{e_n}n$ | A form for each second, and a grain of rice | It says how good a value is before one knows $e$ |

## Think about it

1. The clerk said that $1.0027$ is nearly $1$ and that $1$ to any power is $1$. What did he do wrong?
2. Lock two is left alone for two years, with $n$ parts in each year. To what height does the water go when $n$ grows?
3. Alice wants to be sure of $e$ to within one hundredth. How many parts are enough, if she knows only that the gap is less than $\frac3n$? She may take the middle of $e_n$ and $f_n$.

::: {.answers}
**Answers.** 1. He let the multiplier go to its end first and only then counted how often one multiplies. But both change with the same $n$. If the multiplier stands still at $1.0027$ and the number of times grows, the height goes over everything. If both move together, something between the two happens, and here it is $e$. 2. After the first year there are $e_n$ metres. In the second year each metre becomes $e_n$ metres again. So the height is $e_n\cdot e_n$, and it goes to $e^2\approx7.39$. 3. The number $e$ lies between the two values, so the middle is wrong by at most half of the gap, which is less than $\frac{3}{2n}$. With $n=150$ this is one hundredth.
:::

## History notes

**Between two and three.** In 1683 Jacob Bernoulli looked at compound interest, that is interest on interest, and asked what happens when it is added at every moment. He tried to find the limit of $\left(1+\frac1n\right)^n$ and showed that it must lie between $2$ and $3$. According to MacTutor this can be taken as the first approximation of $e$, and as the first time that a number was defined by a limit. He did not see that it had to do with logarithms, which had been in use for a long time.

*Source: J. J. O'Connor and E. F. Robertson, "The number e", MacTutor.*

**A clerk's work.** In 1854 William Shanks calculated $e$ to a great many decimal places. Glaisher checked them, found that the first $137$ were right, and then came upon an error. Shanks corrected it and gave $e$ to $205$ places. With the quick sum one needs about $120$ numbers for $200$ places. With the forms of lock two, a year would need more parts than there are drops in all the seas.

*Source: J. J. O'Connor and E. F. Robertson, "The number e", MacTutor.*
