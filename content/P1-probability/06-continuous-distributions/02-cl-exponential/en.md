---
title: The Lamp That Does Not Get Old
form: 2
quote: "They tell me that I am due. I have asked what for, and nobody could say."
by: "The lamp over the door, on its first birthday"
---

On the day when the lamp over the door of the tea house was one year old, Oliver brought it a cake and its successor. The successor was a new lamp in a box. He had read that lamps of this kind burn for ten months on average, and here was one that had burned for twelve. It was two months late, he said, and it would be wise to change it before it went out and left the guests in the fog.

The tea mistress cut the cake and left the box shut. This lamp could not wear out, she said. She filled it each evening and gave it a new wick whenever it needed one. Only an accident could put an end to it: a gust of wind, a moth in a hurry, a guest with an umbrella. Then the glass broke, and that was that. The maker had sold thousands of such lamps, and ten months was the average of all of them.

Is a lamp that has burned for a year nearer to its end than the new one in the box?

![Figure 1. The lamp over the door with its cake, and the new lamp in its box. Which one will burn longer?](figs/01-en.svg)

## A thousand lamps

First one must say what an accident is like. The wind does not ask how old a lamp is. So let us assume that at each age the danger is the same. In a month one loses about a tenth of the lamps that still burn.

Take 1000 lamps and look at them once a month. Each lamp that still burns goes out with the chance $\frac1{10}$, whatever happened before. This is the waiting of Chapter 5, where one waits for a crown and draws once a day. About 900 lamps are left after one month, 810 after two, 729 after three.

But the wind does not wait for the end of the month. So one looks twice a month, each time with the chance $\frac1{20}$. Or each day, 30 times a month, with the chance $\frac1{300}$.

| How often one looks | Chance each time | Left after 12 months, of 1000 |
|---|---:|---:|
| once a month | 1/10 | $1000\cdot0.9^{12}\approx282$ |
| twice a month | 1/20 | $1000\cdot0.95^{24}\approx292$ |
| each day | 1/300 | $1000\cdot(\tfrac{299}{300})^{360}\approx301$ |

If one looks more and more often, the number comes nearer and nearer to one value. That is the limit which makes the number $e\approx2.718$: when $n$ grows, $\bigl(1-\frac xn\bigr)^n$ comes near to $e^{-x}$. Here $x$ is $12\cdot\frac1{10}=1.2$, and a calculator gives $e^{-1.2}\approx0.301$. That is 301 lamps of 1000. In the same way, the chance that a lamp still burns after $t$ months is

$$\mathbb P(T>t)=e^{-t/10}.$$

A waiting time $T$ with this rule has the **exponential distribution**. One writes $T\sim\mathrm{Exp}(\lambda)$. The number $\lambda$, read "lambda", is the **rate**, the number of accidents per month on average. To count them, imagine a hook on which each broken lamp is replaced at once. Here there is one accident in ten months, so $\lambda=\frac1{10}$. In general the chance to wait longer than $t$ is $e^{-\lambda t}$.

![Figure 2. A thousand lamps. They go out at the rate of a tenth per month of those that still burn. The fewer burn, the fewer go out, and the curve falls more and more slowly.](figs/02-en.svg)

How thick is the chance around the time $t$? At each moment the lamps go out at the rate of a tenth per month of those that still burn. So the density is $\lambda e^{-\lambda t}$, the rate times the share that is left. It is highest at the start, and not because new lamps are weak. At the start there are most lamps.

The rate is not the chance for a whole month. In the first month 95 lamps of 1000 go out and not 100, because a lamp that is out cannot go out a second time.

## Ten months on average

Why does the rate $\frac1{10}$ give the average 10? Let all 1000 lamps burn to their end, and add up all the months in which one of them was burning. For each such month there is $\frac1{10}$ of an accident, and at the end there have been 1000 accidents, one for each lamp. So there were 10 000 months of light, 10 for each lamp. In general the mean is $\frac1\lambda$. The standard deviation is also $\frac1\lambda$, which one gets from an integral that we leave out here.

| Months | 0 | 3 | 10 | 12 | 20 | 30 |
|---|---:|---:|---:|---:|---:|---:|
| Lamps that still burn | 1000 | 741 | 368 | 301 | 135 | 50 |

Look at the column of 10 months. When the average is reached, only 368 lamps still burn. Half of them were gone already after 6.9 months, which is about $0.69$ of the mean, because $e^{-0.69}\approx\frac12$. This time is the median, or half-life. A few lamps that burn for three years pull the average up.

::: {.verse}
**The Birthday of the Lamp**

