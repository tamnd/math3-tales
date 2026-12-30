---
title: Roads That Meet in the Sky
form: 2
quote: "Our two roads cross on the map. Luckily neither of us was flying on the map."
by: "The pilot of the upper aeroplane"
---

Oliver wore a saucepan on his head, because two aeroplanes were about to fall on the village. He had seen their white trails run towards each other over the chimney. Now he ran up the north hill to the observatory with the saucepan and an umbrella. Alice ran behind him with her notebook, and Professor Abel walked, for he had looked at the trails too.

On the top Oliver climbed on a tree stump and waved the umbrella at the sky. "They are going to meet!" he shouted. The trails crossed. Nothing fell down, except a drop of rain that had been on the umbrella since April.

![Figure 1. Oliver on the stump, and the two trails.](figs/01-en.svg)

::: {.verse}
**Oliver Warns the Sky**

| He waved his umbrella, he jumped, and he cried,
|     "Turn round, or you'll meet with a bump!"
| A sheep on the hillside stepped quickly aside
|     And looked at the boy on the stump.
|
| The first flew nine high and the second flew ten,
|     And came there a minute too late.
| They drew a great cross on the evening, and then
|     Flew on to their supper at eight.
|
| So when you see two lines that cross in the sky,
|     Before you run up any tower,
| Just ask of each line, is it low, is it high,
|     And ask it the minute and hour.
:::

Where two roads cross on the ground there is a crossing, and one can stand on it. The two trails had crossed in the sky, and there was no such place. How does one write down a road in the sky so exactly that one can see this?

## A place, an arrow and a clock

The observatory had a radio, and each pilot gave his place and his motion. The professor wrote down three numbers for each: kilometres to the east, kilometres to the north, and the height in kilometres. The observatory is the origin, and the time $t$ is in minutes.

$$A:\ (0,0,9)+t\,(12,5,0)\qquad\qquad B:\ (9,-26,10)+t\,(5,12,0)$$

In each line, the first list is a **point**. It says where the aeroplane is at the time 0. The second list is a vector, the **direction**. It says what is added in each minute. After $t$ minutes the aeroplane has made this move $t$ times. If $t$ runs through all real numbers, forwards and backwards, we get every point of the line. So a line without an end needs only a point and an arrow:

$$\mathbf x=\mathbf p+t\,\mathbf v,\qquad \mathbf v\neq\mathbf 0$$

The arrow must not be $\mathbf 0$, for then the aeroplane would hang in the air for ever, and we would have one point and no line. The number $t$ is called the **parameter**. Here it is a clock.

| Time | Aeroplane A | Aeroplane B |
|---:|---|---|
| 0 min | $(0,0,9)$ | $(9,-26,10)$ |
| 1 min | $(12,5,9)$ | $(14,-14,10)$ |
| 2 min | $(24,10,9)$ | $(19,-2,10)$ |
| 3 min | $(36,15,9)$ | $(24,10,10)$ |
| 4 min | $(48,20,9)$ | $(29,22,10)$ |

![Figure 2. The map from above. The numbers beside the dots are minutes.](figs/02-en.svg)

On the map, both trails go through the place 24 to the east and 10 to the north. But A is there after 2 minutes and B after 3 minutes. So they do not come at the same time. And they are not at the same height either, for A flies at 9 kilometres and B at 10. Oliver had looked at the map of the sky, and a map has no heights. The two are nearest to each other after 2.5 minutes. Then A is at $(30,12.5,9)$ and B at $(21.5,4,10)$, and the arrow between them, $(8.5,8.5,-1)$, is more than 12 kilometres long.

![Figure 3. The same flight from the side. One trail passes above the other. The numbers beside the dots are minutes: 3 stands above 2.](figs/03-en.svg)

These are two different questions, and one must not mix them. Do the two *lines* have a common point? For this we give each line its own clock, $t$ and $s$, and look for any two times that give the same place. East gives $12t=9+5s$ and north gives $5t=-26+12s$. To lose $s$, we multiply the first by 12 and the second by 5:

$$144t=108+60s,\qquad25t=-130+60s$$

The difference is $119t=238$, so $t=2$, and then $24=9+5s$ gives $s=3$. No other pair of times will do. But at these times the heights are 9 and 10, so there is no common point. Do the two *aeroplanes* meet? For this the lines need a common point, and both pilots must come to it at the same time.

## How two lines can lie

Two lines in space that are not parallel and have no common point are called **skew**. A road and a bridge over it are skew. On a flat sheet this cannot happen, because there two lines that are not parallel always cross. There are four cases:

| Two lines | Directions | Common points | Example |
|---|---|---|---|
| They cross | Not parallel | One | Two streets at a corner |
| Parallel | Multiples of each other | None | The two rails of a railway |
| The same line | Multiples of each other | All | One road with two names |
| Skew, only in space | Not parallel | None | A road and the bridge above it |

![Figure 4. Four ways for two lines. The fourth needs space.](figs/04-en.svg)

