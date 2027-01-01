---
title: How Much Cloth?
form: 2
quote: "I have sold cloth for thirty years, and nobody ever sent back a bill because it was too low."
by: "The cloth merchant, on Wednesday"
---

Nell complained about the bill. It was too small.

The cloth merchant did not know what to do with such a complaint. He had laid his tape across the grass under the round tent, three metres from the mast to the edge, and $\pi\cdot3^2$ is $28.27$. So he had written down $28.27$ square metres of cloth. "The tent stands on them," he said. But the tent does not lie on the grass like a tablecloth. It goes up over it, and with each metre it rises it uses more cloth.

![Figure 1. The merchant has measured the blue line. Nell needs the orange one.](figs/01-en.svg)

Monday's cloth had been just as large as the grass, and when the mast went up, it stretched. Now it was so thin that one could see the clouds through it. So the tent was to get a second skin of firm cloth that does not stretch, sewn from many small pieces, and this skin must be as large as the standing tent. How large is that? With a tape one can measure along a thread. For a bent skin there is no tape.

## Small boards

Nell opened her pattern book at the page for Tuesday. At each place there is a small flat board against the tent, with the two thread arrows as its sides, and the length of the pole is its size. At $(u,v)$ the pole is $(u,v,1)$, so its length is $\sqrt{1+u^2+v^2}$.

They tried it on one piece first: the cloth over the square metre of grass between $(1,1)$ and $(2,2)$. Put one board there, fixed at the corner $(1,1)$. Its pole has the length $\sqrt3\approx1.73$, so the board has $1.73$ square metres. But the cloth is steeper further out, and the board soon stands away from it. So they cut the square metre of grass into four equal squares, gave each one a board of its own at its corner nearest to the mast, and added the four sizes. Each of these boards is as large as the length of its pole times $\frac14$, because the ground under it is only a quarter.

| Boards | Ground under each, in m² | All boards together, in m² |
|---:|---:|---:|
| $1$ | $1$ | $1.73$ |
| $4$ | $1/4$ | $2.05$ |
| $16$ | $1/16$ | $2.21$ |
| $100$ | $1/100$ | $2.30$ |
| $10\,000$ | $1/10\,000$ | $2.36$ |

![Figure 2. The same piece of cloth under 1, 4 and 16 boards, seen from in front of it. The more boards there are, the closer they lie.](figs/02-en.svg)

The sums settle down near $2.37$. This is no accident. Each board leans exactly as the cloth leans at its corner, and on a small piece the cloth hardly changes its lean. At $(1,1)$ the pole has the length $1.732$. A tenth of a metre further on, at $(1.1,1.1)$, it has $1.849$, and a hundredth further on, at $(1.01,1.01)$, it has $1.744$. So on a small piece one length of the pole is as good as another, and the mistake becomes small compared with the board itself.

What the sums settle on is what we call the **surface area**. In words: add up the lengths of the poles, each times the piece of ground, or of flat cloth, to which it belongs. That is a double integral as in Chapter 10:

$$A=\iint_D\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv.$$

The two long signs are the sum over the flat region $D$ with smaller and smaller pieces, and the double bars mean the length of the arrow between them. One test that this is right: a wall of radius $2$ and height $2$ has poles of length $2$ everywhere, as one finds from the two arrows $(-2\sin\theta,2\cos\theta,0)$ and $(0,0,1)$. So the sum gives $2\cdot(2\pi\cdot2)=8\pi$. And if one unrolls the wall, it is a rectangle with sides $4\pi$ and $2$, which is $8\pi$ too.

Now the whole tent. All places at the distance $r$ from the mast have poles of the same length $\sqrt{1+r^2}$, so one can take rings of ground. Three rings are enough for a first answer by hand, each with the pole from its middle:

| Ring, from the mast | Ground, in m² | Length of the pole | Cloth, in m² |
|---|---:|---:|---:|
| $0$ to $1$, middle $0.5$ | $3.14$ | $1.118$ | $3.51$ |
| $1$ to $2$, middle $1.5$ | $9.42$ | $1.803$ | $16.99$ |
| $2$ to $3$, middle $2.5$ | $15.71$ | $2.693$ | $42.29$ |
| together | $28.27$ | | about $62.8$ |

![Figure 3. Three rings of ground and what stands on them, in square metres. The outer ring of the tent is the steepest and takes the most cloth.](figs/03-en.svg)

With finer rings the sum becomes the integral $\int_0^3\sqrt{1+r^2}\;2\pi r\,dr=\frac{2\pi}3(10\sqrt{10}-1)$, which is about $64.1$. The merchant looked at this number, and at his own. He had nearly given away thirty-six square metres of cloth.

## The ball in slices

He would not be caught a second time. For the ball tent of radius $2$ he asked Nell at once for the length of the pole, and since Tuesday one knows it: $2^2\sin\varphi$. The sum over the rectangle of cloth is then $2\pi\cdot2^2\int_0^\pi\sin\varphi\,d\varphi=2\pi\cdot2^2\cdot2=16\pi$, about $50.3$ square metres. For a ball of radius $a$ it is $4\pi a^2$, four times the flat disc through its middle.

