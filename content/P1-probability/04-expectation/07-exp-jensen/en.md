---
title: The Mean of the Squares
form: 2
quote: "Hail does not break the average pane. It breaks big ones and small ones, and I have to carry them all."
by: "The glazier, about his bill"
---

The glazier charged one penny for a square span of glass. (A span is the width of a spread hand.) All his panes are squares, the small ones with a side of 1 span and the large ones with a side of 3. Hail breaks the one kind as often as the other. So what does a broken pane cost on average?

"The mean side is 2 spans," said the first clerk. "A pane with the side 2 has 4 square spans. Four pennies!"

"A small pane costs 1 penny and a large one 9," said the second clerk. "The mean of 1 and 9 is 5. Five pennies!"

Both had calculated without a mistake, and both had taken a mean and a square, only in another order. On the desk lay the bill for one small and one large pane. The glazier had cut 1 and 9 square spans, 10 together, and so he wanted 10 pennies for the two, and not 8.

![Figure 1. Above are the two real panes with 1 and 9 square spans. Below are two panes with the mean side, which nobody has ordered.](figs/01-en.svg)

So the second clerk was right, as we have known since 4.4: to find the mean of a new value, one calculates the new value in each case and weighs then. The first clerk had the *square of the mean*, and what is needed is the *mean of the squares*. The question is whether his mistake has a direction. Was it bad luck that he got too little?

## One step up, one step down

For the square, we can already prove it. In 4.5 we saw that the variance is the mean of the squares minus the square of the mean. The variance is itself a mean of squares, so it is never below 0. Hence the mean of the squares is never the smaller one. For the panes the difference is $5-4=1$, and that is the variance: both sides are 1 span away from 2.

But this tells us only *that* it is so. The prices show why. Start with the side 2 and the price 4. One span more, and the price rises by 5 pennies, to 9. One span less, and it falls by only 3, to 1. The way up brings more than the way down takes. If half the panes go up and half go down, the mean price is $\frac12\cdot5-\frac12\cdot3=1$ penny above 4.

The curve of the prices shows the same. It is bent like a bowl.

![Figure 2. The curve of the square. The mean of the two prices lies in the middle of the straight line, at 5, and the curve below it has only the height 4.](figs/02-en.svg)

Mark the two real panes on the curve, and draw a straight line from one to the other. In the middle of the line is the mean of both: side 2, price 5. Below it is the curve, at 4. If the curve is a bowl, the line between any two of its points never runs below it. Such a curve is called **convex**.

## A stick under the bowl

What if there are three kinds of panes, or a hundred, or a side that can be any number? Then one line between two points is not enough. We need something that holds for all weights at once, and that is a stick.

Hold a straight stick from below against the bowl so that it touches the curve exactly over the mean. How steep must it be? For the square and the mean 2, the price falls by 3 on the span to the left and rises by 5 on the span to the right. Take half a span instead: the price falls from 4 to $2.25$, that is $3.5$ for a whole span, and it rises to $6.25$, that is $4.5$ for a whole span. With a tenth of a span the numbers are $3.9$ and $4.1$. Only one slope lies between all these numbers, and it is 4.

So the stick is the line $4x-4$. It rises by 4 for each span, and at 2 it has the height 4, like the curve. Everywhere else the curve lies higher, for

$$x^2-(4x-4)=(x-2)^2\ge0$$

![Figure 3. The stick touches the bowl at the mean. Every weight on the bowl lies on the stick or above it.](figs/03-en.svg)

Now replace each price on the bowl by the price on the stick. None becomes larger by that, so the mean does not become larger either. And for a straight line the mean is easy, as we know from 4.4: the mean of $4X-4$ is $4\cdot2-4=4$, that is, the height of the stick at the mean. There it touches the bowl. So we have

**the height of the bowl at the mean = the mean on the stick, and this is at most the mean on the bowl.**

