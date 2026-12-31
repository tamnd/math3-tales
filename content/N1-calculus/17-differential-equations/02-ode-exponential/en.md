---
title: The Snow That Melts by Its Size
form: 2
quote: "Bring a chair. The table comes later."
by: "Note under an invitation, in Alice's hand"
---

On the invitation stood the place, the hour and the cake, and only the date was missing. The place was the hollow behind the wash house, where a stone table stands. At the moment it could not be seen, because a heap of snow lay on it. It weighed about 1,000 tonnes, and the picnic could not take place before it was gone.

How long does such a heap last? Professor Abel had not weighed it. He had held a bucket under the little stream that runs out below the snow. What runs away as water has just been snow, so the stream shows how fast the heap gets smaller. The hollow lies in the shade, and in this month one day there was as warm as the next.

| Snow in the heap (tonnes) | What the stream carries away, in tonnes per day |
|---:|---:|
| 1,000 | 100 |
| 800 | 80 |
| 500 | 50 |

A large heap loses a lot, a small one loses little. In this hollow it is always one tenth of what lies there, per day. That is what the measurement says, and we take it as our rule. Alice looked at the heap for a week, and at the end of the week half of it was gone. Then she filled in the date. If half goes in one week, the whole heap goes in two, she reckoned, and she wrote down day 14.

