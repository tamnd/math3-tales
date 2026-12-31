---
title: The Curve with Five Handles
form: 2
quote: "I pulled at one handle, and the whole curve came along. At home I have a tablecloth that does the same."
by: "Professor Abel, at the machine"
---

The machine that was to cut the hills for the schools arrived in a crate, and Vessolm the model maker unpacked it with a crowbar. It had five handles on the front, at the places $0$, $\frac14$, $\frac12$, $\frac34$ and $1$ of a board one metre long. Each handle could be pushed up and down, and behind them a wire showed the curve that would be cut.

On the lid stood what the machine can do: *Polynomials only.* With five handles these are the curves $a+bx+cx^2+dx^3+ex^4$. More handles could be plugged in, and $n+1$ handles give polynomials of degree at most $n$.

As a first test Vessolm chose no hill, but a valley with a sharp bottom. Its height at the place $x$ is $|x-\frac12|$ metres. Oliver pushed the five handles onto the valley. The wire followed, but not all the way.

| Place $x$ | 0 | 0.25 | 0.5 | 0.75 | 1 |
|---|---:|---:|---:|---:|---:|
| Height of the handle (m) | 0.5 | 0.25 | 0 | 0.25 | 0.5 |
| Height of the wire (m) | 0.5 | 0.277 | 0.188 | 0.277 | 0.5 |

![Figure 1. The valley, the five handles on it, and the wire. Only at the two ends does the wire touch its handles.](figs/01-en.svg)

## A wire that has to go through

"It misses the handles," said Oliver. "That is a fault. A good curve goes through all its handles, and then one only needs enough of them."

Such a curve exists: through five points with different places there is exactly one polynomial of degree at most 4. Oliver worked it out, and it was better than the wire. He worked it out for 11 handles on the valley, then for 17 and 21.

| Handles on the valley | Largest gap, curve through all handles (m) | Largest gap, wire of the machine (m) |
|---:|---:|---:|
| 5 | about 0.074 | 0.188 |
| 11 | about 0.33 | 0.123 |
| 17 | about 5.6 | 0.098 |
| 21 | about 48 | 0.088 |

With 21 handles his curve touches the valley at 21 places, and close to the ends, between two handles, it shoots up to the height of a church tower. It is right at all points where somebody looks, and wild at the places between them. The poor wire, which touches almost nothing, gets better each time.

![Figure 2. Eleven handles. The curve through all of them swings out near the ends, the wire stays calm.](figs/02-en.svg)

Taylor's polynomials (Chapter 9) are no help here. They are made from slopes at one place, and the valley has no slope at its bottom. The museum's second hill has none anywhere (Tale 14.6).

## What the threads do

Behind the front plate Alice found threads. Choose a place, say $x=\frac12$. A thread runs from each handle to the next one, and on each thread sits a bead at the middle. Between the four beads run three new threads, with beads at the middle again. So it goes on until one bead is left, and this bead carries the wire.

![Figure 3. The threads at the place one half. Five handles, four beads, three, two, one.](figs/03-en.svg)

In numbers: $0.5,\ 0.25,\ 0,\ 0.25,\ 0.5$ becomes $0.375,\ 0.125,\ 0.125,\ 0.375$, then $0.25,\ 0.125,\ 0.25$, then $0.1875,\ 0.1875$, and finally $0.1875$. At another place $x$ the beads do not sit in the middle, but at the part $x$ of each thread. For $x=0.3$ they have gone three tenths of the way from the left end of the thread to its right end.

So the height of the wire is an average of the heights of the handles, and each handle has a weight in it. Take the threads backwards. A traveller starts at the last bead and walks towards the handles. At each bead he goes right with the chance $x$ and left with the chance $1-x$, and after 4 steps he reaches a handle. The weight of a handle is his chance to arrive there. At $x=0.3$ the five weights are about $0.24$, $0.41$, $0.26$, $0.08$ and $0.01$. Together they are 1.

The curve that is made in this way is the **Bernstein polynomial** of the valley, of degree at most 4. With $n+1$ handles it has degree at most $n$.

## Why the wire comes close

After $n$ steps with the chance $x$ the traveller has gone right about $nx$ times. So he arrives near the handle at the place $x$, and the more steps, the more sharply he does so. That is the whole secret of the wire: it asks mainly the handles that stand nearby.

![Figure 4. The weights of the handles at the place 0.3, for 5, 17 and 65 handles. Blue handles are less than 0.1 away.](figs/04-en.svg)

How close is close enough? Let a gap be given, and divide it into two halves. We sort the handles into near ones and far ones.

*Near handles.* The board has two ends, and they belong to it. So a hill without a jump has one rope length for the whole board (Chapter 6): two places that are less than this width $d$ apart differ in height by less than half the gap. All handles nearer than $d$ therefore stand almost at the right height, and their average is wrong by less than half the gap.

*Far handles.* They may stand at quite wrong heights, but no more wrong than twice the largest height of the hill, and a largest height exists (Chapter 6). What saves us is that they weigh little. The average of the squared distance between $x$ and the traveller's handle is $\frac{x(1-x)}n$. We take this formula on trust here. It is never more than $\frac1{4n}$. A far handle has a squared distance of at least $d^2$, so the weight of all far handles together is at most

$$\frac1{4nd^2}.$$

With $n$ large enough, this pushes their share below the second half of the gap. And look: in $d$ and in $\frac1{4nd^2}$ there is no $x$. The same $n$ serves all places. That is a common day, and the wires converge **uniformly** to the hill.

We have used nothing about the hill except that it has no jump on a board with both its ends. So each such hill, even the one that is smooth nowhere, has a polynomial as close to it as one likes, at all places at once. This is **Weierstrass's approximation theorem**.

