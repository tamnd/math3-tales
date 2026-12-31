---
title: Up and Back Again
form: 2
quote: "Seven went up, and six came down. I don't look at the ceiling any more."
by: "The cook, after the pancake Sunday"
---

The first pancake was for practice. It is still on the ceiling. With the second one Oliver threw more carefully. It left the pan, turned over once in the air, and landed in the pan again with its brown side up. He was so proud of it that he made a claim: from the pan to the pan, the whole second long, it had been on its way and had never stood still. Alice, who was waiting with a plate, said that it had stood still once. "Then it would still be up there," said Oliver, and pointed at the ceiling with his fork.

Can something be on its way the whole time and stand still all the same?

## The instant at the top

Once a pancake is in the air, only the earth pulls at it. (The air brakes it so little that we leave that out.) It leaves the pan at $5$ metres a second. The earth makes it slower, by $1$ metre a second in each tenth of a second. We measure the height $h$ from the pan. After $t$ seconds it is $h(t)=5t-5t^2$ metres. The speed is the derivative, $h'(t)=5-10t$. It counts upward, so a pancake that is coming down has a speed below $0$.

| Time in seconds | 0 | 0.2 | 0.4 | 0.5 | 0.6 | 0.8 | 1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Height in metres | 0 | 0.80 | 1.20 | **1.25** | 1.20 | 0.80 | 0 |
| Speed in metres a second | 5 | 3 | 1 | **0** | −1 | −3 | −5 |

![Figure 1. The pancake and its speed at seven instants. The arrows get shorter up to the top, and then they turn round.](figs/01-en.svg)

At $0.5$ the speed is $0$. So Alice is right. But Oliver isn't quite wrong either, because standing still at an instant isn't the same as staying. An instant has no length. A tenth of a second before the top the pancake was five centimetres lower, and a tenth of a second after it as well. It didn't rest up there for any time at all. It only had, once, the speed $0$, and it needed that to get from going up to coming down.

::: {.verse}
**The Pancake's Excuse**

| "I never stopped," the pancake said,
| "I flew the whole way through.
| I climbed the air above your head
| And then came back to you."
|
| And yet, dear cake, when you were high
| And up turned into down,
| Your speed was nought as that went by,
| Not long enough to brown.
:::

## Nobody saw the cat

With the pancake we had a formula, and with a formula anybody can find the instant. The third pancake had an admirer. Euclid sat on the kitchen table, exactly one metre above the floor, when it flew past, and he jumped after it into the curtain. What went on in the folds nobody saw. There was some scratching. After four seconds he stepped out of the curtain and sat on the table again, exactly one metre above the floor, and looked as if he had never been away.

Was there an instant at which his height stood still, neither rising nor falling? We have no formula, only the two ends. But that is enough. Look for the highest place of his trip.

There is one, because the height of a cat has no jumps and the four seconds include their beginning and their end. That is the extreme value theorem of Chapter 6. Now there are three cases:

- **He was higher than the table at some time.** Then the highest place is above one metre. At the start and at the end he was at one metre, so the highest place lies between them. It is a top with steps on both sides, and Fermat's rule from the last tale says: slope $0$.
- **He was never higher, but he was lower at some time.** Then we take the lowest place. It isn't at an end either, and it also has the slope $0$.
- **Neither of the two.** Then he was at one metre the whole time, and the height stood still at each instant.

There is no fourth case. In each of the three the slope is $0$ somewhere between the ends.

![Figure 2. Three trips from one metre back to one metre. In each one there is a level place between the ends.](figs/02-en.svg)

Nothing in this knew that it was about a cat. For the function $f$ on the time from $a$ to $b$ we used three things. It has no jump, it has a slope at each inner place, and $f(a)=f(b)$. Then there is a $c$ between $a$ and $b$ with $f'(c)=0$. This is **Rolle's theorem**.

## What it doesn't say

Alice wanted to see the theorem at work. A second look at the cat was not to be had, so she made up a trip that would fit, with a formula for the height: $f(t)=1+\frac15t(t-2.6)(t-4)$ metres. At $t=0$ and at $t=4$ one factor is $0$, and so the height is $1$ at both ends.

| Seconds | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Height of the cat in metres | 1 | 1.96 | 1.48 | 0.76 | 1 |

On this trip he climbs, slides down past the edge of the table, and climbs up again. Multiplied out, the height is $1+\frac15(t^3-6.6t^2+10.4t)$. So the slope is $\frac15(3t^2-13.2t+10.4)$, and it is $0$ twice, after about $1.03$ and after about $3.37$ seconds. The theorem had promised at least one instant. It doesn't say how many there are, and it doesn't say where.

![Figure 3. A trip that Alice made up. Two instants have the slope 0, one at the top and one at the lowest place.](figs/03-en.svg)

It doesn't work backwards either. A cart that stops at a red light and then goes on has the speed $0$ for a while, and yet it never comes back to where it was. A level place is no proof that anybody has returned.

## The ball and the clock

Rolle's theorem has three conditions, and it needs each of them. Oliver looked for things that break one.

He threw a rubber ball at the floor, at four metres a second, and caught it at the height at which it had left his hand. On the way down it only got faster, from $4$ to $6$ metres a second. We count speed upward, so these are the numbers $-4$ to $-6$. On the way up it got slower, from $6$ to $4$. The speed is never $0$ in between. At the floor itself it turns from $-6$ to $6$ at a stroke, and there it has no speed at all: the height has a sharp corner. So the condition "a slope at each inner place" is broken. One place without a slope is enough.

