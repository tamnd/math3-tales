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

The head of the east room had reckoned like this: I made it 2 metres wider, and it is 3 metres high, so $2\cdot3=6$ is mine. The head of the west room had made it 2 metres higher, and it is 3 metres wide, and he got 6 as well. Both multiplications are right, but as shares they cannot both be true, because the square at the upper right corner, 2 metres by 2, is in both of them. Counted once, it gives $6+6-4=8$.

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

The more often they paste, the smaller the corners. A corner is as wide as one step of the width and as high as one step of the height, and both steps shrink. If they paste $n$ times a week, there are $2n$ corners after two weeks, and each is $\frac1n$ wide. Push them all under each other: they make one narrow column, $\frac1n$ wide and 2 metres high, because the map has grown by 2 metres in height. So all corners together have $\frac2n$ square metres. For 7 times a week this is the 0.286 of the table, and for larger $n$ it goes to 0.

::: {.verse}
**From One Room to the Other**

| "Dear Sir, the map has grown by eight.
|     And six of these are mine."
| "Dear Sir, I measured, and I state:
|     My share is six. Please sign."
|
| The corner, two by two, is there
|     In either letter's sum.
| Whoever pastes in thinner strips
|     Sees smaller corners come.
:::

## The fair shares

So we let both rooms paste without a stop. In a short time $h$ the width grows by about $u'(t)\cdot h$, and the strip at the right is $v(t)$ high. All these strips together are an integral, and here $u'(t)=1$:

$$\int_0^2v(t)\,u'(t)\,dt=\int_0^2\Bigl(1+\frac{t^2}2\Bigr)dt=2+\frac86=\frac{10}3$$

At the top the height grows by $v'(t)=t$ metres a week, and the strip is $u(t)$ wide:

$$\int_0^2u(t)\,v'(t)\,dt=\int_0^2(1+t)\,t\,dt=2+\frac83=\frac{14}3$$

Both integrals come from the last tale, with one subtraction each. The sum is $\frac{24}3=8$, as it must be.

The next picture shows the whole at once. The upper right corner of the map starts at the point (1, 1) and ends at (3, 3). After one week the map is 2 wide and 1.5 high, and this is the black dot. A strip at the right reaches from the bottom up to the corner of that moment, so it lies below the curve. A strip at the top lies above it.

![Figure 3. Pasting without a stop. The corner of the map moves along the dark curve. The land under the curve was pasted at the right, the land above it at the top.](figs/03-en.svg)

The rule behind it is called **integration by parts**:

$$\int_a^bv\,u'\,dt+\int_a^bu\,v'\,dt=u(b)\,v(b)-u(a)\,v(a)$$

The strips at the right and the strips at the top are together the last rectangle minus the first one. We can also see this without paper and glue. The product rule of Chapter 7 says that a product $u\cdot v$ has the slope $u'v+uv'$. So $u\cdot v$ is an antiderivative of this sum, and by tale 11.3 the integral is its last value minus its first. This second reason also holds for functions that go down or below 0. There the strips are taken off again, or they count with a minus.

## The trade

Until now $u$ was a width and $v$ was a height. But the product rule does not ask what $u$ and $v$ measure. Any two functions with slopes may take their places, and we may choose them. That makes the rule useful far away from maps. The sum of the two integrals costs only one subtraction, so if you know one of them, you have the other one too. You may give away a hard integral and take an easier one for it.

Oliver looked for a hard one: $\int_0^1x(1-x)^4\,dx$. He began to multiply out, and he did not enjoy it. Alice looked at the two factors under the integral sign and read them as $u\cdot v'$. For $u$ she took $x$, because its slope is only 1. For $v'$ she took $(1-x)^4$. Now she needed a function $v$ with this slope.

Her first try was $(1-x)^5$. By the chain rule its slope is $5(1-x)^4\cdot(-1)$, where the $-1$ is the slope of $1-x$. That is $-5$ times what she wanted, so she divided by $-5$: the slope of $v=-\frac{(1-x)^5}5$ is exactly $(1-x)^4$.

The last rectangle $u(1)v(1)$ and the first one $u(0)v(0)$ are both 0 here, because $v(1)=0$ and $u(0)=0$. So the two integrals add up to 0. The second one is the integral of $u'v=v$, and it moves to the other side with a changed sign:

$$\int_0^1x(1-x)^4\,dx=\int_0^1\frac{(1-x)^5}5\,dx$$

The $x$ in front is gone, and what is left is a power. The same trick once more: $-\frac{(1-x)^6}{30}$ has the slope $\frac{(1-x)^5}5$. At 1 it is 0, and at 0 it is $-\frac1{30}$. The last value minus the first gives

$$0-\Bigl(-\frac1{30}\Bigr)=\frac1{30}$$

In the meantime Oliver had finished multiplying out: $\frac12-\frac43+\frac64-\frac45+\frac16$, and this is $\frac1{30}$ too.

![Figure 4. The trade. The land under the left curve and the land under the right curve are equal, one thirtieth each. The right one is easier to find.](figs/04-en.svg)

