---
title: A Slice East, a Slice North
form: 2
quote: "The mountain is perfectly regular. It is only the customers who keep walking in different directions."
by: "Edmund, of Edmund & Sons, Summit Branch"
---

On the counter in the hut stood a mountain that was for sale by the slice.

It was made of plaster. It was forty centimetres long and forty wide, and it was a careful copy of the mountain outside, with a red bead at its middle for the hut. Behind the counter stood Edmund. The firm of Edmund & Sons has a shop in every country, and in every shop there is an Edmund, who measures everything twice and complains about the post. This one had the Summit Branch. He cut the plaster with a wire, like cheese, and wrapped each slice in paper.

Above his door hung a sign: *Steepness of this mountain: 300 metres to the kilometre.* It was painted in gold, and no guest had ever come back without a complaint about it. The one who had gone east found that it was true only for the first steps. The one who had gone south had run all the way, although he was not in a hurry. The one who had gone northwest had walked on the level with a full cup of tea, and wished to know where the steepness had been kept.

"I measured it twice," said Edmund. That was so. He had measured it twice to the east.

Alice and Oliver had come up by the mule path. On a path there is one slope at each place. But here one could step out of the door in every direction. What is the slope of a mountain?

## A map for the plaster

Edmund laid the map beside the plaster.

![Figure 1. The plaster mountain and its map. On the map each line joins places of the same height, in metres. Such a line is called a contour line. A is the hut at (0, 0), B is the summit at (1, 1), and C is the bottom of the hollow at (−1, −1).](figs/01-en.svg)

The hut is at $(0,0)$. The first number, $x$, counts the kilometres to the east, and the second, $y$, those to the north. Such letters are called **variables**, because their values may change. On this mountain the height in metres follows one rule:

$$h(x,y)=1200+100\,(3x-x^3)+100\,(3y-y^3)$$

At the hut both brackets are $0$, and the height is $1200$ metres. On the whole map no place is higher than B with its $1600$ metres, and none is lower than C with its $800$. Three places on its edge are as high as B, and three are as low as C. Ten centimetres of plaster are one kilometre of mountain, in height as well as in width. So every slope on the counter is the same as the slope outside.

## The cut to the east

Edmund pulled his wire through the red bead, straight from west to east. He took the front half away, and Oliver bent down to look at the cut face. Its upper edge was a curve, as simple as a curve in an exercise book.

![Figure 2. The cut through the hut from west to east. The heights are drawn three times too large. The blue line touches the curve at the hut and climbs 300 metres in one kilometre.](figs/02-en.svg)

On this cut $y$ is $0$ everywhere, so the bracket with $y$ is $0$ too. The height is $1200+100\,(3x-x^3)$, and only $x$ is left to move. This is an old question: how steep is a curve at one point? One takes a way to the east, divides the rise by the way, and makes the way shorter. After $0.1$ kilometres, for example, $3x-x^3$ is $0.3-0.001=0.299$, so the height is $1229.9$ and the rise is $29.9$ metres.

| Way to the east, in km | Height, in m | Rise, in m | Rise divided by way |
|---:|---:|---:|---:|
| 1 | 1400 | 200 | 200 |
| 0.5 | 1337.5 | 137.5 | 275 |
| 0.1 | 1229.9 | 29.9 | 299 |
| 0.01 | 1202.9999 | 2.9999 | 299.99 |

The last column goes to $300$. So the gold sign told the truth about one place and one direction.

This number is called the **partial derivative** of the height with respect to $x$ at the hut: the slope that one finds when only $x$ changes and $y$ stays where it is. It tells only the part of the change that $x$ alone brings about. One writes it with a round d:

![Figure 3. How to read the sign. The round d says that only the variable below it moves, and that all others stand still.](figs/03-en.svg)

## The cut to the north

Then Edmund took a second plaster mountain from the shelf and pulled the wire from south to north. Now $x$ stands still at $0$, and $y$ moves. In the rule of the height, $x$ and $y$ play the same part, so the table for the north has the same numbers. At the hut the partial derivative with respect to $y$ is $300$ as well.

Nobody needs a new table for each place. On a cut to the east $y$ stands still, so everything that contains only $y$ is a fixed number, and the slope of a fixed number is $0$. What remains is the derivative of $300x-100x^3$, as in N1, the volume on functions of one variable. For the north it is the other way round:

$$\frac{\partial h}{\partial x}=300\,(1-x^2)\qquad\frac{\partial h}{\partial y}=300\,(1-y^2)$$

These are slopes for each place, and the place must be named. At the hut they are $300$ and $300$. Half a kilometre to the east, at $(0.5,\ 0)$, they are $225$ and $300$. A whole kilometre to the east, at $(1,\ 0)$, they are $0$ and $300$: whoever stands there and looks east has level ground before his boots, while the slope to the north is as steep as at the hut.

