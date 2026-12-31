---
title: The Thin Tower of Clay
form: 2
quote: "Whoever says that I have lost a kilogram should look under the table first."
by: "Oliver, beside the scales"
---

The postman's last parcel stood on the scales. It was a lump of clay, grey and cool, and a note lay beside it: *Weigh me every day, and then weigh the plan.* The scales said 1 kilogram.

Vessolm the model maker had a board of one metre, and on it she built walls that were 5 centimetres thick. Of such a wall she knew by heart: 100 square centimetres, seen from the side, weigh one kilogram. So the weight can be read off from the outline. It is the area under the curve, and areas under curves are integrals (Chapter 10). If the place $x$ is in metres and the height in centimetres, then the integral of the height from 0 to 1 is the weight in kilograms.

On day 1 the lump became a flat tent, 100 centimetres wide and 2 centimetres high in the middle. Every evening Oliver pushed the clay together and built a new tent from it. On day $n$ its foot goes from the left end to the place $\frac1n$ metre, and it is $2n$ centimetres high. No crumb was added, and none fell off.

| Day | Width (cm) | Height (cm) | Weight (kg) | Height at the place 0.3 (cm) |
|---:|---:|---:|---:|---:|
| 1 | 100 | 2 | 1 | 1.2 |
| 2 | 50 | 4 | 1 | 3.2 |
| 3 | 33.3 | 6 | 1 | 1.2 |
| 4 | 25 | 8 | 1 | 0 |
| 10 | 10 | 20 | 1 | 0 |
| 50 | 2 | 100 | 1 | 0 |

![Figure 1. The same kilogram of clay on days 1, 2, 5 and 10. The tent gets narrower and higher.](figs/01-en.svg)

## The plan on the scales

"One kilogram, one kilogram, one kilogram," Alice read from her list. "The limit of this is one kilogram. So the plan of the finished tower weighs one kilogram."

To check it they need the plan. It is made place by place: for each place one looks at which height it settles. At the place 0.3 the clay comes, gets higher, and is gone from day 4 on. Each other place $x>0$ has such a day too, because at some time $\frac1n$ is smaller than $x$. And at the left end, at $x=0$, the tent has height 0 every day. So the plan has height 0 at *all* places. It is an empty board, and it weighs nothing.

![Figure 2. What the place 0.3 sees from day to day, and what the scales see.](figs/02-en.svg)

If $g_n$ is the height on day $n$, the two results look like this:

$$\begin{gathered}\lim_{n\to\infty}\int_0^1 g_n(x)\,dx=1,\\ \int_0^1\Big(\lim_{n\to\infty}g_n(x)\Big)dx=0.\end{gathered}$$

First weigh and then take the limit, or first take the limit and then weigh: **the limit and the integral may not be exchanged** without a reason. No clay has disappeared, for on every day all of it is on the board. But the plan asks only single places. The tower leaves each place some day, and there is no day on which it has left *all* of them.

::: {.verse}
**The Tower**

| It had one kilogram of clay
|     Each evening built anew.
| The foot got narrower each day,
|     The top went up by two.
|
| You ask your place. It says: "Not here,
|     It passed me long ago."
| Each place will tell you, far and near.
|     The scales alone say no.
:::

## A blanket over the board

What helps is one day for all places, a common day: for each width there is a day from which on the gap between model and plan is less than this width everywhere. This is uniform convergence (Tale 14.2). The tower does not have it, its largest gap is even $2n$.

Suppose that on some day the largest gap is $M$ centimetres. Then the whole difference between model and plan lies in a strip around the plan, up to $M$ above it and up to $M$ below. Spread a blanket of thickness $M$ over the whole length of the board. The difference in weight can be no more than the blanket weighs. For a board from $a$ to $b$ that is

$$\Big|\int_a^b f_n(x)\,dx-\int_a^b f(x)\,dx\Big|\le M\cdot(b-a).$$