| Side | On the bowl | On the stick | The bowl is higher by |
|---|---:|---:|---:|
| 1 | 1 | 0 | 1 |
| 3 | 9 | 8 | 1 |
| Mean | 5 | 4 | 1 |

Nothing in this thought asks how many weights there are, or whether they are hooks or a board. It only needs a stick, and each bowl has one at every point between its ends. For the square we found a free slope between the numbers on the left, 3 and $3.9$, and the numbers on the right, $4.1$ and 5. It is the same for every bowl: a line from the point to the left is never steeper than a line from the point to the right. If it were steeper, the point would lie above the straight line between the two other ends, and the curve would not be a bowl. So there is always a slope in between. This is **Jensen's inequality**:

$$\varphi(\mathbb{E}[X])\le\mathbb{E}[\varphi(X)]\qquad\text{for each convex curve }\varphi$$

(The sign $\varphi$ is a Greek f, read "phi". It stands for the curve.)

When are the two equal? Only when all the weight lies on the stick. If the glazier charges by the straight line $3x+2$, a small pane costs 5 pennies and a large one 11, with the mean 8, and the mean side costs $3\cdot2+2=8$ too. With the square there is one place only where bowl and stick touch, and so equality needs a single value, a spread of 0.

::: {.verse}
**The Bowl and the Stick**

| Lay weights in a bowl, on the left and the right,
| And where they will balance, the bowl has less height.
| Now hold from below a straight stick to the bowl:
| It touches one point, and it carries the whole.
|
| Now turn the bowl over: what lay there before
| Below is above now, and less becomes more.
| So look at the bend before taking a mean,
| And say which is larger when that has been seen.
:::

## The postman and the wind

"What have I to do with glass?" asked the postman. "I walk." His round is 12 kilometres long. With the wind behind him he walks 6 kilometres an hour, and against the wind 3. One is as frequent as the other. His mean speed is $4.5$, and Mr Edmund had calculated that $\frac{12}{4.5}$ hours, 2 hours and 40 minutes, must be his mean time. For years he had complained that the postman was late.

But the round takes 2 hours on the good days and 4 hours on the bad ones, and the mean of these is 3 hours. So the postman was never late. Mr Edmund had calculated the time at the mean speed, and this is not the mean time.

The curve $\frac{12}x$ is a bowl too, as long as $x$ is above 0, and we can show it with sticks. The line $\frac{24}m-\frac{12x}{m^2}$ touches the curve at the speed $m$, and the curve is never below it:

$$\frac{12}x-\Bigl(\frac{24}m-\frac{12x}{m^2}\Bigr)=\frac{12(x-m)^2}{m^2x}\ge0$$

So the time at the mean speed is never more than the mean time, whatever the wind does. Mr Edmund did not complain about the post for almost a week.

![Figure 4. The time of the round for each speed. The mean time is 3 hours, and the curve at the mean speed is lower.](figs/04-en.svg)

If the curve is a hill, everything is turned over, and the stick lies on top. The square root is such a hill. Two panes with the areas 1 and 9 have the mean area 5, and a pane of this area has the side $\sqrt5\approx2.24$. But the mean side is only 2.

| What | Curve | The curve at the mean, $\varphi(\mathbb{E}[X])$ | The mean on the curve, $\mathbb{E}[\varphi(X)]$ |
|---|---|---:|---:|
| Price from the side: 1, 3 | bowl | 4 | 5 |
| Time from the speed: 3, 6 | bowl | $2\frac23$ | 3 |
| Price $3x+2$: 1, 3 | line | 8 | 8 |
| Side from the area: 1, 9 | hill | $\approx2.24$ | 2 |

If you forget the direction, do not learn it by heart. Take the square and the values $-1$ and $1$. The mean is 0, and its square is 0. The mean of the squares is 1. For a bowl, the mean on the curve is the larger one.

## A bowl must be a bowl everywhere

