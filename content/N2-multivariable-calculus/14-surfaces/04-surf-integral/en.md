---
title: A Wet Sail
form: 2
quote: "I did not taste it. I only stood near it with a spoon."
by: "Oliver, in the kitchen tent"
---

On Thursday morning the cook accused Oliver of soup.

She weighs everything. In the evening she had weighed the kettle, and after a night over a small fire it was $290$ grams lighter. Nobody else had been near it, and there was a spoon in Oliver's pocket. He pointed upward. Over the kettle a small sail was stretched against the sparks, and the steam had gone into it. The lower edge had dried again by now, but the top corner was so wet that it shone.

"Then wring it out," said the cook, "and weigh the water."

But sailcloth must not be wrung, said Nell, or it never hangs straight again. So Oliver had to find out how much water is in a cloth that is wet in one place and dry in another, and he could only look at it and touch it.

![Figure 1. The kettle has lost 290 grams. If they are in the sail, Oliver is innocent.](figs/01-en.svg)

## How wet is it here?

The sail was a triangle. Two corners were tied to short pegs on the ground, at $(1,0,0)$ and $(0,1,0)$, and the third to the top of a post, at $(0,0,1)$, all in metres. Alice cut blotting paper into squares with sides of $10$ centimetres and pressed them against the sail at different heights. Before and after she put each one on the cook's small scales.

| Height $z$, in metres | Water in one square, in grams | That would be, for a full square metre |
|---:|---:|---:|
| $0$ | $0$ | $0$ kg |
| $1/4$ | $2.5$ | $0.25$ kg |
| $1/2$ | $5$ | $0.5$ kg |
| $3/4$ | $7.5$ | $0.75$ kg |

A hundred such squares make one square metre, and this gives the last column. So at the height $z$ the cloth holds $z$ kilograms of water for each square metre. We call this number the wetness. Each place of the sail has one, just as each place has a height, and so the wetness is a function on the cloth.

![Figure 2. The sail on its three points. The darker, the wetter. On each dashed line the wetness is the same.](figs/02-en.svg)

How large is the sail? It is a triangle whose three sides are all $\sqrt2$ metres long, and such a triangle has the area $\frac{\sqrt3}2\approx0.866$ square metres.

Oliver was done at once. At the bottom the wetness is $0$, at the top it is $1$, so on average it is $\frac12$, and half a kilogram on each of $0.866$ square metres makes $433$ grams. The cook raised her eyebrows. That was more water than the kettle had lost. Now she would have to count the spoons as well.

## Four pieces, sixteen pieces

Look at the sail once more. At the bottom, where it is almost dry, it is wide. At the top, where it is soaked, there is only a narrow corner. So little cloth is very wet and much cloth is hardly wet, and whoever takes the middle between the driest and the wettest place forgets how much cloth each of them has.

Alice drew lines between the middles of the sides. Now the sail consists of four equal triangles of $0.2165$ square metres each. In such a small triangle the wetness does not change so much, and she used the one in its middle. The **middle of a triangle** is the point where the three lines meet that run from a corner to the middle of the opposite side. We take one thing about it as known: it lies two thirds of the way from the corner. In the top piece such a line runs from the height $1$ down to the height $\frac12$, and two thirds of the way down is the height $\frac23$. That is also the average of the three corners, $\frac13\left(1+\frac12+\frac12\right)$, and it is so in every triangle.

![Figure 3. The sail lying flat, in four pieces. In each piece stands the wetness in its middle.](figs/03-en.svg)

| Piece | Heights of its corners | Height of its middle | Water, in kg |
|---|---|---:|---:|
| top | $1$, $\frac12$, $\frac12$ | $2/3$ | $0.144$ |
| bottom left | $\frac12$, $0$, $0$ | $1/6$ | $0.036$ |
| bottom right | $\frac12$, $0$, $0$ | $1/6$ | $0.036$ |
| between them | $0$, $\frac12$, $\frac12$ | $1/3$ | $0.072$ |