![Figure 1. Alice's plan: a straight line from day 0 through day 7 to the ground. The heap follows the curve.](figs/01-en.svg)

On day 14 they sat with the cake on a pile of 247 tonnes. The table was somewhere below. Lummane had come too and ate standing. The grating of the basin was nearer to their boots now than anybody could measure, and they said that they had seen this coming. In the first week the heap lost 503 tonnes, but in the second week it lost only 250, for by then it was a smaller heap.

## A rule and its curve

Let $t$ be the time in days and $y$ the snow in tonnes. Then the table says

$$y'=-\frac{y}{10}.$$

The minus sign is there because the snow gets less. It is a differential equation as in the basin of 17.1, and we look for the curve that starts at 1,000. Does it perhaps lie at 900 after one day, since a tenth goes in a day?

That is close, but it is too low. The stream carries 100 tonnes per day only at the first moment. At noon the heap is already smaller, and the stream is thinner. If one looks again at noon and takes a twentieth each time, one gets $1000\cdot0.95\cdot0.95=902.5$. If one looks each hour, one gets a little more again.

| How often one looks in the first day | Snow left after the day |
|---|---:|
| Once | 900.0 |
| Twice | 902.5 |
| Each hour | 904.6 |
| At each moment | 904.8 |

The last line comes from the function that we know already. The slope of $e^x$ is $e^x$. If we put $-\frac{t}{10}$ in the place of $x$, the chain rule brings the factor $-\frac1{10}$, and so

$$y=1000\,e^{-t/10}$$

has the slope $-\frac{y}{10}$ at each moment. It starts at 1,000, and after one day it is at about 904.8. After 7 and 14 days it gives 496.6 and 246.6, as in the hollow.

![Figure 2. The first day from noon to midnight, enlarged, so the axis begins at 900. With one look the line goes straight on to 900. With a second look at noon it bends. The curve looks at each moment.](figs/02-en.svg)

## Could it be another one?

One curve has been found that starts at 1,000 and obeys. But for the invitation this is not enough. Perhaps there is a second curve that also starts at 1,000 and also obeys, and the snow follows that one. In 17.1 we took on trust that there is none. Now we can prove it.

Next to the heap we put a glass in which water rises. At the start it holds 1 litre, and it always grows by one tenth of its content per day. So it grows by the same rule by which the snow shrinks, and we know its content: $e^{t/10}$ litres. One of the two gets smaller in the same proportion in which the other gets larger. So perhaps the changes cancel if we multiply the two. We try it once a week.

| Day | Snow (tonnes) | Glass (litres) | Snow times glass |
|---:|---:|---:|---:|
| 0 | 1,000 | 1 | 1,000 |
| 7 | 496.6 | 2.014 | 1,000 |
| 14 | 246.6 | 4.055 | 1,000 |
| 21 | 122.5 | 8.166 | 1,000 |

The numbers for the snow and the glass are rounded, but the product stays at 1,000 exactly, and that can be seen without any formula for the snow. Let $y$ be any curve that obeys, known or unknown, and let $w$ be the glass, with $w'=\frac{w}{10}$. The product rule gives the slope of the product:

$$(yw)'=y'w+yw'=-\frac{yw}{10}+\frac{yw}{10}=0.$$

What the snow takes away from the product, the glass gives back, at each moment. A thing with the slope 0 does not change (Chapter 8). It begins with $1000\cdot1$, so it is always 1,000, and the snow must be 1,000 divided by the glass. That is our curve. We never asked which curve $y$ was, so every curve that starts at 1,000 and obeys is this one.

![Figure 3. The snow shrinks and the glass grows, and their product stays on one level.](figs/03-en.svg)

::: {.verse}
**The Heap and the Glass**

| The heap said, "I lose much when tall
|     And little when I'm low."
| The glass said, "When my load is small,
|     I, too, am rather slow."
|
| The heap said, "Nobody can weigh
|     A heap as big as me."
| The glass said, "Only name the day,
|     Divide by me, and see."
:::

## Seven days for every half

When is half of the snow gone? One has to solve $e^{-t/10}=\frac12$. The logarithm of Chapter 11 undoes the power of $e$, and this gives

$$t=10\ln2\approx6.93.$$

The amount 1,000 has dropped out of the calculation. A heap of 40 tonnes in the same hollow also needs 6.93 days for its first half. And after these days it is a heap like any other, so it needs 6.93 days for half of the rest. This time is called the **half-life**. Lummane, who goes half of the rest each day, moves by the same curve, and their half-life is one day.

![Figure 4. Every 6.93 days the snow is halved, whatever was there before.](figs/04-en.svg)

So on which date is the hollow empty? The curve gives none, because $1000e^{-t/10}$ is never 0. But it says when less than 10 tonnes are left: after $10\ln100\approx46$ days. By then the curve is no longer to be trusted either. The rule was measured on large heaps in calm weather. A last thin patch on a stone table lies in the sun or in the wind, and it goes at its own pace. The new invitation says day 50, and that one brings a shovel.

## The tea sinks to twenty degrees

They were cold after the picnic, and in the wash house there was tea. The room had 20 degrees, the tea 90. After five minutes it had 80. Oliver likes his tea at 50 degrees, and since it had lost 10 degrees in five minutes, he planned twenty minutes from the pouring.

Would the tea obey the same rule? Not with its temperature: tea does not fall to 0 degrees in a warm room. What dies away is the excess over the room. It was 70 degrees at first and 60 after five minutes. The rule says that the excess always loses the same part of itself, so it has the factor $\frac67$ in each five minutes.

| Minutes | Oliver's plan | Excess over the room | The tea |
|---:|---:|---:|---:|
| 0 | 90 | 70 | 90 |
| 5 | 80 | 60 | 80 |
| 10 | 70 | 51.4 | 71.4 |
| 15 | 60 | 44.1 | 64.1 |
| 20 | 50 | 37.8 | 57.8 |

![Figure 5. The tea sinks toward the room, not toward zero. It passes 50 degrees after about 27.5 minutes.](figs/05-en.svg)

After twenty minutes the tea was still too hot, and Oliver sat down to find out the right time. After $n$ times five minutes the excess is $70\cdot\left(\frac67\right)^n$, and it must be 30. So $\left(\frac67\right)^n=\frac37$. The logarithm brings $n$ down from the exponent: $n\ln\frac67=\ln\frac37$, that is $-0.154\,n=-0.847$, and $n\approx5.5$. That makes 27.5 minutes. He was proud of the result, and when he looked up, 40 minutes had passed and the tea was at 40 degrees.

That the excess dies away in this way is again a rule from measurements. It holds well for a cup in a calm room, and it fails when somebody blows on it.

## A clock in the wood

On day 14 a black trunk had looked out of the edge of the snow. Lummane had a splinter of it with them. While a tree lives, it takes in carbon from the air, and a tiny part of that is a kind that decays, carbon-14. After the death of the tree nothing new comes in, and what is there goes by the rule of the snow, but with a half-life of about 5,730 years.

The splinter had only 30 percent of the carbon-14 of fresh wood. That is less than a half and more than a quarter, so between one and two half-lives have gone by. Here $\left(\frac12\right)^n=0.3$, so $n=\frac{\ln0.3}{\ln0.5}\approx1.74$ half-lives, or 9,950 years. The sum trusts that the air contained as much carbon-14 then as now. That is not quite true, and laboratories correct for it with old trees whose rings one can count.

## The road so far

![Figure 6. From one rule to three uses. The glass in the middle shows that no other curve comes into question.](figs/06-en.svg)

Behind the hollow, on the other side of the ridge, lies a second heap of the same size, and it lies to the south. There the sun gets stronger each day, so on day 20 the snow no longer goes by the tenth part of day 1. What does one do with a rule in which both the snow and the day occur?

## The mathematical secret

> **Theorem.** Let $k$ be a real number. The solutions of $y'=ky$ on an interval are the functions $y=Ce^{kx}$ with a constant $C$, and no others. With the initial value $y(x_0)=y_0$ there is exactly one solution:
> $$y=y_0\,e^{k(x-x_0)}.$$
>
> **Half-life and doubling time.** For $k<0$ the amount is halved in each time $\frac{\ln2}{|k|}$. For $k>0$ it is doubled in each time $\frac{\ln2}{k}$. Neither time depends on the amount.

How to read the signs: $k$ is the part by which $y$ changes per unit of time, for the snow $-\frac1{10}$ per day. $|k|$ is $k$ without its sign. The constant $C$ is the value at $x=0$. If the interval does not contain 0, one uses $x_0$ and $y_0$ instead.

*Proof.* That $Ce^{kx}$ is a solution follows from the chain rule. Now let $y$ be any solution and $g=ye^{-kx}$. Then $g'=(y'-ky)e^{-kx}=0$, so $g$ is a constant $C$ on the interval, and $y=Ce^{kx}$. The initial value gives $C=y_0e^{-kx_0}$.

