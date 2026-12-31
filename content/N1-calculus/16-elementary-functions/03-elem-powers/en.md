---
title: Two to the Power of Root Two
form: 2
quote: "I went through that number a while ago, and I did not notice anything."
by: "The foam"
---

Oliver stood beside the tub with a stopwatch and waited for a moment that no stopwatch can show.

At noon there was one bucket of foam. By one o'clock there would be two, by two o'clock four, and by three o'clock eight. So much is easy for anybody who looks at the clock on the hour. Oliver wanted to know how much there is $\sqrt2$ hours after noon, and $\sqrt2$ is 1.41421 and so on. The watch of the bath house counts in hours, with as many decimals as one likes. He meant to stop it at that moment and to count the buckets as fast as he could.

## What is easy

An hour before noon there was half a bucket, $2^{-1}$. What about half past one? We take it that foam grows by equal factors in equal times, for a bubble does not know which half hour it is in. So let the factor for half an hour be $f$. Two half hours make one hour, so $f\cdot f=2$, and $f=\sqrt2$, about 1.414. At half past one there are $2\cdot1.414=2.828$ buckets. That is not 3, which is what most people would say who look for the middle of 2 and 4.

In the same way each fraction of an hour has an answer. The factor for a hundredth of an hour is the hundredth root of 2, and for 1.41 hours one takes it 141 times. That is what $2^{1.41}$ means at school.

![Figure 1. The foam, in buckets. In each hour it doubles, and in each half hour it grows by the factor 1.414.](figs/01-en.svg)

But $\sqrt2$ is not a fraction. This was shown in Chapter 1. No small piece of an hour goes into it a whole number of times, and "2 multiplied by itself root two times" is no instruction that anybody could follow. Oliver pressed the button at 1.41 hours, and it was too early. He pressed at 1.414. Too early. At 1.4142 he was too early again, and at 1.4143 it was already over.

| Too early, in hours | Buckets | Too late, in hours | Buckets |
|---:|---:|---:|---:|
| 1.4 | 2.6390 | 1.5 | 2.8284 |
| 1.41 | 2.6574 | 1.42 | 2.6759 |
| 1.414 | 2.6647 | 1.415 | 2.6666 |
| 1.4142 | 2.6651 | 1.4143 | 2.6653 |

![Figure 2. The same table as a picture. From row to row there is less room between too early and too late.](figs/02-en.svg)

::: {.verse}
**The Stopwatch**

| He pressed at one point four one four,
|     Too early by a hair.
| He pressed at one point four one five,
|     The moment wasn't there.
|
| The foam rose up and touched his knee.
|     "You're looking for root two?
| I came through there a while ago.
|     I had no need of you."
:::

The two rows close in on something near 2.665. If the foam grows without a jump, there can be only one amount at $\sqrt2$, the one between all early and all late values. One could *define* the power so. But then one has to press the button without end for each new number, and each rule has to be shown again with two endless rows. The plumber had a shorter way.

## A gear for the first tap

She went back to the first tap in the wall. That tap reaches 2 litres at the minute $\ln2=0.693$, and the foam reaches 2 buckets after one hour. It reaches 4 litres at the minute $2\cdot0.693$, because adding minutes is multiplying litres, and the foam reaches 4 buckets after two hours. So the foam is nothing new. It is the first tap, with a slower clock. One only has to put a gear on the wheel: *for each hour of foam the tap moves on by 0.693 minutes.*

![Figure 3. Hours of foam above, minutes of the first tap below. The gear 0.693 turns one into the other, also at the place root two.](figs/03-en.svg)

And this tap has no trouble with $\sqrt2$. Its pipes take each number that comes:

$$
2^{\sqrt2}=\exp(\sqrt2\cdot\ln2)=\exp(0.980258)=2.665144 .
$$

The number lies where the two rows wanted it. The same gear can be made for each positive number $a$, and so we *define* the **power** with any real exponent $x$:

$$
a^x=\exp(x\cdot\ln a)\qquad(a>0).
$$

May one simply define what $a^x$ is, when $a^x$ has had a meaning since school? Only if the new meaning agrees with the old one everywhere where there was an old one. So the plumber took the pencil for corrections. For $2^3$ the tap gives $\exp(\ln2+\ln2+\ln2)$, and this is $2\cdot2\cdot2$. For $2^{1/2}$ it gives a number that, multiplied by itself, is $\exp(\ln2)=2$, so it is $\sqrt2$. For the other whole numbers and fractions it goes in the same way.

