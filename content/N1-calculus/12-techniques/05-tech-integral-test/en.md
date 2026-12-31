---
title: The Stairs beside the Slide
form: 2
quote: "I did not steal it. I moved it to the left, and there it was gone."
by: "Euclid, a cat, in his own defence"
---

Oliver had bet his pudding, and it was a good pudding. It had to do with the treasurer of the Upper Village, who wanted to pay by the metre. His endless well has the price $\frac4{x^2}$ and costs four coins in all, from depth $1$ on. But that price changes at each point. The treasurer wanted one price for each whole metre, the one at the place where the metre begins. That is its highest price, since the well gets cheaper as it goes down. To keep the numbers small we divide them all by $4$ for now. Then the well with the price $\frac1{x^2}$ costs one coin in all, and the metres cost $1$ coin, $\frac14$, $\frac19$, and so on without end. The digger thought about it, asked for a large cheese and a knife, and made a model.

He cut the cheese into a staircase, with a step for each metre. Then he laid the curve of the true price over it and cut along the curve. So there were a slide and stairs side by side, and what lay on the table were the corners by which the stairs stick out above the slide. The picture shows this for the price $\frac1x$ of the Lower Village, because the corners are larger there and easier to see.

![Figure 1. The stairs above touch the slide at the left end of each step, the stairs below at the right end. Here for the price 1/x.](figs/01-en.svg)

"There are endlessly many corners," said Oliver, "so the stairs cost endlessly more than the slide." On this he bet his pudding. Alice bet against him, but she could not yet say why.

## Between two staircases

The slide goes down from left to right, and that is all one needs. On the piece from $k$ to $k+1$ it is highest at $k$ and lowest at $k+1$. So its area there lies between two rectangles of the width $1$: an upper step with the height at $k$, and a lower step with the height at $k+1$. For the price $\frac1x$ in the picture the first pieces are these.

| Piece | Upper step | Slide | Lower step |
|---|---:|---:|---:|
| from $1$ to $2$ | 1 | 0.693 | 0.5 |
| from $2$ to $3$ | 0.5 | 0.405 | 0.333 |
| from $3$ to $4$ | 0.333 | 0.288 | 0.25 |

And look: the lower steps are the upper ones, moved one place on. The numbers $\frac12,\frac13,\frac14$ come in both columns. So one staircase does the work from both sides. This is so for each price that goes down. Now add up, once for each village.

**First the lower steps.** For $\frac1{x^2}$ they are $\frac14+\frac19+\frac1{16}+\cdots$, and they stay under the slide, which costs $1$ in all. So the treasurer's sum $1+\frac14+\frac19+\cdots$ never passes $1+1=2$. It grows with each term and has a bound, so it has a limit. The stairs have a finite total.

**Then the upper steps.** For $\frac1x$ the sum $1+\frac12+\cdots+\frac1n$ lies above the slide from $1$ to $n+1$, and that is $\ln(n+1)$. We know that this grows without end. So the stairs grow without end too.

The same two sentences hold for each price that goes down and is never negative. If the slide has a finite total, the stairs have one, and if the slide has none, the stairs have none. This is the **integral test**. A sum is a hard thing to calculate, but the integral beside it often has a tool in the drawer. So we have the border at once for all sums $1+\frac1{2^p}+\frac1{3^p}+\cdots$: they are finite exactly for $p$ above $1$, like the wells.

## The cat takes the corners

So the stairs of the treasurer cost at most $2$, and the slide costs $1$. Then all the corners together are at most $1$, although there are endlessly many. Oliver had lost. But how much cheese is it? And what about the neighbour, where slide and stairs are both endless? There the corners might be anything.

The answer came from Euclid, the cat of the professor. He had been watching the corners. He put his paw on the second one and pushed it to the left, without lifting it, until it lay under the first one. He pushed the third one, and it came to lie under the second. Alice saw it at once. All corners fit into the first column, a box that is $1$ wide and $1$ high!

For the corner of step $k$ hangs between two heights: the height of its own step, and the height of the next one. There the next corner begins. So in the box they lie one under the other and never overlap. Each fills only a part of its layer, because the slide has cut a piece off. All together they have less area than the box.

![Figure 2. All corners, pushed to the left into the first column. They lie one under the other and never overlap.](figs/02-en.svg)

The cat ate the corners, and the pudding went to Alice, who gave half of it back. For a price that begins at the height $f(1)$ the box has the area $f(1)$. So the stairs above are never dearer than the slide by more than the first step.