The third row needs a warning. The line of A can also be written as $(24,10,9)+t\,(24,10,0)$. This is another starting point and an arrow twice as long, and yet it is the same line. The clock only starts at another time and runs differently. So two descriptions that look different may be one line.

## A line that is an equation

On the map there was also a straight path that went past the foot of the hill, $(1,3)+t\,(2,-1)$. Here $x=1+2t$ and $y=3-t$. Alice added the first number and twice the second, and the clock went away:

$$x+2y=(1+2t)+2\,(3-t)=7$$

So every point of the path has $x+2y=7$. The other way round, take any point with $x+2y=7$. At which time would a walker be there? The rule $y=3-t$, read backwards, gives $t=3-y$. At this time the first number of the path is $1+2t=1+2(3-y)=7-2y$, and this is just the $x$ of our point. So the point is on the path. The path and the equation have exactly the same points. The left side is the dot product of $\mathbf n=(1,2)$ with $(x,y)$. The dot product of two arrows is 0 if they make a right angle, and here $\mathbf n\cdot(2,-1)=2-2=0$. So a step along the path does not change $x+2y$, and it stays 7 for ever. The arrow $\mathbf n$ stands at a right angle to the path and is called a **normal** of it.

![Figure 5. The path x + 2y = 7 and its normal (1, 2).](figs/05-en.svg)

## A sheet with a pencil on it

Then the first real rain began, and they went in. Over the stairs of the observatory there was a sloping glass roof, as flat as a sheet of paper. It ended at the wall, but in our thoughts it can go on and on. A flat sheet without an edge is called a **plane**.

One can describe a plane with two pens. Lay them on a sheet of paper so that both start at one point $\mathbf p$ and do not lie along one line. They are two arrows $\mathbf u$ and $\mathbf v$. With $\mathbf p+s\,\mathbf u+t\,\mathbf v$ one comes to every point of the sheet. If the pens lie along one line, one comes only to the points of this line.

But one pencil is enough, if it stands upright on the sheet. All arrows in the sheet make a right angle with it. This is the normal $\mathbf n$ of the plane, and a point $\mathbf x$ is in the plane exactly when the arrow from $\mathbf p$ to $\mathbf x$ is orthogonal to $\mathbf n$:

$$\mathbf n\cdot(\mathbf x-\mathbf p)=0$$

![Figure 6. Two ways to hold a plane: two pens in it, or one pencil upright on it.](figs/06-en.svg)

The glass roof rested on the three points $(3,0,0)$, $(0,2,0)$ and $(0,0,1)$, in metres. It is the plane

$$2x+3y+6z=6$$

Each of the three points fits: $2\cdot3=6$, $3\cdot2=6$ and $6\cdot1=6$. The three numbers in front, $(2,3,6)$, are a normal. Two arrows in the roof are $(-3,2,0)$ and $(-3,0,1)$, and their dot products with $(2,3,6)$ are $-6+6=0$ and $-6+6=0$. Each other arrow in the roof is a combination of these two, so its dot product with $(2,3,6)$ is 0 as well.

In space, one such equation is always a plane and never a line, if the three numbers in front are not all 0. For if $\mathbf p$ is one point that fits, the equation says that $\mathbf n\cdot\mathbf x$ is the same as $\mathbf n\cdot\mathbf p$, and this is the upright pencil again. Even $x+2y=7$ is a plane in space. The height $z$ is not mentioned, so it may be anything, and a wall stands on the path. To get a line in space, we need two such equations at the same time: two planes that cut each other.

## How far is it to the glass?

Outside, a lamp burned on a pole above the roof, so that people could find the observatory in the dark. It was at the point $(1,1,1)$. Oliver wanted to know its distance from the glass, because he still had the umbrella in his hand. He put the point into the equation. On the left he got $2+3+6=11$, and the roof has 6. So he said that the lamp was 5 metres away.

Everybody could see that it was less than one metre. The equation of the roof can also be written as $4x+6y+12z=12$, and then the same sum gives 10. So the 5 cannot be the distance. It depends on the length of the normal.

The shortest way from the lamp to the glass goes along the normal, for every other straight way to the glass is the longest side of a right triangle. So we need the shadow on the normal of the arrow from a point of the roof to the lamp. From $(3,0,0)$ this arrow is $(-2,1,1)$. The length of the shadow is its dot product with $(2,3,6)$, divided by the length of $(2,3,6)$:

$$\frac{2\cdot(-2)+3\cdot1+6\cdot1}{\sqrt{2^2+3^2+6^2}}=\frac{5}{7}\approx0.71$$

![Figure 7. The roof in space and from the side. The distance goes along the normal.](figs/07-en.svg)

The lamp was 71 centimetres from the glass. And the 5 on top is Oliver's 5. The dot product of $\mathbf n$ with the arrow from $\mathbf p$ to $\mathbf q$ is $\mathbf n\cdot\mathbf q-\mathbf n\cdot\mathbf p$, and for the lamp $\mathbf q$ this is $11-6$. He had only forgotten to divide by 7. With the doubled equation we get $10/14$, which is the same.

