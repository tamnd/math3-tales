---
title: The Knife Goes North
form: 2
quote: "Cut it any way you like, but cut it before lunch."
by: "A cook who was passing with an empty bowl"
---

It takes two people to cut with a knife that has a handle at both ends, and it takes one more thing, which Alice and Oliver did not have. They had to agree. Alice wished to cut the snow of the long room from the south wall to the north wall. Oliver wished to cut it from the west wall to the east wall, because then there would be fewer slices and each one would be longer. They pulled, and the knife stood in the snow like a fence.

The milkman watched them. For such a quarrel there was a theorem, he said, and it was made by an Italian with the name of Fubini, but he had forgotten which of the two it agreed with. Then Oliver had to scratch his nose and let go, and so Alice got the first turn.

The long room goes $2$ metres to the east and $1$ metre to the north. Each place $(x,\ y)$ has the snow height

$$f(x,y)=1.2+0.4x-0.6y^2$$

in metres. So the snow rises a little towards the east, and towards the north it bends down.

![Figure 1. The snow of the long room, and its map. The blue line is a cut of Alice, at x = 1. The orange line is a cut of Oliver, at y = 0.5.](figs/01-en.svg)

## A slice on paper

They cut at $x=1$, straight to the north, and took the snow in front of the cut away. Oliver held out a plate and asked for a thick slice. But Alice did not want a slice that one can carry. She pressed a large sheet of paper against the wall of snow and drew its outline. At the bottom it was $1$ metre long, and its upper edge was the curve $1.6-0.6y^2$.

The area below a curve is an ordinary integral, a sum of thin boards, as in the volume before this one. Here $y$ runs from $0$ to $1$, and $x$ stays where the knife is:

$$A(1)=\int_0^1(1.6-0.6y^2)\,dy=1.6-0.2=1.4$$

The paper shows $1.4$ square metres. At another place $x$ everything goes in the same way, only $1.6$ is now $1.2+0.4x$:

$$A(x)=\int_0^1(1.2+0.4x-0.6y^2)\,dy=1+0.4x$$

| Cut at $x$ | 0 | 0.5 | 1 | 1.5 | 2 |
|---|---:|---:|---:|---:|---:|
| Area $A(x)$ in square metres | 1 | 1.2 | 1.4 | 1.6 | 1.8 |

![Figure 2. Three cuts to the north, at x = 0, x = 1 and x = 2. On the right the same three outlines on paper, with their areas A(x).](figs/02-en.svg)

"Very pretty," said the milkman. "But a cut has no thickness, so it holds no snow. How many nothings do I have to add until I get a room?"

He was right that one cannot add the cuts. One needs two of them, with some snow in between. Between the cuts at $x=1$ and at $x=1.1$ stands a slab that is $0.1$ metres thick. Its area is $1.4$ on one side and $1.44$ on the other, so its volume lies between $0.1\cdot1.4$ and $0.1\cdot1.44$. Area times thickness, with an area that changes a little: this is again a thin board, one that is $A(x)$ high and $0.1$ wide. So the volume of the room should be the area under the line $A(x)$, from $x=0$ to $x=2$:

$$\int_0^2A(x)\,dx=\int_0^2(1+0.4x)\,dx=2+0.8=2.8$$

![Figure 3. Above each place x stands the area of the cut at this place. The orange board is the slab between x = 1 and x = 1.1. The area under the whole line is 2.8.](figs/03-en.svg)

An integral inside an integral is called an **iterated integral**, and one writes it without brackets:

$$\int_0^2\int_0^1f(x,y)\,dy\,dx$$

One reads it from the inside. The inner $dy$ belongs to the inner $\int_0^1$, and during this step $x$ is a fixed number, the place of the knife. Then $dx$ adds the slices. In two lines they had what fifty thousand boxes would only have come near to.

## Oliver's turn

