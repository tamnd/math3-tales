---
title: The Hole in the Sheet
form: 2
quote: "At noon I see a hole. In forty years I have never once spelled it wrong."
by: "Gelsoth, keeper of the gauge"
---

According to the books of the gauge house, the Long River had not had a height at noon for forty years. It had one at five to twelve and another at five past. But on the line for noon, on every one of 14,610 pages, the same careful hand had written the same word: *hole*.

The hand belonged to Gelsoth, who kept the gauge. Under his floor there was a well, joined to the river by a pipe, so that the water in the well stood exactly as high as the water outside. A float lay on it. The float carried a thin rod, the rod carried a pen, and the pen wrote on a sheet of paper that was wrapped round a drum. The drum turned once a day. All this was as it should be. But the two edges of the sheet met at noon, and there a brass wire held them down, and when the wire came past, the pen wrote on brass.

![Figure 1. The gauge house. When the water rises, the pen rises with it. The brass wire comes past the pen at noon.](figs/01-en.svg)

A real wire hides about a minute. For this story let it be as thin as a line in geometry, so that it hides noon itself and not one instant more.

"I write down what I see," said Gelsoth. He would have liked to write something better than *hole*. But he had never met anybody who could make him certain of a height that nobody had seen. Could it be done, without moving the wire?

## What the neighbours say

Alice took the sheet of Monday to the window. She counted the time $t$ in hours from noon, so that $t=-1$ is eleven o'clock and $t=1$ is one o'clock, and she read the heights nearer and nearer to the wire.

![Figure 2. The sheet of Monday. The empty ring marks the one place that the wire hides.](figs/02-en.svg)

| Distance from noon, in hours | 1 | 0.5 | 0.1 | 0.01 |
|---|---:|---:|---:|---:|
| Height before noon, in cm | 237 | 238.25 | 239.61 | 239.9601 |
| Height after noon, in cm | 245 | 242.25 | 240.41 | 240.0401 |

The upper line climbs to $240$ and the lower line comes down to $240$. The whole curve, everywhere except at noon, followed the rule

$$h(t)=240+4t+t^2$$

It looks as if the matter were settled. But a table has only as many columns as somebody had patience for. Between $0.01$ and noon there is still a crowd of instants that nobody has asked.

## A blot with an opinion

Oliver thought that there was a quicker way. The height at noon is whatever stands at noon, so one should look there and nowhere else. He held the magnifying glass over the wire, and something did stand there: an old blot of ink, exactly at $318$ centimetres. He wrote it into the book. Even Gelsoth was pleased, because Oliver had only written what he saw.

![Figure 3. The blot stands at noon, but it does not belong to the curve.](figs/03-en.svg)

Then Alice noticed the mark on the wall which said that the doorstep of the house is at $300$. If Oliver was right, the river had come in at noon and stood $18$ centimetres deep in the kitchen. It had left in the same instant and had not wet the cat. Gelsoth had been sitting in that kitchen over a plate of soup, and he crossed the line out again.

A blot on the wire tells us something about the wire. So does an empty wire, and so would a correct number that somebody had painted on it. From now on the place itself is not asked at all. We ask only its neighbours.

::: {.verse}
**The Line for Noon**

| At five to twelve the pen could write,
|     At five past twelve as well.
| What happened when the clock struck twelve
|     The paper would not tell.
|
| A blot said, "Eighteen deep indoors!"
|     The cat lay dry and curled
| And went on sleeping, which is how
|     A cat corrects the world.
|
| So never ask the thing that sits
|     Astride the stroke of noon.
| Ask all the minutes left and right:
|     They hum the selfsame tune.
:::

## The bet

The neighbours must all agree, but not on one exact number, for at each instant the water stands a little differently. What they agree on is that they are near $240$, and nearer when they are nearer to noon. Professor Abel turned this into a bet.

Gelsoth moves first. He names a closeness, as small as he likes, for example $1$ centimetre. Alice moves second. She answers with a window of time on both sides of noon, for example $0.2$ hours, which is $12$ minutes. Now Gelsoth may choose any instant in the window except noon itself. If the height there is less than $1$ centimetre away from $240$, Alice has won.

![Figure 4. Two bets on the same curve. The orange band is the closeness, and the blue strip is the window. Inside the strip the curve does not leave the band.](figs/04-en.svg)

| Gelsoth names | Alice answers | The heights in her window lie between |
|---|---|---|
| 5 cm | 1 hour | 237 and 245 |
| 1 cm | 0.2 hours, or 12 minutes | 239.24 and 240.84 |
| 0.1 cm | 0.02 hours, or 72 seconds | 239.9204 and 240.0804 |

Once, for a change, they played it in the wrong order. Alice had to name her window first and said $0.2$ hours. Then Gelsoth named $0.1$ centimetres, looked at $t=0.1$, found $240.41$ and held out his hand for the coin. No window at all is safe against a closeness that comes later. The closeness must come first, and the window may depend on it.

Three wins are still only three wins. Gelsoth can always name something smaller, and he had time until supper. So Alice looked for one rule that would answer everything he could ever say. How far is the height from $240$?

