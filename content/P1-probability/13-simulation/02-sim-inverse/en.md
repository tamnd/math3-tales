---
title: Read the Curve Backwards
form: 2
quote: "Tea is served when it comes. Guests who want it at five are asked to want it later."
by: "Notice in the hotel of Bodmur"
---

For the second evening Bodmur had invited one hundred guests who did not exist. They were easy to look after. They asked for no towels, and nobody had to find a bed for them. He only wanted to know how long each of them would wait for the tea.

For real guests he knew it well, because he had kept the times for years. The tea in his house forgets how long somebody has waited already: whoever still sits without a cup will wait just as long, on the average, as a guest who has just come in. In Chapter 6 this was the mark of the exponential law. With a mean wait of $10$ minutes, the part of the guests who still wait after $t$ minutes is $e^{-t/10}$. The rest has been served.

| Minutes since they came in | Still waiting, of 100 | Served, of 100 |
|---:|---:|---:|
| 5 | 61 | 39 |
| 10 | 37 | 63 |
| 20 | 14 | 86 |
| 30 | 5 | 95 |

Beside this table lay the row of fair numbers from the machine: $0.0164$, $0.2294$, $0.7712$, and so on. Each of them should become one guest with one waiting time.

## Oliver stretches the numbers

Oliver had finished before the ink was dry. The fair numbers go from $0$ to $1$, so he multiplied them by $20$ and had times from $0$ to $20$ minutes. The mean came out right too, since the middle of $0$ and $20$ is $10$. He poured himself a cup.

![Figure 1. How many of 100 guests are served after each number of minutes. In orange the guests of Oliver, in blue the guests of the house.](figs/01-en.svg)

Alice laid his times beside the table. Among Oliver's guests nobody waits longer than $20$ minutes. In the real house $14$ out of $100$ do, and those are the ones who write letters to the management. A right mean does not make a right law. Oliver had given each minute the same share of the guests, and the kettle does not do that.

## The queue on the stairs

Alice tried it the other way round. She thought of the hundred guests on the stairs, one on each step, in the order in which they had got their tea. At the bottom stands the one who was served first, at the top the one who was served last. Now one need not invent a time. One only chooses a guest, and here everybody has the same chance. That is just what a fair number can do.

![Figure 2. Ten of the hundred guests on the stairs, each with the minutes that he waited. Further up the times grow faster.](figs/02-en.svg)

The number $0.2294$ says: go up until $22.94$ out of $100$ guests are below you. How long did the guest wait who stands there? The curve of the served guests knows it. It is the same staircase, drawn for so many guests that one no longer sees the single steps. It shows for each time how many have been served, and we only have to read it the other way. We go to the height $0.2294$, walk across until we meet the curve, and look down.

![Figure 3. From the height 0.2294 across to the curve and down to 2.6 minutes. The number 0.7712 leads to 14.7 minutes.](figs/03-en.svg)

There lie $2.6$ minutes. Here one can also calculate. The curve has the height $1-e^{-t/10}$, and this should be $0.2294$. So we look for the time $t$ with

$$ e^{-t/10}=1-0.2294=0.7706. $$

The logarithm answers the question which exponent of $e$ gives a number. For $0.7706$ the answer is $-0.2606$. So

$$ -\frac{t}{10}=\ln 0.7706=-0.2606,\qquad t=2.606. $$

With any other fair number $u$ the same two lines give $t=-10\ln(1-u)$.

| Fair number | 0.0164 | 0.2294 | 0.7712 | 0.1653 |
|---|---:|---:|---:|---:|
| Minutes until the tea | 0.2 | 2.6 | 14.7 | 1.8 |

## Why it is right

A new way to make numbers is worth nothing before one knows that the numbers have the right law. So we ask about a border, for example $10$ minutes. When does our guest get his tea within $10$ minutes? The curve rises, so a lower height leads to an earlier time. At $10$ minutes the curve has the height $0.632$. All heights up to $0.632$ lead to $10$ minutes or less, and all heights above it lead to more.

![Figure 4. The heights up to 0.632 are the guests with at most 10 minutes. This piece of the height is as long as the curve is high.](figs/04-en.svg)

A fair number falls below $0.632$ with the chance $0.632$. So our guest is served within $10$ minutes with the chance $0.632$, just as in the house. The same can be said for each other border, and a law is known when one knows the chance for each border. We have used nothing about tea. Every curve that says for each border how much lies up to it can be read backwards in this way.

::: {.verse}
**The Guest on the Stairs**

| Don't ask a number for a time,
|     It has no time to say.
| Just ask how many stairs to climb,
|     And climb them all the way.
|
| Then cross until you meet the curve,
|     And from the curve look down.
| You find how long they took to serve
|     A guest in a dressing gown.
:::

## Where the guests crowd

Now they let the machine work. After $1000$ turns there were $1000$ guests, and Alice drew a bar for each two minutes. The bars are high on the left and low on the right, although the fair numbers themselves prefer no part.

![Figure 5. The waiting times of 1000 paper guests from the start 2100, in pieces of two minutes. The line shows how many the law expects. The axis ends at 40 minutes, and 13 guests who waited longer are not in the picture.](figs/05-en.svg)

The curve arranges this. Where it is steep, many heights lead to nearly the same time. Where it is flat, few heights are spread over many minutes.

| Heights | Times to which they lead | Minutes they are spread over |
|---|---|---:|
| 0 to 0.1 | 0 to 1.05 | 1.05 |
| 0.4 to 0.5 | 5.11 to 6.93 | 1.82 |
| 0.8 to 0.9 | 16.09 to 23.03 | 6.93 |