## The third cut

Oliver asked for a slice that went neither east nor north. A direction can be given by an arrow on the map. He chose 3 to the east and 4 to the north, because then the arrow is exactly $5$ long, and he put $3t$ and $4t$ into the rule for the height. The part $3x+3y$ gives a rise of $100\,(9t+12t)=2100\,t$ metres. The cubes take away only $9100\,t^3$, which is next to nothing when $t$ is small. So Oliver wrote down the slope $2100$.

He looked from the number to the window. A slope of $2100$ metres for one kilometre is nearly a wall, and there was a cow on it.

It was Alice who measured the way instead of the height. The arrow is $5$ kilometres long, so the way to $(3t,\ 4t)$ is not $t$ kilometres but $5t$. Divided by the true way, the rise of $2100\,t$ metres gives $2100:5=420$, and the cow was safe.

To be sure of it, they made the arrow $5$ times as short. The arrow $(\frac35,\frac45)$ is exactly one kilometre long, because $0.36+0.64=1$. Whoever goes $s$ kilometres along it is at $(0.6s,\ 0.8s)$. In the rule of the height, $3x+3y$ becomes $1.8s+2.4s=4.2s$, and $x^3+y^3$ becomes $0.216s^3+0.512s^3=0.728s^3$. So the edge of the third cut is

$$1200+420\,s-72.8\,s^3$$

After $0.1$ kilometres the height is $1241.9272$, which gives a slope of $419.272$. After $0.01$ kilometres it is $1204.1999272$, and that gives $419.99272$. The slope at the hut in this direction is $420$.

![Figure 4. The third cut. On the left is the arrow on the map: 0.6 to the east and 0.8 to the north make a way of 1 kilometre. On the right are the edges of the cuts to the east and along the arrow, with the heights three times too large.](figs/04-en.svg)

Edmund measured it a second time. To the east 300, to the north 300, and between the two a way that is steeper than both!

The slope in any chosen direction is called the **directional derivative**: the rise for one unit of way, when one starts at the place and goes straight along an arrow of length $1$. The two partial derivatives are the directional derivatives for the arrows $(1,0)$ and $(0,1)$. If somebody uses an arrow that is five times as long, he gets a number that is five times as large, and he must say so.

A few more cuts gave the slopes in eight directions, like the spokes of a wheel. To the northwest, for example, one goes as far to the west as to the north. What $x$ takes away, $y$ gives back, so the height stays $1200$ all the way. That was the guest with the tea.

![Figure 5. The slope at the hut in eight directions, in metres for a kilometre. Orange goes up, blue goes down, and the grey way is level. The two numbers 424 are rounded.](figs/05-en.svg)

::: {.verse}
**The Sign above the Door**

| The first went east and puffed uphill,
|     The second south, and ran.
| The third went northwest, tea in hand,
|     As level as a pan.
|
| One number hung above the door,
|     And each of them had read it.
| It never asked them where they went,
|     And so it got no credit.
:::

## When the other variable stays

On the mountain, the variable that stood still dropped out of the sum. That is not always so. Edmund packed his slices in boxes with a square bottom. For these boxes $x$ and $y$ get a new meaning: $x$ is now the height of the box and $y$ the side of the square, both in decimetres. The volume is $xy^2$. A box of height $2$ on a square with side $3$ holds $18$ cubic decimetres. What makes it grow faster, more height or more side?

If only the height grows, from $2$ to $2.01$, the volume becomes $2.01\cdot9=18.09$. That is $0.09$ more for $0.01$, so the slope is $9$. The square below it has stood still, but it stays in the answer as the factor $y^2=9$. If only the side grows, from $3$ to $3.01$, the volume becomes $2\cdot9.0601=18.1202$, and the slope comes near to $12$. So the side wins, and this time the height stays as a factor:

$$\frac{\partial(xy^2)}{\partial x}=y^2\qquad\frac{\partial(xy^2)}{\partial y}=2xy$$

![Figure 6. One box, two ways to grow. A little more height puts a thin plate of area 9 on the top. A little more side puts two thin plates of area 6 on two sides.](figs/06-en.svg)

A variable that stands still is treated like a fixed number. In a sum it vanishes, and in a product it stays as a factor.

| What one asks | Where one walks | At the hut |
|---|---|---:|
| Partial derivative with respect to $x$ | along the cut with $y$ fixed | 300 |
| Partial derivative with respect to $y$ | along the cut with $x$ fixed | 300 |
| Directional derivative along $(\frac35,\frac45)$ | along the straight line in this direction | 420 |
| Directional derivative along $(-1,0)$ | to the west, so against the first cut | −300 |

## The road so far

