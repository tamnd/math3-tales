---
title: The Cork and the Stopwatch
form: 2
quote: "The cork was seen at every place on the channel. It denies having stayed at any of them."
by: "The stopwatch, as a witness"
---

The letter had two pages. On the first, the wheelwright asked after the miller, after her mule, and after a cake that he had been given last winter. On the second he asked one question. The old mill wheel had gone to pieces, he was making a new one, and a wheel is made for one speed. *How fast is the water at the instant when it reaches the wheel? Not on average, please. I have begun to saw.*

The miller, a broad woman with flour in her eyebrows, read this aloud to her three guests, Alice, Oliver and Professor Abel. Then she gave Alice the pen. Alice wrote "Dear Sir, the speed is", and there she stopped, and the ink dried. In one instant a drop of water is in one place. It does not go anywhere. How can it be fast there?

## Ten metres, one metre, a hand's breadth

One can measure, at least. The water comes down a straight channel of planks, ten metres long from the gate to the place of the wheel. The wheel is gone now, so nothing is in the way, and after its place the channel goes on. The miller pulled up the gate, a cork rode on the first water, and Oliver ran beside it with a piece of chalk. Alice held a stopwatch and called out each full second, and at each call he marked the place of the cork. Here are some of the marks.

| Seconds | 0 | 1 | 2 | 3 | 5 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Metres | 0 | 0.1 | 0.4 | 0.9 | 2.5 | 8.1 | 10 | 12.1 | 14.4 |

![Figure 1. The channel and the marks of the first ten seconds. The cork needs exactly ten seconds to the place of the wheel. The marks of the seconds 1 and 2 have no names, because they are so close together.](figs/01-en.svg)

All the marks obey one rule: after $t$ seconds the cork is $\frac{t^2}{10}$ metres from the gate. We take it that the rule also holds between the marks. Call the distance $f(t)$, so $f(t)=\frac{t^2}{10}$, and $f(10)=10$ is the place of the wheel.

An **average speed** is a distance divided by the time for it. For the whole channel it is ten metres in ten seconds, $1$ metre a second. But in the first seconds the cork had crept, and at the end Oliver had to run. So this number is too small for the end, and the wheel stands at the end. It is better to take only the last second, or the last tenth of a second, or a hundredth. No thumb is that quick, but the rule $f(t)=\frac{t^2}{10}$ gives us the numbers.

| Time for it | Distance before the wheel | Average | Distance after the wheel | Average |
|---|---:|---:|---:|---:|
| 1 second | 1.9 m | 1.9 | 2.1 m | 2.1 |
| 1 tenth | 0.199 m | 1.99 | 0.201 m | 2.01 |
| 1 hundredth | 0.01999 m | 1.999 | 0.02001 m | 2.001 |

![Figure 2. The level line stands for 2 metres a second. The averages before the wheel come up to it, and the averages after the wheel come down to it. The heights are not to scale.](figs/02-en.svg)

Now one can see it coming. From both sides the averages close in on one number, and that number is $2$. We call it the speed of the cork *at the instant* $10$.

## The shortest time of all

Oliver had an idea that would save the rest of the table. If a short time is good and a shorter time is better, then the best time is none at all. He pressed the two buttons of the watch together. Distance: nothing. Time: nothing. He divided the one by the other, and then he reported that the cork had stood still.

::: {.verse}
**The Quickest Thumb**

| He pressed for start, he pressed for stop
| As fast as thumbs can go.
| The cork had passed one water drop.
| "That's still too long! Too slow!"
|
| He pressed them both in one great press,
| And nothing lay between.
| No road, no time. And who can guess
| What speed the watch has seen?
:::

But $\frac00$ is not $0$. A fraction $\frac wz$ asks for the number that gives $w$ when we multiply it by $z$. For $\frac00$ this can be $0$, or $2$, or seventeen, because each of them times $0$ is $0$. At the instant itself the division gives no answer.

So we must stay away from the instant, but we may come as near as we like. Let $h$ be a time that is not $0$. If $h$ is positive we look at the time after the instant $10$, and if it is negative, at the time before. The average from $10$ to $10+h$ is

$$\frac{f(10+h)-f(10)}h=\frac{\frac{(10+h)^2}{10}-10}h=\frac{2h+\frac{h^2}{10}}h=2+\frac h{10}.$$

