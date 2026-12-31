---
title: The Corner on the Wheel
form: 2
quote: "Nobody pushed us. We were standing still, and then we were in a hurry."
by: "Eleven plates, one statement"
---

At the count of ten, eleven plates fell off the kitchen shelf. The twelfth stayed where it was, and it had a crack from one side to the other. Until then it had been a solemn hour. The new wheel hung in its place, the channel was dry, and half the village stood on the bank and held its hats. The miller pulled up the gate, Alice counted the seconds, and the water came down the ten metres. At ten it reached the wheel, and then came the plates.

The miller swept them up. The wheel had not touched them, it hung on the other side of the wall. But the shelf is fixed to that wall, and the wall had felt something. Up to the count of ten the speed of the wheel was $0$. After it the speed was $2$ metres a second. *And at ten?*

## A wheel with two answers

Alice had made a red mark on the rim. How far had it gone after $t$ seconds? Up to ten: nowhere. From then on $2$ metres in each second, so after $t$ seconds $2\,(t-10)$ metres. In truth the start takes a few hundredths of a second, but we leave them out. Then we do what we did with the cork in Chapter 7.1: we divide the distance by the time, for shorter and shorter times on both sides of the instant.

| Time $h$ | Average from $10-h$ to $10$ | Average from $10$ to $10+h$ |
|---|---:|---:|
| 1 second | 0 | 2 |
| 1 tenth | 0 | 2 |
| 1 hundredth | 0 | 2 |
| 1 thousandth | 0 | 2 |

![Figure 1. The distance of the red mark. Up to ten the line is level, after ten it has the slope 2. In between there is a corner.](figs/01-en.svg)

Neither column changes at all, but the two columns do not agree. A derivative needs one number for both sides. Here we can only give two: the **left-hand derivative** is $0$ and the **right-hand derivative** is $2$. The wheel has no speed at the instant ten, and its graph has a **corner** there.

Oliver was for peace. If one side says $0$ and the other side says $2$, then one takes the middle, and that is $1$. But in Chapter 7.2 the error of the line, divided by $h$, had to go to $0$. The line with the slope $1$ is wrong by $h$ metres $h$ seconds after ten, and by just as much $h$ seconds before ten. Divided by $h$ this is a whole $1$, on both sides, however near we look. Our simplified wheel has the speed $0$ before ten and $2$ after ten, and never $1$.

::: {.verse}
**The Twelfth Plate**

| Twelve plates stood quiet in a row
| And heard the counting start.
| At ten the wheel began to go.
| Eleven chose to part.
|
| The twelfth one stayed, and cracked, and said:
| "Before, the speed was nought.
| Right after, it was two instead.
| At ten? I've thought and thought."
:::

## The cat that was elsewhere

There had been a cat in the kitchen too. At the count of ten Euclid, the black one, lay on the bench, half a metre above the floor. Then he was on top of the cupboard, at two and a half metres. The miller swears that there was nothing in between. Let us believe her and calculate.

| Time $h$ after ten | Height gained | Average |
|---|---:|---:|
| 1 second | 2 m | 2 |
| 1 tenth | 2 m | 20 |
| 1 hundredth | 2 m | 200 |
| 1 thousandth | 2 m | 2000 |

![Figure 2. The height of the cat, as the miller tells it. The two lines belong to one second and to one tenth. The nearer the second point, the steeper the line through both.](figs/02-en.svg)

These averages go to no number. The height stays two metres, the time gets shorter, and so the quotient is soon greater than any number you name. In Chapter 5 we called a function **continuous** at a place $a$ if the value $f(a+h)$ goes to $f(a)$ for $h\to0$. A jump breaks this rule. There are wilder ways to break it, but the cat is enough for us.

Can it be that somewhere there is a function that breaks the rule and has a derivative after all? No. Take any $h$ that is not $0$. The change is the quotient times the step:

$$f(a+h)-f(a)=\frac{f(a+h)-f(a)}h\cdot h.$$

Look at it first with the cork. For steps of up to one second its averages at ten lie between $1.9$ and $2.1$. So in a hundredth of a second it can't get further than $2.1\cdot\frac1{100}$ metres, about two centimetres, and in a thousandth not further than about two millimetres. The shorter the time, the nearer the cork stays to its place.

It is the same for each function with a derivative at $a$. The first factor goes to the number $f'(a)$, the second goes to $0$, and so the product goes to $f'(a)\cdot0=0$. The change disappears, and this says that $f$ is continuous at $a$. **Where there is a derivative, the function is continuous.** In short: a speed, so no jump.