Each line of this table holds one tenth of the guests. In the first they squeeze into about one minute, in the last they have nearly seven.

Of the $1000$ guests, $665$ had their tea within $10$ minutes. The law expects $632$, and Chapter 5 gives the standard deviation of such a count: $\sqrt{1000\cdot0.632\cdot0.368}$, about $15$. So they were $33$ guests off, a good two standard deviations, and Oliver at once wanted another start. Alice pointed at the wall. A gap of $33$ or more, up or down, happens on about one evening in thirty. Whoever throws such evenings away no longer sees what chance does. The first evening counts, with its gap.

## The pot that is ready

On Sundays there is one more thing to know. With the chance $\frac14$ a pot stands ready, and the guest waits for $0$ minutes. Otherwise it goes as before. The curve of the served guests then does not begin at the bottom. At the time $0$ it jumps at once to $\frac14$.

![Figure 6. The curve for Sundays. All heights up to 0.25 lead to 0 minutes, and the number 0.7712 leads to 11.9.](figs/06-en.svg)

What should one do with $0.2294$, whose line meets no curve and only the jump? Think of the stairs: the lowest $25$ out of $100$ guests all waited for $0$ minutes, and this guest is one of them. In general the rule is: take the smallest time at which the curve has reached at least the height $u$. With this rule each jump becomes a single value, and its chance is as large as the jump is high. A die is six jumps of $\frac16$ and nothing between them, and the chairs of yesterday were eight jumps.

On the last evening we shall need the way back, from the time to the height. For the weekday tea it works: each time belongs to one height, and out of the waiting times come fair numbers again. For Sundays it does not, because $0$ minutes could have been any height up to $\frac14$. The curve must have no jump.

## The road so far

![Figure 7. From a fair number to a waiting time.](figs/07-en.svg)

The reading backwards has a price, for somebody must know the curve and be able to read it. For tea a logarithm does it. For the hill of Chapter 6, the normal curve, there is no such formula, and we shall go round it on another evening.

Bodmur in the meantime had found scissors and a sheet of wrapping paper. He had cut out a small tiger, and it stood on a tray with the five places of the town. It needs its next place, again and again, and each time from one fair number. Its curve has five jumps. Must one climb the stairs from the bottom at each step, or is there a shorter way?

## The mathematical secret

Let $F(x)$ be the chance that a random value is at most $x$. For $0<u<1$ let $F^{-1}(u)$ be the smallest $x$ with $F(x)\ge u$. This is the quantile of Chapter 3.

> **From a fair number to every law:** if $U$ is uniform on the interval from $0$ to $1$, then $X=F^{-1}(U)$ has the distribution function $F$.
>
> **The reason:** $F^{-1}(u)\le x$ holds exactly when $u\le F(x)$, and so
>
> $$P(X\le x)=P(U\le F(x))=F(x).$$
>
> **Waiting times with the mean $m$:** $F(t)=1-e^{-t/m}$ and $F^{-1}(u)=-m\ln(1-u)$.
>
> **The way back:** if $F$ has no jump, then $F(X)$ is uniform on the interval from $0$ to $1$.

Read $F^{-1}(u)$ as "go to the height $u$ and look down from the curve". It is not one divided by $F$. That the smallest $x$ exists follows from the fact that $F$ is continuous from the right. Above we have seen the reason for a curve that rises everywhere. Tale 3.7 proves it also for jumps and flat pieces, and it proves the way back as well. If a generator gives $u=0$, one takes the next number, because $0$ has no quantile here.

A machine with finitely many states has no guests at the very top. The largest number of the professor's machine is $1-\frac1{2147483647}$, and it gives $215$ minutes. A paper guest never waits longer than that, and a real one could.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Quantile | The guest on the stairs at height $u$ | To make each law out of a fair number |
| Two questions that agree | Heights below the curve, times before the border | To see why the law is right |
| Steep and flat | Many heights in one minute | To see where the values crowd |
| Jump | The pot that is ready | A value that has a chance of its own |
| Way back | From the time up to the height | To turn a test of any law without jumps into a test of fair numbers |

## Think about it

1. Bodmur closes the terrace at some moment of the next hour. The chance that it is closed within $x$ hours is $x^2$, for $x$ from $0$ to $1$. Which time belongs to $u=0.49$?
2. What does the way of Alice give for the median, $u=0.5$, of the weekday tea? Why is it less than the mean of $10$ minutes?
3. Oliver uses $t=-10\ln u$ instead of $-10\ln(1-u)$. Are his times wrong?

::: {.answers}
**Answers.** 1. We look for $x^2=0.49$, so $x=0.7$ hours, or $42$ minutes. 2. It gives $-10\ln 0.5$, about $6.9$ minutes. Half of the guests have been served by then. The few who wait very long pull the mean up, but they do not move the middle of the queue. 3. No. If $u$ is a fair number, then $1-u$ is fair too. Each single guest gets another time, but the law is the same.
:::

## History notes

**An idea of Stan.** In 1947 John von Neumann wrote to Stanislaw Ulam, whose friends called him Stan. He described two ways to make other laws out of uniform random numbers. The first one, which Ulam had already proposed, uses the inverse function. For the exponential law this means to take $-\ln x$ of a uniform number $x$. They needed such numbers for the paths of neutrons: the length that a neutron flies before it hits something has just this law. Our guests with their tea are the more peaceful case of the same formula.

*Source: Roger Eckhardt, Stan Ulam, John von Neumann, and the Monte Carlo Method, Los Alamos Science, Special Issue 1987, pages 131 to 137, mcnp.lanl.gov.*
