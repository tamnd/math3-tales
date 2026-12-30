---
title: The Basin Full of Corks
form: 2
quote: "I was not asleep. I was waiting for the cork to make up its mind."
by: "Oliver, with one hat, at the wrong place"
---

The corks in the old basin are tied to the bottom with threads, so they cannot go anywhere. All they can do is turn. Each cork has a white stripe, and the water turns it until the stripe shows which way the water wants to go.

The basin stands in the wash house, high in the valley. It is 3 metres long and 7 metres wide. The brook comes in through holes along the whole west wall and leaves through a grating along the east wall. Everything that floats is carried to the east, always at one metre per minute. But the bottom is full of old stones, and they push the water to the north or to the south as well, at some places a little and at others a lot.

On the edge sat Lummane, a walker in a grey coat, thin and patient. Lummane goes half of the rest each day. For a week they had been on the way along the edge from the west wall to the grating, and a little more than 2 centimetres were left. That gives one time to look at corks. Alice and Oliver had two corks without a thread. Chapter 16 ended with a question: if one knows only how a thing changes, does one know what it will be tomorrow? The corks on their threads show only how things change. Can they say where a loose cork will be in three minutes?

## A rule for each place

Lummane had written down what the corks show. Let $x$ be the distance from the west wall and $y$ the distance from the south wall, both in metres. The number in the table says how many metres to the north the water goes for each metre to the east. If it is negative, the water goes to the south.

| | $x=0$ | $x=1$ | $x=2$ | $x=3$ |
|---|---:|---:|---:|---:|
| $y=4$ | 4 | 3 | 2 | 1 |
| $y=3$ | 3 | 2 | 1 | 0 |
| $y=2$ | 2 | 1 | 0 | −1 |
| $y=1$ | 1 | 0 | −1 | −2 |
| $y=0$ | 0 | −1 | −2 | −3 |

Look at the table for a moment, and you see it too: the number is always $y$ minus $x$. Lummane had tried the places in between, and there it was the same.

![Figure 1. The basin from above. Each short line is the stripe of a cork on its thread. The water goes from left to right.](figs/01-en.svg)

"Then it is easy," said Oliver. He put one loose cork into the water at the west wall, at $y=1.1$, and Alice put the other one at $y=0.9$. They were 20 centimetres apart. Oliver took off his hat and went to the grating, to catch both corks with it. He had even worked out where to stand. At the start the water shows 1.1 to the north for each metre, and that makes 3.3 on three metres, so his cork would arrive at $1.1+3.3=4.4$. In the same way Alice's cork would arrive at $0.9+2.7=3.6$. One hat was enough for that.

Three minutes later one cork went through the grating at 6 metres, and the other one at 2 metres. Oliver stood between them, at 4, and his hat was dry.

![Figure 2. Dashed: what Oliver expected from the first arrow. Solid: the way of the two corks. At the end they are about 4 metres apart.](figs/02-en.svg)

What had he done wrong? He had used the arrow at the start for the whole way. But a cork asks for the direction again at each place, because at the next place another arrow is valid. After one metre his cork was at about 2.27, and there the rule says 1.27 and no longer 1.1.

## A curve that obeys

The slope of a curve is the derivative $y'$, as we know since Chapter 7. So the notes of Lummane fit into one line:

$$y'=y-x.$$

This is a **differential equation**. It does not say what $y$ is. It says how $y$ changes, at each place where the cork can be. The picture of all the small lines is called its **direction field**. A **solution** is a curve that has the prescribed slope at each of its places. In the basin that is the way of a loose cork.

Can we test whether a curve is a solution? Yes, and for that nobody needs to know where it comes from. We work out its slope, we work out what the rule demands at the same place, and we compare. Lummane laid a straight stick over the basin, first along $y=x+2$ and then along $y=x+1$. Each stick has the slope 1 everywhere.

| Place of the stick | Its slope | What the rule demands, $y-x$ | Does it obey? |
|---|---:|---:|---|
| $y=x+2$ | 1 | 2 | No, at no place |
| $y=x+1$ | 1 | 1 | Yes, at each place |

