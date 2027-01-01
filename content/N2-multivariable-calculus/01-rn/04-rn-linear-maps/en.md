---
title: How Far Can It Stretch?
form: 2
quote: "The circle is still a circle. It is merely leaning against something."
by: "Oliver, on the subject of the wash"
---

It is not wise to wash a map, and Sevlumma knew it. But her map is made of cloth, and the soup had been Oliver's.

She is the mapmaker of these mountains and keeps things in order. So she washed the map in the trough behind her hut and fixed it between two wooden bars, one along the lower edge and one along the upper. The lower bar was nailed to the wall. The upper bar was not. In the night Euclid, the black cat, chose it as his bed, and the bar slid to the right under him. In the morning the map was dry, and it leaned.

The ink had held, and the soup had held too. It had been a round spot, with the radius of one square. Now it was an egg. The squares had become crooked, and the road to the customs hut was plainly longer than before. Sevlumma did not ask who had done it. She asked what one may still believe on such a map: how much longer can a road on it have become, at worst?

## What the bar does to an arrow

Alice put her finger on the middle of the spot and looked at the threads that run from west to east. The thread through her finger she counted as the one that had stayed. The thread $1$ square above had slid $1$ square to the east, the thread $2$ squares above had slid $2$, and the threads below had slid to the west in the same way. North had stayed north. So the arrow $(x,y)$ has become $(x+y,y)$.

| Arrow before the wash | After it | Length before | Length after |
|---|---|---:|---:|
| $(1,0)$, one east | $(1,0)$ | $1$ | $1$ |
| $(0,1)$, one north | $(1,1)$ | $1$ | $\sqrt2\approx1.414$ |
| $(3,4)$, the road to the customs hut | $(7,4)$ | $5$ | $\sqrt{65}\approx8.06$ |

![Figure 1. The map before and after the night. The spot of soup was a disc and is now a leaning oval.](figs/01-en.svg)

Such a machine for arrows is an old friend from the algebra of A1. It is a **linear map**: a sum of two arrows becomes the sum of what they become, and a doubled arrow becomes double. That is why one may write down the whole night in four numbers. The first column says where $(1,0)$ goes, and the second says where $(0,1)$ goes:

$$A=\begin{bmatrix}1&1\\0&1\end{bmatrix},\qquad A\mathbf x=(x+y,\,y).$$

It is also why the question is not hopeless. There are endlessly many roads, but a road of $5$ squares is stretched by the same factor as the road of $1$ square in the same direction. So it is enough to ask all arrows of length $1$. Their tips lie on the edge of the spot, and the oval shows at once what has become of them. For the first time the soup was of use, and Oliver said so.

## Ask the one in the middle

"Then it is the north," said Oliver. "East has stayed at $1$. North has $1.414$. There are no other directions."

It sounds sensible, since all arrows are made of east and north. Alice asked one that lies between them all the same. The arrow exactly to the north-east with the length $1$ is $\frac1{\sqrt2}(1,1)$. It becomes $\frac1{\sqrt2}(2,1)$, and that has the length $\sqrt{\frac52}\approx1.581$. That is more than north.

The reason is in the sliding. An arrow to the north is pushed sideways, and sideways does little for its length. An arrow to the north-east already points partly to where the bar pulls. But an arrow that leans too far over has little height, and it is by its height that the bar gets hold of it. So somewhere between there must be a best direction.

![Figure 2. The length after the wash of an arrow that had the length 1, for each direction from east over north to west.](figs/02-en.svg)

The top of the curve lies near $58.3°$, and the number there is about $1.618$. One can also catch it without a curve. Look for a number $g$ with $1+g=g^2$; it is $g=\frac{1+\sqrt5}2\approx1.618$. Now wash the arrow $(1,g)$. It becomes $(1+g,g)=(g^2,g)=g\,(g,1)$, and $(g,1)$ is as long as $(1,g)$. So this arrow has become exactly $g$ times as long. And no arrow does better, for the length after the wash is $\sqrt{(x+y)^2+y^2}$, and if one multiplies out, one finds

$$g^2(x^2+y^2)-\bigl((x+y)^2+y^2\bigr)=g\left(x-\frac yg\right)^2.$$

On the right stands a square, and it is not below $0$.

::: {.verse}
**The Arrow in the Middle**

| "The east is as it was," he said.
|     "The north has grown, but so
| Have I since spring. It's no great thing.
|     Now may I please let go?"
|
| "Between the two," said Alice, "lies
|     A way you didn't try.
| It has grown more than north and east
|     And did it on the sly."
|
| You ask the east, you ask the north,
|     They tell you what they know.
| The longest arrow lies between,
|     Where no one thought to go.
:::

## One number for the whole night

The largest length that an arrow of length $1$ can get is called the **operator norm** of the machine, and it is written $\lVert A\rVert$. Here it is $g\approx1.618$. In Chapter 13 of A1, at the three machines of Alice, a circle became an ellipse, and the longest half-diameter of this ellipse was the largest singular value. That is the same number.

What does one get for it? A promise for all arrows at once:

