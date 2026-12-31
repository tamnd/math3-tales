---
title: The Speed Leaves Out Nothing Either
form: 2
quote: "I have been driving past that board for forty years. I always looked the other way."
by: "The postman, asked about the old law"
---

The law about the twelve was older than the judge, and in all its years nobody had ever paid. It stood on a board by the lake road. Who drives at exactly twelve kilometres an hour, it said, pays one crown. It didn't say "at more than twelve" or "at less than twelve". Exactly. Oliver liked it at once, for here was a law that one could keep without any trouble. At the mill he had been driving at five, and six minutes later, on the bridge, at eighteen. He admitted both. Twelve he had simply left out.

Can a speed get from five to eighteen without being at twelve on the way?

![Figure 1. Five at the mill, eighteen on the bridge. Between the two stands the board.](figs/01-en.svg)

## Like a lamp

Oliver had a comparison ready. A lamp is off, and then it is on. In between there is nothing, no quarter of a light and no half of one. Why shouldn't a speed do the same? The pony had made a leap, he said, and the leap had gone from five to eighteen.

Alice shook her head. A sledge itself can't go from the mill to the bridge without coming past the board, because its place changes without jumps. That is the intermediate value theorem: a continuous function leaves out no value between two of its values. So the speed can't leave out twelve either.

"Is the speed continuous?" asked the judge. "Who has promised you that?"

Alice looked it up. Where a distance has a speed, the distance itself is continuous. That was all she found. About the speed there was not a word. So her reason didn't hold, or not yet, and the judge went to look for another one.

## The sledge that does nothing but twelve

Since nobody had seen Oliver at twelve, the judge thought of somebody who does nothing else. A second sledge comes past the mill together with him, and it drives at exactly twelve all the time. Now watch the gap between the two. If Oliver got quicker evenly, this is how far he was ahead of it. A minus means behind.

| Minute | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Oliver's speed (km/h) | 5 | 7.2 | 9.3 | 11.5 | 13.7 | 15.8 | 18 |
| Metres ahead | 0 | −98.6 | −161.1 | −187.5 | −177.8 | −131.9 | −50 |