So a cork that starts at $y=1$ moves along the second stick, dead straight, and arrives at 4. And the two corks of Alice and Oliver? Measure how far they are from this stick. Call the distance $g$, so that $y=x+1+g$. The slope of $y$ is then $1+g'$. The rule demands $y-x$, and that is $1+g$. Both must be the same, so

$$g'=g.$$

The distance from the stick grows as fast as it is large. We know a function that does this. It is the tap that grows in Chapter 16: the slope of $e^x$ is $e^x$ itself. The same holds for $Ce^x$ with each fixed number $C$. So these curves obey:

$$y=x+1+Ce^x.$$

Are they the only ones? We take this on trust today, and the next tale will show it.

::: {.verse}
**What the Cork Says**

| "I do not know where I shall be,
|     I only know the way,
| And that is all you'll get from me,
|     However long you stay.
|
| But ask me here, and ask me there,
|     And ask me in between,
| And join my answers up with care:
|     Then my whole way is seen."
:::

## Where did it start?

The rule alone does not decide for one curve. It allows a whole family of them, one for each number $C$. What decides is the place where the cork is dropped, the **initial value**. At $x=0$ we have $e^0=1$, so the start is $1+C$. Oliver's cork at 1.1 has $C=0.1$, and Alice's cork at 0.9 has $C=-0.1$. The number $e^3$ is about 20.1, so the distance of 10 centimetres from the stick has become about 2 metres.

| Start | $C$ | After 1 m | After 2 m | At the grating |
|---:|---:|---:|---:|---:|
| 1.1 | 0.1 | 2.27 | 3.74 | 6.01 |
| 1.0 | 0 | 2 | 3 | 4 |
| 0.9 | −0.1 | 1.73 | 2.26 | 1.99 |

![Figure 3. The family of the solutions. Above the straight stick each curve goes up more and more steeply. Below it each one turns to the south sooner or later.](figs/03-en.svg)

The stick is a watershed. Whoever starts above it is carried further and further to the north, whoever starts below it turns back sooner or later, and only on it does one stay. So the corks were not whimsical, although they were neighbours. The rule and the start together had fixed both ways. The basin does know its future, but it reads the start 20 times larger than we do.

How did Lummane see this without any formula? They did not look at the corks one by one. They looked for lines on which all corks point the same way. Where $y-x=0$, all stripes lie flat: that is the slanting line $y=x$. Where $y-x=1$, all stripes have the slope 1, and because this line itself has the slope 1, the water runs along it. Above it all stripes are steeper than the line, so nobody comes down to it. With three such lines one has sketched the whole basin.

![Figure 4. Lines of equal direction. On each slanting line all corks point the same way. On the orange one they point along the line itself.](figs/04-en.svg)

## A trough that forgets the bank

Beside the basin stands a small trough for boots, 1 metre long and 2 metres wide. Its corks are simpler. All corks at the same distance $x$ from its west end point the same way, wherever they are between the banks. Lummane had noted $y'=2x$.

Here the bank does not matter, only the length already travelled, and we have solved this in Chapter 11. We look for a function with the slope $2x$. One of them is $x^2$, and each curve $x^2+C$ is one too. This time we can say why there are no others. Take two solutions. At each place both have the same slope, so their difference has the slope 0 everywhere. A thing whose slope is 0 on a whole piece does not change there (Chapter 8). So the difference is a fixed number: each curve is the same curve, only moved.

![Figure 5. The trough. All corks in one column point the same way, so all curves are copies of one curve. Two corks keep their distance.](figs/05-en.svg)

Two corks that start 20 centimetres apart in the trough arrive 20 centimetres apart. Here Oliver's hat would do. In the basin the way itself appears in the rule, on the right side, and that makes the trouble: to know how the cork moves, one must already know where it is.

Such rules are everywhere, not only in basins. If $x$ is the time and $y$ the weight of a heap of snow, the curves are not ways of corks. They are futures. Warm air says at each moment how fast the heap shrinks, and the rule is like a net of corks over all days that may come. We put today's weight in at the left side and look where it goes.

## The road so far

![Figure 6. What the rule gives, and what the start adds. The three ways out are those of the basin.](figs/06-en.svg)