Together this is $0.2165\cdot\left(\frac23+\frac16+\frac16+\frac13\right)=0.2165\cdot\frac43$, about $0.289$ kilograms. The kettle had lost $290$ grams. The cook gave Oliver back his spoon.

Perhaps this was luck, and smaller pieces give something else? For this sail they do not. The four middle heights have the average $\frac13$, and that is also the height of the middle of the whole sail. When one cuts one of the small triangles into four, the same thing happens again inside it. So the sum stays the same with sixteen pieces and with sixty-four, because this wetness grows evenly. In general the sum changes with each cut, and it settles down when the pieces become smaller, just as the sum of the boards did on Wednesday.

The number on which the sums "wetness here times area of this piece" settle is called a **surface integral**. For a function $f$ on a surface $S$ one writes

$$\iint_S f\,dS,$$

and $dS$ is the small piece of cloth from Wednesday. If $f$ is $1$ everywhere, each square metre counts as one, and the integral is the area itself. If $f$ is a wetness, the integral is the water. If one divides it by the area, one gets the average, here $0.289:0.866\approx\frac13$.

::: {.verse}
**The Cook's Advice**

| The topmost corner may be wet,
| But look down all the sail:
| One dripping corner does not yet
| Tell you the whole long tale.
|
| Up there the cloth is wet but small,
| Below it's wide and dry.
| So weigh each patch and add them all,
| The low ones and the high.
:::

## From above

Nell counted in her own way. She never measures on the cloth, she measures on the ground. Under the sail is the triangle with the corners $(0,0)$, $(1,0)$ and $(0,1)$, and over the place $(x,y)$ the sail has the height $1-x-y$. So she let Oliver add the heights over small squares of ground. That is the volume of the space under the sail. This space is a pyramid on a ground of $\frac12$ square metre with the height $1$, so it has $\frac13\cdot\frac12\cdot1=\frac16$.

"One sixth of a kilogram," said Oliver, "$167$ grams." And there the cook's hand went to the spoon again.

![Figure 4. A small square of ground and the piece of sail above it. The pole of the sail has the length √3, so the piece is √3 times as large as its square. The pole is drawn at half its length.](figs/04-en.svg)

The heights were right, but he had multiplied them by pieces of ground, and the water does not hang in the ground. The sail has the slopes $-1$ and $-1$, so on Tuesday's rule the pole is $(1,1,1)$ with the length $\sqrt3$. Each piece of the sail is $\sqrt3$ times as large as the ground under it. And $\sqrt3\cdot\frac16\approx0.289$ is right again. So this is how one calculates a surface integral with two threads: take $f$ at the place on the cloth, multiply by the length of the pole there, and integrate over the flat region $D$:

$$\iint_S f\,dS=\iint_D f\bigl(\mathbf r(u,v)\bigr)\,\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv.$$

On the slanted sail the pole is equally long everywhere. On the round tent it grows towards the edge, and then it has to stay inside the integral. Early that morning dew had lain on the round tent, and the nearer to the grass, the more. Say that at the distance $s$ from the mast there were $\frac1{10}(1+s^2)$ kilograms on each square metre: $0.1$ at the top and $1$ at the edge, where $s=3$. The pole has the length $s\sqrt{1+s^2}$, as on Wednesday, and $\theta$ goes round once. So the dew weighed

$$\int_0^{2\pi}\!\!\int_0^3\frac{1+s^2}{10}\cdot s\sqrt{1+s^2}\;ds\,d\theta=\frac{2\pi}{10}\cdot\frac{10^{5/2}-1}5\approx39.6$$

kilograms, because $\frac15(1+s^2)^{5/2}$ has the slope $s\,(1+s^2)^{3/2}$. Without the pole Oliver would have found $15.6$.

## The lamp that stays

