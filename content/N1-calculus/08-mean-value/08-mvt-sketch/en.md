---
title: The Portrait of a Curve
form: 2
quote: "The nose is right. Everything between the ears and the nose I had to guess."
by: "A police artist, about his first drawing"
---

The court was looking for somebody whom nobody had ever seen. On the door hung a poster. It said WANTED, below that $x^3-3x$, and below that: one pot of honey for whoever brings the portrait. Oliver put in three numbers, made three dots on a sheet of paper and laid a ruler along them. It fitted perfectly. Five minutes later he stood before the judge with a straight line and a spoon.

She put the spoon aside. How did he know, she asked, what the curve does between the dots?

![Figure 1. The poster, the portrait and the spoon.](figs/01-en.svg)

## Three dots and many suspects

Oliver had chosen $-2$, $0$ and $2$. The formula gives $-2$, $0$ and $2$ there. So the wanted one is the straight line $y=x$, he thought. Then the judge put in $1$ and $-1$ herself.

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| $x^3-3x$ | $-2$ | $2$ | $0$ | $-2$ | $2$ |
| Oliver's line | $-2$ | $-1$ | $0$ | $1$ | $2$ |

At $1$ the curve is three units below the line. Should one then take five dots, or a hundred? That helps, but it doesn't settle the matter, since between the ninth dot and the tenth there may still be a mountain. Dots tell where the curve has been seen. They don't say what it does in between.

![Figure 2. Three suspects. All of them pass through the same three dots.](figs/02-en.svg)

For that we have better witnesses. The derivative $f'$ says whether the curve goes up or down. The second derivative $f''$, the slope of the slope, says how it bends. And both speak about whole stretches at once. So there are not hundreds of questions to ask a formula but **six questions**, and whoever has the answers can draw the curve.

::: {.verse}
**Wanted**

| Three dots are all I need, he said,
| And ran a ruler through.
| The curve ran high above his thread,
| And then below it, too.
|
| Don't ask for twenty dots, or ten.
| Ask where it climbs and bends,
| And where it falls, and only then
| What happens at the ends.
:::

## The questioning

**Where does it live?** One may put any number into $f(x)=x^3-3x$. So the curve runs over the whole line, without a gap. And it has a habit that saves half the work. If $x$ changes its sign, so does $f(x)$ and nothing else happens: $f(-2)=-f(2)$. A function like this is called **odd**. Give the paper half a turn, and its picture looks the same as before.

**Where does it cross the axis?** From $x^3-3x=x(x^2-3)=0$ one gets $0$ and $\pm\sqrt3$, about $\pm1.73$. Between two neighbouring zeros a continuous curve can't change its side, for on the way it would have to pass through $0$ (that is the intermediate value theorem). One number from each stretch is enough. $f(1)=-2$, so between $0$ and $\sqrt3$ it is below.

**Where does it climb, and where does it fall?** The slope is $f'(x)=3x^2-3=3(x-1)(x+1)$, with zeros at $-1$ and $1$. At $0$ it is $-3$, so the curve falls on the whole stretch from $-1$ to $1$, and outside it climbs. At $-1$ it changes from up to down, and that is a local maximum of height $f(-1)=2$. At $1$ stands a local minimum, $f(1)=-2$.

**How does it bend?** Here $f''(x)=6x$. To the left of $0$ this is negative, so the slope gets smaller and the curve is concave, arched like a bridge. To the right it is convex and sags like a washing line. At $0$ one bend goes over into the other. Such a place is called an **inflection point**.

| | up to $-1$ | $-1$ | $-1$ to $0$ | $0$ | $0$ to $1$ | $1$ | from $1$ |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $f'$ | $+$ | $0$ | $-$ | $-3$ | $-$ | $0$ | $+$ |
| $f''$ | $-$ | $-6$ | $-$ | $0$ | $+$ | $6$ | $+$ |
| $f$ | climbs | $2$ | falls | $0$ | falls | $-2$ | climbs |

**What does it do at the ends?** The paper has an edge, but the curve goes on. So we ask the formula. We write $f(x)=x^3\big(1-\frac3{x^2}\big)$. Far out the bracket is almost $1$, and the curve does what $x^3$ does. It climbs above every bound on the right, with $f(10)=970$, and goes below every bound on the left. So the local maximum $2$ isn't the highest value of all. At $x=3$ the curve is at $18$ already.

