---
title: A Leaning Box of Ice
form: 2
quote: "I never argue with ice. I wait until it has moved, and then I charge for the new place."
by: "The measurer of the ice, to a guest who wanted his money back"
---

The measurer of the ice would not let the boxes in. Alice and Oliver had carried them up from the snow store, square boxes with square corners, and with them they had measured every heap of snow on the way. But her glacier was round, and wherever a square box was put down at its edge, one corner stuck out over the rocks and looked foolish.

"May one measure in rings?" asked Oliver.

"One may, when one knows what a crooked box is worth," said the measurer. "Begin with a straight one that only leans." She lived in the wooden hut at the edge of the glacier and let ice to people who needed some, at one crown for one square metre. That morning she had a small field to let, just right for a butter dish and a family of milk jugs.

No fence ran round this field. It lay between four long cracks in the ice, and each crack carried a flag with a number. "From orange 0 to orange 1," Oliver read, "and from blue 0 to blue 3. One times three is three." He paid three crowns. Alice looked at the field, and it did not look like three to her. How large was it?

## Two new numbers for each place

Two families of straight cracks crossed the whole glacier, and the flags followed a rule. Count from the door of the hut, $x$ metres to the east and $y$ metres to the north. Whoever walks along an orange crack finds the same sum $x+y$ everywhere, and this sum is on the flag. Along a blue crack it is $x-2y$ that stays the same. So each place on the ice has two new numbers:

$$u=x+y,\qquad v=x-2y$$

Take the place $1$ metre east and $1$ metre south of the door. There $x=1$ and $y=-1$, so $u=1-1=0$ and $v=1+2=3$. It is the crossing of orange 0 and blue 3, and one corner of the field.

![Figure 1. The field on the ice, seen from above. North is up. It lies between orange 0 and orange 1, and between blue 0 and blue 3.](figs/01-en.svg)

| Corner | $x$ | $y$ | $u=x+y$ | $v=x-2y$ |
|---|---:|---:|---:|---:|
| A | 0 | 0 | 0 | 0 |
| B | 1 | −1 | 0 | 3 |
| C | 5/3 | −2/3 | 1 | 3 |
| D | 2/3 | 1/3 | 1 | 0 |

Alice took a clean sheet, counted $u$ to the right and $v$ upwards, and put the four corners on it. The leaning field stood up straight. On the paper it was a rectangle, $1$ wide and $3$ high. All slices of a rectangle are equally long, and that makes it a friendly thing to measure. To describe the same places by two new numbers is called a **change of variables**.

![Figure 2. The same four corners on the paper. Every place of the field has its point in this rectangle.](figs/02-en.svg)

Oliver had paid for the paper.

To measure the ice itself, Alice used a piece of string. The side from A to B goes $1$ metre east and $1$ metre south, so by Pythagoras it is $\sqrt2$ metres long. The shortest way across, from orange 0 to orange 1, goes half a metre east and half a metre north, which is $\sqrt{\frac14+\frac14}=\sqrt{\frac12}$ metres. Saw off the corner that leans over at one end, push it to the other end, and the field is a rectangle with these two sides:

![Figure 3. One sawn piece goes from the left end to the right end. The field becomes a rectangle with the sides √2 and √½, about 1.41 and 0.71 metres.](figs/03-en.svg)

$$\sqrt2\cdot\sqrt{\tfrac12}=\sqrt1=1$$

The field had one square metre. The measurer gave two crowns back. The paper was three times as large as the ice. But was that an accident of this one field?

## The stack that leaned

Behind the hut stood a stack of ten ice plates, each $2$ metres long, $1$ metre wide and $10$ centimetres thick. It was an upright box, $1$ metre high, and it held $2\cdot1\cdot1=2$ cubic metres of ice. Oliver leaned against it to think. He thought for so long that each plate slid a little way over the plate below.

![Figure 4. The same ten plates before and after Oliver thought. Each slice at each height is as large as before.](figs/04-en.svg)

It was now a leaning box, and nobody had to measure it again, because it was made of the same ten plates. If the plates are thinner, the steps at the side are smaller. For a box with smooth leaning sides, Chapter 10 gives the reason: a volume is the sum of its slices, and if each slice at each height is as large as before, then so is the sum. Such a push along the layers is called a **shear**. It changes the shape and keeps the volume. On a flat field, where the layers are thin strips, it keeps the area. While the stack was being pushed back, Alice made these lines:

::: {.verse}
**Ten Plates of Ice**

| Ten plates of ice stood neat and tall
| Till Oliver used them as a wall.
| He leaned, they leaned, and in a trice
| It was a crooked stack of ice.
|
| "You've made it less!" the jugs all cried.
| "It's only moved," a plate replied.
| "We're ten as we were ten before,
| And ten that lean are ten, no more."
:::

Now take a square of ice with side $1$ and carry out the rule of the flags slowly, in three steps. Each step changes one of the two numbers.