Now the cook had a wish of her own. Over the long table a lamp was to hang, and its shade was half a ball of thin metal with a radius of $20$ centimetres, the opening below. She wanted it to sit on two pins in a fork, so that one can turn the light with a finger to any guest, and it stays there. If the pins sit too high, the shade swings back each time. If they sit too low, it tips over. They must be at the height of the **balance point**. That this is the average height of the metal above the rim is a law of physics, and we take it on trust.

An average again. Oliver let a pointer run over the shade, from the top down to the rim, a quarter of a circle in four equal steps of $22.5°$, and noted the height in the middle of each strip.

| Strip, from the top | Height of its middle | Share of the metal |
|---|---:|---:|
| $0°$ to $22.5°$ | $19.6$ cm | $8\,\%$ |
| $22.5°$ to $45°$ | $16.6$ cm | $22\,\%$ |
| $45°$ to $67.5°$ | $11.1$ cm | $32\,\%$ |
| $67.5°$ to $90°$ | $3.9$ cm | $38\,\%$ |

The average of his four heights is $12.8$ centimetres. There he put the pins, and the shade swung back each time and lit his own boots. It was the same mistake as with the sail. The strip at the top is a small cap, the one at the rim is a long belt, and he had counted them alike. The last column comes from Wednesday: the metal between two heights is $2\pi a$ times the difference of the heights, so a strip has as large a share of the metal as it has of the height. With these shares the average is $19.6\cdot0.08+16.6\cdot0.22+11.1\cdot0.32+3.9\cdot0.38\approx10.3$, and finer strips bring it down to $10$.

