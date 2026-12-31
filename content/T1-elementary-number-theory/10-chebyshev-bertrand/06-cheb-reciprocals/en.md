---
title: A Slow Way to Endless
form: 2
quote: "I am told that I grow. I have not noticed anything."
by: "The bowl on the cart"
---

Half a cup from house 2 and a third of a cup from house 3 make five sixths, and with the fifth from house 5 the first cup was already full. Oliver was delighted. His own reading lamp takes four cups, and at this rate, he said, he would be able to read before supper. He sat down on the cart beside the bowl, with a teaspoon.

The rule is simple: house $p$ gives $\frac1p$ of a cup. The second cup was full at house 277. That was the 59th house, and supper was over. Then nothing much seemed to happen any more. The third cup was full at house 5,195,977, and by then 361,139 houses had given something.

![Figure 1. The bowl, and the houses at which each new cup was full.](figs/01-en.svg)

The fourth cup will be full somewhere near stone $2\cdot10^{18}$. If the cart goes on day and night, one stone in a second, it will be there in sixty-three thousand million years. The sun will have stopped shining long before.

::: {.verse}
**The Fourth Cup**

| He sat beside the bowl all day
|     And watched it through the night.
| "Three cups are in. One more," he'd say,
|     "And I can have my light."
|
| A drop came in. He wrote it down.
|     The sun burnt low and red.
| The last lamp went to sleep in town.
|     "It's nearly here," he said.
|
| The mountains crumbled into sand,
|     The sand became a sea.
| He held a teaspoon in his hand,
|     And cups in there were three.
:::

There are two possibilities. Perhaps the fourth cup will be full one day, and a fifth, and a sixth, and the bowl needs a rim without end. Or perhaps there is some level that the oil never reaches, even if the cart goes on for ever. How can one know this, if one cannot wait?

## Small gifts can add up in two ways

The gifts become smaller and smaller, and it is tempting to think that this settles the matter. It does not. Let us look at two other bowls first.

In the first one, not only the houses but all stones from 2 on give something: stone $m$ gives $\frac1m$. Take the stones in blocks. Stone 2 gives a half. The stones 3 and 4 give $\frac13+\frac14$, and this is more than $\frac14+\frac14=\frac12$. The next four stones, 5 to 8, give at least $\frac18$ each, so together at least a half again. The next eight, 9 to 16, do the same. Each block is twice as long as the last one, its gifts are about half as large, and so each block brings at least half a cup. There are endlessly many blocks. This bowl overflows, whatever its size.

![Figure 2. The gifts of the stones 2 to 16. Each block of one colour gives at least half a cup.](figs/02-en.svg)

One can also say how fast it grows. If stone 1 gives its whole cup too, the sum up to stone $x$ is more than $\log x$. (The reason is an area under a curve. It stands after the box at the end of the tale.)

In the second bowl only the square stones 4, 9, 16 and so on give something: $\frac14+\frac19+\frac1{16}+\dots$ Here one compares $\frac1{m^2}$ with something a little larger:

$$\frac1{m^2}<\frac1{m(m-1)}=\frac1{m-1}-\frac1m.$$

Add these up from $m=2$. You get $1-\frac12$, then $\frac12-\frac13$, then $\frac13-\frac14$. Each number that is taken away is given back in the next step. What stays is 1 less something. So this bowl never gets as much as one cup, although nobody ever stops pouring.

So there are two kinds of bowls, and small gifts alone do not say which one we have. The houses stand on fewer stones than all, and on more stones than the squares do. The question is on which side of the border they are.

## The cupboard

What have the houses to do with all the stones? The answer is a piece of furniture. Put the number $\frac1m$ in a cupboard for each $m$ that has only the prime factors 2 and 3. From one row to the next the power of 2 changes, from one column to the next the power of 3.

![Figure 3. The corner of the cupboard of 2 and 3. Each drawer holds one over a number, and no number has two drawers.](figs/03-en.svg)

How much is in the whole cupboard? Endlessly many numbers can add up to something quite small. The first column is $1+\frac12+\frac14+\frac18+\dots$ Take two cakes. Eat one, then half of the other, then half of what is left, and again half of what is left. What is left becomes smaller than any crumb, but you never eat more than the two cakes. So the sum is 2.

The first row is $S=1+\frac13+\frac19+\dots$ After the 1, the same sum comes once more, only three times smaller. So $S=1+\frac S3$. Two thirds of $S$ make 1, and $S=\frac32$.

