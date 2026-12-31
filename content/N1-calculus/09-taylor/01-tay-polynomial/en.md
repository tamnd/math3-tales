---
title: A Whole Curve from One Point
form: 2
quote: "We left the piece under the nail. It tasted of brass."
by: "The mice, in a letter to the shop"
---

The mice had begun with the expensive curves. The copyist kept her drawings in a cold room behind the shop, each on one brass nail, and from them she made copies for people who needed a curve: hat makers, boat builders, and once a man who was building a house for a giraffe. In one winter the mice ate every drawing, up to the nail. A scrap as large as a lentil was left under each nail head. Euclid, the black cat, had been lent to her against the mice. Now he sat under the last nail and looked at nobody. He had put on weight.

That morning Professor Abel came with Alice and Oliver, and with a dented gramophone horn under his arm. The two ends of the horn were still good, but the middle looked as if somebody had sat on it. The tinsmith would not lift a hammer before he saw a drawing. The copyist found the right nail and laid a lentil of paper on the table. There was a hole in it, and through the hole ran a piece of pencil line, shorter than a fly.

How much of a curve can there be in one of its points?

## What the strong glass saw

The copyist first explained how the drawing had been made. The horn lies on its side, and the $x$ axis runs through its middle. The curve gives the radius of the horn at each place. One unit is ten centimetres in both directions. The nail was at $x=0$. The narrow end, where the needle sits, is at $x=-2$, and the wide mouth is at $x=1$.

![Figure 1. The horn, the wall after the winter, and the pencil line on one of the scraps.](figs/01-en.svg)

Then she put a strong glass over the scrap and began to read. The line passed the nail at the height $1$, so the horn has a radius of ten centimetres there. It went up with the slope $1$, and this is what Chapter 7 calls the derivative. To the right the line became steeper, and it did so at a rate of $1$: if this went on, the slope would be greater by $1$ after one unit. That is the derivative of the slope, the second derivative. She called it the **bend**. And the bend was changing too, again at the rate $1$, and this is the third derivative.

Nobody else in the room could see that last number. It took patience, the copyist said, and a good lunch. She read eight numbers in all, and each of them was $1$. The first five she wrote on a slip of paper:

$$\text{height }1,\quad\text{slope }1,\quad\text{bend }1,\quad\text{third number }1,\quad\text{fourth number }1.$$

She had seen these numbers before. There is a number $e$, about $2.718$, and the curve of its powers $e^x$ is its own derivative. So at $x=0$ its height and all its derivatives are $1$. (Chapter 16 proves this. Here we take it on trust.) But for her work the slip was enough.

## A floor, a ramp and a mistake

With the height alone she could draw only a level line, a horn like a drainpipe. With the slope she drew the ramp $1+x$, the tangent. Near the nail it was good. But at $x=-1$ the radius of this horn is $0$, and nothing gets through. Farther to the left it is less than nothing, and the tinsmith would not know from which side to strike.

So the bend had to go in. The new copy needs a piece that leaves the height and the slope at the nail as they are, and $x^2$ does this: at $x=0$ it is $0$, and it is level there. Oliver saw that the bend is $1$, wrote $1+x+1\cdot x^2$, and asked for the paper to wrap it. Alice looked for a place to test it, one centimetre to the right of the nail.

| One centimetre to the right, $x=0.1$ | Radius in centimetres | Mistake |
|---|---:|---:|
| The horn | 11.052 | |
| The ramp $1+x$ | 11.000 | 0.052 too small |
| Oliver's copy $1+x+x^2$ | 11.100 | 0.048 too large |
| With half of the square, $1+x+\frac12x^2$ | 11.050 | 0.002 too small |

![Figure 2. The first two centimetres to the right of the nail, much enlarged. Oliver bends too much, the ramp does not bend. Half of the square stays on the horn.](figs/02-en.svg)

Oliver had bent the line about as much too far as the ramp had bent it too little. Half of the square is right, and the reason lies in the square itself. The slope of $x^2$ is $2x$. This grows by $2$ on each unit, so $x^2$ has the bend $2$. Who wants the bend $1$ must take half of it.

What about the third number? The slope of $x^3$ is $3x^2$, its bend is $6x$, and the third derivative is $6$. The power $x^4$ goes on in the same way, over $4x^3$, $12x^2$ and $24x$ to $24$. Now read only what is left at the nail, where $x=0$:

| At the nail | Height | Slope | Bend | Third number | Fourth number |
|---|---:|---:|---:|---:|---:|
| $1$ | 1 | 0 | 0 | 0 | 0 |
| $x$ | 0 | 1 | 0 | 0 | 0 |
| $x^2$ | 0 | 0 | 2 | 0 | 0 |
| $x^3$ | 0 | 0 | 0 | 6 | 0 |
| $x^4$ | 0 | 0 | 0 | 0 | 24 |

