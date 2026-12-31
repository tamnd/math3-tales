---
title: Two Hats and One Map
form: 2
quote: "I have read your letter, Sir, and I recognise the handwriting."
by: "The clerk of the archive, to the clerk of the archive"
---

On Mondays the clerk wrote himself a letter, and on Tuesdays he was offended by it. As the head of the east room he wrote to the head of the west room, he used the best paper, and he signed with his full title. The subject was the map of the river on the wall of the corridor. The east room makes the map wider: it pastes new paper on at the right. The west room makes it higher: it pastes new paper on at the top. For two weeks both had worked hard, and now each room wanted to be paid for its share.

The letter said that the east room had added six square metres. The answer said that the west room had added six square metres. Oliver took the tape measure from the nail. The whole map had grown by eight.

If a rectangle grows on two sides at once, how much of it belongs to which side?

## Six and six are eight

At the beginning the map was 1 metre wide and 1 metre high. After two weeks it was 3 metres wide and 3 metres high. So it had grown from 1 to 9 square metres.

The head of the east room had reckoned like this: I made it 2 metres wider, and it is 3 metres high, so $2\cdot3=6$ is mine. The head of the west room had made it 2 metres higher, and it is 3 metres wide, and he got 6 as well. Both sums are right. But the square at the upper right corner, 2 metres by 2, is in both of them. And $6+6-4=8$.

![Figure 1. The map after two weeks. The square at the upper right is claimed by both rooms.](figs/01-en.svg)

"Then each of us gets half of the corner," said the clerk, and he put on a hat to see whether this hat agreed. It would be fair if both rooms had worked at the same pace. But they had not. So Alice asked what had been pasted, and when.

At the time $t$, in weeks, the width was $u(t)=1+t$. It grew by 1 metre a week. The height was $v(t)=1+\frac{t^2}2$. It grew slowly at first and fast at the end. A strip at the right is as high as the map is *at that time*. A strip at the top is as wide as the map is at that time.

Suppose first that each room pastes only once a week, and that the east room goes first. In the first week it pastes a strip 1 wide and 1 high. Then the west room pastes 0.5 high and 2 wide. In the second week the strip at the right is 1 wide and 1.5 high, and the strip at the top is 1.5 high and 3 wide.

![Figure 2. Pasting once a week, the right side first. The strips at the right have 2.5 square metres, the strips at the top have 5.5.](figs/02-en.svg)

Together this makes 8. But if the top goes first each time, the strips at the right get higher, 1.5 and 3, and the east room has 4.5 in place of 2.5. The two square metres between these numbers are the corners where a strip at the right and a strip at the top meet. Whoever comes second gets them.

| How often they paste | At the right, if first | At the right, if second | Disputed corners |
|---|---:|---:|---:|
| Once a week | 2.5 | 4.5 | 2 |
| Once a day | 3.194 | 3.480 | 0.286 |
| Once an hour | 3.327 | 3.339 | 0.012 |

The more often they paste, the smaller the corners. A corner is as wide as one step of the width and as high as one step of the height, and both steps shrink. If they paste $n$ times a week, there are $2n$ corners, each $\frac1n$ wide, and their heights add up to the 2 metres. So all of them together have $\frac2n$ square metres. In the end there is nothing left to quarrel about.

::: {.verse}
**From One Room to the Other**

| "Dear Sir, the map has grown by eight.
|     Of these I pasted six."
| "Dear Sir, I measured, and I state:
|     I also pasted six."
|
| The corner, two by two, was claimed
|     By both of them that night.
| Who shares it out in thinner strips
|     Soon has it out of sight.
:::

## The fair shares

So we let both rooms paste without a stop. In a short time $h$ the width grows by about $u'(t)\cdot h$, and the strip at the right is $v(t)$ high. All these strips together are an integral, and here $u'(t)=1$:

$$\int_0^2v(t)\,u'(t)\,dt=\int_0^2\Bigl(1+\frac{t^2}2\Bigr)dt=2+\frac86=\frac{10}3$$

At the top the height grows by $v'(t)=t$ metres a week, and the strip is $u(t)$ wide:

$$\int_0^2u(t)\,v'(t)\,dt=\int_0^2(1+t)\,t\,dt=2+\frac83=\frac{14}3$$

