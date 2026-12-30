---
title: When the Whole World Shrinks
form: 2
quote: "He had no breakfast, so he doubled the town. Now the whole town has no breakfast."
by: "The wooden baker, beside a very large tin"
---

The town stood on a board as long as a bed, and its church was as high as a teapot. The professor had built it in a winter when he could not find his spectacles, so the streets were a little crooked, and the bakery had two front doors. Behind one of them stood the baker, who was carved from wood and as long as a finger. Everything in it had been made to measure. There was a ribbon round the square, paint on the roof of the bakery, and in the oven a tin with one spoonful of dough.

The knob on the side of the board stood at $1$. Oliver, who had eaten no breakfast, looked at the dough and turned the knob to $2$. At once the town was twice as long, twice as wide and twice as high, and it no longer fitted into the cupboard. Only the ribbon, the paint and the dough had not grown, because they came from the real kitchen. Now they had to be ordered anew. Twice the ribbon, twice the paint and twice the dough, wrote Oliver, for twice the town. How much larger is a thing when the whole world round it is twice as large?

![Figure 1. A piece of the ribbon, a piece of the roof and a loaf, with the knob at 1 and at 2.](figs/01-en.svg)

## Ribbon, paint and dough

The ribbon was right. A ribbon only has a length, and the length had doubled.

The paint gave out in the middle of the roof. A roof is long and wide. Put a small roof on the large one, and there is room for a second one beside it and for two more behind. That is four pots of paint.

The dough was even worse off. The old loaf fits into the new tin eight times: four loaves on the bottom and four on top of them.

::: {.verse}
**Oliver's Order**

| The knob was turned from one to two.
|     And Oliver said, "That's clear.
| Twice ribbon, paint and dough will do,
|     Since all is double here."
|
| The ribbon went from door to door.
|     The paint gave out half-way.
| The roof drank two and asked for more
|     And got four pots that day.
|
| The dough, two spoonfuls, soft and white,
|     Lay lonely in the tin.
| And Oliver worked till late that night
|     To put the last six in.
:::

A gate that stretches every direction by the same factor $s$ has the matrix $sI$, with $s$ on the diagonal and $0$ everywhere else. By tale 7.3 its determinant is the product of the diagonal, and each direction brings one factor $s$:

$$\det(sI_n)=s^n$$

Here $I_n$ is the unit matrix with $n$ rows, one for each direction.

| The knob | Ribbon, $s$ | Paint, $s^2$ | Dough, $s^3$ |
|---:|---:|---:|---:|
| 1/2 | 1/2 | 1/4 | 1/8 |
| 1 | 1 | 1 | 1 |
| 2 | 2 | 4 | 8 |
| 3 | 3 | 9 | 27 |

So "twice as large" says nothing until one knows what is measured. This also explains why an elephant does not have the legs of a mouse. An animal that is twice as large in every direction is eight times as heavy, but if one saws through a leg bone, the cut is only four times as large. So a large animal needs legs that are thicker than those of a mouse seen through a magnifying glass.

## Nine tenths of everything

If somebody takes away one tenth of a cake, he has left nine tenths. The surveyor found this quite enough for a cake. But the knob does not cut slices. At $0.9$ it makes the cake shorter, narrower and lower, all by one tenth, and then only $0.9^3=0.729$ of it is left. More than a quarter has gone.

Now a list with a hundred numbers is an arrow with a hundred directions. If each of the numbers may lie anywhere between $0$ and $1$, all these lists together fill a box, just as all pairs of such numbers fill the unit square. Nobody can bake in so many directions, but people who work with long lists do it on paper every day. Shorten each direction of the box by one tenth, and there remains

$$0.9^{100}\approx0.000027$$

That is less than three thousandths of one per cent. So nearly the whole content of such a box lies near its walls. Somebody who cuts a layer off every side, only one twentieth of the width thick, has thrown nearly everything away.

![Figure 2. What is left if every direction keeps nine tenths. The curve comes close to 0.](figs/02-en.svg)

## A pond has no sides

The surveyor had not looked at the bakery at all. He stood in front of the pond. It was exactly round, with a radius of one hand, and by the rule for circles its area was $\pi\approx3.14$ square hands. He wanted to send it through the gate

$$A=\begin{pmatrix}2&1\\0.5&1.5\end{pmatrix},\qquad\det A=2\times1.5-1\times0.5=2.5$$

and out came an egg-shaped pond, an ellipse. The number $2.5$ belongs to a square that becomes a parallelogram. What has it to do with ponds?

Alice laid a net of small squares over the pond. A small square is only the unit square on another scale and in another place. The gate does the same with each of them: it makes a small parallelogram, and all these parallelograms are equal. Each one is $2.5$ times as large as its square. So the squares that lie wholly in the water become $2.5$ times as large together, and so do all the squares that touch the water. The pond lies between these two heaps, before the gate and behind it.

![Figure 3. The net goes through the gate together with the pond. Dark pieces lie wholly in the water, light ones are cut by the edge.](figs/03-en.svg)

