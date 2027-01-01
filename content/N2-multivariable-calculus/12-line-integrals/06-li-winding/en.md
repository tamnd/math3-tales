---
title: The String on the Pole
form: 2
quote: "He has left me three times today, and each time in a circle."
by: "The pole"
---

It was the sleeve that Alice noticed first. There was hardly any of it left.

Professor Abel had gone out after breakfast in a blue knitted jacket, with a book about straight lines. He reads best when he walks, and he walks where the ground is familiar, so he had gone round the pole. Since the evening before, a thread of his cuff had been hanging on a nail in the wood. He had noticed nothing. At noon he stood again at his own door, where he had started. The sleeve had come undone from the cuff to the elbow, and from there a blue thread ran across the slope to the pole.

He had walked three times round it, he said, one round for every chapter that he read. Oliver measured the trampled grass and found three rounds too. But when the goose let Alice come near, the thread lay only once round the pole.

What had the thread counted?

## How far the thread turns

The thread always points from the pole to the professor. When he walks, it turns. So let us ask at each step how much.

Angles are measured here by the length of the arc on a circle of radius 1, and a full round is $2\pi$. Let the professor stand at $(1,0)$ and step 0.1 to the north, straight across the thread. The thread turns by about 0.1. At $(2,0)$ he is twice as far away, and the same step turns the thread only by half as much, by 0.05. If he steps to the east, straight away from the pole, the thread gets longer and does not turn at all.

So only the part of the step that goes across the thread turns it, and this part is divided by the distance. Counterclockwise is plus.

| Place | Step | Across the thread | Distance | Turn, about |
|---|---|---:|---:|---:|
| $(1,0)$ | $(0,\ 0.1)$ | 0.1 | 1 | 0.1 |
| $(2,0)$ | $(0,\ 0.1)$ | 0.1 | 2 | 0.05 |
| $(2,0)$ | $(0.1,\ 0)$ | 0 | 2 | 0 |
| $(3,4)$ | $(-0.4,\ 0.3)$ | 0.5 | 5 | 0.1 |

![Figure 1. The same step at two distances. The angle is half as large at twice the distance. The step is drawn with the length 0.4, so that one can see the angle.](figs/01-en.svg)

The reader looked at this and said that it was her own work in disguise. One takes the part of a step along a certain arrow, so there is a wind in it. We only need its arrows. They must point across the thread, and that is the direction of our old round wind $(-y,x)$. Its length at the distance $r$ from the pole is $r$, but it should be $\frac1r$. So we divide by $r^2=x^2+y^2$:

$$A(x,y)=\left(\frac{-y}{x^2+y^2},\ \frac{x}{x^2+y^2}\right).$$

At $(3,4)$ this is $\frac1{25}(-4,3)$, an arrow of length $\frac15$, just as it should be at the distance 5. We call it the **wind of the turn**. In books it is the angle field. The line integral of $A$ along a walk is the whole turn of the thread, plus and minus counted together.

![Figure 2. The wind of the turn: strong near the pole, weak far away. All arrows are drawn with the same factor, each with its middle at its place.](figs/02-en.svg)

::: {.verse}
**The Blue Jacket**

| He read of lines that never bend
|     And walked around a pole.
| A nail had caught one woollen end,
|     The sleeve became a hole.
|
| The thread ran out behind his back,
|     And round the pole it wound,
| And when he turned upon his track,
|     It took away a round.
:::

## Oliver reaches for the spade

Oliver had learnt something in 12.5, and he put this wind to the test at once. With the rule for quotients both slopes come out as

$$\frac{\partial P}{\partial y}=\frac{y^2-x^2}{(x^2+y^2)^2}=\frac{\partial Q}{\partial x}.$$

At $(1,2)$ both are $\frac3{25}$, and at every other place they are equal too. Only at the pole nothing can be calculated, for there one would divide by 0. "Passed!" he called, and he went for the spade, for now this wind had to have a hill.

Alice walked round the pole instead. At the distance $r$ the arrow has the length $\frac1r$ and points along the circle.

| Distance $r$ | Strength of the wind $\frac1r$ | Length of the round $2\pi r$ | The round gives |
|---:|---:|---:|---:|
| 1 | 1 | $2\pi$ | $2\pi$ |
| 2 | $\frac12$ | $4\pi$ | $2\pi$ |
| 5 | $\frac15$ | $10\pi$ | $2\pi$ |