If $M$ goes to 0 and the length stays the same, the blanket gets as light as one likes, and the weights of the models go to the weight of the plan. The plan does have a weight: if the models have no jump, it has none either (Tale 14.3), and then it has an integral (Chapter 10). For models with jumps the theorem holds too, as long as each has an integral. This we take on trust here.

![Figure 3. The difference between model and plan fits under a blanket with the thickness of the largest gap.](figs/03-en.svg)

This is good for more than clay. No tool of Chapter 12 finds a formula for the area under the bell $e^{-x^2}$ from 0 to 0.5. But the polynomial $1-x^2+\frac{x^4}2$ is near it. Its next term would be $\frac{x^6}6$, and the gap is at most as large as this term (Chapter 9). On this piece that is at most $\frac{0.5^6}6$, about 0.0026. The area under the polynomial is $\frac12-\frac1{24}+\frac1{320}$, about 0.4615. The blanket is half a unit long. So the area under the bell differs from this by at most 0.0013.

## Two warnings

First, the promise is enough, but one does not always need it. The board that was scraped down to the height $x^n$ has no common day. There the heights are in metres, and one metre is 100 centimetres, so the model of day $n$ weighs $\frac{100}{n+1}$ kilograms. That goes to 0, and the plan weighs 0. The places that are still far from the plan lie in a narrow piece at the end. They weigh little, because no height is more than one metre.

Second, the length has to stay the same. Vessolm took a rolling pin and made pastry on the longest table of the yard, always from the same lump. On day $n$ it is $n$ metres long and $\frac1n$ centimetre high. The table shall have no end.

| Day | Length (m) | Height (cm) | Largest gap to the empty table | Weight (kg) |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 |
| 10 | 10 | 0.1 | 0.1 | 1 |
| 100 | 100 | 0.01 | 0.01 | 1 |

Here is a common day for each width, and still one kilogram on every day turns into an empty table. The blanket gets thinner, but it gets longer at the same rate.

![Figure 4. The tower goes up and the pastry goes to the right. Both keep their kilogram, and both plans are empty.](figs/04-en.svg)

## The file marks

And the slope? Vessolm smoothed a flat board with a file. The file leaves fine waves, and with a finer file on each day the height is

$$f_n(x)=\frac{\sin(nx)}{n},$$

this time with places and heights both in centimetres. A sine is never more than 1, so the waves are at most $\frac1n$ high. There is a common day, and the plan is flat, with slope 0 everywhere. Now take the slope of the model. The slope of the sine is the cosine, and the $n$ inside comes out as a factor (Chapter 7). It cancels the $n$ below, and the slope is $\cos(nx)$. At $x=0$ this is 1, on every day. The waves get lower, but they also get shorter, and so they stay as steep as they were. Under a glass that enlarges length and height 1000 times, the board of day 1000 looks like the board of day 1.

![Figure 5. File marks on days 1, 4 and 16. The waves get lower, and at 0 each of them starts with slope 1.](figs/05-en.svg)

So a common day for the heights says nothing about the slopes. One has to ask for a promise for the slopes themselves. Suppose that the *slopes* of the models have a common day and no jumps, and that the heights settle at one place $c$. Then the plan has a slope, and it is the limit of the slopes.

The reason is the blanket again, together with the two books of Chapter 11, the book of slopes and the book of areas. They are tied by two rules. The first says: if one collects the area under a curve from $c$ up to $x$, this area grows at $x$ with a slope that is the height of the curve there. The second says: the height at $x$ is the height at $c$ plus the area under the slope curve from $c$ to $x$.

Use the second rule for each model. The areas pass over to the limit, because the slopes have a common day, and the height at $c$ settles. So the plan is also a height at $c$ plus an area, and the curve above this area is the limit of the slopes. By the first rule this curve is the slope of the plan.

The place $c$ is needed. Lift a flat board by a metre every day. All its slopes are 0, but its heights settle nowhere.

## The road so far