This saves work. The postage for a letter to the wheelwright was raised on the first of January, from one day to the next. How fast did it rise at midnight? One need not divide at all. It jumped, so there is no answer.

## The sentence does not turn round

Oliver learned the sentence by heart, and because it was short he learned it in both directions. No jump, he said, then there is a speed. But the red mark did not jump. At ten it was at $0$ metres, and shortly after ten it was still close to $0$. The line of the wheel is continuous, and at the corner it has no derivative. So the second direction is false.

The corner is not the only way to break it. The twelfth plate has a crack that shows another. With the middle of the plate as $0$ it runs like the graph of the cube root $\sqrt[3]x$, the number whose third power is $x$. This line has no jump. But near $0$ it goes up more and more steeply. The quotient at $0$ is $\frac{\sqrt[3]h}h$:

| $h$ | $1$ | $\frac18$ | $\frac1{1000}$ | $\frac1{1000000}$ |
|---|---:|---:|---:|---:|
| $\sqrt[3]h$ | $1$ | $\frac12$ | $\frac1{10}$ | $\frac1{100}$ |
| Quotient | 1 | 4 | 100 | 10 000 |

![Figure 3. The crack in the twelfth plate. The lines from the middle get steeper and steeper, and they come as near as we like to the upright line.](figs/03-en.svg)

The lines through $0$ do come near to one fixed line here, but it is upright, a **vertical tangent**. But an upright line has no slope. A slope is "so much up for so much to the right", and here nothing goes to the right. A derivative must be a number, and this one would be greater than all numbers.

## The weevil between two laths

The third way was found by the weevil of Chapter 7.2. On the table lay two laths, nailed together in the middle like an open pair of scissors, and between them there was flour. The weevil came from the right and left a line of footprints. But since the wheel was running the table trembled, and he staggered from one lath to the other. We count the places from the nail. At $1$ he touched the upper lath, at $\frac12$ the lower one, at $\frac14$ the upper one again, and so on, each time half as far from the nail. A real weevil would soon be too large for this, but let us think of a line that never stops. On the left of the nail it does the same, turned upside down.

The laths have the slopes $1$ and $-1$, so at the place $x$ the line is at most $|x|$ away from the level. At the nail no room is left, and there is no jump. But which slope does it have there? Draw a line from the nail to the weevil. At $1$ it has the slope $1$, at $\frac12$ the slope $-1$, at $\frac14$ again $1$. This never comes near to one number, not even on one side alone.

![Figure 4. On the left the line goes from lath to lath, and its quotients stay 1 and −1. On the right it goes between two curves that touch at the nail, and the quotients go to 0.](figs/04-en.svg)

Must a trembling line be without a slope? Bend the laths so that they have the heights $x^2$ and $-x^2$ and touch each other at the nail. The line still goes up and down without end.

| Place $h$ of the weevil | $1$ | $\frac12$ | $\frac14$ | $\frac18$ |
|---|---:|---:|---:|---:|
| Quotient between the laths | $1$ | $-1$ | $1$ | $-1$ |
| Quotient between the curves | $1$ | $-\frac12$ | $\frac14$ | $-\frac18$ |

Now the line is at most $h^2$ away from the level, so the size of the quotient is at most $\frac{h^2}{|h|}=|h|$, on both sides of the nail, and this goes to $0$. The derivative at the nail exists and is $0$. The trembling does no harm if it dies away fast enough, faster than $h$. This is called **damping**.

Are such faults always rare? One would like to believe so. But there are lines without a single jump that have no derivative at *any* place. Under each glass such a line is as jagged as before. We take this on trust here and build one in Chapter 14.

## Look at the place itself

One trap is left, and it is a formula. Let $f(x)=x^2$ for all $x$ except $0$, and $f(0)=1$, because somebody moved this one point up. Beside the $0$ the derivative is $2x$, and this goes to $0$. Is then $f'(0)=0$? No, for at $0$ there is a jump from $1$ down to nearly $0$. The formula $2x$ holds only beside the $0$. At a place where something special happens one goes back to the quotient.

Now the plates can be explained too. The start of the wheel was not a true corner, it took a few hundredths of a second. But to give a heavy wheel its full speed in so short a time one needs a mighty push, and the wall has to bear it. A lift that starts gently rounds off this corner.

## The road so far

![Figure 5. Who lives in which room. All with a derivative are without a jump, but not all without a jump have a derivative.](figs/05-en.svg)

![Figure 6. From the plates to the trap with the formula.](figs/06-en.svg)