**And what does it look like?** This last question is for the pencil. The dots come first, namely the zeros, the top, the bottom and the inflection point. Then they are joined, and on each stretch the table says whether the line goes up or down and to which side it is bent.

![Figure 3. The first portrait. On the left it is arched, on the right it sags, and in the middle it crosses its own tangent.](figs/03-en.svg)

Oliver compared this with his ruler line. The three dots were right. All the rest he had made up.

## A moment upright

The inflection point deserves a second look. Imagine that the curve is a road on a map, and you ride along it on a bicycle from left to right. As long as the road is concave, you lean to the right. As soon as it is convex, you lean to the left. In between there is a moment when the bicycle stands upright.

At this place the curve crosses its tangent. In our portrait the tangent at $0$ is the line $y=-3x$, and the curve is exactly $x^3$ away from it. To the left this is negative and to the right positive. So the curve comes from below, touches and goes on above.

Oliver drew a conclusion from this. If upright means $f''=0$, one need only look for the zeros of $f''$. He tried it with $x^4$. Its second derivative is $12x^2$, and at $0$ it is $0$. An inflection point, he said. But on both sides of $0$ the number $12x^2$ is positive. The rider leans to the left, sits up for an instant and leans to the left again. The road hasn't changed its bend at all.

So $f''(c)=0$ gives only a suspicion. **An inflection point needs a change of the bend from one side of it to the other.** That is the same caution as with a level place, which needn't be a top either.

![Figure 4. In both curves the second derivative is zero at the dot. Only the left one changes its bend and crosses its tangent.](figs/04-en.svg)

::: {.verse}
**On the Bicycle**

| First right, then left. While changing sides
| I sat a moment straight.
| It happens to whoever rides
| A bend and then its mate.
|
| But left, then straight, then left once more:
| I never changed my side.
| The road bends as it bent before
| That moment in my ride.
:::

## The second poster

On the next day a new poster hung on the door: $g(x)=\dfrac x{1+x^2}$. Oliver was well prepared now. In the end every curve goes off somewhere, he said, up or down, for the first one had done so. This time the judge let him ask all six questions himself.

It lives on the whole line, for $1+x^2$ is never $0$. It is odd. It crosses the axis only at $0$ and has the sign of $x$. The quotient rule gives

$$g'(x)=\frac{1\cdot(1+x^2)-x\cdot2x}{(1+x^2)^2}=\frac{1-x^2}{(1+x^2)^2}.$$

We use the rule once more, and a factor $1+x^2$ cancels:

$$g''(x)=\frac{-2x\,(1+x^2)-(1-x^2)\cdot4x}{(1+x^2)^3}=\frac{2x\,(x^2-3)}{(1+x^2)^3}.$$

Below the fraction lines all is positive, so only the sign above them counts. The curve falls up to $-1$, climbs from $-1$ to $1$ and falls from there on. Its lowest value is $g(-1)=-\frac12$ and its highest $g(1)=\frac12$. The bend changes three times, at $-\sqrt3$, $0$ and $\sqrt3$.

Now for the ends. We divide above and below by $x$: $g(x)=\dfrac1{x+1/x}$. Far out $x+1/x$ is huge, so $g(x)$ goes to $0$, with $g(10)\approx0.099$ and $g(100)\approx0.01$. This curve doesn't go off at all. Far out it comes as near to the axis as one likes, and stays that near. A line that a curve approaches like this is called an **asymptote**. (Here the curve meets the axis only at $0$. Other curves may cross their asymptote again and again.)

Is $\frac12$ really the highest value of all, and not only near by? Yes, and the table proves it. On the right the curve climbs up to $1$ and falls ever after. On the left it is below the axis.

![Figure 5. The second portrait. It stays between minus one half and one half, and far out it nestles against the axis.](figs/05-en.svg)

Oliver made up a use for the second face. Suppose that $g(x)$ says how much of a medicine is in the blood $x$ hours after the pill. (A real medicine has its own formula, but the questions are the same.) Then the top says when there is most of it, after one hour. The inflection point says when it disappears fastest, after $\sqrt3$ hours, which is about an hour and three quarters. From the pill up to there the curve is concave and its slope gets smaller, and afterwards it is convex and the slope grows again. So there the slope is the lowest, and the fall is the steepest.

## A curve with a hole

