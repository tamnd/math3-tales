---
title: Rope around the Hut
form: 2
quote: "I like a round house. Nobody can tell you to stand in the corner."
by: "Perhaps, the mule, in a free translation"
---

The round hut beside the tower had no corner at all, not even one for the broom. Barsev, the mule driver, often slept in it. His carrying pole just fitted across, through the middle from wall to wall. So the pole shall be our measure today. The hut is $1$ wide, and its wall is $\frac12$ away from the middle. How long is the wall, once round?

Oliver knew it without looking: three. One to go there, one to come back, and one for the bend. The others laid Barsev's rope round the wall and then measured the rope with the pole. It was three poles and a bit. Barsev pulled harder, and the bit got smaller. His mule Perhaps leaned against the rope, and it got larger again. Which of these bits was the right one? The rope could not tell them. Alice remembered 3.2: one measures with straight pieces.

## The rope inside

She sent Oliver into the hut with six nails and a string. He put the nails into the wall at equal distances and pulled the string tight from nail to nail. From the middle of the hut one sees six equal triangles. Each has the angle $360^\circ:6=60^\circ$ in the middle and two sides of length $\frac12$. So it has three equal sides, and every piece of string is $\frac12$ long. Six pieces make exactly $3$.

"Three!" called Oliver through the window. He had been right, he said, about the string.

About the wall he was wrong. Each piece of string is a short cut, and the wall goes the long way round. So the wall is longer than $3$.

For more nails one needs half a triangle. Figure 1 shows it on the right. A line from the middle of the hut cuts one of the six triangles in two halves, and each half has a right angle. Its angle in the middle is $30^\circ$, and its longest side is $\frac12$. So half a piece of string is $\frac12\sin30^\circ=\frac14$. With $n$ nails the angle is $360^\circ:n$, and half of it is $\frac{180^\circ}n$. Then half a piece is $\frac12\sin\frac{180^\circ}n$. The string has $2n$ such halves, so its length is $n\cdot\sin\frac{180^\circ}n$.

## The rope outside

Now a rope was needed that is surely too long. Barsev drove six posts into the ground around the hut, in such a way that the rope, pulled tight from post to post, just touched the wall in the middle of each piece. From the middle of the hut to such a touch it is $\frac12$, and from there along the rope to the post it is $\frac12\tan30^\circ$. So a piece has the length $\tan30^\circ\approx0.5774$, and six pieces have $3.4641$.

![Figure 1. Left, the hut from above, with the string over six nails and the rope round six posts. Right, one sixth of it, enlarged. Half a piece of string and half a piece of rope belong to the same angle of 30°.](figs/01-en.svg)

Is the outer rope really longer? "It is outside" would not be a reason, for a wall with many folds may be longer than the fence around it. But look at the floor. Oliver's string cuts triangles out of it, like slices of a cake. Put together, they have the area $\frac12$ times their height times the length of the string. Now take more and more nails. The string comes to the length of the wall, because that is what 3.2 calls the length. The height comes to $\frac12$. The strip between string and wall gets as thin as one likes, so the triangles come to the whole floor. Therefore the area of the floor is $\frac12\cdot\frac12=\frac14$ times the length of the wall.

The ground inside the rope consists of six triangles of the height $\frac12$. So its area is $\frac14$ times the length of the rope. The floor lies inside this ground and does not fill it. Therefore the wall is shorter than the rope.

![Figure 2. Left, the floor in slices, each almost a triangle of height 1/2. Right, the ground inside the rope in six true triangles of height 1/2.](figs/02-en.svg)

So the wall is caught between $3$ and $3.4641$. Oliver was caught as well, for the rope ran across the door.

## Twice as many

He asked how long this would take. "Until the two ropes agree," said Barsev, and that was not kind. They took twelve nails and twelve posts. For this one needs $\sin15^\circ$ and $\tan15^\circ$, and nobody had them with him. But there is a rule that makes the two new lengths from the two old ones, and it needs only a square root. Let $a_n$ be the length of the string with $n$ nails, and $b_n$ the length of the rope with $n$ posts.

$$b_{2n}=\frac{2\cdot a_n\cdot b_n}{a_n+b_n},\qquad a_{2n}=\sqrt{a_n\cdot b_{2n}}.$$

It comes from the formulas for half an angle, and we take it on trust. With six corners we had $a_6=3$ and $b_6\approx3.4641$. So for twelve the outside is $\frac{2\cdot3\cdot3.4641}{6.4641}\approx3.2154$, and the inside is $\sqrt{3\cdot3.2154}\approx3.1058$. And so they went on, Oliver with the string and Barsev with the rope.