$$h(t)-240=4t+t^2=t\,(4+t)$$

Within an hour of noon, $t$ lies between $-1$ and $1$, so $4+t$ lies between $3$ and $5$. The water is therefore never further from $240$ than $5$ times the distance from noon. If that distance is less than one fifth of the closeness, five times the distance is less than the whole closeness, and the bet is won. For $1$ centimetre the rule gives $0.2$ hours, and for $0.1$ centimetres it gives $0.02$, as in the table. For anything above $5$ centimetres, one hour is enough.

Alice wrote the rule on a card, hung it on the wall and went to help with the soup. She did not need to sit there any longer. Anybody could win with that card, whatever Gelsoth named, and this is what makes it a proof. A smaller window than the card says would win too, so there is no need to look for the largest one.

The number $240$ is called the **limit** of the height at noon. The closeness is usually written $\varepsilon$, the Greek letter epsilon, and the window $\delta$, the Greek letter delta. In signs:

$$\lim_{t\to0}h(t)=240$$

We read this as "the limit of $h(t)$, as $t$ goes to $0$, is $240$". Gelsoth took his pen and wrote on the line for noon: *hole, limit 240*.

Can there be two limits? Suppose somebody could win the same bet with $239$. Name half a centimetre to both players, and choose one instant that lies in both windows. The height there is less than half a centimetre from $239$ and less than half a centimetre from $240$. Then these two numbers would be less than one centimetre apart, and they are not. For any two different numbers, half their distance does the same work. So there is one limit at most.

The bet needs somebody to ask. If the pen had written only in the morning until nine, a window of one hour round noon would be empty, and every number in the world would win. So we speak of a limit only at places that have written neighbours as near as we like.

## Friday had two answers

On Friday the gate in the weir was opened at the stroke of twelve. Before noon the water stood at $230$, and after noon at $238$. (A real gate takes a few moments. Let this one take none.)

![Figure 5. The sheet of Friday. Each side is certain, and the two sides do not agree.](figs/05-en.svg)

If Gelsoth asks only the instants before noon, he gets the **left limit** $230$. If he asks only those after noon, he gets the **right limit** $238$. They are written with a small sign on the zero:

$$\lim_{t\to0^-}h(t)=230,\qquad\lim_{t\to0^+}h(t)=238$$

Would the middle do, $234$? Name a closeness of $4$. Every window, however small, holds moments before noon and moments after it, so the number must be less than $4$ away from $230$ and also less than $4$ away from $238$. But these two are $8$ apart, and no number can manage that. The sheet of Friday has no limit at noon. A limit exists exactly when the left limit and the right limit both exist and are the same number.

## Far out, and without end

A limit need not wait at noon. After a high water the river sinks, and $t$ days later its height is $200+\dfrac{90}{t+1}$.

![Figure 6. After the high water. For a closeness of 10, Alice answers with day 8.](figs/06-en.svg)

It stands at $230$ after $2$ days, at $210$ after $8$ and at $201$ after $89$. It never stands at $200$, and yet $200$ is its limit. Here nobody can answer with a window, because the place we go to is not a place. Alice answers with a day instead, and every later day must be good. For $10$ centimetres she says day $8$. For any $\varepsilon$ she says day $\dfrac{90}\varepsilon-1$, because after it the fraction is smaller than $\varepsilon$. We write $\lim\limits_{t\to\infty}h(t)=200$. If Gelsoth looks at the water only once each morning, his readings form a sequence, and this is the same bet that we know from sequences.

Sometimes there is nothing to come close to. A tiny flame is four times as bright at half the distance: at $x$ metres its brightness is $\dfrac1{x^2}$ times what it is at one metre. Name a brightness of $100$. Within $\frac1{10}$ of a metre the flame beats it. Name any $K$, and $\frac1{\sqrt K}$ is near enough. We write $\lim\limits_{x\to0}\dfrac1{x^2}=\infty$. This $\infty$ is not a number that the brightness reaches. It says that every number you name will be passed.

## A hole that arithmetic makes

Holes like this do not need a brass wire. Drop a stone from a high bridge. After $t$ seconds it has fallen about $5t^2$ metres. How fast is it after exactly one second? Speed is distance divided by time, so take a short time, from second $1$ to second $t$:

$$\frac{5t^2-5}{t-1}$$

| Until second $t$ | 0.9 | 0.99 | 1 | 1.01 | 1.1 |
|---|---:|---:|---:|---:|---:|
| Mean speed in metres per second | 9.5 | 9.95 | 0/0 | 10.05 | 10.5 |

At $t=1$ no time passes, the stone falls no distance, and the formula says $0$ divided by $0$. That is a hole. But the neighbours know the answer. The top is $5(t-1)(t+1)$, so for every $t$ except $1$ the fraction is $5(t+1)$, and the distance from $10$ is $5$ times the distance from $1$. The card on Gelsoth's wall wins again.

![Figure 7. The mean speed of the stone. The formula has no value at 1, and its limit there is 10.](figs/07-en.svg)

