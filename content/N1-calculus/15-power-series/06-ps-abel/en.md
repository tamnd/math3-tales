---
title: At the Edge of the Light
form: 2
quote: "I paid for the last seat in the row. The light hopped, and my neighbour nodded with it until closing time."
by: "A guest on the white stroke"
---

After closing time two chairs stood on the line in the rope walk. One was under the lamp at mark $0$. The other stood on the right white stroke, at mark $1$, with two legs in the ring and two legs outside it.

On the wicks were the labels $0,1,-\frac12,\frac13,-\frac14,\ldots$. This is the area lamp of $\frac1{1+x}$, for that curve has the lamp $1-x+x^2-\cdots$, and the areas of its shares are $x,-\frac{x^2}2,\frac{x^3}3$ and so on. So inside the ring the height at mark $x$ is the area under $\frac1{1+x}$ from $0$ to $x$. The keeper wished to know what one reads on the stroke itself.

Oliver took the chair at the edge. He put out all wicks and lit them again one after the other. Alice kept a second lamp of the same kind, with all wicks burning, and walked slowly from her chair towards the stroke.

## One sits, one walks

Oliver's point of light hopped. After each wick he read the height, that is the total of all shares so far. At mark $1$ the shares are just the labels. He called his readings $s_0,s_1,s_2,\ldots$. The light went up and down in turn, and each hop was smaller than the one before. As the hops also shrink to $0$, the light comes to rest, as an earlier chapter has shown. Alice did not have to wait. At each of her marks all wicks were burning, and she read one number.

| Oliver, after wick | His total | Alice, at mark | Her height |
|---:|---:|---:|---:|
| 1 | 1.0000 | 0.5 | 0.4055 |
| 2 | 0.5000 | 0.9 | 0.6419 |
| 3 | 0.8333 | 0.99 | 0.6881 |
| 100 | 0.6882 | 0.999 | 0.6926 |

Both seem to go to $0.693\ldots$. But they do two quite different things. Oliver never leaves the edge and never has all wicks. Alice always has all wicks and never reaches the edge. The rope of an earlier tale does not help either: it must be tied inside the ring, and between the rope and the stroke there are always marks about which it says nothing.