| They brought the lamp a cake with cream,
|     For it was one year old.
| It gave the same small steady gleam
|     As when it first was sold.
|
| "The gust that blows does not ask when
|     My maker made my glass.
| It may blow now, it may blow then,
|     Or let the evening pass.
|
| "Ten months is what I have ahead
|     On average, tonight.
| Ten months is what the maker said
|     The day I first gave light."
:::

## What the past is worth

Now to the birthday. Of the 1000 lamps, 301 burn for a year or more. How many of these burn for another six months? After 18 months there are $1000\,e^{-1.8}\approx165$, and 165 of 301 is about $0.55$. And how many of 1000 *new* lamps burn for six months? It is $1000\,e^{-0.6}\approx549$, which is $0.55$ again.

The two numbers agree for every age and every wait. If a lamp has burned for $s$ months, the chance that it burns for $t$ more is

$$\frac{\mathbb P(T>s+t)}{\mathbb P(T>s)}=\frac{e^{-\lambda(s+t)}}{e^{-\lambda s}}=e^{-\lambda t}=\mathbb P(T>t).$$

The age $s$ has cancelled. One says that the exponential distribution is **memoryless**. In the picture one cuts off the first year and stretches the rest until it starts at 1000 again, and it is the same curve.

![Figure 3. The first year is cut off. What is left of the curve, made taller, is the whole curve again.](figs/03-en.svg)

So the lamp over the door has the same future as the lamp in the box, and on average it will burn for ten months more. Whoever changes it early pays for a lamp and gains nothing.

Oliver asked where the two months had gone. If the average is ten, how can a lamp that has had twelve expect ten more? The ten is the average of all 1000 lamps, and 699 of them did not reach this birthday. The 301 that did reach it live 22 months on average, the twelve that are past and ten more.

The kettle of the last tale was different. It had its gong at nine, and each silent minute brought the gong nearer.

## Who else forgets?

Perhaps other laws forget too? Let $G(t)$ be the share of new lamps that burn longer than $t$ months. To forget means: of the lamps that have burned for $s$ months, the share $G(t)$ burns for $t$ more. So

$$G(s+t)=G(s)\,G(t).$$

Suppose that $0.81$ of the lamps are left after one month. How many were left after half a month? Two halves make a month, so the share times itself must be $0.81$. It is $0.9$, the square root. Now write $q$ for any share after one month. After two months it is $q\cdot q=q^2$, after $n$ months $q^n$, and after half a month $\sqrt q$. In the same way a third of a month gives the cube root, and each fraction $\frac mn$ gives $q^{m/n}$. The times that are not fractions lie between fractions, as near as one likes. And the share never goes up while time passes, so there is no room left: $G(t)=q^t$ for every $t$.

So one number, the share after one month, fixes the whole curve. This share is not 1, because then no lamp would ever go out. It is not 0, because the roots of 0 are 0 too: then nothing would be left after half a month, after a third, after the shortest time, and no lamp would ever burn. For each number between them there is a rate with $q=e^{-\lambda}$, and $q^t=e^{-\lambda t}$. A waiting time that forgets, at every age, has the exponential distribution. There is no other one.

Things that wear out do not forget. The tea mistress has a candle in the window that burns out at some moment between 8 and 12 hours, all moments alike. Compare the two.

| It has burned for | Candle: chance of 2 more hours | Lamp: chance of 2 more months |
|---:|---:|---:|
| 0 | 1 | 0.82 |
| 6 | 1 | 0.82 |
| 8 | 1/2 | 0.82 |
| 9 | 1/3 | 0.82 |

A candle that has burned for eight hours is not as good as a new one. Before a long evening it is wise to take a new one, and Oliver's rule was a rule for candles.

![Figure 4. The chance of two more hours for the candle and of two more months for the lamp, at each age. The candle gets old and the lamp does not.](figs/04-en.svg)

## Two lamps

On the stairs hangs a second lamp in the draught, and it burns for 5 months on average. How long does it take until one of the two goes out, whichever it is? Oliver said about 5 months, since the lamp on the stairs is usually the first.

Two dangers are at work, and they do not know of each other: no gust reaches both places. That is an assumption, and with it the chances may be multiplied. Both lamps still burn after $t$ months with the chance

$$e^{-t/10}\cdot e^{-t/5}=e^{-\left(\frac1{10}+\frac15\right)t}=e^{-\frac3{10}t}.$$

The first of two independent exponential waits is exponential again, and the rates add. The mean is $\frac{10}3$, about 3.3 months. That is shorter than 5 months too. In ten months one expects one accident at the door and two on the stairs, so about one time in three the lamp over the door is the first.

![Figure 5. One lamp, the other lamp, and both together. After 3 months both still burn with the chance 0.741 · 0.549, about 0.407.](figs/05-en.svg)