The clock in the station shows the hours since midnight, and its number climbs evenly, one in each hour. At midnight it falls from nearly $24$ to $0$. So it shows the same number at the beginning and at the end of the day, and in between it is never level. What it has instead is a jump.

![Figure 4. The ball comes back to its height and is never level. The clock comes back to its number and is never level. The empty circle at 24 is a number that the clock never shows, the filled dot below it is the one that it does show.](figs/04-en.svg)

| | Same height at both ends | No jump | A slope at each inner place | An inner place with slope 0 |
|---|---|---|---|---|
| Pancake 2 | yes | yes | yes | yes, one |
| Cat | yes | yes | yes | yes, two |
| Ball | yes | yes | **no** | no |
| Clock | yes | **no** | yes | no |
| Pancake 1 | **no** | yes | yes | nothing is promised |

In the last row the time stops just before the ceiling. Up there it was still going up at every instant.

## Counting without finding

What is the theorem good for, if it never says where? It can say that something is missing. Oliver wanted a number that together with its own fifth power makes $1$, so $x^5+x=1$. He knows no formula for it. Let $f(x)=x^5+x-1$. At $0$ it is $-1$ and at $1$ it is $1$. It has no jumps, so in between it is $0$ somewhere. That was the intermediate value theorem of Chapter 6. A calculator finds the place at about $0.7549$.

But is this the only number? Must he look among the negative ones too, and beyond a million? Suppose there were two. Then the curve would be at the height $0$ at both of them, and somewhere between them it would be level. But its slope is $f'(x)=5x^4+1$. A fourth power is never negative, so the slope is at least $1$ everywhere. There's no level place, so there aren't two such numbers. Oliver can stop looking.

![Figure 5. On the left the curve that is never level, and so it meets the height 0 once. On the right a curve that meets it three times and has a level place between each two of its meetings.](figs/05-en.svg)

The same thing holds for each curve that has a slope everywhere: between two places where it is $0$ there's a place where its slope is $0$. A curve with three zeros has at least two level places. A computer that searches for the solutions of an equation can use this: once it knows how many solutions there are at most, it knows when it may stop.

## The road so far

![Figure 6. From the pancake to the number that Oliver need not look for.](figs/06-en.svg)

At a quarter to four the first pancake came back too. It let go of the ceiling, turned over once, and landed in the pan. Rolle's theorem isn't responsible for it, because it had been stopped up there with a slap. But this time Oliver admitted without any argument that it had stood still on the way.

::: {.verse}
**What Rolle Wants**

| Begin and end at equal height,
| And on the way don't leap,
| And turn no corner sharp and tight
| Wherever you may creep.
|
| Then somewhere in between, he'll swear,
| It's level as a floor.
| But if you ask him, "Tell me where!"
| He shrugs. There may be more.
:::

And if the end isn't as high as the beginning? Then no place needs to be level. Yet the two ends must still say something about the slopes between them. On Monday morning there was a letter for Oliver beside the last pancake. Two stamps were on it, nine kilometres apart, and it was about something that nobody had seen.

## The mathematical secret

> **Rolle's theorem.** Let $f$ be continuous on $[a,b]$ and differentiable in $(a,b)$, with $a<b$ and $f(a)=f(b)$. Then there is a $c$ in $(a,b)$ with $f'(c)=0$.
>
> **Counting zeros.** Let $f$ be differentiable on an interval. Between two different zeros of $f$ there is a zero of $f'$. If $f'$ has no zero, then $f$ has at most one. If $f$ has $n$ zeros, then $f'$ has at least $n-1$.

Continuous means without a jump, and differentiable means with a slope. The square brackets ask for no jump at the ends either. The round ones ask for a slope only inside, because at the ends nobody needs one. The theorem gives one $c$ at least, and there can be more.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Speed $0$ at an instant | The pancake at the top | To know that turning round isn't staying |
| Rolle's theorem | The cat comes back to the height of the table | Get a level place from two equal ends |
| Highest or lowest place, then Fermat | One of them isn't at the ends | Understand why it always works |
| The conditions | The ball's corner, the clock's fall | Know when nothing is promised |
| No level place, so at most one zero | Oliver stops looking | Count solutions without finding them |

## Think about it

1. The curve $f(x)=x^2-6x+5$ is $0$ at $1$ and at $5$. Where is the level place that Rolle's theorem promises?
2. How many real solutions has the equation $x^3+2x+3=0$?
3. The curve $|x|$ has the height $1$ at $-1$ and at $1$. Where is it level?

::: {.answers}
**Answers.** 1. The slope is $2x-6$, and it is $0$ at $3$. Here the place lies exactly in the middle, but the theorem doesn't promise that. 2. Exactly one. The slope $3x^2+2$ is never $0$, so there is at most one, and $-1$ is one, since $-1-2+3=0$. 3. Nowhere. On the left the slope is $-1$, on the right $1$, and at $0$ there is none. The condition that the curve has a slope at each inner place is broken at $0$.
:::

## History notes

**A theorem by somebody who distrusted the calculus.** Michel Rolle published his theorem in 1691, in a work that proved his method of cascades for solving equations. He made a second equation out of the first, and a third out of the second, and the solutions of each equation are kept apart by those of the next one. Today we call the second equation the derivative. He called the new calculus of the infinitely small a collection of ingenious fallacies, and he believed that it could lead to errors. The theorem has changed sides since then. Most textbooks of the calculus prove the mean value theorem with it, and it still counts solutions as it did for him.

*Source: J. J. O'Connor and E. F. Robertson, "Michel Rolle", MacTutor History of Mathematics Archive.*