![Figure 6. Ask first for a common day. If the heights have one, the weight passes over. If the slopes have one, the slope passes over. Without one the weight can get lost.](figs/06-en.svg)

The lump went back into its box. On the table lay an order from the museum: a hill made of thin layers, one new layer each day, without a last one. Nobody could show a plan of it, and nobody could know the largest gap to a plan that was not there. Could Vessolm know beforehand, from the layers alone, that the hill would become a proper hill?

## The mathematical secret

> **Theorem (integral).** Let $f_n$ be continuous on $[a,b]$ and $f_n\to f$ uniformly. Then $\int_a^b f_n(x)\,dx\to\int_a^b f(x)\,dx$, because the difference is at most $(b-a)\cdot\sup_{[a,b]}|f_n-f|$.
>
> **Pointwise is not enough.** For the tents $g_n$ all integrals are $1$, and the pointwise limit is $0$.
>
> **Theorem (derivative).** Let $f_n$ have continuous derivatives on $[a,b]$. Suppose that $f_n(c)$ converges for one $c$ in $[a,b]$, and that $f_n'\to g$ uniformly on $[a,b]$. Then $f_n$ converges uniformly to a differentiable $f$, and $f'=g$.
>
> **Uniform convergence of the $f_n$ is not enough for the derivative.** $\frac{\sin(nx)}n\to0$ uniformly, but the derivatives $\cos(nx)$ do not go to $0$ at $x=0$.

The integral sign adds up the heights over the board, so it is the weight. The sign $f_n'$ is the slope of the model of day $n$, and $g$ is the limit of these slopes. In the first theorem the promise is about the heights, in the second one about the slopes. The first theorem needs a board of finite length, because the factor $b-a$ stands in the bound. The second theorem also holds without the word "continuous" before "derivatives", but then the proof is longer, and we do not give it here.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Weight can be lost | The tower that passes each place | Do not exchange limit and integral without a reason |
| The blanket | Largest gap times length | Bound the error of an area by one number |
| Finite length | The pastry on the endless table | Remember that a thin error can still be heavy |
| Enough, but not always needed | The scraped board, with weight $\frac{100}{n+1}$ kg | Do not read the theorem backwards |
| Slopes need their own promise | File marks: low, but steep | Do not exchange limit and slope without a reason |
| From slopes back to heights | One place and an area | Prove the theorem about slopes with the blanket |

## Think about it

1. On day $n$ the tent has the same foot as before, up to $\frac1n$, but it is only 2 centimetres high. What do the models weigh, what does the plan weigh, and is there a common day?
2. A model is nowhere further from the plan than 0.1 centimetre. The board is 3 metres long. By how much can the weights differ at most?
3. Oliver files a board on day $n$ with the height $\frac{\sin(nx)}{n^2}$. Do the slopes pass over to the limit now?

::: {.answers}
**Answers.** 1. The weight is half of width times height, $\frac12\cdot\frac1n\cdot2=\frac1n$ kilogram, and it goes to 0. The plan is empty and weighs 0, so the weights agree. But the largest gap is 2 centimetres every day, so there is no common day. The promise was enough, not necessary. 2. By at most $0.1\cdot3=0.3$ kilogram, because one metre times one centimetre weighs one kilogram. 3. Yes. The slope is $\frac{\cos(nx)}n$, at most $\frac1n$ in size, so the slopes have a common day and go to 0. The plan is flat, and its slope is 0 too.
:::

## History notes

**Weighing term by term.** To integrate an endless sum one term after the other means to exchange an integral with a limit, and this needs a reason. In 1885 the Italian mathematician Cesare Arzelà proved a theorem that gives one, for a series of functions and the integral of Riemann. Two years earlier he had described exactly when a sum of continuous functions is continuous. Both results come from his years as a professor in Bologna. He also wrote a schoolbook on algebra that was used in Italy for almost thirty years.

*Source: "Cesare Arzelà", MacTutor History of Mathematics Archive.*
