---
title: There and Back
form: 2
quote: "I lead out and I lead home. I have never understood why people pay me only for the first."
by: "A ball of string, in the pocket of a mapmaker"
---

In the mist a voice comes from everywhere, and so Alice had already run to meet Oliver three times, each time in another direction.

Then she did what one should do first, and held on to something certain. A measuring cord leads from the iron pole to the rock on which the hat had been. She went along it until she could put her hand on the chalk: $0.75$ and $1$. This rock lies $1$ to the east and $\frac12$ to the north of the pole, in hundreds of paces. Somewhere out there sat Oliver, beside a small stone with the numbers $0.8$ and $1.1$, and was saving his voice.

"They are almost the same numbers as here," Alice called to Professor Abel, who stood at the pole. "But I cannot walk along a number." Two numbers under her hand, two numbers out of the mist. How does one make steps of them?

## Five paces

Alice had something better than her ears. In the first tale of this chapter she had written down the table of the four slopes at this rock. Whoever goes a small step from here, $h$ to the east and $k$ to the north, changes the first number by about $2h-k$ and the second by about $h+2k$. That is the way from steps to numbers. Now she needed the way from numbers to steps.

The numbers were to change by $0.8-0.75=0.05$ and by $1.1-1=0.1$. So $h$ and $k$ must fulfil two equations:

$$2h-k=0.05,\qquad h+2k=0.1.$$

Twice the first line and once the second give $5h=0.2$, and with that $h=0.04$ and $k=0.03$. In the measure of the moor this is $4$ paces to the east and $3$ paces to the north, or $5$ paces straight ahead.

![Figure 1. Left: the step that Alice looks for, in paces from the hat rock. Right: the change of the two numbers, which she knows. The table of slopes leads from left to right, and she uses it from right to left.](figs/01-en.svg)

She went four paces and three paces, put out her hand, and had hold of a scarf. Oliver was inside it.

Alice was glad, and Sevlumma the mapmaker was not. She wanted to enter the small stone in her map, and she did the sum for the spot which the table had named, $(1.04,\ 0.53)$:

$$1.04^2-0.53^2=0.8007,\qquad 2\cdot1.04\cdot0.53=1.1024.$$

But the stone says $0.8$ and $1.1$, and Sevlumma does not round. So the stone does not stand exactly there. Alice had thought that a table which can be turned round leads exactly to the goal. But it belongs to the hat rock, and with each pace away from the rock the true slopes become a little different from those in the table.

## Do it again

At the new spot the numbers still have to change by $0.8-0.8007=-0.0007$ and $1.1-1.1024=-0.0024$. The table of the hat rock turns this into a step of $-0.00076$ to the east and $-0.00082$ to the north, about a tenth of a pace. It leads to $(1.03924,\ 0.52918)$, and there the numbers are right to three decimals. This can be repeated as often as Sevlumma wishes. Her map now has the stone at $(1.0393,\ 0.5292)$.

So here is the rule "look and go there" for which the last tale ended with a question. Stand at a place. Read its numbers. Compare them with the numbers that you want. Turn the difference into a step, always with the same table. Go. Somebody who already stands at the right place reads a difference of $0$ and is not sent away. The goal is a fixed point of the rule.

To see the rule at work one needs a stone that is farther away. Sevlumma named one with the numbers $0.5$ and $1.5$, and Alice stayed in the hut and only calculated:

| Step | Place | Its numbers | Still to go, in paces |
|---|---|---|---|
| 0 | $(1,\ 0.5)$ | $0.75$ and $1$ | about $23.6$ |
| 1 | $(1,\ 0.75)$ | $0.4375$ and $1.5$ | about $2.5$ |
| 2 | $(1.025,\ 0.7375)$ | $0.5067$ and $1.5119$ | about $0.54$ |
| 3 | $(1.0199,\ 0.7341)$ | $0.5014$ and $1.4975$ | about $0.11$ |
| 4 | $(1.0199,\ 0.7354)$ | $0.4994$ and $1.5000$ | about $0.02$ |

