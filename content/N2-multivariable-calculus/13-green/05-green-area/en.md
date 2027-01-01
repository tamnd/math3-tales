---
title: The Wheel That Slides Sideways
form: 2
quote: "I have been on paper my whole life, and still they ask me how large I am in hay."
by: "A map of the farm, drawn in brown ink"
---

The neighbour's letter had two sentences. The first said that he wanted one coin for each step of fence, because the fence was what he had paid for. The second said that he would also take one coin for each hundred square metres of grass, if somebody could tell him how many there were without putting a foot on it. It was the last week before mowing. The grass stood as high as the belt, and in this week not even the farmer walks in her own meadow.

"Fence or grass," she said. "What costs me less?"

Oliver thought that this made no difference. Whoever has a longer fence has a larger field, so one may just as well count posts.

## Three fields with the same fence

Alice drew three fields for him. One unit is ten metres here, and each of the three has a fence of $20$ units.

| Field | Fence | Area |
|---|---:|---:|
| $9$ by $1$ | $9+1+9+1=20$ | $9$ |
| $8$ by $2$ | $8+2+8+2=20$ | $16$ |
| $5$ by $5$ | $5+5+5+5=20$ | $25$ |

![Figure 1. Three fields with the same fence of 20. Their areas are 9, 16 and 25.](figs/01-en.svg)

The fence is the same, and the last field gives almost three times as much hay as the first. So the length of the fence does not tell the area. But the field that the neighbour means is not a rectangle. It has five corners. If one begins at the corner by the oats, they lie, in units to the east and to the north, at $(0,0)$, $(4,0)$, $(5,3)$, $(2,5)$ and $(-1,2)$.

::: {.verse}
**Rent by the Fence**

| The neighbour went counting the posts by the score
|     And asked for a coin for each one.
| "The longer the fence is, the hay is the more."
|     He said it, and thought he was done.
|
| We drew him a field that was nine long and thin,
|     As thin as a ribbon for hair.
| A hen could not turn in the grass that grew in,
|     But fence there was plenty to spare.
:::

## A wind that counts one

The walk round a field knows one number about the inside: the sum of the scalar curl over all places. Mostly this is a complicated sum. But suppose that the scalar curl is $1$ everywhere. Then each bit of the field counts just as much as it is large, and the sum is the area itself.

So we look for a wind with the scalar curl $1$. The simplest one blows only to the north, and at the distance $x$ to the east it has the strength $x$. This is the wind $(0,x)$. Its northward part grows by $1$ for each step to the east, and it has no eastward part. So by Green's theorem

$$\oint x\,dy=\iint_D1\,dA=\text{area of }D.$$

Nobody has to wait until this wind blows. One can put the numbers in by hand. At each small step one notes how far north it goes, which is $dy$, and how far to the east one stands, which is $x$, and multiplies.

One can also see this without any wind. Draw the line $x=0$ to the north, as a wall. A small step $dy$ up along the eastern fence sweeps a thin strip from the wall to the fence, with the area $x\,dy$. That is too much, because the strip begins at the wall and not at the western fence. But on the way home one comes down along the western fence. There $dy$ is negative, and just the part between the wall and the western fence is taken away again. What is left is the strip inside the field.

![Figure 2. Up along the eastern fence the whole strip from the wall is added. Down along the western fence the part outside the field is taken away.](figs/02-en.svg)

## Five corners

Along a straight side $x$ changes evenly. So its mean value is the middle between the two ends, and the side gives this middle value times the rise. Alice needed one line for each side:

| Side | Rise $dy$ | Middle of $x$ | Product |
|---|---:|---:|---:|
| $(0,0)$ to $(4,0)$ | $0$ | $2$ | $0$ |
| $(4,0)$ to $(5,3)$ | $3$ | $4\frac12$ | $13\frac12$ |
| $(5,3)$ to $(2,5)$ | $2$ | $3\frac12$ | $7$ |
| $(2,5)$ to $(-1,2)$ | $-3$ | $\frac12$ | $-1\frac12$ |
| $(-1,2)$ to $(0,0)$ | $-2$ | $-\frac12$ | $1$ |
| Round | $0$ | | $20$ |