This closes the gap of 17.1: there the distance from the stick obeyed $g'=g$, so it is $Ce^x$. For a level $R$ that does not change, such as the room, the rule is $y'=-k(y-R)$. The excess $u=y-R$ has the slope $u'=y'=-ku$, so $y=R+Ce^{-kt}$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $y'=ky$ | Snow that loses a tenth of itself per day | Things that change by their own size |
| The slope belongs to the moment | 904.8 and not 900 | Not to mix up a rate with a loss per day |
| The growing glass | Snow times glass stays at 1,000 | Prove that there is no other solution |
| Half-life | 6.93 days for each half | Reckon without knowing the amount |
| Excess over a level | Tea in a room of 20 degrees | Cooling and warming |
| The model has limits | The last patch on the table | Know when to stop trusting the curve |

## Think about it

1. A capital of 1 euro bears 5 percent interest per year for 10 years. What comes out if the interest is added once a year, each month, or at each moment? In how many years does it double in the last case?
2. A solution of $y'=-3y$ has the value 2 at $x=1$. Find it. What was its value at $x=0$?
3. Two heaps of 1,000 and 400 tonnes lie in the same hollow. Will the small one ever be exactly half as large as the large one? And does the difference of the two shrink?

::: {.answers}
**Answers.** 1. Once a year gives $1.05^{10}\approx1.62889$, each month gives $(1+\frac{0.05}{12})^{120}\approx1.64701$. At each moment means $y'=0.05y$, and this gives $e^{0.5}\approx1.64872$. It doubles after $\frac{\ln2}{0.05}\approx13.9$ years. 2. It is $y=2e^{-3(x-1)}$, and at 0 it was $2e^3\approx40.2$. 3. No. Both have the factor $e^{-t/10}$, so the small one always has 0.4 of the large one. The difference is $600e^{-t/10}$. It obeys the same rule and is halved every 6.93 days.
:::

## History notes

**A test with things whose age was known.** In 1960 Willard Libby received the Nobel Prize in Chemistry for his method of finding ages with carbon-14. The speech at the ceremony tells how he tested it. His group took charcoal and wood from Egyptian graves whose dates were known from other sources, some of them about 5,000 years old and others about 2,000. They also took heartwood of redwoods and Douglas firs, whose rings can be counted. The half-life used in the speech is 5,600 years: after this time one half is left, and after another 5,600 years a quarter. Later measurements gave the 5,730 years of this tale.

*Source: Presentation speech, The Nobel Prize in Chemistry 1960, nobelprize.org.*