Alice wanted to see why it comes out so smooth. She cut the ball into five slices of equal height. The slice at the top is a small cap, the one in the middle is a wide belt, and each of them needs exactly $10.05$ square metres.

![Figure 4. The ball inside a round wall that just touches it, cut into five slices of the same height. The numbers are square metres of cloth, inside the circle for the slice of the ball, on the right for the slice of the wall.](figs/04-en.svg)

Take a very thin slice at the tilt $\varphi$. Its ring has the radius $a\sin\varphi$, which is small near the top. But near the top the cloth lies almost flat, so for the same height one needs a much wider strip. Along the cloth the strip has the width $a\,d\varphi$. The height on the ball is $a\cos\varphi$ with the slope $-a\sin\varphi$, so the strip covers only the height $a\sin\varphi\,d\varphi$. Multiply the way round by the width, $2\pi a\sin\varphi\cdot a\,d\varphi$, and it is $2\pi a$ times the height, without any $\varphi$. So each slice of the ball needs as much as the slice of the wall beside it, and the whole ball as much as the whole wall, $2\pi a\cdot2a$.

## The lantern

Oliver thought that the poles were a detour. In Chapter 3 one had measured a bent path with a string of short straight pieces: put points on the path, join them, take more points, and the length comes out right. For a cloth one would do the same with small flat triangles. All corners on the cloth, the triangles smaller and smaller, and nobody needs a cross product. He bet the washing-up after the feast on it.

To be quite safe he chose something whose area everybody knew, a round wall of radius $1$ and height $1$ with the area $2\pi\approx6.28$. He drew rings on it, eight points on each ring, turned every second ring by half a step, and folded paper from point to point. That gives a pretty lantern. With one layer it had sixteen triangles. Then he put in more rings.

