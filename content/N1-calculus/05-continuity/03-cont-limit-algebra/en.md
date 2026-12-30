---
title: The Sheet with Three Pens
form: 2
quote: "The two of us do all the work, and he gets the best page."
by: "The first pen, to the second, about the third"
---

The third pen had never touched the river. It stood in the back room of the gauge house, between two others, and it had no float and no well of its own. Cords and small wheels joined it to its neighbours, and when they moved, it moved.

A little above the gauge house the Long River divides and flows round an island. The first pen writes the height of the left arm, and the second pen the height of the right arm. The man who built the machine had wanted to know how much water there was altogether, and he had no better idea than to add the two heights. So the third pen writes their sum.

![Figure 1. The back room. The third pen has no float. It writes the sum of the other two.](figs/01-en.svg)

All three sheets had the same trouble with the brass wire, and at noon Gelsoth had written *hole* three times. By now he had filled two of the lines, *limit 140* for the left arm and *limit 96* for the right. Must he play a new bet for the third pen? Or can one work out its limit from the two that he has?

## Half a centimetre each

Let $A(t)$ and $B(t)$ be the heights of the two arms, $t$ hours after noon. On that day they were $140+5t$ and $96+2t$.

"It must be $236$," said Oliver. "The thing only adds." The number was right. But a bet needs a window too, and Gelsoth named a closeness of $1$ centimetre for the third pen. Then each of the other two must be right within $1$ centimetre, Oliver thought, and he looked for a window in which they were.

Alice wrote down what the two pens were then allowed to do. The left one may stand at $140.9$, and the right one at $96.9$. Together they make $237.8$, and that is $1.8$ centimetres too much. The third pen adds the mistakes of the other two.

![Figure 2. The mistakes of two pens add up. If each may be wrong by 1, the sum can be wrong by nearly 2. If each has only a half, the sum stays within 1.](figs/02-en.svg)

So the centimetre must be shared, half for each. The left arm rises $5$ centimetres an hour, so it keeps its half for $0.1$ hours on each side of noon, which is $6$ minutes. The right arm rises $2$ centimetres an hour and keeps its half for $0.25$ hours, or $15$ minutes. Which window should Alice name? In the shorter one both pens are good at the same time.

| | Limit | May be wrong by | Good within |
|---|---:|---:|---:|
| Left arm | 140 | 0.5 cm | 6 minutes |
| Right arm | 96 | 0.5 cm | 15 minutes |
| Sum | 236 | 1 cm | 6 minutes |

![Figure 3. The three sheets around noon. In the window of 6 minutes each arm stays in its narrow band, so the sum stays in the wide one.](figs/03-en.svg)

It works for every closeness and every curve. For a closeness $\varepsilon$, ask each pen for $\varepsilon/2$, and take the smaller of the two windows. If two functions have limits, their sum has a limit too, and it is the sum of the limits:

$$\lim_{t\to0}\bigl(A(t)+B(t)\bigr)=140+96=236$$

Gelsoth wrote it down. Alice wrote something else on the back of the card.

::: {.verse}
**The Third Pen**

| I have no float, I am not wet,
| I've never met the river yet.
| I write what both my neighbours say
| And add their blunders on the way.
|
| You want me right within a hair?
| Then half a hair is each pen's share.
| If each is careful with its half,
| Then I shall draw a decent graph.
:::

## The day of the lock

Oliver liked the rule so much that he used it backwards as well. When the third pen is calm, he reasoned, the other two must be calm. A few days later its line ran level through noon at $236$. So he wrote *limit 140* and *limit 96* for the two arms and did not bother to look.

But on that day somebody had opened a lock between the arms at the stroke of noon. Five centimetres of water went from the left arm into the right one. The left pen fell from $140$ to $135$, and the right pen rose from $96$ to $101$.

![Figure 4. The day of the lock. Both arms jump at noon, and their sum never moves.](figs/04-en.svg)

Neither arm has a limit at noon, and the sum has one, because the two jumps hide each other. The rule goes in one direction only. From two limits you get the limit of the sum. But a sum that has a limit does not tell you whether its two parts have limits.

## A gate and a rectangle

How much water runs through an open gate depends on the area of the opening, width times depth. Suppose that near noon the width goes to $3$ metres and the depth to $2$ metres. Does the area go to $6$ square metres?

![Figure 5. The opening of the gate. If both sides are a little too long, the area is too large by two strips and a small corner.](figs/05-en.svg)

| Width | Depth | Area | Too much |
|---:|---:|---:|---:|
| 3.1 | 2.1 | 6.51 | 0.51 |
| 3.01 | 2.01 | 6.0501 | 0.0501 |
| 3.001 | 2.001 | 6.005001 | 0.005001 |

The picture shows why. The extra area lies in one strip of length $2$, one strip of length $3$ and a corner. The strips keep their lengths, and only their thickness goes to $0$. So their areas go to $0$, and the corner is thin in both directions. If a side is too short, its strip is missing instead of extra, and it is just as thin. So give each of the three pieces a third of the closeness, and the bet is won: **the limit of a product is the product of the limits**. If one factor is a fixed number such as $7$, then seven times a function goes to seven times its limit.