| Side of a small square | Round pond: at least, at most | Ellipse: at least, at most |
|---:|---:|---:|
| 1/2 | 1 to 4 | 2.5 to 10 |
| 1/5 | 2.40 to 3.52 | 6.00 to 8.80 |
| 1/10 | 2.76 to 3.44 | 6.90 to 8.60 |
| 1/50 | 3.06 to 3.21 | 7.64 to 8.02 |

The gap between the two numbers is made only of the squares that the edge cuts. They lie in a band along the edge, and if their sides are halved, the band is only about half as wide. So the gap can be made as small as we like: here it is $1.12$, then $0.68$, and in the last row $0.15$. Behind the gate each gap is $2.5$ times as large, and that shrinks to nothing as well. Therefore only one number lies between the two for every net. For the circle it is $\pi$, and for the ellipse it is $2.5\times\pi\approx7.85$.

This works for every pond whose edge can be caught so closely, also for a field with a wavy fence. Such a field is not made of small squares, but it is caught between two heaps of them, and the gate multiplies both heaps by the same number. That was the promise of tale 7.1.

If the determinant is negative, the town comes out like the town in a mirror. Then the hands of the church clock go the wrong way round, but the pond has a size and not a sign. So we take the number without its minus: $\operatorname{area}(A(S))=|\det A|\operatorname{area}(S)$, where $S$ is any field and $A(S)$ is what comes out. In space the same is true for volumes.

## What the number does not say

Three gates in the cupboard had the number $4$. Two of them stretch along the axes only, by $2$ and $2$ and by $4$ and $1$. People write such a matrix as $\operatorname{diag}(2,2)$ or $\operatorname{diag}(4,1)$: these numbers on the diagonal and zeros elsewhere. The third has the rows $(1,3)$ and $(0,4)$. Oliver sent the round pond through all three and expected three equal ponds.

![Figure 4. Three gates with the number 4, and what they make of the same round pond.](figs/04-en.svg)

The first made a larger circle of it, the second a ditch, and the third an ellipse that leans. All three have the same water surface. The determinant is one number that has been made out of four, so it cannot remember them all. It tells how large the pond is and whether it has been turned over. A circle and a ditch are all the same to it.

It also does not tell what is left when it is $0$. The professor pressed a button, and the gate $\operatorname{diag}(2,3,0)$ took the last direction from the town. The church, the bakery and the loaf became a street plan. The determinant is $2\times3\times0=0$, and there is indeed no dough left on a sheet of paper. But the sheet itself is $6$ times as large as the board had been. The number $0$ speaks only about volume. An area can still be there.

![Figure 5. The town becomes a sheet. Its volume is 0, but the sheet has an area.](figs/05-en.svg)

## A gate that bends

All gates so far kept straight streets straight and equal squares equal. The last one in the cupboard did not. It leaves the width $x$ as it is and squares the height:

$$F(x,y)=(x,y^2)\qquad\text{for }y\ge0$$

The streets at the heights $0$, $1$, $2$ and $3$ come out at $0$, $1$, $4$ and $9$. The block between the first two keeps its size, and the block between the last two becomes $5$ times as large. No single number fits the whole town.

![Figure 6. Equal blocks come out with different sizes.](figs/06-en.svg)

But look at a very small square at the height $y$, with the side $h$. Its width stays $h$. Its height becomes $(y+h)^2-y^2=2yh+h^2$. So it becomes $2y+h$ times as large, and if $h$ is tiny, this is nearly $2y$.

| Height $y$ | Factor with side $0.1$ | Factor with side $0.01$ | $2y$ |
|---:|---:|---:|---:|
| 0.5 | 1.1 | 1.01 | 1 |
| 1 | 2.1 | 2.01 | 2 |
| 2 | 4.1 | 4.01 | 4 |
| 3 | 6.1 | 6.01 | 6 |

Near each place the bending gate does nearly the same as a gate with a matrix. We find its columns with two tiny steps. If we go $h$ to the right, the point that comes out goes $h$ to the right as well and not upwards at all. This is $h$ times the column $(1,0)$. If we go $h$ upwards, the point that comes out goes nearly $2yh$ upwards and not to the right. This is $h$ times the column $(0,2y)$. So the matrix is

$$\begin{pmatrix}1&0\\0&2y\end{pmatrix}$$

Each entry says how many times as long as our step the way outside is. Such a number is a **slope**. The determinant of the matrix, $1\times2y-0\times0=2y$, is the number of that place. It is called the **Jacobian determinant**. The condition $y\ge0$ was necessary: with negative heights, the streets at $-1$ and at $1$ would both land at $1$, and the town would lie double.

You have seen such a gate on the wall of a schoolroom. A flat map of the round earth cannot keep all sizes and shapes. The usual sea map keeps small shapes and lets the sizes grow. At forty-five degrees north its number is $2$, and at sixty degrees it is $4$. So a country there is drawn four times as large as an equally large one at the equator. Whoever knows the number of the place can divide by it.

![Figure 7. Three countries of equal size, and what a sea map makes of them.](figs/07-en.svg)

## The road so far

![Figure 8. One idea in five steps.](figs/08-en.svg)

