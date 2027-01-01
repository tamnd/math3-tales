---
title: The Common Hedge
form: 2
quote: "Two people walked along me this morning, one up and one down. I am told that it comes to nothing."
by: "A hawthorn hedge, in flower all the same"
---

Since Thursday there have been two measuring wheels on the farm, and that is how the quarrel began. Alice pushed the old wheel round the small square field on the left, and Oliver the new one round the long field on the right, and between the two fields stood one hedge. There they met. Alice went up along it, and Oliver came down along it, on the other side of the same leaves. Both followed the rule of the farm and kept their own field on the left hand. And both said politely that the other one was going backwards.

The farmer heard them from the pond. She wanted only one number, the round of both fields together. May one add the two books, and what does one do with the hedge that stands in both?

## One hedge in two books

The wind was the turning wind $(-y,\,x)$, which goes round the corner $(0,0)$ like a plate. Alice's field reaches from $x=0$ to $x=1$, Oliver's from $x=1$ to $x=3$, and both from $y=0$ to $y=1$. We know the scalar curl of this wind: $1-(-1)=2$ at each place. So by Green's theorem each round must be twice the area. Here are the books:

| Side | Alice | Oliver |
|---|---:|---:|
| South, to the east, wind $-y=0$ | $0$ | $0$ |
| East, to the north, wind $x$ | $1\cdot1=+1$ (the hedge) | $3\cdot1=+3$ |
| North, to the west, wind $-1$ | $(-1)(-1)=+1$ | $(-1)(-2)=+2$ |
| West, to the south, wind $x$ | $0$ | $1\cdot(-1)=-1$ (the hedge) |
| Round | $2$ | $4$ |

![Figure 1. Two walkers at one hedge. Both keep their own field on the left, so they go in opposite directions.](figs/01-en.svg)

Oliver thought that the hedge now counted twice, and he wanted to take it away twice. Alice pointed to the two numbers. At the hedge the same wind blows for both of them, with the strength $1$ to the north. She has it behind her, and he has it in his face. So in her book the hedge is $+1$ and in his it is $-1$. Nobody needs to take it away. It has gone by itself when the two books are added.

And what is left? Alice's other sides and Oliver's other sides, $0+1+0$ and $0+3+2$, together $6$. These are just the sides of one long field from $x=0$ to $x=3$. Walk round it without looking at the hedge: $0$, $3\cdot1=3$, $(-1)(-3)=3$, $0$. That is $6$ again, and twice the area $3$ is $6$ too.

![Figure 2. The numbers at the sides. Plus 1 and minus 1 at the hedge fall out, and the round of the long field is left.](figs/02-en.svg)

::: {.verse}
**Through the Leaves**

| Said Alice, "You're walking the wrong way about."
|     Said Oliver, "So, dear, are you."
| And both of them walked with their elbows stuck out,
|     And each of them thought it was true.
|
| She wrote down a one for the wind from behind,
|     He wrote minus one for the same.
| They added the books, and the hedge, you will find,
|     Went out just as still as it came.
:::

## Many hedges

Now take more fields. A meadow in the form of a square is divided by hedges into $n$ rows of $n$ small square fields, and round each small field somebody walks with the field on the left. How many sides are left in the books?

Each hedge inside has a field on both sides. So it is walked twice, in opposite directions in the same wind, and it falls out. Only a side that has no neighbour stays.

| Fields | Sides walked | Fall out | Left |
|---|---:|---:|---:|
| $1\times1$ | 4 | 0 | 4 |
| $2\times2$ | 16 | 8 | 8 |
| $3\times3$ | 36 | 24 | 12 |
| $10\times10$ | 400 | 360 | 40 |
| $n\times n$ | $4n^2$ | $4n^2-4n$ | $4n$ |

What is left is always the outer edge of the meadow, and it has $n$ small sides on each of its four sides. A hundred people write four hundred numbers, and when all books are added, one reads the walk of a single person round the outside.

![Figure 3. Sixteen fields and sixteen small rounds. At each hedge inside, two arrows go in opposite directions. Only the blue edge is left.](figs/03-en.svg)

This is the heart of the whole chapter. The small round of a small field tells about that field only. Put the fields together and the small rounds become one large round, and what they told becomes the sum over everything inside.

## Help for the aunt

In Chapter 13.2 the law held for a field that can be mown in strips to the north and also in strips to the east, always in one piece. The horseshoe was not of this kind, because the aunt's strips broke in two. Now it is easy. Put two hedges into the horseshoe, in thought, and it falls into three rectangles: a left arm, a base and a right arm. The law holds for each of them. Add the three laws. On one side of the sum the two hedges fall out, and the edge of the horseshoe is left. On the other side stand three sums over the inside, and together they are the sum over the horseshoe. The hedges themselves are lines. They have no area, and so they do not matter inside.

With the arms one unit wide and one unit high and the base $3$ units by $1$, the turning wind gives $2+6+2=10$, and the area is $1+3+1=5$.

![Figure 4. The horseshoe in three pieces. The two dashed hedges are only in our thoughts.](figs/04-en.svg)

It works for each field that one can cut into finitely many elementary regions, and it does not matter how one cuts. One thing is needed: at a common hedge both walkers must have the same wind. The law asks for one wind $(P,Q)$ on the whole field, with slopes that do not jump. A real thick hedge that holds back the wind would spoil the sum. On Alice's side there may be a $1$ and on Oliver's side a $0$, and then nothing falls out.

## The field with the pond

The farmer was still standing at the pond. It is round, with the radius $1$, and round it lies her best meadow, up to a round hedge with the radius $2$. She wanted to have the round of this meadow. Nobody mows a pond.

