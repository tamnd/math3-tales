---
title: They Go Up Together
form: 2
quote: "On Friday I went up, and the lemonade was sold out. I have been asked about it twice."
by: "A kite with a long tail"
---

Alice had asked for one number, and Professor Abel came with a pair of scissors and two sheets of coloured paper. He put them on the round table in the loft, the blue sheet on the left and the orange one on the right, and asked for five days.

The kite maker had five. From Monday to Friday she had let the same kite go up on the same string. Each time she had written down the wind $X$ in metres per second and the height $Y$ in tens of metres. On Monday the wind was 1 and the height 3, which is thirty metres. On Tuesday it was 2 and 6, on Wednesday 3 and 2 (the kite was wet), on Thursday 4 and 5, and on Friday 5 and 9.

More wind, more height. On the whole this is true, but from Tuesday to Wednesday the wind grew and the kite fell. How much do these two rows go up together? And what does one cut out to see it?

![Figure 1. Five days, two sheets of paper and a pair of scissors.](figs/01-en.svg)

## A rectangle for each day

Oliver multiplied wind and height for each day. The products are 3, 12, 6, 20 and 45, and their mean is $\frac{86}5=17.2$. That is a large number. But the winds and the heights are all positive, so the products are positive too, even if the kite takes no notice of the wind at all.

One must ask each day if it is above the usual or below. The mean wind is 3 and the mean height is 5. Friday has 2 more wind than usual and 4 more height. Monday has 2 less wind and 2 less height. Both days speak for "together", and in both cases the product of the two deviations is positive, since minus times minus is plus. On Tuesday the wind is 1 below its mean and the kite 1 above. There the product is $-1$.

| Day | Wind $X$ | Height $Y$ | Deviations | Product |
|---|---:|---:|---:|---:|
| Monday | 1 | 3 | −2 and −2 | 4 |
| Tuesday | 2 | 6 | −1 and 1 | −1 |
| Wednesday | 3 | 2 | 0 and −3 | 0 |
| Thursday | 4 | 5 | 1 and 0 | 0 |
| Friday | 5 | 9 | 2 and 4 | 8 |

For this Professor Abel had brought his paper. Draw a cross through the point with both means. Each day gives a rectangle between this cross and its own point. If the product is positive, it is cut from the blue sheet, and if it is negative, from the orange one.

![Figure 2. The rectangles of the five days. Blue counts as plus and orange as minus. Two days have no area.](figs/02-en.svg)

The blue paper is $4+8=12$ and the orange 1. So $12-1=11$ remains, and the mean over five days is $\frac{11}5=2.2$. This is the **covariance** of $X$ and $Y$. Written with means (take one of the five days at random, each with the chance $\frac15$) it is

$$\operatorname{Cov}(X,Y)=E\bigl[(X-E[X])(Y-E[Y])\bigr].$$

If it is positive, the two go up together on the whole. If it is negative, the one goes up when the other goes down. If one puts $X$ in the place of $Y$, all rectangles are blue squares, and out comes the variance of Chapter 4.

Oliver's 17.2 is of use too. Multiply the bracket out. There are four parts, $XY$, then $-X\cdot E[Y]$ and $-E[X]\cdot Y$, and $+E[X]E[Y]$. Take the mean of each. The two middle parts give $-E[X]E[Y]$ each, and the last one gives $+E[X]E[Y]$. Twice minus and once plus is once minus:

$$\operatorname{Cov}(X,Y)=E[XY]-E[X]\,E[Y].$$

Here this is $17.2-3\cdot5=2.2$, without any scissors.

And if two numbers are independent? Then each chance in the table is a product, and the mean of $XY$, the sum of all $x\,y\,p(x)\,q(y)$, falls apart into the sum of the $x\,p(x)$ times the sum of the $y\,q(y)$. So $E[XY]=E[X]E[Y]$, and the covariance is 0.

## The same days in metres

Is 2.2 much or little? Write the heights in metres, 30, 60, 20, 50, 90. Nothing has changed in the sky, but every deviation of the height is ten times larger, and the covariance is 22.

So one measures each deviation by what is usual for it, by the standard deviation. The squares of the wind deviations are 4, 1, 0, 1, 4 with the mean 2. For the height they are 4, 1, 9, 0, 16 with the mean 6. Divide by the roots of both:

$$\rho(X,Y)=\frac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}}=\frac{2.2}{\sqrt{12}}\approx0.64.$$

The letter is the Greek "rho", and the number is the **correlation**. In metres there is a 10 above and a 10 below, and it stays 0.64.

