---
title: Tea from Three to Four
form: 2
quote: "We have told the river that an hour has sixty minutes. It did not stop to listen."
by: "The lock, in its answer to a petition"
---

The tea was over, and nobody had drunk a drop. The clerk entered it in the minutes: from three to four, refreshments, one hour. Professor Abel laid his pocket watch on the table. By this watch the whole hour had lasted sixteen minutes. "My clock has never been wound," said the clerk with pride. "The river does that." Under the floor a wheel hangs in the water, and the wheel turns the hands. If the river hurries, the clock hurries too. Oliver looked from one clock to the other.

How much water went by this afternoon, if not even the hours are equal?

## Hands in a hurry

That morning the large river had pushed the water back again, as on the ninth day of March. At noon the water stood still, and then it ran downstream, faster and faster. At noon both clocks showed twelve. An hour later by the watch, both showed one. But when the watch showed two, the clock on the wall showed four.

Alice wrote down both times, all afternoon. When the watch is $t$ hours past noon, the wall clock shows $u=t^2$. So a time $u$ on the wall belongs to the time $\sqrt u$ on the watch.

![Figure 1. The watch and the wall clock at five moments of the afternoon.](figs/01-en.svg)

| Hour of the wall clock | Begins, by the watch | Ends, by the watch | Lasts |
|---|---:|---:|---:|
| 12 to 1 | 0 | 1 | 60 minutes |
| 1 to 2 | 1 | 1.414 | 25 minutes |
| 2 to 3 | 1.414 | 1.732 | 19 minutes |
| 3 to 4 | 1.732 | 2 | 16 minutes |

So much for the tea. But the clerk had also written this afternoon into How Fast, and he had only his own clock for it. The page says: at the time $u$ the flow is $1+u$, in units of ten thousand cubic metres, *for each hour of this clock*. (At noon this gives 1, although the water stands still. But then the clock stands still too, and a whole hour of it would never end. By the watch the flow at noon is 0, as we shall see.) From tale 11.3 we know what to do. We need the page of How Much for this flow, that is, an antiderivative of it. It is $u+\frac{u^2}2$, and

$$\int_0^4(1+u)\,du=4+\frac{16}2=12$$

That makes 120,000 cubic metres between twelve and four. The lock, however, has an ordinary clock, and it wanted the sum in ordinary hours.

To change the clock in an integral is called **substitution**. Oliver found it easy. "Where the page says $u$, I write $t^2$. And the afternoon went from 0 to 2." He got $\int_0^2(1+t^2)\,dt=2+\frac83$, and that is about 4.67.

Only the clock is another one, and more than half of the water is gone? "Whose hours are these?" asked Professor Abel, and he pointed at the flow.

## How far the hand moves

The flow $1+t^2$ is still counted for each hour of the wall clock. But Oliver had multiplied it by hours of the watch. So for each half hour of the watch we have to look how far the hand on the wall has moved in that time.

| By the watch | The wall clock goes from, to | It moves by | Flow in the middle | Water |
|---|---|---:|---:|---:|
| 0 to 0.5 | 0 to 0.25 | 0.25 | 1.125 | 0.281 |
| 0.5 to 1 | 0.25 to 1 | 0.75 | 1.625 | 1.219 |
| 1 to 1.5 | 1 to 2.25 | 1.25 | 2.625 | 3.281 |
| 1.5 to 2 | 2.25 to 4 | 1.75 | 4.125 | 7.219 |

The last column has the sum 12, as before. (The flow $1+u$ grows evenly, so its value in the middle of a piece is exactly its mean. That is why nothing is lost by rounding here.)

![Figure 2. The time on the wall clock over the time on the watch. Four equal steps below become four unequal steps at the left.](figs/02-en.svg)

How far does the hand move in a short time $h$? From $t$ to $t+h$ it moves by $(t+h)^2-t^2=(2t+h)\cdot h$. At half past one, with $h=0.1$, this is $3.1\cdot0.1$. The shorter the time, the closer the factor comes to $2t$, and $2t$ is the slope of $t^2$. It is the speed of the wall clock: that many of its hours pass in one hour of the watch. So for each hour of the watch the flow is $(1+t^2)\cdot2t$. At noon, for $t=0$, this is 0, as it must be for still water. And

$$\int_0^2(1+t^2)\cdot2t\,dt=\int_0^4(1+u)\,du=12$$

![Figure 3. The same afternoon by the watch and by the wall clock. The strips are cut at the same moments, and one unit of area has the same size in both pictures. So strips of the same number are equally large.](figs/03-en.svg)

