---
title: The Curve and Its Lamp
form: 2
quote: "Kindly make a lamp for the enclosed curve. The coffee stain is not part of it."
by: "An order that came with the morning post"
---

By noon three orders lay on the workbench of the rope walk. The first sheet showed a wave. The second showed a slide that never quite reached the floor. The third Professor Abel had brought himself. It showed a valley, drawn with so hard a pencil that one had to hold it to the window.

Each customer wanted the same thing. The lamp should throw his curve on the wall, at each mark of the ring.

## Measure at one mark

The recipe was known from the last tale. If a lamp makes a curve at all, its labels can be measured at the mark below it: the height is $c_0$, the slope is $c_1$, and the slope number $n$ is $n!\,c_n$. So take the curve $f$, measure all its slopes at mark $0$, divide each by its $n!$, and hang the results on the wicks. The lamp that one gets,

$$f(0)+f'(0)\,x+\frac{f''(0)}2\,x^2+\frac{f'''(0)}6\,x^3+\cdots,$$

is called the **Taylor series** of $f$ at $0$. If one stops after wick $n$, it is the Taylor polynomial of an earlier chapter.

But read the recipe once more. It begins with "if". It says which labels the lamp must have if there is one. Whether this lamp then makes the curve, it does not say. So the keeper asks two questions about each order. At which marks can the lamp be read? And is the height that one reads there the height of the curve?

## The first order: a wave

The wave was $\sin x$. An earlier chapter found its slopes, and they go round in a circle: $\sin x$, then $\cos x$, then $-\sin x$, then $-\cos x$, and then the same again. Since $\sin0=0$ and $\cos0=1$, one measures

| Slope number | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Measured at mark 0 | 0 | 1 | 0 | −1 | 0 | 1 |
| Label | $0$ | $1$ | $0$ | $-\frac16$ | $0$ | $\frac1{120}$ |

The keeper hung up the labels, and the lamp makes $x-\frac{x^3}6+\frac{x^5}{120}-\cdots$. It can be read at each mark, for the factor from one burning wick to the next goes to $0$.

![Figure 1. The wave and the lamp after the wicks 1, 3, 5, 7 and 9. Each new wick holds on to the wave a little longer.](figs/01-en.svg)

Is it the wave? Alice began with wick $1$ alone. This lamp makes the line $x$, and the difference between wave and lamp is $d=\sin x-x$. At mark $0$ the height and the slope of $d$ are $0$. The slope of its slope is $-\sin x$, since the line gives nothing there. It lies between $-1$ and $1$.

Now walk from mark $0$ to the right. The slope of $d$ starts at $0$ and changes at a rate between $-1$ and $1$. So at mark $x$ it lies between $-x$ and $x$. And $d$ itself starts at $0$ with such a slope, so it goes up or down by at most the area under the line $x$, which is $\frac{x^2}2$. At mark $1$ the lamp is therefore wrong by at most $\frac12$. In truth it is wrong by $0.16$.

With more wicks there are more steps of this kind. After wick $n$ the wave and the lamp agree at mark $0$ in the height and in all slopes up to number $n$. So $d$ and these slopes of $d$ start at $0$. Slope number $n+1$ of $d$ is that of the wave alone, and it lies between $-1$ and $1$. Then slope number $n$ has at mark $x$ at most the size $x$, the one before it at most $\frac{x^2}2$, the next at most $\frac{x^3}6$. After $n+1$ steps we are at $d$ itself, and its size is at most

$$\frac{x^{n+1}}{(n+1)!}.$$

On the left the same holds with $|x|$. At mark $3$ this looks as follows.

| After wick | Height of the lamp | It is wrong by | At most |
|---:|---:|---:|---:|
| 1 | 3.0000 | 2.8589 | 4.5000 |
| 3 | −1.5000 | 1.6411 | 3.3750 |
| 5 | 0.5250 | 0.3839 | 1.0125 |
| 7 | 0.0911 | 0.0500 | 0.1627 |
| 9 | 0.1453 | 0.0042 | 0.0163 |
| 11 | 0.1409 | 0.0002 | 0.0011 |

The bounds go to $0$. From $\frac{3^n}{n!}$ to the next one the factor is $\frac3{n+1}$, and from $n=5$ on it is at most $\frac12$. At mark $100$ one waits longer, until $n+1$ is larger than $200$, but then the same happens. So the lamp makes the wave, at each mark of the line. With it one can calculate a sine to as many digits as one likes, and one needs only to multiply, divide and add. The first order was finished.

The same reasoning works for each curve whose slopes do not grow too wildly. Suppose that on the whole way from mark $0$ to mark $x$ slope number $n$ has at most the size $M\cdot K^n$, with two fixed numbers $M$ and $K$ for all $n$. Then the bound is $M\frac{(K|x|)^{n+1}}{(n+1)!}$, and it goes to $0$ too. For the wave $M=K=1$.

## The second order: a slide