$$\lVert A\mathbf x\rVert\le\lVert A\rVert\,\lVert\mathbf x\rVert.$$

The road to the customs hut was $5$ long, and so after the wash it is at most $1.618\cdot5=8.09$ long. In fact it is $8.06$. That road had nearly the worst direction that there is.

The promise can be turned round. If one pushes the bar back, $(x,y)$ becomes $(x-y,y)$, and this machine too has the largest factor $g$: it is the same pull in the mirror. So a road that now measures $L$ was before at most $1.618\cdot L$ long, and at least $L/1.618$. Sevlumma wrote this into the margin of the map. It is not an exact map any more, but one knows how wrong it can be, and of how many maps can one say that?

The promise holds for the walk between two places as well, because $A\mathbf x-A\mathbf y=A(\mathbf x-\mathbf y)$. Two stones that lie at most $0.01$ squares apart, a metre on the ground, lie after the wash at most $0.01618$ squares apart on the map. Whatever is near stays near. No pull of this kind can tear two neighbours from each other.

![Figure 3. The longest and the shortest arrow of the oval. Before the wash both had the length 1.](figs/03-en.svg)

The shortest arrow on the oval has the length $1/g\approx0.618$. That is the edge at which the cloth has become narrow. The cloth has not become more: the area of each square has stayed the same, and so the longest times the shortest gives $1$.

## Without looking for the best one

To find the best direction is work, and with four mules one cannot draw a curve over all directions. Often a number that is surely large enough will do, and it lies ready in the four numbers of the machine. The first number of $A\mathbf x$ is the dot product of the first row with $\mathbf x$. By the inequality of Cauchy and Schwarz its square is at most the squares of the row added up, times $\lVert\mathbf x\rVert^2$. It is the same for the second row. So one squares all the numbers of the machine, adds them, and takes the root:

$$\lVert A\rVert\le\sqrt{1^2+1^2+0^2+1^2}=\sqrt3\approx1.732.$$

This works for each table of numbers, with any number of rows and columns. It also shows that there is no linear map from $\mathbb R^n$ to $\mathbb R^m$ that stretches without limit.

![Figure 4. What we knew about the largest factor, one step after the other.](figs/04-en.svg)

"Or one takes the largest number in the table," said Oliver. "Here it is $1$, and that is quicker." It is quicker, but it is too small, and with more mules it gets worse. Four huts lie along one path. Each evening each hut writes down how many sacks the four mules have carried together. This machine has four rows, and each is $1,1,1,1$. Now somebody counts one sack too many for each mule. The mistake $(1,1,1,1)$ has the length $2$. In the books of the huts it is $(4,4,4,4)$, with the length $8$. All the numbers in the table are $1$, and the mistake has become $4$ times as long.

| What one takes | For the washed map | For the four huts |
|---|---:|---:|
| The largest number in the table: may be too small | $1$ | $1$ |
| The operator norm: exact | about $1.618$ | $4$ |
| The root of all squares: surely enough | about $1.732$ | $4$ |

## Two nights, and an endless one

Suppose that two machines work one after the other. The first makes an arrow at most $\lVert A\rVert$ times as long, the second makes the result at most $\lVert B\rVert$ times as long, and so together it is at most $\lVert B\rVert\,\lVert A\rVert$ times. "At most" is meant seriously here. The wash and the pushing back have the factor $1.618$ each, and the product is about $2.618$. But whoever does both has the old map again, and its factor is $1$. The worst arrow of the one machine need not be the worst of the other.

If two machines pull at the same arrow and one adds the results, then the factor is at most $\lVert A\rVert+\lVert B\rVert$; that is the triangle inequality for each single arrow. A machine with the factor $0$ makes $\mathbf 0$ out of each arrow. So this number keeps the three rules of the customs officer, by which one knows an honest ruler. One can measure machines as one measures walks.

It works because the machines are linear. The rule "write down the square of the number" makes $10$ into $100$, which is $10$ times as much, and $100$ into $10000$, which is $100$ times as much. Here each factor is beaten by a larger one. And even a linear machine can be without such a number if there is no end to the directions. Take a wavy field of snow, with waves of the height $1$, and a machine that tells how steep it is at each place. It is linear: for a field twice as high it says twice as steep. But one can put the waves closer and closer together. Their height stays $1$, and the steepest place becomes as steep as you like.

![Figure 5. Waves of the same height. One, two and five of them on the same piece of ground, and how steep the steepest place is.](figs/05-en.svg)

In $\mathbb R^n$ this cannot happen, because there are $n$ directions and no more. That is one of the reasons why this volume takes place there.

## The road so far

![Figure 6. From a leaning circle to a number with which one can make promises.](figs/06-en.svg)

Sevlumma did not wash the spot out a second time. She drew a thin line round it. Whoever takes up the map sees the oval first and knows in which direction it lies, and how much. Beneath it stands in the small writing of Professor Abel:

::: {.verse}
**Notice to the Traveller**

