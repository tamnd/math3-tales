---
title: Under the Strong Glass
form: 2
quote: "I have walked on it all my life, and I have never met a bend."
by: "A weevil, on the shape of the world"
---

In the miller's flour lived a weevil who was sure that the world is straight. He was three millimetres long, and on this day he was walking along a line of ink. The line was the graph of the cork. Alice had drawn it on a sheet as large as the kitchen door: the time to the right, the distance of the cork upwards, $\frac{t^2}{10}$ metres after $t$ seconds. Everybody in the kitchen could see that it was bent. Only the one who was walking on it saw nothing of the kind.

Beside the sheet hung the letter from the wheelwright. The cork passes the place of the new wheel after ten seconds, and at that instant its speed is $2$ metres a second. That is the derivative of Chapter 7.1, the number on which the average speeds close in. But a moment later the speed is different. *How long may I trust your number?*

## A line for a curve

To trust the number $2$ means to pretend that from now on the cork keeps this speed. Then after $h$ more seconds it is at $10+2h$ metres. On the sheet this is a straight line, the tangent. The true place is

$$\frac{(10+h)^2}{10}=10+2h+\frac{h^2}{10}.$$

So the tangent forgets exactly one piece, $\frac{h^2}{10}$. How bad is that?

| $h$ in seconds | Cork | Tangent | Error | Error divided by $h$ |
|---:|---:|---:|---:|---:|
| 1 | 12.1 | 12 | 0.1 | 0.1 |
| 0.5 | 11.025 | 11 | 0.025 | 0.05 |
| 0.1 | 10.201 | 10.2 | 0.001 | 0.01 |
| 0.01 | 10.02001 | 10.02 | 0.00001 | 0.001 |

![Figure 1. The line of the cork, the tangent at 10 and the weevil. The glass will be held over the dot.](figs/01-en.svg)

The miller has a glass with which she looks for visitors in the flour. She held it over the point of the ten seconds. Through the glass one sees only a short piece of the line, but that piece is as wide as the whole view. Then she took a stronger one, and then the strongest in the house.

![Figure 2. The same place under three glasses. The view goes 5 seconds to each side, then 1 second, then a tenth of a second. The dashed line is the tangent.](figs/02-en.svg)

Under the second glass one has to look hard to find a gap, and under the last one nobody could tell the curve from the tangent. The weevil's opinion was found to be a good one, for a weevil. The last column of the table shows why. Take the step of a tenth of a second. For it to look as long as a whole second, the glass must enlarge ten times. It enlarges the error ten times too, so $0.001$ looks like $0.01$. For a hundredth of a second it enlarges a hundred times, and $0.00001$ looks like $0.001$. In each case what one sees is the error divided by $h$, and this gets smaller too.

A function has a **straight-line approximation** at a place, in short, it is *straight in the small*, if there is a line whose error, divided by $h$, goes to $0$ with $h$. We shall see that this is the same thing as having a derivative.

::: {.verse}
**The Weevil Remembers**

| My grandfather went out this way,
| And straight ahead he walked all day.
| My father took the selfsame track,
| And straight ahead he wandered back.
| They tell me that it climbs and bends.
| It may do that for bigger friends.
:::

## The ruler that is right twice

Oliver had a better line. He laid a ruler through two marks, the one of ten seconds and the one of eleven. This line has the slope $2.1$. It is right at both ends, and the tangent is right at one only.

After one second his ruler wins, in fact: its error there is $0$. After a tenth of a second it says $10.21$, the cork is at $10.201$, and the tangent is nine times nearer. Both errors go to $0$ when $h$ does. But that is true of every line through the point, even of a bad one. What counts is the error in comparison with $h$.

| $h$ in seconds | Tangent: error divided by $h$ | Oliver's ruler: error divided by $h$ |
|---:|---:|---:|
| 1 | 0.1 | 0 |
| 0.5 | 0.05 | 0.05 |
| 0.1 | 0.01 | 0.09 |
| 0.01 | 0.001 | 0.099 |

