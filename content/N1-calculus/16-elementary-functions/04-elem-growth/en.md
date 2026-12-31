---
title: The Race on the Wall
form: 2
quote: "I am only resting. It is quite impossible to lose from here."
by: "Oliver, at a quarter past midnight"
---

At eight in the evening Oliver bet his pudding against the first tap. By ten minutes past eight he was in front by ninety-six digits.

The race was run on the tiles, because there is not enough water in the world for it. One runner was $e^x$, the litres of the first tap after $x$ minutes. The other was $x^{100}$, the number $x$ multiplied by itself a hundred times. That was Oliver's. The plumber hung up a counter for each of them. As the numbers were going to be long, a counter shows only how many digits its number has.

## A long lead

For the first minute it looked bad for him. $1^{100}$ is 1, however often one multiplies, and the tap had 2.7. Then, a little more than half a second later, his runner went past, and at minute 2 he had a number with 31 digits. The tap had 7.39 litres, and that is one digit.

| Minute | Digits of $x^{100}$ | Digits of $e^x$ |
|---:|---:|---:|
| 2 | 31 | 1 |
| 10 | 101 | 5 |
| 100 | 201 | 44 |
| 500 | 270 | 218 |
| 720 | 286 | 313 |
| 1000 | 301 | 435 |

At minute 10 his number was 1 with a hundred zeros. By midnight he had 239 digits against 105, and he went to bed with a spoon in his pocket. Now cover the last two lines of the table with your hand. Nearly everybody would go to bed.

![Figure 1. The digits of both numbers. The runner leaps ahead at once and then hardly moves. The tap always goes on at the same pace.](figs/01-en.svg)

::: {.verse}
**The Runner and the Tap**

| At ten past eight he led the race
|     By ninety digits, say.
| At midnight he was still in front.
|     He yawned and went away.
|
| He dreamed of pudding, cream and jam
|     Till half past six, or near.
| At thirteen minutes short of seven
|     A tap ran past his ear.
:::

## What the counters had to say

At 8 o'clock in the morning, which is minute 720, the tap led by 27 digits. When had it happened, and could one have known it in the evening?

To compare two numbers with 280 digits, we compare their logarithms. The logarithm always rises, as we saw two tales ago, so the runner with the larger number also has the larger logarithm. And it goes with the counters: one more digit is a factor 10, and that is worth $\ln10$ in the logarithm, about 2.3. For the tap it is $\ln(e^x)=x$. For the runner it is $\ln(x^{100})=100\ln x$. The race of the long numbers is a race between $x$ and $100\ln x$.

The tap gains 1 in each minute, all night. In 100 minutes that is 100, and $100:2.3$ is about 43 more digits, as the table says. The runner gains $\frac{100}x$ per minute, because that is the slope of $100\ln x$. At minute 10 this is 10, at minute 100 it is 1, and at minute 500 only a fifth. So up to minute 100 his lead grows, and from then on it shrinks. It is used up at minute 647.28, at 6.47 in the morning.

![Figure 2. The logarithms of both runners. The lead is largest at minute 100. The two meet at minute 647.28.](figs/02-en.svg)

This also shows that he never comes back. After minute 200 he gains less than $\frac12$ per minute, and the tap gains 1. So his lead shrinks by more than $\frac12$ in each minute, for ever, and no lead is large enough for that.

## The pipe that settles it

The plumber wanted to see it behind the wall. She took a smaller runner first, $x^3$. It is in front from minute 1.86 to minute 4.54. Then the tap goes past, and there is one pipe that settles the matter alone. It is the pipe with the next number, pipe 4. It brings $\frac{x^4}{24}$ litres. The tap has more than this one pipe, so

$$
\frac{x^3}{e^x}<\frac{x^3}{x^4/24}=\frac{24}{x}.
$$

At minute 2400 the runner has less than a hundredth of the tap, at minute 24,000 less than a thousandth. The quotient goes to 0.

![Figure 3. A small race: the third power is ahead for less than three minutes.](figs/03-en.svg)

For the hundredth power it is pipe 101. This pipe is so thin that one could not see it, for it is divided by $101!$, a number with 160 digits. But $101!$ is a fixed number, while $x$ grows:

$$
\frac{x^{100}}{e^x}<\frac{101!}{x}.
$$

In the end this is as small as one likes. *Whatever power you send into the race, behind the wall there is a pipe with a power of one more.* So the tap wins against $x^{1000}$ and against the millionth power too. We write

$$
\lim_{x\to\infty}\frac{x^n}{e^x}=0\qquad\text{for } n=0,1,2,\ldots
$$

The estimate with one pipe is rough. It says that the tap wins, but the hour it names is far too late. The other pipes help, and so it is over at minute 647 already.

People who write programs for computers have to think of this every day. To compare 100 towns in pairs takes about $100^2$ steps, ten thousand, and a computer is done before one has let go of the key. To try each selection out of 100 towns takes $2^{100}$ steps. With a thousand million steps per second that is more than 40 million million years. So a program of the first kind is useful also for large tasks. One of the second kind, *with the size as exponent*, is not.

## The same race in the mirror

There is a second bet in the first. How do the slow ones compare: the logarithm, and a root? Take a very slow root, $x^{0.01}$, the hundredth root of $x$. It seems hardly to move at all.

| $x$ | $\ln x$ | $x^{0.01}$ |
|:---|---:|---:|
| 10 | 2.3 | 1.02 |
| $10^{100}$ | 230.3 | 10 |
| $10^{281}$ | 647.0 | 645.7 |
| $10^{300}$ | 690.8 | 1000 |

Again one is ahead for an unreasonably long time and then loses. And the number 647 is there again. That is no accident. Write $x=e^t$. Then $\ln x$ is $t$, and the hundredth root of $x$ is $e^{t/100}$. So we compare $t$ with $e^{t/100}$. The larger one stays the larger one if we raise both to the hundredth power, and then they are $t^{100}$ and $e^t$. It is Oliver's race, seen in a mirror. So we know who wins. *The logarithm loses against each power with a positive exponent, however small:*

$$
\lim_{x\to\infty}\frac{\ln x}{x^a}=0\qquad\text{for each } a>0 .
$$

![Figure 4. The mirror race. On the floor stands the number of zeros of x. The root overtakes the logarithm just after 281.](figs/04-en.svg)

At the other end, near 0, the same two have a quarrel. In the product $x\ln x$ the factor $x$ pulls down to 0, and the logarithm pulls down without a floor. Who wins? At 0.1 the product is −0.230, at 0.01 it is −0.046, at 0.001 it is −0.007. The $x$ wins, for with $x=\frac1y$ the product is $-\frac{\ln y}{y}$, and this is the mirror race once more.

That tells us something about $x^x$ too, which is $\exp(x\ln x)$. When $x$ goes to 0, the exponent $x\ln x$ goes to 0, and so $x^x$ goes to $\exp0=1$: it is 0.794, then 0.955, then 0.993. But be careful. This does not make "0 to the power 0" equal to 1 in each case. If the base and the exponent both go to 0, it depends on how fast each of them goes. In the secret below there is a power of this kind that is always $e$.

The logarithm also finishes something from Chapter 3. There the money got its interest in $n$ small portions and became $\left(1+\frac xn\right)^n$. With more and more portions this goes to $e^x$, and the reason stands in the secret too.

![Figure 5. The curve of x to the power x between 0 and 1. It comes back up to 1 when x goes to 0.](figs/05-en.svg)

## The road so far

![Figure 6. One race, looked at in three ways.](figs/06-en.svg)

::: {.verse}
**One Pipe More**

| Whatever power you may send,
|     A hundred or a score,
| Behind the wall there is a pipe
|     With a power of one more.
|
| It's very thin and far behind,
|     You laugh at it all night.
| But in the morning it goes by,
|     And soon it's out of sight.
:::

Oliver came down at eight with the spoon in his hand. The plumber had eaten the pudding at 6.48 and was standing before the wall again, at the third tap. She turned it to the right, and the fourth wheel turned as well. She turned the fourth back, and the third came along. What kind of taps are these, that nobody can open one at a time?

## The mathematical secret