| Step | What is done | The two numbers | The area |
|---|---|---|---|
| 1 | Add the second number to the first. The level strips are pushed along. | $x+y$ and $y$ | stays |
| 2 | Multiply the second number by $-3$. All upright strips become three times as long, and the sheet is turned over. | $x+y$ and $-3y$ | three times |
| 3 | Add the first number to the second. The upright strips are pushed along. | $x+y$ and $x-2y$ | stays |

![Figure 5. The square of ice in three steps, all at the same scale. Two pushes and one stretch: the area goes from 1 to 3.](figs/05-en.svg)

In the last line stand $u$ and $v$. Now take another square, smaller and far away on the glacier. Steps 1 and 3 are pushes along strips, and a push keeps every area. In step 2 every upright strip becomes three times as long, wherever it lies and however short it is, so every area becomes three times as large. None of the steps asks for the place or the size. So each square of ice covers three times its own area on the paper. We shall call this number the **factor**.

One can read the factor from the rule at once. Write the numbers of the rule in a table, one line for $u$ and one for $v$. Chapter 7 of A1 had a number for such a table, the determinant, which tells how much the table enlarges an area:

$$\det\begin{pmatrix}1&1\\1&-2\end{pmatrix}=1\cdot(-2)-1\cdot1=-3$$

The minus sign says that the sheet was turned over in step 2. For an area only the size counts, and it is written with two bars: $\lvert-3\rvert=3$. Other rules of this kind go the same way. If the determinant is not $0$, the rule is a chain of pushes, of stretches along one direction, and of exchanges of the two numbers, which change no area. That each such table can be taken apart in this way was shown in Chapter 3 of A1, and here we take it from there. It holds in three directions too, with volumes in place of areas.

## Every shape, also a round one

But not everything on a glacier is a square. Behind the hut lay a pond, $3$ metres from its middle to the east shore and $2$ metres to the north shore. It was a round disc of radius $1$ that had been stretched three times to the east and west and twice to the north and south, and the name of such a shape is an **ellipse**. The stretch has the determinant $3\cdot2=6$. Does a round thing also become six times as large?

Put small squares under the disc. Some lie completely inside. Others lie partly inside, at the edge. The disc is larger than all the inner squares together and smaller than all squares that have a part in it. Now stretch everything. Each square becomes six times as large, and the pond still lies between the two sums.

![Figure 6. The disc of radius 1 and the pond. The dark squares lie inside, the light ones only partly. Each of them is stretched with the disc, by the factor 6. On the disc the squares have the side 1/5.](figs/06-en.svg)

| Side of the squares | Squares inside | With those at the edge | Inside, times 6 | With the edge, times 6 |
|---|---:|---:|---:|---:|
| 1/10 | 2.76 | 3.44 | 16.56 | 20.64 |
| 1/100 | 3.10 | 3.18 | 18.61 | 19.08 |

The gap closes, because the squares at the edge have together as little area as one wants when they are small enough. In Chapter 10 such an edge weighed nothing: squares that cover it can be had with an area as small as one wants. Between the two sums of the disc there is in the end only its area $\pi$, and between the two sums of the pond only $6\pi$, which is about $18.85$ square metres. In the same way, an ellipse that reaches $a$ metres to the east and $b$ metres to the north has the area $\pi ab$. Every shape whose edge weighs nothing may be measured like this.

## There and back

The jugs were hardly in their field when a small cloud came by and snowed on it, more at one end than at the other. At each place the snow was $(x+y)^2$ metres deep, so there was none at orange 0 and one metre at orange 1. How much snow lay there?

On the paper this is a short sum. The depth at a place is $u^2$, where $u$ is its orange number, and the field is the rectangle. Cut it into slices with the same $u$. Each slice is $3$ long, so the sum is $3\int_0^1u^2\,du=3\cdot\frac13=1$. But each little piece of this paper is three times as large as its piece of ice. The ice has only a third of it:

$$\begin{gathered}\iint_{\text{field}}(x+y)^2\,dx\,dy\\=\frac13\int_0^1\!\int_0^3u^2\,dv\,du=\frac13\end{gathered}$$

One third of a cubic metre of snow. Oliver, who did not want to forget the factor again, had multiplied by $3$ and came to three cubic metres. But the field had one square metre, and nowhere was the snow deeper than one metre. Three cubic metres do not find room there.

The factor belongs to a direction. From the ice to the paper it is $3$. A sum on the paper that is meant for the ice needs the way back, from the new numbers to the old ones:

$$x=\frac{2u+v}3,\qquad y=\frac{u-v}3$$

One can check this with corner C: $u=1$ and $v=3$ give $x=\frac53$ and $y=-\frac23$. The determinant of this table is $\frac23\cdot(-\frac13)-\frac13\cdot\frac13=-\frac13$, and its size is $\frac13$. There and back again, each field is as large as it was, so the two factors have the product $1$.