Many programs that draw a room on a screen work with lines and planes. A ray of light is a line, a wall is a plane, and the program calculates the $t$ at which the ray comes to the wall. And in the control towers of airports, people and computers ask the lines of all aeroplanes the two questions of this tale, where and when.

## The road so far

![Figure 8. From two trails to the distance from a roof.](figs/08-en.svg)

The rain drummed on the glass, and Oliver used the saucepan for a leak. Alice read to them over the noise:

::: {.verse}
**How to Hold a Line**

| A place to begin and an arrow to go,
|     And a clock that runs forward and back:
| No more do you need, if you ever would know
|     The whole of an endless white track.
|
| Two lines on a map may seem friendly and near
|     And yet in the air never meet.
| They cross on the paper. They don't cross up here:
|     They are skew, like a bridge and a street.
|
| A plane is a sheet. With two pens on it, crossed,
|     You reach every place that is there.
| Or stand up one pencil, and nothing is lost:
|     The sheet turns with it everywhere.
|
| How far is the lamp from the glass? Do not guess,
|     But walk as the pencil would lead.
| The sum with the pencil gives five. It is less:
|     Divide by its length, as agreed.
:::

On the way down Alice was still thinking about the pencil. If somebody gives us the two pens on the sheet, there must be a pencil that stands upright on both of them. We can see it. But how do we calculate it? The professor said that he would need a screwdriver for that, and that the table in his study had been waiting for one since Easter.

## The mathematical secret

> **Line** in $\mathbb R^2$ or $\mathbb R^3$: all points $\mathbf x=\mathbf p+t\,\mathbf v$, where $\mathbf v\neq\mathbf 0$ and $t$ runs through all real numbers.
>
> **Two lines** cross, are parallel, are the same line, or, in $\mathbb R^3$, are **skew**.
>
> **Plane** in $\mathbb R^3$: all points $\mathbf p+s\,\mathbf u+t\,\mathbf v$, where neither of $\mathbf u$ and $\mathbf v$ is a multiple of the other.
>
> **Plane with a normal:** all points $\mathbf x$ with $\mathbf n\cdot(\mathbf x-\mathbf p)=0$, where $\mathbf n\neq\mathbf 0$. Written out, this is $ax+by+cz=d$ with $\mathbf n=(a,b,c)$ and $d=\mathbf n\cdot\mathbf p$. In $\mathbb R^2$, $ax+by=d$ is a line.
>
> **Distance** from a point $\mathbf q$ to this plane: $\dfrac{|\mathbf n\cdot\mathbf q-d|}{\|\mathbf n\|}$.

The letter $\mathbf x$ stands for any point of the line or of the plane, and $\mathbf p$ for one point that we know. The double bars mean the length of an arrow. The single bars take away a minus sign, which appears if $\mathbf q$ is on the other side of the plane. Many school books bring $d$ to the left side and write $ax+by+cz+d=0$. Their $d$ has the opposite sign.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Line | A place, an arrow and a clock | Write a whole road in two lists |
| Skew lines | A road and the bridge above it | Know that a crossing on a map may be none in space |
| Plane with two arrows | Two pens on a sheet | Reach every point of the plane |
| Normal | The pencil that stands upright | Hold a plane with one arrow and test points |
| Distance to a plane | The straight way along the pencil | Measure from a point to a plane, and remember to divide by the length of the normal |

## Think about it

1. Is the point $(7,0,1)$ on the line $(1,3,1)+t\,(2,-1,0)$? And is the point $(3,3,1)$ on it?
2. Suppose that both aeroplanes fly at 9 kilometres and nothing else changes. Do their lines cross then? Do the aeroplanes hit each other?
3. Two planes have the normals $(1,2,2)$ and $(2,4,4)$. How do they lie?

::: {.answers}
**Answers.** 1. The first point is, with $t=3$: $1+2\cdot3=7$, $3-3=0$, and the height stays 1. The second is not. The first entry would need $t=1$, but then the second entry is 2. 2. The lines cross at $(24,10,9)$. The aeroplanes do not hit each other, because A is there after 2 minutes and B after 3. 3. The second normal is twice the first, so both pencils point in the same direction. The planes are parallel, or they are the same plane.
:::

## History notes

**A thousand feet of air.** The people who watch over the sky do not wait until two aeroplanes are at the same point. The handbook for air traffic controllers in the United States says how much height must lie between two aeroplanes on instrument flights whose ways may cross. Up to 41,000 feet this height is as a rule 1,000 feet, which is about 300 metres. Above this height it is 2,000 feet. So one trail passes over the other, and on the map we see a cross. The two ways are then skew lines: they are not parallel and have no common point.

*Source: Federal Aviation Administration, Order JO 7110.65, Air Traffic Control, chapter 4, section 5.*
