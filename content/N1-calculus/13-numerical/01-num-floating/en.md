---
title: The Machine That Rounds
form: 2
quote: "I have four windows, and I show what I see in them. The rest is weather."
by: "The adding machine, if it could speak"
---

The keeper of the sluice prefers a wrong number to a late one. At noon he rings a bell and turns an iron wheel, and the gate goes to the number that he has by then. A late gate, he says, has filled more cellars than a wrong one.

So every morning the sluice house looks for a number. Alice, Oliver and Professor Abel had come to stay for a week, and on Monday the number was a small one. The gate leaks. How many buckets of water run away below it in an hour? The keeper has to let the same number in from the upper river, or his pool grows shallower day by day.

A gauge on the wall says how much water is in the pool. At eight o'clock it said 62,384 buckets, and at nine it said 62,357. The keeper does not subtract with his head. He has a machine for it, a brass box with a crank, four little windows for the digits, and a pointer for the decimal point. Oliver set the first number and the second number, turned the crank, and read 20.

Alice had done the same sum on the edge of a newspaper, and she had 27.

Oliver turned again, and it was 20 again. The keeper took a cloth and wiped the brass, with some reproach. "It has never been repaired," he said. "There was never a reason."

## Four windows

The trouble had happened before the subtraction. Four windows hold four digits, and 62,384 has five. The machine does not complain about this. It shows the nearest number that it can show, and that is 62,380. For 62,357 it shows 62,360. The difference of these two is 20, and it is worked out without a mistake.

![Figure 1. What goes into the box and what stands in the windows. The arrow shows the place of the last digit that the machine can keep. The pale 0 after it is only painted on the brass.](figs/01-en.svg)

Which numbers can this machine show? All those with at most four digits. The first digit is not 0, except in the number 0 itself, and the pointer says where the decimal point stands. Because the point can float to the left and to the right, such a number is called a **floating point number**. In this way the same four windows serve for the pool and for the thickness of a hair. All others are rounded, and what this costs is called the **rounding error**.

| True number | In the windows | Next mark after it | Rounding error |
|---:|---:|---:|---:|
| 0.000712349 | 0.0007123 | 0.0007124 | 0.000000049 |
| 1.23456 | 1.235 | 1.236 | 0.00044 |
| 62.384 | 62.38 | 62.39 | 0.004 |
| 62,384 | 62,380 | 62,390 | 4 |

You can think of a ruler that carries a mark for each number the machine knows. From 1 to 10 the marks are 0.001 apart. Near 62,000 they are 10 apart, because there the fourth digit counts tens. A number is moved to the nearest mark, so it moves by at most half a gap: by at most 5 buckets here, and by at most 0.0005 between 1 and 10.

![Figure 2. The ruler of a smaller machine with two windows. Up to 10 its marks are 0.1 apart, and after 10 they are 1 apart.](figs/02-en.svg)

The marks spread, and the error grows with them. But compared with the number itself the error stays small everywhere. A number with four digits is at least 1,000 of its own steps long, and it moves by half a step at most. So the machine is wrong by at most one part in 2,000. The same is promised for each turn of the crank, and here we have to trust the builder: the machine finds the true result and rounds it once.

## A hundred turns for nothing

On wet days a pipe on the roof brings rain water into the pool, 3 buckets a minute. Oliver wanted to know what a hundred minutes of rain would do. The windows showed 62,380. He added 3, and they showed 62,380. He is thorough, so he went on and turned the crank a hundred times, once for each minute of rain.

After a hundred turns his arm was tired and the windows showed 62,380. The true sum is 62,383 after the first turn, and the nearest mark to that is 62,380. So the second turn starts where the first had started, and so does each turn after it. All three hundred buckets were lost in this way.

Alice began at the other end. She first added the hundred threes to each other: 3, 6, 9, and so on to 300. All these numbers fit into the windows, and nothing is rounded. Then she added the 300 to the pool in one turn, and the machine showed 62,680.

![Figure 3. The same numbers in two orders. One after the other they are swallowed, and together they are seen.](figs/03-en.svg)

At school we learn that $(a+b)+c$ is the same as $a+(b+c)$. That is true for numbers. But this machine rounds after each step, and then the two ways can give two results. If you add many numbers of different sizes, begin with the small ones.

::: {.verse}
**A Hundred Times Three**

| He added three. The number stood.
|     He added three once more.
| He turned as often as he could,
|     And it was as before.
|
| "Come one by one," the big sum said,
|     "And I shall never know.
| Come in together, friends, instead,
|     And you will see me grow."
:::

## What the big number takes along

