---
title: The Bell in the Sand
form: 2
quote: "Somebody has left a professor in me. Will he be collected, or may I keep him?"
by: "The beach, to the lost property office"
---

In the last drawer of the toolbox there was no tool, but there was a slip, and on the slip the well digger had written: "Sorry." The drawer belongs to $e^{-x^2}$. This function is a hill. At $0$ it is $1$ high, at $1$ still $0.368$, at $2$ only $0.018$, and it goes down on both sides in the same way. People call it the **bell curve**. Beyond $1$ it lies below $e^{-x}$ and beyond $-1$ below $e^x$, so its area is finite. We write this area as a letter for the moment:

$$I=\int_{-\infty}^{\infty}e^{-x^2}\,dx .$$

But which number is $I$? All the tools need an antiderivative, and here nobody will find one that is put together from the functions of the top drawer. It has been proved that there is none. We take this on trust. The digger had known it for thirty years. "One can still count," he said, and Oliver counted $6000$ thin strips from $-3$ to $3$. He got $1.77241$. Beyond $3$ there is less than $0.00003$ on each side, so $I$ is about $1.7724$. But it is a number without a name.

![Figure 1. The bell curve. Its area is known as a number, but no tool in the box opens it.](figs/01-en.svg)

The professor took a saw, a stick and his bathing shoes.

## A board goes round

He sawed one half of the bell out of a board, from the top down to where nothing is left to see. One unit is a metre. On the beach he put the stick into the wet sand and held it, and Oliver and Alice led the board around the stick, once around in the loose sand. A hill was left. At the distance $r$ from the stick it is $e^{-r^2}$ metres high, whatever the direction.

Only then did they see that the professor stood in the middle of it, up to the hips. If he had climbed out, he would have ruined the hill, so he stayed. Euclid lay down on his hat.

![Figure 2. The hill after one turn of the board. At the distance r it is e^(−r²) high on all sides.](figs/02-en.svg)

"How much sand is this?" asked Alice. For the digger this was a normal question at last. He has two ways to take away a heap, and he never makes up his mind between them.

::: {.verse}
**The Professor in the Hill**

| "Before you dig me out," said he,
|     "Find out how much is here.
| Go round the hill, go round with me,
|     And let the rings appear.
|
| Then smooth the sand and start again,
|     And slice it like a cake,
| And tell me, will there be, by then,
|     The same amount to take?"
:::

## The first way: rings

The digger walks around the hill and takes away one thin ring after the other. Take the ring from $1$ to $1.1$ metres. In the middle its rim is $2\pi\cdot1.05\approx6.60$ metres long. It is $0.1$ wide and about $0.332$ high. Unrolled, it is a long flat wall with the volume $6.60\cdot0.1\cdot0.332\approx0.219$ cubic metres.

![Figure 3. A ring seen from above, and the same ring unrolled. The rim gives the factor 2πr.](figs/03-en.svg)

A ring at the distance $r$ with a very small width $dr$ has the volume $2\pi r\,e^{-r^2}\,dr$. And there is the $r$! It is the partner that was always missing. For the derivative of $e^{-r^2}$ is $-2r\,e^{-r^2}$, so $-\pi e^{-r^2}$ is a tool for the rings. Up to the distance $R$ the hill has

$$\int_0^R2\pi r\,e^{-r^2}\,dr=\pi\bigl(1-e^{-R^2}\bigr)$$

cubic metres.

| Up to the distance $R$ | $1$ | $2$ | $3$ | without end |
|---|---:|---:|---:|---:|
| Sand in cubic metres | 1.986 | 3.084 | 3.141 | $\pi$ |

The whole hill has exactly $\pi$ cubic metres. (The professor was not counted. He displaced a good part of it.)

## The second way: slices

Now they smooth the hill and cut it like a cake, in straight slices, each a little farther from the middle than the last. We say where a point is with two numbers: $y$ is the distance of its slice from the middle, and $x$ is the place in the slice. By Pythagoras its distance $r$ from the stick fulfils $r^2=x^2+y^2$. So the hill has there the height

