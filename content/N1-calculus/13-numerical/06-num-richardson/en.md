---
title: Two Wrong Answers Make a Better One
form: 2
quote: "I have looked through all forty pages. Subtraction is not mentioned."
by: "The man with the post bag"
---

Oliver was to throw his number away, and he would not. At breakfast on Saturday he put it beside his plate, 708.33 barrels, with two digits after the point now, and across the table lay Alice's, 697.02. Both had laid planks on the same nails, he two and she four. By noon the Water Office wanted the water of last Sunday's hour from one to two, measured straight and right to a tenth of a barrel.

"Mine is nearer," said Alice. "You can light the stove with yours."

The keeper likes peace at breakfast, and so he proposed the middle, 702.7. Is that better? On Friday they had seen that the curve of the flow sags. So planks on it always give too much, whether there are two of them or four. The true number lies below 697.02, and the middle lies above it. By making peace one only goes back towards the worse number.

![Figure 1. Both numbers are too high, and so is their middle. The true number lies somewhere to the left of both.](figs/01-en.svg)

How far below? That was the whole trouble. And they had no lath any more, and the Office does not accept bent rulers.

## Two clocks

Professor Abel put his spoon down and told them about two clocks. Both are ahead of the true time, and one of them is four times as far ahead as the other. The better one says five past twelve, and the worse one says twenty past. What time is it?

There are 15 minutes between them. If the better one is ahead by some error, the worse one is ahead by four such errors, and between them lie three. So one error is 5 minutes, and it is noon. Neither clock shows noon, but the two together tell it.

"And who tells me that it is four times as much?" asked Alice, and then she remembered who had told her. If the planks are half as long, the error is about a quarter. They had seen that on Friday, in the gaps between the planks and the curve. Oliver's planks are twice as long as hers, so his error is about four times hers.

$$\begin{gathered}708.33-697.02=11.31\\ 11.31:3=3.77\\ 697.02-3.77=693.25\end{gathered}$$

![Figure 2. The distance between the two numbers is three errors long. One more error to the left stands the better number.](figs/02-en.svg)

Oliver looked at this for a while. Then he said that his number had been needed, and that it had been needed because it was four times as wrong. He wanted to have that in writing.

He was right. If both errors had been the same, the numbers would have been the same too, and nobody could have learned anything from them. What helps is a worse number of which one knows by how much it is worse. This way of using it is called **Richardson extrapolation**. To find a number between two known ones is to interpolate. Here the number lies outside of both, and so the word is extrapolate. The rule is

$$\text{new}=\text{better}-\frac{\text{worse}-\text{better}}{3}$$

::: {.verse}
**Two Clocks**

| Both clocks are fast. The big one's lead
|     Is four times that of the small.
| It's five past noon on the small, I read,
|     And twenty past in the hall.
|
| The quarter hour that lies between
|     Is three times what I seek.
| So it is noon. And both have been
|     Of use to me all week.
:::

## A straight line through two wrong numbers

One can also draw it. The error is about a fixed number times the square of the width of the strips. So do not draw the numbers over the width, but over its square. Oliver's strips are half an hour wide, and the square is $\frac14$. For Alice's it is $\frac1{16}$. If the error were exactly this number times the square, all plank numbers would lie on one straight line, and at 0 this line would be at the true number. Nobody can lay planks of width 0. But one can draw the line through two points and see where it arrives.

![Figure 3. The plank numbers over the square of the width. The line through two of them reaches 0 at 693.25. The number of one single plank, 750, lies a little beside the line. The scale on the left starts at 680.](figs/03-en.svg)

The number of one plank is there too, and it is not quite on the line. The law with the square is not exact. Besides the part that goes with the square, each error has a small rest, and this rest shrinks faster when the strips get narrower. That such a law holds for each curve that is smooth enough, up to the ends, is a theorem of Euler and Maclaurin, and we take it on trust here.

## The ruler that is not allowed

Alice was still looking at the 693.25. She had seen it before. It stood on the wall outside, in the keeper's chalk, below the place where the lath had been. It was the number of the bent ruler.

Is that chance? Take three nails with the heights left, middle and right, and look at how much each nail counts.

| Mean height from | left | middle | right |
|---|---:|---:|---:|
| one plank | $\frac12$ | 0 | $\frac12$ |
| two planks | $\frac14$ | $\frac12$ | $\frac14$ |
| four times the two planks | 1 | 2 | 1 |
| minus the one plank | $\frac12$ | 2 | $\frac12$ |
| divided by 3 | $\frac16$ | $\frac46$ | $\frac16$ |

