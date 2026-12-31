---
title: The Top Drawer
form: 2
quote: "He never looks. One day he will take hold of me by the wrong end, and then we shall both know more."
by: "The saw in the top drawer"
---

The well digger's toolbox was heavier than the well digger. He had carried it up from the river on his back, and on the last bit of the road it was hard to say which of the two was carrying. He was a small old man, and on his hat he wore a lit candle, also at noon, in case of a hole. He put the box down beside the village pump and asked three things: how hard the ground was, how deep the well should be, and what there would be for dinner.

Professor Abel, who travels with Alice and Oliver, had measured the ground and written it on a slip. The deeper, the harder: at the depth $x$, in metres, the digging goes at the rate of $x^2$ hours for one metre. At $1$ metre that is a rate of $1$, at $2$ metres $4$, at $3$ metres $9$. The well was to be $3$ metres deep. How many hours is that, if no two places in the ground cost the same?

The digger read the slip. Without looking he put his hand into the top drawer, took out a tool and turned it once. "Nine," he said, and he asked again about dinner.

## Two books and one test

He was right, and Alice wanted to know why. The work is the area under the curve of $x^2$ from $0$ to $3$, the integral $\int_0^3x^2\,dx$. Cutting it into thin layers and adding them would take all day. But there is a short way, which was proved in Chapter 11. The derivative of a function says how fast it changes at each place, that is, how steep its curve is there. If one knows a function $F$ whose derivative is $f$ at each place from $a$ to $b$, then

$$\int_a^bf(x)\,dx=F(b)-F(a).$$

Such an $F$ is called an **antiderivative** of $f$. For $x^2$ it is $\frac{x^3}3$, and $\frac{27}3-\frac03=9$.

![Figure 1. The slip of the first well. The area under the curve is the work. The tool from the drawer finds it without layers.](figs/01-en.svg)

So a tool is a pair: a function that it opens, and what comes out. This is what lay in the drawer.

| It opens | It gives | Where |
|---|---|---|
| $x^n$, with $n=0,1,2,\ldots$ | $\frac{x^{n+1}}{n+1}$ | for each $x$ |
| $x^r$, with any $r$ but $-1$ | $\frac{x^{r+1}}{r+1}$ | for $x>0$ |
| $\frac1x$ | $\ln x$ | for $x>0$ |
| $e^x$ | $e^x$ | for each $x$ |
| $\sin x$ | $-\cos x$ | for each $x$ |
| $\cos x$ | $\sin x$ | for each $x$ |
| $\frac1{\cos^2x}$ | $\tan x$ | between $-\frac\pi2$ and $\frac\pi2$ |
| $\frac1{1+x^2}$ | $\arctan x$ | for each $x$ |
| $\frac1{\sqrt{1-x^2}}$ | $\arcsin x$ | between $-1$ and $1$ |
| $\ln x$ | $x\ln x-x$ | for $x>0$ |

Here $\ln x$ is the natural logarithm, which undoes $e^x$. In the same way $\arctan$ undoes the tangent and $\arcsin$ undoes the sine.

Who made these tools, and how can one trust them? The professor had the other book with him, the one with the rules for derivatives. One takes what the tool gives, finds its derivative, and looks if the first column comes out again. The last line looks the strangest. By the product rule the derivative of $x\ln x$ is $1\cdot\ln x+x\cdot\frac1x$, that is, $\ln x+1$. Take away the derivative of $x$, which is $1$, and $\ln x$ is left, as it should be.

Nothing more is needed. An antiderivative may come from a calculation, a guess or a dream, because the test does not ask where it comes from. But to find one is harder than to test one. The book of derivatives has a rule for each product and for each function inside a function, and these rules always work. Some of them can also be read backwards, as we shall soon do, but then none of them works for every slip. One must see which line of the book could have made the function that stands there.

![Figure 2. A tool has two directions. To the right one must search for the antiderivative. To the left one finds the derivative, and this is the test.](figs/02-en.svg)

::: {.verse}
**The Song of the Top Drawer**

| I do not ask you who you are
|     Or who has sent you here.
| I turn you back. If, near and far,
|     My function will appear,
|
| Then you may lie among the rest,
|     For you have told me true.
| But if you do not pass the test,
|     I have no use for you.
:::

## The dinner at half past two

The next well was to be one metre deep, in clay, and the rate was $e^{2x}$ hours a metre. Oliver was allowed to choose the tool. He took the one for $e^x$, put in the $2x$ and got $e^2-e^0\approx6.39$ hours. They would begin at eight, so he ordered the dinner for half past two.

At twelve minutes past eleven the digger climbed out of the finished well, sat down at the empty table and took hold of his spoon. He held it until half past two.

What had gone wrong? Turn the answer back. By the chain rule the derivative of $e^{2x}$ is $2e^{2x}$, for the inside $2x$ runs twice as fast as $x$ and brings its own factor $2$. This is twice what stands on the slip. So one needs one half of the tool:

$$\int_0^1e^{2x}\,dx=\frac{e^2-e^0}2\approx3.19 .$$

One can also see it. The curve of $e^{2x}$ from $0$ to $1$ is the curve of $e^x$ from $0$ to $2$, pressed together to half its width. The heights are the same, and each strip is half as wide.

![Figure 3. The same heights on half the width. The area is one half, and so are the hours.](figs/03-en.svg)

So for each function with a straight inside $ax+b$, where $a$ is not $0$: if $f$ has the antiderivative $F$, then $f(ax+b)$ has the antiderivative $\frac1aF(ax+b)$. For example, $\cos(3x+1)$ gives $\frac13\sin(3x+1)$.

## A function that has brought a partner

The third slip said $\frac x{1+x^2}$, one metre deep. Here the inside is $1+x^2$. It is not straight, and its derivative is not a number but $2x$. But look above the line: there stands an $x$. The function has brought the derivative of its inside along, or at least one half of it.

Now a tool from the chain rule fits. If $g(x)$ is a positive function, then the derivative of $\ln g(x)$ is $\frac{g'(x)}{g(x)}$. With $g(x)=1+x^2$ this is $\frac{2x}{1+x^2}$, twice our slip. So take half:

$$\int_0^1\frac x{1+x^2}\,dx=\frac{\ln2-\ln1}2\approx0.347 .$$

A power can have a partner too. In $x^2\sqrt{1+x^3}$ the inside $1+x^3$ has the derivative $3x^2$, and $x^2$ stands beside the root. A root is a power, $\sqrt u=u^{1/2}$, and by the second line of the drawer it gives $\frac23u^{3/2}$. Try $\frac23(1+x^3)^{3/2}$. Turned back, it gives $3x^2\sqrt{1+x^3}$, three times what we want. So we take a third of it, and $\frac13\cdot\frac23=\frac29$. The antiderivative is $\frac29(1+x^3)^{3/2}$. From $0$ to $2$ this makes $\frac29(27-1)=\frac{52}9\approx5.78$.

| On the slip | The inside $g$ | Its derivative | The partner that is there | It gives |
|---|---|---|---|---|
| $\frac x{1+x^2}$ | $1+x^2$ | $2x$ | $x$, one half of it | $\frac12\ln(1+x^2)$ |
| $x^2\sqrt{1+x^3}$ | $1+x^3$ | $3x^2$ | $x^2$, one third of it | $\frac29(1+x^3)^{3/2}$ |
| $\sqrt{1+x^3}$ | $1+x^3$ | $3x^2$ | none | nothing with this tool |

A missing number does no harm, because a fixed factor may go in front of the integral. But in the last line an $x^2$ is missing. One cannot write it in and divide by it in front, for at each depth it is a different number.

## Two bills for one well

The fourth well was $1.5$ metres deep, at the rate of $2\sin x\cos x$. Alice took $\sin x$ as the inside, with $\cos x$ as its partner, and got $\sin^2x$. Oliver took $\cos x$, whose derivative is $-\sin x$, and got $-\cos^2x$. Each tested the other's answer in the professor's book, hoping for a mistake, and both answers passed.

| | At $0$ | At $1.5$ | Difference |
|---|---:|---:|---:|
| Alice, $\sin^2x$ | 0.000 | 0.995 | 0.995 |
| Oliver, $-\cos^2x$ | −1.000 | −0.005 | 0.995 |

Since $\sin^2x+\cos^2x=1$, Alice's function lies above Oliver's by exactly $1$, at each depth. The bill takes a difference of two values, and there the $1$ falls out. It is so with any two antiderivatives of one function on one interval. Their difference has the derivative $0$ everywhere, and a function that has the speed $0$ all the time does not move. So they differ by a fixed number. People write $+C$ behind an antiderivative to remember that number.

![Figure 4. Two answers, one above the other by 1. From the top to the bottom of the well both rise by the same amount.](figs/04-en.svg)

## Where the drawer ends

Under the fifth place lay a thin sheet of rock, and the professor had measured from there: $x$ was negative above the rock and positive below it. The nearer to the rock, the harder the ground, and the slip said $\frac1{x^2}$ hours for a metre. The tool is $-\frac1x$, for its derivative is $\frac1{x^2}$ on both sides. From $-2$ to $-1$ it gives $1-\frac12=\frac12$ hour, and from $1$ to $2$ it gives $-\frac12+1=\frac12$ hour.

The well was to go from $-1$ to $1$. Oliver put in the two numbers and got $-1-1=-2$, so that the digger would have to give back two hours. Each metre costs time, and the sum cannot be negative. But at $0$ the tool has no value, and $\frac1{x^2}$ has none either: near the rock the curve rises without end. The rule asks for $F'=f$ at each place from $a$ to $b$, and at $0$ it fails. The tool may be used on each side, and never across.

It is the same with $\frac1x$. For negative $x$ its tool is $\ln(-x)$, for the derivative of this is $\frac{-1}{-x}=\frac1x$. Both sides together are written $\ln|x|$, where the **absolute value** $|x|$ is the number without its sign: $|-3|=3$ and $|3|=3$.

![Figure 5. On the left side and on the right side the tool works. No bill may cross the gap at 0.](figs/05-en.svg)

Then came a slip with $e^{-x^2}$. The hand went into the drawer, felt about for some time and came back empty. The area is there: the curve has no jump, and from $0$ to $1$ thin layers give about $0.747$. The area from $0$ up to $x$ is even an antiderivative, as Chapter 11 has shown. But there is no formula for it that is put together from the functions that we know here: powers, roots, $e^x$, $\ln x$, sine, cosine and the ones that undo them. It is so with $\frac{\sin x}x$ and $\frac1{\ln x}$ too. This was proved in the nineteenth century, and we take it on trust. Whoever looks longer will not find one.

## The road so far

![Figure 6. Three questions to a slip. The way forks at each one.](figs/06-en.svg)

::: {.verse}
**On the Inside of the Lid**

| Is something straight inside? Then mind
|     The factor that it brings.
| A partner, when there's one to find,
|     Will open harder things.
|
| Two answers, one above, one under,
|     Will send one bill to you.
| But where the ground is torn asunder
|     No tool will take you through.
:::

On the last slip of the day stood $\frac{5x+1}{(x-1)(x+2)}$, from $2$ to $4$ metres. The digger did not reach for the drawer. He held the slip against his candle, turned it round and passed his thumb over the line in the middle. This one, he said, had not been made in one piece. How can one see where a fraction has been glued?

## The mathematical secret

> **Antiderivative.** If $F'=f$ on an interval that contains $a$ and $b$, and $f$ is continuous there, then $\int_a^bf(x)\,dx=F(b)-F(a)$. Any two antiderivatives of $f$ on one interval differ by a constant.
>
> **Three rules**, each on an interval where all the functions have a meaning and $F'=f$:
>
> - Straight inside: $f(ax+b)$ has the antiderivative $\frac1aF(ax+b)$, if $a\ne0$.
> - Logarithm: $\frac{g'}g$ has the antiderivative $\ln|g|$, if $g$ is nowhere $0$.
> - Power: $g^r\,g'$ has the antiderivative $\frac{g^{r+1}}{r+1}$, if $r\ne-1$ and $g>0$. For $r=1,2,3,\ldots$ the function $g$ may have any sign.
>
> **On trust (Liouville).** $e^{-x^2}$, $\frac{\sin x}x$ and $\frac1{\ln x}$ have antiderivatives, but none that is a formula in the elementary functions.

The dash in $F'$ means the derivative, and $|g|$ is the absolute value of $g$. Each rule is a line of the derivative book read from right to left, and all three come from the chain rule. "On an interval" is the condition that Oliver forgot at the rock.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Antiderivative | A tool that is turned back for the test | An area from two values |
| Straight inside | The same curve, pressed to half its width | Divide by the factor $a$ |
| Partner | An $x$ that stands above $1+x^2$ | See the chain rule from behind |
| $+C$ | Two curves, one above the other by $1$ | Two right answers for one bill |
| No formula | A hand that comes back empty | Know when to stop looking |

## Think about it

1. Which tool opens $\frac1{1+4x^2}$, and what is the area from $0$ to $\frac12$?
2. Oliver says that $\tan x$ is not in the drawer. Can you open it? Write it as $\frac{\sin x}{\cos x}$.
3. Alice wants to use the partner rule on $\sqrt{1+x^3}$. She writes $\frac1{3x^2}\cdot3x^2\sqrt{1+x^3}$ and puts $\frac1{3x^2}$ in front. The test shows that the result is wrong. Which rule for derivatives has she broken?

::: {.answers}
**Answers.** 1. It is $\frac1{1+u^2}$ with the straight inside $u=2x$. So the antiderivative is $\frac12\arctan(2x)$, and the area is $\frac12\arctan1=\frac\pi8\approx0.393$. 2. Below stands $\cos x$, and its derivative is $-\sin x$. So $-\ln|\cos x|$ is an antiderivative, on each interval where $\cos x$ is not $0$. 3. The product rule. If one turns $\frac1{3x^2}\cdot\frac23(1+x^3)^{3/2}$ back, the first factor changes too and brings a second term. Only a fixed factor may be moved in front.
:::

## History notes

**The proof that nobody will find it.** In the years 1832 and 1833 Joseph Liouville asked when the integral of an algebraic function is algebraic itself. After four papers on this he went on to the general question: which integrals can be written "in finite terms", that is, with a formula from the usual functions? He had begun without knowing the work of Abel, a Norwegian who shares only his name with our professor, and later he took up several of Abel's ideas. The best known case today is $e^{-x^2}$, which has no such formula. One can read a proof with nothing but calculus and some algebra. So the hand in the drawer comes back empty for a reason.

*Source: J. J. O'Connor and E. F. Robertson, "Joseph Liouville", MacTutor; B. Conrad, "Impossibility theorems for elementary integration", Stanford University.*
