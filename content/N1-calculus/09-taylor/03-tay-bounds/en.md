---
title: Ten Digits by Lamplight
form: 2
quote: "I have cut a wrong seven only once. It is still there, and people come to look at it."
by: "An engraver, about a tombstone"
---

The keeper of the locks had written the order with his left hand, because the right one was holding a lock gate. *Need the number of lock two for a brass plate. Ten digits after the point. Square plate, 1.1 square metres, that is all the brass I have. The engraver begins at midnight and cannot rub out. Kolumm.*

It was nine in the evening when the paper came under the door. The number of lock two is $e$, about $2.718$. Chapter 3 found it in the water of the lock, as the place where $(1+\frac1n)^n$ settles down when $n$ grows. The copyist had oil in the lamp for one more hour, one pencil, and Alice and Oliver, who had missed the last tram.

The digits of $e$ never end. How can one get ten of them and be sure of the tenth?

## Eight hundred years or thirteen lines

Oliver knew the way from Chapter 3 and began at once. He took $n=13$, multiplied for a while and had $2.62$. With $n=100$ the mistake is about $0.014$, with $n=1000$ about $0.0014$. So the mistake is about $1.36$ divided by $n$, and each new digit costs ten times as many steps. If he wants to be sure to half a unit of the tenth digit, to $0.00000000005$, he needs about $27$ thousand million of them, and with one step in a second that takes more than $800$ years. The engraver would not wait so long.

Alice looked for a curve that has $e$ as its height at some place. The horn of the first tale is $e^x$, and at its mouth, at $x=1$, it is $e$. And the horn has a nail where nothing has to be calculated: at $x=0$ its height and all its derivatives are $1$. So the copy $T_n$ of the horn, read at the mouth, is a sum of plain fractions:

$$e\approx1+1+\frac1{2!}+\frac1{3!}+\frac1{4!}+\cdots+\frac1{n!}.$$

But where should she stop? A person who calculates until the digits look quiet can only hope. The promise of the last tale tells it before the work begins. The mistake is the next piece, $\frac1{(n+1)!}$, times a value that the horn has on the way from the nail to the mouth. On the way the horn is between $1$ and $e$, and Chapter 3 showed that $e$ is less than $3$. So

$$\frac1{(n+1)!}<e-T_n(1)<\frac3{(n+1)!}.$$

| The last piece | The mistake is less than |
|---|---:|
| $\frac1{5!}$ | 0.0042 |
| $\frac1{8!}$ | 0.0000083 |
| $\frac1{10!}$ | 0.000000076 |
| $\frac1{12!}$ | 0.00000000049 |
| $\frac1{13!}$ | 0.000000000035 |

In the last row the first ten places after the point are zeros. So Alice decided on the piece with $13!$, before she had divided one single time. That is fourteen numbers in all.

