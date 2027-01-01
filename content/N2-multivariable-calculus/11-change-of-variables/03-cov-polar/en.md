---
title: Five Centimetres for Everybody
form: 2
quote: "Whoever finds the tape measure in the cream may keep it."
by: "Notice on the cupboard of the wooden hut"
---

There was cake in the afternoon. It was round, it had a red strawberry in the middle, and the measurer of the ice owned four round tins that fitted into each other, so it was cut in rings. Oliver did the cutting. He laid his tape across the cream four times and announced that each ring was exactly $5$ centimetres wide. Nobody would get a millimetre more than the others.

The middle piece, with the strawberry, he kept for himself. It was finished in two bites. The next ring went to the measurer, the next to Alice, and the outermost to Professor Abel, who had asked for it in a low voice and now sat behind it as behind a garden wall. Euclid, the cat, waited under the table.

Everybody had the same number, and Oliver was still hungry. How much cake did each of them have?

## Seven times as much

The cake is $20$ centimetres from the middle to the rim. A disc with the radius $r$ has the area $\pi r^2$. So take the disc inside a cut away from the disc inside the next cut, and the ring is left.

![Figure 1. The cake from above, with the four cuts at 5, 10, 15 and 20 centimetres.](figs/01-en.svg)

| Ring | From | To | Area in cm² | Share of the cake |
|---|---:|---:|---:|---:|
| Oliver | 0 | 5 | $25\pi\approx79$ | 1 of 16 |
| The measurer | 5 | 10 | $75\pi\approx236$ | 3 of 16 |
| Alice | 10 | 15 | $125\pi\approx393$ | 5 of 16 |
| Abel | 15 | 20 | $175\pi\approx550$ | 7 of 16 |

The Professor had seven times as much as Oliver. All rings are equally wide, but they are not equally long. A thick ring would tear if one cut it open and laid it straight. So cut it first into many rings as thin as threads. A thread hardly changes when it is laid straight. Put the threads one under the other, the shortest at the top. They fill a strip with slanted ends: its upper side is as long as the inner circle and its lower side as long as the outer one. Such a strip is as large as a rectangle with the middle length, and that is the circle that runs along the middle of the ring.

![Figure 2. The threads of the four rings laid straight, one under the other. Each strip is 5 centimetres high. Together they fill a triangle.](figs/02-en.svg)

All four strips together fill a triangle. Its height is the radius $R$ and its base is the longest circle, $2\pi R$, and half of height times base is $\pi R^2$. This is the old formula for the disc.

::: {.verse}
**The Tape Said Five**

| The tape said five, and five, and five,
| And five once more. "As I'm alive,"
| Said Oliver, "the shares are fair."
| He took the middle for his share.
|
| Two bites, one berry, one small sigh,
| And then he watched the rest go by:
| The outer ring went round the plate
| And round his friends, who ate and ate.
|
| "All five across," he told the cat,
| "But not as long. I'll think of that."
| The cat had licked the outer rim,
| And five looked large enough to him.
:::

## A piece between two rings and two rays

Yesterday's net had rays as well. A place on the ice was named by its distance $r$ from the middle and by the turn $t$, and the two numbers together are called **polar coordinates**. Chapter 4 has used them on a rubber sheet, and here they come into their own. One box of this net lies between two rings and two rays. Yesterday its area was "almost" $r$ times the step times the turn. Now the measurer wanted it without the word almost, because she also sold pieces of this kind.

A wedge with the turn $t$ is a part of the disc, and its share is $t$ out of $2\pi$. So a wedge with the radius $b$ has the area $\frac t{2\pi}\cdot\pi b^2=\frac12b^2t$. Take away the small wedge with the radius $a$:

$$\tfrac12b^2t-\tfrac12a^2t=\frac{a+b}2\cdot(b-a)\cdot t$$

![Figure 3. The large wedge without the small wedge. Its area is the middle distance times the width times the turn, and nothing has to be rounded.](figs/03-en.svg)

That is the middle distance times the width times the turn. The formula is exact for thick pieces as for thin ones. When the piece shrinks to one spot, the middle distance becomes the $r$ of this spot, and for the integral one writes

$$dA=r\,dr\,dt$$

The sign $dA$ stands for a little piece of area, $dr$ for the step outwards and $dt$ for the turn. So the factor of this net is $r$, the number that the determinant gave yesterday.

Now the glacier could be measured to its very edge. With boxes one has a choice between corners that stick out and gaps that stay. The rings end where the ice ends.

![Figure 4. The same round floor, once with boxes and once with rings and rays. On the left each orange box sticks out.](figs/04-en.svg)

On paper, with $r$ and $t$ as its two directions, a disc is a rectangle: $r$ from $0$ to $R$, and $t$ from $0$ to $2\pi$. Whoever forgets the factor takes this rectangle for the disc and gets $2\pi R$. There is a quick test that catches him. A cake that is twice as wide in all directions is four times as large, as four square tiles make a square with double sides. But $2\pi R$ only doubles, so it cannot be an area.