There is one more condition, and it is easily lost. Take the cube $x^3$, which rises steeper and steeper on the right. For 1 and 3 the mean is 2, its cube is 8, and the mean of 1 and 27 is 14. It behaves like a bowl. For $-1$ and $-3$ the mean is $-2$, its cube is $-8$, and the mean of $-1$ and $-27$ is $-14$. Now the mean on the curve is the *smaller* one! To the left of 0 the cube is a hill. So the curve must be a bowl on a whole stretch that contains all the values, and it is not enough to look near the mean.

![Figure 5. The cube is a hill on the left and a bowl on the right, and so the line runs below it or above it.](figs/05-en.svg)

## The road so far

![Figure 6. The way from a quarrel over a bill to the stick under the bowl.](figs/06-en.svg)

The glazier got his 10 pennies, and the first clerk got a piece of advice: take the mean last.

Mr Edmund wanted to do it properly for the letters too, and so he sat over a new task. On how many mornings, on average, does a letter lie in the postman's bag? He had a table with days and chances, he multiplied every day by its chance and added, and after an hour he had the number. "I do not multiply," said the postman. "Every morning I count what is still in the bag. In the end I add these up." He had needed three minutes, and he had the same number. How can counting what is left replace a mean?

## The mathematical secret

> A curve $\varphi$ is **convex** on an interval if the straight line between any two of its points there never runs below the curve.
>
> **Jensen's inequality:** let $\varphi$ be convex on an open interval that contains all values of the random variable $X$, and let $X$ and $\varphi(X)$ have a finite mean (the expected value). Then
>
> $$\varphi(\mathbb{E}[X])\le\mathbb{E}[\varphi(X)]$$
>
> For a hill (a **concave** curve) the sign is turned round.
>
> **Examples:**
>
> $$(\mathbb{E}[X])^2\le\mathbb{E}[X^2]\qquad\frac1{\mathbb{E}[X]}\le\mathbb{E}\Bigl[\frac1X\Bigr]\ \text{if }X>0$$

For a bowl, the curve at the mean is at most the mean on the curve. The first example says again that a variance is never negative. The second one belongs to the postman.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Mean last | The bill of the glazier | Calculate first, then weigh |
| Convex | A bowl under a straight line | See the direction of the mistake |
| Jensen's inequality | A stick that touches at the mean | One reason for any number of weights |
| Concave | The bowl turned over | The other direction |
| Test with $-1$ and $1$ | 0 is less than 1 | Find the direction again |

## Think about it

1. The four values 1, 2, 3, 4 have the same chance. Calculate the square of the mean and the mean of the squares. What is the difference called?
2. The curve $\lvert x\rvert$ has a corner at 0. Which sticks touch it there from below? For which random variables are $\lvert\mathbb{E}[X]\rvert$ and $\mathbb{E}[\lvert X\rvert]$ equal?
3. A random variable is always above 0, and someone calculates $\mathbb{E}\bigl[\frac1X\bigr]$ as $\frac1{\mathbb{E}[X]}$. Is his result too large or too small? When is it right?

::: {.answers}
**Answers.** 1. The mean is $2.5$ and its square $6.25$. The mean of 1, 4, 9, 16 is $7.5$. The difference is $1.25$, the variance. 2. All sticks through the corner with a slope from $-1$ to $1$. The two are equal if all the weight lies on one side of 0 (or at 0), for then it lies on one straight arm of the curve. 3. It is too small, or at most equal, because $\frac1x$ is a bowl for $x>0$. It is right only if $X$ has almost surely one single value.
:::

## History notes

**Mathematics after office hours.** Johan Jensen, born in 1859 in Nakskov in Denmark, never had a position at a university. From 1881 he worked for the telephone company in Copenhagen, and from 1890 he was the head of its technical department. He did mathematics in his spare time. In 1905 he published a paper in Danish on convex functions and mean values, and in 1906 a French one. In it he showed that many older inequalities between means are special cases of a single one, which has his name today.

*Source: MacTutor, University of St Andrews: Johan Ludwig William Valdemar Jensen; Earliest Known Uses of Some of the Words of Mathematics, entry "Jensen's inequality".*