Each power says one number and is silent about all others. Before its turn there is still an $x$ in the derivative, and at the nail this is $0$. After its turn nothing is left. So one can choose the piece with $x^3$ for the third number alone, and all earlier numbers stay as they were.

::: {.verse}
**An Interview with the Cube**

| They asked the cube: "How high? How steep?"
|     It did not say a word.
| They asked it for its bend. "Asleep,"
|     They wrote, and asked the third.
|
| "Six!" cried the cube, and was awake,
|     And then it slept once more.
| Each power has one speech to make.
|     The next says twenty-four.
:::

The number that $x^4$ says is $4\cdot3\cdot2\cdot1=24$, because each derivative brings one factor down. This product is written $4!$, and the power $x^k$ says $k!$. So one divides by it. The numbers $1,1,1,1,1$ give the copy

$$1+x+\frac{x^2}{2}+\frac{x^3}{6}+\frac{x^4}{24}.$$

This is called the **Taylor polynomial**. The copy $T_n$ uses the height and the first $n$ derivatives. For a curve $f$ with the nail at $0$ it is

$$T_n(x)=f(0)+f'(0)\,x+\frac{f''(0)}{2!}x^2+\cdots+\frac{f^{(n)}(0)}{n!}x^n,$$

where $f'$ is the slope, $f''$ the bend, and $f^{(n)}$ the derivative number $n$. It has the same height and the same first $n$ derivatives at the nail as the curve. No other polynomial of degree at most $n$ has them all, and Oliver will soon help us to see why. If the nail is at $a$ and not at $0$, then the way from the nail, $x-a$, takes the place of $x$.

## The horn grows

Now the copyist could build. For a better copy she kept the old one and added one more piece.

| Copy | At the needle | At $x=-1$ | At the mouth |
|---|---:|---:|---:|
| $T_1$ | −10.0 | 0.0 | 20.0 |
| $T_2$ | 10.0 | 5.0 | 25.0 |
| $T_3$ | −3.3 | 3.3 | 26.7 |
| $T_5$ | 0.7 | 3.7 | 27.2 |
| $T_7$ | 1.3 | 3.7 | 27.2 |
| The horn | 1.4 | 3.7 | 27.2 |

All these numbers are radii in centimetres. The needle is two units from the nail and the mouth only one, so the needle has to wait longer.

![Figure 3. The horn in grey and four copies in blue. Each new number makes the piece longer on which the copy follows the horn.](figs/03-en.svg)

With $T_7$ the drawing was right everywhere to less than a millimetre, and the line of the pencil is as thick as that. The tinsmith's horn was ready, and it had come out of eight numbers from one scrap.

## Two more orders

Oliver did not trust it yet. He turned his back and drew a secret curve. He gave away only that it was a polynomial of degree three, and let the copyist see it through the glass, at $x=1$. She read $1,3,6,6$. She divided by $1,1,2,6$, wrote $u$ for the way $x-1$ from the nail, and had

$$1+3u+3u^2+u^3=(1+u)^3=x^3.$$

This was Oliver's curve, and it was not only near it. It was the same curve, at each place, even a mile away. If one puts $x=1+u$ into any polynomial and multiplies out, one has a sum of powers of $u$, and each of its coefficients is told by one number at the nail. So two polynomials of degree at most $n$ with the same numbers are one and the same, and a polynomial of degree at most $n$ is its own copy $T_n$.