![Figure 5. On the left Oliver's strips, equal in angle but not in metal. On the right the shade on its pins, seen along them, so that the fork looks like a single line: at 12.8 cm the shade swings back, at 10 cm it stays as one leaves it.](figs/05-en.svg)

Alice did not need any strips of Oliver's kind. She cut the shade into slices of equal height, $5$ centimetres each. We know that they all have equally much metal, $2\pi\cdot20\cdot5\approx628$ square centimetres. Then every height counts the same, and the average of all heights from $0$ to $20$ is $10$, half the radius.

"And the pudding?" asked the cook. She had taken the second shade as a mould and wanted to know where two skewers must go in, so that she can turn the pudding over in the air. But a pudding is full inside, and there things are different. Its slices are discs, and the lowest disc is the largest.

| Slice | Middle height | Shade, in cm² | Pudding, in cm³ |
|---|---:|---:|---:|
| $0$ to $5$ | $2.5$ | $628$ | $6152$ |
| $5$ to $10$ | $7.5$ | $628$ | $5367$ |
| $10$ to $15$ | $12.5$ | $628$ | $3796$ |
| $15$ to $20$ | $17.5$ | $628$ | $1440$ |

![Figure 6. The shade and the pudding in the same four slices. The bars show how much each slice has.](figs/06-en.svg)

The disc at the height $h$ has the area $\pi(400-h^2)$, and the last column is the integral of this over the slice. Height times amount, added up and divided by the whole $16\,755$, is about $7.7$ centimetres. With thinner and thinner slices the two sums become integrals:

$$\frac{\int_0^{20}h\cdot\pi(400-h^2)\,dh}{\int_0^{20}\pi(400-h^2)\,dh}=\frac{40\,000\,\pi}{\frac13\cdot16\,000\,\pi}=7.5,$$

three eighths of the radius. So the pudding has its balance point lower than the shade, although both look the same from outside. A surface integral counts only the skin. For a full body one needs a triple integral, as in Chapter 11.

## The road so far

![Figure 7. From the lost soup to the lamp that stays.](figs/07-en.svg)

The cook wrote into her book: soup, $290$ grams, in the sail. Then she gave Oliver a bowl of what was left.

In the afternoon a wind came up and pressed against the big round tent. It went through the new cloth, which is firm, but not tight, and inside the candles leaned over. Nell wanted to know how much air comes through such a skin. And there the children could not even agree on the sign: what comes in for Alice, inside, goes away for Oliver, outside. Who is right?

## The mathematical secret

> **Surface integral.** Let $\mathbf r$ on $D$ be a regular surface $S$ and $f$ a continuous function on it. Then
>
> $$\iint_S f\,dS=\iint_D f\bigl(\mathbf r(u,v)\bigr)\,\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv.$$
>
> **Graph** $z=g(x,y)$ over $D$: $\ dS=\sqrt{1+g_x^2+g_y^2}\,dx\,dy$. **Several pieces** that meet only in their edges: add their integrals.
>
> **Average** of $f$ on $S$: $\ \dfrac1{\text{area of }S}\displaystyle\iint_S f\,dS$.
>
> **Balance point.** If $\rho$ is the mass for each unit of area, then $M=\iint_S\rho\,dS$ is the whole mass, and $\bar z=\frac1M\iint_S z\,\rho\,dS$, in the same way $\bar x$ and $\bar y$.
>
> **Half ball** of radius $a$: the thin skin has $\bar z=\frac a2$, the solid body $\bar z=\frac{3a}8$.

"Continuous" means without jumps, and then we take it on trust, as on Wednesday, that the sums settle down. The Greek letter $\rho$ (say "rho") stands for how heavy the cloth is at a place, and the bar over $z$ means the average. If the cloth is equally heavy everywhere, $\rho$ drops out.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Function on a surface | Blotting paper at each height | Say how wet it is here |
| Surface integral | Wetness times cloth, piece by piece | Water, dew, mass |
| Length of the pole | 167 grams become 289 | Count cloth and not ground |
| Average | A narrow corner counts little | Weigh each place by its area |
| Balance point | The lamp on two pins | Hang up a skin so that it stays |

## Think about it

1. Suppose the sail is equally wet everywhere, with $0.4$ kilograms for each square metre. How much water does it hold, and did one need an integral?
2. A tin can has radius $1$ and height $2$, and a lid and a bottom of the same metal. Find $\iint z\,dS$ over the whole can, with $z=0$ at the bottom.
3. Where is the balance point of a whole thin ball of radius $a$ that stands on the ground? And of the can in question 2?

::: {.answers}
**Answers.** 1. $0.4\cdot0.866\approx0.35$ kilograms. A wetness without change comes out of the integral, and only the area stays. 2. The bottom has $z=0$ and gives $0$. The lid has the area $\pi$ and everywhere $z=2$, so $2\pi$. The wall has the area $2\pi\cdot2=4\pi$ and the average height $1$, so $4\pi$. Together $6\pi$. 3. The ball: at the height $a$, its centre, because each place has a partner that lies just as far on the other side. The can: its whole area is $4\pi+2\pi=6\pi$, and $6\pi:6\pi=1$, the middle of its height.
:::

## History notes

**The lost book.** How did Archimedes find all his balance points and areas? For a long time one only knew his proofs. In the summer of 1906 Johan Ludvig Heiberg of Copenhagen discovered a manuscript of the tenth century that held a lost work, "The Method". In it Archimedes tells that some things first became clear to him by a mechanical method. That was not yet a proof, he says, and geometry had to supply one afterwards. But it is easier to find a proof if one already has some knowledge of the matter.

*Source: J. J. O'Connor and E. F. Robertson, "Archimedes of Syracuse", MacTutor History of Mathematics.*

**The restless earth.** The Jesuit Paul Guldin thought about balance points for many years. In 1622 he published a work on that of the earth. He believed that each large body tries to bring its balance point to the centre of the world. From this he concluded that the earth must move a little all the time. His best known rule, printed in 1640, finds the volume of a turned body from the way of its balance point. Pappus had known it long before him, and historians have argued whether Guldin had read it there and forgotten it.

*Source: J. J. O'Connor and E. F. Robertson, "Paul Guldin", MacTutor History of Mathematics.*
