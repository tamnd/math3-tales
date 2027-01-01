---
title: A Box in the Water
form: 2
quote: "I have plus three and he has minus three, and we have both measured the same wall."
by: "Alice, in the matter of the box"
---

"Whoever opens the box," said the leaflet, "loses the guarantee."

The box was called Artificial Spring and came from Edmund & Sons. It was one metre long from west to east, two metres from south to north and three metres high, and its six walls were of fine wire. The stream warden had sunk it in her pond. Somewhere inside it water arose, and it came out through the wire. Looking in, one saw only a grey fog of bubbles. The warden wanted to know how much water the thing gave, for that was what she had to pay for. But she also wanted to keep the guarantee.

So the three of them could only work at the walls. They held a gauge against the wire. It shows how fast the water comes straight out. Water that only slides along the wall does not count. Each wall gave the same speed at all its places.

| Wall | Speed straight out, metres per sand glass | Area, square metres | Out through it |
|---|---:|---:|---:|
| east | $1$ | $6$ | $6$ |
| west | $0$ | $6$ | $0$ |
| north | $8$ | $3$ | $24$ |
| south | $0$ | $3$ | $0$ |
| top | $9$ | $2$ | $18$ |
| bottom | $0$ | $2$ | $0$ |
| all six | | | $48$ |

![Figure 1. The box and its six walls. The arrows show the water that comes straight out. Through the three other walls nothing comes.](figs/01-en.svg)

That is $48$ cubic metres for each sand glass. What goes out through a skin in this way is called the **flux**. In the first tale we counted it for a very small cage. Here the cage was as big as a wardrobe. The amount of water inside did not change, so what went out must also arise inside. But where?

## Plus three and minus three

Halfway between south and north one more wall of wire went through the box. It had a slit above it in the top, for the cleaning brush. Through this slit one could let the gauge down on a rod, and the leaflet did not call that opening. So one could measure the two halves of the box, each one metre long, while the water ran as before. Alice took the south half and Oliver the north half. Each of them measured all six walls of a half, also the wall in the middle, and wrote down a number. Then they compared.

| | South half, Alice | North half, Oliver |
|---|---:|---:|
| east and west | $3$ | $3$ |
| top and bottom | $9$ | $9$ |
| the outer wall, south or north | $0$ | $24$ |
| the wall between them | $+3$ | $-3$ |
| together | $15$ | $33$ |

About the wall between them they could not agree. Alice had measured with out as plus, and so had Oliver. She insisted on three out, he on three in. Each asked the other to correct the mistake, politely at first, and then with the help of the gauge, until both had wet sleeves. Then the warden laid the two sheets side by side and added. $15$ and $33$ are $48$.

![Figure 2. The two halves, drawn apart. What leaves the south half through the inner wall enters the north half through it.](figs/02-en.svg)

Both had measured well. What goes out of one room through an inner wall goes into the next room. So the wall is counted twice, with opposite signs, and falls out. Only the skin of the whole box remains. We have seen the same with the threads of a net, and here it happens with walls.

Oliver now wanted more walls. The box can be cut in thought into six cubes with the side $1$, and for each of them one can add the six walls.

| Height of the cube | South cubes | North cubes |
|---|---:|---:|
| from $2$ to $3$ | $7$ | $13$ |
| from $1$ to $2$ | $5$ | $11$ |
| from $0$ to $1$ | $3$ | $9$ |
| together | $15$ | $33$ |

![Figure 3. The six cubes, seen from the east. The number in each cube is what goes out of it through its own six walls. The orange line is the wall between the two halves.](figs/03-en.svg)

To do this one must know the speed inside too, and the leaflet gives it. Count $x$ metres to the east, $y$ to the north and $z$ upwards from the corner that lies lowest in the south-west. Then the water has the speed $(x^3,y^3,z^2)$. At the east wall $x=1$ and $x^3=1$, as the gauge had shown.

What is left if one goes on cutting? For a very small cube at one place the first tale of this chapter had the answer: the flux out of it is about the divergence there times the volume. Here the divergence is $3x^2+3y^2+2z$. If one takes its value in the middle of each small cube, multiplies by the volume and adds, one gets this:

| Side of the small cubes | Number of cubes | Divergence times volume, added |
|---:|---:|---:|
| $1$ | $6$ | $45$ |
| $\frac12$ | $48$ | $47.25$ |
| $\frac1{10}$ | $6000$ | $47.97$ |

