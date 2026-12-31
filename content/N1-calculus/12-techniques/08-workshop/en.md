---
title: The Box Is Packed Again
form: 2
quote: "I have two sides to every story, and they only ever write down one."
by: "A coin, after throw number sixty"
---

The toolbox did not shut any more. So the well digger turned it over on Professor Abel's kitchen table, and out fell everything: sines, roots, a wheel with sand in it, a form with three stamps, half a pot. Before the things went back into their drawers, each was tried once more. You need a candle, a sheet of paper, a knife, ten coins and a pencil.

## The laboratory

### First experiment: a wave out of a candle

Roll a sheet of paper tightly around a candle, two or three times, and fix it with a bit of tape. Now cut through the paper and the candle with one straight cut, but at a slant. (The digger does this with his large knife. Ask somebody who may use one.) What will the edge of the paper look like when you unroll it? Draw your guess first. Most people draw a zigzag.

It is a wave without any corner. If you walk around the candle by the angle $\varphi$, the slanted cut goes up and down like $\sin\varphi$. On the unrolled paper this angle becomes a length, and so you see the curve of the sine. A candle $2.2$ centimetres thick has the rim $2.2\cdot\pi\approx6.9$ centimetres, so one wave is $6.9$ long. If you cut at $45$ degrees, it is $2.2$ high.

![Figure 1. The cut goes around the candle, and the unrolled edge is a wave.](figs/01-en.svg)

Now cut one whole wave out of the paper as a rectangle, $6.9$ long and $2.2$ high, from the lowest to the highest point. The wave divides it into two parts. Turn the upper part by half a circle and lay it on the lower one, moved by half a wave. They are the same! So under the wave lies exactly half of the rectangle, here about $7.6$ square centimetres.

This is a rule from the drawer of the sines. For $\sin^2t$ is such a wave too, between $0$ and $1$, because $\sin^2t=\frac12-\frac12\cos2t$. From $0$ to $\pi$ it fills half of a rectangle with the area $\pi$:

$$\int_0^\pi\sin^2t\,dt=\frac\pi2\approx1.571 .$$

Whoever forgets the formula for the half angle can cut it out of a candle.

### Second experiment: π out of ten coins

Throw ten coins at once and look whether there are exactly five heads. Make a stroke on the paper if it is so. Do this $60$ times. (With four people it takes a quarter of an hour.) How many strokes will there be? Most people say $30$, because five of ten is the middle.

There are about $15$. Ten coins can fall in $2^{10}=1024$ ways, and in $\frac{10!}{5!\cdot5!}=252$ of them there are five heads. The share is $\frac{252}{1024}\approx0.246$. Now take $2n$ coins and put Stirling's formula in for the three factorials. The powers of $n$ and of $e$ cancel, and there remains

$$\frac{(2n)!}{n!\cdot n!\cdot4^n}\approx\frac1{\sqrt{\pi n}} .$$

For $n=5$ this is $0.252$, near to the true share. So if $s$ is the share of your strokes, then $\pi$ is about $\frac1{5s^2}$.

| Strokes in $60$ throws | $13$ | $15$ | $17$ |
|---|---:|---:|---:|
| Share $s$ | 0.217 | 0.250 | 0.283 |
| $\pi$ is about | 4.26 | 3.20 | 2.49 |

![Figure 2. The number of heads with ten coins. The bars follow a bell, and the middle one has the share 0.246.](figs/02-en.svg)

Do not be sad about $4.26$. Chance throws the strokes up and down by three or four, and that is much here. And even with endless patience you would not get $3.14$ from ten coins, but $3.30$, because Stirling's formula is only an approximation. With a hundred coins it would be $3.16$. But there is no circle on the table, and still $\pi$ comes out.

### Third experiment: catch a sum