::: {.verse}
**The Clock at the River**

| The wheel goes round, the hands go too,
|     The river is in haste.
| It's four o'clock, it's only two,
|     And no one's had a taste.
|
| If you would count by other hours
|     The water at your door,
| Then multiply by how they run,
|     And find the twelve once more.
:::

## One page, read with two clocks

Strips give only a rough sum, and this was only one afternoon. The reason for every clock is short. Let $f$ be the flow by the wall clock, let $F$ be its page in How Much, and let $g(t)$ be what the wall clock shows. Then $F(g(t))$ is the same page, read with the watch. The chain rule of Chapter 7 says: the slope of the outer function, taken at the inner one, times the slope of the inner one. This is $f(g(t))\cdot g'(t)$. So by tale 11.3 the integral of this is the last page minus the first page, and these two pages are $F(g(b))$ and $F(g(a))$:

$$\int_a^bf(g(t))\,g'(t)\,dt=\int_{g(a)}^{g(b)}f(u)\,du$$

For this, $f$ and $g'$ must be continuous. Then everything here has an integral, and $f$ has a page.

Three things change together: the letter, the width of the strips, and the ends. The ends are read from the new clock, and schoolbooks call this changing the limits. If one of the three is forgotten, the result is in general wrong.

| What was changed | Integral | Result |
|---|---|---:|
| The letter only | $\int_0^2(1+t^2)\,dt$ | 4.67 |
| The letter and the speed | $\int_0^4(1+t^2)\cdot2t\,dt$ | 144 |
| The letter, the speed and the ends | $\int_0^2(1+t^2)\cdot2t\,dt$ | 12 |

The 144 is not nonsense. It would be the water of an afternoon that lasts four hours of the watch.

## Look for the clock

The rule is most useful where no clock hangs on a wall. Take $\int_0^2t\sqrt{1+t^2}\,dt$. Alice looked at what stands under the root and called it a clock: $u=1+t^2$. Its speed is $2t$. In front of the root stands $t$, and this is $\frac12\cdot2t$, one half of the speed. At $t=0$ this clock shows 1, and at $t=2$ it shows 5. So

$$\int_0^2t\sqrt{1+t^2}\,dt=\frac12\int_1^5\sqrt u\,du=\frac{5\sqrt5-1}3\approx3.393$$

The page for $\sqrt u$ is $\frac23u\sqrt u$. The clerk had it at once. He keeps the pages of the powers in a cabinet, with a drawer for each power. Oliver no longer trusted hurried hours, so he added four strips of the first integral by hand, each with its height in the middle. He got 3.36.

If the $t$ in front were missing, this clock would be of no use. We would have to multiply by its speed, and it is not there. So the first question is always: does the speed of my clock stand somewhere in the formula?

![Figure 4. At the left the land under the root with the factor in front, from 0 to 2. At the right half of the root alone, from 1 to 5. Both have the area 3.393.](figs/04-en.svg)

## When the clock runs back

In the last hour before noon the water had flowed upstream. The wheel turned the wrong way, and the clock ran back from one to twelve. (The clerk had eaten his lunch at one, and at twelve he was hungry again.) Does the rule still hold if we begin at eleven, at $t=-1$?

By the wall clock we go from 1 back to 0 and then up to 4. On the way back the water that goes upstream counts with a minus, $-1.5$. Then the hand crosses the same hour forward, and we get $+1.5$. This hour is there twice, and it cancels. From 1 to 4 there remain $12-1.5=10.5$, and this is $\int_1^4(1+u)\,du$. The rule looks only at the first and the last time on the clock. So the clock may run back.

But a clock must show a time at every moment between the two ends. Take the land under $\frac1{1+x^2}$ from $-1$ to 1. On this whole stretch the height is at least $\frac12$, so the area is at least 1. Now choose the clock $x=\frac1t$. It shows $-1$ at $t=-1$ and 1 at $t=1$, so the ends fit. Its speed is $-\frac1{t^2}$. So we multiply $\frac1{1+x^2}$, with $x=\frac1t$, by this speed. In the denominator we get $\bigl(1+\frac1{t^2}\bigr)\cdot t^2=t^2+1$, and the product is $-\frac1{1+t^2}$. That is the old height with a minus, only the letter has changed, and the ends are $-1$ and 1 as before. So the area would be equal to its own negative. Only 0 can do that, and the area is at least 1.