![Figure 3. The error in comparison with the step. The steps get shorter from right to left. For the tangent the number shrinks to 0, for Oliver's ruler it grows towards a tenth.](figs/03-en.svg)

The error of his ruler comes nearer and nearer to a tenth of the step, and no glass removes a tenth. This is so for each other slope too. Take a line with the slope $2$ and one with the slope $M$, both through the same point. After the step $h$ they are $(M-2)\,h$ apart, and divided by $h$ this is $M-2$, for all $h$, under all glasses. If the one gap shrinks to $0$, the other cannot. So at each place there is at most one such line.

It is time for the general sentence. We write the letter $L$ for the slope and $r(h)$ for the error, the rest that the line forgets:

$$f(a+h)=f(a)+L\,h+r(h),\qquad\frac{r(h)}h\to0\quad\text{for }h\to0.$$

When is there such a slope $L$? Take $f(a)$ to the other side and divide by $h$, which is not $0$:

$$\frac{f(a+h)-f(a)}h=L+\frac{r(h)}h.$$

On the left stands the average speed, the difference quotient. If the last piece goes to $0$, the left side goes to $L$, so the derivative exists and is $L$. And if the derivative exists, take it for $L$. Then the last piece is the difference between the quotient and its limit, and so it goes to $0$. The one is there exactly when the other is there.

## The side of a sieve

The miller wants a square sieve with an area of $4.1$ square decimetres. How long must its side be? For $4$ square decimetres it is $2$, that is all she knows by heart. We need the root near $4$, and there the derivative of $\sqrt x$ is $\frac1{2\sqrt4}=\frac14$. So for each bit of area more, the side grows by a quarter of it:

$$\sqrt{4.1}\approx2+\frac14\cdot0.1=2.025.$$

The true side is about $2.02485$. The difference is about fifteen thousandths of a millimetre, and no saw knows of such a thing. Oliver was delighted, and from now on he found all roots in this way.

| Area | Tangent at 4 | True side | Error |
|---:|---:|---:|---:|
| 4.1 | 2.025 | 2.0248 | 0.0002 |
| 4.4 | 2.1 | 2.0976 | 0.0024 |
| 5 | 2.25 | 2.2361 | 0.0139 |
| 9 | 3.25 | 3 | 0.25 |

![Figure 4. The root and its tangent at 4. Near the 4 they can hardly be told apart, at 9 the tangent is a quarter too high.](figs/04-en.svg)

The last row is a sieve with a side of $3.25$ for a hole of $3$. The tangent is good for small steps only. How small a step must be depends on the curve, and to know it one needs to look at the error, not at the line. In Chapter 9 we shall learn how large it can be at most.

Now Alice could answer the wheelwright. A paddle of his wheel is in the water for about a third of a second. In this time, the tangent says, the cork goes two thirds of a metre, and the error is $\frac1{10}\cdot\frac19$ metres, a little more than one centimetre. "One drop of water keeps the speed $2$ only for a moment," she wrote. "But for as long as it pushes one paddle, you may trust the number. Then the next paddle comes down, and it meets new water, which has run the same ten metres and has the speed $2$ as well."

## Where no glass helps

Is everything straight if we look closely enough? Fold a sheet of paper, stand it up like a roof, turn it over, and look at its edge. That is the graph of $|x|$, the distance of $x$ from $0$: on the right it goes up with the slope $1$, and on the left it comes down with the slope $-1$. The weevil was put on the point at $0$. Under the first glass there was a corner. Under the strongest one there was the same corner.

![Figure 5. The graph of the distance from 0. Under each glass the corner at 0 looks the same. Beside the 0 the weevil is right again.](figs/05-en.svg)

If $h$ is made ten times smaller, then $|h|$ is ten times smaller too, and the glass makes both large again. Whatever slope $L$ we try at $0$, the error divided by $h$ is $1-L$ on the right and $-1-L$ on the left, and these two are never both $0$. So at $0$ there is no derivative. At each other place there is one, for beside the corner the line is as straight as it can be.

## A slope without a division

In Chapter 7.4 we shall meet a change that may be $0$ now and then, so that we cannot divide by it. For such cases there is a way without a division. Put a pin into the point $a$ of the curve, tie a thread to it, and pull the thread to any other point $x$. Call the slope of the thread $q(x)$. Then

$$f(x)-f(a)=q(x)\,(x-a).$$

For the cork and $a=10$ the slope is $q(t)=1+\frac t{10}$, because $\frac{t^2}{10}-10=\bigl(1+\frac t{10}\bigr)(t-10)$. At $t=10$ itself there is no thread, but the formula has a value there, and it is $2$. With this value the equation is true at $t=10$ too, for it says $0=2\cdot0$.

![Figure 6. On the left the threads from the pin at 10. On the right their slopes. The dot at 10 closes the line, and its height is the derivative.](figs/06-en.svg)

For $x\ne a$ the slope of the thread is the difference quotient again. If $f$ has a derivative at $a$, these slopes go to $f'(a)$. So we set $q(a)=f'(a)$, and then $q$ is continuous at $a$: near $a$ its values are near $q(a)$. It works in the other direction too. If some value at $a$ makes $q$ continuous there, the slopes go to this value, and it is the derivative. This is the third way to say the same thing.

## The road so far

![Figure 7. The steps of the tale, from the tangent to the thread.](figs/07-en.svg)

::: {.verse}
**Two Rulers**

| Two rulers lay across one dot,
| And both were nearly true.
| The glass was held upon the spot
| And asked them, "Which of you?"
|
| "I miss," said one, "one tenth, no more,
| Of any step you take."
| "My share is smaller than before
| For each short step you make."
|
| The glass grew strong. The first still lay
| A finger's breadth aside.
| The other, as they had to say,
| Showed no gap on its side.
:::

The wheelwright was content. Three weeks later he wrote that the wheel was ready and was coming by cart. It would do its $2$ metres a second, he had tried it by hand. At the bottom of the page there was one more line: "Before you let the water in, take the plates off the shelf." The miller read it twice and left the plates where they were. What has a plate to do with a slope?

## The mathematical secret

> **Linear approximation.** Let $f$ be defined on an open interval that contains $a$. Then $f$ is differentiable at $a$ with $f'(a)=L$ if and only if
> $$f(a+h)=f(a)+L\,h+r(h)\qquad\text{with}\qquad\lim_{h\to0}\frac{r(h)}h=0.$$
> For each $f$ and $a$ there is at most one such number $L$.
>
> **Estimate.** For small $h$ we have $f(a+h)\approx f(a)+f'(a)\,h$. How good this is depends on $r(h)$.
>
> **Product form.** $f$ is differentiable at $a$ if and only if there is a function $q$ that is continuous at $a$, with $f(x)=f(a)+q(x)\,(x-a)$ for all $x$ of the interval. Then $q(a)=f'(a)$.

The $r$ is the rest. It must go to $0$ faster than $h$ itself. So $r(h)=h^2$ will do, but $r(h)=\frac h{10}$ will not. In the first form $L\,h$ is a rule that turns a small step into a small change. Later, when a function depends on many numbers, one can no longer divide by the step, but such a rule still exists.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Straight in the small | The weevil under the strongest glass | To calculate with a line in place of a curve |
| Error divided by $h$ | What one sees of the error in the glass | To tell the tangent from its rivals |
| Only one line | Oliver's ruler that is right twice | "The" derivative, not "a" derivative |
| Estimate | The sieve of $4.1$ | Quick numbers near a known one |
| Corner | The folded paper under each glass | A place without a derivative |
| $q(x)$ | A thread from a pin | Slopes without dividing by zero |

## Think about it

1. Estimate $1.001^{10}$ and $\frac1{1.02}$ in your head. Which tangent do you use in each case?
2. Expand $(2+h)^3$. Which piece is the line, which piece is the rest, and what is the derivative of $x^3$ at $2$?
3. Oliver finds a line with the error $r(h)=\sqrt{|h|}$. "It goes to $0$," he says, "so I have the derivative." What does the glass show?

::: {.answers}
**Answers.** 1. The tangent of $x^{10}$ at $1$ has the slope $10$ (we shall prove this in 7.4), so $1.001^{10}\approx1.01$. The true value is $1.0100451$. The tangent of $\frac1x$ at $1$ has the slope $-1$, so $\frac1{1.02}\approx0.98$. The true value is $0.98039$. 2. $(2+h)^3=8+12h+6h^2+h^3$. The line is $8+12h$, the rest is $6h^2+h^3$, and divided by $h$ the rest is $6h+h^2$, which goes to $0$. So the derivative is $12$. 3. $\frac{\sqrt{|h|}}{|h|}=\frac1{\sqrt{|h|}}$ grows without limit when $h$ gets small. Under a stronger glass the gap gets larger, not smaller. The line is not the tangent.
:::

## History notes

**A quarrel about tangents.** Pierre de Fermat had a method for tangents, and René Descartes had one too. Descartes thought that Fermat's work made his own look less important, so he attacked it. Other mathematicians were drawn into the argument, and Desargues had to be the referee. Fermat proved to be right. Then Descartes wrote that Fermat's last method was very good, and that he would not have contradicted it at all if it had been explained like that from the beginning. Even so he told Mersenne that a tangent of Fermat's was wrong, although it was right. The curve in question, the cycloid, has just one tangent at that point, and Fermat had found it.

*Source: J. J. O'Connor and E. F. Robertson, "Pierre de Fermat", MacTutor.*

**The triangle of Barrow.** Isaac Barrow taught at Cambridge when Newton was young. In his geometrical lectures he wanted to find tangents "without the trouble or wearisomeness of calculation". His tangent is the limit of a chord whose two ends come near to each other, and the small triangle under this chord is now called the differential triangle. According to MacTutor, this work was the starting point of Newton's work on the calculus. The small triangle has a side for the step and a side for the change, and its slope is their quotient.

*Source: J. J. O'Connor and E. F. Robertson, "Isaac Barrow" and "The rise of calculus", MacTutor.*
