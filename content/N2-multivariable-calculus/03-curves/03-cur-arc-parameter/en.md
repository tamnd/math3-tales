---
title: The Clock Stays at Home
form: 2
quote: "The distance is always the same. It is only I who am different."
by: "Barsev, asked why he had come so late"
---

"An hour," said Barsev. "Four minutes," said the boy who rode with the post. Alice had only asked how far it was to the spring.

They would have quarrelled until dark, and both of them were right. Barsev walked there with his mule Perhaps in an hour. The post had a young mule that had never yet thought about anything, and it trotted the same path in four minutes. So how far is it?

Oliver meant to settle the matter with science. He tied the alarm clock from the station to the saddle of Perhaps and sent her off. The clock was old and rang when it liked. It rang after ten minutes. The mule heard a bell, thought that it was three o'clock, and sat down for her oats. Ten minutes later she gave up hope and walked on. At forty past it rang again. She reached the spring after exactly one hour. "I told you so," said Barsev. "She always sits down twice. She does not need a clock for it."

## Two timetables

Alice had laid a rope along the path, again and again from its end, all the bends included, and counted $600$ metres. She wrote down for both mules how many metres of the path were behind them at each time.

| Minutes | 0 | 4 | 10 | 20 | 30 | 40 | 50 | 60 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Perhaps with the clock, metres | 0 | 60 | 150 | 150 | 300 | 450 | 450 | 600 |
| The mule of the post, metres | 0 | 600 | | | | | | |

After four minutes the one mule had finished, and the other had just begun. Then Alice asked the other way round: at how many minutes was each mule at this metre?

| At the metre | 0 | 150 | 300 | 450 | 600 |
|---|---:|---:|---:|---:|---:|
| Perhaps, minutes | 0 | 10 to 20 | 30 | 40 to 50 | 60 |
| The mule of the post, minutes | 0 | 1 | 2 | 3 | 4 |
| What one sees there | station | bent pine | white rock | gate | spring |

![Figure 1. One path, 600 metres long, with a post at each 150 metres. Above it the minutes of Perhaps, below it those of the post.](figs/01-en.svg)

Look at the last row. It is the same for both mules. At metre $300$ there is a white rock, and it is there for a slow mule, for a quick one, for one that sits, and at night when nobody comes. Minutes belong to a walk. Metres belong to the path.

"So we leave the clock out," said Alice. Barsev untied it. He had wanted to do so for some time.

## Marks instead of hours

A curve is a rule that gives a place for each number, we said in 3.1, and our number was the time. But nobody forces us to take the time. Let the number be $s$, the metres that lie behind us on the path. For each $s$ from $0$ to $600$ there is exactly one place. This number $s$ is called the **arc parameter**. "Arc" is only an old word for a piece of a bent line.

Whoever walks so that $s$ itself is the clock walks one metre in each unit of time. The speed is always $1$: one metre of path for each metre of path. That sounds like a joke, but it is the whole use of the thing. The pace is gone, and what is left tells about the path alone.

![Figure 2. Metres walked against minutes. For Perhaps the line has two level steps, for the post it is steep and straight. The height of 600 is the same.](figs/02-en.svg)

How does one get from hours to metres? One adds up. The metres walked until the time $t$ are the integral of the speed from the start to $t$, by 3.2. Call this number $s(t)$. By the fundamental theorem of N1 Chapter 11 the function $s(t)$ grows exactly as fast as the speed says: $s'(t)$ is the speed at the time $t$. In the picture the speed is the slope, and a rest is a level step.

::: {.verse}
**How Far?**

| "How far is the spring?" "An hour," said he.
|     "Four minutes," the post boy cried.
| One walked and one rode, and they could not agree,
|     And neither of them had lied.
|
| "How far is the spring?" "I asked with a rope,"
|     Said Alice, "from end to end:
| Six hundred metres along the slope,
|     Whoever may ride it, friend."
:::

## The stairs round the tower

A path with a speed that never changes is easiest. Halfway to the spring stands a round watchtower with its stairs on the outside. Its wall is $4$ metres from the middle. The steps go up by $3$ metres while one goes round by the angle $1$, that is, one radian. So after the angle $t$ one is at $(4\cos t,\ 4\sin t,\ 3t)$. This curve is called a **helix**.

How long is one round? Its angle is $2\pi$. On the ground the round is $2\pi\cdot4=8\pi\approx25.1$ metres, and it climbs $2\pi\cdot3=6\pi\approx18.8$ metres. Now Alice thought of the label on a jar of jam. It is bent round the glass, and it lies flat when one has peeled it off. In the same way she peeled the wall off the tower in her mind and laid it flat. The stairs become a straight line, the longest side of a triangle with a right angle:

