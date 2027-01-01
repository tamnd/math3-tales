---
title: The Frozen Pond
form: 2
quote: "I was asked for my own opinion and gave the average of the neighbours. They were delighted."
by: "A house in the middle of the village"
---

A drop of pea soup has a whole notebook to fall on, and it falls on the one number that nobody has copied. This time it was the notebook of the pond. In the ice above the hut stand 25 poles in five columns and five rows, and at each pole the snow warden had read her thermometer. She writes down how many tenths of a degree the ice is warmer than minus three. A number below 0 means colder than that.

The drop sat in the middle, on column 3 and row 2. Oliver, who had held the spoon, was already looking for his boots, for the way to the pond and back takes an hour.

"Who are the neighbours of the drop?" asked Professor Abel.

Alice read them out: 12 to the east, 0 to the west, 0 to the north and 8 to the south. "Then it was a 5," she said. Oliver went all the same. An hour later he came back with a red nose and the number 5.

![Figure 1. The notebook of the pond, with the drop on column 3 and row 2. The coloured numbers are its four neighbours.](figs/01-en.svg)

## What comes in must go out

Alice had asked herself what the heat does. The pond is frozen down to the ground and lies under a thick blanket of snow. We take it that no heat goes up or down, and that it flows along the ice only, between poles that are neighbours. It flows from the warmer to the colder one, and twice the difference makes twice the flow. On the banks some places are always warm, for a spring runs there, and others are always cold. But for weeks nothing has changed, and the numbers stay as they are.

Then just as much heat must come to each inner pole as goes away from it. Otherwise the pole would become warmer or colder.

| Neighbour of the 5 | Its number | Difference | The heat |
|---|---:|---:|---|
| east | 12 | 7 | comes in |
| south | 8 | 3 | comes in |
| west | 0 | −5 | goes out |
| north | 0 | −5 | goes out |
| together | 20 | 0 | nothing remains |

If $m$ is the number in the middle, the four differences together are $12+8+0+0-4m$, and this must be 0. So $m$ is a quarter of the sum. On ice at rest each inner pole has the mean of its four neighbours, whatever the numbers are. For a drop on another inner pole Alice would have calculated in the same way.

![Figure 2. The pole with the 5. In comes 7 and 3, out goes 5 and 5.](figs/02-en.svg)

## Numbers that cannot rest

Oliver tried it at all nine inner poles, and it was right each time. Then he found the rule of the notebook: in column $x$ and row $y$ stands $x^2-y^2$. So he wrote a notebook of his own, with a plus. In $x^2+y^2$ column 3 and row 2 has the number 13. The neighbours are 20, 8, 18 and 10, and their mean is 14.

"I have made a mistake in adding up," said Oliver. He had not. He had invented ice that cannot stay as it is. More heat comes to this pole than goes away from it, and so the 13 would begin to rise.

Perhaps the poles only stand too far apart? Let us put the neighbours at the distance $s$, where $s=1$ is the way from pole to pole. Then to the east and west stand $(x+s)^2$ and $(x-s)^2$, which together are $2x^2+2s^2$. To the north and south it is $2y^2+2s^2$. With the minus sign of $x^2-y^2$ the two $2s^2$ cancel, and the mean is exactly $x^2-y^2$. With the plus sign they add up, and the mean is too large by $s^2$.

| Distance of the neighbours | Mean for the 5 of $x^2-y^2$ | Mean for the 13 of $x^2+y^2$ |
|---:|---:|---:|
| 1 | 5 | 14 |
| 1/2 | 5 | 13.25 |
| 1/10 | 5 | 13.01 |

In the last column the mean is too large by 1, by 0.25 and by 0.01. This mistake becomes small, but so does the distance. Divide the mistake by $s^2$, which is 1, 0.25 and 0.01, and the result is 1 each time. So each place of this ground has a number of its own, whatever the distance is.

## Two bends

If one draws the numbers as heights, one can see where it comes from. On the line from west to east stand 0, 5 and 12. Halfway between 0 and 12 is 6, so the middle hangs 1 below the straight string between its neighbours: here the ground bends upwards like a bowl. On the line from south to north stand 8, 5 and 0. Halfway is 4, and the middle rises 1 above the string. Here it bends downwards like a hat. The mean of 6 and 4 is 5 again.

![Figure 3. Two sections through the place with the 5. The string between the neighbours lies 1 above it on the left and 1 below it on the right.](figs/03-en.svg)

Oliver's 13 lies 1 below the string in both directions, so nothing cancels.