::: {.verse}
**Where There Is No Speed**

| A cat that leaps has got no slope.
| A wheel that starts has two.
| A crack goes steep beyond all hope,
| And trembling will not do.
|
| "A speed? Then there's no leap," we say.
| But do not turn it round:
| The wheel made no leap on that day,
| And still no speed was found.
:::

From then on the miller opened the gate a finger's breadth at a time, and the plates she bought next stayed on the shelf. The wheel turned, and with it, through two smaller wheels, the millstone. The whole mill was now made of things that change because something else changes. For each part Alice could work out a speed. How does one get the speed of the whole from them, without starting again with shorter and shorter times?

## The mathematical secret

> **Theorem.** If $f$ is differentiable at $a$, then $f$ is continuous at $a$.
>
> **The converse is false.** At $0$ the following functions are continuous and have no derivative:
> $|x|$ (a corner), $\sqrt[3]x$ (a vertical tangent), $x\sin\frac1x$ with the value $0$ at $0$ (a trembling line).
>
> **One-sided derivatives.** $f'_+(a)=\lim\limits_{h\to0^+}\frac{f(a+h)-f(a)}h$, and $f'_-(a)$ is the same with $h\to0^-$. At an inner point $f$ is differentiable if and only if both exist and are equal.
>
> **Damping.** If $|f(a+h)-f(a)|\le c\,h^2$ for all small $h$, with a constant $c$, then $f'(a)=0$.

The sign $h\to0^+$ means that $h$ is positive and goes to $0$, so one looks only to the right. The sine of a growing number goes up and down between $-1$ and $1$ like a wave, again and again. When $x$ comes near to $0$, the number $\frac1x$ grows without end, so $\sin\frac1x$ goes up and down without end. Times $x$ it stays between $x$ and $-x$, like our line between the laths. With $x^2\sin\frac1x$ the laths are bent, and the derivative at $0$ is $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Derivative means no jump | In a short time the cork stays near its place | A quick test: it jumps, so there is no derivative |
| Corner | The wheel at the count of ten | Two slopes, one from each side |
| Vertical tangent | The crack in the twelfth plate | Steeper than each number |
| Trembling | The weevil between two laths | No limit, not even from one side |
| Damping | The weevil between two curves | A trembling that dies away fast enough |

## Think about it

1. Let $f(x)=|x^2-4|$. What are the two one-sided derivatives at $2$? Is there a derivative?
2. Somebody glues $x^2$ for $x\le1$ to $2x-1$ for $x>1$. Does the line jump at $1$? Does it have a derivative there?
3. The miller says: "At noon my scale jumped from three kilograms to five, and at that moment the flour rose by exactly seven kilograms a second." What is wrong?

::: {.answers}
**Answers.** 1. Right of $2$ we have $f(2+h)=4h+h^2$, and the quotient $4+h$ goes to $4$. Left of $2$, with $h<0$, we have $f(2+h)=-(4h+h^2)$, and the quotient goes to $-4$. So there is a corner and no derivative. 2. Both formulas give $1$ at $1$, so there is no jump. From the left the quotient is $2+h$ and goes to $2$, from the right it is always $2$. So the derivative exists and is $2$: the straight piece is the tangent. 3. Where there is a jump there is no derivative. The averages of the scale after noon grow beyond every number, and the seven can't be their limit.
:::

## History notes

**A line that is nowhere straight.** In 1872 Karl Weierstrass found a function that is continuous and yet has no derivative at any point. Some who worked in analysis were dismayed by it. Riemann had already suggested in 1861 that such a function could be found, but his example does have a derivative at some points. MacTutor writes that it was his emphasis on rigour that led Weierstrass to this function, and that those who had relied on their intuition were the ones it troubled. A drawing does not help the intuition here: a pencil line looks smooth between two of its peaks, and the graph of this function has further peaks there.

*Source: J. J. O'Connor and E. F. Robertson, "Karl Weierstrass", MacTutor.*

**The paper that lay in Prague.** Bernard Bolzano in Prague also had a function that is continuous everywhere and differentiable nowhere. But most of his works remained in manuscript, and many of them were not published until 1862 or later. He had died in 1848. MacTutor says that for this reason they did not influence the development of the subject. Two works that did appear, in 1816 and 1817, had another aim: Bolzano tried to free the calculus from infinitely small numbers. The theorem of this tale does without them too. It speaks only of a quotient, a product and a limit.

*Source: J. J. O'Connor and E. F. Robertson, "Bernard Bolzano", MacTutor.*