| Corners | String inside | Rope outside | Gap |
|---:|---:|---:|---:|
| 6 | 3.0000 | 3.4641 | 0.4641 |
| 12 | 3.1058 | 3.2154 | 0.1096 |
| 24 | 3.1326 | 3.1597 | 0.0270 |
| 48 | 3.1394 | 3.1461 | 0.0067 |
| 96 | 3.1410 | 3.1427 | 0.0017 |

![Figure 3. The two lengths for each number of corners. Right, the same from 24 corners on, 16 times as high. From below and from above they close in on one number.](figs/03-en.svg)

With each doubling the gap shrinks to about a quarter. The two ropes never agree, not with a thousand corners either, for a string always cuts a little and a rope always sticks out a little. But only one number has room between all the pairs. That is the length of the wall, and it is called $\pi$. After four more doublings, with $1536$ corners, both lengths begin with $3.14159$, and so $\pi$ begins like this too. Nobody needs $1536$ nails for that, only the rule. Oliver was allowed to come out under the rope.

::: {.verse}
**Two Ropes**

| The string inside takes shorter ways
|     Than any bending wall.
| The rope outside goes wide, and pays
|     For corners, posts and all.
|
| With twice the posts the gap grows thin,
|     A quarter stays, no more.
| One number keeps its place within
|     And had it long before.
:::

## The rope in steps

Outside, Oliver had an idea of his own. He put a square of rope round the hut, four posts, each side as long as the pole. Its length is $4$. Then he pushed in each corner until the corner touched the wall. The rope now had more corners, but it was still $4$ long, because a push only changes the order of the pieces. He pushed in the new corners too, and then the newer ones.

![Figure 4. A rope of length 4, after no push, after one round of pushes, and after three. It comes as close to the wall as one likes, and its length stays 4.](figs/04-en.svg)

In the end the rope lay so close to the wall that no sheet of paper went in between. Is the wall $4$ long? Alice looked at a single piece. It goes north or south, or it goes east or west, and almost nowhere does the wall go that way. A rope tells the length only if its pieces also come near the wall in their direction. With $96$ posts no piece is turned against the wall by more than $180^\circ:96\approx1.9^\circ$. In the steps one piece goes north and the next one goes west, and at least one of the two is wrong by $45^\circ$ or more, however small they are. So the fault of each piece stays as large a part of it as before, and the small faults add up to $4-3.14159\approx0.86$.

## Once round on foot

There is a way without any rope, and it is 3.2 again: add up the speed. The mule walks along the wall by the clock $t$, and at the time $t$ she is at $(\frac12\cos t,\ \frac12\sin t)$. Her velocity is $(-\frac12\sin t,\ \frac12\cos t)$, and its length is always $\frac12$, because $\sin^2t+\cos^2t=1$. In N1 Chapter 16 we saw that this clock needs exactly $2\pi$ for one round. So the wall is $\frac12\cdot2\pi=\pi$ long.

This says something new. In N1 the number $\pi$ had nothing to do with huts. There the cosine was an endless sum, $\cos t=1-\frac{t^2}2+\frac{t^4}{24}-\dots$, and $\pi$ was twice the first positive number at which this sum is $0$. Only now do we know that this number and the one between the ropes are the same.

## An angle is a length

On a circle of radius $1$ it gets better still. There the walker $(\cos t,\ \sin t)$ has the speed $1$. So the clock is at the same time the number of metres, the arc parameter of 3.3. After the angle $t$ one has walked the length $t$. In **radians** an angle simply is the length of its arc on the circle of radius $1$.

| Angle in degrees | 360 | 180 | 90 | 60 | about 57.3 |
|---|---:|---:|---:|---:|---:|
| Length of the arc, radius 1 | 6.283 | 3.142 | 1.571 | 1.047 | 1 |

It is the same with the angle between two arrows in A1. The arrows $(1,0)$ and $(0.6,\,0.8)$ have the length $1$ and the dot product $0.6$. So the angle between them has the cosine $0.6$, and it is about $0.927$. Lay a rope along the circle from the one tip to the other, the shorter way. It is about $0.927$ long.

![Figure 5. A circle of radius 1. The arc from the tip of the one arrow to the tip of the other is as long as the angle says.](figs/05-en.svg)

