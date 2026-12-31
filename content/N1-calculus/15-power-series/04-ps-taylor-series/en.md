---
title: The Curve and Its Lamp
form: 2
quote: "Kindly make a lamp for the enclosed curve. The coffee stain is not part of it."
by: "An order that came with the morning post"
---

By noon three orders lay on the workbench of the rope walk. The first sheet showed a wave. The second showed a slide that never quite reached the floor. The third came from Professor Abel, and it looked empty, until one held it to the window.

Each customer wanted the same thing. The lamp should throw his curve on the wall, at each mark of the ring, and not one that only looks like it.

## Measure at one mark

The recipe was known from the last tale. If a lamp makes a curve at all, its labels can be measured at the mark below it: the height is $c_0$, the slope is $c_1$, and the slope number $n$ is $n!\,c_n$. So take the curve $f$, measure all its slopes at mark $0$, divide each by its $n!$, and hang the results on the wicks. The lamp that one gets,

$$f(0)+f'(0)\,x+\frac{f''(0)}2\,x^2+\frac{f'''(0)}6\,x^3+\cdots,$$

is called the **Taylor series** of $f$ at $0$. If one stops after wick $n$, it is the Taylor polynomial of an earlier chapter.

But read the recipe once more. It begins with "if". It says which labels the lamp must have if there is one. Whether this lamp then makes the curve, it does not say. And there are two questions, not one: can the lamp be read, and is the height that one reads the right one?

## The first order: a wave

The wave was $\sin x$. Its slopes are quickly found, because they go round in a circle: $\sin x$, then $\cos x$, then $-\sin x$, then $-\cos x$, and then the same again. At mark $0$ one measures

| Slope number | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Measured at mark 0 | 0 | 1 | 0 | −1 | 0 | 1 |
| Label | $0$ | $1$ | $0$ | $-\frac16$ | $0$ | $\frac1{120}$ |

The keeper hung up the labels, and the lamp makes $x-\frac{x^3}6+\frac{x^5}{120}-\cdots$. It can be read at each mark, for the factor from one burning wick to the next goes to $0$.

![Figure 1. The wave and the lamp after the wicks 1, 3, 5, 7 and 9. Each new wick holds on to the wave a little longer.](figs/01-en.svg)

Is it the wave? Alice looked at the difference $d$ between the wave and the lamp after wick $n$. At mark $0$ the two agree in the height and in the slopes up to number $n$. So $d$ starts there with the height $0$, the slope $0$, and so on up to slope number $n$. And slope number $n+1$ of $d$ is that of the wave alone, since the polynomial has no such slope any more. It lies between $-1$ and $1$ everywhere.

Now walk from mark $0$ to mark $x$, on the right, and undo the slopes one by one. Slope number $n$ of $d$ starts at $0$ and changes at a rate of at most $1$, so at mark $x$ it is at most $x$. The slope before it starts at $0$ and has the rate at most $x$, so it is at most the area $\frac{x^2}2$. The next is at most $\frac{x^3}6$. After $n+1$ such steps we are at $d$ itself, and it is at most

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

The bounds go to $0$. From $\frac{3^n}{n!}$ to the next one the factor is $\frac3{n+1}$, and from $n=5$ on it is at most $\frac12$. At mark $100$ one waits longer, until $n+1$ is larger than $200$, but then the same happens. So the lamp makes the wave, at each mark of the line. The first order was finished.

The same reasoning works for each curve whose slopes do not grow too wildly. If from mark $0$ to mark $x$ slope number $n$ is at most $M\cdot K^n$, with two fixed numbers $M$ and $K$ for all $n$, then the bound is $M\frac{(K|x|)^{n+1}}{(n+1)!}$, and it goes to $0$ too.

## The second order: a slide

The slide was the curve $\frac1x$. At mark $0$ there is nothing to measure, for it breaks there. So the keeper hung this lamp above mark $1$. The wicks then count the distance $x-1$, and one measures at mark $1$. The slopes there are $1,-1,2,-6,24,\ldots$, and slope number $n$ is $(-1)^n\,n!$. Divided by $n!$ this gives the labels $1,-1,1,-1,\ldots$, and the lamp makes

$$1-(x-1)+(x-1)^2-(x-1)^3+\cdots$$

These slopes grow like $n!$, faster than each $M\cdot K^n$, so the reasoning from the wave says nothing here. But we know this sum. It is the geometric series, each share is $-(x-1)$ times the one before. If $|x-1|<1$, the sum is $\frac1{1+(x-1)}=\frac1x$. So the lamp makes the slide, between mark $0$ and mark $2$. Beyond mark $2$ the slide goes on, and the lamp is dark.

![Figure 2. The slide 1/x and its lamp above mark 1. Between 0 and 2 the lamp makes the curve. After mark 2 there is only the curve.](figs/02-en.svg)

The customer was content, because his room was short. And Alice noted two things. A bound on the slopes is one way to show that a lamp is right, and there are others. If one finds a power series for a curve by any road, one has its Taylor series, because there is only one.

## The third order: a valley

