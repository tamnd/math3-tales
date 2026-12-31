---
title: The Hill in the Teacups
form: 2
quote: "I have never been wrong about a cup. The cups have been wrong about me, by about eight millilitres."
by: "The tea mistress, with the pot in her hand"
---

Professor Abel never travelled without a measuring glass, and before anybody could drink he had measured all three cups. They held 207, 196 and 189 millilitres. The tea mistress said that she poured 200, that she had always poured 200, and that she had never yet spilled a drop on purpose.

She was asked to go on. For a week each cup in the house went through the measuring glass before it went to a guest, and by the end the tea tasted faintly of geometry. Then there were a thousand numbers. Oliver was sure what one would find. A person who always means 200 has most of her cups at 200, he said, and the rest are accidents.

![Figure 1. Three cups that were meant to be equal, and what the measuring glass says.](figs/01-en.svg)

## A thousand cups

Only 47 cups held 200 millilitres to the nearest millilitre. The other 953 did not. All the same the list is not a mess. Sort the cups into classes that are 8 millilitres wide. (A computer made this list, with the start number 5. The last row shows what the curve of this tale says, and we shall come to it.)

| Millilitres | below 184 | 184 to 192 | 192 to 200 | 200 to 208 | 208 to 216 | over 216 |
|---|---:|---:|---:|---:|---:|---:|
| Cups in the list | 31 | 139 | 320 | 364 | 119 | 27 |
| The curve says | 23 | 136 | 341 | 341 | 136 | 23 |

No single amount is common, but amounts near 200 are more common than amounts far from it. Too much and too little happen about equally often. And far out there is almost nobody.

![Figure 2. The thousand cups as bars. The area of a bar is the share of its cups. The curve is the hill of this tale.](figs/02-en.svg)

If one makes the bars narrower and the list longer, the steps melt into a smooth hill. Its law is called the **normal distribution**. It is used for errors of measuring and for much else, and two numbers are enough to write it down: where the middle is, and how wide it is. Here the mean is $\mu=200$ and the standard deviation is $\sigma=8$, read "mu" and "sigma".

::: {.verse}
**A Thousand Cups**

| She poured a cup, she poured by eye,
|     And meant it to be right.
| One stood a little bit too high,
|     And one a little slight.
|
| A thousand cups, a thousand tries,
|     Not one exactly so.
| But heap them up by class of size
|     And watch a hill there grow.
|
| Its middle tells you what she planned,
|     Its width, how far she strayed.
| These are two numbers of a hand,
|     And so the hill is made.
:::

## One hill for all cups

Look first at the simplest of these hills. Do not count millilitres. Count how many standard deviations a cup is away from the mean. A cup with 208 is one step to the right, a cup with 184 is two steps to the left. In general

$$Z=\frac{X-\mu}{\sigma}.$$

The hill of $Z$ stands over 0, and its height at the place $z$ is

$$\varphi(z)=\frac1{\sqrt{2\pi}}\,e^{-z^2/2}.$$

This formula looks strange until one takes it apart. The square $z^2$ makes left and right equal. The minus sign makes the curve fall on both sides, first slowly, then faster, then so close to the ground that one cannot see the gap. For $z=0,1,2,3,4$ the part $e^{-z^2/2}$ is $1$, $0.6065$, $0.1353$, $0.0111$ and $0.0003$. The number in front has only one task: the whole area must be 1. Put a board of width 1 over each whole number, and the boards have the area $1+2\,(0.6065+0.1353+0.0111+0.0003)=2.5064$. The exact area under the curve is $\sqrt{2\pi}\approx2.5066$, which one learns in Volume N1, and so one divides by it.

| Steps from the mean | 0 | 1 | 1.25 | 1.5 | 2 | 2.5 | 3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Height of the hill | 0.399 | 0.242 | 0.183 | 0.130 | 0.054 | 0.018 | 0.004 |
| Area on the left | 0.5000 | 0.8413 | 0.8944 | 0.9332 | 0.9772 | 0.9938 | 0.9987 |

The last row is what one needs, because chances are areas. At two steps the area on the left is $0.9772$, so on the right $0.0228$ is left, and on the other side as much again. Between two steps to the left and two to the right lies $1-2\cdot0.0228=0.954$. In the same way one finds the three numbers that people know by heart. Of 1000 cups about 683 are within one standard deviation, 954 within two and 997 within three. In the list there were 684, 942 and 998.