![Figure 2. Left, on the moor: the steps from the hat rock to the stone at (1.0201, 0.7352), inside a disc of 56 paces. Right, the same with the numbers: they start at 0.75 and 1 and come to 0.5 and 1.5.](figs/02-en.svg)

The last column needs the goal, which we can calculate here as in the first tale. Alice did not need it. She could see from the third column that she was coming near.

## How far does one table reach?

Will this always go so well? The last tale has shown what we have to ask. Does the rule bring any two places nearer to each other by a fixed factor, and does it keep everybody in the house?

Two people stand a small step apart and both follow the rule. If the table fitted exactly where they stand, they would meet at once. So what is left between them comes only from the error of the table.

Take the place $(1+h,\ \frac12+k)$, at the distance $u=\sqrt{h^2+k^2}$ from the hat rock. Its slopes are $2x$, $-2y$, $2y$, $2x$. Take away the slopes $2,-1,1,2$ of the hat rock, and the error remains:

$$\begin{pmatrix}2h&-2k\\2k&2h\end{pmatrix}.$$

A step of $s$ to the east and $t$ to the north gives by this table the numbers $2hs-2kt$ and $2ks+2ht$. Their squares have the sum $4(h^2+k^2)(s^2+t^2)$, so the error is $2u$ times as long as the step. The rule then turns it into paces. The table of the hat rock makes each length $\sqrt5$ times as large, because $(2s-t)^2+(s+2t)^2=5(s^2+t^2)$, and turned round it divides by $\sqrt5$. So the rule multiplies the small distance of the two people by $\frac{2u}{\sqrt5}$. By Chapter 5 this holds also for larger distances, as an upper bound, if both stay within $u$ of the hat rock:

| Distance from the hat rock, in paces | $5$ | $25$ | $56$ | $112$ |
|---|---|---|---|---|
| Factor of the rule | $0.04$ | $0.22$ | $0.50$ | $1$ |

At the hat rock itself the factor is $0$, because there the table fits exactly. At $112$ paces it has grown to $1$, and $112$ paces away is the pole, where the determinant is $0$ and the twins come together.

![Figure 3. The factor of the rule grows with the distance from the hat rock. At 56 paces it is one half, at 112 paces it is 1.](figs/03-en.svg)

Draw a disc of $56$ paces round the hat rock. Within it each step at least halves the mistake. By the test of the last tale nobody leaves the disc if the centre itself is moved by at most half the radius, $28$ paces. The length of the first step is that of the change of the numbers, divided by $\sqrt5$. So the rule works for all numbers that are at most $0.625$ away from $0.75$ and $1$. This is the large disc on the right in Figure 2. For each pair of numbers in it there is exactly one place within $56$ paces, and we have a way to it.

Oliver asked what happens if somebody shouts from beside the snail. His rock on the other side of the pole also has the numbers $0.75$ and $1$. The rule then leads to the twin on Alice's side, because it knows only the numbers. "Near this rock" belongs to the promise.

## Any rule, any rock

We have used very little of what is special about Sevlumma's numbers. Take any rule that makes $n$ numbers out of $n$ numbers, and a place where the determinant of the table of slopes is not $0$. There the table can be turned round, and the same rule "look, compare, go" can be written down. At the place itself its factor is $0$. If the slopes change continuously, then the factor is still at most $\frac12$ in some disc, perhaps a small one. Then the contraction principle does the rest: each list of numbers near the old one belongs to exactly one place near the old place.

This is the **inverse function theorem**, and here is the reason which the first tale owed us.

The theorem also tells the slopes of the way back. First forwards and then back changes nothing, so by the chain rule of Chapter 5 the two tables, multiplied, give the table $I$ that changes nothing. At the hat rock the way back has the table

$$\frac15\begin{pmatrix}2&1\\-1&2\end{pmatrix}.$$

But does the way back have slopes at all? It does, and here we take this on trust. The handbook that goes with these tales has the proof.

## Two ways to lose the way

**The determinant is $0$.** At the pole the table has only zeros. Any two opposite places, as near to the pole as one likes, have the same numbers, and there is no way back.

