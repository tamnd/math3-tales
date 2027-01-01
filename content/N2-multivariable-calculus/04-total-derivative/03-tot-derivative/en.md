---
title: A Board on the Snow
form: 2
quote: "I do not mind being stood on. I only ask to be laid down properly first."
by: "A board, the third from the left, behind the hut"
---

Snow is soft, and it is wet, and for the second reason Edmund sold boards to sit on.

They leaned in a stack behind the door. Each of them carried the stamp FITS, for Edmund tested his boards. Behind the hut, on a smooth slope, stood a stake. He laid the board against the foot of the stake and looked at the gap between wood and snow. Nearer to the stake the gap got smaller, and at the stake it was $0$. Then he stamped. He did this twice for each board, and no board had ever failed.

Professor Abel bought one, took his seat beside the stake, and admired the view.

"From near enough," he said, "every smooth slope looks like a ..." And then he was gone, in the middle of the sentence, and the board with him. They heard the rest of it from further down.

He came back up with snow in his sleeves and blamed the board. But it had the stamp. What does it mean that a board fits a slope?

## A slope that one can calculate

Edmund had measured the ground behind the hut. This slope has its own map, with a corner of the fence at $(0,0)$. One unit to the side is ten metres, $x$ goes to the east, and $y$ to the north. The height in metres is simple:

$$\text{height at }(x,y)=x\,y$$

The stake stands at $(2,1)$, where the height is $2$ metres. If one goes $h$ units further to the east and $k$ units further to the north, one is at the height $(2+h)(1+k)$. For the step $(0.1,\ 0.1)$ that is $2.1\cdot1.1=2.31$ metres.

A flat board through the foot of the stake is described by two tilts. The board of the Professor was at the height $2+h+k$: it climbed by one metre for each unit to the east and by one metre for each unit to the north. In the stack was another, of the height $2+h+2k$, which climbs by two metres for each unit to the north. Figure 1 shows this second board.

![Figure 1. The slope behind the hut with the second board, 2 + h + 2k, at the stake S, and the map. The thin lines on the map join places of equal height on the snow, and the blue straight lines do the same on the board. The northeast and the southwest corner of the board lie under the snow. On the left they are only dashed.](figs/01-en.svg)

## Edmund's test and Alice's test

Let us walk to the northeast, with equal steps to the east and to the north, and look at the Professor's board. The gap is the difference between the two heights.

| Step | Height of the snow | Height of the board | Gap | Gap divided by distance |
|---|---:|---:|---:|---:|
| (1, 1) | 6 | 4 | 2 | 1.414 |
| (0.1, 0.1) | 2.31 | 2.2 | 0.11 | 0.778 |
| (0.01, 0.01) | 2.0301 | 2.02 | 0.0101 | 0.714 |

Edmund had always looked at the fourth column. There the numbers go to $0$, and so he had stamped. But they go to $0$ for every board that touches the foot of the stake, even for one that stands up like a ladder. The gap gets small because one comes near, and that says nothing in favour of the board.

Alice asked another question: how large is the gap when one compares it with the distance from the stake? The step $(0.1,\ 0.1)$ is about $0.1414$ long, as Pythagoras says, and $0.11$ divided by $0.1414$ is about $0.778$. This is the last column, and it does not go to $0$. It settles near $0.707$. Between the wood and the snow there stays a wedge, and it does not close. On a wedge one slides.

Now the other board:

| Step | Height of the snow | Height of the board | Gap | Gap divided by distance |
|---|---:|---:|---:|---:|
| (1, 1) | 6 | 5 | 1 | 0.707 |
| (0.1, 0.1) | 2.31 | 2.30 | 0.01 | 0.0707 |
| (0.01, 0.01) | 2.0301 | 2.03 | 0.0001 | 0.00707 |

One takes a tenth of the distance, and the gap becomes a hundredth. So the last column goes to $0$: the wedge closes. For other slopes it need not be a hundredth. It is enough that the gap shrinks so much faster than the distance that the last column goes to $0$.

![Figure 2. The cut to the northeast through the stake, seen with a naked eye, through a glass that makes everything 10 times as large, and through one of 100 times. The snow is black. The wrong board keeps its wedge in each glass. The right board and the snow become one line.](figs/02-en.svg)