After two portraits Oliver wanted to skip the first question. The judge gave him $\frac1x$. At $-1$ it is $-1$, and at $1$ it is $1$. He joined the two, and his line went through $0$, where $\frac1x$ has no value. The slope is $-\frac1{x^2}$ and always negative. So this curve falls on the left of $0$ and falls on the right, and yet it is higher at $1$ than at $-1$. There is no contradiction in this. The two pieces aren't connected, and on their way to the hole one goes down without a bound, and the other climbs without a bound. A hole counts as an end, and one has to ask there too what the curve does.

![Figure 6. The curve of 1/x. The dashed joint is wrong. At 0 the function has no value.](figs/06-en.svg)

## The road so far

![Figure 7. The six questions, in their order.](figs/07-en.svg)

Oliver got the pot of honey, and he got his spoon back. The judge hung the portraits in the corridor and wrote a line below each. Under the first: "Escapes at both ends." Under the second: "Harmless. Has never been seen outside the strip from minus one half to one half." Under $\frac1x$ she wrote: "Two persons."

The portraits were drawn by hand, and near the inflection point the pencil had simply followed the tangent. For a short piece nobody could see the difference. Oliver thought about this while he licked the spoon. A tangent copies the curve at one place, and it copies the height and the slope. If the copy could also have the bend of the curve, and the bend of the bend, how far would one be able to forge it from a single point?

## The mathematical secret

> **Inflection point.** Let $f$ be differentiable on an open interval that contains $c$. The point $c$ is an inflection point of $f$ if there is a $\delta>0$ such that $f$ is convex on one of the intervals $(c-\delta,c]$ and $[c,c+\delta)$ and concave on the other.
>
> **How to find it.** If $f''$ is continuous and changes its sign at $c$, then $c$ is an inflection point and $f''(c)=0$. The condition $f''(c)=0$ alone isn't enough, as $x^4$ shows at $0$.
>
> **The six questions.** 1. Domain, and is $f$ even or odd? 2. Zeros and sign of $f$. 3. Zeros and sign of $f'$: rising, falling, local extrema. 4. Sign of $f''$: convex, concave, inflection points. 5. Limits at the ends of the domain and at its holes. 6. Plot the points and join them.

A function is even if $f(-x)=f(x)$, like $x^4$, and then the left half is the mirror image of the right half. A local extremum is a local maximum or a local minimum.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dots alone aren't enough | Three suspects through three dots | Not trust a ruler |
| $f'$ and $f''$ speak about whole stretches | The table with plus and minus | Know what happens between the dots |
| Inflection point | The rider sits upright and changes sides | Find where a change is fastest or slowest |
| $f''=0$ is only a suspicion | Left, upright, left again | Check both sides |
| Ends and holes | "Two persons" | Not join what isn't connected |

## Think about it

1. Where does $f(x)=x^4-4x^3$ climb, and where does it fall? What is its lowest value?
2. Where does this function have inflection points?
3. Is the level place at $0$ of this function a local extremum?

::: {.answers}
**Answers.** 1. $f'(x)=4x^2(x-3)$. The curve falls up to $3$ and climbs from there on. So its lowest value is $f(3)=81-108=-27$. 2. $f''(x)=12x(x-2)$ is positive for $x<0$, negative between $0$ and $2$, and positive for $x>2$. So the bend changes at $0$ and at $2$. 3. No. The curve falls before $0$ and falls after it. The place is level, and at the same time it is an inflection point.
:::

## History notes

**A place without a tangent.** In a letter to Fermat of 22 November 1636 Roberval wrote about an old curve, the conchoid. Up to a certain point it is bent outwards and from there on inwards, and he found this worthy of admiration. At that point, he added, no straight line can be drawn that touches the curve, for the line which comes nearest cuts it. In a text of Fermat that was printed in 1679, after his death, such places are called "puncta inflexionum", and he says that they are needed for drawing the curve perfectly. Today the line that crosses there is called a tangent as well.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", entry "Inflection point".*

**The second poster has a name.** The curve $y=\frac x{1+x^2}$ is one of the serpentines, the curves like a snake. De L'Hôpital and Huygens had studied such curves in 1692, and Newton named and studied them in 1701. They stand in his great list of the cubic curves, printed in London in 1710. That the snake is a cubic curve can't be seen from the fraction. One has to multiply by the bottom first: $x^2y+y=x$.

*Source: J. J. O'Connor and E. F. Robertson, "Serpentine", MacTutor, Famous Curves.*