**The slopes jump about.** Here a single number is enough. Take the function with $f(0)=0$ and otherwise

$$f(x)=x+2x^2\sin\frac1x.$$

At $0$ it has the slope $1$, for the second part is at most $2x^2$, and that is tiny compared with $x$. One would think that it climbs there. But away from $0$ its slope is

$$f'(x)=1+4x\sin\frac1x-2\cos\frac1x.$$

At $x=\frac1{2\pi}$, $\frac1{4\pi}$, $\frac1{6\pi}$ and so on the sine is $0$ and the cosine is $1$, so the slope is $-1$. In between, at $\frac1{3\pi}$, $\frac1{5\pi}$ and so on, the cosine is $-1$ and the slope is $3$. However near to $0$ one looks, the curve climbs and falls and climbs, and takes the same heights several times. There is no way back on any piece round $0$. The slope at $0$ is there and is not $0$, but it says nothing about its neighbours.

![Figure 4. The curve x + 2x² sin(1/x) near 0, and on the right the piece in the small square, forty times as large. There too it climbs and falls. The dashed level on the left meets the curve three times.](figs/04-en.svg)

## The straight photograph

A camera with a wide lens bends straight lines, most of all near the edge. The maker of the lens knows the rule one way: a point that should be at the distance $u$ from the middle arrives, let us say, at $u-\frac{u^3}{10}$. Whoever wants to repair the picture needs the way back. In the picture there is a point at $0.9$. Where does it belong?

Programs for this work can do what Alice did. They begin with $0.9$, look where the lens would send this, and add what is missing. This time the table for the way back is simply the number $1$, the slope in the middle turned round:

| Step | Guess $u$ | The lens sends it to | Missing |
|---|---|---|---|
| 0 | $0.9$ | $0.8271$ | $0.0729$ |
| 1 | $0.9729$ | $0.8808$ | $0.0192$ |
| 2 | $0.9921$ | $0.8944$ | $0.0056$ |
| 3 | $0.9976$ | $0.8983$ | $0.0017$ |

The guesses go to $1$, and indeed $1-\frac1{10}=0.9$.

![Figure 5. Left: what the lens makes of a square grid. Right: the grid, calculated back point by point with the same few steps.](figs/05-en.svg)

## The road so far

![Figure 6. The rule that leads back from the numbers to the place.](figs/06-en.svg)

::: {.verse}
**With One Table**

| I know the numbers where I stand,
| I know the ones you call.
| I turn the difference in my hand
| to paces, and that's all.
|
| I walk and look. There still may be
| a little left to do.
| The same old table carries me
| a little nearer you.
|
| But do not call from far away
| and trust the table then.
| Out there the slopes have gone astray:
| I'd lose you once again.
:::

In the evening the mist sank into the valley, and for the first time that day one could see far. Sevlumma stood in front of the hut and followed one of her height lines with her pencil in the air: the line of $1400$ metres, which runs round the summit. Somebody who walks along it has only one number to obey, and not two. For each step to the east there should then be a step to the north that keeps the height. Does one look at one place tell how large it is?

## The mathematical secret

> **Inverse function theorem:** let $\mathbf f\colon U\to\mathbb R^n$ be of class $C^1$ on an open set $U\subseteq\mathbb R^n$, and let $D\mathbf f(\mathbf a)$ be invertible. Then there are open sets $V$ with $\mathbf a$ in it and $W$ with $\mathbf f(\mathbf a)$ in it, such that $\mathbf f$ maps $V$ one to one onto $W$, and the inverse $\mathbf g\colon W\to V$ is of class $C^1$.
>
> **Slopes of the way back:** $D\mathbf g(\mathbf y)=D\mathbf f(\mathbf g(\mathbf y))^{-1}$ for all $\mathbf y$ in $W$.
>
> **The rule:** with $A=D\mathbf f(\mathbf a)$, a solution of $\mathbf f(\mathbf x)=\mathbf y$ is a fixed point of $\boldsymbol\varphi(\mathbf x)=\mathbf x+A^{-1}(\mathbf y-\mathbf f(\mathbf x))$.
>
> **How far it reaches:** if $\lVert A^{-1}\rVert\,\lVert D\mathbf f(\mathbf x)-A\rVert\le\frac12$ on the closed ball round $\mathbf a$ with the radius $r$, then the rule finds the solution for each $\mathbf y$ with $\lVert A^{-1}(\mathbf y-\mathbf f(\mathbf a))\rVert<\frac r2$.

