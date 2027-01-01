---
title: Feathers among the Arrows
form: 2
quote: "I was made to lie under an ear. Nobody said anything about altitude."
by: "A feather, somewhere above the third vane"
---

The reader of the wind vanes hung her pillow on a vane to air it, because a vane was the nearest thing with a point. This is a mistake that one makes once with every pillow. The vane turned, the seam gave way, and the feathers came out one by one and looked at the view.

She lives on a bare slope above the last fields. Forty-nine vanes stand there in seven straight rows, a hundred metres apart, and every morning she walks from vane to vane and writes down what each of them says. Alice and Oliver had come to see this. Instead they saw a pillow that was getting thinner.

Oliver took the empty end of the pillowcase and promised to bring the feathers back. The vane with the pillow pointed north, so he ran north, two hundred metres in one minute. He arrived out of breath and held the pillowcase open. He waited, and not one feather came.

Where does a feather go, when the wind is a different one at each place?

## One arrow for each place

In the middle of the slope stands a pole. From there the reader counts hundreds of metres, $x$ to the east and $y$ to the north. The pole is at $(0,0)$, and the pillow was hanging at $(2,0)$, two hundred metres east of it.

What a vane says she also writes as two numbers, one for the east and one for the north. They tell how many hundreds of metres a light thing would be carried in one minute, if it met the same wind all the way. This is a part of her page for that morning.

| Place | Wind there | In words |
|---|---|---|
| $(1,0)$ | $(0,1)$ | 100 metres to the north in a minute |
| $(2,0)$ | $(0,2)$ | 200 metres to the north |
| $(2,1)$ | $(-1,2)$ | 100 metres to the west and 200 to the north |
| $(0,2)$ | $(-2,0)$ | 200 metres to the west |
| $(-2,0)$ | $(0,-2)$ | 200 metres to the south |
| $(0,0)$ | $(0,0)$ | no wind |

![Figure 1. The six places of the table. Each arrow begins at its place and ends where a light thing would be after one minute, if it met the same wind all the way.](figs/01-en.svg)

Alice read the page twice and found the rule behind it: the two numbers of the place change their seats, and the new first one changes its sign. At the place $(x,y)$ the wind is $(-y,x)$. The rule also gives an arrow for each place between the vanes.

Such a rule is called a **vector field**: it gives one arrow to every place of a region. Nothing grows in this kind of field. The word only says that the whole region is covered. One writes $F$ for the field and $F(x,y)=(-y,x)$ for the arrow at the place $(x,y)$. At the pole the arrow is $(0,0)$, and that is an arrow too, though it is hard to draw.

If one draws all forty-nine arrows in their true length, they lie across each other like spilled matches. So on the map every arrow is drawn at one quarter of its length. The factor is the same for all of them, and one can still see where the wind is twice as strong.

![Figure 2. The whole map of that morning. All arrows are drawn at one quarter of their length. Far from the pole the wind is strong, and near the pole it is weak.](figs/02-en.svg)

## Where the feathers went

Oliver had trusted the arrow at $(2,0)$. That arrow was right, but only at its own place. A moment later the feather was a little farther north, and at that place the wind already blew a little to the west. At the next place it blew still more to the west. While Oliver stood at $(2,2)$, the first feather was almost a hundred metres away from him and was leaving to the left.

Look from the pole to the feather. The line of sight is the arrow $(x,y)$, and the wind there is $(-y,x)$. Their product is

$$x\cdot(-y)+y\cdot x=0,$$

and the product 0 means a right angle (Chapter 1). So the wind pushes the feather neither away from the pole nor towards it. One can check this with the square of the distance, $x^2+y^2$. It changes at the speed $2x\cdot x'+2y\cdot y'$, where the dash means "how fast this number changes". The feather does what the wind says, so $x'=-y$ and $y'=x$, and the speed is $-2xy+2xy=0$. The distance stays what it was. The feather goes round in a circle.

![Figure 3. Oliver ran straight on with the first arrow. The feather met a new arrow at each place and went round the pole. The blue arrows are drawn shorter than they are.](figs/03-en.svg)

How fast does it go round? At the distance 2 the arrow has the length 2, and the circle has the length $2\pi\cdot2$. So one round takes $2\pi$ minutes, about 6.28. A feather at the distance 1 has half the speed and half the way. Every feather on this slope, near or far, needs the same time for its round.

With the sine and the cosine one can say where the feather is after $t$ minutes. They are the two coordinates of a point that starts in the east and walks the way $t$ on a circle of radius 1. Here the circle is twice as large:

$$\mathbf r(t)=(2\cos t,\;2\sin t),\qquad \mathbf r'(t)=(-2\sin t,\;2\cos t).$$

The second pair is the velocity of the feather. Compare it with the first pair: the numbers have changed seats, and the new first one has changed its sign. So at each moment the velocity is the arrow of the place where the feather is.

| Minutes | Place of the feather | Its velocity, the wind at this place |
|---:|---|---|
| 0 | $(2,0)$ | $(0,2)$ |
| 1 | $(1.08,1.68)$ | $(-1.68,1.08)$ |
| 2 | $(-0.83,1.82)$ | $(-1.82,-0.83)$ |
| 3 | $(-1.98,0.28)$ | $(-0.28,-1.98)$ |
| $2\pi$ | $(2,0)$ | $(0,2)$ |

A path with this property is called a **flow line** of the field: at each moment its velocity is the arrow of the field at the place where it is just then. In signs, $\mathbf r'(t)=F(\mathbf r(t))$.

Alice had meanwhile sat down in the grass beside the vane at $(2,0)$. After a little more than six minutes the first feather came from the south, and the others came behind it in the order in which they had left. She only had to hold up the corners of her apron.

::: {.verse}
**To a Person with a Pillowcase**

| Don't chase a feather through the air.
|     It never goes for long
| The way the arrow pointed where
|     It started. You'd be wrong.
|
| It asks each arrow on its track
|     Which way it ought to blow.
| If all the arrows lead it back,
|     Sit down, and let it go.
:::

## Three other mornings

The reader was glad about her pillow and unhappy about the seam. Alice asked to see the pages of some other mornings before anybody put a pillow on a vane again.

On the first page the wind was $(1,\frac12)$ at all places. Here Oliver's way of thinking is right, and a feather goes straight on for ever.

On the second page the wind at $(x,y)$ was $(x,y)$, the line of sight itself. So a feather goes straight away from the pole. The speed at which its distance grows is the distance. In one direction we know this from N1: such a number grows like $e^t$, by the factor $e\approx2.72$ in each minute. After $2\pi$ minutes, when the round wind brings a feather home, this wind would have carried it from 200 metres to about 107 kilometres, if it blows by the same rule so far out.

On the third page the wind was $(x,-y)$. A feather goes away from the middle to the east and at the same time comes down from the north. Let one go at $(\frac12,2)$. The first number doubles in about 0.69 minutes, because $e^{0.69}$ is about 2, and the second one halves in the same time.

| Minutes | $x$ | $y$ | $x\cdot y$ |
|---:|---:|---:|---:|
| 0 | $\frac12$ | 2 | 1 |
| 0.69 | 1 | 1 | 1 |
| 1.39 | 2 | $\frac12$ | 1 |

The product does not change, and not only at these three moments. Its speed is $x'y+xy'$, and with $x'=x$ and $y'=-y$ this is $xy-xy=0$. So the feather goes along the curve $xy=1$, a hyperbola. Think of the rectangle between the pole and the feather: it becomes longer and lower, and its area stays 1.

![Figure 4. Three other mornings with some flow lines. The dot is the start. Left: the steady wind. Middle: straight out. Right: the curve on which x times y is 1, with two rectangles of area 1.](figs/04-en.svg)

"I shall air the pillow indoors," said the reader.

## What one can ask such a map

Oliver now had a great respect for the map and wanted to ask it everything. Some questions are too large for it.

| Question | Answer |
|---|---|
| Does each place have its own flow line? | Yes, exactly one, if $P$ and $Q$ in $F=(P,Q)$ have partial derivatives without jumps. |
| How long can one follow it? | Some time for certain, but the map does not promise for ever. |
| Does the drawn line tell the time? | No. With $(-2y,2x)$ a feather runs on the same circle, and the round takes 3.14 minutes. |
| And if the wind changes during the walk? | Then this map is too small. It knows one arrow for each place and no clock. |

The first two answers we take on trust. One sees a part of the reason: where two flow lines cross, one arrow would have to send the same feather in two directions. But two lines could also touch gently and part again, and it takes a theorem about differential equations to exclude this. It is the theorem of Picard and Lindelöf, and its proof belongs in a book about such equations.

Not every vector field is a wind. In Chapter 4 every place of a mountain had its **gradient**: an arrow $\nabla f$ that points up the steepest way and stands at a right angle to the contour line. So every smooth mountain $f$ gives a field. The round bowl with the height $\frac12(x^2+y^2)$ has the slopes $x$ to the east and $y$ to the north, and its arrows are those of the second page. The third page belongs to the saddle $\frac12(x^2-y^2)$. A feather that follows such arrows always climbs, because the arrow points uphill at every place where it is not zero.