Now back to the leak. In the first number the machine lost 4 buckets, in the second it was 3 too many. That is nothing among sixty thousand. Both together make 7, and 7 is what was missing in the result. But now it is 7 out of 27.

The errors are as small as before, but the number that carries them is now small too. Both readings began with 62,3, and in the subtraction this part is gone, together with all the digits that one could trust. What is left is the difference of the last digits, and these had been rounded.

![Figure 4. Two long bars with a small uncertain end. When the long equal parts are taken away, almost only the uncertain ends are left. The bars are not to scale.](figs/04-en.svg)

This is called **cancellation**. A calculation in which two near numbers are subtracted can lose nearly all its digits in one turn of the crank, and the machine does not ring a bell for it. The result 20 looks as clean as any other number.

What can one do? On the newspaper Alice had kept all five digits, so her 27 was right, and with a pencil one can always do the same. But then the keeper had two answers and no way to see which one was true. So Alice measured the small number itself, and not as the difference of two big ones. She took a bucket, sat down below the gate, and held it under the leak from ten to eleven. A bucket was full about every two minutes, and at eleven she had emptied it 27 times. She was wet to the elbows. But 27 has two digits, and the machine has room for four.

## The shorter, the worse

Sometimes one cannot do without a difference. Behind the house lies a pit that gets wider towards the top. When the water in it is $x$ metres deep, it holds $x^3$ cubic metres. Today it is 2.3 metres deep. How fast does the content grow just at this depth, in cubic metres for each metre?

Let the water rise by 0.1 metres. The content goes from 12.167 to 13.824 cubic metres, which is 1.657 more. That was a tenth of a metre, so for a whole metre it would be 16.57. Such a number, the change divided by the step $h$, is a **quotient**. It is a little too large, for on the way up the pit has become wider. With shorter steps the quotients come nearer to one number, and this number is the **derivative** at 2.3. So we learned it, with numbers that nobody rounds.

The rule for the derivative of $x^3$ gives $3x^2$, and that is $3\cdot2.3^2=15.87$. So we know what should come out, and we can watch the machine. It has to keep 12.17 for the 12.167. The contents were worked out on paper and rounded once, since a depth such as 2.3001 has too many digits for the windows.

| Step $h$ | Content at $2.3+h$, in the windows | Minus 12.17 | Divided by $h$ |
|---:|---:|---:|---:|
| 0.1 | 13.82 | 1.65 | 16.5 |
| 0.01 | 12.33 | 0.16 | 16 |
| 0.001 | 12.18 | 0.01 | 10 |
| 0.0001 | 12.17 | 0 | 0 |

At first it comes nearer to 15.87. Then it runs away, and at the end the machine says that the pit takes no water at all.

Two different errors are at work. The first one would be there without any rounding: with the step 0.1 one gets 16.57 and not 15.87. This is the **method error**. Below we shall see that it is $3xh+h^2$, and with $x=2.3$ this is $6.9h$ and a very small rest. So it shrinks with the step. The second one is the rounding error. Each content can be wrong by 0.005, so the difference can be wrong by 0.01, and then it is divided by $h$. For $h=0.001$ this can be 10. It grows when the step shrinks.

![Figure 5. The two errors in the pit. The method error falls as the step gets shorter, and the largest rounding error rises. They cross where the step is about 0.04. The picture reckons with the worst rounding. On both axes each mark is ten times the one before.](figs/05-en.svg)

So the best step is somewhere in the middle, and "as small as possible" is bad advice for a machine. With the worst rounding it is about 0.04. In the table 0.01 did better, but that was luck: both contents had been rounded up by nearly the same amount, and in the difference this went away. But here one can do better and subtract on paper, before the machine has rounded anything:

$$\frac{(x+h)^3-x^3}{h}=3x^2+3xh+h^2$$

On the right side no big number is taken from another one. With $h=0.0001$ the machine now shows 15.87.

Your calculator and each computer are relatives of the brass box, with more windows. A common kind of number in a computer has about sixteen digits. It counts in twos, not in tens, so even 0.1 is rounded there, as one third is here. In the brass box one third is 0.3333, and three of them make 0.9999. So do not ask a machine whether two results are *equal*. Ask whether they are near enough.

## The road so far

![Figure 6. One small error, three places where it becomes large, and what helps at each of them.](figs/06-en.svg)

At noon the keeper rang his bell and let in 27 buckets an hour. He wrote the number into his book, looked at it for some time, and asked for how many years the machine had been telling him 20.

In the afternoon the post brought a card. A wooden ball was on its way, two decimetres thick, and the keeper would have to know how deep it floats. No bucket helps with that, and the number stands in an equation that nobody in the house could solve. How does one catch a number that one cannot work out?

## The mathematical secret