Both integrals come from the last tale, with one subtraction each. The sum is $\frac{24}3=8$, as it must be.

![Figure 3. Pasting without a stop. The corner of the map moves along the dark curve. The land under the curve was pasted at the right, the land above it at the top.](figs/03-en.svg)

The rule behind it is called **integration by parts**:

$$\int_a^bv\,u'\,dt+\int_a^bu\,v'\,dt=u(b)\,v(b)-u(a)\,v(a)$$

The strips at the right and the strips at the top are together the last rectangle minus the first one. We can also see this without paper and glue. The product rule of Chapter 7 says that $u\cdot v$ has the slope $u'v+uv'$. So $u\cdot v$ is an antiderivative of this sum, and tale 11.3 does the rest. This second reason is good for functions that go down or below 0 as well. There the strips are taken off again, or they count with a minus.

## The trade

What is this good for, if one is not a map? Look at the rule as at a contract. Two integrals have a sum that costs only one subtraction. If you know one of the two, you have the other one too. So you may give away a hard integral and take an easier one for it.

Oliver looked for a hard one: $\int_0^1x(1-x)^4\,dx$. He began to multiply out, and he did not enjoy it. Alice read the integrand as $u\cdot v'$. For $u$ she took $x$, because its slope is only 1. For $v'$ she took $(1-x)^4$, and this is the slope of $v=-\frac{(1-x)^5}5$. The last rectangle and the first one are both 0 here, because $v(1)=0$ and $u(0)=0$. So the two integrals add up to 0, and

$$\int_0^1x(1-x)^4\,dx=\int_0^1\frac{(1-x)^5}5\,dx=\frac1{5\cdot6}=\frac1{30}$$

The $x$ in front is gone, and what is left is a power. In the meantime Oliver had finished multiplying out: $\frac12-\frac43+\frac64-\frac45+\frac16$, and this is $\frac1{30}$ too.

![Figure 4. The trade. The land under the left curve and the land under the right curve are equal, one thirtieth each. The right one is easier to find.](figs/04-en.svg)

| Integral from 0 to 1 | Multiplied out | With the trade |
|---|---|---|
| $x(1-x)^4$ | 5 terms, the largest number is 6 | $\frac1{5\cdot6}=\frac1{30}$ |
| $x(1-x)^{40}$ | 41 terms, the largest number is 137,846,528,820 | $\frac1{41\cdot42}=\frac1{1722}$ |

But a contract may also be a bad one. If one takes $u=(1-x)^4$ and $v'=x$, one gets $\int_0^12x^2(1-x)^3\,dx$ in return. This is just as true, and it is worse than before, because the power of $x$ in front has grown. Before one signs, one asks: does $u$ get simpler if I take its slope? And do I know a function whose slope is $v'$?

## A strip in no time

One evening the head of the east room lost his patience. He bought a finished strip, 2 metres wide, and pasted it on in one go, exactly at the end of the first week. That time the map was $1+t$ metres high. It grew again from $1\cdot1$ to $3\cdot3$, by 8. The strips at the top were 1 wide in the first week and 3 wide in the second, so $1+3=4$ square metres. For the right side the rule asks for the slope of the width. Before the jump it is 0 and after it is 0, and so the integral gives 0. But $4+0$ is not 8.

The finished strip is missing, 2 metres wide and 2 metres high. It was pasted in no time, and an integral does not see what happens in no time, as Oliver's 25 in tale 11.2 has shown us. The rule needs a width and a height that have a slope at each place. If one of them jumps, the jump must be added by hand.

![Figure 5. At the end of the first week the width jumps from 1 to 3. The grey piece, 2 by 2, is in neither of the two integrals.](figs/05-en.svg)

## The road so far

![Figure 6. The growth of a product forks into two integrals, and they meet again in one subtraction. From there one road leads to the trade, and the other to the case where the rule fails.](figs/06-en.svg)

::: {.verse}
**The Contract**

| I have a sum I cannot do,
|     And you have one you can.
| The two together: last less first.
|     So listen to my plan.
|
| I give you mine and take from you
|     The one that's light to lift.
| And should the new one weigh still more,
|     I'd rather keep my gift.
:::