Each drawer is the number at the beginning of its row, times the number at the top of its column. So the whole content is the product, $2\cdot\frac32=3$. With the house 5 the cupboard gets a depth, and the content is multiplied by $1+\frac15+\frac1{25}+\dots=\frac54$. For each house $p$ the trick is the same: $S=1+\frac Sp$. So the house multiplies the content by

$$1+\frac1p+\frac1{p^2}+\dots=\frac p{p-1}.$$

Now take all houses up to stone $x$. Which numbers have a drawer? All those whose prime factors are at most $x$. In particular each number from 1 to $x$ has one, because its prime factors cannot be larger than itself. And it has only one, because a number can be taken apart into primes in only one way. So the content is the sum of $\frac1m$ over exactly these numbers. No number is forgotten, and none is counted twice. It follows that

$$\prod_{p\le x}\frac p{p-1}\ \ge\ \sum_{m\le x}\frac1m\ >\ \log x.$$

For $x=10$ the product is $2\cdot\frac32\cdot\frac54\cdot\frac76=4.375$. The sum up to $\frac1{10}$ is about 2.93, and $\log10$ is about 2.30.

Leonhard Euler found this way from the stones to the houses. What we know about the first bowl, the one of all stones, now says something about the primes.

## From a product to a sum

The bowl on the cart holds a sum, and the cupboard a product. The logarithm turns the one into the other. For $x=10$ it makes a sum of four numbers out of the product 4.375:

$$\log2+\log\tfrac32+\log\tfrac54+\log\tfrac76\approx1.476.$$

In the bowl there are $\frac12+\frac13+\frac15+\frac17\approx1.176$ cups at this stone. The two sums differ by 0.3. It is the same with each $x$: the house $p$ has the number $\log\frac p{p-1}$, and this is only a little more than its gift $\frac1p$.

$$\log\frac p{p-1}<\frac1{p-1}=\frac1p+\frac1{p(p-1)}.$$

(The first step uses that $\log(1+t)$ is less than $t$, with $t=\frac1{p-1}$. This too is explained after the box.) And what do the little extras $\frac1{p(p-1)}$ make together? We have met them above, in the bowl of the squares. Even with all stones they come to less than 1. So the bowl holds less than one cup below the logarithm of the product.

Now the other side. The product is more than $\log x$. So its logarithm is more than the logarithm of the number $\log x$, and one writes this as $\log\log x$. For $x=10$ it is $\log2.303\approx0.834$. Together:

$$\sum_{p\le x}\frac1p>\log\log x-1.$$

Here is the answer. $\log x$ becomes as large as one likes, and so does its logarithm. There is no level that the oil never reaches. The fourth cup will be full, and the fortieth too.

| Stone $x$ | In the bowl | $\log\log x$ | Difference |
|---:|---:|---:|---:|
| 10 | 1.176 | 0.834 | 0.342 |
| 100 | 1.803 | 1.527 | 0.276 |
| 1,000,000 | 2.887 | 2.626 | 0.262 |

A logarithm is a slow thing, as Alice knew from the road: ten times as far, and it grows by 2.3. A logarithm of a logarithm is so slow that one takes it for a wall. At the stone with a hundred zeros it is 5.44. But the table shows that this slow function is not only a lower bound. It is the real path of the bowl, up to a difference that settles down near 0.2615. (This last fact was proved by Franz Mertens in 1874. We take it from him on trust.)

![Figure 4. The oil in the bowl at the stones 10, 100, 1000 and so on. The first point lies a little above the curve of log log x plus 0.2615, the others almost on it. The bound of the proof is far below.](figs/04-en.svg)

## What the bowl knows about the houses

If there were only finitely many houses, the bowl would stop at some level. It does not stop. So we have found the old theorem of Euclid once more, that the primes never end. But the bowl says more than that. The squares never end either, and still their bowl never gets one full cup. So the houses are far less rare than the squares.

One sees it on the road too.

| Up to stone | Squares | Houses |
|---:|---:|---:|
| 100 | 10 | 25 |
| 10,000 | 100 | 1,229 |
| 1,000,000 | 1,000 | 78,498 |

This is only the first million. But the bowl speaks about the whole road: the houses cannot become as rare as the squares later on and stay so. If they did, the bowl would have to stop.

![Figure 5. Three bowls: all stones, the houses, the squares. The dashed walls go up for ever.](figs/05-en.svg)

## The road so far

![Figure 6. From the bowl of all stones to the bowl of the houses.](figs/06-en.svg)

Tullakarr gave Oliver a full can, so that he could read. In return he read this to her:

::: {.verse}
**As Slow as Treacle**