![Figure 4. Oliver's curve in grey, with the nail at 1. The ramp and the bowl leave it. The copy with the third number is the curve itself.](figs/04-en.svg)

The second order was a slide for a park, and the numbers at the nail were $1,1,2,6,24$. Divided by $1,1,2,6,24$ they give

$$1+x+x^2+x^3+x^4.$$

But the slide was the curve $\frac1{1-x}$. It gets steeper and steeper towards a wall at $x=1$, and behind the wall it comes up again from far below.

| Copy | At $x=\frac12$ | At $x=2$ |
|---|---:|---:|
| $T_1$ | 1.5 | 3 |
| $T_2$ | 1.75 | 7 |
| $T_3$ | 1.875 | 15 |
| $T_4$ | 1.9375 | 31 |
| The slide | 2 | −1 |

![Figure 5. The slide in grey. Between the nail and the wall each new number makes the copies better, but close to the wall only slowly. Behind the wall it makes them worse.](figs/05-en.svg)

At $x=\frac12$ each new number halves the mistake. At $x=2$ each new number makes it larger. The mistake has a name: the **remainder** $R_n(x)$ is the curve minus its copy, $f(x)-T_n(x)$. For the slide one can write it down. Multiply $T_3$ by $1-x$, and nearly everything cancels:

$$(1+x+x^2+x^3)-(x+x^2+x^3+x^4)=1-x^4.$$

If this is divided by $1-x$, one sees

$$\frac1{1-x}-T_3(x)=\frac{x^4}{1-x}.$$

For a small $x$ the fourth power is tiny, for $x=2$ it is $16$. The powers of $x$ go to zero only between $-1$ and $1$, so the copies of the slide are of use only there. The copy is always made at the nail, and how far it holds is another question. It holds everywhere for a polynomial, for the horn as far as you like if you take enough numbers, and for the slide less than one unit to each side. That it holds for the horn we have only seen in a table. The next tale gives the reason.

What is this good for? A machine that can only add and multiply cannot do $e^x$. But it can do $T_7$. Many programs work out such curves from polynomials, near a well-chosen nail.

## The road so far

![Figure 6. The way of this tale. It forks at the end.](figs/06-en.svg)

::: {.verse}
**Song of the Copyist**

| One number gives a level floor,
|     And two a sloping beam.
| The third one bends it. With one more
|     It follows like a seam.
|
| But do not put it in its frame
|     And hang it in the hall
| Before you know how far it came
|     And where it starts to fall.
:::

The gramophone played again that evening. Euclid was sent home with the horn, and the mice wrote that they had always liked him.

But the copyist had sold a drawing with the words "right to less than a millimetre", and she knew this only because the old horn lay beside it. Most of her customers have no old horn. How wrong can a copy be, if nobody can see the true curve?

## The mathematical secret

> **Taylor polynomial:** let $f$ have $n$ derivatives at $a$. Then $T_n(x)=\sum_{k=0}^{n}\dfrac{f^{(k)}(a)}{k!}(x-a)^k$. Here $f^{(0)}$ is $f$, and $0!=1$.
>
> **What it does:** $T_n$ is the only polynomial of degree at most $n$ with $T_n^{(k)}(a)=f^{(k)}(a)$ for $k=0,1,\ldots,n$.
>
> **One step more:** $T_{n+1}(x)=T_n(x)+\dfrac{f^{(n+1)}(a)}{(n+1)!}(x-a)^{n+1}$, if this derivative exists.
>
> **Polynomials:** if $f$ is a polynomial of degree at most $n$, then $T_n=f$.
>
> **Remainder:** $R_n(x)=f(x)-T_n(x)$.

The sign $\sum$ says that one adds the pieces for $k=0,1,2$ and so on up to $n$. The words "at most" are needed. For the wave $\sin x$ the numbers at $0$ are $0,1,0,-1,0,1,0,-1$, so each second piece is missing, and $T_4$ is the same as $T_3=x-\frac{x^3}6$. Its degree is $3$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The numbers at the nail | A lentil of paper under a glass | Say in a few numbers how a curve runs near a place |
| $x^k$ says $k!$ | The cube that wakes up once | Know what to divide by |
| $T_n$ | The horn that grows piece by piece | Put a polynomial in the place of a hard curve |
| $T_n=f$ for polynomials | Oliver's secret curve | Write a polynomial from another nail |
| $R_n$ | The slide with the wall | Remember that a copy can fail |

## Think about it

1. A curve has at the nail $0$ the height $5$, the slope $0$ and the bend $4$. What is $T_2$, and what does the curve look like near the nail?
2. Oliver takes the curve $x^3$ again, but now with the nail at $0$. What does the copyist read, and what are $T_1$, $T_2$ and $T_3$?
3. Why does the better copy $T_5$ not change anything about the height, the slope and the bend at the nail that $T_2$ had?

::: {.answers}
**Answers.** 1. $T_2=5+0\cdot x+\frac42x^2=5+2x^2$. Near the nail the curve is a small bowl whose lowest place has the height $5$. 2. She reads $0,0,0,6$. So $T_1=0$ and $T_2=0$: a level line on the ground. $T_3=\frac66x^3=x^3$ is the whole curve. 3. $T_5$ is $T_2$ with pieces in $x^3$, $x^4$ and $x^5$. At the nail each of these has the height $0$, the slope $0$ and the bend $0$, because after two derivatives there is still an $x$ in it.
:::

## History notes

**A remark in a coffeehouse.** Brook Taylor published his result in 1715 in a book on increments. But he had written about it before, in a letter to John Machin of 26 July 1712. In it he says that the idea came from a remark that Machin had made in Child's Coffeehouse. James Gregory, Newton, Leibniz, Johann Bernoulli and de Moivre had each found forms of it for themselves. For more than fifty years few people saw how much it was worth, until Lagrange wrote in 1772 that it was the basic principle of differential calculus. The name "Taylor's series" was first used by Lhuilier in 1786, when Taylor had been dead for more than fifty years.

*Source: J. J. O'Connor and E. F. Robertson, "Brook Taylor", MacTutor.*