Professor Abel had come himself. "My curve is a valley," he said. "Do measure at mark $0$." His sheet showed the curve

$$g(x)=e^{-1/x^2}\quad\text{for }x\neq0,\qquad g(0)=0.$$

At the marks far outside the valley rises to a height of nearly $1$ span. Toward the middle it gets flat. How flat, that Alice did not believe until she had worked it out.

| Mark | 2 | 1 | 0.5 | 0.3 | 0.2 | 0.1 |
|---|---:|---:|---:|---:|---:|---:|
| Height | 0.78 | 0.37 | 0.018 | 0.000015 | $1.4\cdot10^{-11}$ | $3.7\cdot10^{-44}$ |

At mark $0.1$ the height has $43$ zeros after the point before a digit comes. The share $x^{10}$ of a wick is $10^{-10}$ there, and that is a mountain against it. This is so for each wick, if one goes near enough to mark $0$: the valley is flatter than each power $x^n$.

![Figure 3. The first half step of the floor, much enlarged. Near mark 0 the valley lies under each of the three powers.](figs/03-en.svg)

So what does one measure at mark $0$? The height is $0$. The slope is $0$. The slope of the slope is $0$. An earlier chapter calculated all slopes of this curve at $0$, and each of them is $0$. (We take its result here on trust. The heights in the table make it easy to believe.) The labels are therefore

$$0,\;0,\;0,\;0,\;\ldots$$

The keeper hung noughts on endlessly many wicks. It was the lamp with the least oil that he had ever built. Then he lit it, and at each mark of the floor the point of light lay quietly at height $0$. One can read this lamp everywhere, the ring has no edge, and nothing is dark. But what one reads is a floor. The valley climbs to both sides, and the lamp agrees with it at mark $0$ and at no other mark.

![Figure 4. The valley and its lamp. The lamp shows a flat line at height 0. Only at mark 0 the two have the same height.](figs/04-en.svg)

::: {.verse}
**The Lamp of Noughts**

| The height was nought, the slope was nought,
|     And nought each slope thereafter.
| We hung the noughts, as we were taught,
|     On wicks from floor to rafter.
|
| The lamp was lit, and from it came
|     A line along the floor.
| At zero they are both the same,
|     And not at one mark more.
:::

## Two curves, one row of labels

Did anyone make a mistake? No. The Professor laid his sheet on the first one and drew a third curve, the wave with the valley added, $\sin x+g(x)$. At mark $2$ it is higher than the wave by more than three quarters of a span. But at mark $0$ the valley adds nothing, not to the height and not to a single slope. So both curves give the same measurements at mark $0$, the same labels, and the same lamp.

![Figure 5. The wave and the wave with the valley. At mark 0 all their slopes agree, so both lead to one lamp. It makes the lower curve.](figs/05-en.svg)

One lamp makes one curve. It cannot serve both, and here it is the wave that is right. All slopes at one mark, endlessly many of them, still do not know the curve beside it. The last tale said: two *lamps* with the same curve have the same labels. It never said that two *curves* with the same labels are equal.

Where does the reasoning of the wave break? For the valley the difference between curve and lamp is the whole valley, after each wick the same. It does not shrink. So its slopes near mark $0$ cannot stay below any $M\cdot K^n$, though at mark $0$ itself they are all $0$. One must know the slopes around the mark, and not only at it.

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
> Suppose there are numbers $M$ and $K$ with $|f^{(n)}(x)|\le M K^n$ for all $n$ and all $x$ with $|x-a|<r$. Then the series converges to $f(x)$ for each such $x$. Without such a condition it can converge to something else.

$f^{(n)}(a)$ is slope number $n$ at mark $a$, with $f^{(0)}=f$. The sum up to $n$ is the Taylor polynomial, and the difference between $f$ and it is the remainder, at most $\frac{M(K|x-a|)^{n+1}}{(n+1)!}$. The condition is enough but not necessary: $\frac1x$ near $1$ does not fulfil it. $f$ is analytic at $a$ if its Taylor series there converges to $f$ on some interval around $a$. For $\sin$, $\cos$ and $e^x$ the series converge to the functions everywhere. For $e^x$ all slopes are $e^x$, so on $-r<x<r$ one takes $M=e^r$ and $K=1$. The function $e^{-1/x^2}$, with the value $0$ at $0$, has derivatives of each order, and it is not analytic at $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Taylor series | Measure at one mark, divide by $n!$, hang up the labels | The only candidate for a lamp |
| Two questions | Can it be read? Is it right? | Do not mix them up |
| The bound for the rest | Start with noughts and undo the slopes, step by step | Prove that the lamp is right |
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

**Cauchy's flat curve.** Around the time when mathematicians argued about what a function is, many strange examples were made. Augustin-Louis Cauchy gave an early one, the valley of this tale. He noted that all its derivatives at $0$ are $0$, so that its Taylor series converges everywhere and equals the function only at $0$. In 1876 Paul du Bois-Reymond made another one: a continuous function whose Fourier series, an endless sum of waves, diverges at a point.

*Source: "The function concept", MacTutor, University of St Andrews.*