A round trip in the wind of a hill gives 0. Here it gives $2\pi$, about 6.28, on every circle round the pole, however small. So this wind has no hill, although it passes the test everywhere where there is a wind. But in 12.5 the test promised a hill only on land where a lamp can light everything, and from this land one place is missing. Wherever the lamp stands, the pole throws a shadow. We asked how large a hole must be to spoil the hill, and the answer is that one missing point is enough.

What does Oliver get if he builds all the same? He begins at $(1,0)$ with the height 0 and heaps up as high as the thread has turned. To the north of the pole he comes to $\frac\pi2$, to the west to $\pi$, to the south to $\frac{3\pi}2$. Back at $(1,0)$ the height should be $2\pi$, but there is his own beginning with the height 0. He had built a spiral stair, and it came out one floor above its own first step.

![Figure 3. The spiral stair over the land round the pole. After one round one is 2π higher, above the same place.](figs/03-en.svg)

The stair can be saved. Let a hedge grow from the pole straight to the west, for ever, and let nobody cross it. Now the lamp stands at $(1,0)$ and lights all the land that is left. So there is a hill, by 12.5, and its height is the angle of the thread itself, from $-\pi$ on the one side of the hedge to $\pi$ on the other. So two things together had spoiled the hill: this wind, and the way round the missing point. The wind $(x,y)$ has a hill on the same land, $\frac12(x^2+y^2)$, pole or no pole. And the wind $A$ has one as soon as nobody can walk round the pole.

## Always whole rounds

Now let somebody walk about as he likes, near and far, back and forth, as long as he ends where he began and does not step on the pole. At the end the thread points in the same direction as at the start. So it has turned by a whole number of rounds, and the sum of the wind $A$ is a whole multiple of $2\pi$. A line integral usually is some number or other, like $\frac{13}{15}$ or $0.5$. This one, divided by $2\pi$, can only be 0, 1, $-1$, 2, and so on. It is called the **winding number** of the path round the pole.

With this we can explain the professor's morning. He had walked two rounds counterclockwise, one for the first chapter and one for the second. Then he had wanted to read the second chapter once more. He had turned back the pages, and without noticing it he had turned round too and walked a round backwards. That makes $2-1=1$.

![Figure 4. The turn of the thread on that morning. It rises to two rounds and comes back to one. The small steps to and fro do not matter in the end.](figs/04-en.svg)

So he had really walked three rounds, and the grass had seen three, but the thread had counted them with their signs.

## One path and three poles

In the snow behind the henhouse Oliver had once walked a loop inside a loop. Suppose we put a pole into each part of the picture. How often does the same path go round each of them?

One need not follow it with a finger. Stand at the pole and look in one fixed direction, to the east, say. Each time the path crosses this line of sight to the north, the thread comes past there counterclockwise: note $+1$. If it crosses to the south, note $-1$. The sum is the winding number, for between two crossings one after the other with the same sign the thread has to make a whole round, and a plus followed by a minus takes back what it gave.

| Pole | Crossings seen to the east | Winding number |
|---|---|---:|
| $(0.25,\ 0)$, in the inner loop | $+1$, $+1$ | 2 |
| $(1,\ 0)$, between the loops | $+1$ | 1 |
| $(-0.6,\ 0)$, outside | two to the north, two to the south | 0 |

![Figure 5. One path and three poles. The dashed lines are the lines of sight to the east, drawn a little apart, with $+1$ and $-1$ at the crossings. The large number at each pole is its winding number.](figs/05-en.svg)

From the third pole one could also look to the west. There one sees no path at all, and the number is 0 at once. More generally, if the whole path lies on one side of a straight line and the pole does not, one only has to look the other way. So the number belongs to a path and a pole together. If the pole stands on the path itself, it has no meaning, since a thread of length 0 has no direction.

Physics knows this wind from electricity. Round a long straight wire with an electric current the magnetic force on a compass needle goes in circles, and it becomes weaker with the distance just as $\frac1r$. So its sum round the wire does not depend on the path, only on how often one goes round and on how strong the current is. Nobody has to cut the wire to measure the current in it. We take this law, which is Ampère's, on trust here.

## The road so far

![Figure 6. From a small turn to a whole number.](figs/06-en.svg)