And on a circle of radius $r$? There everybody is $r$ times as fast. So an arc with the angle $\theta$ has the length $r\theta$, and once round makes $2\pi r$. Divided by the width $2r$ this is always $\pi$, for the lid of a barrel as for the watchtower. By 3.4 such a circle has the bend number $\frac1r$, and $\frac1r\cdot2\pi r=2\pi$. Whoever walks round it once has turned once, whatever its size.

## The road so far

![Figure 6. Two ropes catch the wall, the speed gives its length exactly, and then angles are lengths too.](figs/06-en.svg)

Barsev hung the rope on the saddle and laid the pole over his shoulder. "That is the nice thing about a round wall," he said. "One turns all the time, and after one turn one is home." Oliver thought about that. He had walked many ways on which he had turned a lot and was not home. Suppose someone gives you a road cut into pieces, some straight, some bent. Can you see from the pieces whether the way leads home?

## The mathematical secret

> **Length of an arc.** For $0\le\theta\le2\pi$ the arc $(\cos t,\ \sin t)$, $0\le t\le\theta$, has the length $\theta$. So the circle of radius $1$ has the length $2\pi$, where $\pi$ is twice the first positive zero of the cosine.
>
> **Circle of radius $r$.** An arc with the angle $\theta$ has the length $r\theta$, the whole circle $2\pi r$. Divided by the diameter $2r$ this is $\pi$, for each circle.
>
> **Between two ropes.** For a circle of diameter $1$ and each $n\ge3$
>
> $$n\sin\frac\pi n<\pi<n\tan\frac\pi n,$$
>
> and both sides come to $\pi$ as $n$ grows.

How to read the signs: $\theta$ is the Greek letter theta, here an angle in radians. In the box $\frac\pi n$ is the angle that we called $\frac{180^\circ}n$ in the story, because $180^\circ$ are $\pi$ radians. On the left stands the string inside with $n$ corners, on the right the rope outside.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| String inside | Cuts each bend | Get a number that is surely too small |
| Rope outside | Touches the wall in the middle of each piece | Get a number that is surely too large |
| Doubling | The gap shrinks to about a quarter | Know how good a number is |
| Rope in steps | Close to the wall, but in the wrong direction | Compare directions before one compares lengths |
| Walk with speed $1$ | The clock shows metres | Measure an angle as a length |
| $2\pi r$ | $r$ times as fast, in the same time | Measure every circle |

## Think about it

1. How long is the quarter of a circle of radius $3$ from $(3,0)$ to $(0,3)$? Compare it with the straight way.
2. Use four nails inside the hut and four posts outside. Between which numbers does this catch $\pi$?
3. Barsev ties a rope round the hut that keeps $0.1$ of the pole away from the wall everywhere. How much longer than the wall is it? How much longer would it be round the watchtower, again $0.1$ away?

::: {.answers}
**Answers.** 1. The angle is $\frac\pi2$, so the arc has the length $3\cdot\frac\pi2\approx4.71$. The straight way is $3\sqrt2\approx4.24$. 2. Inside a piece is $\sin45^\circ$, and the string is $4\sin45^\circ=2\sqrt2\approx2.83$. Outside it is $4\tan45^\circ=4$. So $2.83<\pi<4$. 3. The radius grows by $0.1$, so the length grows by $2\pi\cdot0.1\approx0.63$. For the tower it is the same $0.63$. The old radius falls out of the difference.
:::

## History notes

**Ninety-six corners.** Archimedes caught the circle between two polygons with $96$ sides, one inside and one outside. The result stands in his work "Measurement of the Circle": $\pi$ lies between $3\frac{10}{71}$ and $3\frac17$. He had neither our decimal numbers nor formulas with sine and tangent, and he found the rule for doubling from figures alone. Compare the last line of the table in the tale: $3\frac{10}{71}\approx3.1408$ is a little below $3.1410$, and $3\frac17\approx3.1429$ a little above $3.1427$.

*Source: J. J. O'Connor and E. F. Robertson, "Archimedes of Syracuse" and "A history of Pi", MacTutor History of Mathematics Archive.*

**The fencing teacher.** Ludolph van Ceulen (1540 to 1610) taught mathematics and fencing. In Delft the town gave him a church for his fencing school. He could read neither Latin nor Greek, and friends translated important texts for him. With polygons of $2^{62}$ sides he calculated $35$ places of $\pi$. His tombstone in Leiden showed two numbers, one below $\pi$ and one above. The stone got lost, and since the year 2000 a new one stands there. In Germany $\pi$ was called the Ludolphine number for a long time.

*Source: J. J. O'Connor and E. F. Robertson, "Ludolph Van Ceulen", MacTutor History of Mathematics Archive.*