The rules of school also hold at the new places:

$$
a^{x+y}=a^xa^y,\qquad (a^x)^y=a^{xy},\qquad (ab)^x=a^xb^x .
$$

Each needs one line. For the first, adding hours is adding minutes on the tap, and that is multiplying litres. For the second, the number $a^x$ is reached at the minute $x\ln a$, so that is its gear, and after $y$ hours with this gear the tap stands at the minute $yx\ln a$. For the third, the gear of $ab$ is $\ln a+\ln b$, so in $x$ hours the tap goes on by $x\ln a$ and by $x\ln b$. The second rule says, for example, that $\left(2^{\sqrt2}\right)^{\sqrt2}=2^{2}=4$.

## One tap for all

| Base $a$ | Gear $\ln a$ | After 1 hour | After $\sqrt2$ hours |
|:---|---:|---:|---:|
| 10 | 2.303 | 10 | 25.955 |
| $e$ | 1 | 2.718 | 4.113 |
| 2 | 0.693 | 2 | 2.665 |
| 1 | 0 | 1 | 1 |
| $\frac12$ | −0.693 | 0.5 | 0.375 |

With the gear 0 the tap stands still: $1^x=1$ for each $x$. With a gear below 0 it runs backwards, and the foam collapses. For the base $\frac12$ half of it is gone in each hour.

![Figure 4. The powers with the bases 10, e, 2, 1 and one half. All start with one bucket. The gear decides how steep they are.](figs/04-en.svg)

The gear is also the speed. How fast does the foam grow at noon? From one bucket to two in one hour, so one would think of 1 bucket per hour. But it begins more slowly and ends faster. In one full minute the first tap would bring as much as is there, if its flow stayed the same. But an hour of foam moves the tap on by only 0.693 of a minute. So the foam grows, per hour, by 0.693 of what is there, and at each moment

$$
(a^x)'=\ln a\cdot a^x .
$$

At noon that is 0.693 buckets per hour, and at one o'clock 1.386. Only one base has the gear 1, so that its slope is the power itself. This base is $e$, and that is why $e$ and not 2 or 10 stands on the first tap.

![Figure 5. The first hour of foam. It starts with the slope 0.693 and ends with the slope 1.386. The straight way from 1 to 2 has the slope 1.](figs/05-en.svg)

And when will there be 10 buckets? Then $x\cdot\ln2$ has to be $\ln10$, so $x=\frac{\ln10}{\ln2}$, about 3.32 hours. It will be nineteen minutes past three. One writes this number $\log_210$, and in the same way $\log_ay=\frac{\ln y}{\ln a}$ for each positive base except 1. With the base 1 the tap stands still, and there is nothing to read backwards.

## Why minus eight gets no gear

Oliver asked for a gear for $-8$. There is none, for $-8$ litres are never in the tub, and so $\ln(-8)$ does not exist. But he knew very well that $-8$ has a third root: $(-2)^3=-8$, so $(-8)^{1/3}$ should be $-2$.

That is right. But $\frac13$ is also $\frac26$. So the same power can be found like this: first $(-8)^2=64$, then the sixth root of 64. And that is 2.

![Figure 6. One power, worked out in two ways. With a base below 0 they come out at two different numbers.](figs/06-en.svg)

If $-2$ and 2 are the same number, one may close the whole book. The rules that worked for each positive base break here. *That is why the base of a power with any real exponent must be positive.* For $-8$ one writes the root that one means, $\sqrt[3]{-8}=-2$, and leaves the rules in the drawer.

## The road so far

![Figure 7. Fractions of an hour leave a gap. The gear closes it, and three things follow.](figs/07-en.svg)

::: {.verse}
**One Tap for All**

| One tap is plenty for them all,
|     For two and three and ten.
| You put another gear on it
|     And open it again.
|
| A gear below the zero mark
|     Makes foam shrink by the hour.
| And minus eight? It has no gear,
|     And so it has no power.
:::

At four o'clock the foam was let out through the back door. Oliver was in good spirits, for he had learned that the foam starts slowly. "I know somebody who is faster than any of them," he said, and wrote $x^{100}$ on the wall. "I bet my pudding on it." Who will be ahead in the end?

## The mathematical secret

