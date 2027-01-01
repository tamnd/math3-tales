---
title: The Plaster Model
form: 2
quote: "We have tested it twice and found it level. The tea was not consulted."
by: "Head office of Edmund & Sons, in a letter to the Summit Branch"
---

The parcel from the head office bore a label: LEVEL. TESTED TWICE. THIS SIDE UP.

Edmund cut the string, put the string aside for later, and lifted out a square piece of plaster, twenty centimetres long and twenty wide. A letter lay with it. The head office had heard of the new rubber stamp, *Two slopes know everything*, and was glad that the Summit Branch had at last found a law. For the shop window it sent a model that obeyed the law, and with the model a certificate. At the middle of the model, said the certificate, the slope to the east was $0$ and the slope to the north was $0$.

Alice and Oliver bent over it. If two slopes knew everything, then the slope at the middle had to be $0$ in every direction. One could not wish for a better place to put down a cup.

So Edmund filled a thimble with sweet tea, as a compliment to the head office, and set it on the middle. The thimble rocked. Then it fell over, and the tea ran away to the southeast. How does tea run off a place that is level in both directions?

## What the thimble stood on

Nobody had looked at the model from the side. Now they did.

![Figure 1. The first model in space and on its map. O is the middle. To the east and to the north the plaster is at the height 0. Between them a ridge stands at 5 cm, and to the southeast and to the northwest there are trenches at −5 cm. On the map the lines of equal height are rays.](figs/01-en.svg)

The middle is at the height $0$. From there a straight ridge ran to the northeast and another to the southwest, each five centimetres high. To the southeast and to the northwest there were trenches, just as deep. The thimble had been standing with its rim on the ends of two ridges, over a hole.

On the back of the certificate was the rule of the model. One unit is ten centimetres, both on the map and in the height:

$$z=\frac{xy}{x^2+y^2}\ \text{ for }(x,y)\ne(0,0),\qquad z=0\ \text{ at the middle}$$

Oliver walked over it with a ruler. To the east $y$ is $0$, so the numerator is $0$, and the height is $0$ all the way. To the north $x$ is $0$, and the same happens. On the way to the northeast $x$ and $y$ are the same number $t$. Then the height is $\dfrac{t^2}{2t^2}=\dfrac12$, whatever $t$ is, and half a unit is five centimetres. To the southeast one of the two numbers has the other sign, and the height is $-\frac12$.

| Change of each variable that moves | To the east | To the north | To the northeast | To the southeast |
|---|---:|---:|---:|---:|
| 10 cm | 0 | 0 | 5 cm | −5 cm |
| 1 cm | 0 | 0 | 5 cm | −5 cm |
| 1 mm | 0 | 0 | 5 cm | −5 cm |

To the east only $x$ moves, and to the north only $y$. To the northeast both move, so "1 cm" means one centimetre to the east and one to the north. The rows are all the same. The ridge does not come down when it comes near the middle. It stays at five centimetres up to the last grain of plaster, and then there is nothing under it.

![Figure 2. Four cuts through the middle of the first model. The cuts to the east and to the north are level. On the two diagonals the height jumps at O, where a single point lies at 0.](figs/02-en.svg)

## The certificate was true

The head office had made no mistake. On the cut to the east the plaster is level, so the partial derivative with respect to $x$ is $0$ at the middle. On the cut to the north it is the same. Both numbers on the certificate were right. They had been found on two thin lines, and about the rest of the plaster they said nothing.

What is the slope to the northeast, then? One divides the rise by the way, as in 4.1, and lets the way get short. Let us count the way in the length of the cut itself. However short it is, the rise from O is five centimetres.

| Way along the diagonal | Rise | Rise divided by way |
|---:|---:|---:|
| 1 cm | 5 cm | 5 |
| 5 mm | 5 cm | 10 |
| 1 mm | 5 cm | 50 |

The last column does not settle down. In this direction the model has no slope at O, because there it has a jump. The same happens on every other straight line between the axes, for on each of them the height is a fixed number that is not $0$. In the words of Chapter 2, its height is **not continuous** at the middle: one can come as near to O as one likes and still be five centimetres too high. For a curve in N1 that could not happen. Where a curve has a slope, it has no jump. Here two slopes exist, and the jump is there all the same.

![Figure 3. The ramp from O to the ridge, for three ways. The rise is always 5 cm, which is drawn too low here. So the ramp gets steeper and steeper, and there is no last slope.](figs/03-en.svg)

"The stamp needs more directions," said Edmund.

## The improved model