The numbers go to $48$, and the sums themselves go to the integral of the divergence over the box. What goes out through the skin is what arises inside.

## A stick from south to north

Is it exactly $48$, and for every field? For that there is a second way, and it needs no small cubes.

Take a thin straight stick through the box, from the south wall to the north wall. It has the same thickness everywhere, say $0.01$ square metres, and we look only at the part of the water that runs north. It enters at the south end with the speed $0$ and leaves at the north end with the speed $8$. So the stick alone gives $8\cdot0.01=0.08$. Why is there more at its end? Because the speed $y^3$ grew on the way. The growth is the sum of all the small growths along the stick, and this sum is the integral of $3y^2$ from $0$ to $2$, which is $8$. That is the fundamental theorem of the first volume of calculus: whoever adds the rate of growth all along the way gets end minus beginning.

![Figure 4. One stick through the box. The height of the bars shows the speed northwards. The orange steps are its growth from piece to piece, and together they make the $8$ at the end.](figs/04-en.svg)

Now put stick beside stick until the box is full. The ends give the flux through the north wall and the south wall. The insides give the integral of $\partial Q/\partial y$ over the whole box, because one may add in space stick by stick, as in Chapter 10. The same is done with sticks from west to east for $P$ and with sticks from below to above for $R$. The three parts are $24$, $6$ and $18$. For each other field with continuous partial derivatives, and for each other box, it goes in the same way.

::: {.verse}
**The Wall Between**

| "Three out!" said she. "Three in!" said he.
|     They measured it once more.
| The water slipped between the wires
|     As it had done before.
|
| It left her room, it entered his,
|     It did not stop to chat.
| The warden added both of them,
|     And nothing came of that.
:::

## Slanting skin

Not everything in the stream is a box. What happens when a stick comes out through a slanting skin? It cuts a larger piece out of the skin than out of a straight wall. In return the water runs slantingly through this piece, and only the part of the speed along the arrow $\mathbf n$ counts, the unit arrow that points straight out.

| Angle between stick and $\mathbf n$ | Skin for $1$ square centimetre of stick | Part of the speed along $\mathbf n$ | Product |
|---:|---:|---:|---:|
| $0^\circ$ | $1$ | $1$ | $1$ |
| $60^\circ$ | $2$ | $0.5$ | $1$ |
| $75^\circ$ | $3.86$ | $0.26$ | $1$ |

![Figure 5. The same stick ends at three skins. The steeper the skin stands, the larger the cut, and the smaller the part along the arrow.](figs/05-en.svg)

The product is always $1$, apart from the rounding. So the stick carries the same through each skin. The argument with the sticks therefore holds for every solid in which each stick, in each of the three directions, enters once and leaves once. A ball is such a solid, and so are an egg, a tent and a round pipe with its two lids.

The pipe was the warden's next purchase: radius $2$, height $3$, standing upright, with the same field $(x^3,y^3,z^2)$ counted from the middle of its bottom. Through the lid go $9$ times the area $4\pi$, so $36\pi$, and through the bottom nothing. On the round wall $\mathbf n=\frac12(x,y,0)$, because it points straight away from the axis and the radius is $2$. So the speed straight out is $x^3\cdot\frac x2+y^3\cdot\frac y2=\frac12(x^4+y^4)$, and one has to add this all the way round. Oliver began with it and then went to look at the fish.

Alice took the inside. At the distance $r$ from the axis the divergence is $3r^2+2z$. In the cylindrical coordinates of Chapter 11, where the ring at the distance $r$ has the length $2\pi r$, this gives

$$\int_0^3\!\!\int_0^2(3r^2+2z)\,2\pi r\,dr\,dz=72\pi+36\pi=108\pi.$$

So the round wall has to give $108\pi-36\pi=72\pi$. When Oliver came back and added it up, he got the same.

![Figure 6. The pipe with its skin laid apart. Rolled out, the round wall is $4\pi$ long and $3$ high. Together the three parts give what the inside gives in one line.](figs/06-en.svg)

## How large is a thing of which one sees only the skin?

The theorem also works the other way. The field $(x,y,z)$ has the divergence $3$ everywhere. So its flux through a skin is three times the volume inside. For a ball with the radius $a$ and the middle at $0$ the water of this field runs straight through the skin with the speed $a$. The skin has the area $4\pi a^2$, and so the volume is

$$\frac13\cdot a\cdot4\pi a^2=\frac43\pi a^3.$$