![Figure 5. Two hills from above. The thin lines are contour lines, and the arrows are the gradients. Everywhere the arrow is at a right angle to the contour line.](figs/05-en.svg)

## The road so far

![Figure 6. From one vane to the whole way of a feather.](figs/06-en.svg)

In the evening the reader counted her feathers, and one was missing. Alice found it at the foot of the pole. It had fallen down there in the morning, at the one place with the arrow $(0,0)$, and it had not moved all day.

::: {.verse}
**Four Mornings**

| The first wind brought the feathers back,
|     The second blew them straight.
| The third one left an empty sack,
|     And we were left to wait.
|
| The fourth one made them sink and slide
|     Along a bending lane,
| And east times north, when multiplied,
|     Came out the same again.
:::

A feather goes where the wind goes. A person has shoes and a will of his own, and he crosses the wind in any direction he likes. Sometimes it pushes him from behind, sometimes it stands in his way. How much does the wind give him on his whole walk?

## The mathematical secret

> **Vector field.** A vector field on a region $D$ of $\mathbb R^n$ is a map $F:D\to\mathbb R^n$. In the plane $F(x,y)=(P(x,y),Q(x,y))$.
>
> **Flow line.** A path $\mathbf r(t)$ in $D$ is a flow line of $F$ if $\mathbf r'(t)=F(\mathbf r(t))$ for all its times $t$.
>
> **One through each point.** If the partial derivatives of $F$ exist and are continuous, and the region is open, then through every point of $D$ goes exactly one flow line, at least for a short time.
>
> **Gradient field.** If $F=\nabla f$, then the arrows are perpendicular to the contour lines of $f$. Along a flow line the height never falls: $\frac{d}{dt}f(\mathbf r(t))=\lVert\nabla f(\mathbf r(t))\rVert^2\ge0$.

The sign $\mathbb R^n$ means all lists of $n$ numbers, and $F:D\to\mathbb R^n$ says that $F$ makes an arrow from each place of $D$. A region is open if around each of its places there is a little room in every direction. Two bars $\lVert\cdot\rVert$ mean the length of an arrow. The last line comes from the chain rule (Chapter 5): the height of a walker changes at the speed $\nabla f\cdot\mathbf r'$, and here $\mathbf r'$ is $\nabla f$ itself.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Vector field | Forty-nine vanes, each with its own arrow | Describe a wind, a weight or a slope at all places at once |
| One scale for all arrows | The map at one quarter | Compare strong and weak places |
| Flow line | A feather that asks at each place | Follow a thing that drifts |
| The wind $(-y,x)$ | The arrow square to the line from the pole | Know that the feather comes back |
| The wind $(x,-y)$ | A rectangle that gets longer and lower | Find what stays the same on the way |
| Gradient field | Arrows square to the contour lines | See a mountain as a wind that blows uphill |

## Think about it

1. In the wind $(y,0)$, where does a feather go that starts at $(0,1)$? Where does one go that starts at $(0,-1)$, and one at $(0,0)$?
2. On the morning with the wind $(-y,x)$ the reader lets one feather go at the distance 1 and one at the distance 3, both in the east. Where are they after $\pi$ minutes?
3. All arrows of a map are made half as long. What happens to the flow lines, and what happens to the time?

::: {.answers}
**Answers.** 1. On its way $y$ does not change, so the first goes straight to the east with the speed 1, and the second straight to the west. The third stays where it is, like every feather on the line $y=0$. 2. After $\pi$ minutes each has made half a round. They are at $(-1,0)$ and $(-3,0)$, both exactly in the west. 3. The lines on the map stay the same, because all directions stay the same. Each way takes twice as long.
:::

## History notes

**A map of the winds.** In 1686 Edmond Halley, whose name is now on a comet, published a map of the world that showed the prevailing winds over the oceans. It was the first weather chart to be published. He was then an editor of the journal of the Royal Society. Twelve years later he went to sea himself. His first voyage ended early, because he had trouble with his crew. The second one, from 1699 to 1700, took him round the shores of the Atlantic, and afterwards he published charts of the compass needle, with lines that join the places where the needle turns away from north by the same angle. In both works every place of the sea has its own direction, as on the slope with the vanes.

*Source: J. J. O'Connor and E. F. Robertson, "Edmond Halley", MacTutor.*