![Figure 3. The hill of Z. About 683 of 1000 cups lie within one step of the mean, 954 within two and 997 within three.](figs/03-en.svg)

A standard deviation is therefore not the largest error. About one cup in three is farther away than that. It is the place where the hill bends: between one step to the left and one to the right it is curved like a dome, and outside like the foot of a slide.

## Move it, stretch it

To return from $Z$ to the cups one multiplies by 8 and adds 200. If one adds a number, the hill moves and keeps its shape. If one multiplies by $\sigma$, it becomes $\sigma$ times as wide. The area must stay 1, so it also becomes $\sigma$ times lower. The hill of the cups has the height

$$\frac1{\sigma}\,\varphi\!\left(\frac{x-\mu}\sigma\right)=\frac1{\sigma\sqrt{2\pi}}\,e^{-\frac{(x-\mu)^2}{2\sigma^2}}.$$

One writes $X\sim N(\mu,\sigma^2)$. Take care: the second number is the variance, the square of the standard deviation. The cups are $N(200,64)$. Whoever writes $N(200,8)$ has promised a hand with the standard deviation $\sqrt8\approx2.8$, and nobody in the tea house has that.

![Figure 4. Three hills with the same area. The first number moves a hill. The second one makes it wide and low, or narrow and high.](figs/04-en.svg)

The same rule helps everywhere. An empty cup weighs 150 grams, and a millilitre of tea weighs about a gram, so the full cups have a hill with the mean 350 and still with the standard deviation 8. If one counts in teaspoons of 5 millilitres, the hill has the mean 40 and the standard deviation 1.6.

## The guest with the clean trousers

A cup of the house holds 220 millilitres. A guest in clean trousers would like to know how often it overflows. One needs no new table for this. The rim is 20 millilitres above the mean, and that is $\frac{20}8=2.5$ steps. The table for $Z$ says that $0.9938$ of the area lies on the left of $2.5$. So $0.0062$ is left, about 6 cups of 1000. In the list there were 7.

Another guest feels cheated by less than 190. That is $1.25$ steps below the mean, and by symmetry it is as likely as $1.25$ steps above. The table has $0.8944$ there, so the answer is $0.1056$, about 106 cups of 1000. In the list there were 119.

Where does the table come from? For the uniform and the exponential law the area has a short formula. For the hill it has none: no expression built from powers, roots, $e$, logarithms and the functions of the circle gives it. This is a theorem, and we take it on trust. But an area can be calculated without a formula. Take the piece from 0 to 1, and lay a parabola over it that meets the curve at $0$, $\frac12$ and $1$. The area under a parabola is known from Volume N1: a sixth of the first height, plus four times the middle one, plus the last one.

$$\frac{0.3989+4\cdot0.3521+0.2420}6\approx0.342.$$

The true value begins with $0.341$. Two shorter parabolas give these three digits, and if one goes on, one gets as many as one wants. Add the $0.5$ on the left of 0, and the table begins to fill.

![Figure 5. A parabola through three points of the hill. Its area is easy to find, and one can hardly see the difference.](figs/05-en.svg)

## When it is no hill

One afternoon Oliver poured every second cup, and he poured 150, because he was afraid of the rim. His hand was as steady as hers. The average of the day was 175 and the standard deviation about 26. A hill with these two numbers says that about 151 cups of 1000 lie between 170 and 180. There were about 6. The day had two hills with a valley between them, and the average stood in the valley.

![Figure 6. A day with two hands. The dashed hill has the right mean and the right standard deviation, and it is wrong almost everywhere.](figs/06-en.svg)

So two numbers fix the hill only if it *is* a hill. One must look at the list first. For every law with a standard deviation the promise of Chapter 4 holds, that at least $\frac89\approx0.89$ of the values are within three standard deviations. The $0.997$ was read from the hill, and without the hill nobody promises it. And the name "normal" is only a name. The kettle and the lamp have other laws, and there is nothing wrong with them.

Even for her own cups the hill is a very good drawing and not the thing itself. The curve never touches the ground, not even where a cup would hold less than nothing. That place is 25 steps away, and the area beyond it begins with 137 zeros after the point. The tea mistress said that she could live with that.