It can never be larger than 1 or smaller than $-1$. To see it, guess the height from the wind with a line. The guess has an error, and the mean square of an error is never below 0. This is all that the proof needs. The line goes through the cross with the slope $t$. Write $U$ for the deviation of $X$ and $V$ for that of $Y$. The mean square of the error is

$$\begin{aligned}E[(tU-V)^2]&=t^2\operatorname{Var}(X)\\&\quad{}-2t\operatorname{Cov}(X,Y)+\operatorname{Var}(Y).\end{aligned}$$

This holds for every slope. Take $t=\frac{\operatorname{Cov}(X,Y)}{\operatorname{Var}(X)}$. Then the right side is $\operatorname{Var}(Y)-\frac{\operatorname{Cov}(X,Y)^2}{\operatorname{Var}(X)}$. This too is a mean of squares, so it is not negative. Then $\operatorname{Cov}(X,Y)^2$ is at most $\operatorname{Var}(X)\operatorname{Var}(Y)$, and that means $\rho^2\le1$. It is 1 only if the error is always 0, so that all points lie on a line.

![Figure 3. Three clouds of 120 points. The correlation says how close they lie to a line and if it rises or falls.](figs/03-en.svg)

How steep the line is, the correlation does not say. If a second kite always flies at a tenth of the height of the first one, then their correlation is 1, the same as for two kites at equal heights.

## What the hook had felt

Now to the question with which Alice had come. Two small kites hang on one hook, each with a flat pull between 0 and 1. With the deviations $U$ and $V$ again, the variance of the sum is the mean of the square of $U+V$, and this square is $U^2+V^2+2UV$. So

$$\begin{aligned}\operatorname{Var}(X+Y)&=\operatorname{Var}(X)+\operatorname{Var}(Y)\\&\quad{}+2\operatorname{Cov}(X,Y).\end{aligned}$$

A flat pull has $E[X^2]=\int_0^1x^2\,dx=\frac13$ and the mean $\frac12$, so its variance is $\frac13-\frac14=\frac1{12}$.

| The winds | The pair | Covariance | Variance of the sum |
|---|---|---:|---:|
| the same | $Y=X$ | $\frac1{12}$ | $\frac4{12}$ |
| separate | independent | 0 | $\frac2{12}$ |
| opposite | $Y=1-X$ | $-\frac1{12}$ | 0 |

So only the covariance makes the difference between a wild day of the hook and a dull one.

The kite maker found a use for it at once. She measures each spar four times and takes the mean. If the four errors are independent, each with the variance $v$, then their sum has the variance $4v$. The mean is a quarter of the sum. A quarter of a number has a quarter of the deviation, and the square of this is a sixteenth, so the variance of the mean is $\frac{4v}{16}=\frac v4$. The standard deviation is halved.

But suppose that she takes a tape at random from a drawer in which some tapes are a little too long and others a little too short, and that the error comes only from the tape. If she uses this tape four times, she makes the same error four times. The mean has this error too, with the variance $v$, and even a hundred measurements with this tape do not help.

![Figure 4. The same two kites. The bars show the variance of the sum in twelfths.](figs/04-en.svg)

## The kite that moved aside

Over the pier the kite maker let one last kite go up. In this wind it stood either one step to the left of the pier, or straight above it, or one step to the right, and each of the three was as likely as the others. Let $X$ be this drift, with the values $-1$, 0 and 1. The harbour master, who wanted to know only if the pier was free, noted the distance from the middle: $Y=1$ if the kite was at the side, and $Y=0$ if not.

"Here the number must be large," said Oliver. "I can calculate his $Y$ from my $X$, and I am always right." In fact $Y=X^2$.

The mean of $X$ is 0. The product $XY$ is $-1$, 0 or 1, each with the chance $\frac13$, and its mean is 0. So

$$\operatorname{Cov}(X,Y)=0-0\cdot\tfrac23=0.$$

They looked at it for some time. On the left the kite says that a larger $X$ goes with a smaller $Y$, and on the right that it goes with a larger one. The cross stands at $(0,\frac23)$, so both rectangles are 1 wide and $\frac13$ high. One is orange and one is blue, and they cancel.

![Figure 5. The drift and the distance. The best line through the three points is level, and yet the drift tells the distance.](figs/05-en.svg)

Independent they are not. The kite stands in the middle with the chance $\frac13$, and that is one and the same event for $X=0$ and for $Y=0$. So $P(X=0,\,Y=0)=\frac13$, while the product of the edges is $\frac13\cdot\frac13=\frac19$. One of these numbers knows everything about the other, and their covariance is 0. It answers only one question, how much of the matter is a line.

::: {.verse}
**Left and Right**