The slide was the curve $\frac1x$. At mark $0$ there is nothing to measure, for it breaks there. So the keeper hung this lamp above mark $1$. The wicks then count the distance $x-1$, and one measures at mark $1$. The slopes there are $1,-1,2,-6,24,\ldots$, and slope number $n$ is $(-1)^n\,n!$. Divided by $n!$ this gives the labels $1,-1,1,-1,\ldots$, and the lamp makes

$$1-(x-1)+(x-1)^2-(x-1)^3+\cdots$$

These slopes grow like $n!$, faster than each $M\cdot K^n$, so the reasoning from the wave says nothing here. But we know this sum. It is the geometric series: each share is $-(x-1)$ times the one before. If $|x-1|<1$, the sum is $\frac1{1+(x-1)}=\frac1x$. So the lamp makes the slide, between mark $0$ and mark $2$. Beyond mark $2$ the slide goes on, and the lamp is dark.

![Figure 2. The slide 1/x and its lamp above mark 1. The thin curves show the lamp after wick 7 and after wick 8. Between 0 and 2 they come to the curve. After mark 2 they fly away.](figs/02-en.svg)

The customer was content, because his room was short. And Alice noted that one need not always measure. A curve has at most one power series above a mark. So if one finds a power series for it in any other way, that is its Taylor series.

## The third order: a valley

"My curve is a valley," said Professor Abel. "Do measure at mark $0$." On his sheet stood

$$g(x)=e^{-1/x^2}\quad\text{for }x\neq0,\qquad g(0)=0.$$

Here $e$ is the number $2.718$ from an earlier chapter, and $e^{-1/x^2}$ is $1$ divided by $e^{1/x^2}$. At mark $1$ this is $\frac1e$, about $0.37$. At mark $\frac12$ one has $\frac1{x^2}=4$, and the height is $\frac1{e^4}$, only $0.018$. The nearer one comes to mark $0$, the larger is $\frac1{x^2}$, and the lower is the valley. Far outside it rises to nearly $1$ span.

| Mark | 2 | 1 | 0.5 | 0.3 | 0.2 | 0.1 |
|---|---:|---:|---:|---:|---:|---:|
| Height | 0.78 | 0.37 | 0.018 | 0.000015 | $1.4\cdot10^{-11}$ | $3.7\cdot10^{-44}$ |

At mark $0.1$ the height has $43$ zeros after the point before another digit comes. The share $x^{10}$ of a wick is $10^{-10}$ there, with $9$ zeros, so it is far higher than the valley. This is so for each wick, if one goes near enough to mark $0$: there the valley lies lower than the power $x^n$.

![Figure 3. The floor from mark 0 to mark 0.5, with the heights much enlarged. Near mark 0 the valley lies under each of the three powers.](figs/03-en.svg)

So what does one measure at mark $0$? The height is $0$. The slope is $0$. The slope of the slope is $0$. An earlier chapter calculated all slopes of this curve at $0$, and each of them is $0$. (We take its result here on trust. The heights in the table make it easy to believe.) The labels are therefore

$$0,\;0,\;0,\;0,\;\ldots$$

The keeper hung noughts on all the wicks. He had never built a lamp that needed less oil. Then he lit it, and at each mark the point of light lay at height $0$. This lamp can be read everywhere, and its ring has no edge. But it shows a flat line. The valley climbs to both sides, and the lamp agrees with it at mark $0$ and at no other mark.

![Figure 4. The valley and its lamp, a flat line at height 0. Between −0.4 and 0.4 the valley is too low for the pencil, as the table shows. It touches the line only at mark 0.](figs/04-en.svg)

::: {.verse}
**The Lamp of Noughts**

| The height was nought, the slope was nought,
|     And nought was all we found.
| We hung them up, as we were taught,
|     And no wick made a sound.
|
| The lamp was lit, and from it came
|     A line along the floor.
| The valley meets it, all the same,
|     At zero, and no more.
:::

## Two curves, one row of labels

Did anyone make a mistake? No. The Professor laid his sheet on the first one and drew a third curve, the wave with the valley added, $\sin x+g(x)$. At mark $2$ it is higher than the wave by more than three quarters of a span. But at mark $0$ the valley adds nothing, not to the height and not to a single slope. So both curves give the same measurements at mark $0$, the same labels, and the same lamp.

![Figure 5. The wave and the wave with the valley. At mark 0 all their slopes agree, so both lead to one lamp. It makes the lower curve.](figs/05-en.svg)

This lamp cannot make both curves, and we know that it makes the wave. So all the slopes at one mark, endlessly many of them, do not yet tell the curve beside it. The last tale said that two *lamps* with the same curve have the same labels. It did not say that two *curves* with the same labels are equal.

Where does the reasoning of the wave break? For the valley the difference between curve and lamp is the whole valley, after each wick the same. It does not shrink. If the slopes of the valley stayed below some $M\cdot K^n$ around mark $0$, the difference would have to shrink, as it did for the wave. So they do not stay below any such bound, though at mark $0$ itself they are all $0$. For the bound one needs the slopes on the whole way from mark $0$ to mark $x$.

A curve that near a mark is made by its lamp above this mark is called **analytic** there. The keeper now has a sheet for his customers.

