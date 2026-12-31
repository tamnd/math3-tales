---
title: Put It In Again
form: 2
quote: "I agree with the gate. I agreed with it yesterday too, but it was somewhere else then."
by: "The water in the pool"
---

THE GATE STANDS AS FAR OPEN AS THE WATER IS DEEP. This is written on an enamel plate next to the wheel, in blue on white, and the first keeper is said to have screwed it on. The opening is then a square, and barrels come through a square opening without getting stuck. That is all that is known about the reason.

It sounds simple. The gate slides sideways. In the morning it stands half a metre open, and the keeper looks at the gauge: the water is 0.8 metres deep. So he opens the gate to 0.8 metres. But now more water runs out, and after an hour the pool is only 0.61 metres deep. He goes back to 0.61. An hour later it is 0.73.

"I do what it says," said the keeper, "and as soon as I have done it, it is wrong."

He has done this every day for many years, and at noon he leaves off, wherever he is. On Wednesday Alice asked him whether the pool had a rule too. It had one. His father had measured it at each opening, and he had written it into the book: when the gate has been $x$ metres open for an hour, the water is

$$\frac{1}{1+x^2}$$

metres deep. We take this from the book as it is. With the gate shut it gives 1 metre, and with the gate one metre open it gives half a metre.

![Figure 1. The gate from the front, just after it was opened and one hour later. The opening is x wide, and the depth of the water answers to it.](figs/01-en.svg)

## A number that stays where it is

So the plate asks for a number $x$ with

$$x=\frac{1}{1+x^2}$$

A number that a rule sends back to itself is called a **fixed point** of the rule. The rule "halve and add 5", for example, leaves 10 where it is.

The keeper's rule has a fixed point too, and a picture shows it. Draw the depth over the opening, and draw the diagonal, where both numbers are equal. The curve begins above the diagonal, at 1, and ends below it, and it does not jump. Where they cross, the plate is satisfied.

![Figure 2. The opening to the right, the depth upwards. On the diagonal both are equal. The curve meets it once, near 0.68.](figs/02-en.svg)

And how does one get there? The keeper has a method already, without knowing that it is one. He puts a number into the rule, takes what comes out, and puts it in again. This is called **iteration**, which means doing the same thing again. On the water each step costs him an hour. On the machine it costs a minute, and nobody has to turn a wheel.

Alice started at 0.5 like the keeper. Oliver did not trust a single start, so he began at 0.9, and they wrote both runs side by side. The numbers are those of the windows, so again each step has been rounded.

| Turn | Alice | Oliver | How far apart |
|---:|---:|---:|---:|
| 0 | 0.5 | 0.9 | 0.4 |
| 1 | 0.8 | 0.5525 | 0.2475 |
| 2 | 0.6098 | 0.7663 | 0.1565 |
| 3 | 0.7289 | 0.6301 | 0.0988 |
| 4 | 0.6532 | 0.7158 | 0.0626 |
| 5 | 0.7008 | 0.6614 | 0.0394 |
| 6 | 0.6707 | 0.6959 | 0.0252 |

Both runs jump to and fro, too high, too low, too high. But the jumps get smaller, and the two runs come nearer to each other. After twelve turns Alice had 0.68, with a small change behind it. In the picture you can follow her: go up to the curve, across to the diagonal, up or down to the curve again. She walks round the crossing point in a square spiral.