![Figure 7. From the sign to the wheel. A mountain has a slope only when one names a place and a direction.](figs/07-en.svg)

Edmund took the gold sign down. He painted a new one with an empty line for the direction and another for the place. While the paint dried, Oliver played with the numbers of the third cut. He multiplied the slope to the east by $0.6$ and the slope to the north by $0.8$, and added:

$$0.6\cdot300+0.8\cdot300=180+240=420$$

The box did the same. The sum is $0.6\cdot9+0.8\cdot12=15$. And if the height grows by $0.006$ while the side grows by $0.008$, a way of $0.01$, then the volume becomes $2.006\cdot3.008^2\approx18.1504$. That is $15.04$ for each unit of way, and shorter ways come nearer to $15$. So one could save the plaster! Two cuts would be enough, and all other slopes would follow from them on paper. Edmund was so pleased that he ordered a rubber stamp at once, with the words *Two slopes know everything*.

Is that a law, or is this only a polite mountain? The answer came with the next post.

## The mathematical secret

> Let $f$ give one number $f(x,y)$ to each place, and let $(a,b)$ be a place inside its map.
>
> **Partial derivatives:** hold one variable still and differentiate with respect to the other,
>
> $$\frac{\partial f}{\partial x}(a,b)=\lim_{t\to0}\frac{f(a+t,\,b)-f(a,b)}{t}$$
>
> $$\frac{\partial f}{\partial y}(a,b)=\lim_{t\to0}\frac{f(a,\,b+t)-f(a,b)}{t}$$
>
> **Directional derivative** along the arrow $\mathbf u=(u_1,u_2)$ of length $1$:
>
> $$D_{\mathbf u}f(a,b)=\lim_{t\to0}\frac{f(a+tu_1,\,b+tu_2)-f(a,b)}{t}$$
>
> For $\mathbf u=(1,0)$ and $\mathbf u=(0,1)$ these are the two partial derivatives. For an arrow $c\,\mathbf u$ the same limit is $c\,D_{\mathbf u}f(a,b)$.

How to read the signs: $\lim_{t\to0}$ is the number to which the quotient goes when the way $t$ becomes short, from both sides. $\frac{\partial f}{\partial x}$ is read "partial d f by d x", and many people write $f_x$ for it. The small $\mathbf u$ below the $D$ names the direction. A partial derivative can fail to exist, just as a curve has no slope at the tip of a roof. With more than two variables one does the same: one moves, and all others stand still.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Partial derivative | The edge of one cut, to the east or to the north | See how one variable alone changes the result |
| The round d | All other variables stand still | Know who moves |
| Directional derivative | A cut along an arrow of length 1 | Know the slope in any direction |
| An arrow that is too long | A cow on a wall | Divide by the length |
| A fixed variable as a factor | The bottom of the box | Do not lose it |

## Think about it

1. Walk one kilometre from the hut to the north, to $(0,1)$. What are the slopes to the east and to the north there?
2. Let $f(x,y)=x^2+3xy$. Find both partial derivatives at $(1,2)$.
3. At some place the directional derivative along $\mathbf u$ is $70$. What is it along the opposite arrow $-\mathbf u$, and why?

::: {.answers}
**Answers.** 1. To the east $300\,(1-0)=300$, and to the north $300\,(1-1)=0$. 2. With $y$ fixed the derivative is $2x+3y$, which is $8$. With $x$ fixed it is $3x$, which is $3$. 3. It is $-70$. One walks on the same cut in the other direction, so each rise becomes a fall of the same size.
:::

## History notes

**The round d.** The Marquis de Condorcet used the sign ∂ in a paper of 1770, but he let it mean sometimes one thing and sometimes another. In 1786 Adrien-Marie Legendre was the first to write $\frac{\partial u}{\partial x}$ as we do, "to avoid all ambiguity". Then he gave it up again. Carl Gustav Jacob Jacobi brought it back in 1841. Others put brackets round their partial derivatives, and he found that a heap of brackets is a burden for the reader and for the writer. So he kept the straight d for ordinary derivatives and took the round one for partial ones.

*Source: Jeff Miller, "Earliest Uses of Symbols of Calculus", MacTutor, University of St Andrews.*

**The steepest street.** In April 2020 Baldwin Street in Dunedin, New Zealand, became the steepest street in the world again. It had lost the title to Ffordd Pen Llech in Harlech, Wales. The team from Dunedin had compared the shapes of the two streets and found that one must say along which line one measures, or a straight street and a curved one cannot be compared fairly. The rule now names the middle line of the road. Along this line Baldwin Street has a slope of 34.8 percent, and Ffordd Pen Llech has 28.6 percent.

*Source: Guinness World Records, "Baldwin Street in New Zealand reinstated as the world's steepest street", April 2020.*