::: {.verse}
**The Cheese**

| Count as you like, you never end,
|     There's always one more bit.
| But push them left, my furry friend,
|     And in one box they fit.
|
| Each one begins just where, before,
|     The last one touched the ground,
| And so the lot, and room for more,
|     In one small box is found.
:::

## Ten steps catch an endless sum

The treasurer wanted to know his total as a number. We keep the small prices, divided by $4$, for a moment longer. If he simply stops after ten steps, he has $1.54977$, and all the rest is missing: $\frac1{11^2}+\frac1{12^2}+\cdots$. But this rest is a staircase too, and one can lay it beside the slide in two ways. Put step $11$ on the piece from $10$ to $11$, step $12$ on the next one, and so on. Then the steps lie below the slide. So the rest is less than the slide from $10$ on, and that is $\frac1{10}$. Now move all the steps one place to the right, so that step $11$ lies on the piece from $11$ to $12$. Then they stick out above the slide. So the rest is more than the slide from $11$ on, and that is $\frac1{11}$. The whole sum lies

$$\text{between}\quad1.54977+\tfrac1{11}\approx1.6407\quad\text{and}\quad1.54977+\tfrac1{10}\approx1.6498 .$$

After ten steps the sum is known up to $0.01$. If one only adds, it takes a hundred steps to come so near. The true value is $\frac{\pi^2}6\approx1.6449$. Euler found it, and we take it on trust here. Now we put the $4$ of the contract back. By the curve the well costs $4$ coins. By the metre it costs between $6.563$ and $6.599$, and the true value is about $6.58$. The gap has become four times as wide too, about $0.036$. If the treasurer wants to know his own total up to $0.01$, he must add twenty steps.

![Figure 3. The rest after ten steps, laid below the slide and then above it. So the sum is caught between two marks that are less than 0.01 apart.](figs/03-en.svg)

## What the neighbour keeps

And the Lower Village, with $1+\frac12+\frac13+\cdots$? The stairs and the slide both grow without end. But their corners lie in one box, too. With each step one more corner comes into the box. So the sum of the corners only grows, and it never passes $1$. Therefore it has a limit.

| Steps $n$ | $10$ | $100$ | $1000$ | $10\,000$ |
|---|---:|---:|---:|---:|
| Stairs $1+\frac12+\cdots+\frac1n$ | 2.929 | 5.187 | 7.485 | 9.788 |
| Slide $\ln n$ | 2.303 | 4.605 | 6.908 | 9.210 |
| Difference | 0.626 | 0.582 | 0.578 | 0.577 |

In the table the slide stops at $n$, as is usual, although the stairs with $n$ steps reach to $n+1$. So the difference still has the last piece of the slide in it. That piece is less than $\frac1n$ and goes to $0$, and the limit stays the same. It is $0.5772\ldots$, the area of all the corners in the box. It is called **Euler's constant** and is written $\gamma$.

One can do something with it. When will the stairs reach $10$ coins? Then $\ln n$ must be about $10-0.5772$, so $n\approx e^{9.4228}\approx12\,367$. A computer that adds the fractions one by one passes $10$ exactly at step $12\,367$. And for $100$ coins one needs about $1.5\cdot10^{43}$ steps, a number that no computer will ever count to.

![Figure 4. The stairs and the slide both rise without end. The distance between them goes to about 0.577. Each mark below stands for ten times as many steps as the one before.](figs/04-en.svg)

## When the slide goes up again

The cat needs a slide that only goes down. The professor drew one that goes in waves: $\sin^2(\pi x)$. It touches the ground at each whole number and is $1$ high halfway between. The stairs read the height at the whole numbers. They read $0$, and again $0$, and cost nothing at all, while each wave has the area $\frac12$ and the total of the slide is endless. The stairs tell us nothing about the slide here, because between two whole numbers it can go up and come down again.

![Figure 5. A slide in waves. At the whole numbers its height is 0, so the stairs are flat, but the area is endless.](figs/05-en.svg)

It does not matter if the price goes up and down in the beginning. From some step on it must go down. The first steps are a finite sum, and a finite sum never decides whether the whole is finite.

## The road so far

![Figure 6. One picture, two questions. The box with the corners answers both.](figs/06-en.svg)

::: {.verse}
**Both or Neither**