Oliver's cuts are quite different. They are $2$ metres long and straight on top, and the ones in the south are larger than the ones in the north. Will he find the same number? You may guess before you read on.

At the place $y$ his cut has the upper edge $1.2+0.4x-0.6y^2$, where now $x$ runs and $y$ is fixed:

$$B(y)=\int_0^2(1.2+0.4x-0.6y^2)\,dx=3.2-1.2y^2$$

His areas are $3.2$ at the south wall, $2.9$ in the middle and $2$ at the north wall. He adds his slices from south to north:

$$\int_0^1(3.2-1.2y^2)\,dy=3.2-0.4=2.8$$

![Figure 4. Three cuts to the east, at y = 0, y = 0.5 and y = 1, and the curve of their areas. The area under this curve is 2.8 too.](figs/04-en.svg)

The milkman wrote down $2.8$ cubic metres, which makes $280$ glasses, and was glad that two people had told him the same thing. Alice was not content. That it had worked in one room could have been the kindness of this room. Why must it be so?

## The table knows

She went back to the boxes. Draw a small net with two strips to the east and two to the north, and put into each field the volume of the box below and of the box above.

| | $x$ from $0$ to $1$ | $x$ from $1$ to $2$ | Row together |
|---|---:|---:|---:|
| $y$ from $\frac12$ to $1$ | 0.300 and 0.725 | 0.500 and 0.925 | 0.800 and 1.650 |
| $y$ from $0$ to $\frac12$ | 0.525 and 0.800 | 0.725 and 1.000 | 1.250 and 1.800 |
| Column together | 0.825 and 1.525 | 1.225 and 1.925 | 2.050 and 3.450 |

Look at the first column. It is the slab from $x=0$ to $x=1$. Each of Alice's cuts in this slab goes through the two boxes below, and it lies inside the two boxes above. The slab is $1$ metre thick, so the boxes have the same number of cubic metres as a cut through them has square metres. Whatever $x$ she chooses there, the area $A(x)$ is at least $0.825$ and at most $1.525$. So the area under the line $A(x)$ above this strip, which is $1$ wide, also lies between $0.825$ and $1.525$. In the second column everything lies between $1.225$ and $1.925$. Now add the two columns:

$$1\cdot0.825+1\cdot1.225=2.05\ \le\ \int_0^2A(x)\,dx\ \le\ 1\cdot1.525+1\cdot1.925=3.45$$

These two numbers are the lower and the upper sum of the whole net.

![Figure 5. The areas A(x) between the two columns of boxes. In each strip the line stays above the lower step and below the upper step.](figs/05-en.svg)

Oliver's cuts run through the rows. His sum is caught between the sums of the rows, and these too make $2.05$ and $3.45$, because a table has the same total whether one adds it by rows or by columns.

Now take finer and finer nets. In each of them the volume, Alice's sum and Oliver's sum lie between the same two numbers. If $f$ is integrable, these numbers come as close together as one likes. There is no room for three different values, so all three are equal. This is **Fubini's theorem**. It asks for two things: that $f$ is integrable, and that each cut has an area. For a continuous height both are true.

The milkman had remembered it at last: it agrees with both.

::: {.verse}
**Two at One Knife**

| "We cut to the north!" "No, we cut to the east!"
|     They pulled, and the knife did not go.
| The cat had expected a slice for a feast,
|     And slept on the uncut snow.
|
| So first they went one way, and then they went back,
|     And each wrote a sum in the end.
| Two papers, one number, in white and in black,
|     And each of them still had a friend.
:::

Nothing in this thought needs a floor with only two directions. With three, one cuts a block into slabs, a slab into rods and a rod into small pieces, and has three integrals, one inside the other. They may be calculated in any order.

## An old debt

Behind the blue door the snow was $e^{x+y}$ decimetres high, and we had to believe that the volume is $(e-1)^2$. Now we can cut. Since $e^{x+y}=e^x\cdot e^y$, the cut at the place $x$ shows the curve $e^y$, only $e^x$ times as high. All cuts have the same shape, and the same area up to this factor:

$$\int_0^1e^xe^y\,dy=e^x\int_0^1e^y\,dy=e^x(e-1)$$

Adding the cuts gives $(e-1)\cdot(e-1)\approx1.718^2\approx2.952$, as promised.

![Figure 6. Three cuts through the blue room. Each curve is the lowest one, stretched in height by the factor e to the power x.](figs/06-en.svg)

It always goes like this when the height is a function of $x$ alone times a function of $y$ alone, on a floor with four corners: the volume is the product of two ordinary integrals. For a height like $1+xy$ it does not work, because its cuts do not all have the same shape.

## The corner where the order matters

"Then it never matters which way one cuts," said Oliver, and hung the knife on its nail. Not so fast. Here is a heap with a pit beside it, on a floor of $1$ by $1$:

$$f(x,y)=\frac{x^2-y^2}{(x^2+y^2)^2}$$

On the side of the diagonal where $x$ is larger there is snow, and on the other side there is a pit, which counts as minus. Each place of the heap has a mirror place in the pit:

| Place | Height | Mirror place | Height |
|---|---:|---|---:|
| $(0.5,\ 0)$ | 4 | $(0,\ 0.5)$ | $-4$ |
| $(0.2,\ 0.1)$ | 12 | $(0.1,\ 0.2)$ | $-12$ |
| $(0.1,\ 0)$ | 100 | $(0,\ 0.1)$ | $-100$ |

Alice cuts to the north. At a place $x>0$ the area of her cut is $\frac1{1+x^2}$. You can check this: the function $\frac y{x^2+y^2}$ has the derivative $f(x,y)$ with respect to $y$. It is $0$ at $y=0$ and $\frac1{x^2+1}$ at $y=1$, and the area is the difference of these two values. All her cuts are positive, and together they give $\int_0^1\frac{dx}{1+x^2}=\frac\pi4\approx0.785$. Oliver cuts to the east. He sees the mirror image, so all his cuts are negative, and together they give $-\frac\pi4$. Each of them has calculated correctly.

![Figure 7. Left: snow (blue) below the diagonal, the pit (orange) above it. Each ring between two dashed arcs holds 0.35 of snow and 0.35 of pit. Right: the areas of Alice's cuts, above the place x, and of Oliver's, below the place y.](figs/07-en.svg)

What went wrong is hidden in the corner. Take the ring of places whose distance from the corner is between $\frac12$ and $1$. It holds about $0.35$ cubic metres of snow, as a machine found with small boxes, and a pit of the same size. Now go halfway from each place to the corner, and you are in the next ring, from $\frac14$ to $\frac12$. There $x^2-y^2$ is a quarter of what it was and $(x^2+y^2)^2$ is a sixteenth, so the snow is four times as high. For example, from $(0.2,\ 0)$ to $(0.1,\ 0)$ the height goes from $25$ to $100$. But all lengths on the floor are halved, so the ring has a quarter of the area. Four times as high on a quarter of the floor is the same volume. So each ring holds as much as the one before.

There are rings without end, so there is endless snow and an endless pit, and "endless minus endless" can be anything. It depends on the order in which one meets the pieces. The height has no bound near the corner, so $f$ is not integrable, and Fubini's theorem has promised nothing.

## The road so far

![Figure 8. The road from one cut to the rule for both directions.](figs/08-en.svg)

The milkman liked the knife. He went along the corridor with it to the next door, a low one below the stairs, and there he stopped. This room has only three corners. The first cut to the north would be a whole metre long, and the last one would have no length at all. What does one write at the inner integral when each cut ends somewhere else?

## The mathematical secret