One thing must not be forgotten. Along a stick the speed may grow and fall, but its rate of change must be continuous. Suppose that the water in the box stands still below the height $1$ and above it runs upwards with the speed $5$. Then $5\cdot2=10$ goes out at the top, and nothing comes in at the bottom. Yet the divergence is $0$ below the height $1$, and $0$ above it as well. All the water arises in the thin layer between, where the speed jumps and has no derivative. Whoever adds only the divergence misses it.

## The road so far

![Figure 7. From six walls to the whole inside.](figs/07-en.svg)

The warden paid for forty-eight. When the guarantee had run out, they opened the box. In it lay a grey sponge and a second leaflet, which thanked them for not opening the box. While it dried on the grass, Euclid moved in. Oliver thought the box back into the pond, with the cat in a bubble of air in its middle. Then a stick from south to north would come out of the water, pass the cat, and go in again. What does the theorem say about a solid that has a hole inside?

## The mathematical secret

> Let $E$ be a solid that every straight line parallel to one of the three axes enters once and leaves once, if it passes through the inside at all. Let its skin $\partial E$ consist of finitely many smooth pieces, and let $\mathbf n$ be the unit vector that points outwards. Let $\mathbf F$ have continuous first partial derivatives on an open region around $E$.
>
> **Gauss's theorem:** $$\iint_{\partial E}\mathbf F\cdot\mathbf n\,dS=\iiint_E\operatorname{div}\mathbf F\,dV.$$
>
> **Volume by the skin:** $$\operatorname{vol}(E)=\frac13\iint_{\partial E}(x,y,z)\cdot\mathbf n\,dS.$$

On the left $dS$ stands for a small area of skin, and on the right $dV$ for a small volume. In words: the flux out through the skin is the integral of the divergence over the inside. The theorem is also called the divergence theorem. At the equator of a ball the skin stands parallel to the upright sticks, and near it the cuts become longer and longer. So one first leaves out the sticks that come too near to the rim, and then lets the bundle grow up to it. We do not carry out this step.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inner walls fall out | Plus three and minus three | See why only the outer skin counts |
| Sticks | From the south wall to the north wall | Get the theorem exactly, from the fundamental theorem |
| Slanting skin | More skin, less along the arrow | Carry the theorem from the box to the ball and the pipe |
| The shorter side | Oliver went to look at the fish | Choose between skin and inside before one calculates |
| Volume by the skin | The ball in the field $(x,y,z)$ | Find a volume without going in |

## Think about it

1. The field is $(xy,\ yz,\ zx)$, and the box is the cube with the side $1$ that has one corner at $(0,0,0)$ and lies to the east, to the north and above it. What goes out through the skin?
2. A tent has the corners $(0,0,0)$, $(1,0,0)$, $(0,1,0)$ and $(0,0,1)$. Use the field $(x,y,z)$ to find its volume. Why do three of its four walls give $0$?
3. In a field the divergence is $0$ everywhere, and it is good everywhere. Somebody hangs a ball into it, and $7$ cubic metres come in through the upper half of its skin. What happens at the lower half?

::: {.answers}
**Answers.** 1. The divergence is $y+z+x$. On the cube each of the three has the mean $\frac12$, and the volume is $1$, so the flux is $\frac32$. 2. On the three walls in the corner the field runs along the wall and does not go through. On the slanting wall $\mathbf n=\frac1{\sqrt3}(1,1,1)$ and $x+y+z=1$, so the speed straight out is $\frac1{\sqrt3}$. Its area is $\frac{\sqrt3}2$. The flux is $\frac12$, and the volume is a third of it, $\frac16$. 3. There $7$ cubic metres go out. Nothing arises inside the ball, so the two halves together give $0$.
:::

## History notes

**Published in the third attempt.** Mikhail Ostrogradski came to Paris in 1822 to learn mathematics. He was robbed on the journey, and later, when his father sent no more money, he was taken to court for his debts. Cauchy paid them. On 13 February 1826 Ostrogradski gave the Academy a paper in which he stated and proved the theorem of this tale in general. It stayed a manuscript. He presented the theorem again in Paris in August 1827 and in St Petersburg in November 1828, and that version was printed in 1831. Gauss had special cases, one in a work of 1813 and others in 1833 and 1839, and did not know of Ostrogradski's paper. Today the theorem is often named after Gauss alone.

*Source: J. J. O'Connor and E. F. Robertson, "Mikhail Vasilevich Ostrogradski", and J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (D)", MacTutor History of Mathematics.*