So a small gap is not enough. It must be small **compared with the distance**. Edmund wrote that on the wall.

::: {.verse}
**How to Buy a Board**

| To touch the snow deserves no praise:
| A ladder does it, many ways.
| So take a step and look below,
| And measure wood against the snow.
| Then take a step a tenth the size
| And trust your ruler, not your eyes.
| One tenth the gap? Then let it lie.
| Far less each time? That board you buy.
:::

## All ways at once

But that was one direction. The ant of 4.2 had taught them to be careful. Must they try the north too, and every other direction, and all the bent ways?

One calculation does it for all of them:

$$(2+h)(1+k)=\underbrace{2+h+2k}_{\text{the board}}+\underbrace{h\,k}_{\text{the gap}}$$

The height of this slope is the area of a rectangle, and the picture shows what each part is.

![Figure 3. The height as an area. The rectangle has the sides 2 and 1. If the sides grow by h and k, two strips are added, h · 1 and 2 · k. They are the board. The little corner h · k is the gap.](figs/03-en.svg)

So after any step $(h,k)$ the gap is exactly $hk$. Let $d$ be the distance $\sqrt{h^2+k^2}$ that one has gone from the stake. Without their signs, both $h$ and $k$ are at most $d$. So the gap is at most $d\cdot d$, and divided by the distance it is at most $d$.

The direction does not occur in this. Within $0.01$ of the stake the last column is at most $0.01$, for a person who walks to the east, and for an ant on a parabola. There is one "near" for all of them together, and this is what the models of 4.2 could not offer.

![Figure 4. The gap divided by the distance, for 24 directions. For the right board one sees only four blue lines, because many directions share a line. The steepest is the way to the northeast, and all go to 0 inside the coloured part. The orange line is the wrong board on the same way to the northeast.](figs/04-en.svg)

Now one can say what a derivative is on a slope with many directions. **A board fits at a place if the gap, divided by the distance from the place, goes to 0 when the distance goes to 0, and this for all ways at once. The rule of its rise, here $h+2k$, is called the total derivative at this place.** One also calls it the differential, or the Fréchet derivative. The fitting board itself, thought of as a whole plane, is the **tangent plane** of the slope at this place.

## There is only one

How does one find the tilts $1$ and $2$? One does not have to try board after board. Suppose that a board does fit, and walk only to the east. The gap becomes small compared with the way. So the slope of the snow to the east and the tilt of the board to the east cannot differ, or there would remain a wedge. To the north it is the same.

So the tilts of a fitting board are the partial derivatives. With $y$ held still, the height $xy$ has the slope $y$, which is $1$ at the stake. With $x$ held still it has the slope $x$, which is $2$. At one place there is at most one board that fits. The two slopes name the candidate, and the last column decides whether it fits.

Oliver's law gets its reason too. On a flat board tilts add: $0.6$ to the east and $0.8$ to the north give a rise of $0.6\cdot1+0.8\cdot2=2.2$. Since in this direction too no wedge remains between board and snow, the snow has the same slope, $2.2$. The stamp *Two slopes know everything* had been right wherever a board fits.

With such a board one can also calculate in one's head. What is $2.03\cdot1.02$? The board says $2+0.03+2\cdot0.02=2.07$. The true number is $2.0706$.

## Where no board fits

If a board fits, there is no jump at that place. For when one comes near, the board comes near to its own height at the foot of the stake, the gap goes to $0$, and so the snow comes near to this height as well. Both models of 4.2 jump at the middle. So no board fits there, and no certificate will change this.

The other way round it is not true. The tip of a tent has no jump. Let it be round and as steep as this: for each metre that one goes away from the tip, one goes down by one metre.

![Figure 5. The tip T of a tent, cut from west to east. Below the level board the gap is as large as the distance. If one tilts the board to one side, it gets worse on the other.](figs/05-en.svg)

Under a level board the gap is as large as the distance, so the quotient is $1$, at a metre and at a millimetre. If one tilts the board until it lies better on the east side, the wedge on the west side gets wider. So whatever the tilt is, the quotient is at least $1$ on one of these two ways, and one bad way is enough to refuse a board. The tip of a tent has no board.