![Figure 5. The paper and the disc for the radius 1/2 and for the radius 1. The paper doubles, and the disc becomes four times as large.](figs/05-en.svg)

## The heap behind the hut

After the cake somebody had to clear the snow away, and there was one person who had eaten very little. The heap behind the hut was round, $2$ metres from the middle to the edge and $4$ metres high. At the place $(x,y)$ its height was $4-x^2-y^2$ metres. The sledge took one cubic metre at a time. How often would Oliver have to go?

In slices from west to east this is a hard sum, because each slice ends at a root, at $x=\sqrt{4-y^2}$. But $x^2+y^2$ is the squared distance from the middle, by Pythagoras. So the height is $4-r^2$, and it is the same all along a ring. Alice first took four rings, each half a metre wide, and measured the height in the middle of each.

![Figure 6. The heap, and its floor seen from above with four rings. In the middle, the heap is replaced by four rings, each with one height.](figs/06-en.svg)

| Ring in metres | Height in the middle | Area of the ring | Snow |
|---|---:|---:|---:|
| 0 to 0.5 | 3.94 | 0.79 | 3.09 |
| 0.5 to 1 | 3.44 | 2.36 | 8.10 |
| 1 to 1.5 | 2.44 | 3.93 | 9.57 |
| 1.5 to 2 | 0.94 | 5.50 | 5.15 |

The four rings give about $25.92$ cubic metres, and twenty thinner rings give $25.16$. The most snow lies over the third ring, where height and length are both of a good size. The integral finds the number itself. The turn plays no part, so it gives the factor $2\pi$, and there remains

$$2\pi\int_0^2(4-r^2)\,r\,dr=2\pi\,(8-4)=8\pi\approx25.13$$

The knife of Chapter 10 agrees. At the height $h$ the heap is a disc with $r^2=4-h$, so its area is $\pi(4-h)$, and all these slices from $0$ to $4$ give $16\pi-8\pi=8\pi$. Twenty-six walks, said Alice. Oliver asked whether one of the slices could be left out.

## An apple, and a pole in the snow

Rings are good for more than discs. In the kitchen Alice had cut an apple in half, from the stalk downwards. She measured from the little pit where the stalk stands, and let the turn $t$ start straight downwards. Straight down the skin was $6$ centimetres away, to each side $3$ centimetres, and upwards $0$, in the pit itself. Call $3$ centimetres one step. Then these are $2$, $1$ and $0$ steps, and for this apple the distance at the turn $t$ is $1+\cos t$ steps.

![Figure 7. Half an apple. The reach of a ray depends on its direction. One wedge is coloured.](figs/07-en.svg)

On the paper this is a region under a curve: for each turn, $r$ goes from $0$ to $1+\cos t$. First add along the ray, which gives half of the squared reach, as for a wedge. Then add over the turns:

$$\begin{gathered}\tfrac12\int_0^{2\pi}(1+2\cos t+\cos^2t)\,dt\\=\tfrac12(2\pi+0+\pi)=\tfrac{3\pi}2\end{gathered}$$

The $0$ is there because in a full round the cosine is as much above $0$ as below. The last $\pi$ is half of $2\pi$: once round, $\cos^2t$ and $\sin^2t$ have the same sum, and together they are always $1$. So the cut apple has about $4.71$ squares with sides of $3$ centimetres. One thing must be watched. Here each ray leaves the apple once and does not come back. If a ray goes out and in again, add its parts one by one.

The other case was a pole in a snow drift. The nearer to the pole, the deeper the snow, and Abel asked what happens if it rises without end. Say the depth at the distance $r$ is $\frac1r$ metres, or even $\frac1{r^2}$, and the drift reaches $1$ metre out. Is the amount of snow then endless too?

Cut rings that are halved each time: from $1$ to $\frac12$, from $\frac12$ to $\frac14$, and so on. Each ring is the one before it, made half as large, so it has a quarter of its floor. With the depth $\frac1r$ the snow on it is twice as deep. A quarter times two is a half, and the amounts go down by halves. With the depth $\frac1{r^2}$ it is four times as deep, and a quarter times four is one.

| Ring | 1 to 1/2 | 1/2 to 1/4 | 1/4 to 1/8 | 1/8 to 1/16 | All rings |
|---|---:|---:|---:|---:|---:|
| Depth 1/r | 3.14 | 1.57 | 0.79 | 0.39 | 6.28 |
| Depth 1/r² | 4.36 | 4.36 | 4.36 | 4.36 | without end |

![Figure 8. The two drifts from the side, and below them the snow in each ring. On the left the bars are halved, on the right they stay equal. The curves go on upwards, and the picture stops at 8 metres.](figs/08-en.svg)

The first drift has no highest point, and yet it holds only $2\pi$ cubic metres, since $3.14$ plus its half plus its quarter and so on is twice $3.14$. The second cannot be carried away. The factor $r$ makes the difference, because it is small near the pole.