$$\sqrt{(8\pi)^2+(6\pi)^2}=10\pi\approx31.4.$$

![Figure 3. Left, the stairs round the tower, dashed where the tower hides them. Right, one round with the wall rolled out flat. It is the longest side of a triangle with a right angle.](figs/03-en.svg)

The speed says the same. The velocity is $(-4\sin t,\ 4\cos t,\ 3)$, and its length is $\sqrt{16\sin^2t+16\cos^2t+9}=\sqrt{25}=5$ at each time. Five metres for each unit of angle make $5\cdot2\pi=10\pi$ for a round. So after $s$ metres the angle is $\frac s5$. We put this in place of $t$ and have the stairs with metre marks:

$$\Bigl(4\cos\frac s5,\ 4\sin\frac s5,\ \frac{3s}5\Bigr).$$

Try it. After $5$ metres of stairs one is $3$ metres higher and has gone $4$ metres round the tower. On the flat wall this is a small triangle with the sides $4$, $3$ and $5$. The mark of metre $1$ is at about $(3.92,\ 0.79,\ 0.6)$.

## Changing the clock

What happens to the arrow if the same path is walked by another clock? Take the straight path $(3t,4t)$ with the arrow $(3,4)$ and replace $t$.

| New clock $u$ | Rule for the path | Velocity | Speed |
|---|---|---|---:|
| $t=u$, the old one | $(3u,\ 4u)$ | $(3,4)$ | 5 |
| $t=2u$, runs twice as fast | $(6u,\ 8u)$ | $(6,8)$ | 10 |
| $t=-u$, runs backwards | $(-3u,\ -4u)$ | $(-3,-4)$ | 5 |

The old arrow gets multiplied by a number, and the number is the rate of the clock: how much $t$ changes for each unit of $u$. That is the chain rule of N1, done in each coordinate. So at each mark of the path the arrows of all walkers lie on one line. A clock can make an arrow longer or shorter or turn it back, but never to the side. Where a path crosses itself, as at the tall stone of 3.1, the one place has two marks. Each of them has its own line.

![Figure 4. Three clocks at one mark of a path. The arrows have different lengths, one even points back, but all lie on the same tangent line.](figs/04-en.svg)

And the length of the path? Twice the speed for half the time gives the same. In general this is the substitution rule for integrals of N1 Chapter 11. Only one thing is asked of the clock: its rate may never be $0$. At a rate $0$ the arrow disappears, the walker rests, and we know from 3.1 what may happen at a rest.

So each regular curve can be marked in metres. Its speed is never $0$, so $s(t)$ grows all the time, and for each metre there is exactly one time. How many ways are there to put the marks? The boy of the post counted from the spring, of course, because he lived there. His marks and ours differ only in two things: where $0$ is, and which way is forward. A third way does not exist. If both have speed $1$, the rate from one clock to the other has the size $1$ everywhere, and because it has no jump it is always $1$ or always $-1$.

## Where are the marks?

"Then do it for a bent path," said Oliver. He meant the path $y=x^2$, which he could draw without help. Alice wrote it as $(t,\ t^2)$. The speed is $\sqrt{1+4t^2}$, and so at $x=0$ it is $1$, and at $x=2$ more than $4$. The metres walked from $0$ to $t$ are

$$s(t)=\tfrac12t\sqrt{1+4t^2}+\tfrac14\ln\bigl(2t+\sqrt{1+4t^2}\bigr).$$

We found this in a table of integrals. Whoever takes the derivative gets the speed back, and this is a good exercise for a train. Up to $x=1$ it gives $1.479$ metres, and up to $x=2$ it gives $4.647$. So the second step to the east has more than $3$ metres of path in it.

Now Oliver wanted the marks, that is $t$ for a given $s$. He tried to solve the line above for $t$. After half an hour there were two sheets full, and he had $t$ on both sides of each. It is not his fault: $t$ stands there once outside and once inside a logarithm. That no formula of the usual functions gives $t$, you must take on trust here. But the marks exist. One can look for them with a machine, by going a little forward and a little back.

| Mark, metres from the lowest point | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| $x$ of the mark, about | 0.76 | 1.21 | 1.55 | 1.84 |

![Figure 5. The path y = x². Left, marks at equal steps of x. They get further and further apart on the path. Right, marks at each metre of the path.](figs/05-en.svg)

This is the usual state of affairs. One knows that the metre marks are there, one uses them for thinking, and one calculates with any clock that is at hand.