![Figure 1. Oliver's light hops at the edge, and Alice walks to it along the curve. Both go to the same height. On the right one sees all that happens at mark 1, one wick after the other.](figs/01-en.svg)

## Her height is made of his totals

It helps to write Alice's height with Oliver's readings. A label is the difference of two totals, $c_n=s_n-s_{n-1}$. The total $s_3$, for example, stands in just two shares. In $c_3x^3$ it comes with a plus and in $c_4x^4$ with a minus. Together these two make

$$s_3x^3-s_3x^4=(1-x)\,x^3\,s_3.$$

It is the same with each total. Only the last total has no partner yet. If we stop after wick $N$, then $s_N$ stands in $c_Nx^N$ and in no later share, so a piece $s_Nx^{N+1}$ is left over. It goes to $0$: the totals stay between two bounds, and $x^{N+1}$ shrinks. So inside the ring, for the marks from $0$ to $1$,

$$f(x)=(1-x)\left(s_0+s_1x+s_2x^2+s_3x^3+\cdots\right).$$

Look at the numbers $1-x$, $(1-x)x$, $(1-x)x^2$ and so on. None is negative, and together they are $(1-x)\cdot\frac1{1-x}=1$. So Alice's height is a mean of all of Oliver's totals, and each total has its weight. At mark $0.5$ the weights are $\frac12,\frac14,\frac18,\ldots$, and the mean begins

$$\tfrac12\cdot0+\tfrac14\cdot1+\tfrac18\cdot0.5+\tfrac1{16}\cdot0.8333+\cdots$$

After six totals this is $0.3951$, on the way to $0.4055$.

![Figure 2. The weights of the totals at mark 0.5 and at mark 0.9. The totals 0 to 9 are blue, the later ones orange. The bars on the right are drawn five times as tall.](figs/02-en.svg)

## The early totals fade

Now let Alice walk on. The first weight is $1-x$, and near the edge that is almost nothing. How much weight have the first ten totals together? Their weights add up to $1-x^{10}$.

| Alice at mark | Weight of the first ten totals | Weight of all later ones |
|---:|---:|---:|
| 0.5 | 99.9 % | 0.1 % |
| 0.9 | 65.1 % | 34.9 % |
| 0.99 | 9.6 % | 90.4 % |
| 0.999 | 1.0 % | 99.0 % |

At mark $0.5$ the first ten say nearly everything. At mark $0.999$ they count for one hundredth, and nearly all the weight lies on the long row of the later ones. But the later ones all stand close to the number at which Oliver's light comes to rest. A mean of numbers that nearly all are close to $s$ is itself close to $s$.

Let us make this exact, first with numbers. The light at the edge misses its goal $s$ by at most the next hop. So from $s_{100}$ on each total is at most $\frac1{100}$ away from $s$. The totals $s_0$ to $s_{99}$ are at most $1$ away. Their weight is

$$1-x^{100}=(1-x)(1+x+\cdots+x^{99})\le100\,(1-x).$$

So Alice's height is wrong by at most

$$100\,(1-x)+\tfrac1{100}.$$

At mark $0.9999$ this is $0.02$, and still nearer to the edge the first part goes to $0$.

The same works for each lamp whose light comes to rest at mark $1$, and for each tolerance. Choose the tolerance. From some number $N$ on, all totals are within half of it. The $N$ totals before are a finite crowd, and one of them is the farthest away, say by $D$. The crowd can disturb the mean by at most $N(1-x)D$, and Alice only has to go near enough to the edge to press this below the other half. So her height goes to $s$. This is **Abel's theorem**. It holds for a ring of any size $R$ too: count the marks in units of $R$, and then label $n$ is $c_nR^n$. And it holds on the left stroke: there the shares of the odd wicks change their sign, and the rest is the same.

![Figure 3. Oliver's totals. The first ones lie far from the goal, but there are only finitely many. All later ones lie in the narrow band.](figs/03-en.svg)

::: {.verse}
**Two Chairs**

| He sits on the stroke and he watches it hop,
|     A bit down, a bit up, half the night.
| She walks to the stroke, and has no need to stop,
|     For around her each wick is alight.
|
| The first of his readings no longer weigh much,
|     The late ones decide, every one.
| And her height, when the stroke is so near she could touch,
|     Is the height where his hopping is done.
:::

## What may now be read on the stroke

Alice's walk is easy to follow, for inside the ring we know the curves. The area under $\frac1{1+x}$ from $0$ to $x$ changes without a jump and goes to the area from $0$ to $1$. So this is the number on Oliver's chair. In the same way one finds three values that were still missing.

| Labels of the lamp | On the stroke | Its value |
|---|---|---|
| $0,1,-\frac12,\frac13,\ldots$ | $1-\frac12+\frac13-\frac14+\cdots$ | $\ln2=0.6931\ldots$ |
| $0,1,0,-\frac13,0,\frac15,\ldots$ | $1-\frac13+\frac15-\frac17+\cdots$ | $\frac\pi4=0.7853\ldots$ |
| $1,\frac12,-\frac18,\frac1{16},\ldots$ | $1+\frac12-\frac18+\frac1{16}-\cdots$ | $\sqrt2=1.4142\ldots$ |

In the first row the number is the area under $\frac1{1+x}$ from $0$ to $1$, and in the second the area under the gentle hill $\frac1{1+x^2}$. That these areas are $\ln2$ and $\frac\pi4$ we take on trust until the next chapter. The third row is for the carpet weaver. From wick $1$ on its shares change sign, and each is smaller than the one before, because the factor $\frac{n-1/2}{n+1}$ is less than $1$. They also shrink to $0$ (this we take on trust), so the light comes to rest, and she may stand at mark $1$ after all.

But one waits long on the stroke. For $\frac\pi4$, a thousand burning wicks give $0.7851$, and only three digits are right.

![Figure 4. Three lamps at their right edge. Each curve runs without a jump to the point that is reached on the stroke.](figs/04-en.svg)

## The point that hops for ever

Then the keeper changed the labels to $1,-1,1,-1,\ldots$. Oliver read $1,0,1,0,1,0$, and the hops did not get smaller. He read on until he yawned. This light never comes to rest.

But Alice walked to the edge as calmly as before. Inside the ring this lamp makes $\frac1{1+x}$, and that goes to $\frac12$. Her mean explains it. The totals $1$ and $0$ take turns, and near the edge neighbours have almost the same weight, so the mean comes out in the middle.

So the theorem goes in one direction only. If the light at the edge comes to rest, the walk leads to the same number. If the walk leads to a number, the light at the edge may still hop for ever. One must first test the sum on the stroke, and only then may one ask the curve for its value.

![Figure 5. Alice's height goes to one half. On the stroke the light hops between 1 and 0 and has no value.](figs/05-en.svg)

## The road so far

![Figure 6. If the totals come to rest, the walk goes to the same number. The way back is closed, and one lamp shows it.](figs/06-en.svg)

It was late, and Alice brought her lamp back and hung it next to the other one. For a moment both burned above mark $0$, and two points of light stood on the wall, one above the other. The keeper looked from one to the other. "People ask me for the sum of two heights," he said, "and that I can do, wick by wick. But today somebody asked for the product."

## The mathematical secret

> **Abel's theorem.** Let $\sum_{n\ge0}c_n$ converge with the sum $s$. Then $f(x)=\sum_{n\ge0}c_nx^n$ converges for $|x|<1$. If $x$ goes to $1$ from below, from inside the ring, then $f(x)$ goes to $s$:
>
> $$\lim_{x\to1^-}f(x)=s.$$
>
> The proof rests on $f(x)-s=(1-x)\sum_{n\ge0}(s_n-s)\,x^n$ with the partial sums $s_n=c_0+\cdots+c_n$, our totals. The converse is false.

The small minus in $x\to1^-$ stands for "from below". Now let the radius be $R$. If the series converges at $R$, use the theorem with the labels $c_nR^n$ and the mark $\frac xR$. If it converges at $-R$, use it with $c_n(-R)^n$ and $-\frac xR$. In both cases the shares are $c_nx^n$ as before. So the sum of a power series is continuous on all marks where it converges, the ends included. The converse would say: if $f(x)$ has a limit for $x\to1^-$, then $\sum c_n$ converges. The labels $1,-1,1,-1,\ldots$ disprove it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two ways to the edge | One sits and lights wicks, one walks with all wicks | See what must be proved |
| Labels as differences | Each total stands in two shares | Turn a sum into a mean |
| The weights $(1-x)x^n$ | Near the edge the early totals fade | Know that only the late ones count |
| Abel's theorem | The walk ends where the light comes to rest | Values such as $\ln2$, $\frac\pi4$, $\sqrt2$ |
| No way back | $1,0,1,0$ and a calm walk to $\frac12$ | First test the sum, then use the curve |

## Think about it

1. The sum $1-\frac14+\frac17-\frac1{10}+\cdots$ comes to rest. Under which curve is it the area from $0$ to $1$?
2. Alice stands at mark $0.99$. What weight have the first $50$ totals together? Find a mark where it is less than $1$ %.
3. Where does the walk to mark $1$ lead for the labels $1,-2,3,-4,\ldots$? And what does one read on the stroke?

::: {.answers}
**Answers.** 1. The lamp has the shares $x,-\frac{x^4}4,\frac{x^7}7,\ldots$, and its slope lamp $1-x^3+x^6-\cdots$ makes $\frac1{1+x^3}$. By Abel's theorem the sum is the area under $\frac1{1+x^3}$ from $0$ to $1$. 2. $1-0.99^{50}$, about $39.5$ %. The weight is at most $50(1-x)$, so mark $0.9999$ is near enough, with at most $0.5$ %. 3. This lamp makes $\frac1{(1+x)^2}$, so the walk leads to $\frac14$. On the stroke one reads nothing: the shares do not even go to $0$.
:::

## History notes

**A letter from Berlin.** On his journey through Europe Niels Henrik Abel stayed in Berlin and became a friend of August Leopold Crelle, who was about to start a journal for mathematics. From there Abel wrote to his teacher Holmboe that his eyes had been opened in the most surprising manner. Apart from the very simplest cases, there was in all of mathematics not a single infinite series whose sum had been rigorously determined. Most of it was valid nevertheless, he added, and he was looking for a reason for that. His limit theorem dates back to 1826.

*Source: "Niels Henrik Abel" and "Alfred Tauber", MacTutor, University of St Andrews.*

**The way back, with a condition.** In 1897 Alfred Tauber published a theorem on infinite series. He showed that one can turn Abel's theorem round if one adds a condition on the labels. His main income came from an insurance company in Vienna, where he was head of mathematics, and only in 1908 did the university give him a position as assistant lecturer. Hardy and Littlewood gave the name Tauberian to theorems of this kind. On 28 June 1942 the Nazis sent him to the camp Theresienstadt, and he was murdered there on 26 July.

*Source: "Alfred Tauber", MacTutor, University of St Andrews.*
