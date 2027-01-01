---
title: Sand over a Board with Pins
form: 2
quote: "I have nothing against sand. It is what the sand decides together that worries me."
by: "The beetle in box 12"
---

The market master wanted to sell sand in equal portions, and for this purpose he had bought a board that could not count. It stood upright between the onions and the clocks, as tall as a door. At the top was a funnel. Below it twelve rows of brass pins stuck out of the wood, and under the last pin waited thirteen boxes, which had the numbers 0 to 12. A grain that fell on a pin had to go past it on the left or on the right, and then it met a pin of the next row and had to choose again. "Chance has no favourites," the market master had said to himself. So he took the chalk from behind his ear and wrote on his slate: *Sand, thirteen equal boxes, one penny each.* In ten days the Great Fair would come to the flat hill over the sea, and until then each word on the slate had to be true. By noon the boxes in the middle had run over. Box 12 held nine grains and a beetle, who had come in by the front. What had gone wrong with the equal portions?

## Equal ways, unequal boxes

First we must say what can happen. The market master let the grains fall one at a time, so that none could push another, and at each pin left and right looked exactly alike. We therefore take 1/2 as the chance of each side, and we assume that the pins are independent: what a grain did at one pin tells us nothing about the next. This is a model. A magnet, a sticky pin or a gust of wind would spoil it.

Alice made a smaller board, with four rows, and followed a single grain with her finger. The number of its box is the number of times that it went to the right.

![Figure 1. A board with four rows. This grain went right, left, right, right. That is three times to the right, so it lies in box 3.](figs/01-en.svg)

With four rows there are $2\cdot2\cdot2\cdot2=16$ ways down, and each of them has the same chance, 1/16. Here is the place where the slate went wrong. The ways are equal, but the boxes do not get the same number of ways.

| Box | Ways that lead to it | How many |
|---:|---|---:|
| 0 | LLLL | 1 |
| 1 | RLLL, LRLL, LLRL, LLLR | 4 |
| 2 | RRLL, RLRL, RLLR, LRRL, LRLR, LLRR | 6 |
| 3 | RRRL, RRLR, RLRR, LRRR | 4 |
| 4 | RRRR | 1 |

To reach box 4, a grain must never go to the left. To reach box 2 it must go to the left exactly twice, and it can choose when. The large board has twelve rows and $2^{12}=4096$ ways. If we count them in the same manner, 924 lead to box 6 and a single one leads to box 12. Of 4096 grains about 924 will lie in the middle box, and the last box can expect one. The market master had thought of 315 for each.

![Figure 2. How many of the 4096 ways lead to each box. The broken line is what the slate had promised.](figs/02-en.svg)

Oliver looked at the heap from the side and said that it was a hill. He was right, and we shall go on calling it so.

## A wheel that is not fair to anybody

The market master blamed the pins. Left, right, left, right: from so much balance a balanced hill had to come. He knew something else at his market that had no balance at all. Beside the baker stood the market wheel, which had five equal fields with the numbers 0, 0, 0, 1 and 4. Each customer turned it once and got as many honey buns as it showed. Three customers in five got nothing, and one in five went away with four.

On average a turn costs $(0+0+0+1+4)/5=1$ bun. This is the **mean**. But most turns are not near the mean. To say how far they usually are, we take the squares of the distances from 1, which are 1, 1, 1, 0 and 9, and their average is $12/5=2.4$. This is the variance. Its square root is about 1.55 buns, the **standard deviation**, and because it says how widely the numbers are scattered, we shall call it the spread.

Now let many customers turn the wheel, and count all the buns together. Each picture below shows the chances of the total, with a bar for each number. They were calculated and not turned. A new total comes from an old total and one more turn. After two turns, for example, the total 1 comes from 0 and then 1, or from 1 and then 0, so its chance is $\frac35\cdot\frac15+\frac15\cdot\frac35=\frac6{25}$. A machine adds up such pairs quickly.

![Figure 3. The total number of buns after 1, 5, 20 and 100 turns of the wheel.](figs/03-en.svg)

After one turn there are three bars and no hill anywhere. After five it looks like a mouth with missing teeth. After twenty it has a back, with a long tail on the right. And after a hundred turns it stands there, smooth and round, as if it had been poured through the funnel.

::: {.verse}
**The Beetle in Box Twelve**

| A beetle took box number twelve,
|     Because the rent was low.
| "The middle ones are far too full,
|     And there's a view, you know.
|
| "To visit me, a grain must turn
|     Right, right, at every pin.
| Four thousand grains may start above:
|     About one tumbles in.
|
| "So bring your sand or bring your buns,
|     And let them fall or spin:
| The middle place will soon be fat,
|     The outer places thin."
:::