In the last step we divided by $h$, and for that $h$ must not be $0$. Now the whole table is in one short term. No $h$ gives exactly $2$, for the piece $\frac h{10}$ is always there. But it can be made as small as anybody likes. The miller tries it out. "Within one thousandth of two!" she says. Alice answers: take less than one hundredth of a second, before or after, and $\frac h{10}$ is less than one thousandth. "Within one millionth!" Then take less than a hundred thousandth of a second. Whatever nearness the miller names, Alice has a time for it. In Chapter 5 that was the meaning of a **limit**, and here the limit is $2$.

Such an average, the change of the distance divided by the change of the time, is called a **difference quotient**. We write $h\to0$ when $h$ comes as near to $0$ as we like without being $0$. The limit of the difference quotients for $h\to0$ is the **derivative** of $f$ at $10$. We write $f'(10)=2$ and say "f prime of ten".

Before the instant and after it, both sides must agree on the same number. Suppose somebody holds a board into the channel just after the place of the wheel, and at the instant $10$ the cork hits it and stays there. Then the averages before are still $1.9$, $1.99$ and $1.999$, but after it they are all $0$. There is no number for both sides, and so the derivative at $10$ does not exist. If it exists, $f$ is called **differentiable** at this place.

## A slope and a second curve

Draw the distance of the cork upwards and the time to the right. A difference quotient is then the slope of the straight line through two points of the curve: so much up, divided by so much to the right. When the second point slides towards the first, the line turns, and its slope comes as near as we like to $f'(10)$. The line through the point with exactly the slope $f'(10)$ is the **tangent line**.

![Figure 3. Lines through the point of the instant 10 and a second point. The nearer the second point, the nearer the line comes to the tangent, which has the slope 2.](figs/03-en.svg)

At $10$ the tangent is $y=10+2\,(t-10)$. This is how the cork would go on if from now on it kept its speed: after $12$ seconds it would be at $14$ metres. In truth it is at $14.4$, because it goes on getting faster.

Nothing in the calculation was special about the ten. At any instant $a$ the quotient is $\frac a5+\frac h{10}$, so

$$f'(a)=\frac a5.$$

At $5$ seconds the cork has the speed $1$ metre a second, and at $12$ seconds $2.4$. So each instant now has its own number, and the derivative is a function itself. We can draw it below the first curve. Where the upper curve is steep, the lower one is high.

![Figure 4. Above, the distance of the cork. Below, its derivative. The slope of the upper curve at a time is the height of the lower one at the same time.](figs/04-en.svg)

The cork is not the only thing that changes. For other quantities one likes to write $x$ instead of $t$. Take $x^2$ at a place $a$. The change is $(a+h)^2-a^2=2ah+h^2$, divided by $h$ it is $2a+h$, and for $h\to0$ only $2a$ is left. Here is the same for five more functions.

| Function | Difference quotient at $a$ | Derivative at $a$ |
|---|---|---|
| a number $c$ | $0$ | $0$ |
| $mx$ | $m$ | $m$ |
| $x^2$ | $2a+h$ | $2a$ |
| $x^3$ | $3a^2+3ah+h^2$ | $3a^2$ |
| $\frac1x$, with $a\ne0$ | $-\frac1{a(a+h)}$ | $-\frac1{a^2}$ |
| $\sqrt x$, with $a>0$ | $\frac1{\sqrt{a+h}+\sqrt a}$ | $\frac1{2\sqrt a}$ |

For $\frac1x$ the minus sign says that the value gets smaller. In the last row there was a trick: one multiplies the top and the bottom of the quotient by the sum of the two roots, and then the top is just $h$.

## Once is not a rule

At school one draws a tangent to a circle, and it touches the circle once. Oliver concluded that this is what a tangent is. The third power does not play along. At $1$ its derivative is $3$, so the tangent is $y=3x-2$. It touches the curve at $1$, runs on, and at $-2$ it goes straight through the same curve again. And at $0$ the tangent is the level line, for $3\cdot0^2=0$, and there the curve does not even stay on one side. It crosses its own tangent at the very point where they touch.

![Figure 5. The third power. On the left its tangent at 1 meets the curve again. On the right its tangent at 0 crosses the curve.](figs/05-en.svg)

So a tangent is known only by its point and its slope there. Farther away it may meet the curve as often as it likes.

The number on a bicycle computer has the same story. The computer measures how long the wheel takes for one turn, and divides. That is an average over about two metres. The shorter the piece, the better the number on the little screen agrees with the speed at the instant.

