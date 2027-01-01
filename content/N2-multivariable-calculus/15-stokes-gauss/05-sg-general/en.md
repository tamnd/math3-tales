---
title: The Hole in the Snowball
form: 2
quote: "It is a good lantern. According to my sheet it is dark, but one can read my sheet by it."
by: "Oliver, in front of the hut"
---

Oliver had to hold his sheet close to the lantern to be able to read on it that the lantern was dark.

The lantern stood on the bench in front of the stream warden's hut. It was a snowball, two decimetres from the middle to the outside. Inside it was hollow, one decimetre from the middle to the snow, and in the middle of the hollow burned a candle. Below the glacier there is snow enough for such lanterns even in May. Oliver had wanted to know how much light comes through the skin of one of them, and he had a new theorem for such things. What goes out through the skin is what arises inside. In the snow no light arises. So through the skin there goes $0$.

![Figure 1. The snow lantern on the bench. Oliver reads his result by its light.](figs/01-en.svg)

He had put a stamp and his signature under the result. But the light on the paper was warm and yellow.

## As much through each globe

What does the light do on its way? It runs straight away from the flame on all sides. We measure it so that at the distance $1$ it has the strength $1$. Twice as far away the same light has to cover a globe that is four times as large. So there it has only a quarter of the strength. At the distance $r$ the strength is $1/r^2$. We pretend that the snow lets everything through. Real snow swallows a part.

| Globe round the flame, radius | Area | Strength of the light | Light through the globe |
|---:|---:|---:|---:|
| $1$ | $4\pi$ | $1$ | $4\pi$ |
| $2$ | $16\pi$ | $\frac14$ | $4\pi$ |
| $3$ | $36\pi$ | $\frac19$ | $4\pi$ |
| $10$ | $400\pi$ | $\frac1{100}$ | $4\pi$ |

![Figure 2. The same light goes through a window at the distance 1 and through one at the distance 2. The second has four times the area, and each quarter of it gets a quarter of the light.](figs/02-en.svg)

So through the skin of the lantern there goes $4\pi$, about $12.57$, and not $0$.

Was Oliver wrong about the snow, then? An arrow of the length $1/r^2$ that points away from the middle is $\mathbf F=\frac1{r^3}(x,y,z)$. Let only $x$ change. From $r^2=x^2+y^2+z^2$ we get $2r\,\frac{\partial r}{\partial x}=2x$, so $r$ changes at the rate $\frac xr$. With the product rule the first part of the arrow then changes at the rate

$$\frac{\partial}{\partial x}\,\frac x{r^3}=\frac1{r^3}-\frac{3x}{r^4}\cdot\frac xr=\frac1{r^3}-\frac{3x^2}{r^5},$$

and for $y$ and $z$ it is the same with $y^2$ and $z^2$. The sum is $\frac3{r^3}-\frac{3r^2}{r^5}=0$. The divergence really is $0$ at every place of the snow. Oliver had calculated that correctly.

## The snow has two skins

It was Alice who found it, and she needed a spoon for it. She scooped at the lantern and asked Oliver to show her with his finger where the snow ends. He went round the outside. Then she put his finger into the hollow. There the snow ends too.

The theorem speaks of the skin of a solid. The solid here is the snow, because only there is the field good. In the flame itself $1/r^2$ has no value, so the flame may not be inside. And the snow has an outer skin and an inner skin. On both the arrow $\mathbf n$ has to point out of the snow. On the outer skin that is away from the candle. On the inner skin it is into the hollow, towards the candle.

| Skin | Out of the snow means | Area | Light along $\mathbf n$ | Flux |
|---|---|---:|---:|---:|
| outer, radius $2$ | away from the candle | $16\pi$ | $+\frac14$ | $+4\pi$ |
| inner, radius $1$ | towards the candle | $4\pi$ | $-1$ | $-4\pi$ |
| both | | | | $0$ |

![Figure 3. The snow, cut through the middle. The light is yellow. On the outer skin the arrows n point the same way as the light, on the inner skin they point against it.](figs/03-en.svg)