> **The tap beats each power.** For each whole number $n\ge0$: $\displaystyle\lim_{x\to\infty}\frac{x^n}{e^x}=0$.
>
> **The logarithm loses against each power.** For each real $a>0$: $\displaystyle\lim_{x\to\infty}\frac{\ln x}{x^a}=0$ and $\displaystyle\lim_{x\to0^+}x^a\ln x=0$.
>
> **The power as a limit.** For each real $x$: $\displaystyle\lim_{n\to\infty}\left(1+\frac xn\right)^n=e^x$.

How to read the signs: $\lim_{x\to\infty}$ is read "the limit as $x$ goes to infinity", and $x\to0^+$ says that $x$ comes to 0 from the right, through positive numbers.

The proof for each $n$ is the one with the pipe: for $x>0$ all terms of $e^x$ are positive, so $e^x>\frac{x^{n+1}}{(n+1)!}$ and $\frac{x^n}{e^x}<\frac{(n+1)!}{x}$. For the logarithm put $x=e^{t/a}$. Then $\frac{\ln x}{x^a}=\frac{t}{a\,e^t}$, and this goes to 0 by the case $n=1$.

A power with both parts going to 0 that is not near 1: take $x^{1/\ln x}$. At $x=0.01$ the exponent is $1:(-4.605)=-0.217$, at $x=0.0001$ it is $-0.109$. The base goes to 0, the exponent goes to 0, and yet the value is always $\exp\left(\frac{1}{\ln x}\cdot\ln x\right)=e$.

The third line belongs to the money of Chapter 3, which gets interest in $n$ small portions. For $x\ne0$ its logarithm is $n\ln\left(1+\frac xn\right)=x\cdot\frac{\ln(1+h)-\ln1}{h}$ with $h=\frac xn$. The last quotient goes to the slope of $\ln$ at 1, and that is 1. So the logarithm goes to $x$, and the money to $e^x$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\frac{x^n}{e^x}\to0$ | The runner sleeps, the tap does not | Which term counts in the long run |
| The reason | Behind the wall is a pipe of one more | One term is enough for an estimate |
| Take logarithms | One more digit is 2.3 more | Comparing numbers with 280 digits |
| $\frac{\ln x}{x^a}\to0$ | The same race in the mirror | The logarithm is slower than each root |
| $x\ln x\to0$ at 0 | Two pull, and $x$ is stronger | Limits such as $x^x\to1$ |
| "In the end" | 6.47 in the morning | A table that starts well proves nothing |

## Think about it

1. Oliver wants his revenge. He sends $x^{100}$ against the slow foam $1.01^x$, whose gear is only $\ln1.01$, about 0.00995. Who wins, and must one do the whole proof again?
2. A lottery has one winning ticket among 100, and the tickets are put back each time. Oliver draws 100 times and says: "Then I must win." The chance that he never wins is $\left(1-\frac1{100}\right)^{100}$. About how large is it, and what has it to do with $e$?
3. Why does $x^{100}$ lose against the tap although *each minute until minute 100* the runner gains more than the tap?

::: {.answers}
**Answers.** 1. The foam wins again. Put $t=0.00995x$, then $1.01^x=e^t$, and $x^{100}$ is a fixed number times $t^{100}$. A fixed number does not save it. But it takes longer: the foam is in front only after about 117,300 minutes, which is 81 days. 2. It is 0.366, and $e^{-1}$ is 0.368. The formula $\left(1+\frac xn\right)^n\to e^x$ with $x=-1$ says so. More than one time in three he goes home with nothing. 3. A lead that has been won in 100 minutes is a fixed number, 360.5 in logarithms. After that he loses in each minute, after minute 200 more than $\frac12$. A fixed lead is used up by a loss that goes on.
:::

## History notes

**A name for a hundred zeros.** The number that Oliver had at minute 10 is called a googol. The American mathematician Edward Kasner asked his nephew, who was nine years old, for a name for it. The boy was certain that the number is not infinite, and so it had to have a name. For a still larger number he proposed "googolplex": a 1, and then zeros until you get tired. Kasner did not keep to this, because different people get tired at different times. In his book of 1940 a googolplex has a googol of zeros. The name of the search engine Google is a misspelling of googol.

*Source: J. J. O'Connor and E. F. Robertson, "Edward Kasner", MacTutor History of Mathematics, University of St Andrews.*