![Figure 5. The round wall and Oliver's lanterns, all equally large. Every corner of every triangle lies on the wall. The numbers are the areas. The lantern with 64 layers is left out, for its lines would run together.](figs/05-en.svg)

| Layers | Triangles | Area of each triangle | Area of the lantern | Area of the wall |
|---:|---:|---:|---:|---:|
| $1$ | $16$ | $0.384$ | $6.14$ | $6.28$ |
| $4$ | $64$ | $0.100$ | $6.40$ | $6.28$ |
| $16$ | $256$ | $0.0377$ | $9.65$ | $6.28$ |
| $64$ | $1024$ | $0.0297$ | $30.45$ | $6.28$ |

With one layer it was a little too small, with four a little too large, and there Oliver was still content. At sixteen he counted the paper again. At sixty-four he had used almost five times as much as there is wall, and still each corner was on the wall.

::: {.verse}
**The Lantern**

| Each corner lay upon the wall,
| I tested them with care.
| I made the triangles so small,
| One hardly saw them there.
|
| And yet the paper was too much,
| However fine the fold.
| A triangle whose corners touch
| Can still lean, uncontrolled.
:::

Alice looked along one single triangle of the lantern with sixteen layers. Its base joins two points of a ring and has the length $2\sin22.5°\approx0.765$. It cuts straight across the bend, so the middle of the base lies inside the wall, by $1-\cos22.5°\approx0.076$. Its third corner is on the next ring, back on the wall, but only $\frac1{16}=0.0625$ higher. So the paper goes further outward than upward and leans far over.

![Figure 6. One triangle with sixteen layers. From above one sees how far the base cuts in. From the side one sees that the paper leans far over, and that its pole does not point where the pole of the wall points. Both poles stand on the outside.](figs/06-en.svg)

If the triangle stood upright like the wall, it would have the area $\frac12\cdot0.765\cdot0.0625\approx0.0239$, and all $256$ together would have $6.12$. In fact its height along the paper is $\sqrt{0.0625^2+0.076^2}\approx0.0985$. So its area is $\frac12\cdot0.765\cdot0.0985\approx0.0377$, and $256$ of them make $9.65$. With more layers the step up gets smaller, but the way inward stays $0.076$, because there are still only eight points on each ring. In the end the triangles lie almost flat, one on top of the other, like a pile of collars.

![Figure 7. The four lanterns against the wall. A smaller triangle is not enough.](figs/07-en.svg)

"Then I need more points on each ring," said Oliver, "so that the triangles really get small." That helps, if the layers do not grow too fast. Put $m$ points on a ring and take $n$ layers. Each layer is $\frac1n$ high. The base cuts in by $1-\cos\frac\pi m$, which is about $\frac{\pi^2}{2m^2}$, since $1-\cos x$ is about $\frac12x^2$ for a small $x$.

Take $n=m^2$ first. Then the way in is $\frac{\pi^2}2\approx4.93$ times the height of a layer, however large $m$ is. So the height along the paper is always about $\sqrt{1+4.93^2}\approx5.04$ times the height of a layer, and the lantern goes to $5.04$ walls, about $31.6$. With fewer layers, $n=m$, the way in is only $\frac{4.93}m$ times the height of a layer. This goes to $0$, the triangles stand up, and the area goes to $6.28$. With $n=m^3$ it is $4.93\,m$ times as much, and the area grows beyond every number.

| $m$ | $n=m$ | $n=m^2$ | $n=m^3$ |
|---:|---:|---:|---:|
| $10$ | $6.88$ | $30.9$ | $302.6$ |
| $100$ | $6.29$ | $31.6$ | $3099.9$ |
| $1000$ | $6.28$ | $31.6$ | $31006.2$ |

So it does not help that the pieces touch the cloth. They must also lean as the cloth leans, which means that their poles must come closer and closer to the poles of the cloth. With Nell's boards this is so from the start, because each board is square to the pole at its own place. And with a path in Chapter 3 it came by itself: a short string between two points of a smooth path points almost in the direction of the path. A triangle can also tip over sideways.

## The road so far

![Figure 8. From the low bill to the reason why the lantern fails.](figs/08-en.svg)

The merchant wrote a new bill with $64.1$ square metres, and Nell paid it without a word of complaint. Oliver got his lantern back. He also got three hundred plates, to be washed on Saturday after the feast.

Wednesday ended in the kitchen. A kettle of soup stood under a small sail, and steam rose from it. In the evening the sail was damp at its lower edge and soaking wet at the top. The cloth could be counted now. But how does one count the water in it, when each place holds a different amount?

## The mathematical secret

> **Surface area.** Let $\mathbf r$ on $D$ be a surface that is regular inside the edge of $D$. Its area is
>
> $$A=\iint_D\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv,\qquad dS=\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv.$$
>
> **Graph** of $f$ over $D$: $\ A=\iint_D\sqrt{1+f_x^2+f_y^2}\,dx\,dy$, at least the area of $D$.
>
> **Turned line** with the distance $g(s)$ and the height $h(s)$, where $s$ runs from $s_0$ to $s_1$: $\ A=2\pi\int_{s_0}^{s_1} g\,\sqrt{(g')^2+(h')^2}\,ds$.
>
> **Sphere** of radius $a$: $\ A=4\pi a^2$. The part between two heights $H$ apart has the area $2\pi aH$.
>
> **The lantern.** With $m$ points on each ring and $n$ layers, $A(m,n)=2m\sin\frac\pi m\sqrt{1+n^2\bigl(1-\cos\frac\pi m\bigr)^2}$. Its corners lie on the wall, yet it need not approach $2\pi$.

Read $dS$ as "a small piece of cloth" and $du\,dv$ as "the small piece of flat ground to which it belongs". On the round tent $g=s$ and $h=4.5-\frac12s^2$, and the formula for the turned line is the integral with the rings. The formula with the poles is our definition of area. Two things we take on trust: the sums with the boards always settle down, because the length of the pole changes without a jump, and triangles on a smooth surface give the right area if their poles approach the poles of the surface.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Length of the pole | One board over one square of ground | Turn ground into cloth |
| Sum over the boards | 1.73, 2.05, 2.21, 2.30 | Define the area of a bent skin |
| Rings | Three rings on the tent | Add up what is round |
| Equal slices | The ball inside the wall | Remember $4\pi a^2$ |
| The lantern | A pile of collars | Never trust corners alone |

## Think about it

1. The pointed hat has the slope $1$ everywhere and stands on a disc of radius $2$. How much cloth does it need?
2. An orange is cut into slices of equal thickness. Which slice has the most peel?
3. Why can a lantern with one layer be too small, although the folded paper of sixteen layers is much too large?

::: {.answers}
**Answers.** 1. The length of the pole is $\sqrt{1+1}=\sqrt2$ everywhere, whatever the direction. So the cloth is $\sqrt2$ times the ground, $\sqrt2\cdot4\pi\approx17.8$ square metres. 2. None, if the orange is a true ball: each slice has $2\pi a$ times its thickness. The end slices only look poor because their cut is small. 3. Two things pull against each other. The base of each triangle is shorter than its piece of the ring, and that makes the lantern smaller. The leaning makes it larger. With one layer the triangles stand almost upright, so the first thing wins.
:::

## History notes

**The mistake in the good book.** Oliver's rule once stood in the standard textbook. The French mathematician Serret had defined the area of a bent surface in it by flat faces whose corners lie on the surface. In 1882 the young Giuseppe Peano was about to teach this page to his class in Turin when he noticed that it is wrong. He told old Professor Genocchi, whose lectures he was giving. Genocchi already knew. Hermann Schwarz had told him the year before, and Schwarz seems to have been the first to see it. The folded lantern still bears his name.

*Source: J. J. O'Connor and E. F. Robertson, "Giuseppe Peano", MacTutor History of Mathematics.*

**A grave under brambles.** Archimedes knew more than two thousand years ago that the skin of a ball is four times the disc through its middle. Put a ball into a drum that just holds it, and the ball has two thirds of the drum, in volume and also in skin, if one counts the lid and the bottom. He liked this so much that he wished for a ball and a drum on his tomb. In the year 75 before our era the Roman Cicero looked for the grave in Sicily. It was overgrown with brambles, and above them he found the ball and the drum.

*Source: J. J. O'Connor and E. F. Robertson, "Archimedes of Syracuse", MacTutor History of Mathematics.*
