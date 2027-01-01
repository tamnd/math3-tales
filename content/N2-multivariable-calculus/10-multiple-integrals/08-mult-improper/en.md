---
title: A Store without an End
form: 2
quote: "Nobody has ever complained about the back wall."
by: "The mountain, when it was asked about the last room"
---

Oliver called "Hello!" through the last door of the snow store, and then all three waited for the echo until the milk got warm. No echo came. An echo needs a wall, and this room had none. Its floor ran on into the mountain on every side. A little behind the door lay the middle of a heap of snow, $1$ metre high, and from there the heap went down in all directions alike. We call the middle $(0,\ 0)$ and measure $x$ to the east and $y$ to the north, in metres. Then the snow at the place $(x,\ y)$ is $e^{-x^2-y^2}$ metres high.

::: {.verse}
**A Call into the Last Room**

| I called out to the farthest wall.
|     It did not call me back.
| Perhaps there is no wall at all,
|     Just floor and snow and black.
|
| I called again, a little low,
|     For I had grown so small.
| My voice is still out there, I know,
|     And looking for the wall.
:::

| Distance from the middle | 0 m | 1 m | 2 m | 3 m |
|---|---:|---:|---:|---:|
| Height of the snow | 1 m | 37 cm | 1.8 cm | 0.12 mm |

The snow gets low quickly, but it never stops. However far one walks, $e^{-x^2-y^2}$ is never $0$.

![Figure 1. The heap in the last room, with its heights drawn larger than its widths, and the floor from above. On each ring the snow is equally high.](figs/01-en.svg)

Oliver had already written the bill. An endless floor has endless snow, so the milkman owed endlessly many glasses, and on the slate stood an $8$ that had lain down. The milkman had turned pale and was holding on to his can. How many glasses would you ask for? The price is one glass for ten litres.

## A fence that grows

All the sums of this chapter need a floor of finite size. So Alice put up a fence: a square from $-a$ to $a$ in both directions. Inside it there is an ordinary integral. Then the fence moves outwards, and one looks at what the integral does.

| Fence | $a=1$ | $a=2$ | $a=3$ | $a=4$ |
|---|---:|---:|---:|---:|
| Square, side $2a$ | 2.231 | 3.112 | 3.141 | 3.142 |
| Round, radius $a$ | 1.986 | 3.084 | 3.141 | 3.142 |

(The table gives cubic metres, and a computer has added the many fields. For the round fences the first question at the end finds a formula.) No height is below $0$. So a larger fence can only add snow, and the numbers rise. Numbers that only rise can do just two things: they pass every bound, or they come as near as one wants to one certain number. Here they settle down. This certain number is called the **improper integral** over the whole plane:

$$\iint_{\mathbb R^2}f\,dA=\lim_{a\to\infty}\iint_{[-a,a]^2}f\,dA$$

The sign $\mathbb R^2$ means the whole endless floor. When the numbers settle down, one says that the integral **converges**. If they pass every bound, the integral is infinite, and one says that it **diverges**.

"And if I prefer a round fence?" asked Oliver, who had only a rope with him.

Then he gets the same. A round fence with the radius $a$ fits into the square fence, and the square fits into a round one with the radius $a\sqrt2$. Since no height is below $0$, the snow in the square lies between the snow in the two round fences. When both of these go to the same number, the square has no other choice. The same reason holds for other fences, for example for rectangles that are twice as long as wide. Each of them must fit into a large square, and each square must fit into one of them as soon as they are large enough.

![Figure 2. The square fence lies between two round fences. So does its snow.](figs/02-en.svg)

## The heap in level slices

The table looks like a number that one knows. To be sure, they took the knife, this time held level. At the height $z$ the cut goes through the heap where the snow is exactly $z$ high:

$$e^{-r^2}=z\qquad\text{so}\qquad r^2=-\ln z$$

Here $r$ is the distance from the middle. For $z$ between $0$ and $1$ the logarithm is negative, so $-\ln z$ is positive. The slice is a disc with the area $\pi r^2=-\pi\ln z$.

![Figure 3. Three level slices at the heights 0.8, 0.5 and 0.1, from the side and from above. The heights are drawn larger than the widths.](figs/03-en.svg)

As in Tale 10.5, the volume is the integral of the areas of the slices. An antiderivative of $-\ln z$ is $z-z\ln z$. It is $1$ at $z=1$. But what does it do near $z=0$, where the logarithm falls without a bound? Look at $z\ln z$ for $z=0.1$, $0.01$ and $0.001$: it is about $-0.23$, $-0.046$ and $-0.0069$. With each step $z$ becomes ten times smaller, while the logarithm only falls by $2.3$ more. So the factor $z$ wins, and $z\ln z$ goes to $0$. Therefore