> **Floating point numbers.** A machine with $t$ digits keeps numbers with $t$ digits and moves the point. If $x$ is not 0 and $\operatorname{fl}(x)$ is the nearest such number, then
> $$\lvert\operatorname{fl}(x)-x\rvert\le u\,\lvert x\rvert,\qquad u=\tfrac12\cdot10^{1-t}$$
>
> **One step.** Each $+$, $-$, $\times$ and $:$ gives the true result, rounded once.
>
> **Cancellation.** If $a$ and $b$ carry the errors $e$ and $f$, then $a-b$ carries at most $\lvert e\rvert+\lvert f\rvert$. When $a-b$ is small, this can be large *beside it*.
>
> **Two errors.** For the quotient $\dfrac{f(x+h)-f(x)}h$ the method error shrinks with $h$, and the rounding error grows like $\dfrac1h$.

How to read the signs: $\operatorname{fl}(x)$ is what stands in the windows for $x$. $\lvert x\rvert$ is the size of $x$ without its sign. The number $u$ is the largest rounding error compared with the number. For four digits it is $\frac12\cdot10^{-3}$, one part in 2,000.

We take two things on trust: that the point can move as far as we need, and that the machine rounds each result to the nearest mark. For computers there is a standard, IEEE 754, which demands it. The common "double" numbers have 53 digits, but digits in base two, only 0 and 1. That is about 16 of ours, and $u=2^{-53}$ is about $10^{-16}$.

Why does $u$ look like this? Write $x$ with the first digit before the point, such as $6.2384\cdot10^4$. The marks around $x$ are $10^{1-t}\cdot10^4$ apart, the nearest one is at most half of this away, and $x$ is at least $1\cdot10^4$. Divide, and the $10^4$ is gone.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Floating point number | Four windows and a pointer | One box for large and small numbers |
| The marks spread | A ruler with wider and wider gaps | The error is a part of the number, not a fixed amount |
| Small ones first | Three hundred buckets that nobody saw | Add long lists |
| Cancellation | Two bars with uncertain ends | See where digits are lost, and measure the difference itself |
| Two errors | One line falls, the other rises | Choose a step that is not too small |
| Never ask "equal?" | Three thirds make 0.9999 | Ask "near enough?" |

## Think about it

1. A machine has three windows. What does it show for 4,996, and for 0.04996? How far apart are the marks there?
2. On the machine with four windows, work out $(5000+0.4)+0.4$ and then $5000+(0.4+0.4)$.
3. The machine shall find $\sqrt{101}-\sqrt{100}$. It shows 10.05 for $\sqrt{101}$. What does the difference give? Then use $\sqrt{101}-10=\dfrac1{\sqrt{101}+10}$. Why is this better?

::: {.answers}
**Answers.** 1. It shows 5,000 and 0.0500. Just below 5,000 the marks are 10 apart, so 4,990 and 5,000 are neighbours, and 4,996 is nearer to 5,000. For the small number the marks are 0.0001 apart. 2. The sum 5,000.4 is rounded to 5,000, and once more to 5,000. The other way 0.4 and 0.4 make 0.8, the sum is 5,000.8, and the machine shows 5,001. 3. The difference gives 0.05, one digit. The fraction gives 1 divided by 20.05, and that is 0.04988 in the windows. The true value begins with 0.049876. In the second way nothing is subtracted, so no digits cancel. The two forms are equal, because $(\sqrt{101}-10)(\sqrt{101}+10)=101-100=1$.
:::

## History notes

**A seat in parliament for three hundredths of a percent.** In the German state of Schleswig-Holstein a party needs at least 5 percent of the votes to get seats in the parliament. After the election in April 1992 the Greens seemed to have exactly 5 percent, and the results were published. After midnight somebody found that it was only 4.97 percent. The program that printed the percentages kept one digit after the point, and it had rounded up. It had been in use for years. The seats were worked out again, the Greens lost theirs, and the Social Democrats had a majority of one seat.

*Source: D. Weber-Wulff, "Rounding error changes Parliament makeup", The Risks Digest, volume 13, issue 37, April 1992.*

**Fifty-three digits in every pocket.** In 1991 David Goldberg wrote a long article on these numbers, because, as he says, many people think of them as a subject for a few experts, though they are in each computer. He explains there the standard IEEE 754. It has numbers with 24 binary digits and numbers with 53, and it says exactly how each result has to be rounded. He also explains the cancellation of this tale, and he gives it two names. It is "benign" if the two numbers are exact, and "catastrophic" if they have been rounded before.

*Source: D. Goldberg, "What Every Computer Scientist Should Know About Floating-Point Arithmetic", Computing Surveys, March 1991, copy at docs.oracle.com.*
