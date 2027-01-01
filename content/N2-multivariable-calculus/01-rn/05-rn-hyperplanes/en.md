---
title: One Pole for a Whole Slope
form: 2
quote: "It was leaning when I found it. I have never had so little thanks for a kindness."
by: "Oliver, in the book of complaints"
---

Somebody had left a pole leaning in the snow, and Oliver put it straight.

He did it in passing, as one puts a picture straight in a strange house. Alice went on with Sevlumma, the mapmaker, who wanted to stand beside the upper slopes before she drew them. At noon they sat in the hut and had tea. Then a bench came past the window, downhill, and nobody was sitting on it. Behind it came a second one.

In these mountains each slope has its pole, and there is a register of slopes. The clerk who keeps it does not climb about. He goes to the pole, reads how it stands, and fills in one line. That morning he had found a pole standing upright. He had written that the slope was level, and he had sent up two benches for people who like the view.

How can one pole say how a whole slope lies? And what had Oliver said with it, without opening his mouth?

## Too many ways to say it

For a single slope Sevlumma counts in metres: so many to the east, so many to the north, so many up. Here she counted from a cheese. It lies in a cellar that somebody has dug into the mountain below this slope, and it is $(0,0,0)$. The pole was stuck in the snow at the place $\mathbf p=(2,1,1)$. The slope is flat like a roof, and it goes on to all sides.

One can write down such a slope by saying where to begin and which ways one can go. Begin at $\mathbf p$. The arrow $\mathbf u=(-2,1,0)$ lies in the slope, and so does $\mathbf v=(0,1,-1)$. With $s$ times the one and $t$ times the other one comes to each place of the slope:

$$\mathbf p+s\,\mathbf u+t\,\mathbf v.$$

That is good for walking. But it is bad for a register. Alice had chosen $(-2,2,-1)$ and $(-2,0,1)$ for the same slope, and that is right too. Oliver would have begun somewhere else. So each of them would have another line in the book for the same snow, and the clerk would believe in three slopes.

Now look at the pole. Before Oliver came, it stood square to the snow, like a nail in a roof. From $\mathbf p$ to its tip it was the arrow $\mathbf a=(1,2,2)$, with the length $\sqrt{1+4+4}=3$.

![Figure 1. The slope with its pole in space, and the same places on the flat map. The thin lines on the map join places of equal height.](figs/01-en.svg)

There are endlessly many arrows in the slope, but they have one thing in common: they are all at a right angle to the pole. Two walks are at a right angle when their dot product is $0$; that was the work of the inn on runners. For $\mathbf u$ it is $-2+2+0=0$, and for $\mathbf v$ it is $0+2-2=0$. And there are no others. A place $\mathbf x$ lies in the slope exactly when the way from $\mathbf p$ to $\mathbf x$ is at a right angle to the pole:

$$\mathbf a\cdot(\mathbf x-\mathbf p)=0.$$

If one multiplies out, $\mathbf a\cdot\mathbf p=2+2+2=6$ goes to the other side, and there stands the line of the register. It has one pole and one number:

$$x+2y+2z=6.$$

Such a flat thing, with one equation of this kind, is called a **hyperplane**, and the pole is called its **normal vector**. "Normal" has nothing to do with "usual" here. It means "square to it".

## What Oliver had said

An upright pole is the arrow $(0,0,1)$. In the same place the line of the register then says $0\cdot x+0\cdot y+1\cdot z=1$, and so $z=1$. That is a floor at the height $1$, as level as a lake.