$$\iint_{\mathbb R^2}e^{-x^2-y^2}\,dA=\int_0^1-\pi\ln z\,dz=\pi$$

The endless floor carries $\pi$ cubic metres of snow, about $3142$ litres. That makes $314$ glasses and a small sip, and the cat got the sip. The milkman let go of his can. (The lowest slices are as wide as one likes. Whoever does not trust them finds the same calculation with a fence in the first question at the end.)

## The side of the square

Now look at the square fence once more. The height is a product, $e^{-x^2}\cdot e^{-y^2}$. In Tale 10.4 such a product over a box became a product of two integrals, and here both are equal. So the snow in the square fence is $\left(\int_{-a}^ae^{-x^2}\,dx\right)^2$. When $a$ grows, this square goes to $\pi$. Hence

$$\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi\approx1.7725$$

The curve $e^{-x^2}$ has the form of a bell, and the area under it has resisted for a long time: no antiderivative of $e^{-x^2}$ can be written with the usual functions (that we take on trust). In one direction one gets stuck. With a second direction there are discs, and the discs bring the $\pi$.

![Figure 4. The bell never touches the axis, and yet the area under it is as large as that of the dashed rectangle.](figs/04-en.svg)

One needs the number for chance. The results of many throws like those in Tale 10.7 pile up along such a bell, and all chances together must make $1$. So one divides the bell by $\sqrt\pi$.

## A heap without a top

It also happens the other way round: the floor has an end, and the height has none. In Tale 10.1 no lid fitted on such a heap. Oliver drew two of them on the slate, both on a round floor with the radius $1$ metre. At the distance $r$ from the middle one is $\frac1r$ metres high, the other $\frac1{r^2}$ metres. Both rise over the middle without a bound. Which one can the milkman pay for?

Again the knife is held level. Above the height $1$ a slice of the first heap has the radius $\frac1z$ and the area $\frac\pi{z^2}$. A slice of the second has the radius $\frac1{\sqrt z}$ and the area $\frac\pi z$. Below the height $1$ both are full discs.

![Figure 5. The two heaps from the side, with their slices at the heights 1, 2 and 4. Both go on upwards. The slices of the right heap shrink too slowly.](figs/05-en.svg)

| Cut off at the height | 10 m | 100 m | 1000 m |
|---|---:|---:|---:|
| Snow with the height $\frac1r$ | 5.97 | 6.25 | 6.28 |
| Snow with the height $\frac1{r^2}$ | 10.38 | 17.61 | 24.84 |

The first row goes to $\pi+\pi=2\pi$ cubic metres. In the second row each new zero adds the same $\pi\ln10\approx7.23$ cubic metres, and this never ends. No milk is enough for that heap.

What decides is how fast the slices shrink. For the height $\frac1{r^p}$ the slice at the height $z$ has the radius $z^{-1/p}$ and the area $\pi z^{-2/p}$. For $p=1$ this is $\frac\pi{z^2}$, for $p=2$ it is $\frac\pi z$. From N1, the volume on functions of one variable, we know that $\int_1^\infty\frac{dz}{z^q}$ is finite exactly when $q>1$. Here $q=\frac2p$. So the heap has a finite volume exactly when $p<2$, and $\frac1{r^2}$ is the first one that nobody can pay for.

## Heaps and pits

"Then an endless floor is easy," said Oliver. "One puts up a fence and waits."

But we have used all the time that no height is below $0$. Take an endless floor of square fields of $1$ square metre, starting at a corner and running on to the east and to the north. In each row to the east there is one heap of $1$ cubic metre, and directly east of it a pit from which $1$ cubic metre is missing. In each new row both lie one field farther east.

![Figure 6. Each row has a heap (+1) and a pit (−1). The thick fence holds four heaps and three pits. The thin one, a field wider, also holds the fourth pit.](figs/06-en.svg)

Count by rows: each row makes $0$, so everything makes $0$. Count by columns: the first column has only a heap, and each other column has a pit and a heap. So everything makes $1$. Square fences always give $1$, and fences that are one field wider always give $0$. So the snow on this floor has no definite amount.

One avoids this with a question that one asks first: how much would it be if every pit were a heap as well? Here that is endlessly much. But if $|f|$ has a finite integral, the heaps alone and the pits alone have finite integrals too. In each of the two there is no minus any more, so each has one value for all fences. Then their difference has one value too.

## The road so far

![Figure 7. The road from a room without an echo to heaps and pits.](figs/07-en.svg)