Under the straw lay a second model, marked IMPROVED. The head office seemed to have thought of the objection by itself. This time the certificate said: *Has a slope at the middle along every straight line.* Edmund wondered how they had tested that. There are infinitely many straight lines through a point, and the head office tests everything twice.

But one can do it on paper, with one calculation for all lines. The rule of the second model is

$$z=\frac{x^2y}{x^4+y^2}\ \text{ for }(x,y)\ne(0,0),\qquad z=0\ \text{ at the middle}$$

To the east and to the north the numerator is $0$ again, so these two slopes are $0$. On the diagonal one puts $t$ for both variables. Then the height is $\dfrac{t^3}{t^4+t^2}$, and after one divides above and below by $t^2$ it is $\dfrac{t}{t^2+1}$. For $t=0.1$ this is about $0.099$, and for $t=0.01$ about $0.01$. So the height goes down to $0$, and there is no jump on this line. Divided by $t$, it is $\dfrac1{t^2+1}$, and this goes to $1$. For each step $(1,1)$ the ground rises by $1$.

The same works for a step $(u_1,u_2)$ in any direction with $u_2$ not $0$. After $t$ such steps $x$ is $tu_1$ and $y$ is $tu_2$. One puts this into the rule and divides above and below by $t^2$. Then one divides the height by $t$:

$$\begin{gathered}
\text{height}=\frac{t^3u_1^2u_2}{t^4u_1^4+t^2u_2^2}=\frac{t\,u_1^2u_2}{t^2u_1^4+u_2^2}\\
\frac{\text{height}}t=\frac{u_1^2u_2}{t^2u_1^4+u_2^2}\ \longrightarrow\ \frac{u_1^2u_2}{u_2^2}=\frac{u_1^2}{u_2}
\end{gathered}$$

So the second certificate was true as well, and for all lines at once.

Then an ant came for the sweet tea. She walked up from the edge of the model, and since she carried no ruler, she did not walk straight. She kept to a crest that bent like a bow, on the line $y=x^2$. On it the height is

$$\frac{x^2\cdot x^2}{x^4+(x^2)^2}=\frac{x^4}{2x^4}=\frac12$$

All along her way she was five centimetres up. She was still five centimetres up when one grain lay between her and the middle. She took the last step and fell down the five centimetres. So she found what the head office had missed on all its lines.

![Figure 4. The second model and its map. On the map the orange line is the crest y = x², and the blue line is the trench y = −x². The lines of height 0 are the two axes. All other contour lines are parabolas, and all of them run into O.](figs/04-en.svg)

::: {.verse}
**The Ant and the Experts**

| The experts laid their rulers down
|     On every line they could.
| On every line the height came down
|     To nothing, as it should.
|
| An ant without a ruler came
|     Along a crest that bent.
| One grain before the middle point
|     It dropped, and down she went.
:::

## Why no line had noticed

Could one of the infinitely many lines not have warned them? Take the line $y=mx$, which climbs by $m$ for each step to the east. It meets the crest where $mx=x^2$, so at O and at $x=m$, and at no other place. It crosses the crest once, at the full height of $\frac12$. From there to O the ground under the line gets lower and lower, down to $0$.

The line with $m=1$ crosses at $x=1$, the line with $m=0.3$ at $x=0.3$, and the line with $m=0.1$ at $x=0.1$. So each line has a quiet piece near O, which ends before the crest. But the quiet piece of a flatter line is shorter. Let somebody say: "Within $0.05$ of O all lines are low." The line with $m=0.01$ proves him wrong, for it stands at 5 cm at $x=0.01$. The same happens with every other distance, however small.

![Figure 5. Left: three lines and the crest. Each line meets the crest once beside O. Right: the heights on these lines. Each comes down to 0. The dots show where it is 5 cm high, and for a flatter line this place is nearer to O.](figs/05-en.svg)

Each line promises, "Near O I am low", and keeps its promise. But each one has its own idea of what "near" means.

There was one more thing. Oliver had found a law with the third cut in 4.1: after a step of $u_1$ to the east and $u_2$ to the north, the rise is $u_1$ times the slope to the east plus $u_2$ times the slope to the north. He tried it on the improved model.

| Step | The law expects | The cut shows |
|---|---:|---:|
| (1, 0), to the east | 0 | 0 |
| (0, 1), to the north | 0 | 0 |
| (1, 1) | 0 + 0 = 0 | 1 |
| (1, 2) | 0 + 2 · 0 = 0 | 1/2 |

For the third cut through the mountain the law was right, and here it is wrong. So it is not a law for everything that has slopes. Something holds the slopes of the mountain together, and it is missing here.