The treasurer's stairs $1+\frac14+\frac19+\frac1{16}+\cdots$ have no last step. You go down step by step, and at any time you may stop and let the slide do the rest. It gives you two marks. The sum lies between them. *Press the two marks closer together than $\frac1{1000}$.* Guess first how many steps you need. And how many would you need without the slide, until the missing rest is below $\frac1{1000}$?

On a screen there are buttons for one step and for ten steps. When you have reached the goal, choose another price. With $\frac1{k^3}$ it goes faster. With $\frac1k$ something else happens.

::: {.play #caught-sum}
![Figure 3. The first ten steps. The upright strokes are the two marks after each step, the dots are the sums without the slide.](figs/03-en.svg)

On paper: after $n$ steps add $\frac1{n+1}$ for the lower mark and $\frac1n$ for the upper one. After $1$ step the sum is $1$ and the marks are $1.5$ and $2$. After $2$ steps: $1.25$, with $1.5833$ and $1.75$. After $5$ steps: $1.4636$, with $1.6303$ and $1.6636$. After $10$ steps: $1.5498$, with $1.6407$ and $1.6498$. The marks are $\frac1n-\frac1{n+1}=\frac1{n(n+1)}$ apart. For which $n$ is this less than $\frac1{1000}$ for the first time?
:::

It is $32$, because $31\cdot32=992$ and $32\cdot33=1056$. The marks then stand at $1.6445$ and $1.6454$. Without the slide one needs $1000$ steps. And here is a surprise: take the middle between the two marks after $32$ steps. It is $1.64494$, and the true value $\frac{\pi^2}6=1.644934\ldots$ is less than $\frac1{100\,000}$ away.

With $\frac1{k^3}$ the rest lies between $\frac1{2(n+1)^2}$ and $\frac1{2n^2}$, and $10$ steps are enough. With $\frac1k$ there is a sum after each step, but there are no marks. The slide has no price there, and so nothing holds the sum from above.

## Puzzles

Numbers 1, 2 and 6 repeat the tales. Numbers 3, 4 and 5 need one idea. Numbers 7 and 8 are hard.

1. Which tool do you take? Name it first, then find the areas from $0$ to $1$: $x\,e^{x^2}$, $x^2e^x$, $\frac1{4-x^2}$. And from $0$ to $2$: $\sqrt{4-x^2}$. (Tales 1 to 3.)
2. A well costs $\frac1{x\sqrt x}$ coins for a metre, from $1$ on. What does it cost in all? Between which two numbers does $1+\frac1{2\sqrt2}+\frac1{3\sqrt3}+\cdots$ lie? (Tales 4 and 5.)
3. Oliver wants $\int_1^2\frac1x\,dx$ by parts, with the factors $\frac1x$ and $1$. He finds $\int\frac1x\,dx=\frac1x\cdot x+\int\frac1x\,dx$, and so $0=1$. Where is the mistake? (Tale 1.)
4. From $1$ on, $\frac1x$ has no price and $\frac1{x+1}$ has none either. Does the difference $\frac1x-\frac1{x+1}$ have one? (Tales 2 and 4.)
5. Find $\int_{-\infty}^{\infty}e^{2x-x^2}\,dx$. Write the exponent as $1-(x-1)^2$. (Tale 6.)
6. How many digits does $1000!$ have? (Tale 7. For the number of digits you need the logarithm with base $10$.)
7. Find $\int_0^{\pi/2}\frac{\sqrt{\sin x}}{\sqrt{\sin x}+\sqrt{\cos x}}\,dx$. No tool opens this one in a direct way. Walk through the same range from the other end and add.
8. Find $\int_0^\infty\frac x{(1+x)^3}\,dx$. Which piece has $1$ above the line, and which $-1$? (Tales 2 and 4.)

::: {.answers}
**Answers.**

1. The first has its partner: $\frac12e^{x^2}$, so $\frac{e-1}2\approx0.859$. The second goes by parts, twice: $(x^2-2x+2)e^x$, so $e-2\approx0.718$. The third goes into pieces: $\frac14\bigl(\frac1{2-x}+\frac1{2+x}\bigr)$, so $\frac14\ln3\approx0.275$. The fourth takes $x=2\sin t$, or a look at the picture: a quarter of a disc with radius $2$ has the area $\pi$.
2. A tool is $-\frac2{\sqrt x}$, so the well costs $2$ coins. The sum lies above the slide and is larger than it by at most the first step: between $2$ and $3$. (It is about $2.612$.)
3. Two antiderivatives of one function can differ by a constant. So $\int\frac1x\,dx$ on the left and on the right are not the same function, they differ by $1$. With limits all is well: $\bigl[\frac1x\cdot x\bigr]_1^2=1-1=0$.
4. Yes. A tool is $\ln x-\ln(x+1)=\ln\frac x{x+1}$. At $b$ it goes to $\ln1=0$, and at $1$ it is $\ln\frac12$. So the price is $\ln2\approx0.693$. Two bills without an end can have a difference that is finite.
5. It is $e$ times the bell, moved by $1$. Moving does not change an area, so it is $e\sqrt\pi\approx4.818$.
6. Stirling gives $1000\cdot\log_{10}\frac{1000}e+\frac12\log_{10}(2000\pi)\approx2567.6$. So $1000!$ is about $10^{2567.6}$ and has $2568$ digits.
7. Put $\frac\pi2-x$ in place of $x$. Sine and cosine change places, and the area stays the same. The two functions add up to $1$. So twice the area is $\frac\pi2$, and the area is $\frac\pi4\approx0.785$.
8. $\frac x{(1+x)^3}=\frac{(1+x)-1}{(1+x)^3}=\frac1{(1+x)^2}-\frac1{(1+x)^3}$. From $0$ on the first piece costs $1$ and the second $\frac12$. So the answer is $\frac12$.
:::

## The notebook of the chapter

Everything went back into the box, and Alice wrote on the inside of the lid what lies where.

| Tale | When to open it | The tool | Take care |
|---|---|---|---|
| The top drawer | Always first. Look for a partner | The table, read backwards | A number may be put in, a letter may not |
| The glued pot | One polynomial above another | Pieces, with a thumb on the seam | Divide first, and a piece for each power |
| The round lid | $\sqrt{1-x^2}$ or $1+x^2$, and powers of sine and cosine | $x=\sin t$ or $x=\tan t$ | The root of a square is the size |
| The endless well | An end that is open, or a gap | Stop, then let the end go | Each gap has its own limit |
| The stairs | A sum without an end | The slide beside it | Only if the price goes down |
| The bell | $e^{-x^2}$ over the whole line | A hill, in rings and in slices | Not for a part of the line |
| Box fourteen | Powers times $e^{-t}$, and factorials | The machine and its hump | $\sim$ speaks of the quotient |

::: {.verse}
**Before You Dig**

| First open up the topmost drawer.
|     The tool may be on hand.
| If not, then look again before
|     You dig up half the land.
|
| It may break up along a seam,
|     It may be partly round,
| Or endless, like a well in dream,
|     Yet paid for, pound by pound.
|
| And if the last drawer has no key,
|     There's still another way:
| Compare it, turn it round, and see
|     What sand and slices say.
:::

## The next door

The box shut again. The digger lifted it to his shoulder, blew out the candle on his hat for the first time in seven tales, and said that he was expected for lunch.

He had just gone when somebody knocked. It was a messenger from the railway office with a roll of paper. A train had run all night, and every ten minutes somebody had written down its speed. How far had it come? The distance is the area under the speed, that much was known. But there was no curve, there were only points, and between two points nobody had looked.

![Figure 4. The paper of the railway. The speeds are known at some moments only, and the area is wanted.](figs/04-en.svg)

"I need it before twelve," said the messenger. "Close is good enough, but you must tell me how close."

Oliver opened the drawers of his head, one after the other, and found all the tools in them ready for a formula. And if there is no formula at all, and the number is needed before noon?