| If every stone would give its part,
|     The oil would overflow.
| If only squares would pour their part,
|     The level would stay low.
|
| The houses fill a cupboard. Look,
|     Each number has its place.
| Not one is missing from the book,
|     And none has double space.
|
| So what the houses pour must grow,
|     However thin the stream.
| It's log of log, and that's as slow
|     As treacle in a dream.
|
| No mark is safe upon the wall,
|     The oil will climb that high.
| But if you wait to see them all,
|     Your teapot will run dry.
:::

While he was reading, Alice looked out at both sides of the road. The first house, 2, stands in the middle of the way, and the cart has to go around it. All other houses have odd numbers. Those on the left leave 1 when one divides them by 4: 5, 13, 17, 29. Those on the right leave 3: 3, 7, 11, 19. Together they never end, and the bowl never stops. But what if one side ran out somewhere, and only the other went on?

## The mathematical secret

> **The sum over all numbers:** $\displaystyle\sum_{m\le x}\frac1m>\log x$, so it has no upper bound.
>
> **The product of Euler:** $\displaystyle\prod_{p\le x}\Bigl(1-\frac1p\Bigr)^{-1}\ge\sum_{m\le x}\frac1m$, since each $m\le x$ is a product of primes in exactly one way.
>
> **The sum over the primes:** for $x\ge2$, $\ \displaystyle\sum_{p\le x}\frac1p>\log\log x-1$.
>
> So $\displaystyle\sum_p\frac1p$ diverges, while $\displaystyle\sum_{m\ge2}\frac1{m^2}$ converges and is less than 1.

How to read the signs: a sum diverges if it passes each bound, or more exactly if it does not settle down at a number. It converges if it does settle down. The factor $(1-\frac1p)^{-1}$ is the same as $\frac p{p-1}$. Euler's product with all primes at once does not exist here, since both sides would be infinite. This is why we stop at $x$ on both sides.

Why is $\sum\frac1m$ larger than $\log x$? The number $\log x$ is the area under the curve $\frac1t$ between $1$ and $x$. From $m$ to $m+1$ the curve is never higher than $\frac1m$, so a bar of height $\frac1m$ and width 1 covers it there. The bars for all $m\le x$ cover the whole area. For the same reason $\log(1+t)<t$: from 1 to $1+t$ the curve is lower than 1, except at its first point.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\sum\frac1m$ diverges | Blocks that bring half a cup each | See that small gifts can have no upper end |
| $\sum\frac1{m^2}$ converges | What is taken away is given back in the next step | See that endless pouring can stay below one cup |
| Product of Euler | A cupboard with one drawer for each number | Join the primes to all numbers |
| $\sum\frac1p>\log\log x-1$ | The fourth cup | Measure how thick the primes stand |

## Think about it

1. What would happen in the cupboard if some number could be taken apart into primes in two ways, and what if it could not be taken apart at all?
2. Oliver says: "The gifts go to zero, so the bowl must stop." Which bowl shows that he is wrong?
3. If one leaves out all houses up to 1,000, does the bowl still have no upper end?

::: {.answers}
**Answers.** 1. With two ways it would have two drawers. The content would be larger than the sum over the numbers, but the estimate from below would still be right. With no way at all it would have no drawer. Then the content could be too small, and the proof would fall. 2. The bowl of all stones. Its gifts $\frac1m$ go to zero, and each block still brings half a cup. 3. Yes. The houses up to 1,000 give some fixed amount, a little over two cups. If one takes away a fixed amount from something without bound, it is still without bound.
:::

## History notes

**Infinitely great, and infinitely less.** In a paper of 1737, Leonhard Euler wrote the sum over all numbers as a product over the primes, and the last theorem of the paper is about our bowl. The sum of the reciprocals of the primes, he says, "is infinitely great but is infinitely times less than the sum of the harmonic series", and it is "as the logarithm of the sum of the latter". The harmonic series is the bowl of all stones. Euler treated infinite things more boldly than one does today. But his last sentence says exactly what our table shows, a logarithm of a logarithm.

*Source: L. Euler, "Variae observationes circa series infinitas" (E72), Theorem 19, translation in the Euler Archive.*

**When is the fourth cup full?** The Online Encyclopedia of Integer Sequences has the answer. It takes 43,922,730,588,128,390 houses, and the entry says that Tomás Oliveira e Silva found this number in 2005. The third cup had needed 361,139. For the fifth cup one would have to go to a stone with about fifty digits, and the bound of our proof promises less than four cups even there.

*Source: The Online Encyclopedia of Integer Sequences, sequence A046024.*