So Oliver's $0$ says what the snow itself adds to the light. Through the inner skin $4\pi$ comes in, and through the outer skin the same $4\pi$ goes out.

## The stick that leaves the snow twice

Does the theorem hold at all for a solid with a hollow? In the last tale we had to ask that each stick enters once and leaves once. Here a stick through the middle enters the snow, leaves it at the hollow, enters it again and leaves it for the second time.

Let us look at this with a field whose divergence is not $0$ in the snow. Take one that again runs straight away from the middle, but with the strength $r^3$, so $\mathbf F=r^2(x,y,z)$. On the stick from west to east through the middle it has the speed $x^3$ to the east. At the four places where the snow begins or ends, $x$ is $-2$, $-1$, $1$ and $2$.

| End of the snow | $x=-2$ | $x=-1$ | $x=1$ | $x=2$ |
|---|---:|---:|---:|---:|
| Speed to the east, $x^3$ | $-8$ | $-1$ | $1$ | $8$ |
| Out of the snow is to the | west | east | west | east |
| Counted outwards | $8$ | $-1$ | $-1$ | $8$ |

![Figure 4. One stick and its four ends. Above, the snow is cut through the middle. Below, the speed to the east grows by 7 in each of the two pieces of snow.](figs/04-en.svg)

Counted outwards the four ends give $8-1-1+8=14$. And in the snow? In the western piece the speed grows from $-8$ to $-1$, that is by $7$. In the eastern piece it grows from $1$ to $8$, again by $7$. Together that is $14$. Each piece of stick in the snow obeys the fundamental theorem for itself, and the gap between them does not disturb it. Nobody has to know what the field does in the hollow.

Now the whole shell. On the outer skin the strength is $8$, so the flux is $8\cdot16\pi=128\pi$. On the inner skin it is $-1\cdot4\pi$. Together they give $124\pi$. The divergence is $r^2+2x^2+r^2+2y^2+r^2+2z^2=5r^2$. A thin layer of snow at the distance $r$ has the area $4\pi r^2$, so inside there arises

$$\int_1^2 5r^2\cdot4\pi r^2\,dr=4\pi\,(2^5-1^5)=124\pi.$$

The two ways agree. A solid may have several hollows, and a stick may enter and leave many times. It only has to be a finite number of pieces.

::: {.verse}
**The Dark Lantern**

| He wrote that in the wall of snow
|     No spark had ever burned,
| So from the ball no light could go.
|     It was what he had learned.
|
| He held the sheet and read it through
|     Beside the lantern's light.
| About the snow it all was true,
|     And there the sheet was right.
:::

## A cat of snow

Oliver was not offended for long. He built lanterns in other forms. The second was a cube, and the third was a cat with two pointed ears, for which Euclid had been the model without being asked.

How much light goes out through the skin of the snow cat? To add it up on the ears would be hard. But put a small globe round the flame and look only at the snow between the globe and the skin of the cat. There the divergence is $0$. So what comes in through the small globe goes out through the cat, $4\pi$. It is the same for each closed skin that has the flame inside.

For the cube with the flame in the middle this even gives a number for one wall. The six walls are equal, so each gets $\frac{4\pi}6$, about $2.09$. And yet on a wall the light is not equally strong. If the cube has the side $2$, it goes straight out with $1$ in the middle of the wall, and with about $0.19$ near a corner.

If one puts the candle on the bench beside the cat, the field is good in all of the cat. Then as much light comes in on one side as goes out on the other, and the sum is $0$.

![Figure 5. A cube and a cat with the flame inside let out the same amount. In the cat the small globe round the flame is drawn. With the flame beside it, the sum for the cat is 0.](figs/05-en.svg)

We can now say what has to be in order before one uses the theorem.

| Solid and field | May one use the theorem? | Why |
|---|---|---|
| a cube, good field | yes | each stick enters once and leaves once, and the edges have no area |
| the snow between two globes, light of the candle | yes | both skins count, each with $\mathbf n$ out of the snow |
| the whole ball together with the flame | no | the field is not good at the flame, and $4\pi$ is not $0$ |
| all of space outside the globe with radius $1$ | no | it has no end, and the light never goes out through a skin: $-4\pi$ is not $0$ |