Why does just this curve appear, and not another one? A cup goes wrong through many small causes at once: the weight of the pot, the steam, a word from the next table. Each pushes a little, and they do not know of each other. Why the sum of many such pushes comes so near to this hill, and when, is the subject of Chapter 11.

## The road so far

![Figure 7. From three cups to one table for all hills.](figs/07-en.svg)

::: {.verse}
**One Hill for All**

| Subtract the mean, and then divide
|     By sigma what you get,
| And every hill, however wide,
|     Will fit the one we met.
|
| One step from home to either side
|     Holds two cups out of three.
| Two steps, and nineteen are inside
|     Of twenty cups of tea.
|
| Beyond three steps, of all the lot
|     Three cups are standing still.
| The curve goes on and touches not
|     The floor, and never will.
:::

Next morning the measuring glass was put away, and the tea was ordinary tea again. The tea mistress took down the big pot. She puts it on the fire when the fifth guest of the morning has come in, because for fewer it is not worth the wood.

The room was still empty. Guests come by chance, as the accidents of the lamp do, so one knows the law of the wait for the first of them. But how long is it until the fifth one comes in?

## The mathematical secret

> **Standard normal distribution:** $Z\sim N(0,1)$ has the density $\varphi(z)=\frac1{\sqrt{2\pi}}e^{-z^2/2}$. Its mean is 0 and its variance is 1. The area on the left of $z$ is called $\Phi(z)=\mathbb P(Z\le z)$.
>
> **Normal distribution:** $X\sim N(\mu,\sigma^2)$ means that $X=\mu+\sigma Z$ with $\sigma>0$. The mean is $\mu$, the variance is $\sigma^2$, and $\mathbb P(X\le x)=\Phi\left(\frac{x-\mu}\sigma\right)$.
>
> **Move and stretch:** if $X\sim N(\mu,\sigma^2)$ and $a\ne0$, then $aX+b\sim N(a\mu+b,\ a^2\sigma^2)$.
>
> **Three numbers:** the chance to be within 1, 2 and 3 standard deviations of the mean is about $0.683$, $0.954$ and $0.997$.

The sign $\Phi$, read "Phi", is a new name for the row "Area on the left". By symmetry $\Phi(-z)=1-\Phi(z)$, so a table for positive $z$ is enough. That the variance of $Z$ is exactly 1 needs an integral that we leave out here.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Normal distribution | A thousand cups that were all meant to be 200 | Errors of measuring |
| Mean and standard deviation | The place of the hill and its bend | Two numbers that fix the whole hill |
| Counting in steps, $Z$ | The rim is 2.5 steps away | One table for all hills |
| 683, 954, 997 | Three coloured bands | A quick estimate without a table |
| Area without a formula | A parabola over three points | To calculate the table |
| Two hills | Oliver pours every second cup | To look at the list before one trusts two numbers |

## Think about it

1. How many of 1000 cups hold less than 188 millilitres?
2. The tea mistress decides to pour 204 on average, so that fewer guests complain. Her hand stays as it is. What happens at the rim?
3. A friend says: about 683 of 1000 cups are within one standard deviation, so within two there must be twice as many. What is wrong?

::: {.answers}
**Answers.** 1. It is $\frac{12}8=1.5$ steps below the mean. The table has $0.9332$ at $1.5$, so $0.0668$ is left, about 67 cups. 2. The rim is now only 16 millilitres above the mean, 2 steps. On the right of it lies $1-0.9772=0.0228$, about 23 cups of 1000 instead of 6. A small move of the hill changes its far end by a large factor. 3. Twice 683 is more than 1000. The hill gets lower to the outside, so the second step on both sides together adds only about 271 cups.
:::

## History notes

**A pamphlet of 1733.** Abraham de Moivre wanted to calculate how many heads come up in a great many throws. In a Latin pamphlet with the date 13 November 1733 he published the hill as an approximation to such counts. He also met the number that we call the standard deviation, but he gave it no name.

*Source: J. J. O'Connor and E. F. Robertson, "Abraham de Moivre", MacTutor History of Mathematics.*

**Who called it normal?** Charles Peirce used the word in 1873, Wilhelm Lexis and Francis Galton in 1877. In 1889 Galton gave a chapter of a book the title "Normal Variability", and he did not explain why he chose the word. Karl Pearson wrote in 1894 that such a curve "will for the remainder of this paper be termed a normal curve". The remainder of the paper has lasted until today.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (N)", MacTutor.*