![Figure 7. The factor belongs to the arrow. From the ice to the paper an area becomes three times as large, and on the way back a third.](figs/07-en.svg)

And what if there is no way back? The measurer once had an apprentice who painted $x+y$ on the orange flags and $2x+2y$ on the blue ones. His cracks were all parallel. The place $(1,0)$ and the place $(0,1)$ had both the numbers $1$ and $2$, and so had every place between them, and two guests with one ticket met on the ice. On the paper the whole glacier fell on a single line, which has no area. The determinant had said so beforehand: $1\cdot2-1\cdot2=0$. If it is $0$, two new numbers do not name a place, and the rule is of no use for measuring.

## The road so far

![Figure 8. From the field to the sum. The two boxes at the end are the ones that Oliver mixed up.](figs/08-en.svg)

Oliver had two crowns left. Higher up, where the glacier goes round the rocks, the cracks were no longer straight. They bent away like the lines on a shell, close together in one place and far apart in another, and somebody had put flags there too. Alice held her table with its one determinant against the slope. Which one number could belong to a net that is different at each spot?

## The mathematical secret

> **Linear change of variables.** Let $A$ be a square table of numbers with $\det A\ne0$ that leads from the new variables to the old ones. In the tale this is the table of the way back, with the determinant $-\frac13$, and not the rule of the flags. Let $D$ be a bounded region whose edge has area $0$, and let $A(D)$ be the region that $A$ makes of it. Then
>
> $$\operatorname{area}(A(D))=\lvert\det A\rvert\cdot\operatorname{area}(D)$$
>
> and for a function $f$ that is continuous and bounded on $A(D)$, where $f\circ A$ means "first $A$, then $f$",
>
> $$\int_{A(D)}f=\lvert\det A\rvert\int_Df\circ A$$
>
> The same holds with volume in three directions, and in $\mathbb R^n$.
>
> **The other direction:** if the rule leads from the old variables to the new ones, $(u,v)=B(x,y)$, like the rule of the flags with the determinant $-3$, the factor is $\dfrac1{\lvert\det B\rvert}$.
>
> **Ellipse:** with the half axes $a$ and $b$ it has the area $\pi ab$.

How to read the signs: in the tale, $D$ is the rectangle on the paper, $A$ is the way back to the ice, and $A(D)$ is the field. The bars around $\det A$ say that only its size counts. The sign $\int_{A(D)}f$ means: cut the field into small pieces, multiply the area of each piece by the value of $f$ there, and add. In $f\circ A$ one first goes with $A$ from the paper to the ice and then asks for the depth there. So on both sides the depths are the same, and only the areas differ.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Change of variables | The leaning field is a rectangle on the paper | Make the limits of a sum simple |
| Shear | Ten plates that were leaned on | See that leaning costs no area |
| Factor | Each square of ice covers three squares of paper | Pass from one area to the other |
| Squares inside and at the edge | The pond between two sums | Carry the factor over to round shapes |
| There and back | Two arrows, 3 and 1/3 | Use the right one of the two factors |
| Determinant 0 | Two guests with one ticket | Notice that the numbers name no place |

## Think about it

1. A field lies between $x-y=0$ and $x-y=2$, and between $x+3y=0$ and $x+3y=4$. How large is it?
2. Oliver draws the paper with the unit twice as long in both directions. What happens to the factor from the ice to this paper, and to the area of the field?
3. A box of ice has a bottom of $2$ by $1$ metres and is $3$ metres high, but it leans, so that its top is $1$ metre farther east than its bottom. How much ice is in it, and why do we not need to know how far it leans?

::: {.answers}
**Answers.** 1. On the paper the rectangle has the area $2\cdot4=8$. The table with the lines $(1,-1)$ and $(1,3)$ has the determinant $1\cdot3-(-1)\cdot1=4$, so the field has $8/4=2$ square metres. 2. Each area on the paper becomes $4$ times as large, so the factor becomes $12$ and the rectangle $12$ small old squares large. The field stays $12/12=1$ square metre: the ice does not care how we draw. 3. Each slice at each height is $2$ by $1$ metres, so the volume is $2\cdot1\cdot3=6$ cubic metres. A shear moves the slices and does not change one of them.
:::

## History notes

**A stack of cards.** In 1635 Bonaventura Cavalieri, a professor of mathematics in Bologna, published a book on how to find areas and volumes by comparing slices. The historian Howard Eves explains its thought with a stack of cards: push the sides of the stack into curved surfaces, and the volume of the disarranged stack is the same as that of the original one. In the plane each thin strip slides along its own line in the same way. The method had no firm foundation, and the book was widely attacked, among others by Paul Guldin. The ten plates of this tale are its cards, and the integral of Chapter 10 gives the foundation.

*Source: J. J. O'Connor and E. F. Robertson, "Bonaventura Francesco Cavalieri", MacTutor History of Mathematics, University of St Andrews.*