| Curve | Labels, measured at | The lamp makes the curve |
|---|---|---|
| $\sin x$ | mark $0$: $0,1,0,-\frac16,\ldots$ | at each mark |
| a polynomial | mark $0$: its own coefficients | at each mark, with finitely many wicks |
| $\frac1x$ | mark $1$: $1,-1,1,-1,\ldots$ | between $0$ and $2$ |
| $\frac1{1+x^2}$ | mark $0$: $1,0,-1,0,1,\ldots$ | between $-1$ and $1$ |
| the valley | mark $0$: $0,0,0,0,\ldots$ | only at mark $0$ |

## The road so far

![Figure 6. The labels come from one mark. Whether the lamp then makes the curve is a question of its own, and there are three answers.](figs/06-en.svg)

The Professor paid for his lamp without a complaint and took it home. When the bench was cleared, a small slip was found under the third sheet. There was no curve on it, only an order in one line: "One lamp for $(1+x)^{\frac12}$, please." Oliver could multiply $1+x$ by itself twice, or three times. But half a time?

## The mathematical secret

> Let $f$ have derivatives of each order near $a$. Its Taylor series at $a$ is
>
> $$\sum_{n\ge0}\frac{f^{(n)}(a)}{n!}\,(x-a)^n.$$
>
> Suppose that $r>0$ and that there are numbers $M$ and $K$ with $|f^{(n)}(x)|\le M K^n$ for all $n$ and all $x$ with $|x-a|<r$. Then the series converges to $f(x)$ for each such $x$. Without a condition of this kind it can converge to another function.

$f^{(n)}(a)$ is slope number $n$ at mark $a$, with $f^{(0)}=f$. For $a=0$ one also says **Maclaurin series**. The sum up to $n$ is the Taylor polynomial. The difference between $f$ and it is the remainder, and its size is at most $\frac{M(K|x-a|)^{n+1}}{(n+1)!}$. The condition is enough but not necessary: $\frac1x$ near $1$ does not fulfil it. $f$ is analytic at $a$ if its Taylor series there converges to $f$ on some interval around $a$. For $\sin$, $\cos$ and $e^x$ the series converge to the functions everywhere. For $e^x$ all slopes are $e^x$, so on $-r<x<r$ one takes $M=e^r$ and $K=1$. The function $e^{-1/x^2}$, with the value $0$ at $0$, has derivatives of each order, and it is not analytic at $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Taylor series | Measure at one mark, divide by $n!$, hang up the labels | Calculate a curve with $+$ and $\times$ alone |
| Two questions | Can it be read? Is it right? | Test a lamp before you trust it |
| The bound for the rest | Start at $0$, and go from slope number $n+1$ back to the height, one area at a time | Prove that the lamp is right |
| Another mark | The slide, measured at mark $1$ | Go where the curve is healthy |
| The flat valley | A lamp of noughts shows the floor | One mark does not know the whole curve |
| Analytic | Curve and lamp agree near the mark | Know when one may calculate with the lamp |

## Think about it

1. Find the Taylor series of $\frac1{2-x}$ at $0$ without measuring a single slope. Between which marks does it make the curve?
2. Make a lamp above mark $1$ for the curve $x^3$. How many wicks burn?
3. The gentle hill $\frac1{1+x^2}$ has the lamp $1-x^2+x^4-\cdots$. What is slope number $10$ of the hill at mark $0$?

::: {.answers}
**Answers.** 1. $\frac1{2-x}=\frac12\cdot\frac1{1-x/2}=\frac12+\frac x4+\frac{x^2}8+\cdots$, between $-2$ and $2$. It is the Taylor series, because there is only one power series for this curve. 2. At mark $1$ the height is $1$ and the slopes are $3,6,6$, then $0$. So $x^3=1+3(x-1)+3(x-1)^2+(x-1)^3$, and four wicks burn. 3. The label of wick $10$ is $-1$, so the slope is $-10!=-3\,628\,800$.
:::

## History notes

**On the back of a letter.** James Gregory wrote to John Collins about series of this kind on 15 February 1671. His own notes for the discovery still exist. They stand on the back of a letter that an Edinburgh bookseller had sent him on 30 January. When Collins answered that Newton had found something similar, Gregory decided to wait until Newton had published. Brook Taylor published the series in 1715. The idea came to him, he wrote, from a remark that John Machin had made in Child's Coffeehouse. It was called Taylor series only from 1785 on.

*Sources: "James Gregory" and "Brook Taylor", MacTutor, University of St Andrews.*

**Cauchy's flat curve.** Around the time when mathematicians argued about what a function is, many strange examples were made. Augustin-Louis Cauchy gave an early one, the valley of this tale. He noted that all its derivatives at $0$ are $0$, so that its Taylor series converges everywhere and equals the function only at $0$. In the 1870s Paul du Bois-Reymond made another one: a continuous function whose Fourier series, an endless sum of waves, diverges at a point.

*Source: "The function concept" and "Paul du Bois-Reymond", MacTutor, University of St Andrews.*