For the solids of this chapter we can see how the sticks run through them. There are solids with so many bends that some stick enters endlessly often, and for them our proof says nothing. The theorem holds for them too, if the skin consists of finitely many smooth pieces. This we take on trust here. The proof belongs to volume G4.

Two edges that count with opposite signs we have met before, in the second pond of the warden. Round the hole the curl is $0$, and the sum along each hoop round the hole is $2\pi$. A ring between two such hoops has two edges, and with the ring on the left of the walk they give $2\pi-2\pi=0$.

![Figure 6. Left the ring between two hoops in the pond, right the shell between two globes round the candle. The inner edge and the inner skin count with the opposite sign.](figs/06-en.svg)

## The road so far

![Figure 7. From a dark lantern to what must be in order.](figs/07-en.svg)

In the morning the lanterns had grown thinner, and the cat had lost an ear. The warden was no longer thinking of light. Behind the hut, she told them, lies a land that nobody may enter from spring to autumn, because cranes breed there. She may only walk round it. Eight streams cross its rim, and she has measured every one of them. What can one say about a land whose skin is all one knows?

## The mathematical secret

> Let $E$ be a closed and bounded solid. Let its skin $\partial E$ consist of finitely many closed surfaces, each made of finitely many smooth pieces, and let $\mathbf n$ point out of $E$ everywhere, on the skin of a hollow into the hollow. Let $\mathbf F$ have continuous first partial derivatives on an open region around $E$.
>
> **Gauss's theorem:** $$\iint_{\partial E}\mathbf F\cdot\mathbf n\,dS=\iiint_E\operatorname{div}\mathbf F\,dV.$$
>
> **The source in the middle:** for $\mathbf F=\dfrac{(x,y,z)}{r^3}$ with $r=\sqrt{x^2+y^2+z^2}$, $\operatorname{div}\mathbf F=0$ away from $0$, and the flux out through a skin is $4\pi$ if $0$ is inside it, and $0$ if $0$ is outside it.

Closed and bounded means that the solid contains its skin and fits into some large ball. If $0$ lies on the skin itself, the second statement says nothing. The theorem was proved here for solids that sticks in the three directions cut into finitely many pieces, and for all others it was taken on trust.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two skins | Oliver's finger in the hollow | Count every part of the edge, each with the right sign |
| The stick with four ends | $8-1-1+8$ | See why the theorem holds for a solid with a hollow |
| Cut out the bad place | A small globe round the flame | Use the theorem although the field is bad at one place |
| The same through each skin | The snow cat with the candle | Replace a hard skin by a globe |

## Think about it

1. Oliver puts two equal candles into the hollow of the cat, side by side. How much light goes out through the skin? And how much if one of them stands on the bench?
2. A shell lies between the globes with the radii $1$ and $3$. Use the field $(x,y,z)$ with the divergence $3$ and both skins to find its volume.
3. Somebody says: the flux through a skin is $0$, so no light arises anywhere inside. Is that so?

::: {.answers}
**Answers.** 1. The fields of the two candles are added, and so are the fluxes: $8\pi$. If one of them stands outside, it gives $0$ and the other gives $4\pi$. 2. On the outer skin the field goes out with $3$ through the area $36\pi$, so $108\pi$. On the inner skin it is $-1$ times $4\pi$. Together that is $104\pi$, and the volume is a third, $\frac{104}3\pi$. 3. No. The sum is $0$, but one place may give light and another may swallow as much. The skin shows only the sum.
:::

## History notes

**A theorem with many fathers.** In a book on potential theory of 1929, O. D. Kellogg added a note on the names of this theorem. It was called after Gauss or after Green, he said, but a similar change of integrals is already found in Lagrange in 1760 and 1761. Gauss wrote it more definitely in 1813. In 1828 followed George Green, who worked in his father's windmill near Nottingham and taught himself mathematics on its top floor. He had his essay printed for 51 subscribers. Most of them could hardly have understood a word of it, as his biographers write.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (D)", and J. J. O'Connor and E. F. Robertson, "George Green", MacTutor History of Mathematics.*