Let the middle of the pond be the point $(0,0)$ now, and let the turning wind go round it. At the distance $r$ from the middle its strength is $r$, and the wind blows along the circle. Once round the circle with the radius $r$ is $2\pi r$ long, so the walk gives $r\cdot2\pi r=2\pi r^2$. At the outer hedge this is $8\pi$, and at the pond $2\pi$. Oliver had walked both circles counterclockwise, and he had $8\pi+2\pi=10\pi$. But the meadow has the area $4\pi-\pi=3\pi$, and twice this is $6\pi$.

Alice took the meadow apart. She laid four strings from the pond to the outer hedge, to the east, north, west and south. They cut the meadow into four quarters, and each quarter can be mown in both ways. In the north-east quarter, for example, each strip to the north begins at the water or at a string and ends at the outer hedge. Now she followed the walk round one quarter with the finger: out along the string, along the outer hedge, back along the next string, and then along the water to the beginning. At the water the quarter lies on the left and the pond on the right. And so one goes round the pond **clockwise**.

![Figure 5. The meadow round the pond, a little pulled apart into four quarters. The strings are walked twice, in opposite directions. The outer hedge is walked counterclockwise, the pond clockwise.](figs/05-en.svg)

The four strings fall out. What is left is the outer circle, counterclockwise, and the pond, clockwise: $8\pi-2\pi=6\pi$. The rule of the farm did not have to be changed at all. The field is on the left hand, and at the water the field lies outside the circle.

What happens over the pond? We have not asked. The sum counts the meadow, and the wind needs to be known there and on its edges, and nowhere else. Above the pond the wind may even have a hole.

From this comes something that one can use. Suppose the scalar curl is $0$ at each place between two closed fences, one around the other. Then outer round minus inner round is $0$, if both are walked counterclockwise. So both rounds are equal, however long the outer fence is. One may replace a tiresome fence by a comfortable one, as long as the scalar curl in between is $0$.

## The road so far

![Figure 6. From two walkers at one hedge to a pond.](figs/06-en.svg)

That evening the farmer locked the new wheel away again. Alice and Oliver had each kept a hawthorn leaf from the same twig.

::: {.verse}
**The Hedges Inside**

| Cut up a field in ninety bits
|     And walk round every one.
| Each hedge inside, wherever it sits,
|     Is walked, and is undone.
|
| The only steps that count at last
|     Go round the outer rim,
| And round the pond, which must be passed
|     Clockwise along the brim.
:::

The next fence on the farm was built by the farmer's great-grandfather. He had no string and no patience, and he walked round each puddle. What does one do with a fence so crooked that nobody can say at a glance what is inside and what is outside?

## The mathematical secret

> **Gluing:** if a region $D$ is cut into finitely many elementary regions that meet only along their edges, then Green's theorem holds for $D$. The edges between two pieces are walked twice, in opposite directions, and they fall out.
>
> **The edge of a region with holes:** $\partial D$ has the outer curve, walked counterclockwise, and the edge of each hole, walked clockwise. In both cases $D$ is on the left.
>
> **Between two curves:** let $C_1$ lie inside $C_0$, and let $D$ be the region between them. With both curves walked counterclockwise, $\oint_{C_0}P\,dx+Q\,dy-\oint_{C_1}P\,dx+Q\,dy=\iint_D\Bigl(\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)\,dA$. If the scalar curl is $0$ on $D$, the two rounds are equal.

In each line, $P$ and $Q$ have continuous partial derivatives on an open set that contains $D$. The set does not need to contain the holes. The reason for the first line is the sum of the laws of all pieces. The third line is the second one, with the minus sign for the walk round the hole written out.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Common edges fall out | Two walkers at one hedge | Add rounds without counting twice |
| Net of fields | Four hundred numbers, forty left | See why a round knows its inside |
| Cut the region | The horseshoe in three rectangles | Carry the law to crooked fields |
| Hole | The pond on the right hand | Find the right direction, clockwise |
| Scalar curl $0$ in between | Two fences with one number | Replace a difficult fence by an easy one |

## Think about it

1. A square meadow with sides of length $4$ has a square pond with sides of length $2$ in the middle. What does the walk along the whole edge give in the turning wind, if the field is always on the left?
2. Three fields lie in a row. Their rounds are $5$, $-2$ and $4$. What is the round of all three together? What do you need to know about the wind at the two hedges?
3. A net has $10$ rows with $10$ fields. Somebody forgets to walk round one field in the middle. Which sides are left in the sum of all other books, and in which direction are they walked?

::: {.answers}
**Answers.** 1. Twice the area: $2\,(16-4)=24$. From the edge: $2\cdot16=32$ for the outside, and $-2\cdot4=-8$ for the pond, clockwise. 2. It is $7$. The wind must be the same on both sides of each hedge, so that the hedge falls out. 3. The $40$ sides outside, and the four sides of the forgotten field. The four were walked only by the neighbours, who kept their own fields on the left, so they go clockwise round the gap. The gap is a hole, like the pond.
:::

## History notes

**Three copies in January.** William Thomson, later called Lord Kelvin, was a student in Cambridge when he read in an article that a certain George Green had written an essay on electricity. He looked for it, and he could not find it. In January $1845$, after his examination, he spoke of it to his teacher William Hopkins, and Hopkins had three copies. Thomson took them to Paris, showed them to the mathematicians there, and later had the essay printed once more. He also gave "Green's theorem" its name. He tells that he had found the same law himself and printed it, before he learned that it stood in Green's essay. So two people had walked along the same hedge, years apart, and this time the two did not cancel.

*Source: J. J. O'Connor and E. F. Robertson, "George Green", MacTutor; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)", MacTutor.*