Boards can also be added. Suppose that one board fits the ground, and another fits the depth of the fresh snow on it. Then their sum fits the new surface, because its gap is at most the two gaps together. And if a place has several numbers, for example a height and a temperature, each number gets a board of its own.

| At the place | Does a board fit? |
|---|---|
| The two slopes give a candidate, and gap divided by distance goes to 0 | yes, and only this one |
| The gap goes to 0, but gap divided by distance does not | not this board |
| The ground jumps | no board |
| The ground has no jump | one has to test |

## The road so far

![Figure 6. What one asks a board, and in which order.](figs/06-en.svg)

Edmund took all boards out of the stack again. He scratched off the old stamp, and on each he put a new one: FITS AT, with an empty line for the place. For at the next stake, at $(3,1)$, the same board would have a wedge again.

He had not finished when a lady came in with a question about a tablecloth. Her table was round, and she wanted to know where each thread of a cloth with straight edges would lie on it. A board tells one height for each place. But what does one do if a place goes to a place?

## The mathematical secret

> Let $f$ give a number to each place near $\mathbf a=(a,b)$, and let $\mathbf h=(h,k)$ be a step with the length $\lVert\mathbf h\rVert=\sqrt{h^2+k^2}$.
>
> $f$ is **differentiable** at $\mathbf a$ if there are two numbers $p$ and $q$ with
>
> $$\lim_{\mathbf h\to\mathbf 0}\frac{\bigl|f(\mathbf a+\mathbf h)-f(\mathbf a)-(ph+qk)\bigr|}{\lVert\mathbf h\rVert}=0$$
>
> The linear rule $Df(\mathbf a)(h,k)=ph+qk$ is the **total derivative** of $f$ at $\mathbf a$.
>
> **If it exists, there is only one.** Then $p=\frac{\partial f}{\partial x}(\mathbf a)$ and $q=\frac{\partial f}{\partial y}(\mathbf a)$, the directional derivative along each arrow $\mathbf u$ of length $1$ is $Df(\mathbf a)\mathbf u$, and $f$ is continuous at $\mathbf a$.

How to read the signs: $f(\mathbf a)+ph+qk$ is the height of the board after the step $\mathbf h$, and the numerator is the gap. $\mathbf h\to\mathbf 0$ means that the step gets short in any way whatever, also along a bend. $Df(\mathbf a)$ is read "D f at a". With more than two variables there are more tilts, one for each variable.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A board fits | The wedge closes in every glass | Know whether there is a derivative |
| Gap divided by distance | A tenth of the way, and much less than a tenth of the gap | See the difference between touching and fitting |
| Only one board | The two slopes give its tilts | Nobody has to search |
| No jump is not enough | The tip of a tent | Know a place without a board |

## Think about it

1. Find the board for the height $xy$ at the place $(3,1)$. How large is the gap after the step $(h,k)$?
2. Show that for the height $x^2+y^2$ a board fits at $(1,2)$. What are its tilts, and what is the gap?
3. A board touches the slope at a stake. After a step of length $0.1$ the gap is $0.05$, after a step of length $0.01$ it is $0.005$, and so on. Does the board fit?

::: {.answers}
**Answers.** 1. $(3+h)(1+k)=3+h+3k+hk$. The board is $3+h+3k$, and the gap is again $hk$. 2. $(1+h)^2+(2+k)^2=5+2h+4k+h^2+k^2$. The tilts are $2$ and $4$, and the gap is $h^2+k^2$, the square of the distance. Divided by the distance it is the distance itself, and this goes to $0$. 3. No. The gap divided by the distance is $0.5$ each time, so the wedge stays.
:::

## History notes

**An idea with many owners.** In 1912 Maurice Fréchet told in an article how he had found a good definition of the differential, one that compares a curved surface with its tangent plane. He had believed that it was new. Then he found it in a book by Otto Stolz of 1893 and in one by James Pierpont of 1905, and he wrote that W. H. Young had been the first, in 1910, to show all its advantages. His article might seem superfluous, he said, but it would be useful to have the definition in French. Today one of its names is "Fréchet derivative".

*Source: Maurice Fréchet, "Sur la notion de différentielle totale", Nouvelles annales de mathématiques, series 4, volume 12 (1912), pages 385 to 403, Numdam.*