$$e^{-r^2}=e^{-(x^2+y^2)}=e^{-y^2}\cdot e^{-x^2}.$$

In one slice $y$ stays the same. So $e^{-y^2}$ is only a fixed number there, and the edge of the slice is again the bell $e^{-x^2}$, but lower. The bell is hidden in each slice of the hill!

| Slice at $y$ | $0$ | $0.5$ | $1$ | $1.5$ |
|---|---:|---:|---:|---:|
| Lower by the factor $e^{-y^2}$ | 1 | 0.779 | 0.368 | 0.105 |
| Area of the slice | $I$ | $0.779\,I$ | $0.368\,I$ | $0.105\,I$ |

![Figure 4. Four slices of the hill. Each one is the same bell, only lower.](figs/04-en.svg)

The slice at $y$ has the area $I\cdot e^{-y^2}$. Now add up all slices from one end of the hill to the other. The factor $I$ stands before the integral, and what is left is the bell again:

$$\int_{-\infty}^{\infty}I\cdot e^{-y^2}\,dy=I\cdot I=I^2 .$$

One hill, two ways of digging. The sand does not become more or less if one cuts it in another way. That is easy to believe of sand. That it is also true for these two integrals is a theorem of volume N2, and here we take it on trust. So

$$I^2=\pi,\qquad I=\sqrt\pi\approx1.77245 .$$

The number of the empty drawer has a name. Oliver's $1.77241$ was missing only what lies beyond $3$.

## A square between two circles

Alice did not like one thing. The rings end at a circle and the slices at a square, and "without end" is a place where one can hide mistakes. So she stopped both ways at a finite place. The square from $-R$ to $R$ in both directions holds the disc with the radius $R$. And it lies itself within the disc through its corners, with the radius $R\sqrt2$. So the sand over the square lies between the sand over the two discs.

| $R$ | Small disc | Square | Large disc |
|---|---:|---:|---:|
| $1$ | 1.986 | 2.231 | 2.716 |
| $2$ | 3.084 | 3.112 | 3.141 |
| $3$ | 3.1412 | 3.1415 | 3.1416 |

The discs press the square from both sides, and all three go to $\pi$. In the middle column stands the square of the area from $-R$ to $R$, so this area goes to $\sqrt\pi$.

![Figure 5. The square lies between two circles. Both circles belong to π in the end, so the square does too.](figs/05-en.svg)

There is a price for this. The trick gives the area over the whole line and nothing between. From $0$ to $1$ the area is $0.7468\ldots$, and there the corners of the square spoil everything. For this number one must still count. And the trick needs the square in the exponent. With $e^{-x^4}$ in place of $e^{-x^2}$ the hill of the slices is not round, and there are no rings.

## Wide bells and narrow bells

If one stretches a bell sideways to the double width, each strip gets twice as wide, and the area doubles. For the factor $s$ the bell is $e^{-(x/s)^2}$ and its area is $s\sqrt\pi$. One of these bells is used more than all others. It has $s=\sqrt2$:

$$\int_{-\infty}^{\infty}e^{-x^2/2}\,dx=\sqrt2\cdot\sqrt\pi=\sqrt{2\pi}\approx2.5066 .$$

It comes up wherever many small accidents add up. The digger once let down a rope into the same well a thousand times, and each time he read a slightly different depth. The errors made such a bell. (Why they do that is told in the volumes on chance. Here it is on trust.) If one divides by $\sqrt{2\pi}$, the whole bell has the area $1$, and the part from $-1$ to $1$ has $0.683$. So about $683$ of the $1000$ errors lie there, if one measures them in the right unit. The number under the root belongs to the circle, and it got there by way of the hill.

![Figure 6. The bell e^(−x²), and the same bell stretched by √2. About 68 percent of the wide one lies between −1 and 1.](figs/06-en.svg)

## The road so far

![Figure 7. Two ways lead away from one hill and meet again.](figs/07-en.svg)

::: {.verse}
**One Hill, Two Ways**

| The rings have told us what they weigh:
|     The sand comes out as π.
| The slices have a thing to say:
|     It's bell times bell, piled high.
|
| One heap of sand is one, not two,
|     However it is cut,
| So root of π will have to do
|     To keep the drawer shut.
:::

