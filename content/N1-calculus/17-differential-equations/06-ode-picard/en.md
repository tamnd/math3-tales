---
title: When Was the Bucket Empty?
form: 2
quote: "I accuse nobody. I only want to know where the water was at a quarter to six."
by: "Professor Abel, chairman of the inquiry"
---

The bucket stood on a chair in the middle of the wash house, because it was the only one that had been there all the time. In the morning it had been full, 36 centimetres high. At six in the evening it was empty, and the plug from the hole in its bottom lay beside it. When did it run dry? Professor Abel opened the inquiry, and he had a rule with which he hoped to close it soon.

The water in a hole is pressed out by the water above it. The higher the water, the faster it goes, and the speed belongs to the square root of the height. Torricelli found this, and we take it on trust. For this bucket with its straight walls, the height $h$ in centimetres and the time $t$ in minutes, it gives

$$h'=-2\sqrt h.$$

If the plug comes out when the bucket is full, the solution is $h=(6-t)^2$. For its slope is $-2(6-t)$, and $6-t$ is the root of $h$. The heights after each minute are 36, 25, 16, 9, 4, 1, 0. After six minutes nothing is left, and from then on the height stays 0.

![Figure 1. The bucket after the plug has come out. The lower the water, the slower it falls, and after six minutes it is all gone.](figs/01-en.svg)

So much for forwards. The inquiry needs the other direction. One knows the end, an empty bucket at six o'clock, and one knows the rule exactly. Then one should be able to run the film backwards and see the water come back. Whoever has the rule and one point has the whole curve. So it was in 17.2 and in 17.4.

## Three reports

In the film that runs backwards the water rises, so the rule has the other sign. Let $t$ now count the minutes before six o'clock, and let $y$ be the height:

$$y'=2\sqrt y,\qquad y(0)=0.$$

Alice, Oliver and the professor each worked out what the film shows, and each of them handed in a report.

| Minutes before six | Alice: height in cm | Oliver | Abel |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 2 | 4 | 0 | 0 |
| 4 | 16 | 4 | 0 |
| 6 | 36 | 16 | 4 |

By Alice's report the bucket ran dry exactly at six. By Oliver's it was two minutes earlier, and by the professor's four. The chairman asked which report was wrong, and he tested them one by one. Alice's curve is $t^2$. It has the slope $2t$, and this is twice the root of $t^2$. Oliver's curve is 0 up to minute 2 and then $(t-2)^2$. Up to minute 2 the slope is 0 and twice the root of 0 is 0. After that it is $2(t-2)$, as the rule wants. Where the two pieces meet, both have the height 0 and the slope 0, so there is no corner. The professor's own report passes in the same way. All three start with an empty bucket at six, and all three obey the rule at every moment.

![Figure 2. Three films that begin with the same empty bucket. The water may start to rise at any minute, and the rule has no objection.](figs/02-en.svg)

One could hand in a fourth report with 10 minutes, or with 200. There is even one in which the bucket was never full. The rule is exact and so is the start, and still they do not fix the curve. One says that the solution is not **unique**.

::: {.verse}
**The Film Run Backwards**

| The bucket stands there, dry and still,
|     I run the film from end to start.
| The water comes back when it will
|     And climbs the wall and plays its part.
|
| When does it start? At five to ten,
|     At ten, at half past ten, at one.
| The rule has looked, and looked again,
|     And finds that nothing wrong was done.
:::

## The rope that was not there

What did the snow have that the bucket lacks? For the snow the difference of two solutions decided it. If two heaps differ by 1 tonne, the rule tells them speeds that differ by a tenth of a tonne per day. The rule can treat two neighbours differently, but only as far as a short rope allows, and the rope is as long as a tenth of their distance.

In the bucket we compare the height 0 with a small height $y$.

| Height $y$ in cm | Rule for 0 | Rule for $y$ | Difference of the rules by difference of the heights |
|---:|---:|---:|---:|
| 1 | 0 | 2 | 2 |
| 0.01 | 0 | 0.2 | 20 |
| 0.0001 | 0 | 0.02 | 200 |

The last column grows without end. Near the dry bucket the rule treats two heights quite differently that can hardly be told apart, and so a film can leave the 0 without a push. If there is one fixed number $L$ such that the rules for two heights never differ by more than $L$ times the difference of the heights, we say that the rule has a rope of the strength $L$. The usual name is **Lipschitz condition**.

![Figure 3. On the left a rule with a rope: no line between two points of the curve is steeper than L. On the right the lines get steeper and steeper towards 0.](figs/03-en.svg)