| It hung on the left, and the master wrote one.
|     It hung on the right, and a one it was still.
| It hung in the middle, the distance was none.
|     Each time I knew well what would come from his quill.
|
| We cut out the left side, an orange one came,
|     We cut out the right side, and that one was blue.
| We laid them together, their size was the same,
|     So blue minus orange was nought for the two.
:::

## Kites and lemonade

At the pier there is a stall with lemonade. On days with many kites it sells much, and on days with few kites little. The correlation is close to 1. Oliver wanted to let up more kites, for the good of the stall. But a kite makes nobody thirsty, and lemonade does not lift a kite. On fine days in summer people come to the pier, and they bring kites and thirst.

A correlation says that two rows go together. Why they do so it does not say. It can be the first that moves the second, or the second the first, or something else that moves both, and with only a few days it can be chance.

## The road so far

![Figure 6. From five days to a zero that hides a square.](figs/06-en.svg)

In the evening the round table was full of paper, so the kite maker took the broom to it. A straw came loose and fell right across the table, from edge to edge and a little further on both sides. Oliver laid a ruler along the piece between the edges. It was nearly as long as the table is wide. "Is that usual?" he asked. How does one throw a straw so that nobody can complain about the throw?

## The mathematical secret

> For $X$ and $Y$ with finite means of $X^2$ and $Y^2$:
>
> **Covariance:**
>
> $$\begin{aligned}\operatorname{Cov}(X,Y)&=E\bigl[(X-E[X])(Y-E[Y])\bigr]\\&=E[XY]-E[X]\,E[Y].\end{aligned}$$
>
> $$\begin{aligned}\operatorname{Var}(X+Y)&=\operatorname{Var}(X)+\operatorname{Var}(Y)\\&\quad{}+2\operatorname{Cov}(X,Y).\end{aligned}$$
>
> **Correlation**, if neither variance is 0:
>
> $$\rho(X,Y)=\frac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}},\qquad-1\le\rho\le1.$$
>
> It is 1 or $-1$ exactly if $(X,Y)$ lies almost surely (with the chance 1) on one line that rises or falls.
>
> **One way only:** if $X$ and $Y$ are independent, then $\operatorname{Cov}(X,Y)=0$. From $\operatorname{Cov}(X,Y)=0$ it does not follow that they are independent.

The finite means are needed so that all these numbers exist. The bound $\rho^2\le1$ is the inequality of Cauchy and Schwarz from the volume on linear algebra (A1), with the covariance in the place of the dot product. For more than two numbers the variance of the sum is the sum of all variances and twice the covariance of each pair.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Covariance | Blue and orange rectangles round a cross | Say if two things go up together |
| Mean of the product minus product of the means | Oliver's 17.2 without 15 | Calculate it quickly |
| Correlation | Deviations measured by what is usual | Compare without units |
| Variance of a sum | A hook in the same wind and in opposite winds | See when errors shrink |
| Covariance 0 | A kite that moves aside, left or right | Do not take it for independence |
| Not a reason | Kites and lemonade | Look for a common cause |

## Think about it

1. A string ten metres long is cut in two at a place that varies. What is the correlation of the two lengths?
2. Two fair dice show $A$ and $B$. Let $X=A+B$ and $Y=A-B$. What is their covariance, and are they independent?
3. In Tuesday's line somebody changes the height from 6 to 11, and all other days stay as they are. Which mean changes, and what is the covariance now?

::: {.answers}
**Answers.** 1. If one part is $X$, the other is $10-X$. All points lie on a falling line, so it is $-1$. 2. $E[XY]=E[A^2-B^2]=0$, because both dice have the same law, and $E[Y]=0$. So the covariance is 0. They are not independent: if $X=12$, then $Y$ must be 0. 3. The mean height grows from 5 to 6. The products are $(-2)(-3)=6$, $(-1)(5)=-5$, 0, $(1)(-1)=-1$ and $(2)(3)=6$, together 6, so the covariance is $1.2$.
:::

## History notes

**The cubit and the stature.** In December 1888 Francis Galton reported on about 350 men whom he had measured in his laboratory in South Kensington. If a man's stature is one unit from the median, the value in the middle, his cubit, the length from the elbow to the finger tips, is on the average 0.26 units from its median. In the other direction it is 2.5 units of stature for one unit of cubit. The two numbers differ because the two lengths have different spreads. So he measured each length in units of its own spread, and then he got 0.8 both times. He called this co-relation. The product $0.26\cdot2.5=0.65$ is nearly the square of 0.8.

*Source: F. Galton, "Co-relations and their Measurement, chiefly from Anthropometric Data", Proceedings of the Royal Society of London 45, 1888, pages 135 to 145.*