After one second the stone has a speed of $10$ metres per second. This is what limits are for: they give a speed to a single instant, in which nothing has time to move.

## The road so far

![Figure 8. The order of the steps. If the two sides have different limits, there is no limit.](figs/08-en.svg)

Gelsoth pinned a second card under the first, so that nobody would play in the wrong order again.

::: {.verse}
**Who Speaks First**

| You speak the first: how close? how fine?
| A thumb? A hair? A spider's line?
| Then I reply: how long, how wide
| A piece of time to look inside.
| Now choose a moment, left or right,
| And hold the paper to the light.
| If all you find is near my number,
| The hole may go in peace to slumber.
| But if I speak before you do,
| You name a hair, and beat me, too.
:::

There was one sheet in his cupboard on which he had never written anything at all, not even *hole*. Two inspectors had looked at it, and each had won a good many bets. But nobody can make all bets. How do you find out that a limit is not there?

## The mathematical secret

> Let $f$ be a function with domain $D$, and let $a$ be a place that has points of $D$, other than $a$ itself, as near as we like.
>
> **Limit.** $\lim\limits_{x\to a}f(x)=L$ means: for every $\varepsilon>0$ there is a $\delta>0$ such that, for all $x$ in $D$,
>
> $$0<|x-a|<\delta\ \Rightarrow\ |f(x)-L|<\varepsilon$$
>
> **One number.** A function has at most one limit at $a$.
>
> **Two sides.** For the left limit we ask only $x<a$, and for the right limit only $x>a$. If $a$ has points of $D$ near it on both sides, the limit exists if and only if both one-sided limits exist and are equal.
>
> **Far out.** $\lim\limits_{x\to\infty}f(x)=L$ means: for every $\varepsilon>0$ there is a number $M$ such that $|f(x)-L|<\varepsilon$ for all $x>M$ in $D$.
>
> **Without end.** $\lim\limits_{x\to a}f(x)=\infty$ means: for every number $K$ there is a $\delta>0$ such that $f(x)>K$ whenever $x$ is in $D$ and $0<|x-a|<\delta$.

How to read the signs: the domain $D$ is the set of all $x$ for which the function has a value. The sign $|x-a|$ is the distance between $x$ and $a$, on either side. That this distance is greater than $0$ keeps $x$ away from $a$ itself: this is the wire. The arrow $\Rightarrow$ says "if the left part is true, the right part is true". The words "for every" are the move of Gelsoth, and "there is" is the move of Alice. They stand in the order of the game.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Limit | The curve comes to the empty ring from both sides | Say what a value should be where there is none |
| Closeness $\varepsilon$, window $\delta$ | A band across the sheet and a strip round noon | Make "near" exact |
| The value at the place | A blot far above the curve | Know what not to ask |
| One rule for all bets | A card on the wall | Turn a table into a proof |
| Left limit and right limit | The sheet of Friday | Find out that there is no limit |
| Limit at infinity | The band above 200 after day 8 | Say where something settles in the long run |

## Think about it

1. Gelsoth takes the wire away one Monday, and it turns out that the pen had written $241$ at noon and was right everywhere else. What is the limit now?
2. He names $2$ centimetres on the sheet of Monday. What does the card answer? Would a window of one minute win too?
3. On Friday somebody says that the limit is $234$. Gelsoth names $10$ centimetres and loses. Why does this not prove that $234$ is the limit?

::: {.answers}
**Answers.** 1. Still $240$. The value at noon is never asked, so it can neither help nor harm. 2. One fifth of $2$ is $0.4$ hours, or $24$ minutes. One minute wins too, because each instant in it is also in the larger window. 3. The bet must be won for every closeness, and $10$ was a kind one. With $4$, the number $234$ loses, since $230$ and $238$ are both exactly $4$ away and not less.
:::

## History notes

**The last speed.** In 1687 Isaac Newton answered an objection in his *Principia*. A body that is about to stop has no last speed, people said: before it arrives, the speed is not yet the last, and when it has arrived, there is none. Newton replied that one should mean the speed at the very instant of arriving, neither before nor after. He wrote of "a limit which the velocity at the end of the motion may attain, but not exceed". The letter $\varepsilon$ came much later. Augustin-Louis Cauchy used it in 1821, and sometimes he used $\delta$. The speed of our stone after one second is such a limit.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", entry "Limit", and "Earliest Uses of Symbols of Calculus", MacTutor, University of St Andrews.*

**A well beside the Nile.** On Roda Island in Cairo there is a house like Gelsoth's. Its well was joined to the Nile by three tunnels at different heights. A stair of 45 steps leads down, each step 24 centimetres high, and in the middle stands a marble column that is divided into 19 cubits, an old measure of length of about half a metre. When the river reached 16 cubits, a dam was opened and the city had a festival. When it did not, the festival was cancelled. Somebody who reads the water from the steps can answer a closeness of 24 centimetres, and for a smaller one he must go to the column.

*Source: WaterHistory.org, "The Nilometer in Cairo".*