The digger wrote $\sqrt\pi$ on a new slip for the last drawer and dug the professor out, in rings. On the way home he pulled a form out of his boot. The Lower Village had sent it, and there was a box that he could not fill in. It asked for a factorial, $1\cdot2\cdot3\cdots$ up to the number of the wells, and he had half a well. Can one half have a factorial?

## The mathematical secret

> **The Gaussian integral.** $\int_{-\infty}^{\infty}e^{-x^2}\,dx=\sqrt\pi$.
>
> **Two ways through one hill.** Let $I$ be this integral. Turn the bell around its axis. In rings the hill has the volume
>
> $$\int_0^\infty2\pi r\,e^{-r^2}\,dr=\pi,$$
>
> and in slices it has the volume $I\cdot I$. So $I^2=\pi$. That both volumes are equal is a theorem about integrals with two variables.
>
> **Stretching.** For $s>0$ one has
>
> $$\int_{-\infty}^{\infty}e^{-(x/s)^2}\,dx=s\sqrt\pi,\qquad\int_{-\infty}^{\infty}e^{-x^2/2}\,dx=\sqrt{2\pi}.$$

The sign $\int_{-\infty}^{\infty}$ means two endless ends, and each has its own limit. $e^{-x^2}$ is $e^{-(x^2)}$: first the square, then the minus. There is also a proof with functions of one variable only. It builds two integrals whose sum does not change, and it stays $\frac\pi4$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| An integral without a tool | The drawer with "Sorry" | The value can be known even if no antiderivative has a name |
| Rings | A wall unrolled from the hill | They bring the missing partner $r$ |
| Slices | A cake in which each slice is the same bell | $e^{-(x^2+y^2)}$ is a product |
| $I^2=\pi$ | One heap, two diggers | Where the circle gets into the bell |
| $\sqrt{2\pi}$ | The errors of a rope | The area of the bell for chance |

## Think about it

1. What is $\int_{-\infty}^{\infty}e^{-9x^2}\,dx$?
2. Find $\int_{-\infty}^{\infty}x^2e^{-x^2}\,dx$ by parts. One part is $x$, the other is $x\,e^{-x^2}$.
3. Why is the area of the bell beyond $R$ less than $\frac{e^{-R^2}}{2R}$? There one has $\frac xR\ge1$.

::: {.answers}
**Answers.** 1. This is $e^{-(x/s)^2}$ with $s=\frac13$, so the area is $\frac{\sqrt\pi}3\approx0.591$. 2. An antiderivative of $x\,e^{-x^2}$ is $-\frac12e^{-x^2}$. The product $-\frac12x\,e^{-x^2}$ is $0$ at both ends, and what remains is $\frac12\int_{-\infty}^{\infty}e^{-x^2}\,dx=\frac{\sqrt\pi}2\approx0.886$. 3. Beyond $R$ one has $e^{-x^2}\le\frac xR\,e^{-x^2}$, and here the partner is present. The area under the larger function is $\frac1R\cdot\frac12e^{-R^2}$. For $R=3$ this is about $0.00002$.
:::

## History notes

**A share of coins.** Abraham de Moivre lived in London and knew much about games of chance. In a small Latin paper of 13 November 1733 he asked how far many throws of a coin stray from the middle. He used the area of a bell and found by calculation that a share of $0.341344$ lies on one side, between the middle and one unit of width. Both sides together give about $0.683$. That is the share of the digger's thousand ropes.

*Source: J. J. O'Connor and E. F. Robertson, "Abraham de Moivre", MacTutor, and K. Conrad, "The Gaussian integral", University of Connecticut.*

**Who turned the board?** The value $\sqrt\pi$ was first proved by Laplace in 1774, and his way was longer. The short way with the round hill comes from Poisson and is the best known today, though many other proofs have been found. All of them have to get past the same empty drawer, and all of them do it without an antiderivative of $e^{-x^2}$.

*Source: K. Conrad, "The Gaussian integral", University of Connecticut.*