| The stairs go down beside the slide
|     And keep it company.
| If one is finite, stairs or slide,
|     The other has to be.
|
| And if you want to know how much,
|     Count ten steps, then no more:
| The slide will put the final touch
|     To what you had before.
:::

The treasurer signed for the slide. The digger ate the staircase, step by step, from the top, and said that he would soon be full. Then he opened the last drawer of the box, to put the knife away. There was no tool in it. "That one," he said, "is for $e^{-x^2}$." The bill on both sides of $0$ is finite, that is known by comparison. But which number is it, if no tool fits?

## The mathematical secret

> **Integral test.** Let $f$ be continuous, never negative and decreasing on $[1,\infty)$. Then
>
> $$f(k+1)\le\int_k^{k+1}f(x)\,dx\le f(k),$$
>
> and $\sum_{k=1}^\infty f(k)$ converges exactly if $\int_1^\infty f(x)\,dx$ converges.
>
> **The rest.** If both converge, then what is missing after $n$ terms satisfies
>
> $$\int_{n+1}^\infty f(x)\,dx\le\sum_{k=n+1}^\infty f(k)\le\int_n^\infty f(x)\,dx .$$
>
> **The corners.** The difference $\sum_{k=1}^nf(k)-\int_1^nf(x)\,dx$ always has a limit, between $0$ and $f(1)$. For $f(x)=\frac1x$ it is Euler's constant $\gamma\approx0.5772$.

The sign $\sum_{k=1}^\infty f(k)$ means $f(1)+f(2)+f(3)+\cdots$, the limit of the sums that stop. "Decreasing" means here: never going up. The limit of the third rule exists also if the sum and the integral are both endless. Nobody knows today whether $\gamma$ is a fraction of two whole numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Integral test | Stairs beside a slide | Decide about a sum with a tool from the drawer |
| The corners | A cat pushes them into one box | Stairs and slide differ by at most the first step |
| The rest | The slide takes over after ten steps | A good value from few terms |
| $\gamma$ | The filled part of the box for $\frac1x$ | $1+\frac12+\cdots+\frac1n\approx\ln n+0.577$ |
| Decreasing | A slide in waves with its feet on the whole numbers | The condition of the test |

## Think about it

1. Add three terms of $1+\frac1{2^3}+\frac1{3^3}+\cdots$ and catch the whole sum with the two slides.
2. Is $\frac1{2\ln2}+\frac1{3\ln3}+\frac1{4\ln4}+\cdots$ finite? The function $\ln(\ln x)$ has the derivative $\frac1{x\ln x}$.
3. Why must the difference in the table of the neighbour go down from $n$ to $n+1$? Compare $\frac1{n+1}$ with the slide from $n$ to $n+1$.

::: {.answers}
**Answers.** 1. $1+\frac18+\frac1{27}\approx1.162$. The rest lies between $\int_4^\infty\frac{dx}{x^3}=\frac1{32}$ and $\int_3^\infty\frac{dx}{x^3}=\frac1{18}$. So the sum lies between $1.19$ and $1.22$. 2. No. The slide from $2$ to $b$ costs $\ln(\ln b)-\ln(\ln2)$, and this grows without end. But it is slow: at $b=10^{80}$ the first part is only about $5.2$. 3. One more step adds $\frac1{n+1}$ to the stairs. The slide gets the area from $n$ to $n+1$, and this is larger, because the slide is there higher than at its right end. So the difference becomes smaller.
:::

## History notes

**A boy of nineteen settles the twentieth place.** Euler calculated the constant $\gamma$ to 15 places. In 1790 Lorenzo Mascheroni gave 32. In 1809 Johann von Soldner got other digits from the twentieth place on. Who was right? Gauss had a young calculator at hand, F. G. B. Nicolai, who was nineteen years old, and asked him to do it again. Nicolai worked out 40 places and agreed with Soldner. Mascheroni had been right in the first 19 places only.

*Source: J. C. Lagarias, "Euler's constant: Euler's work and modern developments", Bulletin of the American Mathematical Society 50 (2013).*

**A test without a name.** The Scottish mathematician Colin Maclaurin is remembered for the series that carries his name, though he himself gave the credit for it to Taylor. The integral test is an important result of his own, and most books print it without any name. Some call it the Maclaurin-Cauchy test. Maclaurin's book appeared in 1742, almost fifty years before Cauchy was born. The slide between two staircases is still the whole proof of it.

*Source: J. J. O'Connor and E. F. Robertson, "Colin Maclaurin", MacTutor.*