On Wednesday the clerk wrote no letter. He wrote a receipt. The east room gets $\frac{10}3$ square metres, the west room gets $\frac{14}3$, and nobody gets the corner, because there is none. He signed at the left, changed his hat, read everything once more with distrust, and signed at the right. Then he shook his own hand.

To celebrate the peace, there was to be tea in the west room, from three to four. He put the kettle on when the clock on the wall struck three. It struck four, and the water had only just begun to boil. How can an hour be over before the tea is ready?

## The mathematical secret

> **Integration by parts.** Let $u$ and $v$ be differentiable on $[a,b]$, and let $u'$ and $v'$ be integrable there. Then $\displaystyle\int_a^bu(t)\,v'(t)\,dt=\bigl[u(t)\,v(t)\bigr]_a^b-\int_a^bu'(t)\,v(t)\,dt$.

How to read the signs: $\bigl[u(t)v(t)\bigr]_a^b$ is $u(b)v(b)-u(a)v(a)$. The minus stands before the integral that one takes in the trade.

Why this is true: by the product rule, $u\cdot v$ is differentiable with the derivative $u'v+uv'$. The functions $u$ and $v$ are continuous, so they are integrable, and products and sums of integrable functions are integrable. We take this last fact from Chapter 10. So the second part of the fundamental theorem holds for $u\cdot v$: the integral of $u'v+uv'$ is $u(b)v(b)-u(a)v(a)$. The integral of a sum is the sum of the integrals, and we move one of them to the other side.

The picture with the map needs more: $u$ and $v$ must grow. The proof does not need this.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two integrals, one rectangle | The map with strips at the right and at the top | Write down the rule without a book |
| The corners vanish | Pasting by the week, by the day, by the hour | See why nothing is counted twice |
| The trade | A contract with yourself | Turn $x(1-x)^{40}$ into one power |
| A good $u$ gets simpler | The slope of $x$ is 1 | Choose what to give away |
| No jumps | A finished strip in one instant | Know when a piece is missing |

## Think about it

1. Find $\int_0^1x(1-x)^3\,dx$ with the trade.
2. Find $\int_1^2x(x-1)^5\,dx$. Be careful, one of the two rectangles is not 0.
3. Let $u$ and $v$ be 0 at $a$ and at $b$. What is $\int_a^bu\,v'\,dt+\int_a^bu'\,v\,dt$? What does this mean for a map that begins and ends without any paper?

::: {.answers}
**Answers.** 1. Take $u=x$ and $v=-\frac{(1-x)^4}4$. Both rectangles are 0, and there remains $\int_0^1\frac{(1-x)^4}4\,dx=\frac1{4\cdot5}=\frac1{20}$. 2. Take $u=x$ and $v=\frac{(x-1)^6}6$. The rectangles give $\frac26-0=\frac13$. From this comes off $\int_1^2\frac{(x-1)^6}6\,dx=\frac1{42}$. The result is $\frac{14}{42}-\frac1{42}=\frac{13}{42}$. 3. The sum is 0. All the paper that was pasted on, at the right or at the top, has been taken off again in the end.
:::

## History notes

**A rule from a book about steps.** Integration by parts is credited to Brook Taylor, an Englishman whose name is on a famous kind of series. His book *Methodus incrementorum directa et inversa* appeared in 1715. In it he also founded the calculus of finite differences, which works with steps of a fixed size, like a room that pastes once a week. In those years Taylor was secretary of the Royal Society in London.

*Source: J. J. O'Connor and E. F. Robertson, "Brook Taylor", MacTutor History of Mathematics, University of St Andrews.*

**The product rule in a manuscript.** The rule for the slope of a product stands in a manuscript that Gottfried Wilhelm Leibniz wrote in Paris on 21 November 1675. In the same manuscript he used the notation $\int f(x)\,dx$ for the first time. He printed the rules for powers, products and quotients in 1684. That paper contained no proofs, and Jacob Bernoulli called it an enigma rather than an explanation.

*Source: J. J. O'Connor and E. F. Robertson, "Gottfried Wilhelm von Leibniz", MacTutor History of Mathematics, University of St Andrews.*