![Figure 3. The keeper's way from 0.5. Up or down to the curve means: apply the rule. Across to the diagonal means: put the result in again. Six turns are drawn, and the next ones would lie on top of each other.](figs/03-en.svg)

::: {.verse}
**The Gate and the Pool**

| He asked the pool how deep it stood
|     And set the gate to match.
| The pool, as any water would,
|     Slipped past before the catch.
|
| But every time it slipped less far
|     And he had less to do,
| And now they both stay where they are:
|     One number does for two.
:::

## The gate that banged

Dividing on the machine is tiresome, and Oliver had an idea how to avoid it. Multiply the equation by $1+x^2$. Then it says $x+x^3=1$, and so

$$x=1-x^3$$

It is the same equation with the same solution, and now one needs no division. He was sure of it, and he asked the keeper to turn the real gate, so that everybody could see it settle. The keeper took hold of the wheel. Oliver began at 0.5 and called out the results.

| Turn | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Oliver's rule | 0.5 | 0.875 | 0.330 | 0.964 | 0.104 | 0.999 | 0.003 | 1.000 | 0.000 |

At 0.964 the keeper pulled the gate nearly right open. At 0.104 he pushed it nearly shut. Then it went open, shut, open, shut, with a bang each time, and the ducks got up from the pool and left for somewhere else. "I can keep to this rule," the keeper said, out of breath. "It is a regular one."

It would have gone on like this. The machine shows 1.000 and 0.000 in turn, and the number between them, which solves the equation, is not reached.

![Figure 4. The same start with Oliver's rule. The spiral goes outwards, to the corners of the square. Five turns are drawn, and after that the way runs along the edge.](figs/04-en.svg)

## What pulls and what pushes

Both rules have the same fixed point. What is different?

Look at how a rule treats two numbers that lie close together. Alice's rule sends 0.5 and 0.9 to 0.8 and 0.5525. They were 0.4 apart, and then they were 0.2475 apart. In every row of the first table the distance is at most 0.65 of the distance in the row above it. If this is so for all pairs, then we may let one of the two runs start at the fixed point itself. It stands still there. The other run must come nearer to it, each time to at most 0.65 of the old distance, and it has no other choice.

Such a rule is called a **contraction**: it draws all pairs together, by a factor that is below 1 and the same for all.

Oliver's rule sends 0.6 and 0.8 to 0.784 and 0.488. They were 0.2 apart, and now they are 0.296 apart. Near the fixed point this rule pushes numbers away from each other, and so also away from the fixed point.

Must one try all pairs? No, for this is what the derivative is for. Take a short piece near the fixed point, from 0.67 to 0.69. The keeper's rule sends its ends to 0.6902 and 0.6775. The piece was 0.02 long, and now it is 0.0127 long, which is 0.64 times as much. Such a quotient, new length by old length, is just what the slope of a curve measures. So the slope tells how many times as long a short piece becomes. At the fixed point the slope of the keeper's curve is about $-0.64$, and the slope of Oliver's is about $-1.40$. The minus sign makes the runs jump from one side to the other. The size decides: below 1 the errors shrink, above 1 they grow. And the keeper's curve is nowhere steeper than 0.65. By the mean value theorem of Chapter 8 this holds for each pair, because the change between two numbers is the slope at some place between them, times their distance.

![Figure 5. A short piece on the way through each rule. The keeper's rule makes it shorter, and Oliver's makes it longer. The arrows cross because both slopes are below 0.](figs/05-en.svg)

So it matters how an equation is written before one starts to put things in. The same solution can pull in one form and push in the other. And one more thing is needed: the results must stay where the rule contracts. The rule $x^2$ draws numbers close to 0 nearer to 0, but if you start at 2, it goes to 4, 16 and 256. Here nothing can go wrong, for the keeper's rule has slopes of at most 0.65 everywhere, not counting the sign.

## When may he let go of the wheel?

At eleven the keeper asked how much was still missing. Alice did not know the true number. But she knew her last move.

If the last move was 1 centimetre long, the next one is at most 0.65 centimetres, the one after it at most $0.65^2$, and so on for ever. All these moves together are at most

$$0.65+0.65^2+0.65^3+\cdots=\frac{0.65}{1-0.65}$$

centimetres, and that is less than 1.9. This is the geometric series of Chapter 4. One sees it like this: call the sum $S$. If you multiply it by 0.65, each term becomes the next one, and only the first is missing. So $0.65\,S=S-0.65$, and $S=\frac{0.65}{0.35}$. So whatever is still to come, it is less than 1.9 times the last move. For this one needs only the factor, and the answer can stay unknown.

Alice's twelfth move went from 0.6835 to 0.6817, about two millimetres. So she was less than four millimetres away from the number of the plate. That is good enough for a gate that weighs as much as a cow. The keeper set it to 0.68 and let go of the wheel, for the pool needs an hour to answer.

## The road so far

![Figure 6. One equation, two ways to write it, and two ends. The slope at the fixed point decides.](figs/06-en.svg)

At noon the hour was over, and the keeper went to the gauge. The water was 0.68 metres deep. He went back to the wheel and looked at the plate, and there was nothing to do. He had to get used to that.

On Thursday at twenty to twelve, when the ducks had just come back, a letter came. The Water Office wanted to know how deep the ball floats, to ten digits, and by noon. Halving would need about thirty steps for that, and pulling closer by a fixed factor is no quicker. Is there a way that gets faster while it goes?

## The mathematical secret

> **Fixed point.** The number $p$ is a fixed point of $g$ if $g(p)=p$. The iteration is $x_{n+1}=g(x_n)$, from a start $x_0$.
>
> **Contraction.** Let $g$ send the closed interval $[a,b]$ into itself, and let there be a number $L<1$ with $\lvert g(x)-g(y)\rvert\le L\,\lvert x-y\rvert$ for all $x$ and $y$ in it. Then $g$ has exactly one fixed point $p$ there, and the iteration tends to $p$ from each start in $[a,b]$.
>
> **How near.** $\lvert x_n-p\rvert\le L^n\lvert x_0-p\rvert$, and $\lvert x_n-p\rvert\le\dfrac{L}{1-L}\,\lvert x_n-x_{n-1}\rvert$.
>
> **The test.** If $g$ is differentiable and $\lvert g'(x)\rvert\le L<1$ on $[a,b]$, the second condition holds. If $\lvert g'(p)\rvert>1$, the run is pushed away as soon as it is close to $p$, but not on it.

How to read the signs: $x_n$ is the number after $n$ turns. $\lvert x-y\rvert$ is the distance of $x$ and $y$. The letter $L$ stands for the factor. The word "test" uses the mean value theorem: $g(x)-g(y)=g'(c)(x-y)$ with some $c$ between $x$ and $y$.

Why is there a fixed point? A contraction does not jump, and it sends the interval into itself. So its curve begins on the diagonal or above it and ends on it or below it, as in Figure 2, and in between it meets it. Why only one? If $p$ and $q$ were two, their distance would be at most $L$ times itself, and that is possible only for the distance 0.

For the keeper $g(x)=\dfrac1{1+x^2}$ and $g'(x)=\dfrac{-2x}{(1+x^2)^2}$. This is steepest at $x=\dfrac1{\sqrt3}$, with the size $\dfrac{3\sqrt3}8\approx0.6495$, so $L=0.65$ is allowed. The rule sends $[0,1]$ into $[\frac12,1]$.

One factor for all pairs is needed. The rule $x+\dfrac1x$ on all numbers from 1 upwards also draws each pair together, but without a common factor below 1. It has no fixed point at all, since $\dfrac1x$ is not 0, and its run goes on upwards without end. The theorem in the box is the simplest case of a much more general one, and that one has the name of Stefan Banach.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fixed point | Opening and depth are equal | Solve $x=g(x)$ |
| Iteration | Put it in again | Get there without a formula |
| Contraction | Two runs come together | Be sure that it settles |
| Two forms | One gate settles, one bangs | Change the form if it pushes |
| Slope at the fixed point | A piece gets shorter or longer | See below 1 or above 1 at once |
| Last move | At most 1.9 times the last move is missing | Know when to stop, without the answer |

## Think about it

1. A rule is $g(x)=\frac12x+3$. What is its fixed point? Start at 0 and do three turns. How does the distance change?
2. The rule $g(x)=\dfrac2x$ has the fixed point $\sqrt2$. Start at 1. What happens? What is the slope at $\sqrt2$?
3. Set a pocket calculator to radians, type any number, and press the cos button again and again. You come to about 0.739. The slope of cosine there is about $-0.67$. Does this explain it?

::: {.answers}
**Answers.** 1. $x=\frac12x+3$ gives $x=6$. The turns are 3, then 4.5, then 5.25. The distances from 6 are 6, 3, 1.5 and 0.75, so each is half of the one before. 2. The run is 1, 2, 1, 2 and so on, it neither settles nor flies apart. The derivative is $-\dfrac2{x^2}$, and at $\sqrt2$ this is $-1$. The size 1 lies on the border, where the test says nothing. 3. Yes, near the point: the size 0.67 is below 1, so an error shrinks to about two thirds at each press. From any start the first two presses lead between 0.54 and 1, and there the slope of cosine has at most the size 0.85, so the whole run settles.
:::

## History notes

**One degree in Samarkand.** The mathematician al-Kashi did his best work in Samarkand, where he had joined the prince Ulugh Beg. In July 1424 he finished a book in which he gives the number $2\pi$ to sixteen decimal places. In his last work, on the chord and the sine, he computed the sine of one degree just as exactly. The way to it leads through an equation of third degree, which belongs to the old problem of cutting an angle into three equal parts. He solved it step by step with an iterative method. His discoveries were long unknown in Europe, and historians studied them only in the nineteenth and twentieth centuries.

*Source: J. J. O'Connor and E. F. Robertson, "Ghiyath al-Din Jamshid Mas'ud al-Kashi", MacTutor History of Mathematics Archive, University of St Andrews.*