![Figure 5. The hill with no smooth place and two of its wires, with 17 and with 257 handles.](figs/05-en.svg)

## The price, and the edge of the board

The wire is reliable, but it is not fast. For the valley the largest gap is at the bottom: 0.188 metres with $n=4$, then 0.098 with $n=16$, 0.050 with $n=64$ and 0.025 with $n=256$. Four times as many handles halve the gap. For the hill it is worse: with 257 handles there are still about 8 centimetres missing. One millimetre is possible, says the theorem. It does not say that it is cheap, and for a machine one uses thriftier polynomials.

The condition about the ends is needed. Take the height $\frac1x$ on the board from 0 to 1 without the place 0. It has no jump, but it rises beyond every number near 0. A polynomial stays below some height on the whole board. So somewhere the gap between them is more than one metre, whatever polynomial one takes.

What the wire is good at is being led. If the handles may also move sideways, a few of them make a rounded shape, and whoever pulls at one sees the whole curve follow softly. Many drawing programs work like this, and so are the outlines of letters on a screen described, with three or four handles for each piece. Take that on trust, or open a drawing program and look for the handles.

![Figure 6. One arch of a letter, made with four handles. The threads are drawn for one place.](figs/06-en.svg)

::: {.verse}
**The wire**

| It does not touch the pegs it hears,
|     It bends to each a bit.
| The near ones shout into its ears,
|     The far ones talk to it.
|
| And add more pegs, and more again,
|     And it will come as near
| As you have asked, on hill and plain,
|     With one bound, there and here.
:::

## The road so far

![Figure 7. The gap has two parts. The near handles need a hill without a jump and a board with ends, the far handles need many steps.](figs/07-en.svg)

The schools got their hills, with a note about the missing centimetres. Seven boards now hang in Vessolm's workshop. Oliver walked past them and said that from now on he would name a common day for every hill that anybody showed him. "Good," said Alice, and she picked up a pencil. "I choose the hill, you name the day. Do you think I can still find a late place?"

## The mathematical secret

> **Def.** For a function $f$ on $[0,1]$ and $n\ge1$ the **Bernstein polynomial** is $B_nf(x)=\sum_{k=0}^nf\big(\tfrac kn\big)\binom nkx^k(1-x)^{n-k}$.
>
> **Weierstrass's theorem.** If $f$ is continuous on $[a,b]$, then for each $\varepsilon>0$ there is a polynomial $p$ with $|f(x)-p(x)|<\varepsilon$ for all $x\in[a,b]$. On $[0,1]$: $B_nf\to f$ uniformly.
>
> **Reason.** Let $|f|\le M$, and let $\delta$ belong to $\frac\varepsilon2$ in the uniform continuity of $f$. Then for all $x\in[0,1]$
> $$|B_nf(x)-f(x)|\le\underbrace{\frac\varepsilon2}_{\text{near}}+\underbrace{2M\cdot\frac1{4n\delta^2}}_{\text{far}}.$$

$f\big(\frac kn\big)$ is the height of the handle with number $k$, counted from 0. $\binom nk$ counts the ways with $k$ steps to the right, and $\binom nkx^k(1-x)^{n-k}$ is the weight. The weights are not negative and their sum is 1. The Greek letter $\varepsilon$ is the allowed gap, and $\delta$ is the rope length $d$ of the story. For $n>\frac M{\varepsilon\delta^2}$ the right side is less than $\varepsilon$. A board from $a$ to $b$ is first stretched or squeezed to the length 1. The polynomials for different $n$ are different in all their coefficients. They are not the partial sums of one power series.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Through all points is not close | The curve as high as a church tower | Ask about the places between the points |
| Threads and beads | Five, four, three, two, one | Calculate a Bernstein polynomial by averages only |
| Weights | A traveller who goes right with the chance $x$ | See which handles count |
| Near and far | Blue handles and orange handles | Split a gap into two halves |
| Closed board, no jump | $\frac1x$ climbs away at the edge | Know when the theorem holds |

## Think about it

1. Three handles stand on the valley $|x-\frac12|$, at $0$, $\frac12$ and $1$. Find the height of the wire at $x=\frac12$ with the threads.
2. All handles stand at the same height $c$. What does the wire do? And if the handles stand on a straight line?
3. The wires for $n=4,16,64,\ldots$ have a slope everywhere, and they converge uniformly to the valley. Why has the valley none at its bottom, and does this contradict Tale 14.3?

::: {.answers}
**Answers.** 1. $\frac12,0,\frac12$ becomes $\frac14,\frac14$ and then $\frac14$. The wire is $\frac14$ metre high there. 2. All beads have the height $c$, so the wire is level at the height $c$. On a straight line the beads stay on the line too, and the wire is this line. 3. Uniform convergence passes on continuity, and the valley is continuous. It does not pass on slopes (Tale 14.4). There is no contradiction.
:::

## History notes

**Old and young.** Karl Weierstrass published his approximation theorem in 1885, when he was 70 years old. Several others soon found proofs of their own. One of them was Henri Lebesgue, a student of 23 at the École Normale Supérieure in Paris. In 1898 he made it his first paper, and he began with the simplest hill that has a corner, $|x|$. The proof with the traveller is by Sergei Bernstein, from the years 1912 and 1913. He came to it from the theory of chance.

**A curve for the body of a car.** Paul de Casteljau began to work for Citroën on 1 April 1958. In the following winter he wrote an internal report on curves that are led by points, and in March 1959 it was registered at the French patent office. "Instead of drawing the curve that represented an equation, we had to find the equation that defined a form!" he wrote later. The Citroën GS was the first model whose whole body was described by mathematics.

*Source: A. Pinkus, "Weierstrass and approximation theory" (2000); A. Müller on Paul de Casteljau, Computer Aided Geometric Design 113 (2024), 102366.*