Lummane put a pencil line on the edge of the basin, half-way between their boots and the grating, and they said they would be there tomorrow. Then they pointed at the slope behind the house. There lay a heap of snow, and it was smaller than in the morning. The large heap loses a lot in a day, and a small one loses little. If the snow itself says how fast it goes, when will it be gone?

## The mathematical secret

> **Differential equation.** A differential equation of first order is a rule $y'=f(x,y)$. The function $f$ gives a slope to each point $(x,y)$.
>
> **Solution.** A solution on an interval is a differentiable function $y$ with $y'(x)=f\bigl(x,y(x)\bigr)$ for all $x$ of this interval.
>
> **Initial value problem.** One asks for a solution with $y(x_0)=y_0$, for a given start $(x_0,y_0)$.
>
> **If the rule has no $y$ in it.** For a continuous $g$, the solutions of $y'=g(x)$ on an interval are the antiderivatives of $g$. Exactly one of them has the initial value $y_0$ at $x_0$:
> $$y(x)=y_0+\int_{x_0}^{x}g(s)\,ds.$$

How to read the signs: $f(x,y)$ is a number that depends on the place, and for the basin it is $y-x$. In $y'(x)=f(x,y(x))$ the left side is the slope that the curve has, and the right side is the slope that the rule demands at the place of the curve. First order means that only the first derivative occurs. In 17.5 we shall meet the second one.

The test of the family takes one line: for $y=x+1+Ce^x$ the slope is $y'=1+Ce^x$, and $y-x$ is also $1+Ce^x$. That each solution of $y'=y-x$ is in this family follows from the next tale. For if $y$ is a solution, then $g=y-x-1$ obeys $g'=g$, and there we shall find all functions that do this.

A solution always belongs to an interval, and this interval can be short although the rule looks harmless. The function $\tan x$ obeys $y'=1+y^2$ and starts at 0. But it goes beyond each bound before $x$ reaches $\frac{\pi}{2}\approx1.57$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Differential equation | A stripe on each cork | Say how a thing changes, at each place |
| Direction field | The whole basin from above | See the futures before one calculates |
| Solution | The way of a loose cork | A curve that obeys at each of its places |
| The test | A stick over the basin | Compare the slope it has with the slope it should have |
| Initial value | The place where the cork is dropped | Pick one curve out of the family |
| Lines of equal direction | Slanting rows of corks | Sketch the field with a few lines |

## Think about it

1. Alice drops a cork at $y=0.5$ at the west wall. Which way does it go first, and where is it after one metre? Does it reach the grating?
2. In another basin the rule is $y'=2y-2$. One cork goes straight to the east from the start to the end. Where was it dropped? And which of the curves $y=1+e^x$ and $y=1+e^{2x}$ obeys this rule?
3. Oliver says: "If I know the rule exactly, a small mistake at the start does no harm." In which of the two waters is he right, and what is different in the other one?

::: {.answers}
**Answers.** 1. The rule says $0.5$ at the start, so it goes a little to the north first. Here $C=-0.5$, so $y=x+1-0.5e^x$. After one metre that is about $0.64$. After two metres the formula gives about $-0.69$, and this is behind the south wall. So the cork has hit the wall before and does not reach the grating. 2. At $y=1$, because there $2y-2=0$ at each $x$. For $y=1+e^x$ the slope is $e^x$, but the rule demands $2e^x$, so it fails. For $y=1+e^{2x}$ the slope is $2e^{2x}$, and the rule demands the same. 3. In the trough. There the distance of two corks does not change, so the mistake stays as small as it was. In the basin the distance has the factor $e^x$, and after 3 metres it is about 20 times as large.
:::

## History notes

**A curve that is known only by its tangent.** Florimond de Beaune, born in Blois in 1601, had an estate, had studied law, and did mathematics for pleasure. In one of his problems the curve is not given. He gave a property of its tangent and asked for the curve. At the end of the seventeenth century such a task was called the "inverse of tangents". On 5 March 1639 he told Marin Mersenne what he wanted it for: he hoped to prove that a string and a pendulum need the same time for a small swing and for a large one. His biographers write that this was fifty years ahead of its time, because it can hardly be put into words without calculus.

*Source: J. J. O'Connor and E. F. Robertson, "Florimond de Beaune", MacTutor History of Mathematics, University of St Andrews.*