With a rope there is at most one solution, and the proof is the glass of 17.2. Let $d$ be the difference of two solutions and $D=d^2$. The slope of $D$ is $2dd'$, and because of the rope it is at most $2LD$. Now multiply by the glass $e^{-2Lt}$. The product rule gives $De^{-2Lt}$ a slope that is at most 0. So this product never grows. It starts at 0, and as a square times something positive it cannot get below 0. So it stays 0, and the two solutions are one.

The same line tells more. If two solutions start at the distance $d$, then after the time $t$ they are at most $d\,e^{Lt}$ apart. The two corks of 17.1 had the rope 1 and started 20 centimetres apart. After 3 metres the bound is $0.2\cdot e^3$, about 4 metres, and they were exactly that far apart.

## Guess, and put it in

A rope says that there are not two solutions. Is there one at all? For the snow we had a formula. For a rule without a formula one has to build the solution, and it begins with a wrong guess.

Take $y'=y$ with $y=1$ at the start. The laziest guess is that nothing happens and $y$ stays 1. We put it into the rule. Then the slope is always 1, and adding up gives $1+t$. That is wrong too, but it is better. We put it in again: the slope is $1+t$, and adding up gives $1+t+\frac{t^2}2$. Each guess is the start plus the sum of the rule along the guess before. This is **Picard iteration**.

| Guess | Formula | Value at $t=1$ |
|---:|---|---:|
| 0 | $1$ | 1 |
| 1 | $1+t$ | 2 |
| 2 | $1+t+\frac{t^2}{2}$ | 2.5 |
| 3 | $1+t+\frac{t^2}{2}+\frac{t^3}{6}$ | 2.6667 |
| 5 | two terms more | 2.7167 |

The solution $e^t$ has the value 2.7183 there. The series from the wall of taps in Chapter 16 has come out, and nobody had asked for it.