"Of class $C^1$" means that all partial derivatives are there and are continuous. Open means that round each point of the set there is still a small ball inside the set. $A^{-1}$ is the inverse matrix, the table turned round. The matrix of slopes of $\boldsymbol\varphi$ is $I-A^{-1}D\mathbf f(\mathbf x)=A^{-1}(A-D\mathbf f(\mathbf x))$, and the product of norms in the last line bounds its norm. If $\mathbf f$ has continuous derivatives of higher orders too, then so has $\mathbf g$, up to the same order.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Turn the table round | The scarf, five paces away | To make steps of a difference of numbers |
| Repeat with the same table | Stand, read, compare, go | To halve the mistake, or better, with each step |
| Inverse function theorem | One table on one rock | To know that there is exactly one place near here |
| Radius $r$ | The disc of 56 paces | To say how near is "near" |
| $D\mathbf g=(D\mathbf f)^{-1}$ | There and back changes nothing | To find the slopes of a way back for which one has no formula |
| $x+2x^2\sin\frac1x$ | A curve that trembles down to $0$ | To see why the slopes must change continuously |

## Think about it

1. Somebody makes the numbers $x+y^2$ and $y+x^2$ out of $(x,y)$. What is the table of slopes at $(0,0)$, and about where do the numbers $0.01$ and $0.02$ belong? Make one more step with the rule.
2. Alice sits at the hat rock and hears the numbers $0.95$ and $1.4$. Where does the first step send her? Is this call inside the disc in which the rule surely works?
3. Oliver wants to solve $x+\frac12\sin x=1$. How many solutions does this equation have? Look at the slope of the left side.

::: {.answers}
**Answers.** 1. The table is $I$, so the first guess is $(0.01,\ 0.02)$. There the numbers are $0.0104$ and $0.0201$. The second guess is $(0.0096,\ 0.0199)$. 2. The numbers change by $0.2$ and $0.4$, so $h=0.16$ and $k=0.12$, and the first step is $20$ paces long. The change is $\sqrt{0.2}\approx0.447$ long, less than $0.625$, so the call is inside. 3. Only one. The slope is $1+\frac12\cos x$, and it lies between $\frac12$ and $\frac32$. So the left side climbs all the way from the lowest values to the highest and takes the value $1$ once.
:::

## History notes

**Two sheets instead of two answers.** Numbers that belong to two places, like the chalk on the moor, were a nuisance for a long time. Bernhard Riemann treated them in his doctoral thesis, which Gauss supervised and which he handed in at Göttingen in 1851. Nowadays one speaks of Riemann surfaces. For Sevlumma's numbers such a surface has two sheets that lie above each other and hang together at the pole. On it each place has its own point, so there is one way back for the whole surface. Only at the point of the pole it has no slopes. Let the two numbers run once round the point $(0,0)$: one comes to the other sheet, and with it to the twin.

*Source: J. J. O'Connor and E. F. Robertson, "Georg Friedrich Bernhard Riemann", MacTutor.*

**A simple series beside a hard one.** In 1936 Leonid Kantorovich wrote about the method of successive approximations, with which one proves that equations have solutions. He remarked that the proofs always lean on one thing: beside the difficult equation one puts a simple one that can be solved and whose steps are at least as long. We have done so as well. We do not know how long each of Alice's steps is, but none is longer than half of the one before. So her whole way is at most the first step times $1+\frac12+\frac14+\frac18+\cdots=2$.

*Source: J. J. O'Connor and E. F. Robertson, "Leonid Vitalyevich Kantorovich", MacTutor.*
