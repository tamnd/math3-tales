---
title: The Cat Who Never Moved
form: 2
quote: "The accused gave no statement. He washed one ear, and later the other."
by: "Minutes of the court, kept by the clerk"
---

The sausage had been the judge's lunch. At nine it lay on a plate on the window sill, and at noon there was only the plate. In the room there had been one person without a lawyer: Euclid. He sat on the mat before the stove, three metres from the window. Alice spoke for him. From nine to half past eleven she had done her homework at the table, with her back to him, and had listened. Euclid wears a bell, and as long as it is silent, his speed is $0$. She had written down the speed, page after page, and on each page there was the same number. At each instant it had been $0$. So he had stayed where he was.

"The first sentence is about instants," said the judge. "The second is about a morning. How do you get from one to the other?"

If the speed is $0$ at each single instant, can it still add up to three metres?

## A book full of noughts

Oliver found the question silly. Speed nought means staying where you are, he said, that's what the words mean. But the judge remembered a pancake. At the highest point its speed had been $0$, and it hadn't stayed up there. One instant without speed is no proof of rest. Why should many instants be one? Many times nothing is nothing, said Oliver. The judge asked him to count the instants of a morning. He got as far as a quarter past nine.

![Figure 1. The room of the court. From the mat to the window sill it is three metres.](figs/01-en.svg)

Alice tried it from the other end. Suppose he wasn't in the same place all the time. Then there are two times at which he was in two different places. Say that at ten he was on the mat, and at eleven on the window sill, three metres farther on. In one hour he has made three metres. So his mean speed was three metres an hour. And now comes the theorem of the lake road, the mean value theorem: at some instant between ten and eleven his speed was exactly equal to the mean. At that instant it was three metres an hour, and not $0$. But the book says $0$ for each instant. So this can't have happened, and it can't have happened with any other two times or places either, because two different places always give a mean speed that isn't $0$.