![Figure 4. The guesses for y' = y. Each one is better than the last and holds on to the solution for longer.](figs/04-en.svg)

Why do the guesses settle? With each round the rope makes the change at most $L$ times as large, and the adding up divides by a number that grows by 1 each time. So the changes are at most like $t,\frac{t^2}2,\frac{t^3}6$, with powers of $L$ before them. Their sum has an end, and the guesses converge uniformly in the sense of Chapter 14. Therefore one may put the limit itself into the rule, and what comes out is the limit again. A curve that comes out as it went in is a solution.

## Only inside the box

One thing must be watched. The rope often holds only in a box around the start. The snowball rule $y'=y^2$ of 17.3 has no rope for all heights together. We take the start $y=1$ and a box that reaches 1 up, 1 down and 1 to the side. In it $y$ is at most 2, so the slope is at most 4. To get out at the top, a curve must climb by 1, and for this it needs at least a quarter of the time unit. For so long all guesses stay in the box, and for so long the solution is certain. In truth it lives until $t=1$. The theorem promises less than there is, but one may put a new box round the last point and go on.

![Figure 5. The box around the start. With slopes of at most 4 no curve can leave it at the top or the bottom before a quarter.](figs/05-en.svg)

And without a rope? If the rule is only continuous, at least one solution still exists near the start. This is a theorem of Peano, and we take it on trust. The bucket shows that there can be more.

## The road so far

![Figure 6. A continuous rule has a solution. Only the rope makes it the only one. Without it the bucket is possible.](figs/06-en.svg)

So the inquiry had to end without a verdict. The rule could not tell the time, for it knows nothing of wet stones. Stones in this wind dry in about half an hour, said Lummane, and that was the only evidence of the day. The professor closed the file and opened another. It held a rule for the lake, into which all the snow runs. This one had a rope in every box, so there is exactly one tomorrow. Whether the water in it reaches the doorstep, one would like to know. But the professor had tried everything in this book, and no formula had come out. How does one get a number from a tomorrow that is certain and that nobody can write down?

## The mathematical secret

> **Lipschitz condition.** A function $f(x,y)$ satisfies it in $y$ on a set $R$ if there is a number $L\ge0$ with $|f(x,y)-f(x,z)|\le L\,|y-z|$ for all $(x,y)$ and $(x,z)$ in $R$.
>
> **Theorem (Picard and Lindelöf).** Let $R$ be the rectangle $|x-x_0|\le a$, $|y-y_0|\le b$. Let $f$ be continuous on $R$ with $|f|\le M$, $M>0$, and with a Lipschitz condition in $y$. Let $h=\min\left(a,\frac bM\right)$. Then
> $$y'=f(x,y),\qquad y(x_0)=y_0$$
> has exactly one solution for $|x-x_0|\le h$.
>
> **Picard iteration.** The functions $\varphi_0=y_0$ and $\varphi_{n+1}(x)=y_0+\int_{x_0}^xf(t,\varphi_n(t))\,dt$ converge uniformly to it.
>
> **Two starts.** For two solutions $y$ and $z$ in $R$ one has $|y(x)-z(x)|\le|y(x_0)-z(x_0)|\,e^{L|x-x_0|}$.

How to read the signs: $\varphi_n$ is guess number $n$. $M$ is the greatest slope in the box, $L$ is the strength of the rope, and $h$ is how far the promise reaches. If the slope of $f$ in the direction of $y$ is never larger in size than $L$, there is a rope of strength $L$, by the mean value theorem of Chapter 8.

*Proof.* We take $x\ge x_0$. The other side follows by a reflection. A continuous $y$ is a solution exactly when $y(x)=y_0+\int_{x_0}^xf(t,y(t))\,dt$, by the main theorem of Chapter 11.

The guesses stay in $R$, for $|\varphi_{n+1}(x)-y_0|\le M(x-x_0)\le Mh\le b$. For their changes one has

$$|\varphi_{n+1}(x)-\varphi_n(x)|\le\frac{ML^n(x-x_0)^{n+1}}{(n+1)!}.$$

For $n=0$ this was just shown. From $n$ to $n+1$ one puts it into the integral, with $L$ in front. The sum of these bounds converges, like the series of $e^{Lh}$. So $\varphi_n$ converges uniformly to a continuous function $y$. By the rope $f(t,\varphi_n(t))$ converges uniformly to $f(t,y(t))$, so the limit may go under the integral, and $y$ is a solution.

For two solutions let $D=(y-z)^2$. Then $D'=2(y-z)(f(x,y)-f(x,z))\le2LD$, so $\bigl(De^{-2L(x-x_0)}\bigr)'\le0$ and $D(x)\le D(x_0)e^{2L(x-x_0)}$. The root of this is the last statement, and for equal starts it gives $y=z$. This is a simple case of an inequality of Grönwall.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Not unique | Three films that start with one empty bucket | A warning before "the solution" |
| Lipschitz condition | A rope between two neighbours | Exactly one tomorrow |
| The glass again | A square that starts at 0 and cannot grow | Proof that there is only one |
| Picard iteration | A lazy guess that is put into the rule | Builds the solution without a formula |
| The box | A curve that cannot get out before a quarter | How long the promise holds |

## Think about it

1. Take $y'=2xy$ with $y(0)=1$ and begin with the guess 1. Find the next three guesses. What do they approach?
2. Does $f(y)=|y|$ have a rope on the whole line? Does $\sqrt{|y|}$?
3. For $y'=1+y^2$ with $y(0)=0$ take the box with $a=b=1$. How far does the theorem reach? The solution is $\tan x$. How far does it really go?

::: {.answers}
**Answers.** 1. They are $1+x^2$, then $1+x^2+\frac{x^4}2$, then $1+x^2+\frac{x^4}2+\frac{x^6}6$. They approach $e^{x^2}$. 2. Yes, with $L=1$, for $\bigl||y|-|z|\bigr|\le|y-z|$. The root has none, for between 0 and $y$ the ratio is $\frac1{\sqrt{|y|}}$, and near 0 it exceeds every bound. 3. In the box $1+y^2\le2$, so $M=2$ and $h=\frac12$. The tangent goes on up to $\frac\pi2\approx1.57$.
:::

## History notes

**The walker to school.** Giuseppe Peano grew up on a farm in Italy and walked the five kilometres to the school in Cuneo and back each day. In 1886 he proved that $y'=f(x,y)$ has a solution if only $f$ is continuous. Cauchy and Lipschitz had needed stronger conditions. Four years later he showed that the solution need not be the only one. His example was $y'=3y^{2/3}$ with $y(0)=0$.

*Source: J. J. O'Connor and E. F. Robertson, "Giuseppe Peano", MacTutor History of Mathematics, University of St Andrews.*

**A party and an inequality.** In May 1899 Thomas Hakon Grönwall and a friend had a drunken party in Stockholm that did some damage at the university. He was banned from it for half a year, found this too much and left for Berlin. He became an engineer, went to the United States in 1904 and worked for steel works. In 1912 he returned to mathematics, and in 1919 he proved the inequality that bears his name.

*Source: J. J. O'Connor and E. F. Robertson, "Thomas Hakon Gronwall", MacTutor History of Mathematics, University of St Andrews.*