## A ruler that grows

It is hard to compare the hills as they stand. The hill of 100 turns lies around 100, and the hill of 400 turns lies around 400 and is wider. But we know exactly how they move. Means add, so the mean of $n$ turns is $n\cdot1$. The turns are independent, and for independent numbers the variances add too, so the variance of $n$ turns is $2.4\cdot n$, and the spread is $1.55\cdot\sqrt n$.

| Turns | Mean of the total | Spread of the total |
|---:|---:|---:|
| 1 | 1 | 1.55 |
| 25 | 25 | 7.75 |
| 100 | 100 | 15.5 |
| 400 | 400 | 31.0 |

For four times as many turns the middle goes four times as far, and the hill is only twice as wide. So let the ruler grow with the hill. Put its zero under the middle, and make one step of it as long as one spread. Suppose that a hundred turns gave 131 buns. This is 31 buns above the mean of 100, and $31/15.5=2$. We say: the total lies 2 spreads above its middle. Written for a sum $S_n$ of $n$ numbers with the mean $\mu$ and the spread $\sigma$, this is the **standardized sum**:

$$Z_n=\frac{S_n-n\mu}{\sigma\sqrt n}$$

The letters are Greek, *mu* and *sigma*, and they mean nothing more than the 1 and the 1.55 of the wheel. Whatever numbers we started with, $Z_n$ has the mean 0 and the spread 1. Now the hills can be laid on top of one another.

![Figure 4. Three hills on the new ruler: the board with twelve rows of pins, twenty-five turns of the wheel, and the sum of five dice. The area of the bars is 1 in each picture. The line is the same curve three times.](figs/04-en.svg)

The curve over the three heaps is an old acquaintance from chapter 6, the **normal curve**. Its name is unlucky, because in daily life the opposite of normal is strange. The wheel is not strange, it only has another law. In Figure 4 its bars still lean to the left of the curve at the top, and with more turns this becomes less and less.

## The same hill every time

What Figure 4 shows for three heaps is true for very many. Take numbers that are independent and all have one and the same law, with a mean $\mu$ and a spread $\sigma$ that is a finite number and not 0. Then for each $x$ the chance that $Z_n$ is at most $x$ comes nearer and nearer to the area under the normal curve to the left of $x$, when $n$ grows. This is the **central limit theorem**. We take it on trust for a while. In 11.3 we shall see the reason for coins, and in 11.5 for the wheel.

In the limit only two things about the numbers count, the mean and the spread. Their shape decides how fast the hill comes: a few dice are enough, and the lopsided wheel needs more turns. But then one table is enough for all of them:

| Within | The normal curve | 100 turns of the wheel | 20 dice |
|---|---:|---:|---:|
| 1 spread of the middle | 68.3% | 68.2% | 67.2% |
| 2 spreads | 95.4% | 95.2% | 95.8% |
| 3 spreads | 99.7% | 99.7% | 99.7% |

![Figure 5. Areas under the normal curve. About 68 of 100 lie within one spread, 95 within two, and 99.7 within three.](figs/05-en.svg)

The market master listened to all this with the face of a man who has thirteen boxes of sand and one customer, a beetle. He wanted to know one thing. Each morning a hundred people turned the wheel. How many buns must the baker bring, so that they are nearly always enough?

Oliver had the answer before the question was over: four hundred, because each of them can win four. That is always enough, but it is far too many. That all hundred win four has the chance $1/5$, multiplied by itself a hundred times, and nobody will ever see such a morning.

Alice took two spreads. To the right of 2 the normal curve leaves an area of about 0.023, which is one morning in 44. Two spreads above the middle is $100+2\cdot15.5=131$ buns. When the chances of a hundred turns are added one by one, more than 131 buns are needed on one morning in 41. The hill had been nearly right, and it had needed only the numbers 1 and 1.55. The market master wrote on his slate: *131 buns.* After a moment he added: *Nearly always.*

## The lazy wheel

The next morning only one bun was gone, although a hundred people had been there. On the day after, all 131 were gone before the first clock struck, and the baker was hiding in the flour. The market master had found out that a hundred turns are hard work for a wheel. So he turned it once, early, and gave each of the hundred customers what it showed.

![Figure 6. A hundred turns for a hundred customers, and one turn for all of them. The mean is 100 buns in both cases.](figs/06-en.svg)