The last row is 1, 4, 1, divided by six, and that is Simpson's rule. (Better minus a third of the difference is the same as four times the better minus the worse, all divided by 3.) So they had the number of the lath without a lath.

![Figure 4. How much each nail counts, for one plank, for two planks and for their mixture. The mixture has the weights of the lath.](figs/04-en.svg)

The man with the post bag had left the rules of the Office on the bench, so that nobody should forget them. Professor Abel read them through, all forty pages. Bent rulers were forbidden in three places. About subtracting there was nothing.

## And once more

But is 693.25 right to a tenth? The keeper had to sign it, and he asked.

There was a third number, that of the single plank, 750. With Oliver's it can be mixed in the same way, and this gives 694.44. So now there are two mixed numbers, 694.44 and 693.25, and again one is worse and one is better. Can one do it again? Yes, but not with a 4. Mixed numbers are lath numbers, and Friday's factor for laths was about 16, when the strips are half as wide. So now the difference is 15 errors long:

$$\begin{gathered}694.44-693.25=1.19\\ 1.19:15\approx0.08\\ 693.25-0.08=693.17\end{gathered}$$

So the 693.25 was probably too high by 0.08, and the new number should be better than that. This is an estimate and no promise, for 16 is only about right.

And the readings themselves? They stand in the table to a tenth, so each can be wrong by 0.05. All these rules take a mean of the readings, in which no reading counts less than 0. So the result can move by 0.05 at most. With readings in whole barrels it could have been half a barrel, and no mixing takes such an error away. The keeper wrote 693.2, for the time being in pencil.

The numbers stand in a triangle. The first column comes from planks. In each further column a number is mixed from the one to the left of it and the one above that, as the arrows in Figure 5 show. The first mixing takes away the part with the square of the width, the next one the part with the fourth power, then comes the sixth. So the factors are 4, 16 and 64.

| Planks | Straight | Mixed with 4 | Mixed with 16 | Mixed with 64 |
|---:|---:|---:|---:|---:|
| 1 | 750 | | | |
| 2 | 708.3333 | 694.4444 | | |
| 4 | 697.0238 | 693.2540 | 693.1746 | |
| 8 | 694.1219 | 693.1545 | 693.1479 | 693.1475 |

The last row needs nine readings, and Professor Abel had worked out the four missing ones from his curve of Friday, 1,000 divided by the time. If this curve is the right one, the hour had 693.1472 barrels. So the eight planks alone are wrong by almost a whole barrel, and the end of their row by three ten-thousandths. Nobody measured anything new on the way from the left to the right. The first column is enough, because its errors follow a law.

![Figure 5. The triangle. Each number to the right is made from two numbers on its left. Below each one stands its error, in barrels.](figs/05-en.svg)

## Is the factor 4?

Oliver now wanted to mix everything. He took the example with the steep start from Friday, $1000\sqrt t$ from 0 to 1, where the planks give too little.

| Planks | Water | Gain on the row above |
|---:|---:|---:|
| 1 | 500.0 | |
| 2 | 603.6 | 103.6 |
| 4 | 643.3 | 39.7 |

With the factor 4 he got 656.5. The true number is 666.7. The mixture is better than the planks, but it is wrong by 10 barrels, and nothing about it looks wrong.

One could have seen it before mixing. If each error is a quarter of the one above, the errors are 16, 4 and 1 of something. Then the steps between the numbers are 12 and 3, and each step too is a quarter of the one above. So divide the steps. For the river it was $41.67:11.31$, about 3.7, and that is near to 4. Here it is $103.6:39.7$, and that is 2.6. So here the factor is not 4.

The steps can tell this without the true number, and that is what makes them useful: three plank numbers are enough for a test. It is a test and no proof, but whoever leaves it out does not notice when the law is another one. And where would the right factor come from? At a steep start like that of $\sqrt t$ the error goes with the power $h^{1.5}$ of the width and not with $h^2$. We take this on trust too. If $h$ is halved, the error gets $2^{1.5}\approx2.83$ times smaller. If one mixes with 2.83 in place of 4, one gets about 665.

![Figure 6. The steep start, drawn over the square of the width. The points do not lie on a line, and the line through two of them misses the true number by 10. The scale starts at 580.](figs/06-en.svg)

## The road so far

![Figure 7. Two wrong numbers and a law for their errors give a better one. First comes the question whether the law holds. If it does, one can do the same again. If it does not, one looks for the right factor.](figs/07-en.svg)

It was twenty past ten when the keeper wrote the 693.2 over in ink and put it into an envelope. On the other days the number had come at the last moment, and now there was an hour and forty minutes left over. He oiled the bell and the hinge of the kitchen door. Oliver had got his piece of paper, and on it stood in the keeper's hand that 708.33 had been wrong in a useful way.