The last side lies west of the wall. There $x$ is negative, and one goes down, so the product is positive again. The area is $20$ square units, and each of them is ten metres by ten. So the field has $2000$ square metres, and no blade of grass was bent.

![Figure 3. The field with five corners. At each side stands the middle of x times the rise, and the sum is 20.](figs/03-en.svg)

There are other winds with the scalar curl $1$: $(-y,0)$, and half of the turning wind, $\bigl(-\frac y2,\,\frac x2\bigr)$. The last one gives a rule that is easy to remember. Along a side from $(a,b)$ to $(c,d)$ it gives half of $ad-bc$. This is the area of the triangle that the side makes with the point $(0,0)$, with a minus if the side goes round this point clockwise. For our field the cross products $ad-bc$ are $0$, $12$, $19$, $9$ and $0$. Their sum is $40$, and half of it is $20$ again. Because one multiplies crosswise, as one laces a boot, this is called the **shoelace formula**.

![Figure 4. Three triangles from the first corner, with the areas 6, 9½ and 4½. The two sides that begin or end at this corner give no triangle.](figs/04-en.svg)

Oliver walked the other way round, to be on the safe side, and found $-20$. Now the neighbour would have to pay. A walk that goes clockwise gives the area with a minus, as in Chapter 13.1. And a fence that crosses itself may give nonsense: along $(0,0)$, $(2,2)$, $(2,0)$, $(0,2)$ the sum is $0$, because one goes round one half of this bow tie counterclockwise and round the other half clockwise.

## A place where nobody goes

There is a larger field of this kind. Beyond the east shoulder of the mountain lies a round path that people call the rim, with eight stones on it. Cranes breed in the middle, and so nobody goes in. In kilometres the stones lie at $(4,0)$, $(7,1)$, $(9,4)$, $(8,7)$, $(5,9)$, $(2,8)$, $(0,5)$ and $(1,2)$. The cross products are

$$4+19+31+37+22+10-5-8=110.$$

So $55$ square kilometres belong to the cranes, as far as straight lines from stone to stone show it. The two minus signs come from the sides that see the point $(0,0)$ on the wrong hand. They take away what lies between this point and the path.

![Figure 5. The rim with its eight stones. The area comes from the stones only, and no crane was disturbed.](figs/05-en.svg)

## The boot on the wet grass

And what if the fence is bent everywhere? Then one would need very many short sides. On the way home along the ditch Oliver's boot found a better answer. He slipped. Where he had walked, there was one print after the other, but where the boot had slid sideways, there was one long smear and not a single print. Whoever counts the prints counts only the forward part of his way.

Alice thought of a wheel. If one pushes a small wheel in its own direction, it rolls, and it counts. If one pushes it sideways, it slides and does not turn. In a slanting direction it does a little of both, and it counts only the part in its own direction. So a wheel counts a sum like the sum along a wind.

![Figure 6. Three pushes of the same length 5. The wheel counts 5, 0 and 3.](figs/06-en.svg)

In the evening the map of the farm lay on the table in the barn, with one centimetre for each unit. Alice laid a long ruler under the field. She took a thin stick of $10$ centimetres. One end, the elbow, slides along the ruler. The other end is the pointer, and with it one follows the fence on the map. At the pointer sits a small wheel that can roll only at a right angle to the stick.

![Figure 7. The stick with its elbow on the ruler. The pointer goes round the field on the map, and the wheel rolls only across the stick.](figs/07-en.svg)

What does this wheel count? It counts a wind of strength $1$ that blows at each place at a right angle to the stick. At the height $y$ above the ruler the stick goes up by $y$ over its length of $10$. So the wind across the stick has the eastward part $-\frac y{10}$. Its northward part depends only on the height too. Now test it. The northward part does not change to the east, so its slope is $0$. The eastward part has the slope $-\frac1{10}$ to the north. So the scalar curl is $0-\bigl(-\frac1{10}\bigr)=\frac1{10}$, at each place the same. And the round is a tenth of the area.

Alice led the pointer once round the five corners. The wheel rolled forwards and backwards and slid and squeaked, and at the end it had rolled $2$ centimetres more forwards than backwards. Ten times two is $20$.

The stick must be long enough, so that the pointer reaches each place of the fence and the elbow always stays on the same side. Then it does not matter how crooked the fence is. Nobody has to know a single corner.

## The road so far