The law is at home where things break by chance and not by age. An atom of carbon 14 does not wear out. In every 5700 years about half of the atoms that are left fall apart, and an atom that has waited for a million years is as good as new. From the share that is left in an old piece of wood one can read when the tree stopped growing. For people, shoes and candles the law is wrong, because they do get old.

## The road so far

![Figure 6. From a birthday cake to the only law that forgets.](figs/06-en.svg)

::: {.verse}
**What Forgets**

| A candle tells you by its size
|     How long it has been lit.
| A lamp like this is not so wise.
|     It has no trace of it.
|
| Cut off the year that it has burned
|     And stretch the rest to one:
| The curve is back, the lamp returned
|     To where it had begun.
|
| And what can never feel its age
|     Falls so by night and day:
| In equal times, at every stage,
|     The same share goes away.
:::

The new lamp went into the cupboard, where no wind blows and no guest has an umbrella. Then they ate the cake under the old one.

The tea mistress poured three cups to go with it, by eye, as always. One was a little fuller than the others and one a little emptier. The kettle takes any moment, and the lamp forgets. What is the law of a hand that wants to do the same thing each time?

## The mathematical secret

> **Exponential distribution:** $T\sim\mathrm{Exp}(\lambda)$ with the rate $\lambda>0$ has the density $\lambda e^{-\lambda t}$ for $t\ge0$ and $0$ for $t<0$. So $\mathbb P(T>t)=e^{-\lambda t}$ for $t\ge0$.
>
> **Mean, spread, median:** $\mathbb E[T]=\frac1\lambda$, $\operatorname{Var}(T)=\frac1{\lambda^2}$, and half of the chance lies before $\frac{\ln2}\lambda\approx\frac{0.69}\lambda$.
>
> **No memory:** $\mathbb P(T>s+t\mid T>s)=\mathbb P(T>t)$ for all $s,t\ge0$. A positive random time with this property is exponential.
>
> **The first of two:** if $S\sim\mathrm{Exp}(\lambda)$ and $T\sim\mathrm{Exp}(\mu)$ are independent, then $\min(S,T)\sim\mathrm{Exp}(\lambda+\mu)$.

In the third line $\ln2\approx0.693$ is the number with $e^{\ln2}=2$. Take care with the number in the brackets of $\mathrm{Exp}$. Here it is the rate. Some books and programs write the mean in this place, and then $\mathrm{Exp}(10)$ is our lamp and not a lamp that goes out ten times a month. The mean and the median can be checked with the table, and the variance comes from the integral of $t^2\lambda e^{-\lambda t}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Exponential distribution | A thousand lamps, and the same danger at each age | Waits for an accident |
| Rate and mean | 10 000 months of light, 1000 accidents | Turn one into the other: $\frac1\lambda$ |
| Median | Half of the lamps are gone after 6.9 months | See that the average is not the usual |
| Memoryless | The curve without its first year | Decide if early change helps |
| Only one law forgets | Half a month is a square root | Know the law from one property |
| The first of two | A lamp and a draughty lamp | Add the rates |

## Think about it

1. A lamp has burned for two years. What is the chance that it burns for one more year?
2. The tea mistress changes the candle in the window after 8 hours each time. What does she gain, and what does it cost her?
3. The lamp over the door and the lamp on the stairs burn. Can the lamp over the door go out first, and would you call this unfair?

::: {.answers}
**Answers.** 1. It is $e^{-1.2}\approx0.30$, as for a new lamp. The two years do not count. 2. The window is never dark, because each candle burns for at least 8 hours. It costs her on average 2 hours of each candle, since a candle burns for 10 hours on average. 3. Yes, about one time in three, as we saw. It is not unfair. A smaller rate makes an accident rarer, but it does not forbid it.
:::

## History notes

**A bulb of more than a hundred years.** In the fire station of Livermore in California hangs a light bulb that was first installed in 1901. It moved in 1903 and in 1976. In May 2013 its supply failed, and it was dark for at least nine and a half hours. Then somebody plugged it in again, and it shone. It uses 4 watts of power at present, and it used 60 when it was new. One lamp proves nothing about the law of lamps, and this one was picked because it is old.

*Source: the page "Facts" of the committee for the bulb, centennialbulb.org.*

**Atoms that break up.** In his Nobel lecture of 1908 Ernest Rutherford described radium like this: "A minute fraction of the radium atoms is supposed each second to become unstable, breaking up with explosive violence." It is the same fraction each second, and that is the lamp's law.

*Source: E. Rutherford, "The Chemical Nature of the Alpha Particles from Radioactive Substances", Nobel lecture, 11 December 1908.*