The reader wound the wool into a ball. It was enough for one sleeve, and the goose kept the last half metre. Professor Abel has been reading since then with his arms crossed, and he walks round the pole as often one way as the other.

::: {.verse}
**The Thread Remembers**

| Go near or far, go fast or slow,
|     Go back and stand about,
| The thread will swing both to and fro
|     And let the small things out.
|
| But come back home, and it will say
|     One number, whole and plain:
| The rounds you walked the leftward way,
|     Less those unwound again.
:::

Six tales long we have walked with the wind and against it. What else can one count with a thread, on a kitchen table?

## The mathematical secret

> **Angle field.** On the plane without the origin let $A(x,y)=\left(\frac{-y}{x^2+y^2},\frac{x}{x^2+y^2}\right)$. It is closed there, and it is not conservative. On the plane without a closed ray from the origin it is conservative, and the angle of polar coordinates is a potential.
>
> **Winding number.** Let $\mathbf r$ be a closed piecewise smooth path and $p$ a point that is not on it. Then $w(\mathbf r,p)=\frac1{2\pi}\oint A(\mathbf r-p)\cdot d\mathbf r$.
>
> **Theorem.** The winding number $w(\mathbf r,p)$ is a whole number. It changes its sign if the path is walked backwards. It is 0 if the path lies in an open half plane that does not contain $p$.
>
> **Reason.** Let $p=0$, let $\theta_0$ be an angle of the start, and let $\theta(t)=\theta_0+\int_a^tA(\mathbf r(s))\cdot\mathbf r'(s)\,ds$. Turn the arrow $\mathbf r(t)/\lVert\mathbf r(t)\rVert$ back by $\theta(t)$. By the product rule the result has the velocity 0, because the arrow turns at the speed $A(\mathbf r)\cdot\mathbf r'$ and is turned back at the same speed $\theta'$. So it always stays $(1,0)$, and $\theta(t)$ is an angle of $\mathbf r(t)$ at each time. At the end the place is the same as at the start, so $\theta(b)-\theta_0$ is a multiple of $2\pi$.

The sign $\theta$ is read "theta". $\mathbf r-p$ is the arrow from the pole to the walker, so the field is moved to the place of the pole. In a half plane without $p$ a lamp lights all the land, so there is a hill, and the closed path gives 0.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Turn of a small step | Across the thread, divided by the distance | Measure angles without a protractor |
| The wind $A$ | Strong near the pole, $\frac1r$ | An example that passes the test and has no hill |
| $2\pi$ on every circle | The spiral stair | Remember that one missing point can spoil a hill |
| The hedge | An angle from $-\pi$ to $\pi$ | Get the hill back on less land |
| Winding number | The sleeve: two forward, one back | Count rounds with their signs |
| Line of sight | Three poles and one path | Find the number by looking |

## Think about it

1. What is the winding number of the walk $(\cos3t,-\sin3t)$, $t$ from 0 to $2\pi$, round the origin?
2. Somebody walks once counterclockwise round the circle with the middle $(3,0)$ and the radius 1. What is the winding number round the pole $(0,0)$? And for the radius 5?
3. The thread goes from the pole to $(1,0)$, and you walk straight to $(3,3)$. What is the sum of the wind $A$ on this way?

::: {.answers}
**Answers.** 1. It is $-3$: three rounds, and clockwise because of the minus sign. 2. With the radius 1 the circle stays in the half plane $x>0$, where the pole is not, so the number is 0. With the radius 5 the pole is inside, and the number is 1. 3. The sum is the turn of the thread. At the start it points to the east, and at the end it points to the northeast, and on the way it does not go round the pole. So the sum is $\frac\pi4$.
:::

## History notes

**A letter with a formula.** In 1867 James Clerk Maxwell was writing letters about knots to Peter Guthrie Tait, who later made a list of all knots with up to seven crossings. Maxwell was interested in knots because of electricity and magnetism. On 4 December he wrote down an integral along two closed curves in space that counts how often one is linked with the other, like two rings of a chain. He did not know that Gauss had found the same formula in 1833 and had not published it. The formula of this chapter counts how often a curve goes round a pole. Both are long sums of small pieces, and both can only give whole numbers.

*Source: J. J. O'Connor and E. F. Robertson, "Topology and Scottish mathematical physics", MacTutor.*