![Figure 8. From a letter with two sentences to a wheel that slides.](figs/08-en.svg)

The farmer chose the second sentence of the letter and counted out twenty coins. For the fence it would have been $172$. The neighbour wrote back that under these circumstances he would rather have the goat.

::: {.verse}
**The Small Wheel**

| Push me ahead, and I roll and I count.
|     Push me aside, and I slide.
| Nobody told me the hay's whole amount,
|     Nobody asked me inside.
|
| Round by the fence I was led by the hand,
|     Half of it rolling, no more.
| Read me at home, and I tell you the land,
|     Though I have stayed at the door.
:::

Until now we have only counted what blows *along* the fence. But a wind also blows *across* it, in on one side and out on the other, and it carries the smell of the hay as far as the kitchen. What does one find out if one counts this part?

## The mathematical secret

> **Area from the edge:** for each field $D$ for which Green's theorem holds, with its edge walked counterclockwise, area of $D=\oint_{\partial D}x\,dy=-\oint_{\partial D}y\,dx=\dfrac12\oint_{\partial D}x\,dy-y\,dx$.
>
> **Shoelace formula:** if a closed fence with the corners $(x_1,y_1),\dots,(x_n,y_n)$, counterclockwise, does not cross itself, then its area is half the sum of all $x_i\,y_{i+1}-x_{i+1}\,y_i$. After the last corner comes the first one again.
>
> **Wheel on an arm:** if the elbow slides on a straight line and the wheel rolls only across the arm of length $L$, then after one round it has rolled by the area divided by $L$.

All three lines are Green's theorem for winds with a constant scalar curl. In the first line it is $1$, for $(0,x)$, for $(-y,0)$ and for half the turning wind. In the third line it is $\frac1L$. Clockwise each of them gives the opposite number.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Fence and area | 9 by 1 and 5 by 5 | Never pay by the fence |
| Area is $\oint x\,dy$ | Strips from a wall to the fence | Measure a field without stepping on it |
| Shoelace formula | Triangles from one point, with a sign | Area from the corners alone |
| Sign of the area | The neighbour has to pay | Notice a walk in the wrong direction |
| The wheel that slides | A boot on wet grass | Measure each crooked field on a map |

## Think about it

1. A field has the corners $(0,0)$, $(6,0)$, $(6,2)$, $(3,2)$, $(3,5)$ and $(0,5)$. Find its area with $x\,dy$. Which sides give nothing?
2. An ellipse is walked as $x=3\cos t$, $y=2\sin t$, for $t$ from $0$ to $2\pi$. What is its area?
3. Somebody makes the stick twice as long, $20$ centimetres. How far does the wheel roll round the same field on the map? What speaks for a short stick, and what for a long one?

::: {.answers}
**Answers.** 1. The side at $x=6$ rises by $2$ and gives $12$. The side at $x=3$ rises by $3$ and gives $9$. Together $21$. The sides to the east or west give nothing because they have no rise, and the side at $x=0$ gives nothing because there $x$ is $0$. 2. $dy=2\cos t\,dt$, so $\oint x\,dy=\int_0^{2\pi}6\cos^2t\,dt=6\pi$. The mean value of $\cos^2t$ is one half. In general the area is $\pi ab$. 3. By $1$ centimetre. With a short stick the wheel rolls farther, and one can read it more exactly. With a long stick one reaches larger fields.
:::

## History notes

**A copy by the blacksmith.** Instruments that measure an area by a walk round it are called planimeters. Johann Martin Hermann had the idea in $1814$, and ten years later Tito Gonnella had it too, without knowing of him. Jakob Amsler built a simple one with two arms in $1854$, and his workshop in Schaffhausen made about $50\,000$ of them in his lifetime. Shipbuilders and railway engineers needed them. Holger Prytz, a Danish officer of the cavalry, found a still simpler one: a bent iron rod with a point at one end and a blade like a small axe at the other, without any part that turns. When others sold improved and expensive forms of it, he advised the engineers to let a country blacksmith make a copy. In his instrument, too, all depends on a blade that goes forwards easily and will not go sideways.

*Source: R. L. Foote and E. Sandifer, "Area Without Integration: Make Your Own Planimeter"; J. J. O'Connor and E. F. Robertson, "Jakob Amsler", MacTutor.*