The mean is still 100 buns. But now the total can only be 0, 100 or 400, with the chances 3/5, 1/5 and 1/5. It has the shape of a single turn, a hundred times as large, and no crowd of customers will ever make a hill of it. The hundred numbers have the same law, but they are not independent. In a sum of independent numbers, a large one is usually balanced by small ones. Here all hundred are large at the same time.

"One bun was gone," Alice said. "And the total can't be 1." So all three looked at the beetle, and it looked at the view.

## The road so far

![Figure 7. The way from the slate to the hill, and the question that is left.](figs/07-en.svg)

::: {.verse}
**What the Hill Remembers**

| Add up the numbers, one by one,
|     Each from a turn of its own.
| Take off the middle, and measure the rest
|     In spreads, and in spreads alone.
|
| The holes and the bumps of a single turn
|     Fade out as the sum grows tall.
| The mean and the spread are remembered still,
|     And the rest hardly counts at all.
|
| But turn only once for a hundred guests,
|     And you wait for the hill in vain:
| It is one turn in a very large coat,
|     With its holes and its bumps again.
:::

The slate now said that the heap was "nearly" the hill. The market master looked at this word for a long time. He sold by weight, by length and by the dozen, and he had never sold anything by the nearly. How does one measure whether a heap of bars and a smooth curve are nearly the same?

## The mathematical secret

> **The central limit theorem.** Let $X_1,X_2,\dots$ be independent and have the same law, with the mean $\mu$ and the variance $\sigma^2$, where $0<\sigma^2<\infty$. Let $S_n=X_1+\dots+X_n$ and
>
> $$Z_n=\frac{S_n-n\mu}{\sigma\sqrt n}.$$
>
> Then for each real $x$, when $n\to\infty$:
>
> $$\mathbb P(Z_n\le x)\ \to\ \Phi(x)=\int_{-\infty}^x\varphi(t)\,dt,\qquad \varphi(t)=\frac{1}{\sqrt{2\pi}}\,e^{-t^2/2}.$$
>
> **How one uses it.** For large $n$: $\ \mathbb P(S_n\le a)\approx\Phi\left(\dfrac{a-n\mu}{\sigma\sqrt n}\right)$.

How to read the signs: $X_1$ is the result of the first turn, $X_2$ of the second, and $S_n$ is the total of $n$ turns. The sign $\mathbb P$ is read "the chance that". The small Greek letter $\varphi$, *phi*, is the height of the normal curve, and the capital $\Phi$ is the area under it from far on the left up to $x$. This is what the integral sign says. The arrow means that the difference becomes as small as one likes, if $n$ is large enough. And $\sigma^2<\infty$ says that the variance is a finite number. There are laws for which it is not, and we meet one in 11.6.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Equal ways, unequal boxes | One way to box 12, 924 ways to box 6 | Find the right model before one counts |
| Standardized sum | A ruler whose step is one spread | Compare sums of any size |
| Central limit theorem | Pins, buns and dice under one curve | Calculate with a sum of which one knows only the mean and the spread |
| 68, 95, 99.7 | Three bands under the hill | Say quickly if a result is unusual |
| Independence | One turn for a hundred customers | See when there will be no hill |

## Think about it

1. On another board the pins are bent, and a grain goes to the right with the chance 3/4. Around which box will the hill of twelve rows stand?
2. A cart carries 400 sacks. Each sack weighs 50 kilograms on average, with a spread of 2 kilograms, and the sacks are independent. Which total weight lies two spreads above the middle?
3. The wheel has been turned a million times. Will the numbers 0, 1 and 4 now come in the shape of a hill?

::: {.answers}
**Answers.** 1. Around box 9, because the mean number of steps to the right is $12\cdot\frac34=9$. 2. The mean is $400\cdot50=20\,000$ kilograms, and the spread is $2\cdot\sqrt{400}=40$ kilograms, so it is $20\,080$ kilograms. If each sack were 2 kilograms too heavy, it would be $20\,800$, but independent sacks hardly ever agree like that. 3. No. A single turn stays as it is, and in a long row about three turns in five show 0. The theorem speaks of the total of many turns.
:::

## History notes

**Shot instead of sand.** In his book of 1889, Francis Galton describes a frame with a glass front, a funnel, rows of pins and a row of compartments. Small shot runs out of the funnel and, as he writes, "scampers deviously down through the pins in a curious and interesting way". The heap below has closely the same shape each time. He explains it by "a number of small and independent accidents" that befall each shot. Two pages later he calls the law of this curve "the supreme law of Unreason". He notes that the heap would come nearer to the normal curve if there were many more rows of pins, smaller shot and narrower compartments.

*Source: F. Galton, Natural Inheritance, Macmillan, 1889, pages 63 to 66.*