Then the keeper looked at the calendar. Tomorrow was Sunday, the Office was closed, and he had no question for noon. What does one do with four people, two brass boxes and a kitchen, when nobody needs a number?

## The mathematical secret

> **Richardson extrapolation.** Let $T(h)$ be numbers that depend on a width $h$, with
> $$T(h)=I+c\,h^p+\text{a rest that shrinks faster than }h^p$$
> Here $I$ is the true number, $p>0$ is known, and $c$ does not depend on $h$. Then
> $$\frac{2^p\,T\bigl(\frac h2\bigr)-T(h)}{2^p-1}=I+\text{a rest that shrinks faster than }h^p$$
>
> **The triangle.** Let $R_{k,0}$ be the number of the trapezoidal rule with $2^k$ pieces, and for $1\le j\le k$ let
> $$R_{k,j}=\frac{4^j\,R_{k,j-1}-R_{k-1,j-1}}{4^j-1}$$
> The column $j=1$ is Simpson's rule. If $f$ has continuous derivatives of all orders on $[a,b]$, then the errors in the column $j$ shrink at least as fast as $h^{2j+2}$.

How to read the signs: $T(h)$ is the worse number and $T\bigl(\frac h2\bigr)$ the better one. The number $2^p$ is the factor by which the error gets smaller when $h$ is halved. For planks $p=2$ and the factor is 4. In $R_{k,j}$ the first index counts the rows and the second one the columns, both from 0.

Why does the first part hold? Put the law in twice. Four times the better number, for $p=2$, is $4I+4c\cdot\frac{h^2}4$ plus a rest, and this is $4I+c\,h^2$ plus a rest. Take away $T(h)=I+c\,h^2$ plus a rest. What remains is $3I$ plus a rest. The number $c$ is gone, and nobody had to know it.

The law for the planks is the formula of Euler and Maclaurin, which we take on trust, and the claim about the columns rests on it. It says that for a smooth $f$ the error has only even powers of $h$, first $h^2$, then $h^4$, then $h^6$. The first of them has the number $c=\frac1{12}\bigl(f'(b)-f'(a)\bigr)$. Each column of the triangle takes one power away.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The difference shows the error | Two clocks, 15 minutes apart, are 3 errors apart | To repair a number without knowing the truth |
| The middle does not help | Both numbers lie on the same side | Not to make peace too early |
| Over the square of the width | A straight line that goes on to 0 | To see why it works |
| Mix two planks with one | 1, 4, 1 | Simpson's rule without a lath |
| The triangle | From left to right with 4, 16, 64 | Many digits from few readings |
| Divide the steps | 3.7 is near 4, and 2.6 is not | To test the law first |

## Think about it

1. A number is 10 at the width 1 and 7 at the width $\frac12$. What is the better number, if the error goes with the square of the width? And if it goes with the width itself?
2. Work out $T_1$ and $T_2$ for $x^3$ from 0 to 2 and mix them with 4. The true area is 4. Did you expect what you got?
3. For the widths 1, $\frac12$ and $\frac14$ a rule gives 20, 14 and 11. Which factor belongs to it, 2 or 4? Mix the last two numbers with this factor.

::: {.answers}
**Answers.** 1. With the square the factor is 4: $7-\frac33=6$. With the width itself it is 2: $7-\frac31=4$. The same two numbers, and another law gives another answer. 2. $T_1=\frac22(0+8)=8$ and $T_2=5$, so the mixture is $5-\frac33=4$. It is exact, because it is Simpson's rule, and this is right for cubics. 3. The steps are 6 and 3, so the factor is about 2. The mixture is $11-\frac31=8$. The first two numbers give $14-\frac61=8$ as well, and this speaks for the 2.
:::

## History notes

**Older than its name.** The triangle carries the name of Werner Romberg, who published his paper "Vereinfachte numerische Integration" in Trondheim in 1955. A special case is in a paper by Lewis Fry Richardson from 1927. Colin Maclaurin had used similar ideas in 1742. Christiaan Huygens had done the same calculation in 1654 to find the number π, though one author thinks that he had another reason for it. Richardson had worked as a chemist for National Peat Industries, and there he had to find out how water flows through peat. For this he first developed his way of working with finite differences. In 1922 he published a book about the forecast of the weather by calculation.

*Source: J. J. O'Connor and E. F. Robertson, "Werner Romberg" and "Lewis Fry Richardson", MacTutor History of Mathematics Archive, University of St Andrews.*