> **Definition.** For $a>0$ and each real $x$, $a^x=\exp(x\ln a)$. For whole numbers and fractions $x$ this is the power from school.
>
> **Rules.** $a^{x+y}=a^xa^y$, $(a^x)^y=a^{xy}$, $(ab)^x=a^xb^x$ and $\ln(a^x)=x\ln a$, for $a,b>0$ and all real $x,y$.
>
> **Slopes.** $(a^x)'=\ln a\cdot a^x$. For $x>0$ and each fixed real $r$: $(x^r)'=r\,x^{r-1}$.
>
> **Backwards.** For $a>0$, $a\ne1$, the equation $a^x=y$ with $y>0$ has the one solution $x=\log_ay=\dfrac{\ln y}{\ln a}$.

How to read the signs: $a^x$ is read "$a$ to the power $x$". $\log_ay$ is read "logarithm of $y$ to the base $a$".

The rules come from one line each. For example $(a^x)^y=\exp(y\cdot\ln(a^x))=\exp(yx\ln a)$, because $\ln$ undoes $\exp$. The slope of $x^r$ comes from the chain rule of Chapter 7: $x^r=\exp(r\ln x)$ has the slope $x^r\cdot\frac rx=r\,x^{r-1}$. For $r=2$ and $r=3$ this rule was known long ago. Now it also holds for $r=\sqrt2$.

And the two rows of Oliver were right: $\exp$ and the multiplication with $\ln2$ make no jumps, so $2^{x}$ comes as near to $2^{\sqrt2}$ as one likes when the fraction $x$ comes near to $\sqrt2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $a^x=\exp(x\ln a)$ | A gear on the first tap | A power for each real exponent |
| It agrees with the old powers | The pencil for corrections | A new meaning may not break the old one |
| $(a^x)'=\ln a\cdot a^x$ | The gear is the speed | Growth and decay with any base |
| $e$ is the base with gear 1 | The tap without a gear | The simplest slope |
| $\log_ay=\frac{\ln y}{\ln a}$ | When are there 10 buckets? | Finding the exponent |
| The base must be positive | $-8$ comes out at $-2$ and at 2 | Knowing where the rules stop |

## Think about it

1. A pile of foam shrinks by half in each hour. After how many hours is a tenth of it left? Which gear do you use?
2. Oliver says: "In one hour the foam grows by 100 percent, so in half an hour it grows by 50 percent." What does he forget, and what is the true number?
3. Why is $1^x=1$ also for $x=\sqrt2$, and why is there no logarithm to the base 1?

::: {.answers}
**Answers.** 1. The gear is $\ln\frac12=-0.693$, and $\ln\frac1{10}=-2.303$. The time is $\frac{-2.303}{-0.693}$, about 3.32 hours. It is the same time in which the growing foam reaches 10 buckets. 2. The new foam grows too. Two times 50 percent would be $1.5\cdot1.5=2.25$ and not 2. The factor for half an hour is $\sqrt2$, so it grows by about 41.4 percent. 3. The gear is $\ln1=0$, so $1^x=\exp(0)=1$. The tap stands still at 1 litre. So 5 litres are never reached. And if somebody asks when there is 1 litre, the answer is "always", which is no single number.
:::

## History notes

**The world ends at eight.** Michael Stifel was a pastor near Wittenberg and a friend of Martin Luther. By playing with numbers he found that the world would end at 8 in the morning on 18 October 1533, and he told his congregation. When nothing happened, he lost his parish. Later he studied mathematics in earnest. In his *Arithmetica integra* of 1544 he put the numbers 1, 2, 3, 4 above 2, 4, 8, 16, and then he went on to the left: 0 stands above 1, −1 above one half, and −2 above one quarter. So each number in the upper row tells which power of 2 stands below it, also to the left of 0.

*Source: J. J. O'Connor and E. F. Robertson, "Michael Stifel", MacTutor History of Mathematics, University of St Andrews.*

**Half a power.** The French scholar Nicole Oresme lived in the fourteenth century. In his book *De proportionibus proportionum* a power with a fraction as exponent appears for the first time, though not in our way of writing. He asked whether the times in which two bodies in the sky go round have a fraction as their ratio. If they do not, he said, the sky is not less beautiful for it, and the motion is still regular.

*Source: J. J. O'Connor and E. F. Robertson, "Nicole Oresme", MacTutor History of Mathematics, University of St Andrews.*