| This map was straight. It had a wash,
|     And then it had a cat.
| The roads are longer than they were,
|     Or shorter, come to that.
|
| But by how much? We asked them all
|     By asking just a ring.
| Here stands the worst that can be done
|     To any road or thing.
|
| So near is near, as near it was,
|     And far is far, about.
| The oval is a spot of soup.
|     Please do not wash it out.
:::

On a map an arrow has two numbers, and a road is soon written down. On the next morning they were to go up to the slopes. A slope goes on to all sides, and on each there is room for more arrows than anybody can count. How does one write down a whole slope, if the book has only one line for it?

## The mathematical secret

> **Linear map** from $\mathbb R^n$ to $\mathbb R^m$: a rule $A$ with $A(\mathbf x+\mathbf y)=A\mathbf x+A\mathbf y$ and $A(c\,\mathbf x)=c\,A\mathbf x$. It is given by a matrix with $m$ rows and $n$ columns; column $j$ is $A\mathbf e_j$.
>
> **Operator norm:** $\lVert A\rVert$ is the largest of the numbers $\lVert A\mathbf x\rVert$ for all $\mathbf x$ with $\lVert\mathbf x\rVert\le1$.
>
> **The promise:** $\lVert A\mathbf x\rVert\le\lVert A\rVert\,\lVert\mathbf x\rVert$ for each $\mathbf x$, and $\lVert A\rVert$ is the smallest number for which this is true. Therefore $\lVert A\mathbf x-A\mathbf y\rVert\le\lVert A\rVert\,\lVert\mathbf x-\mathbf y\rVert$.
>
> **Bounds from the matrix:** $\max_{i,j}\lvert a_{ij}\rvert\le\lVert A\rVert\le\sqrt{\sum_{i,j}a_{ij}^2}$.
>
> **Rules:** the operator norm is a norm on the matrices with $m$ rows and $n$ columns, and $\lVert BA\rVert\le\lVert B\rVert\,\lVert A\rVert$ if first $A$ and then $B$ works.

Here $\mathbf e_j$ is the arrow with $1$ in place $j$ and $0$ elsewhere, $a_{ij}$ is the number in row $i$ and column $j$, and the sign $\sum_{i,j}$ says that one adds over all places of the matrix. That a largest number is really reached, and does not only come nearer and nearer, was shown in Chapter 13 of A1 with the singular values. The handbook therefore writes $\sup$, the least upper bound, and means the same number.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Linear map | A bar slides, and all threads go with it | Know all arrows from a few |
| Operator norm | The longest arrow of the oval | Say how much the worst road is stretched |
| The promise | The note in the margin of the map | Judge true lengths, and mistakes too |
| Near stays near | Two stones that are not torn apart | Use linear maps without fear |
| Bound from the matrix | The root of all squares | Be on the safe side without searching |
| Two machines | A wash and a push back | Multiply factors, and say "at most" |

## Think about it

1. A machine makes $(x,y)$ into $(3x,-5y)$. What is its operator norm? What is it for a machine that only turns the map?
2. For the machine $(x,y)\to(x+2y,\,2x+y)$, between which two numbers does the operator norm lie by the bounds from the matrix? Try the arrow $(1,1)$.
3. On the washed map a path measures $3$. Oliver says that it was certainly shorter before. Is he right?

::: {.answers}
**Answers.** 1. It is $5$, reached at $(0,1)$: the length is $\sqrt{9x^2+25y^2}$, and that is at most $5\sqrt{x^2+y^2}$. A turn leaves all lengths as they are, and its norm is $1$. 2. Between $2$ and $\sqrt{1+4+4+1}=\sqrt{10}\approx3.16$. The arrow $(1,1)$ becomes $(3,3)$ and so $3$ times as long. The norm is therefore at least $3$, and in truth it is $3$. 3. No. It was between $3/1.618\approx1.85$ and $3\cdot1.618\approx4.85$. A path in the direction of the shortest arrow of the oval has become shorter.
:::

## History notes

**An ellipse at each place.** Nobody can press the round Earth flat without stretching it. In 1859 and 1881 Nicolas Auguste Tissot published a study of how much a map of the Earth distorts. He thought of a small circle around a place on the Earth, so small that it has no size worth speaking of. On the map it becomes an ellipse. Its long and its short axis tell how much lengths are stretched at this place at most and at least. Today one finds rows of such ellipses on printed maps. Sevlumma needs only one, for a linear map stretches in the same way at each place.

*Source: John P. Snyder, "Map Projections: A Working Manual", U.S. Geological Survey Professional Paper 1395, 1987, chapter 4.*

**A bench in the park.** In the spring of 1916 Hugo Steinhaus was walking through a park in Kraków and heard the words "Lebesgue measure" from a bench. Two young men sat there, Stefan Banach and Otto Nikodym. Steinhaus told Banach of a question on which he was working without success, and after a few days Banach had the main idea for the answer. In 1922 he wrote about spaces whose points may be functions, with a norm that keeps the three rules. In such spaces there is no end to the directions, and there one must ask each linear machine whether it has a largest factor.

*Source: J. J. O'Connor and E. F. Robertson, "Stefan Banach", MacTutor History of Mathematics; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (N)", MacTutor.*