| Integral from 0 to 1 | Multiplied out | With the trade |
|---|---|---|
| $x(1-x)^4$ | 5 terms, the largest number is 6 | $\frac1{5\cdot6}=\frac1{30}$ |
| $x(1-x)^{40}$ | 41 terms, the largest number is 137,846,528,820 | $\frac1{41\cdot42}=\frac1{1722}$ |

A trade may also be a bad one. If one takes $u=(1-x)^4$ and $v'=x$, one gets $\int_0^12x^2(1-x)^3\,dx$ in return. This is just as true, and it is worse than before, because the power of $x$ in front has grown. Before the trade one asks: does $u$ get simpler if I take its slope? And do I know a function whose slope is $v'$?

## A strip in no time

For the next map they took the old one off the wall and began again with a sheet of 1 by 1 metre. This time the height was $1+t$ metres. But the head of the east room had no patience. He bought a finished strip, 2 metres wide, and pasted it on in one go, exactly at the end of the first week. So this map too grew from $1\cdot1$ to $3\cdot3$, by 8. The strips at the top were 1 wide in the first week and 3 wide in the second, so $1+3=4$ square metres. For the right side the rule asks for the slope of the width. Before the jump it is 0 and after it is 0, and so the integral gives 0. But $4+0$ is not 8.

The finished strip is missing, 2 metres wide and 2 metres high. It was pasted in no time, and an integral does not see what happens in no time, as Oliver's 25 in tale 11.2 has shown us. The rule needs a width and a height that have a slope at each place. If one of them jumps, the jump must be added by hand.

![Figure 5. At the end of the first week the width jumps from 1 to 3. The grey piece, 2 by 2, is in neither of the two integrals.](figs/05-en.svg)

## The road so far

![Figure 6. The growth of a product forks into two integrals, and they meet again in one subtraction. From there one road leads to the trade, and the other to the case where the rule fails.](figs/06-en.svg)

::: {.verse}
**The Trade**

| I have a sum I cannot do,
|     And you have one you can.
| The two together: last less first.
|     So listen to my plan.
|
| I give you mine and take from you
|     The light one for my sack.
| And if it weighs still more than mine,
|     We trade the two right back.
:::

On Wednesday the clerk wrote no letter. He wrote a receipt. The east room gets $\frac{10}3$ square metres, the west room gets $\frac{14}3$, and there is no corner left to share. He signed at the left, changed his hat, read everything once more with distrust, and signed at the right. Then he shook his own hand.

To celebrate the peace, there was to be tea in the west room, from three to four. He put the kettle on when the clock on the wall struck three. It struck four, and the water had only just begun to boil. Professor Abel took out his pocket watch and shook his head.

## The mathematical secret

> **Integration by parts.** Let $u$ and $v$ be differentiable on $[a,b]$, and let $u'$ and $v'$ be integrable there. Then $\displaystyle\int_a^bu(t)\,v'(t)\,dt=\bigl[u(t)\,v(t)\bigr]_a^b-\int_a^bu'(t)\,v(t)\,dt$.

How to read the signs: $\bigl[u(t)v(t)\bigr]_a^b$ is $u(b)v(b)-u(a)v(a)$. The minus stands before the integral that one takes in the trade. Schoolbooks write for short $\int u\,dv=uv-\int v\,du$. There $dv$ stands for $v'(t)\,dt$ and $du$ for $u'(t)\,dt$.

Why this is true: by the product rule, $u\cdot v$ is differentiable with the derivative $u'v+uv'$. The functions $u$ and $v$ are continuous, so they are integrable. Sums of integrable functions are integrable by tale 10.5. Products are too: a product can jump only where one of its factors jumps, and by the criterion of Lebesgue in tale 10.8 this does no harm. That criterion was taken on trust there, and we do the same here. So the second part of the fundamental theorem holds for $u\cdot v$: the integral of $u'v+uv'$ is $u(b)v(b)-u(a)v(a)$. The integral of a sum is the sum of the integrals, and we move one of them to the other side.

The picture with the map needs more: $u$ and $v$ must grow. The proof does not need this.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two integrals, one rectangle | The map with strips at the right and at the top | Write down the rule without a book |
| The corners vanish | Pasting by the week, by the day, by the hour | See why nothing is counted twice |
| The trade | Give a hard one, take an easy one | Turn $x(1-x)^{40}$ into one power |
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

**The product rule in a manuscript.** The rule for the slope of a product stands in a manuscript that Gottfried Wilhelm Leibniz wrote in Paris on 21 November 1675. Ten days earlier he had put $dx$ behind the long S, as a note of tale 11.5 tells. He printed the rules for powers, products and quotients in 1684. That paper contained no proofs, and Jacob Bernoulli called it an enigma rather than an explanation.

*Source: J. J. O'Connor and E. F. Robertson, "Gottfried Wilhelm von Leibniz", MacTutor History of Mathematics, University of St Andrews.*