A quotient needs more care. A stream fills a basin of $12$ cubic metres. If the stream goes to $3$ cubic metres a minute, the time goes to $\frac{12}3=4$ minutes, and a small mistake does little harm: $2.99$ gives about $4.01$ minutes. But near a stream of $0$ the same mistake is a disaster. A stream of $0.02$ needs $600$ minutes, and one of $0.01$ needs $1200$. So **the limit of a quotient is the quotient of the limits, if the limit of the bottom is not $0$**. For a stream $g$ the time differs from $4$ minutes by

$$\frac{12}g-4=\frac{4\,(3-g)}g$$

and in a small enough window $g$ stays above $1.5$, half of its limit. Then $\frac4g$ is less than $\frac4{1.5}=\frac83$. So the mistake in the time is less than $\frac83$ of the mistake $3-g$ of the stream, and it goes to $0$ with it. If the limit of the bottom is $0$, half of it is $0$ too, and nothing keeps $\frac4g$ small. And when the top also moves, we can write $\frac fg$ as the product $f\cdot\frac1g$ and use the rule for products.

With these rules many limits need no new bet. When $t$ goes to $2$, sums and products give that $t^2+3t$ goes to $2^2+3\cdot2=10$. The same holds for each polynomial: its limit at a place is its value there. The rules hold at infinity too. In $\dfrac{3t^2+t}{t^2+5}$ both parts grow without end, so divide both by $t^2$ first. Then the top is $3+\dfrac1t$ and the bottom is $1+\dfrac5{t^2}$. Far out, $\dfrac1t$ and $\dfrac5{t^2}$ go to $0$, so the limit is $\dfrac31=3$.

## What is nothing divided by nothing?

If the top and the bottom both go to $0$, the rule is silent. Oliver thought that $0/0$ must be $1$, since everything divided by itself is $1$. Then he thought that it must be $0$, since nothing shared out is nothing. Alice wrote down three fractions that are all $0/0$ at $t=0$.

| At | $t/t$ | $t^2/t$ | $t/t^2$ |
|---|---:|---:|---:|
| $t=0.1$ | 1 | 0.1 | 10 |
| $t=0.01$ | 1 | 0.01 | 100 |
| Goes to | 1 | 0 | no number |

He had been right twice, each time about another fraction. So $0/0$ is no answer. The top and the bottom run a race to $0$, and one must look at the fraction itself to see how the race goes. Often a common factor can be taken out. In $\dfrac{t^3-8}{t-2}$ the top is $0$ at $t=2$, so it has a factor $t-2$, and a division finds the other factor. For $t\ne2$ we have

$$\frac{t^3-8}{t-2}=t^2+2t+4$$

because $(t-2)(t^2+2t+4)=t^3-8$. The right side goes to $4+4+4=12$, so the left side does too, although at $t=2$ it is $0/0$.

## Between two banks

What can we do with waves? On the sheet of the quarrel, the water went up and down between $230$ and $250$ faster and faster, and it had no limit at noon. On another day the waves were tired. They were just as quick, but $s$ hours before noon the water was never further than $10s$ centimetres from $240$.

![Figure 6. Tired waves between two straight banks. The banks meet at 240, and the waves have to go there too.](figs/06-en.svg)

Draw the two lines $240-10s$ and $240+10s$. They are the banks of a channel that grows narrower, and the curve is a boat between them. When both banks are inside the band of the bet, so is everything between them. Both go to $240$, so the boat goes there too, however wildly it is steered. This is the **squeeze rule**: a function that stays between two others with the same limit has that limit too.

A related rule keeps the order: if one curve is never above another and both have limits, then the first limit is not above the second.

## The machine says zero

A square garden has an area of $1$ square metre, and its side is $1$ metre long. Now the area grows by a small $x$, and the side becomes $\sqrt{1+x}$. How large is the growth of the side, compared with the growth $x$ of the area? It is

$$\frac{\sqrt{1+x}-1}x$$

At $x=0$ this is $0/0$. Gelsoth has a brass machine that rounds each root to six decimals. Oliver fed it smaller and smaller $x$.

| $x$ | The machine's root | The machine's answer | The answer in the other form |
|---:|---:|---:|---:|
| 0.1 | 1.048809 | 0.488 | 0.488088 |
| 0.001 | 1.000500 | 0.500 | 0.499875 |
| 0.000003 | 1.000001 | 0.333 | 0.500000 |
| 0.0000005 | 1.000000 | 0.000 | 0.500000 |

In the last line the root differs from $1$ only behind the sixth decimal. The machine had rounded that away, and it answered $0$.

Professor Abel took the paper, multiplied the top and the bottom by $\sqrt{1+x}+1$ and gave it back without a word. On top there is now $(1+x)-1=x$, and the $x$ cancels:

$$\frac{\sqrt{1+x}-1}x=\frac1{\sqrt{1+x}+1}$$

The root always lies between $1$ and $1+x$, whichever of the two is larger. Both go to $1$, so by the squeeze rule the root goes to $1$ too, and the fraction goes to $\frac1{1+1}=\frac12$. For every $x$ except $0$ the two forms give the same number. But the first form makes the machine subtract two numbers that are nearly equal, and the second does not.

## The road so far

![Figure 7. What to do with a limit that is built from parts.](figs/07-en.svg)

The boat has a song too. The helmsman is not named in it, at his own request.

::: {.verse}
**Between the Banks**

| The man who steers has lost his way,
|     He swings to left, he swings to right.
| The banks have not a word to say,
|     But they draw closer, day and night.
|
| He thinks he chooses where to go.
|     The channel narrows. So does he.
| There is one place, as both banks know,
|     Where they will meet, and there he'll be.
:::

Gelsoth filled the third line. That evening he took the wires off to clean them. On the sheet of the left arm the paper below the wire was not empty. A little wet ink had crept under the brass from both sides, and the two lines had met at $140$. The number that should stand there and the number that does stand there were the same. What is such a place called, where nothing at all is wrong?

## The mathematical secret

> Let $f(x)\to L$ and $g(x)\to M$ as $x\to a$, with the same domain. The same rules hold for one-sided limits and at infinity.
>
> **Sum:** $f(x)+g(x)\to L+M$. **Multiple:** $c\,f(x)\to c\,L$ for each number $c$.
>
> **Product:** $f(x)\,g(x)\to L\,M$. **Quotient:** $\dfrac{f(x)}{g(x)}\to\dfrac LM$, if $M\ne0$.
>
> **Squeeze:** if $f(x)\le h(x)\le g(x)$ near $a$ and $L=M$, then $h(x)\to L$.
>
> **Order:** if $f(x)\le g(x)$ near $a$, then $L\le M$.
>
> **Why the sum works:** for $\varepsilon>0$ take $\delta=\min(\delta_1,\delta_2)$, where $\delta_1$ makes $|f(x)-L|<\varepsilon/2$ and $\delta_2$ makes $|g(x)-M|<\varepsilon/2$. Then
>
> $$\begin{gathered}|f(x)+g(x)-(L+M)|\\\le|f(x)-L|+|g(x)-M|<\tfrac\varepsilon2+\tfrac\varepsilon2=\varepsilon\end{gathered}$$

How to read the signs: $f(x)\to L$ as $x\to a$ is a short way to write $\lim\limits_{x\to a}f(x)=L$. The sign $\min(\delta_1,\delta_2)$ is the smaller of the two numbers. The sign $\le$ says "less than or equal to". "Near $a$" means in some window around $a$, without $a$ itself. For the quotient, take a window in which $g(x)$ is at least $|M|/2$ away from $0$. A walker shows the same thing: along each walk these are the rules for sequences.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Sum | Two half centimetres make one | Find a limit from the limits of the parts |
| Not backwards | The lock: two jumps and a level line | Beware of a calm sum |
| Product | A rectangle with two strips and a corner | See why mistakes stay small |
| Quotient | A basin and a stream that dries up | Know when a fraction is dangerous |
| $0/0$ | A race between top and bottom | Know that the work begins here |
| Squeeze | A boat in a channel that narrows | Handle a part that has no limit |

## Think about it

1. A fourth pen adds three others that all have limits. Gelsoth names $0.3$ centimetres for the sum. What does each of the three get, and which window does Alice name?
2. The first function has a limit at noon and the second has none. Can their sum have a limit?
3. The tired waves never go further than $10s$ from $240$. What if somebody only knows that the waves stay between $240-10s$ and $241+10s$?

::: {.answers}
**Answers.** 1. For example $0.1$ centimetres each. She names the shortest of the three windows. Other shares would do too, if together they are not more than $0.3$. 2. No. If the sum had a limit, then the sum minus the first function would have one, by the rules. But the sum minus the first function is the second function. 3. Then the banks go to $240$ and $241$. The boat still has a whole centimetre to swing in, and the squeeze says only that a limit, if there is one, lies between $240$ and $241$.
:::

## History notes

**A machine that added waves.** The tide in a harbour can be written as a sum of many simple waves, some from the moon and some from the sun. From the late 19th century on, there were machines for this sum. Each wave had its own turning wheel, a single band ran over and under all the pulleys, and at its end a pen drew the tide. One such machine in Liverpool added forty waves. In the Second World War it helped to predict the tides for the landing in Normandy, for a place that its keepers were not told. According to Arthur Doodson, who worked there, the finished height was wrong by no more than 1.5 centimetres. When forty wheels share so small a mistake, each of them has very little for itself.

*Source: P. L. Woodworth, "Tide prediction machines at the Liverpool Tidal Institute", History of Geo- and Space Sciences 11 (2020).*
