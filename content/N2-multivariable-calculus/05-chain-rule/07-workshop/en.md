---
title: The Keeper's Workshop
form: 2
quote: "Please put the cloth back over the mountain. It dries better if nobody asks it questions."
by: "Note on the workbench"
---

The keeper's workshop smells of plaster and sugar. The mountain of double size stands under a cloth, because the door for it has not come yet. Beside it stands the machine from the engine house. Somebody has taken off its bell, for the first dial shows 10 again. The keeper has gone to look after the cheese. On the workbench lie a box of sugar cubes, a bag of lentils and a plate. Whoever comes in may try the things out.

## The laboratory

### First experiment: Two handles, one dial

It is the machine of 5.2. The first handle stands at 1 and the second one at 2, and the first dial shows 10. Now somebody turns the first handle to $1.5$. The first dial rises, so one must turn the second handle back until the dial shows 10 again. The slopes of the first dial in 5.2 were 12 for the first handle and 13 for the second one. So for half a unit forward at the first handle they say: turn the second one back by $0.5\cdot\frac{12}{13}$, about $0.46$.

::: {.play #two-handles}
![Figure 1. The machine at the start. The handles stand at 1 and 2, the dials show 10 and 7.](figs/01-en.svg)

**Is $0.46$ the right amount, too much or too little?** Say your guess, then turn the first handle to $1.5$ and look for the place of the second one. Afterwards keep an eye on the second dial as well: can both dials be kept?

On paper: with the first handle at $1.5$ and the second one at $y$, the first wheel shows $1.5+y^2$ and the second one $1.5\cdot y$. The first dial shows their product. Try $y=1.54$ first, and then go on until the product is nearly 10.
:::

### Second experiment: The house of sugar

For this you need sugar cubes, or dice. One cube is a house with the edge 1. Build a house with the edge 2, and then one with the edge 3. Count the cubes each time.

![Figure 2. Houses with the edges 1, 2 and 3. How many cubes has the next one?](figs/02-en.svg)

- How many cubes does the house with the edge 4 need? Guess before you build.
- Do not tear down the house with the edge 3. Only add cubes at three of its faces, until the edge is 4. How many cubes do you add?
- A house with the edge $n$ has $n^3$ cubes, and the slope of $n^3$ at $n=3$ is $3\cdot3^2=27$. Why do you need more than 27?
- How many squares of paper do you need to paste all the outside of the houses 1, 2 and 3? Which degree (5.5) has this number, and which degree has the number of cubes?

### Third experiment: Lentils on a plate

Take a sheet of paper and draw on it four circles about one middle, with the radii 2, 4, 6 and 8 centimetres, and eight rays at equal distances. Put the sheet on a flat plate. Now scatter lentils on it in a layer as even as you can, and count those in four neighbouring fields between the same two rays.

![Figure 3. The sheet for the plate. The fields 1 to 4 lie between the same two rays.](figs/03-en.svg)

If field 1 has ten lentils, how many do you expect in the fields 2, 3 and 4? Write your guess down before you scatter.

## Puzzles

1. At the place $(x,y)$ it is $12-\frac{1}{10}xy$ degrees. A cabin is at $(2t,t)$ after $t$ minutes. How fast does the temperature change after 3 minutes? Find it with the slopes, and once more without them.
2. Three wheels stand one behind the other. The first hands on twice its turn to the second, the second hands on $-3$ times its turn to the third, and the third moves a pointer by half of its turn. The first is turned by $0.04$. What does the pointer do?
3. Let $u=x+y$, $v=x-y$ and $z=u^2-v^2$. What are the slopes of $z$ for $x$ and for $y$ at $(1,2)$? Is there a shorter way?
4. A crate has the edges 2, 3 and 4. Each edge grows by $0.1$. How much does the volume grow by the slopes, and how much does it really grow?
5. Two thermometers hang 4 kilometres apart. One shows 3 degrees, the other one $-7$. What can you say about the slope of the temperature on the straight way between them?
6. Which of these functions are homogeneous, and of which degree? $x^2y-4y^3$, $\sqrt{x^4+y^4}$, $\frac{x-y}{x+y}$ for $x+y>0$, and $x^2+y+1$.
7. A function is homogeneous of degree 2. At $(3,1)$ it has the value 10 and the slope 5 to the east. What is its slope to the north there?
8. For $x>0$ let $u=\frac yx$. What is $u$ in polar coordinates? How steep is $u$ at $(3,4)$? Find it with $r$ and $\theta$, and once more with $x$ and $y$.
9. This one is longer than the others. A bump runs along a shaken rope, 3 metres to the right in each second, without changing its shape. So at the place $x$ and the time $t$ the rope has the height $F(x-3t)$, where $F(x)$ is its shape at the time 0. For example, if $F$ has its top at $x=0$, then after 2 seconds the top is at $x=6$, because $F(6-3\cdot2)=F(0)$. Show that at each place the height changes as fast as $-3$ times the slope of the rope. Why is there a minus sign?

::: {.answers}
**Answers.**

*First experiment.* It is too much. With the first handle at $1.5$ one finds:

| Second handle | 1.54 | 1.6 | 1.62 | 1.7 |
|---|---:|---:|---:|---:|
| First dial | 8.94 | 9.74 | 10.02 | 11.19 |

So one turns back only by about $0.38$. The slopes 12 and 13 hold at the place $(1,2)$, and on the way they change. The second dial shows $6.55$ then and no longer 7. Can both dials be kept? Not by a small turn. The table of 5.2 has the determinant 21 and not 0, so in the table only the turn 0 gives the change 0 at both dials. But far away, at about $(4.83,0.41)$, there is a second place of the handles where the dials show 10 and 7. The slopes at the start do not know about it.

*Second experiment.* The houses have 1, 8 and 27 cubes, and the next has 64. So one adds $64-27=37$. The slope counts only the three plates of 9 cubes on the three faces. There are also three rods of 3 cubes along the edges and one cube at the corner: $27+9+1=37$. For a house with the edge 100 the three plates are 30,000 cubes, and the rest is only 301. The outside has 6, 24 and 54 squares, which is $6n^2$, so it has the degree 2. The number of cubes $n^3$ has the degree 3.

*Third experiment.* The middles of the fields are 1, 3, 5 and 7 centimetres from the middle of the plate, and all fields are equally deep and have the same turn. So the areas are as 1 to 3 to 5 to 7, and ten lentils inside mean about 30, 50 and 70. Your numbers will be a little different.

*Puzzles.*

1. After 3 minutes the cabin is at $(6,3)$. The slopes are $-0.3$ and $-0.6$, the speeds 2 and 1. So the rate is $-0.6-0.6=-1.2$ degrees per minute. Without slopes: the temperature is $12-0.2t^2$, and its rate $-0.4t$ is $-1.2$ as well.
2. $2\cdot(-3)\cdot\frac12=-3$, so it moves by $-0.12$.
3. At $(1,2)$ we have $u=3$ and $v=-1$, so the slopes of $z$ are $2u=6$ for $u$ and $-2v=2$ for $v$. For $x$ that gives $6+2=8$, for $y$ it gives $6-2=4$. The shorter way: $z=4xy$, with the slopes $4y=8$ and $4x=4$.
4. By the slopes $(3\cdot4+2\cdot4+2\cdot3)\cdot0.1=2.6$. In truth $2.1\cdot3.1\cdot4.1-24=2.691$.
5. The mean slope on this way is $\frac{-7-3}{4}=-2.5$ degrees per kilometre. If the temperature has a slope everywhere on the way, then by 5.4 the slope along the way is exactly $-2.5$ at some place between them. So somewhere the gradient is at least $2.5$ long.
6. The first has the degree 3, the second the degree 2, the third the degree 0. The last one is not homogeneous. From $(1,0)$ to $(2,0)$ its value goes from 2 to 5, which is the factor $2.5$. From $(2,0)$ to $(4,0)$ it goes from 5 to 17, which is the factor $3.4$. But a doubling would always have the same factor $2^k$.
7. Euler: $3\cdot5+1\cdot s=2\cdot10$, so $s=5$.
8. It is $\frac{r\sin\theta}{r\cos\theta}=\tan\theta$, with the slope 0 outwards. For a unit of turn the slope is $\frac{1}{\cos^2\theta}$. At $(3,4)$ we have $r=5$ and $\cos\theta=\frac35$, so this is $\frac{25}{9}$, and divided by 5 it is $\frac59$. With $x$ and $y$ the gradient is $(-\frac{y}{x^2},\frac1x)=(-\frac49,\frac13)$, with the length $\sqrt{\frac{16+9}{81}}=\frac59$.
9. Let $s=x-3t$, and let $F'(s)$ be the slope of the shape at $s$. When only $t$ grows, $s$ changes by $-3$ times as much. When only $x$ grows, $s$ changes by the same amount. So by the chain rule the height changes at the rate $-3F'(s)$, and the slope of the rope is $F'(s)$. Where the rope rises to the right, a lower piece is coming from the left, and so the height falls.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| How does a small change pass through several things? | Multiply along each way, add the ways | Take each slope at the place where one is |
| And with many numbers at once? | The product of the Jacobian matrices | The last machine stands on the left |
| How does one use it without a table? | Draw the tree of the letters | Say what is held fast |
| How far can a height change? | At most the largest slope times the length of the way | The straight way must lie inside |
| What do the slopes at one place tell? | For degree $k$: place times gradient is $k$ times the value | Only for homogeneous functions |
| What does another name for the place change? | The numbers of the slopes, not the arrow | Factor $r$ for areas, $\rho^2\sin\varphi$ for volumes |

::: {.verse}
**What the Keeper Knows**

| Go with the change along each way
| And multiply it through.
| Then put together what they say,
| For ways are added, too.
|
| Who knows the slopes along a road
| That's straight and has no hole
| Can say how high it goes at most
| And never see the goal.
|
| You give the place another name
| And change the numbers so.
| The arrow on the ground's the same
| As it was long ago.
:::

## The next door

Alice could not leave the two handles in peace. At the start the slopes had said $\frac{12}{13}$, so about $0.92$ back for each 1 forward. At the end, with the handles at $1.5$ and $1.62$, she read the slopes again. Now they were $9.11$ and $14.06$, which makes only $0.65$ back for each 1 forward. On the way this number had gone down from $0.92$ to $0.65$. She had turned back $0.38$ for half a unit, so $0.76$ for a whole one, and that lies between the two. Nobody had made a mistake. The slope itself had changed while she was turning.

![Figure 4. All places of the handles at which the first dial shows 10. The straight line belongs to the slopes at the start.](figs/04-en.svg)

"Then a slope is a thing like a height," said Alice. "It is different from place to place." Oliver lifted a corner of the cloth and ran his finger up a ridge of the big mountain, from the middle outwards. Under his finger it became steeper and steeper. One step farther the slope is not the same. How does the slope change?