![Figure 2. The slope cut through from the side. Left the pole as it was, and right the pole after Oliver's help, with the ground that the clerk read from it.](figs/02-en.svg)

The clerk had made no mistake in reading. The mountain had not read the register.

::: {.verse}
**The Kindness**

| A pole was leaning in the snow,
|     And Oliver was kind.
| He set it straight, and went to tea
|     With nothing on his mind.
|
| The clerk came by and read the pole
|     And wrote, as clerks must do:
| "This slope is level as a lake.
|     Send up a bench or two."
|
| The benches went up one by one
|     And came down in one go.
| Some things are leaning for a cause,
|     As now the benches know.
:::

What may one change on a pole, then, without changing the slope? Oliver was careful now and asked first. If one takes a pole twice as long, $(2,4,4)$, then the number becomes $12$, and $2x+4y+4z=12$ has the same places as before. If one sticks the pole into the snow from the other side, $(-1,-2,-2)$ with the number $-6$, it is again the same slope. What counts is how the pole lies, and not how long it is or which of its ends is up. One thing is forbidden. The pole must not be $\mathbf 0$. A pole of length $0$ stands square to everything and says nothing.

If one carries the pole to another slope without turning it, the left side stays and the number changes. So $\mathbf a$ says how the slope lies, and $b=6$ says which of all the slopes that lie like this is meant.

## Sky or rock

What does one get if one puts a place that is not in the slope into the line?

| Place | $x+2y+2z$ | Less $6$ | Where it is |
|---|---:|---:|---|
| $(0,0,0)$, the cheese | $0$ | $-6$ | in the rock |
| $(1,1,1)$ | $5$ | $-1$ | in the rock |
| $(2,1,1)$, foot of the pole | $6$ | $0$ | on the snow |
| $(3,3,3)$, tip of the pole | $15$ | $9$ | in the air |


The sign tells the side. Whoever goes from the snow along the pole adds $\mathbf a\cdot\mathbf a=9$ for each length of the pole, and so the larger numbers lie on the side to which the pole points. This is why the clerk insists that all poles point to the sky. If one turned this pole round, all signs would turn with it.

On the tip of the pole sat the crow that carries the letters. It wished to know how far it was from there to the snow.

Oliver let a string with a stone hang down from the tip. Below the crow, at $(3,3)$, the snow has the height $3-1.5-3=-1.5$, and the string needed $4.5$ metres. "So it is $4.5$," he said. "Straight down is the shortest way to the ground. Ask any apple."

The crow looked along the pole on which it was sitting. That was $3$ long.

![Figure 3. Two ways from the crow to the snow, seen from the side. The string hangs straight down and needs 4.5. The pole needs 3.](figs/03-en.svg)

On a level floor Oliver is right, and there the two ways are one. On a slope, the shortest way is the one square to the slope. This can be seen for all ways at once, with the shadows of the second tale. Take any place $\mathbf x$ in the snow, and the arrow $\mathbf q-\mathbf x$ from there to the crow at $\mathbf q$. Its dot product with the pole is $\mathbf a\cdot\mathbf q-\mathbf a\cdot\mathbf x=15-6=9$, whichever place one has taken. Divided by the length of the pole, that is the shadow on the pole, and so the shadow is $9/3=3$ each time. No arrow is shorter than its shadow. Only the arrow that lies along the pole is as long as it. So the distance is

$$\frac{\lvert\mathbf a\cdot\mathbf q-b\rvert}{\lVert\mathbf a\rVert}=\frac{\lvert15-6\rvert}3=3.$$

One must not forget to divide. The remainder $9$ is no distance as yet, and with a pole twice as long it would be $18$. Divided by $6$, it is $3$ again.

On a flat map, with two numbers, a hyperplane is a straight line. Take the wall $3x+4y=12$ and a hut at $(4,3)$. The remainder is $12+12-12=12$, the pole $(3,4)$ has the length $5$, and the hut is $12/5=2.4$ from the wall. To find the nearest place of the wall, go back from the hut against the pole: $(4,3)-\frac{12}{25}(3,4)=(2.56,1.08)$.

![Figure 4. A wall on the flat map and three ways from it to the hut. The wall is square to the pole, and so all three have the same shadow on it, 2.4 long.](figs/04-en.svg)

## Four mules and one condition

With four numbers there is no snow and no pole to look at. But the line in the register can be written all the same. The customs officer allows the four mules to carry altogether exactly $2$ sacks more than usual:

$$x_1+x_2+x_3+x_4=2.$$

This is a hyperplane too, in $\mathbb R^4$, with the normal vector $(1,1,1,1)$ of the length $2$. One can choose what the first three mules carry more, and then there is no choice for the fourth. So one condition takes away one direction and leaves three. In $\mathbb R^n$ it leaves $n-1$.

Now the drivers had planned $(1,2,3,4)$ more, which is $10$ altogether. What is the smallest change, by the crow's ruler, that makes the officer content? The remainder is $10-2=8$, the distance $8/2=4$. One goes back against the pole, and this pole has the same number for each mule. So each mule gets $2$ sacks less: $(-1,0,1,2)$. If all $8$ were taken from the last mule, the change would have the length $8$.

![Figure 5. The plan, and the nearest plan that the officer allows. Each of the four mules gives up two sacks.](figs/05-en.svg)

| Where | One equation is | What is left free |
|---|---|---|
| $\mathbb R^2$, the map | a line, like the wall | $1$ direction |
| $\mathbb R^3$, the mountains | a plane, like the slope | $2$ directions |
| $\mathbb R^4$, four loads | all plans with the right sum | $3$ directions |
| $\mathbb R^n$ | a hyperplane | $n-1$ directions |

One often meets a slope in another dress, as a rule for the height. If one solves the line of the register for $z$, it says $z=3-\frac12x-y$: one metre to the east costs half a metre of height, one metre to the north a whole one. From such a rule one can read off a pole. Put everything on one side, and there stands $-\frac12x-y-z=-3$, with the pole $(-\frac12,-1,-1)$. Times $-2$ it is the old one. With two numbers it is the same: the line $y=2x-1$, which in N1 touched the curve $y=x^2$ at $(1,1)$, is $2x-y=1$, and its pole is $(2,-1)$.

## The road so far

![Figure 6. From a pole in the snow to a condition for any number of directions.](figs/06-en.svg)

Oliver went up himself and put the pole back. He needed a carpenter's square and a good while for it. The clerk wrote the line anew, and the benches were set up where they had stopped by themselves. There they stand well. On one of them Professor Abel had left a sheet of paper:

::: {.verse}
**What the Pole Says**

| "I do not say which way to go.
|     I say which way is not.
| Turn square to me, and every road
|     Will keep you on the spot
|
| Of snow that lies as I have said,
|     And never lead you off.
| One number more will tell you where.
|     That ought to be enough.
|
| And are you high above the snow,
|     Or in the rock below?
| Then measure all along my side.
|     The string is far too slow."
:::

They could now say where a thing was, how long a way was by three rulers, how much a cloth can stretch and how a slope lies. Sevlumma packed up her pens. At home in her kitchen stood four glasses, and there was a tea towel that nobody would miss. What can one find out with them that no one has told us?

## The mathematical secret

> **Hyperplane** of $\mathbb R^n$: for a vector $\mathbf a\ne\mathbf 0$ and a number $b$, the set of all $\mathbf x$ with $\mathbf a\cdot\mathbf x=b$. The vector $\mathbf a$ is called a **normal vector** of the hyperplane.
>
> **Through a point:** if $\mathbf p$ lies in the hyperplane, then $\mathbf x$ lies in it exactly when $\mathbf a\cdot(\mathbf x-\mathbf p)=0$.
>
> **Two sides:** where $\mathbf a\cdot\mathbf x>b$ is the side to which $\mathbf a$ points, and where $\mathbf a\cdot\mathbf x<b$ is the other side. The two are called half-spaces.
>
> **Distance** of a point $\mathbf q$ from the hyperplane: $\dfrac{\lvert\mathbf a\cdot\mathbf q-b\rvert}{\lVert\mathbf a\rVert}$. The only nearest point, the foot, is $\mathbf q-\dfrac{\mathbf a\cdot\mathbf q-b}{\lVert\mathbf a\rVert^2}\,\mathbf a$.
>
> **Height rule:** $z=c+m_1x+m_2y$ is a hyperplane in $\mathbb R^3$ with the normal vector $(m_1,m_2,-1)$.

The dot in $\mathbf a\cdot\mathbf x$ means: multiply place by place and add. A hyperplane is a line in $\mathbb R^2$, a plane in $\mathbb R^3$, and in $\mathbb R^n$ it has the dimension $n-1$, which is the number of directions that stay free. In $c+m_1x+m_2y$ the number $c$ is the height at $(0,0)$, and $m_1$ and $m_2$ tell how much one step to the east and one to the north add to it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Start and directions | Each of us has another line for the same snow | Walk about in the slope |
| Normal vector | A nail in a roof | Write down a slope with one pole |
| The number $b$ | The pole is moved and not turned | Tell apart slopes that lie in the same way |
| The sign | Sky or rock | Know on which side one is |
| Distance | The crow on the tip of the pole | Find the nearest allowed place |
| Hyperplane | Four mules, one sum | Use one condition in any number of directions |

## Think about it

1. How far is the cheese at $(0,0,0)$ from the slope $x+2y+2z=6$, and on which side is $(6,1,0)$?
2. The clerk finds two lines in his register: $x+2y+2z=6$ and $-3x-6y-6z=12$. Are they the same slope?
3. Two slopes have the poles $(1,2,2)$ and $(2,1,-2)$. What can you say about the poles, and what does it tell you about the slopes?

::: {.answers}
**Answers.** 1. The remainder is $-6$, and $6/3=2$. So the cheese is $2$ metres from the slope, although the snow is $3$ metres straight above it. For $(6,1,0)$ the sum is $8$, more than $6$: it is in the air. 2. No. Divided by $-3$ the second line is $x+2y+2z=-4$. The poles have one direction, so the slopes lie alike, but they are two different ones. 3. The dot product is $2+2-4=0$. The poles are at a right angle, and so the slopes meet at a right angle, like a wall and a floor.
:::

## History notes

**A carpenter's square.** In Latin *norma* was the square with which carpenters and masons find a right angle, and it was also the word for a right angle and for a standard. Both meanings have come into mathematics. A "Normal Line" stands in an English book about Euclid by Edmund Scarburgh, from about 1696, and there it is a line at a right angle. The other meaning, the standard by which one measures, is in the word "norm". So the two words of this chapter, the norm that says how long a thing is and the normal that stands square to it, come out of the same toolbox. Oliver had borrowed the right tool.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (N)", MacTutor History of Mathematics.*
