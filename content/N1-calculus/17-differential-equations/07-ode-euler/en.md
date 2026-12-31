---
title: One Step, and Look Again
form: 2
quote: "The first answer cost me two centimetres of pencil, and it was forty-six minutes late."
by: "Alice, with a very short pencil"
---

One gets the number with a pencil. That was the whole secret, and of Alice's pencil half was left. It was evening, and the professor's rule for the lake lay on the table. A warm wind was announced for midnight. From then on more snow would melt from hour to hour and run into the lake, and the higher the lake stood, the more would leave it at the outlet.

Let $y$ be the height of the lake in metres above its height at midnight, and $t$ the hours since midnight. The rule said

$$y'=\frac{t-y^2}{20},\qquad y(0)=0.$$

If the lake rises by 1.5 metres, it comes over the doorstep of the wash house, and from there it runs down the path into the village. There is a gate across the path. The village wanted to know at what time it had to be shut. It did not ask for a formula. It asked for the time on the clock, and Lummane would carry the answer down that very night.

No formula made of the functions of this book solves this rule. We take that on trust. But the rule itself is there. At each moment and each height it tells the slope, like the corks in the stone basin of 17.1.

## Straight on for two hours

So Alice did what one does with a map of arrows. She began at the start, read off the slope there, and went straight on in this direction for two hours. Then she stopped and read off the slope at the new place.

| Hour $t$ | Height $y$ | Slope $\frac{t-y^2}{20}$ | Gain in two hours |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 2 | 0 | 0.1 | 0.2 |
| 4 | 0.2 | 0.198 | 0.4 |
| 6 | 0.6 | 0.282 | 0.56 |
| 8 | 1.16 | 0.333 | 0.67 |
| 10 | 1.83 | | |

This is **Euler's method**: new value = old value + step times slope. One needs no idea for it, only patience. Between hour 8 and hour 10 the lake passes 1.5 metres, and if one joins the two points by a line, this happens at 9:01. Lummane already had one boot on.

Oliver looked at the first row. By it the lake does not move at all between midnight and two. But the snow had been melting for two hours! At midnight the slope was 0, and Alice had believed this 0 for two whole hours. Until eight o'clock it is the same in each row: the slope grows during the step, and she takes the one from the beginning. So her line stays below the lake, and an alarm that comes too late is worse than one that comes too early.