| At the middle | First model | Second model |
|---|---|---|
| Slope to the east and to the north | yes, 0 and 0 | yes, 0 and 0 |
| Slope along every straight line | no | yes |
| Slopes add up by the law | no slope to compare with | no |
| Continuous | no | no |

## The road so far

![Figure 6. Each test uses more ways than the one before. The ant came along a way that no test had used.](figs/06-en.svg)

Edmund wrote to the head office. He enclosed the thimble as evidence. The answer came on a postcard: *Kindly keep your ants off the model.*

He sighed, took the rubber stamp *Two slopes know everything*, and cut a line through it with his plaster wire. One cannot ask the ground line by line, for each line answers for itself alone. One would have to lay something on it that tests all ways at once, the straight ones and the bent ones, with the same "near" for all of them.

He looked round his shop. Behind the door leaned a stack of boards. What happens if one lays a board on a slope?

## The mathematical secret

> Let $f(x,y)=\dfrac{xy}{x^2+y^2}$ for $(x,y)\ne(0,0)$, and $f(0,0)=0$. At $(0,0)$ both partial derivatives exist and are $0$. But $f(t,t)=\frac12$ for each $t\ne0$, so $f$ is not continuous at $(0,0)$. Its directional derivatives at $(0,0)$ exist only along the axes.
>
> Let $g(x,y)=\dfrac{x^2y}{x^4+y^2}$ for $(x,y)\ne(0,0)$, and $g(0,0)=0$. For each step $\mathbf u=(u_1,u_2)$
>
> $$\lim_{t\to0}\frac{g(t\mathbf u)}{t}=\frac{u_1^2}{u_2}\ \text{ if }u_2\ne0,\qquad\text{and }0\text{ if }u_2=0$$
>
> So $g$ has a slope at $(0,0)$ along each straight line. But $g(x,x^2)=\frac12$ for each $x\ne0$, so $g$ is not continuous at $(0,0)$ either.
>
> **Partial derivatives at a point, and also slopes along all lines through it, do not give continuity at the point. And the slopes need not add.**

How to read the signs: $(x,y)\ne(0,0)$ means that at least one of the two numbers is not $0$, so the place is not the middle. $g(t\mathbf u)$ is the height after $t$ steps $\mathbf u$ from the middle. If $\mathbf u$ has the length $1$, the limit is the directional derivative of 4.1. For a longer step it is the rise for each such step.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two partial derivatives are not enough | A thimble on a level certificate | Do not trust two cuts |
| All lines are not enough | The ant on the crest | Try a bent way too |
| The quiet piece | Each line has its own "near" | See why a jump can hide |
| Slopes that do not add | 0 and 0, and then 1 | See that the slopes do not belong together |

## Think about it

1. Find the height of the first model on the line $y=2x$, for $x\ne0$. Does the height depend on $x$?
2. What is the slope of the second model at the middle for the step $(1,-1)$, and for the step $(2,1)$?
3. The head office proposes a third model, $z=\sqrt{|xy|}$. It has no jump, and its slopes to the east and to the north are $0$ at the middle. How does it behave on the diagonal $y=x$ near the middle? Would Oliver's law be right?

::: {.answers}
**Answers.** 1. It is $\frac{2x^2}{5x^2}=\frac25$, for each $x$. In centimetres it is $4$. 2. The formula $\frac{u_1^2}{u_2}$ gives $-1$ for $(1,-1)$ and $4$ for $(2,1)$. 3. On the diagonal the height is $\sqrt{t^2}=|t|$. To the northeast it rises by $1$ for each step $(1,1)$, and to the southwest it rises too, so there is a sharp bend and no slope. The law expects $0$, so it is wrong here as well, although nothing jumps.
:::

## History notes

**The same model in Poitiers.** In 1912 Maurice Fréchet, then a professor at Poitiers, wrote an article with the title "On the notion of the total differential". He wanted to show that the usual definition of his time asked for too little. It only asked that the partial derivatives exist. His example was the first model of this tale, $\frac{xy}{x^2+y^2}$ with $0$ at the origin, and he pointed out that it has the value $\frac12$ for $x=y$. His second example was $\sqrt{|xy|}$, the model of question 3. It is continuous, and both its partial derivatives are $0$ at the origin, and yet in his sense it has no differential there.

*Source: Maurice Fréchet, "Sur la notion de différentielle totale", Nouvelles annales de mathématiques, series 4, volume 12 (1912), pages 385 to 403, Numdam.*