> **Fubini's theorem:** let $f$ be integrable on $Q=[a,b]\times[c,d]$, and let each cut $y\mapsto f(x,y)$ be integrable on $[c,d]$. Then
>
> $$\iint_Qf\,dA=\int_a^b\int_c^df(x,y)\,dy\,dx$$
>
> If $f$ is **continuous**, one may also exchange the order:
>
> $$\int_a^b\int_c^df(x,y)\,dy\,dx=\int_c^d\int_a^bf(x,y)\,dx\,dy$$
>
> **Products:** if $g$ and $h$ are continuous, then
>
> $$\iint_Qg(x)\,h(y)\,dA=\int_a^bg(x)\,dx\cdot\int_c^dh(y)\,dy$$
>
> The same holds for boxes with $n$ directions, with $n$ integrals in any order.

How to read the signs: $[a,b]\times[c,d]$ is the floor with $x$ from $a$ to $b$ and $y$ from $c$ to $d$. The arrow in $y\mapsto f(x,y)$ says that $y$ runs while $x$ is held fixed. In an iterated integral the inner $d$ belongs to the inner integral sign, like brackets that one has left out. The number $A(x)$ of the story is the inner integral.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The area of a cut | An outline on paper | Hold $x$ fixed and integrate over $y$ |
| Iterated integral | The cuts, side by side above the $x$ axis | Calculate a volume with two ordinary integrals |
| Fubini's theorem | A table added by rows and by columns | Choose the direction freely |
| Product | All cuts have the same shape | Take a double integral apart |
| Trouble at a corner | Endless snow beside an endless pit | Look for a bound before one exchanges the order |

## Think about it

1. Why is the volume of a slab between the cuts at $x$ and $x+h$ almost $h\cdot A(x)$, and why is that not enough to say that it is exactly this?
2. Calculate $\iint(x^2+y)\,dA$ for $x$ from $0$ to $1$ and $y$ from $1$ to $2$, once in each order.
3. What if the height is $0$ everywhere, except on the line $x=1$ in the long room, where it is $5$? What does Alice find, and what does Oliver find?

::: {.answers}
**Answers.** 1. Inside the slab the area changes a little from cut to cut, so the volume lies between $h$ times the smallest and $h$ times the largest area. Only when $h$ shrinks does the difference no longer count. 2. First $y$: $\int_1^2(x^2+y)\,dy=x^2+\frac32$, and then $\frac13+\frac32=\frac{11}6$. First $x$: $\int_0^1(x^2+y)\,dx=\frac13+y$, and then $\frac13+\frac32=\frac{11}6$. 3. Both find $0$. Alice has one single cut of the area $5$, and all others have the area $0$, so the area under her line is $0$. Each cut of Oliver shows one needle, which has no width and no area. A line has content zero, so the volume is $0$ as well.
:::

## History notes

**A rule with an exception.** For a long time mathematicians exchanged the order of two integrals without a second thought. A review of a biography of Augustin Louis Cauchy, printed in Paris in 1870, tells how this changed. Gauss had remarked that the two results can differ only if the function becomes infinite somewhere. The young Cauchy studied these cases and calculated the difference between the two results. Legendre had to report on his work, and the report was strict and dry. The heap with the pit is a case of this kind: all the trouble sits in one corner, where the height has no bound.

*Source: Bulletin des sciences mathématiques et astronomiques, volume 1, 1870, page 105, Numdam.*

**The man of the theorem.** Guido Fubini was born in Venice in 1879, the son of a teacher of mathematics. He was a small man with a vigorous voice, and people liked his jokes. From 1908 he taught in Turin. During the First World War he worked on the accuracy of guns, and later he helped his two sons, who were engineers, with their problems. In 1938 the racial laws of Italy forced him out of his chair, and in 1939 he emigrated to America with his family. The paper with his theorem has the plain title "On multiple integrals". His name is said today whenever somebody cuts a double integral into slices.

*Source: MacTutor History of Mathematics, "Guido Fubini"; Encyclopedia of Mathematics, "Fubini theorem".*