Far from any cake, a weather radar works with this net. It turns round, sends out a short wave in each direction, and learns how much rain there is at each distance. Its boxes are pieces between two rings and two rays. Whoever adds up the rain over the land has to multiply each box by its distance, or the rain far away would count for too little.

## The road so far

![Figure 9. From the unequal rings to the factor r, and what was measured with it.](figs/09-en.svg)

In the evening Alice and Oliver cut a new cake with the tins. This time Oliver did not lay his tape on the cream. He asked for the outer ring. The measurer took down a wooden globe from the shelf, as large as the cake, and turned it in her hands. A cake is round from above and flat from the side. Which net fits a globe, which is round in all directions?

## The mathematical secret

> **Integrals in polar coordinates.** Let $\alpha<\beta\le\alpha+2\pi$, and let $g$ and $h$ be continuous with $0\le g\le h$. Let $E$ be the set of all points $(r\cos\theta,r\sin\theta)$ with $\alpha\le\theta\le\beta$ and $g(\theta)\le r\le h(\theta)$. Then for each continuous function $f$ on $E$
>
> $$\begin{gathered}\iint_Ef\,dA\\=\int_\alpha^\beta\!\int_{g(\theta)}^{h(\theta)}f(r\cos\theta,r\sin\theta)\,r\,dr\,d\theta\end{gathered}$$
>
> **Depth without end.** At the origin $r^{-p}$ with $p>0$ has no value. So take the ring $\varepsilon\le r\le R$ first and let $\varepsilon$ go to $0$:
>
> $$2\pi\int_\varepsilon^R r^{-p}\,r\,dr$$
>
> If $p<2$, this has a finite limit, and the **improper integral** over the disc with the radius $R$ **converges**. If $p\ge2$, it grows without end, and the improper integral **diverges**.

How to read the signs: $\theta$, the Greek letter theta, is the turn that the tale called $t$. The turns go from $\alpha$ to $\beta$, alpha to beta, and at most once round. In the direction $\theta$ the region begins at the distance $g(\theta)$ and ends at $h(\theta)$. The place at the distance $r$ in this direction is $(r\cos\theta,r\sin\theta)$. The sign $r^{-p}$ means $\frac1{r^p}$, and $\varepsilon$, epsilon, is the radius of the small disc that is left out at first. From one halved ring to the next the amounts change by the factor $2^{p-2}$, and this is below $1$ exactly if $p<2$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rings of the same width | Oliver's bite and Abel's wall | To see that the distance counts |
| Middle distance times width times turn | The large wedge without the small one | The exact area of one piece |
| The factor $r$ | A disc is a rectangle on paper | Sums over all that is round |
| Twice as wide, four times as large | Two cakes | To notice a forgotten factor |
| A reach for each direction | The apple | Regions that are no discs |
| Rings that are halved | The pole in the drift | To see whether an endless depth holds a finite amount |

## Think about it

1. Two people want to share the cake with one round cut. At which distance from the middle must it be?
2. The heap is turned into a hollow: in a round tub with the radius $2$ and the height $4$, snow lies $x^2+y^2$ metres deep at the place $(x,y)$. How much is it? Compare it with the heap.
3. A third drift has the depth $\frac1{r\sqrt r}$. By which factor do the amounts in the halved rings change, and is the whole amount finite?

::: {.answers}
**Answers.** 1. The inner disc must have half of the area, so $r^2=200$ and $r\approx14.1$ centimetres. That is far more than half of the way to the rim. 2. The integral is $2\pi\int_0^2r^2\cdot r\,dr=2\pi\cdot4=8\pi$, as much as the heap. Turned over, the heap fits on the hollow exactly, and together they fill the tub with its $\pi\cdot4\cdot4=16\pi$ cubic metres. 3. If the distance is halved, the depth grows by the factor $2\sqrt2\approx2.83$, and the floor has a quarter. So each ring has about $0.71$ of the snow of the ring before it. This is less than $1$, so the whole amount is finite. The integral gives $4\pi$.
:::

## History notes

**A circle that is a triangle.** Archimedes wrote a work with the title Measurement of the circle. Its first theorem says that the area of a circle is equal to that of a right-angled triangle whose two shorter sides are the radius and the circumference. So whoever knows the length of the circle knows its area. For the length he took polygons with $96$ sides, inside and outside the circle, and found that $\pi$ lies between $3\frac{10}{71}$ and $3\frac17$. His triangle has the same height and the same base as the one that the four strips of the cake make.

*Source: J. J. O'Connor and E. F. Robertson, "Squaring the circle" and "Archimedes", MacTutor.*

**Who counted in turns first?** Isaac Newton described ten kinds of coordinates in a work that he wrote about 1671, and among them are the polar ones. But this work was only printed in 1736. In the meantime Jakob Bernoulli had published the idea in 1691, in the journal Acta eruditorum. The name came later still. Italian writers of the 18th century used it, and in English it is found in 1816, in the translation of a textbook by Lacroix. The idea is the same each time: a place is named by a distance and a turn.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor.*