![Figure 1. Alice's broken line with steps of two hours, and the lake. Each piece keeps the slope of its beginning, so the line stays behind.](figs/01-en.svg)

## Half the step

The cure is plain. One looks more often. With steps of one hour the doorstep is under water at 8:37, with half an hour at 8:26, with a quarter of an hour at 8:21. That made 34 rows, and the pencil could be held only between two fingernails. How long does this go on?

Later the professor let a machine do it with steps of a few seconds, and so we know what the lake does. At eight o'clock it stands at 1.423 metres, and it reaches the doorstep at a quarter past eight. In the table we compare the heights at eight o'clock.

| Step | Rows until eight | Height at eight (m) | Too low by |
|---:|---:|---:|---:|
| 2 hours | 4 | 1.160 | 26.3 cm |
| 1 hour | 8 | 1.305 | 11.9 cm |
| 30 minutes | 16 | 1.367 | 5.6 cm |
| 15 minutes | 32 | 1.396 | 2.7 cm |

![Figure 2. Steps of 2 hours, 1 hour and half an hour, all begun at midnight and shown from four o'clock on. Each halving brings the line about halfway to the lake.](figs/02-en.svg)

The table seems to say: half the step, half the error. The reason can be seen at midnight. The slope is 0 there, but it grows by 0.05 in each hour, and this is $y''$. By the formula of Chapter 9 the curve leaves a straight piece of the length $h$ by about $\frac{h^2}2y''$. For two hours this is $\frac{2^2}2\cdot0.05=0.1$ metres, which is just what the first row had missed. For one hour it is $\frac{1^2}2\cdot0.05=0.025$, only a quarter. So half the step costs a quarter in each step. But there are twice as many steps, and twice a quarter is a half. One says that Euler's method has the **order** 1, because the whole error goes with the first power of $h$.

The later steps carry an old error along and can make it larger. How much larger, the rope of 17.6 tells. For the lake until eight o'clock it is at most 3.3 times.

The table has one more use. From the third row to the last the height moved by 2.9 centimetres, and 2.7 were still missing. So the last halving shows roughly how much is missing. One can see this without knowing the lake. It is a rule of thumb and no proof, but it works for the clock too. From 8:26 to 8:21 the last halving gained five minutes, so Alice knew in the night that 8:21 was still about five minutes late.

::: {.verse}
**The Messenger**

| I walk one half, and then one half
|     Of what is still ahead.
| The villagers would have to laugh,
|     But they are all in bed.
|
| I never reach the village gate,
|     However far I go.
| But near enough is not too late:
|     I lift the horn and blow.
:::

## Look at both ends

Five more halvings, and the pencil would be gone. Then Oliver had an idea, because he was still angry about the first row. At midnight the slope is 0, and at two o'clock it is 0.1. Neither is right for the whole step. So why not take the mean?

There is one difficulty. For the slope at the end one needs the height at the end, and this is just what one is looking for. So one first takes an Euler step as a trial, reads the slope there, comes back, and makes the real step with the mean of the two. For the first two hours this gives $2\cdot0.05=0.1$ metres. The lake has risen by 0.1 metres too.

![Figure 3. One step with two looks. The trial step gives the slope at the far end, and the real step takes the mean.](figs/03-en.svg)

This is **Heun's method**. It is the trapezoid rule of Chapter 13, width times the mean of the two ends, used on a curve that one does not know yet. With only four steps of two hours it gives 1.424 metres at eight, and that is wrong by one millimetre. With the fifth step the line passes the doorstep at 8:15. The two ways agreed, about 8:16 and 8:15, and Alice wrote "a quarter past eight" on a slip of paper.

One millimetre is partly luck, for in the lake the last step undoes a part of the error of the earlier ones. To see how the errors shrink, we take a rule whose solution we know, $y'=y$ with the start 1, and look at the time 1.

| Steps | Error of Euler | Error of Heun |
|---:|---:|---:|
| 10 | 0.1245 | 0.0042 |
| 20 | 0.0650 | 0.00109 |
| 40 | 0.0332 | 0.00028 |

For Euler half the step gives half the error, for Heun about a quarter, so Heun has the order 2. For this we have only the table here, and it proves nothing for other rules. That it holds in general, if the rule is smooth enough, we take on trust.

![Figure 4. Euler's method for y' = y with the start 1, here up to the time 2. Steps of 0.5, 0.25 and 0.1 come to 5.06, 5.96 and 6.73. The solution reaches 7.39.](figs/04-en.svg)

## When the step is too long

A step that is too long can do worse than come too late. A drop of tea had fallen on the paper, 10 degrees warmer than the room, and such a drop cools fast. Let its rule be $y'=-20y$ with the time in hours. Oliver took steps of an eighth of an hour, and seven and a half minutes did not seem long to him. Each step multiplies by $1-20\cdot\frac18=-1.5$. So by his numbers the drop was first 10 degrees warmer than the room, then 15 colder, then 22.5 warmer, 33.8 colder and 50.6 warmer, and at the end of the hour it was 256 degrees hotter than the room. In truth it was as cool as the paper by then.

![Figure 5. The drop of tea. With steps that are too long the numbers jump from one side to the other and grow. The true curve goes to 0.](figs/05-en.svg)

The pull to 0 is strong, and the long step shoots past it farther each time. The factor $1-20h$ must lie between −1 and 1, so the step $h$ must be shorter than a tenth of an hour, or six minutes. Rules that force such short steps are called stiff, and there are other methods for them.

Weather for tomorrow is computed in this way as well: a rule, a start, one step, and look again. The methods are finer and there are millions of numbers, but nobody has a formula for it there either.

## The road so far

![Figure 6. From one step two ways lead on: shorter steps, or a better slope. The warning at the bottom holds for both.](figs/06-en.svg)

At eleven Lummane set out with the slip of paper. It was 12.8 kilometres to the village, and they went half of the rest each hour. At five in the morning 200 metres were still missing, and they would always be missing. So Lummane took a horn out of the grey coat. Up in the wash house nobody could hear it, but one saw the lamps go on at the gate, one after the other. At a quarter past eight the lake came over the doorstep, quite slowly, and it found the basin with the corks still full. That now had to be emptied. Where does one pull the plug?

## The mathematical secret

> **Euler's method.** For $y'=f(x,y)$, $y(x_0)=y_0$ and a step $h>0$ let $x_k=x_0+kh$ and
> $$y_{k+1}=y_k+h\,f(x_k,y_k).$$
>
> **Theorem.** Let $y$ be a solution on $[x_0,x_0+T]$ with $|y''|\le K$. Let $f$ satisfy a Lipschitz condition in $y$ with the constant $L>0$. Then for all $k$ with $kh\le T$
> $$|y(x_k)-y_k|\le\frac{Kh}{2L}\left(e^{L(x_k-x_0)}-1\right).$$
>
> **Heun's method.** With $s_1=f(x_k,y_k)$ and $s_2=f(x_k+h,\,y_k+hs_1)$ let $y_{k+1}=y_k+\frac h2(s_1+s_2)$.

How to read the signs: $y(x_k)$ is the true value at the place $x_k$, and $y_k$ is the computed one. $K$ says how strongly the solution bends, and $L$ is the number of the rope. The bound has the factor $h$: half the step, half the bound. The Lipschitz condition must hold for all heights that occur, the true ones and the computed ones.

*Proof.* Let $e_k=|y(x_k)-y_k|$. By Taylor's formula (Chapter 9), $y(x_{k+1})=y(x_k)+h\,f(x_k,y(x_k))+r_k$ with $|r_k|\le\frac12Kh^2$. We subtract the line of Euler's method. By the Lipschitz condition

$$e_{k+1}\le(1+hL)\,e_k+\tfrac12Kh^2.$$

With $q=1+hL$ and $e_0=0$ this gives $e_k\le\frac12Kh^2(1+q+\dots+q^{k-1})$. The sum in brackets is $\frac{q^k-1}{hL}$, and $q^k\le e^{hLk}=e^{L(x_k-x_0)}$.

For the lake until eight o'clock one may take $K=0.05$ and $L=0.15$. With $h=\frac14$ the bound is about 10 centimetres, and the error was 2.7. A bound is a promise, and here it is a cautious one. For the drop of tea $L=20$, and the factor $e^{20}$ makes the promise worthless.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Euler's method | Straight on, stop, look again | Numbers from a rule without a formula |
| Order 1 | A quarter of the error in each step, but twice as many steps | Know what half the step is worth |
| The last halving | 2.9 centimetres moved, 2.7 still missing | Guess the error without the solution |
| Heun's method | A trial step, and then the mean | Better slopes in place of shorter steps |
| A stiff rule | Tea that gets hotter and colder by turns | Check the step before trusting the numbers |

## Think about it

1. Take $y'=x+y$ with $y(0)=1$ and make two Euler steps with $h=\frac12$. The solution is $2e^x-x-1$. How large is the error at $x=1$?
2. Do one Heun step for $y'=y$ from the value 1. Compare it with the series of $e^h$.
3. The error is to become ten times smaller. How many times shorter must the step be with Euler, and how many times with Heun?

::: {.answers}
**Answers.** 1. After the first step $y=1+\frac12\cdot1=1.5$, after the second $1.5+\frac12(0.5+1.5)=2.5$. The solution has $2e-2\approx3.44$, so about 0.94 is missing. 2. $s_1=1$ and $s_2=1+h$, so the step gives $1+h+\frac{h^2}2$. These are the first three terms of the series, and the error of one step begins with $\frac{h^3}6$. 3. About ten times with Euler. With Heun about $\sqrt{10}\approx3.2$ times, since there the error goes with $h^2$.
:::

## History notes

**60,000 people for the weather of tomorrow.** Lewis Fry Richardson published the book *Weather Prediction by Numerical Process* in 1922. In it he took the equations of the air and solved them step by step with numbers. All of this had to be done by hand. He worked out that 60,000 people would be needed in order to have the weather of tomorrow before it arrived.

*Source: J. J. O'Connor and E. F. Robertson, "Lewis Fry Richardson", MacTutor History of Mathematics, University of St Andrews.*

**The check by hand.** In 1962 John Glenn was to fly round the Earth. The path of his capsule had been computed by electronic machines. He asked the engineers to have Katherine Johnson run the same numbers through the same equations by hand. That meant key by key, on a mechanical calculating machine on her desk. "If she says they're good," she remembered him saying, "then I'm ready to go." He flew, and the flight was a success.

*Source: NASA, "Katherine Johnson Biography", nasa.gov.*