![Figure 1. How many zeros the mistake has after the point. Alice's mistake shrinks with each line. Oliver gets his first zero at step 13, and the second only at step 135.](figs/01-en.svg)

## The column

The work was short. Nobody has to divide by $13!$, because each piece is the piece before it, divided by the next number. Alice kept twelve places.

| Piece | Made by | Value |
|---|---|---:|
| $1$ and $1$ | nothing | 2.000000000000 |
| $1/2!$ | dividing by 2 | 0.500000000000 |
| $1/3!$ | dividing by 3 | 0.166666666667 |
| $1/4!$ | dividing by 4 | 0.041666666667 |
| $1/5!$ | dividing by 5 | 0.008333333333 |
| $1/6!$ | dividing by 6 | 0.001388888889 |
| $1/7!$ | dividing by 7 | 0.000198412698 |
| $1/8!$ | dividing by 8 | 0.000024801587 |
| $1/9!$ | dividing by 9 | 0.000002755732 |
| $1/10!$ | dividing by 10 | 0.000000275573 |
| $1/11!$ | dividing by 11 | 0.000000025052 |
| $1/12!$ | dividing by 12 | 0.000000002088 |
| $1/13!$ | dividing by 13 | 0.000000000161 |
| Sum | | 2.718281828447 |

::: {.verse}
**The Column**

| Divide by two, divide by three,
|     Divide by four and five.
| By nine there is not much to see,
|     By twelve it's scarce alive.
|
| By thirteen it is less than dust.
|     We stop, and draw the line.
| The rest is small because it must,
|     We know it, and we sign.
:::

Oliver wanted to run with the paper. The mistake is less than $0.000000000035$, he said, so the first ten digits are right.

Professor Abel had come to fetch the two and had been reading over their shoulders for some time. He raised two objections. The first was the pencil. The formula promises something about the true pieces, but Alice had added rounded ones. In each of the eleven lines from $\frac1{3!}$ on, the rounding costs at most half a unit in the twelfth place. A line also takes over a part of the mistake of the line before, a quarter or less. So each line is wrong by less than $0.7$ units, and all together by less than eight. Alice allowed ten: $0.00000000001$. This belongs to the promise too.

## When is a digit safe?

The second objection was worse. The professor wrote down $1.9999$ and $2.0001$. The two are very near each other, and not one digit is the same. If all one knows is that a number lies between them, one does not even know whether it begins with a $1$ or a $2$. So a small mistake alone does not make a digit safe.

What does make it safe? One writes down both ends, the smallest and the largest number that the true one can be. Then one reads from the left, as long as both say the same. Alice did it. Downwards only the rounding counts, because the sum is too small and not too large. Upwards the rounding and the missing pieces count, and $10$ and $35$ units make $45$.

$$\begin{gathered}2.718281828447-0.000000000010=2.718281828437\\2.718281828447+0.000000000045=2.718281828492\end{gathered}$$

![Figure 2. Above: both ends begin with the same ten digits after the point, so these are safe. Below: the ends are near each other too, but no digit is safe.](figs/02-en.svg)

Both begin with $2.7182818284$. The number $e$ lies between them, so it begins like that as well. Each of the ten digits is certain, and only the eleventh is open. If the two ends had not agreed, she would have taken another line and more places, and moved the ends together until they did.

::: {.verse}
**For the Engraver**

| One end says One, the other Two.
|     They stand a hair apart.
| What shall the man with chisel do?
|     He does not dare to start.
|
| So push the ends until they say
|     The same from left to right
| As far as you will cut today,
|     And then put out the light.
:::

## The side of the plate

The lamp was still burning, and the plate had to be cut. A square of $1.1$ square metres has the side $\sqrt{1.1}$ metres. The coppersmith, who has the shears, works to a tenth of a millimetre.

This time the curve is $\sqrt{1+x}$, at the place $x=0.1$. And why this one? Because of the nail. One looks for a place near by where all the numbers are known. The root of $1$ is $1$, and the way to $1.1$ is short. The root is the power $\frac12$, so the rule for powers gives the slope $\frac12(1+x)^{-1/2}$ and the bend $-\frac14(1+x)^{-3/2}$. At the nail the height is $1$, the slope $\frac12$ and the bend $-\frac14$, so

$$T_2(x)=1+\frac x2-\frac{x^2}8,\qquad T_2(0.1)=1+0.05-0.00125=1.04875.$$

The third derivative is $\frac38(1+x)^{-5/2}$. At the nail it is $\frac38$, and to the right it becomes smaller, but it stays positive. So $\frac38$ is a cap, and the promise is $\frac38\cdot\frac{0.1^3}{6}=0.0000625$. That is a sixteenth of a millimetre.

The sign of the derivative tells one thing more. The mistake has the sign of the next piece, and this is positive here. So the copy is too small, and the side lies between $1.04875$ and $1.0488125$ metres. With the ramp $1+\frac x2$ it is the other way round. The bend of the root curve is negative at every place, so the ramp is never too small:

$$\sqrt{1+x}\le1+\frac x2\qquad\text{for each }x>-1.$$

![Figure 3. The root curve in grey, with two copies. At 0.1 they are too near to be told apart. Towards minus 1 the curve falls steeply, and these two copies do not follow it.](figs/03-en.svg)

At $x=1$ the same copy gives $1.375$ for the root of $2$, and there the promise is only $0.0625$. If one wants the root of $2$, it is better to look for a nearer nail than for more pieces. It is done like this: $4.1$ is $4\cdot1.025$, so the root of $4.1$ is $2\cdot\sqrt{1.025}$, and from $1$ to $1.025$ it is a short way. In question 2 you can do the same for $2$.

## One promise for a whole stretch

So far each promise was for one place. But the way $s$ stands in it as a letter, so it can be read as a curve. For the wave of the swimming pool the last tale found that

$$\left|\sin x-\Bigl(x-\frac{x^3}6\Bigr)\right|\le\frac{|x|^5}{120}\qquad\text{at each place }x.$$

If one draws the copy and, above and below it, this much air, the result is a **band**, and the wave runs inside it. Whoever needs the wave from $-1$ to $1$ can use the copy on the whole stretch, and it is never wrong by more than $\frac1{120}$, less than one hundredth. One can make a table or a calculator in this way: one stretch, one copy, one promise for all numbers in it.

![Figure 4. The band around the copy of the wave. Near the nail it is thinner than the line. Farther out it opens like a trumpet.](figs/04-en.svg)

Farther out the band gets wide. At $x=10$ the promise says that the sine is $-157$ with a mistake of at most $833$. That is true. But everybody knew already that a sine is not greater than $1$.

| Place | Copy | Promise | True value |
|---|---:|---:|---:|
| $x=0.5$ | 0.4792 | 0.0003 | 0.4794 |
| $x=1$ | 0.8333 | 0.0083 | 0.8415 |
| $x=2$ | 0.6667 | 0.2667 | 0.9093 |
| $x=10$ | −156.7 | 833 | −0.5440 |

At ten minutes to ten Oliver ran to the locks with the paper. The side of the plate was $1.0488$ metres, and the number for it was $2.7182818284$. Ten minutes later the lamp went out.

![Figure 5. The plate of lock two.](figs/05-en.svg)

## The road so far

![Figure 6. The way of this tale. The promise is used in three ways.](figs/06-en.svg)

The next morning there was cheese on the copyist's table, with thanks from the locks. It was round, and it rolled. The table was level, as far as anybody could see. But is it enough for a place to be level, if a thing is to stay on it?

## The mathematical secret

> **The digits of $e$:** for each $n\ge1$, $\dfrac1{(n+1)!}<e-\sum_{k=0}^{n}\dfrac1{k!}<\dfrac3{(n+1)!}$.
>
> **How to work out a value with a promise:** choose $f$ and a nail $a$ near $x$ where the derivatives are known. Find a cap $M$ for $|f^{(n+1)}|$ between $a$ and $x$. Choose $n$ so that $\frac{M}{(n+1)!}|x-a|^{n+1}$ is small enough. Add the rounding of the calculation.
>
> **Safe digits:** if the true number lies between $A$ and $B$, then the digits at the beginning are certain as far as $A$ and $B$ have the same.
>
> **Sign:** for $x>a$, the remainder has the sign of $f^{(n+1)}$, if this has only one sign between $a$ and $x$. For $x<a$ it has that sign times $(-1)^{n+1}$.
>
> **Band:** $x-\frac{x^3}6-\frac{|x|^5}{120}\le\sin x\le x-\frac{x^3}6+\frac{|x|^5}{120}$ for all real $x$.

The first line says also that $e$ is never equal to one of its sums, because the mistake is always greater than $0$. The derivatives of $e^x$ are again taken on trust until Chapter 16.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A number as the height of a curve | $e$ at the mouth of the horn | Turn a number into a copy with known pieces |
| The promise before the work | Thirteen lines and no more | Know when to stop |
| Both ends | $1.9999$ and $2.0001$ | Decide which digits are safe |
| A near nail | The root of $1.1$ from the root of $1$ | Few pieces for many digits |
| The band | A trumpet around the wave | One promise for a whole stretch |

## Think about it

1. For which piece could Alice stop if the lock keeper wanted a mistake below $0.001$?
2. The root of $1.96$ is $1.4$, and $2=1.96\cdot(1+x)$ with $x\approx0.0204$. How does this give the root of $2$, and why is it better than the nail $1$?
3. Somebody finds that a number is $0.49998$, with a mistake of at most $0.00005$. Which digits after the point are safe?

::: {.answers}
**Answers.** 1. For $\frac1{6!}$, because $\frac3{7!}=\frac3{5040}\approx0.0006$. With $\frac1{5!}$ the promise is only $0.0042$. 2. $\sqrt2=1.4\cdot\sqrt{1+x}$, and $T_2(x)$ gives $1.414213$. The promise is $1.4\cdot\frac{x^3}{16}$, less than one millionth. The way is about fifty times shorter than from the nail $1$, and it enters with the third power. 3. None. The number lies between $0.49993$ and $0.50003$, and the two ends already differ in the first digit.
:::

## History notes

**Eighteen digits and no word how.** In 1748 Leonhard Euler gave $e$ to $18$ decimal places in a book. He did not say where he had them from. It is likely that he worked them out himself, and about $20$ pieces of the sum with the factorials are enough for it. His number was $2.718281828459045235$.

*Source: J. J. O'Connor and E. F. Robertson, "The number e", MacTutor.*

**Two pieces left out.** William Shanks calculated new digits all morning, and in the afternoon he checked the work of the morning. In 1873 he gave $707$ places of $\pi$. In 1944 D. F. Ferguson worked with another formula, and his value differed from the place $528$ on. He found that Shanks had left out two pieces of a sum. So only the first $527$ places were right.

*Source: J. J. O'Connor and E. F. Robertson, "William Shanks", MacTutor.*