Where is the mistake? At $t=0.1$ this clock shows 10, at $t=0.01$ it shows 100, and at $t=0$ it shows nothing at all. It never gets from $-1$ to 1. A clock that breaks between the two ends must not be used.

![Figure 5. The clock one over t. Before 0 it runs down without end, after 0 it comes from far above. At 0 it has no time.](figs/05-en.svg)

## The road so far

![Figure 6. A change of the clock asks for three changes at once. They meet in one page, and from there one road leads to the clock inside a formula, the other to clocks that run back or break.](figs/06-en.svg)

Professor Abel lent the clerk his watch for the next tea. It lasted an hour, and it was hot. After that a second clock hung in the west room, one with a spring. Under the new clock the clerk put the label "People", and under the old one the label "Water". He also wrote a petition to the lock: the river should please flow more evenly, at least from three to four.

In the evening he put the page of $\sqrt u$ back into the cabinet. The drawers go by the power: drawer 2 has $\frac{u^3}3$, drawer 1 has $\frac{u^2}2$, drawer 0 has $u$. For the next one down he had no key. It was the drawer of $\frac1u$.

## The mathematical secret

> **Substitution.** Let $g$ be differentiable on $[a,b]$ with a continuous derivative. Let $f$ be continuous on an interval that contains all values $g(t)$. Then $\displaystyle\int_a^bf(g(t))\,g'(t)\,dt=\int_{g(a)}^{g(b)}f(u)\,du$.

How to read the signs: $g(t)$ is the time that the other clock shows, and $g'(t)$ is its speed. If $g(b)$ is smaller than $g(a)$, the integral at the right goes backward, and then it is minus the integral from $g(b)$ to $g(a)$. Instead of $g'(t)\,dt$ people write $du$ for short.

Why this is true: $f$ is continuous, so by the first part of the fundamental theorem it has an antiderivative $F$. By the chain rule, $F(g(t))$ has the derivative $f(g(t))\,g'(t)$. This derivative is continuous, so it is integrable, a fact that we take from Chapter 10. By the second part its integral is $F(g(b))-F(g(a))$, and this is also the integral of $f$ from $g(a)$ to $g(b)$.

The clock $g$ need not grow. It need not even show each time only once.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Another clock changes the widths | Tea for sixteen minutes | Do not lose half a river |
| The factor is the speed of the clock | The hand on the wall in a short time | Find what the strip must be multiplied by |
| The ends are read from the new clock | Four on the wall, two on the watch | Take the right piece |
| Look for a clock with its speed | $1+t^2$, and a $t$ in front | Make a root easy |
| The clock may run back, but not break | Lunch at one, and hungry at twelve | Know when the rule holds |

## Think about it

1. Find $\int_0^1x^2(1+x^3)^4\,dx$. Which clock stands in the formula, and what is its speed?
2. Find $\int_0^1(2x+1)^5\,dx$. This clock has the same speed all the time.
3. Without any long sum: what is $\int_{-2}^2x^3(4+x^2)^7\,dx$? Look at what the clock $4+x^2$ shows at the two ends.

::: {.answers}
**Answers.** 1. The clock is $u=1+x^3$ with the speed $3x^2$. It goes from 1 to 2, so we get $\frac13\int_1^2u^4\,du=\frac13\cdot\frac{32-1}5=\frac{31}{15}$. 2. The clock $u=2x+1$ has the speed 2 and goes from 1 to 3. This gives $\frac12\cdot\frac{3^6-1}6=\frac{728}{12}=\frac{182}3$. 3. The speed is $2x$, and $x^3=x\cdot(u-4)$, so the rule fits with $\frac12(u-4)u^7$. The clock shows 8 at both ends. An integral from 8 to 8 is 0.
:::

## History notes

**Clocks that ran with water.** In Egypt water clocks were in use by 1500 BC. The water ran out through a hole in the bottom of a vessel, and lines on the inside showed the time that had passed. When the vessel gets empty, the pressure drops and the water runs more slowly. The early clocks did not allow for this.

*Source: J. J. O'Connor and E. F. Robertson, "A history of time: Classical time", MacTutor History of Mathematics, University of St Andrews.*

**The letters behind the integral.** On 29 October 1675 Gottfried Wilhelm Leibniz wrote the sign $\int$ for the first time. Two weeks later, on 11 November, he put $dx$ behind it. This small piece says by which clock the strips are cut. In a substitution one replaces it by a letter and a speed, $du=g'(x)\,dx$, and the notation nearly does this work alone.

*Source: J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics, University of St Andrews.*