## The road so far

![Figure 6. From hours to metres, and what is left when the pace is gone.](figs/06-en.svg)

In the evening Alice walked the path to the spring once more, from mark to mark, always at one metre for each beat of a song. Her arrow was now exactly $1$ long at every place. It could not grow and it could not shrink. But on the meadow it kept its direction for a hundred metres, and at the gate it swung round within two. If an arrow has nothing left to do but turn, can one read from it how sharp a bend is?

## The mathematical secret

> Let $\boldsymbol\gamma:[a,b]\to\mathbb R^n$ be a regular curve.
>
> **Arc parameter.** The metres walked up to the time $t$ are
>
> $$s(t)=\int_a^t\lVert\boldsymbol\gamma'(u)\rVert\,du,\qquad s'(t)=\lVert\boldsymbol\gamma'(t)\rVert>0.$$
>
> So for each $s$ from $0$ to the whole length $L$ there is one time $t(s)$, and the curve $\boldsymbol\beta(s)=\boldsymbol\gamma(t(s))$ has the same trace and the speed $1$ everywhere.
>
> **Change of the clock.** If $t=\varphi(u)$, where $\varphi'$ is continuous and never $0$, then
>
> $$\frac{d}{du}\boldsymbol\gamma(\varphi(u))=\varphi'(u)\,\boldsymbol\gamma'(\varphi(u)).$$
>
> The trace and the length stay the same. The unit tangent stays the same if $\varphi'>0$, and it is turned round if $\varphi'<0$.
>
> **Only two choices.** Two curves with speed $1$ that come from each other by such a change of the clock differ only in the starting point and in the direction.

How to read the signs: $s$ is a length on the path, $t$ and $u$ are clocks. In the integral the letter $u$ only runs from the start $a$ to the time $t$. $\boldsymbol\beta$ is the Greek letter beta, the same path as $\boldsymbol\gamma$ but told by metres. $\varphi$ is the rule that says what the old clock shows when the new one shows $u$, and $\varphi'(u)$ is its rate.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Arc parameter | Milestones instead of hours | Name the places of a path without a walker |
| Speed 1 | One metre for each metre | Forget the pace and keep the shape |
| $s'(t)$ is the speed | The slope of metres against minutes | Go from hours to metres |
| Helix | The stairs rolled out to a straight line | Measure one round with Pythagoras |
| Change of the clock | One line, longer and shorter arrows | Know what every walker agrees on |
| Marks without a formula | Marks found a little forward, a little back | Use the metres even if nobody can solve for $t$ |

## Think about it

1. A path goes by $(12t,\ 5t)$ for $t$ from $0$ to $3$. Write it with the arc parameter. How long is it?
2. The mule Perhaps sits for ten minutes at the bent pine. What is her velocity there? By her clock, one metre of the path has more than one time. Which one?
3. A helix winds round a pole by $(\cos t,\ \sin t,\ t)$. How long is one round? How long would it be without climbing?

::: {.answers}
**Answers.** 1. The speed is $\sqrt{144+25}=13$, so $s=13t$ and $t=\frac s{13}$. The path is $\bigl(\frac{12s}{13},\ \frac{5s}{13}\bigr)$ for $s$ from $0$ to $39$, and it is $39$ long. 2. The velocity is $0$ there. She is at metre $150$ at all times from the tenth minute to the twentieth, so this metre has many times. The same happens at metre $450$. 3. The speed is $\sqrt{\sin^2t+\cos^2t+1}=\sqrt2$, so one round is $2\pi\sqrt2\approx8.89$ long. Without climbing it is $2\pi\approx6.28$.
:::

## History notes

**A wheel that counted miles.** The Roman architect Vitruvius describes a carriage that measures its own road. Its wheel is four feet high, and after 400 turns, with toothed wheels in between, a small ball drops into a brass vessel. By his count that is one mile, 5,000 feet. In the evening one counts the balls and knows how far one has come, however slow the horses were. He wanted to have the same thing on ships, with wheels that the water turns.

*Source: Vitruvius, "On Architecture", book X, chapter 9, translated by Joseph Gwilt.*

**A watch for steps.** The pedometer looks like a watch and counts steps. A small weight inside falls at each step and pushes a toothed wheel on by one tooth. One sets it by walking a measured mile. An encyclopaedia of 1911 thought little of it: an ingenious toy that depends on all steps being equal. It counts the steps of the walker, and not the metres of the path.

*Source: Encyclopaedia Britannica, 11th edition, volume 21, 1911, article "Pedometer".*