![Figure 2. Suppose he was in two places. Then the chord isn't level, and somewhere a tangent has the same slope as the chord. In the book no such slope occurs.](figs/02-en.svg)

Let $f(t)$ say how many metres he has gone from the mat towards the window at the time $t$. (For the steps to the side one does the same once more.) Then it looks like this. For any two times $x<y$ there is a $c$ between them with

$$f(y)-f(x)=f'(c)\,(y-x)=0\cdot(y-x)=0.$$

So $f(x)=f(y)$. **If the derivative is $0$ everywhere on an interval, the function is constant there.** It sounds like nothing at all. But the derivative looks at one instant at a time, and the sentence speaks about a whole morning. Our bridge between the two is the mean value theorem.

## The witness with the broom

The judge was satisfied with the sentence and not with the cat. She called two witnesses. The clerk had stepped over Euclid on the mat at ten o'clock. The woman with the broom had swept under his tail at eleven, and that was on the window sill.

Now there was a proof that he hadn't moved, and there were two people who had seen him in two places. Oliver looked from one to the other. The judge didn't. "Your proof needs each instant between ten and eleven," she said. "Count the pages."

There was a page for each quarter of an hour. The one from a quarter past ten to half past ten was missing. It was empty, and it was in Oliver's coat. He had needed paper for his defence against the fine. So Alice had torn out a page and had gone out into the corridor with him to hold the ink. When she came back, the bell was silent, and she wrote down noughts again without turning round.

| Time | 9:00 to 10:15 | 10:15 to 10:30 | 10:30 to 11:30 |
|---|---|---|---|
| Speed in the book | 0 | page missing | 0 |
| Place | on the mat | nobody knows | on the window sill |
| Distance from the mat | 0 m | ? | 3 m |

![Figure 3. The distance from the mat. On each of the two pieces the slope is 0, and on each of them the distance is constant. But they are two different constants.](figs/03-en.svg)

So the book was right at each instant that it had, and still the cat was somewhere else in the end. (By noon he was on the mat again, but then the book was already closed.) The proof needs the whole way from $x$ to $y$, without a hole. The times must form **one interval in one piece**. The function $\frac x{|x|}$ is the same case without a cat. For $-5$ it is $\frac{-5}5=-1$, and for $3$ it is $\frac33=1$. So it is $-1$ for all negative $x$ and $1$ for all positive $x$. It has the slope $0$ wherever it is defined, and it isn't constant. At $0$ it is missing.

::: {.verse}
**The Book of Noughts**

| At every instant nought, and nought,
| She wrote it line by line.
| He hasn't moved at all, we thought,
| From nine to half past nine.
|
| But take one single page away,
| And there's a hole to use.
| A cat may go a long, long way
| Through pages that you lose.
:::

## Same speed, same gap

The rule has a brother. Two sledges start on the same road, one $200$ metres ahead of the other, and at each instant they have the same speed. Sometimes both are slow and sometimes both are quick. The gap between them then changes at the speed $0$ at each instant, so it is constant. It is $200$ metres when they start and $200$ metres when they stop.

**If two functions have the same derivative on an interval, their difference is constant.** So the speed doesn't tell us the place, but it tells us everything except for one number. Who knows that a slope is $3x^2$ everywhere knows a function with this slope, $x^3$, and all the others are $x^3$ moved up or down. If he also knows that at $1$ the height is $2$, then he knows it all: it is $x^3+1$. Chapter 11 lives on this.

![Figure 4. On the left two sledges with the same speed at each instant. On the right some curves with the slope 3x². Only one of them has the height 2 at the place 1.](figs/04-en.svg)

## Plus is up, minus is down

What works with $0$ works with a sign as well. If the slope is above $0$ at each place of an interval, then the function climbs there: for $x<y$ the difference $f(y)-f(x)=f'(c)(y-x)$ is a positive number times a positive number. If the slope is below $0$ everywhere, it falls. So the judge doesn't need a hundred points to know a curve. She needs the signs. Take $f(x)=\frac13x^3-x^2-3x$. Its slope is $x^2-2x-3=(x+1)(x-3)$. It is $0$ at $-1$ and at $3$. One test in each of the three pieces is enough, because on its way from plus to minus the slope would have to go through $0$.

| Piece | left of $-1$ | between $-1$ and $3$ | right of $3$ |
|---|---|---|---|
| Test | $f'(-2)=5$ | $f'(0)=-3$ | $f'(4)=5$ |
| Sign of the slope | + | − | + |
| The curve | climbs | falls | climbs |

![Figure 5. The curve and, below it, the sign of its slope. Up and then down makes a top, down and then up makes a bottom.](figs/05-en.svg)

At $-1$ it goes from climbing to falling. So there is a local maximum, with the height $\frac53$. At $3$ it goes from falling to climbing, and there is a local minimum, with the height $-9$. This is the **first derivative test**. It settles what Fermat's rule left open: a level place with a change from $+$ to $-$ is a top, from $-$ to $+$ a bottom, and with the same sign on both sides it is neither.

The curve $x^3$ is such a case. Its slope $3x^2$ is $0$ at $0$, and yet the curve climbs all the time. Who climbs without a rest may still have level ground under his feet for an instant. So from "it climbs" follows only that the slope is nowhere below $0$. And the plus is needed on a whole piece. A plus at one single place doesn't even promise that the curve climbs on some small piece around it. (The last tale of this chapter has a puzzle about that.)

## What the signs are good for

A bank pays one crown of interest for a hundred crowns each year, and the interest stays in the bank and earns interest too. What becomes of the money in a hundred years? Oliver guessed that it doubles, since a hundred hundredths are one whole. It is at least that. For $x>-1$ and each whole number $n\ge1$

$$(1+x)^n\ge1+nx.$$

To see why, look at the gap $g(x)=(1+x)^n-1-nx$. By Chapter 7 its slope is $n(1+x)^{n-1}-n=n\big((1+x)^{n-1}-1\big)$. If $x$ is positive, $1+x$ is more than $1$, its powers aren't less than $1$, and the slope isn't below $0$. If $x$ lies between $-1$ and $0$, then $1+x$ lies between $0$ and $1$, its powers aren't more than $1$, and the slope isn't above $0$. So the gap never climbs before $0$ and never falls after it. At $0$ it is $0$, and that is its lowest value. This is **Bernoulli's inequality**. For $x=0.01$ and $n=100$ it says "at least double". The calculator says $2.7048$ times.

A limit for the speed is good for something too. A cat does eight metres a second at most, let us say. Then after five seconds he is at most $40$ metres away, wherever he went, because his mean speed was the speed of some instant. The judge calculated with it how far away Euclid could have been during the missing quarter of an hour. In $900$ seconds he makes $7200$ metres, so he could have gone to a place $3.6$ kilometres off and back again.

![Figure 6. A cat that never runs faster than eight metres a second. After five seconds he is somewhere between 40 metres on the left and 40 metres on the right.](figs/06-en.svg)

## The road so far

![Figure 7. From the noughts in the book to the limit for a cat.](figs/07-en.svg)

So there were a great many sausages that he could have reached. The judge gave her sentence standing. It was proved that Euclid had moved, some time between a quarter past ten and half past ten. It wasn't proved that he had eaten. Euclid opened one eye. Then he went on not moving, and Alice began a new page.

::: {.verse}
**What the Slope Knows**

| A slope that's plus along the way
| Will take you up the hill.
| A slope that's nought the livelong day
| Will keep you standing still.
|
| From plus to minus, there's a crest,
| From minus up, a dale.
| And if one piece is lost, the rest
| Can tell but half the tale.
:::

Eighteen on the lake road, noughts on the mat: whatever is measured at the instants decides about the whole. Oliver still had one hope. He thought that a speed might leave something out. If somebody drives at five and later at eighteen, must he have been driving at twelve in between?

## The mathematical secret

> **Slope 0.** Let $f$ be continuous on an interval $I$, and let $f'(x)=0$ at each inner point of $I$. Then $f$ is constant on $I$.
>
> **Equal slopes.** If $f'=g'$ on an interval, then $f-g$ is constant there.
>
> **The sign.** Let $f$ be continuous on an interval $I$ and differentiable inside. If $f'>0$ inside, then $f$ is strictly increasing on $I$. If $f'\ge0$ inside, then $f$ is increasing, which means that $x<y$ gives $f(x)\le f(y)$. With $<$ and $\le$ it is decreasing in the same way. If $f$ is increasing, then $f'\ge0$ inside, and more doesn't follow.
>
> **The first derivative test.** Let $f$ be continuous on an open interval around $c$ and differentiable there, except perhaps at $c$ itself. If $f'$ changes at $c$ from $+$ to $-$, then $f$ has a local maximum at $c$. If it changes from $-$ to $+$, then $f$ has a local minimum at $c$.
>
> **A bound.** If $|f'|\le M$ inside $I$, then $|f(x)-f(y)|\le M\,|x-y|$ for all $x$ and $y$ in $I$.

An interval is a piece of the line without a hole, and its inner points are those that aren't ends. "Strictly" means that $f(x)<f(y)$, so the curve is never level for a while.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Slope $0$ everywhere, so constant | The book full of noughts | Get from instants to a whole morning |
| One interval, in one piece | The page in Oliver's coat | See through a false proof |
| Same slope, constant gap | Two sledges, always 200 metres apart | Find a function from its slope and one value |
| Plus is up, minus is down | Three pieces and three tests | Draw a curve with few points, find tops and bottoms |
| A limit for the slope | A cat for five seconds | Know how far something can have got |

## Think about it

1. Show that $x^3+x$ is strictly increasing on the whole line.
2. Where does $x^3-12x$ climb, where does it fall, and where are its local extrema?
3. The slope of $f$ is $2x+1$ everywhere, and $f(0)=3$. Which function is it?

::: {.answers}
**Answers.** 1. The slope is $3x^2+1$, and it is at least $1$ everywhere. So it is above $0$ on the whole line, which is one interval. 2. The slope $3x^2-12$ is $0$ at $-2$ and at $2$. It is positive to the left of $-2$ and to the right of $2$, and negative between them. So there is a local maximum at $-2$ with the height $16$ and a local minimum at $2$ with the height $-16$. 3. One function with this slope is $x^2+x$. All others differ from it by a constant, and the height at $0$ must be $3$. So it is $x^2+x+3$.
:::

## History notes

**The arrow that never moves.** Zeno of Elea argued in the fifth century before our era that a flying arrow is at rest: at any instant it fills a place exactly as long as itself, and so it isn't moving. Aristotle tells this in his "Physics" and calls it false, because time isn't made of instants. The tale gives a second answer. If the speed of the arrow were $0$ at each instant, Zeno would be right, and it would never arrive. But filling a place at an instant isn't the same as having the speed $0$ then. The speed is the limit of distances divided by times, and for the arrow this limit isn't $0$.

*Source: Aristotle, "Physics", Book VI, Chapter 9.*

**Stones without a witness.** On a dry lake in Death Valley in California there are heavy stones with long tracks behind them, and scientists had discussed since the 1940s how they moved. In December 2013 Richard Norris and his colleagues saw it. Thin sheets of floating ice, pushed by a light wind, drove more than sixty stones over the wet ground in one day, at two to five metres a minute. Some of the stones carried a receiver that noted their place. These stones moved for up to sixteen minutes at a time, and so the authors think that a visitor is likely to miss it.

*Source: R. D. Norris and others, "Sliding Rocks on Racetrack Playa, Death Valley National Park", PLOS ONE 9 (2014), e105948.*