## The road so far

![Figure 6. From the marks of chalk to the answer.](figs/06-en.svg)

::: {.verse}
**What the Wheelwright Asked**

| An instant holds no inch of ground
| And not one bit of time.
| So ask the instants just around.
| Before it, numbers climb,
|
| And after it the numbers fall.
| Come closer yet! They do
| Leave room between them, after all,
| For just one number: two.
:::

Alice finished the sentence: "Dear Sir, the speed is $2$ metres a second." The miller counted the words and sent the mule to the post.

Two days later the wheelwright's answer was there. It was friendly, but he had thought about the matter. "At the instant ten it is two, and just before and just after it is something else," he wrote. "So your number is right for no time at all. My wheel has to turn for longer than that. How long may I trust it?"

## The mathematical secret

> **Difference quotient.** For a function $f$ on an open interval that contains $a$, and for $h\ne0$ so small that $a+h$ lies in it too, this is $\frac{f(a+h)-f(a)}h$, the slope of the line through two points of the graph.
>
> **Derivative.** If the limit
> $$f'(a)=\lim_{h\to0}\frac{f(a+h)-f(a)}h=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}$$
> exists and is a number, then $f$ is differentiable at $a$, and $f'(a)$ is the derivative of $f$ at $a$.
>
> **Tangent.** It is the line $y=f(a)+f'(a)\,(x-a)$.
>
> **On an interval.** If $f$ has a derivative at each point, then $f'$ is a function too. At an end point of a closed interval one uses the limit from one side.

The limit asks about all small $h$, positive and negative, but never about $h=0$. In the second form $x$ takes the place of $a+h$. One also writes $\frac{dy}{dx}$ for $f'(x)$ if $y=f(x)$. This is one sign, not a fraction, but it reminds us of the quotients from which it came.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Difference quotient | The cork between two calls | The average speed, the slope between two points |
| $\frac00$ | Both buttons in one press | A warning: the instant alone gives no answer |
| Derivative | Two rows of numbers that close in on 2 | The speed at one instant |
| Tangent | The path in the drawing if the cork kept its speed | A straight line for a crooked one |
| $f'$ as a function | The second curve below the first | All the speeds at once |

## Think about it

1. A stone falls $5t^2$ metres in $t$ seconds. How fast is it after $2$ seconds? How do you check your answer without the table of the six functions?
2. The miller says: "In the hundredth of a second before the wheel, the average was $1.999$. So the true speed is $1.999$, and you are rounding." What do you answer?
3. At which places has the third power the slope $3$? What do the tangents at these places have in common?

::: {.answers}
**Answers.** 1. The difference quotient at $2$ is $\frac{5(2+h)^2-20}h=20+5h$, so the speed is $20$ metres a second. A check, for example, is $h=0.1$ with $20.5$ and $h=-0.1$ with $19.5$. 2. In the hundredth after the wheel the average was $2.001$, and with the same right that would be the true speed. Shorter times give still other averages, all different. The number $2$ is not one of them. It is the only number to which all of them come as near as we like, from both sides. 3. From $3a^2=3$ it follows that $a=1$ or $a=-1$. The two tangents have the same slope, so they are parallel.
:::

## History notes

**Quantities that flow.** Isaac Newton wrote a tract on this subject in October 1666. He thought of a point that draws a curve while two moving lines give its coordinates. The two coordinates were flowing quantities, and he called them *fluents*. Their speeds were the *fluxions*. The slope of the tangent was then one fluxion divided by the other. The tract was not printed at the time, but many mathematicians saw it. A larger work on fluxions from 1671 also stayed unprinted until John Colson published it in English in 1736. In its title, as in the wheelwright's letter, there is something that flows.

*Source: J. J. O'Connor and E. F. Robertson, "The rise of calculus" and "Isaac Newton", MacTutor.*

**Ghosts.** What is an increase that is already gone but still has a speed? The philosopher George Berkeley asked this about the fluxions. He quoted the answer that they are the velocities of vanishing increments, and went on: these are neither finite quantities, nor infinitely small ones, nor yet nothing. "May we not call them ghosts of departed quantities?" MacTutor says that his criticism was well founded and important, because it made mathematicians look for a clear foundation. In the definition of today no increment vanishes: $h$ is never $0$.

*Source: J. J. O'Connor and E. F. Robertson, "George Berkeley", MacTutor.*