![Figure 4. The same two sections through Oliver's 13. Both times the string lies 1 above it.](figs/04-en.svg)

In 6.1 three heights in a row gave the bend, by the second climb less the first. That is the two outer heights added, twice the middle one taken away, divided by $s^2$. For smaller and smaller $s$ this became the second derivative. Do it once for east and west and once for north and south, and add the two:

$$\frac{\text{sum of the four}-4\cdot\text{middle}}{s^2}\ \longrightarrow\ f_{xx}+f_{yy}.$$

The sum of the two bends is called the **Laplacian** of $f$ and is written $\Delta f$. The sign is the Greek letter delta. Here it does not mean a difference, as it does in other places. For small $s$ the mean of the four is larger than the middle by about $\frac{s^2}4\,\Delta f$. Oliver's bowl has $\Delta f=2+2=4$, which makes $s^2$, just as we found. For the numbers of the pond we get $2-2=0$.

A function of the class $C^2$ whose Laplacian is 0 everywhere on a region is called **harmonic** there. The temperature in ice at rest is such a function.

## Cancelling is not being flat

One could think that a ground without bend must be a flat board. But only the sum of the bends is 0. The ground $x^2-y^2$ bends upwards to the east and west, downwards to the north and south, and equally strongly at each place. It looks like a saddle that goes on without end.

![Figure 5. The ground with the heights x² − y². It rises to both sides along the blue line and falls to both sides along the orange one.](figs/05-en.svg)

| Function | Bend to the east | Bend to the north | Sum |
|---|---:|---:|---:|
| $3x+5y$ | 0 | 0 | 0 |
| $xy$ | 0 | 0 | 0 |
| $x^3-3xy^2$ | $6x$ | $-6x$ | 0 |
| $e^x\cos y$ | $e^x\cos y$ | $-e^x\cos y$ | 0 |
| $x^3+y^3$ | $6x$ | $6y$ | $6x+6y$ |

The fourth one is what Alice had in the drawers of 6.5. At $(0,0)$ it has the value 1. But its four neighbours at the distance 1 have the mean 1.0417. Does the ice rule fail here? The Laplacian speaks of smaller and smaller steps, and with a step of finite length the bends may change on the way. At the distance 0.1 the mean is 1.0000042. By the Taylor polynomial of 6.5 the terms of order one and three cancel, because one neighbour is on each side. The mixed terms are 0, because each neighbour differs from the place in one direction only. If $\Delta f=0$, the first ones that can remain have order four, and so the mistake shrinks like $s^4$. For $x^2-y^2$ there are no terms of order four, and the mean is exact at each distance.

In space there are three bends and six neighbours. The best known example is $\frac1r$, where $r$ is the distance from a point. At $(1,0,0)$ its bends are 2, $-1$ and $-1$. Outside a heavy ball the potential of gravity is a fixed number times $\frac1r$, and so is the electric potential round a small charge. The force itself is the slope of the potential and goes like $\frac1{r^2}$.

## The best place for a bowl of soup

Oliver wanted to eat his next soup at the warmest place of the pond, and far from all notebooks. In the middle, he thought, for there one is farthest from the cold bank.

Suppose that an inner pole had the largest number of all. None of its neighbours is larger, but their mean is just as large. So all four must have the same number. Then the same holds for their neighbours, and so on, until one comes to the edge. The largest number therefore always stands on the edge too. With the smallest it is the same.

![Figure 6. The warmer, the more orange. The largest number 25 and the smallest number −15 both stand on the edge.](figs/06-en.svg)

Between the poles this needs one thought more. At the highest place of a ground no bend can be upwards, so the sum of the bends is not above 0. Now add a very shallow bowl to the harmonic ground, for example $0.001\,(x^2+y^2)$. Its bends are 0.002 each, so the sum is now 0.004 everywhere. This is above 0, and so the highest place of the new ground is on the edge. The same holds with 0.0001 or a still smaller number, and then the new ground hardly differs from the old one. Hence inside no number of the harmonic ground is above the largest one on the edge. This is called the **maximum principle**.

It has a useful consequence. Suppose two ponds have the same numbers on the edge, and both are at rest. Take the difference at each pole. It is also a mean of its neighbours, and on the edge it is 0. So its largest and its smallest number are 0, and the ponds are the same inside. So the edge fixes the nine inner numbers. The four corner poles are not even needed, for no inner pole has one of them as a neighbour.

But how does one find nine numbers, if each of them asks for its neighbours? One writes any numbers inside and replaces each by the mean of its four neighbours, again and again. The numbers come closer and closer to the right ones. In the workshop of this chapter you can try it. In the same way one calculates the heat in a wall or the electric potential between two wires.

The warmest pole is in the south-east corner, by the spring. When Oliver arrived with his bowl, Euclid had been lying there for some time and was looking at the soup.

## The road so far

![Figure 7. From a drop on a notebook to an edge that knows the inside.](figs/07-en.svg)

On the page with the drop there is now a 5 in Alice's handwriting, and under it she wrote:

::: {.verse}
**The Place in the Middle**

| A neighbour warm, a neighbour cold,
| And two that lie between:
| The pole takes all that it is told
| And settles on the mean.
|
| The ground goes up to east and west,
| To north and south goes down.
| So once the ice has come to rest
| The inside has no crown.
|
| The warmest and the coldest pole
| Stand on the edge, not in.
| And there, beside an empty bowl,
| The cat sleeps, paws to chin.
:::

The warden took the notebook back and turned to another page, the big map of the hut. On that mountain the bends need not cancel, and there are tops and hollows and passes. "Suppose you stand in the fog," she said, "and your signpost says 0 to the east and 0 to the north. How do you find out from the other four numbers on which of the three you stand?"

## The mathematical secret

> Let $f$ be a function of the class $C^2$ on an open region of $\mathbb R^n$. The **Laplacian** of $f$ is
>
> $$\Delta f=\frac{\partial^2f}{\partial x_1^2}+\cdots+\frac{\partial^2f}{\partial x_n^2}.$$
>
> It is the sum of the main diagonal of the Hessian matrix, which is called the trace. If $\Delta f=0$ on the whole region, $f$ is **harmonic** there. The equation $\Delta f=0$ is called Laplace's equation.
>
> **Four neighbours.** In the plane let $S$ be the sum of the values at $(a\pm s,b)$ and $(a,b\pm s)$. Then
>
> $$\frac{S-4f(a,b)}{s^2}\to\Delta f(a,b)\quad\text{for }s\to0.$$
>
> If $f$ is of the class $C^4$, the mistake is at most $\frac{Ms^2}6$. Here $M$ is a number that $|f_{xxxx}|$ and $|f_{yyyy}|$ do not exceed on the way to the neighbours.
>
> **Maximum principle.** Let $f$ be continuous on a closed and bounded region and harmonic inside. Then $f$ takes its largest and its smallest value on the edge.

How to read the signs: $\Delta$ is the sum of the bends in the directions of all axes. $\mathbb R^n$ is the space of all lists of $n$ numbers. $a\pm s$ means the two numbers $a+s$ and $a-s$. The arrow $\to$ means "goes to".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ice at rest | 5 between 12, 0, 0 and 8 | Find a lost number from its neighbours |
| Laplacian | How far the string lies above the place, east and north together | See whether heat comes or goes |
| Harmonic | One bend up, one down | Describe heat at rest, or the potential round a charge |
| Shorter steps | 1.0417, then 1.0000042 | Calculate on a net of poles |
| Maximum principle | The cat at the spring | Look for the warmest place on the edge only |
| The edge decides | 12 poles on the edge fix the nine inside | Know the inside without going there |

## Think about it

1. On ice at rest three neighbours of a pole have the numbers 7, 3 and 2. The pole itself has 4. What is the number of the fourth neighbour?
2. Is $x^4-y^4$ harmonic? Look at the places $(1,1)$ and $(2,1)$.
3. Somewhere inside the pond a lamp is buried in the ice. It burns on and on, and after some time nothing changes any more. Is the Laplacian of the temperature above or below 0 there?

::: {.answers}
**Answers.** 1. Four times 4 is 16, and $16-7-3-2=4$. The fourth neighbour also has 4. 2. No. The bends are $12x^2$ and $-12y^2$. At $(1,1)$ they cancel, but at $(2,1)$ the sum is $48-12=36$. For a harmonic function the sum must be 0 on the whole region. 3. Below 0. The lamp brings heat, so more heat must flow away along the ice than comes along it. The place is warmer than the mean of its neighbours, and the ground of the numbers bends downwards there on the whole, like a hat.
:::

## History notes

**An old almanac.** The sign $\Delta$ for the sum of the bends was brought in by Robert Murphy in 1833, in a book on electricity. He was the son of a shoemaker in Mallow in Ireland. At eleven he was run over by a cart and spent a year in bed, and there he learnt mathematics from an old almanac. Then he solved the problems in a newspaper and signed his answers "Mallow" only. The teacher who set the problems travelled there to find the unknown genius and found a boy on crutches. The equation $\Delta f=0$ is named after Laplace, although it was known before his time.

*Source: J. J. O'Connor and E. F. Robertson, "Robert Murphy" and "Pierre-Simon Laplace", MacTutor; J. Miller, "Earliest Uses of Symbols of Calculus".*