![Figure 2. Above, Oliver's speed. Below, the gap to the sledge that drives at twelve. The gap is lowest at the instant at which he drives at twelve himself.](figs/02-en.svg)

Perhaps he didn't get quicker evenly at all. That doesn't matter, because the judge needs only the two ends. At the mill he drives at five and the other one at twelve. So he falls back, and a moment after the mill the number in the second row is below $0$. On the bridge he drives at eighteen and the other one at twelve. So he is catching up, and a moment before the bridge the gap was lower than on the bridge.

The gap changes without jumps, and so it has a lowest value somewhere in these six minutes. (This is the extreme value theorem of Chapter 6. We take it on trust here too.) The lowest value isn't at the start, and it isn't at the end. So it is somewhere in between, at an inner instant. And at a lowest place inside the slope is $0$. That was Fermat's rule, from the first tale of this chapter. The slope of the gap is the speed of Oliver minus the speed of the other one. At this instant the gap is neither growing nor shrinking, so both sledges have the same speed. The other one drives at twelve. So Oliver does too.

In symbols, $f(t)$ is the distance, $f'(t)$ the speed, and $k$ a number between $f'(a)$ and $f'(b)$. The gap is

$$g(t)=f(t)-k\,t,\qquad g'(t)=f'(t)-k.$$

At one end $g'$ is negative and at the other end positive. So $g$ has its lowest value inside, or its highest value if the quick end comes first, and there $f'(c)=k$. This is **Darboux's theorem**: if a function has a derivative at each place from $a$ to $b$, then the derivative takes each value between $f'(a)$ and $f'(b)$. For Oliver these are $7$, $12$ and $17.9$, and all the others too. About $20$ the theorem is silent. It says nothing about where the place is, or whether there is more than one.

::: {.verse}
**Beside the Even Sleigh**

| At five he fell behind the sleigh,
| At eighteen he drew near.
| The other sleigh kept twelve all day,
| And that will make it clear.
|
| One moment he was most behind,
| And when that moment came
| The gap stood still, and so we find
| Their speeds were just the same.
:::

And the leap of the pony? Suppose that the speed really went from five to eighteen in one instant. Then the graph of the distance has a corner there, with the slope of five on the left and that of eighteen on the right, and a corner has no slope at all. The theorem asks for a speed at each instant. "At that instant, then, you had no speed at all," said the judge. "Would you like to say that in court?" Oliver thought about it and withdrew the leap.

![Figure 3. A speed that jumps would need a distance with a corner. At the corner there is no speed.](figs/03-en.svg)

## The needle that doesn't come to rest

Was it worth the trouble? Imagine a dial on the sledge, with a needle that shows the speed. Surely such a needle moves little by little, and then Alice's short reason would do. She wanted to see a needle that doesn't come to rest, and there is one. It belongs to a path with waves. The sine is a wave: it goes up and down between $-1$ and $1$ for ever, and that is all we need to know about it here. In $\sin\frac1x$ the waves get closer and closer together when $x$ comes near $0$, because $\frac1x$ grows without end. Now make these waves flat near $0$, with the factor $x^2$. That gives the distance $w(x)=x^2\sin\frac1x$, with $w(0)=0$.

At $x=0.1$ this distance is at most $0.01$ in size, and at $x=0.01$ at most $0.0001$. So there is a slope even at $0$. The chord from $0$ to $x$ has the slope $\frac{w(x)}x=x\sin\frac1x$. That is at most $|x|$ in size, and so it goes to $0$. We have $w'(0)=0$.

Everywhere else the rules of Chapter 7 give $w'(x)=2x\sin\frac1x-\cos\frac1x$. (That the slope of the sine is the cosine, and that of the cosine is minus the sine, we take on trust until Chapter 16.) Look at some places near $0$.

| $x$ | $\frac1{20\pi}\approx0.01592$ | $\frac1{21\pi}\approx0.01516$ | $\frac1{200\pi}\approx0.00159$ | $\frac1{201\pi}\approx0.00158$ | $0$ |
|---|---:|---:|---:|---:|---:|
| Slope $w'(x)$ | −1 | 1 | −1 | 1 | 0 |

At these four places the sine is $0$ and the cosine is $1$ or $-1$. With $2000\pi$ and $2001\pi$ one gets two more places, still nearer to $0$, and so on without end. So near $0$ the needle swings from $-1$ to $1$ and back, again and again, and it has no limit there. There is a speed at each place, but the speed isn't continuous at $0$. Alice's short reason would fail here. The judge's reason still works, because it asks only that there is a speed at each place. Take a piece next to $0$, as short as you like. It holds a place with the slope $-1$ and one with the slope $1$. So by Darboux's theorem it holds each slope between them too.

![Figure 4. On the left the distance, pressed between two parabolas. On the right its slope. It keeps swinging between about −1 and 1. Near 0 the waves are so close that they run together.](figs/04-en.svg)

## Two pieces of rail

Oliver didn't give up so easily. What if one formula ends at a place and another one begins? There at least a slope could jump. He drew a rail that follows $x^2$ as far as $x=1$, and from there on $2x-1$. The judge gave him a table to fill in, with two more joints.

| Up to 1, then | Heights at the joint | Slopes near the joint | Slope at the joint |
|---|---|---|---|
| $x^2$, then $2x-1$ | 1 and 1 | go to 2 and to 2 | 2 |
| $x^2$, then $2x$ | 1 and 2 | go to 2 and to 2 | none, there is a step |
| $x^2$, then $x$ | 1 and 1 | go to 2 and to 1 | none, there is a corner |

![Figure 5. Three joints at the place 1. Only in the first one do both the heights and the slopes agree.](figs/05-en.svg)

In the first row nobody had to calculate a chord at the joint itself. Why is that allowed? Take a short piece from $1$ to $1.1$. By the mean value theorem its chord has the same slope as the curve at some place $c$ between $1$ and $1.1$. Take the piece from $1$ to $1.01$, and there is again such a place, now between $1$ and $1.01$. The shorter the piece, the nearer its $c$ must be to $1$. And near $1$ all slopes are near $2$. So the slopes of the chords go to $2$, and their limit is the derivative at $1$. **If a function is continuous at a place, and its slope has a limit when we come near, then this limit is the derivative at that place.** The second row shows what "continuous" is for. There the chord from $1$ to $1.1$ goes from the height $1$ to the height $2.2$, over the step, and has the slope $12$. From $1$ to $1.01$ it has the slope $102$. The mean value theorem doesn't hold there.

Coming from the right only, one gets the slope to the right, and in the same way for the left.

## No lamp is a speed

Now the lamp again. Write $0$ for "off" and $1$ for "on": $0$ for each instant before noon, and $1$ from noon on. Is there any distance at all that has this for its speed? By Darboux's theorem its speed would have to be $\frac12$ at some instant, and it never is. So there is none.

With the rails one sees even more. Suppose there is a speed at each instant. If the speed goes to a limit when we come to an instant from the left, then this limit is the speed at the instant itself. The same holds from the right. So the two limits can't be different, and a jump, from one limit to another, can't happen. There is only one other way for a speed not to be continuous: it has no limit at all, at least on one side. That is what the needle does at $0$.

This is good for more than tolls. If a path starts with the slope $-1$ and ends with the slope $3$, it has a level place between them, even if nobody has the formula. And if a list of speeds shows five and then eighteen, then either something hit the sledge, or the numbers between them were driven and nobody wrote them down.

![Figure 6. Down at the start, up at the end. Between them there is a place where a marble could lie.](figs/06-en.svg)

## The road so far

![Figure 7. From the lamp to the derivative that can't jump.](figs/07-en.svg)

One crown for the way from the mill to the bridge, then. Oliver put it on the table. But he had stopped before the court, said the judge, and from eighteen down to nought one comes past twelve once more. He put down a second crown. Now she herself fell silent. She had come to the court by sledge that morning, at fourteen for most of the way. She laid two crowns beside his, and then she struck out the law, in that order.

::: {.verse}
**Past the Toll**

| A lamp can jump from dark to bright
| With nothing in between.
| A speed can't leap, for all its might,
| From five up to eighteen.
|
| However much the needle shakes,
| Twelve has to have its turn.
| One crown is what the old board takes,
| And one for the return.
:::

Outside, two sledges came past a post side by side, for there the race began. Somebody took a photograph at exactly this instant. On it both have gone nought metres in nought seconds. Can one tell from this first instant which of them is the quicker, and how many times?

## The mathematical secret

> **Darboux's theorem.** Let $f$ be differentiable on $[a,b]$, with one-sided derivatives at $a$ and $b$, and let $k$ lie strictly between $f'(a)$ and $f'(b)$. Then there is a $c$ in $(a,b)$ with $f'(c)=k$.
>
> **The limit of the derivative.** Let $f$ be continuous at $c$ and on a piece to the right of it, and differentiable on this piece without $c$. If $f'(x)\to L$ as $x\to c^+$, then the right derivative of $f$ at $c$ is $L$. The same holds from the left.
>
> **No jumps.** Let $f$ be differentiable on an open interval that contains $c$. If $f'$ has a limit at $c$ from one side, then this limit is $f'(c)$.

The sign $x\to c^+$ means that $x$ comes to $c$ from the right, through numbers larger than $c$. A one-sided derivative is the limit of the slopes of chords to one side only.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Darboux's theorem | The toll for exactly twelve | Know that a slope was reached without having seen it |
| Subtract the even drive, look for the lowest gap | The sledge that does nothing but twelve | Prove it without a continuous speed |
| A derivative can shake | The needle near $0$ | See why the proof can't be shorter |
| The limit of the slope is the slope | Two pieces of rail | Find a derivative at a joint |
| A step is no derivative | The lamp | See that some functions are nobody's speed |

## Think about it

1. A car stands still, later drives at $50$, and then stands still again. At least how many times was it driving at exactly $30$?
2. The slope of $f$ is $-1$ at $0$ and $3$ at $2$, and $f$ has a slope everywhere between them. Show that $f$ has a critical point between $0$ and $2$. Is it a local minimum for certain?
3. For $f(x)=|x|^3$ the slope is $3x^2$ on the right of $0$ and $-3x^2$ on the left. Find $f'(0)$ without a chord.

::: {.answers}
**Answers.** 1. At least twice, once on the way from $0$ to $50$ and once on the way back. 2. The number $0$ lies between $-1$ and $3$, so $f'(c)=0$ for some $c$ between them. Not each such place must be a local minimum. But the lowest place on $[0,2]$ isn't at an end, as in the tale, so at least one of these critical points is a local minimum. 3. $f$ is continuous at $0$, and both slopes go to $0$ when $x$ goes to $0$. So $f'(0)=0$.
:::

## History notes

**The needle that did jump.** On 14 October 1947 Chuck Yeager made the first piloted flight that was faster than sound. Shortly before it, at about $0.98$ of the speed of sound, the needle of the instrument that showed this ratio trembled, and then it jumped off the end of its scale. The aeroplane reached about $1.06$ times the speed of sound, at a height of some 13,000 metres. Had its speed jumped? The historian Richard Hallion explains the leap by the shock wave, which was just passing over the nose of the aeroplane. The needle was disturbed by the air. The aeroplane itself went through each number between.

*Source: R. P. Hallion, "On the Frontier", NASA SP-4303.*