In the evening Oliver turned the knob back to $1$. The town went into its cupboard again. The dough did not shrink with it. Eight spoonfuls sat in a tin for one, and the wooden baker stood in dough up to his hat. On the inside of the cupboard door the professor had written:

::: {.verse}
**On the Cupboard Door**

| Turn up the knob from one to two:
| A double ribbon then will do.
| The roof takes four pots, not a pair,
| The tin takes eight, with none to spare.
| Take nine tenths once, the loss is small.
| A hundred times, it takes nearly all.
| No side goes round a pond, and yet
| It can be counted with a net.
| A circle and a ditch can hold
| One number. Which? You are not told.
| A gate that bends has, place by place,
| Its number for each bit of space.
:::

So one number was enough for the garden, the store, the tower, the lawn and the pond, and we shall meet it again in many later chapters. The professor went to bed and left the key of the hall on the table. Beside it lay a pack of cards, four straws, a coin and a note for the children: before you open a gate, can you say what it will do?

## The mathematical secret

> **Volume scaling.** Let $\mathbb R^n$ be the set of all arrows with $n$ numbers. Let $A$ be a real $n\times n$ matrix and let $S$ be a set in $\mathbb R^n$ that has a volume. Then $\operatorname{vol}(A(S))=|\det A|\operatorname{vol}(S)$. In particular $\det(sI_n)=s^n$. For $n=2$, volume means area.
>
> **The sign.** If $\det A>0$, the map keeps the orientation. If $\det A<0$, it turns the orientation over.
>
> **Curved maps.** Let $F$ be a map from $\mathbb R^n$ to $\mathbb R^n$ whose slopes change without jumps, and let $J_F(\mathbf p)$ be the matrix of its slopes at the point $\mathbf p$. Then $|\det J_F(\mathbf p)|$ is its local factor for volumes at $\mathbf p$.

$A(S)$ is the set of all arrows $A\mathbf x$ with $\mathbf x$ in $S$. Column $j$ of $J_F(\mathbf p)$ says how fast $F$ moves if one goes from $\mathbf p$ in the direction of the $j$-th number alone. For the gate of the story these are the two columns $(1,0)$ and $(0,2y)$. The full proof for sets with a curved edge says exactly what a volume is. It belongs to measure theory, in a later volume of the handbook. The story has shown its idea, the two heaps of small squares. A matrix that is not square has no determinant. An example is the matrix with three rows and two columns that places a flat sheet in space. Its columns still span an area, and Chapter 11 has the tools for it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $s^n$ | Four small roofs on the large one, eight loaves in the tin | Order the correct quantity for a larger or smaller model |
| Many directions | In a box with a hundred directions nearly everything lies close to the walls | Be careful with "nearly everything" in long lists |
| Every shape | A net of small squares goes through the gate with the pond | Find the area of an ellipse and of crooked fields |
| Same number, other gate | Three ponds with the same water surface | Know what a determinant cannot tell |
| Zero volume | The street plan of the town | See that an area may be left when the volume is gone |
| Jacobian determinant | Every street has its own number | Treat curved maps piece by piece |

## Think about it

1. A model car is made $1.5$ times as large in every direction. How much more paint does it need, and how much more metal, if it is solid?
2. The gate $\operatorname{diag}(2,3)$ makes an ellipse of a round pond with radius $1$. What is its area? What does the gate $\operatorname{diag}(-2,3)$ do?
3. Two gates turn the round pond into two ponds of equal area. Oliver concludes that the gates are equal, or at least that their determinants are equal. Is he right?

::: {.answers}
**Answers.** 1. Paint covers an area: $1.5^2=2.25$ times as much. Metal fills a volume: $1.5^3=3.375$ times as much. 2. The area is $6\pi\approx18.85$. The second gate has the determinant $-6$. The ellipse is the same and has the same area, but everything in it is as in a mirror. 3. No, twice. The three gates with the number $4$ are different. And the determinants may have different signs, such as $6$ and $-6$. Only $|\det A|$ must be the same.
:::

## History notes

**The village in the garden.** In Bourton-on-the-Water in England, the landlord of an inn built a model of the whole village in his garden in 1936, to attract guests. Every length is one ninth of the real one. So a wall there has only $1/81$ of the area, and a house only $1/729$ of the volume. In the two small churches one can hear choirs sing. And because the model stands in the village, there must be a model of the model in it, and there is.

*Source: The Model Village, Bourton-on-the-Water, page of the village. The numbers 81 and 729 are our own sums.*

**Dinner for a giant.** In Jonathan Swift's "Gulliver's Travels" the sailor Gulliver comes to a land of very small people. Their mathematicians find that he is twelve times as tall as they are. They conclude, because the bodies are similar, that he needs as much food as $1{,}724$ of them. The idea is the one of the eight loaves: twelve times in each of three directions. Only the number is not quite correct, for $12^3=1{,}728$. Four dinners are missing, and the book does not say who ate them.

*Source: J. Swift, "Gulliver's Travels", part I, chapter 3, Project Gutenberg, eBook 829.*