The milkman paid, closed the last door and hung the knife back on its nail. Something kept him busy. The heap was round, its slices were round, and Oliver's rope had been round. But all the nets of the winter had square fields, and at each round edge they stuck out. Must a net have square fields, or may one also measure in rings?

## The mathematical secret

> **Improper integral:** let $f\ge0$ be continuous on $\mathbb R^2$. Then the integrals over the squares $[-a,a]^2$ grow with $a$, and
>
> $$\iint_{\mathbb R^2}f\,dA=\lim_{a\to\infty}\iint_{[-a,a]^2}f\,dA$$
>
> is a number or infinite. Discs with a growing radius give the same.
>
> **The round heap and the bell:**
>
> $$\iint_{\mathbb R^2}e^{-x^2-y^2}\,dA=\pi,\qquad\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi$$
>
> **A heap without a top:** the integral of $\frac1{r^p}$ over the disc of radius $1$ is finite exactly when $p<2$, and then it is $\frac{2\pi}{2-p}$.
>
> **Plus and minus:** let $f$ be continuous on $\mathbb R^2$. If $\iint_{\mathbb R^2}|f|\,dA$ is finite, then $\iint_{\mathbb R^2}f\,dA$ does not depend on the fences either.

How to read the signs: $\lim_{a\to\infty}$ is the number to which the integrals come as near as one wants when $a$ gets large. The distance is $r=\sqrt{x^2+y^2}$. For the heap without a top one first leaves out a small disc around the middle and then lets it shrink. And $|f|$ is the height in which every pit has become a heap.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Improper integral | A fence that moves outwards | Measure on a floor without an end |
| Round or square fence | A square between two circles | Choose the easiest fence |
| $\iint e^{-x^2-y^2}\,dA=\pi$ | 314 glasses and a sip | The area $\sqrt\pi$ under the bell |
| Heights without a bound, $p<2$ | Two heaps without a top | See whether the slices shrink fast enough |
| First $\lvert f\rvert$ | A heap and a pit in each row | Know whether plus and minus are safe |

## Think about it

1. Why can one trust the lowest slices? Put a round fence with the radius $a$ around the heap. At its edge the snow is $h=e^{-a^2}$ high. How large is the volume inside the fence?
2. What if the heap were narrower to the north, with the height $e^{-x^2-4y^2}$? How much snow would that be?
3. On the floor of all points with $x\ge1$ and $y\ge1$ the snow is $\frac1{x^2y^2}$ high. Is the volume finite?

::: {.answers}
**Answers.** 1. Below the height $h$ each slice is the full disc with the area $\pi a^2$. Above it the area is $-\pi\ln z$. Together this is $\pi a^2h+\pi(1-h+h\ln h)$, and because of $\ln h=-a^2$ it is $\pi(1-h)=\pi(1-e^{-a^2})$. This goes to $\pi$ when $a$ grows. 2. At the height $z$ the slice has the edge $x^2+(2y)^2=-\ln z$. It is the old disc, pressed to half its width to the north, so each slice has half the area. The volume is $\frac\pi2$. 3. Yes. With a fence up to $a$ the volume is $\left(\int_1^a\frac{dx}{x^2}\right)^2=(1-\frac1a)^2$, and this goes to $1$.
:::

## History notes

**As plain as twice two.** William Thomson, later Lord Kelvin, taught in Glasgow. In the middle of a lecture he once stopped at the word "mathematician" and asked his students whether they knew what that is. He went to the blackboard and wrote down the integral of the bell with its value $\sqrt\pi$. A mathematician, he said, is somebody to whom this is as plain as twice two is four to you. Then he added: "Liouville was a mathematician", and went on with the lecture. Joseph Liouville was a French mathematician whom he had met in Paris. In this tale the $\pi$ came from the discs in a heap of snow.

*Source: S. P. Thompson, The Life of William Thomson, Baron Kelvin of Largs, volume 2, 1910; MacTutor History of Mathematics, "William Thomson (Lord Kelvin)".*

**Sorting the coins.** Henri Lebesgue explained his new integral of 1902 with a debt. One can pay by taking coins and notes out of the pocket in the order in which they come. That is Riemann's integral, which goes over the floor field by field. But one can also first put equal coins together and then count each kind. "This is my integral", he said. He asks for each height how large the part of the floor is that lies so high, a little like the level slices in this tale. His integral can even measure the dust of fractions from Tale 10.3, and it gives $0$. For beginners, by the way, he recommended starting with Riemann's.

*Source: MacTutor History of Mathematics, "Henri Lebesgue: the Scientist, the Professor, the Man".*
