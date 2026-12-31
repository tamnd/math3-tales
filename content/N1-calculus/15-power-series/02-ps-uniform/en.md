---
title: One Step Back from the Edge
form: 2
quote: "I counted eleven hundred wicks for one gentleman. He was only looking for his glasses."
by: "The lamp keeper, from the top of his ladder"
---

There was oil for a hundred wicks in the can, and the lamp has endlessly many. So the lamp keeper had to choose. If he lit too few, a visitor would read a wrong height. If he lit too many, the can would be empty before closing time.

He counts an error as small when it is at most a hair, and a hair, in the rope walk, is $\frac1{1000}$ of a span. How many wicks must burn so that no visitor, wherever he stands in the ring, is wrong by more than a hair?

## What is still missing

It was the first lamp again, with the label $1$ on each wick. Its ring goes from $-1$ to $1$, and at mark $x$ the point of light comes to rest at $\frac1{1-x}$ spans. Suppose $k$ wicks burn, the numbers $0$ to $k-1$. Then the shares from wick $k$ on are missing:

$$x^k+x^{k+1}+x^{k+2}+\cdots=x^k\,(1+x+x^2+\cdots)=\frac{x^k}{1-x}.$$

At mark $0.5$ this is quickly small. After $10$ wicks $\frac1{512}$ of a span is missing, and after $11$ wicks $\frac1{1024}$, which is less than a hair. Alice worked out the same for three more marks.

| Mark | Height at rest | Wicks for an error of at most a hair |
|---:|---:|---:|
| 0.5 | 2 | 11 |
| 0.9 | 10 | 88 |
| 0.95 | 20 | 194 |
| 0.99 | 100 | 1146 |

(The ceiling is at $20$ spans. At the marks after $0.95$ the point would stand above it, so we only calculate it.)

The numbers climb fast, and for two reasons. Near the edge the shares shrink slowly, and there is more height to fill. So each visitor needs his own number of wicks, and the one who stands nearer to the edge needs more.

![Figure 1. The curve of the first lamp and the heights after 5, 11 and 20 wicks. In the middle one cannot tell them apart. Toward the right edge each of them falls behind. At the left end 5 and 11 wicks lie a little too high and 20 wicks a little too low.](figs/01-en.svg)

![Figure 2. How many wicks four visitors need. The last two stand only 0.04 apart.](figs/02-en.svg)

## A bet with two moves

"Then I look for one number that is big enough for everybody," said the keeper. "I bet a pancake that I find it." Oliver took the bet. The rules were short. First the keeper names a number of wicks. Then Oliver goes to a mark inside the ring. If more than a hair is missing there, the pancake is his.

They played it with cold wicks, to save oil. The keeper climbed up his ladder, counted $88$ wicks with his finger and came down. Oliver went to mark $0.95$, and Alice calculated. The keeper climbed up again and counted on. When he was down, Oliver took one small step to the right.

| Round | Wicks | Oliver stands at | Height at rest | Still missing, spans |
|---:|---:|---:|---:|---:|
| 1 | 88 | 0.95 | 20 | 0.22 |
| 2 | 194 | 0.99 | 100 | 14.2 |
| 3 | 1146 | 0.999 | 1000 | 318 |

It got worse with each round, and it cannot get better. Inside the ring each share of this lamp is at most $1$ span. So $88$ wicks bring the point to $88$ spans at most, at any mark. But at mark $\frac{88}{89}$ the point ought to stand at $89$ spans, because $1-\frac{88}{89}$ is $\frac1{89}$. There at least one whole span is missing. In the same way, against $k$ wicks Oliver goes to mark $\frac k{k+1}$, where the point ought to stand at $k+1$. For each number the keeper can name there is such a mark. So no number of wicks is enough for the whole ring.

Then they played the bet in the other order. Oliver had to stand still first, and after that the keeper named his number. Now the keeper won each time: at each single mark the shares have a finite sum, so there is a number of wicks that is enough *there*. So the order matters. "One can read the lamp at each mark" is the second game, and there the number of wicks may depend on the mark. "One number is enough for all marks at once" is the first game, and it asks for more.

![Figure 3. The same bet in two orders. Who moves second can answer.](figs/03-en.svg)

::: {.verse}
**The Order of the Bet**

| You name the wicks, and then I stand
|     Where they are far too few.
| But if my mark is first at hand,
|     The pancake goes to you.
:::

## A rope across the hall

Three pancakes later the keeper fetched the only thing of which a rope walk has enough. He tied one rope across the floor at mark $0.9$ and one at mark $-0.9$. "The visitors stay between the ropes," he said. "Now I name $88$."

Oliver walked up and down between the ropes and found no mark that helped him. What is missing at mark $x$ on the right is $\frac{x^{88}}{1-x}$. If $x$ gets larger, the upper number grows and the lower one shrinks, so the fraction grows. The worst mark is therefore the one at the rope, and there $88$ wicks are enough. On the left, at $-x$, the missing shares have the same sizes, but plus and minus take turns and partly cancel. There the error is even smaller. So one number serves all marks from $-0.9$ to $0.9$.

![Figure 4. A band of one span above and below the curve. With 22 wicks the height stays in the band between the ropes, and it leaves the band soon after the right rope.](figs/04-en.svg)

This has a name. A series **converges uniformly** on an interval if there is, for each allowed error, one number of wicks that is enough for the whole interval, and each larger number is enough too. Between the ropes our series does. On the whole ring it does not.

## One bound with no mark in it

Is that a gift of this one lamp? The sum $\frac1{1-x}$ helped us, and for most lamps nobody knows such a short formula. So the keeper hung up a lamp with other labels, $c_0,c_1,c_2,\ldots$, and a ring that ends at $R$. He tied his ropes at $-r$ and $r$, with $r$ smaller than $R$.

From now on "behind the rope" means the side where the lamp hangs. There each mark is at most as far from the lamp as the rope is. We saw in the first tale what this means: a share $c_nx^n$ has at most the size of the share at the rope, $|c_n|r^n$. Take a visitor at mark $x$, and say that $k$ wicks burn. What he misses is at most

$$|c_k|r^k+|c_{k+1}|r^{k+1}+|c_{k+2}|r^{k+2}+\cdots$$

Look for $x$ in this line. It is not there. The line is a single number, the same for all visitors, and it is made for the worst case. We call it the *bill*. And the bill gets as small as we like when $k$ grows. For the rope lies inside the ring, and there the series converges also with all signs made plus. If the whole of a sum is finite, then what is left after $k$ parts goes to $0$. So behind a rope a power series always converges uniformly.

![Figure 5. The shares of the first lamp from wick 4 on, at the rope and at two marks behind it. Each bar at a mark is at most as high as the bar at the rope.](figs/05-en.svg)

It is a useful bill. It tells the number of wicks before one lights the first, also if the error may be only a millionth of a span.

| Labels | Rope at | Wicks for an error of at most a millionth |
|---|---:|---:|
| $1,1,1,\ldots$ | 0.5 | 21 |
| $1,1,1,\ldots$ | 0.9 | 153 |
| $1,1,\frac1{2!},\frac1{3!},\ldots$ | 1 | 10 |

In the last lamp $3!$ means $1\cdot2\cdot3$, and so on. Its bill after $10$ wicks is $\frac1{10!}+\frac1{11!}+\cdots$. Each part is at most $\frac1{11}$ of the one before it, so together they are at most $\frac1{10!}\cdot\frac{11}{10}$, about $0.0000003$. Ten wicks are enough for all visitors from $-1$ to $1$.

May the rope ever stand at the edge itself? Yes, if the bill there is finite. The lamp with the shares $\frac{x^n}{n^2}$, from wick $1$ on, has $R=1$. At the rope $r=1$ the sizes are $1,\frac14,\frac19,\ldots$, and we know that this sum is finite. So for this lamp one number is enough from $-1$ to $1$, the two edge marks with them.

## Why the curve has no jump

Alice was looking at the wall. While only some wicks burn, the heights are a polynomial, and the curve of a polynomial has no jumps. But the full curve is made by endlessly many wicks. In an earlier chapter the smooth curves $x,x^2,x^3,\ldots$ had a limit with a jump in it: $0$ before mark $1$, and $1$ at mark $1$. Could our curve have a jump too?

Suppose that at some mark behind the rope there were a jump of $1$ span. We light so many wicks that at all marks behind the rope at most $0.1$ of a span is missing. The curve of these wicks has no jump, so quite close to our mark it changes by less than $0.1$. Now step from our mark to a mark close by. The full curve is at most $0.1$ away from the polynomial, the polynomial changes by less than $0.1$, and at the new mark the full curve is again at most $0.1$ away. Together this is less than $0.3$ of a span, and there is no room for a jump of $1$. Instead of $1$ span one can take any smaller height, and then a thinner band. So close marks have close heights, as close as one asks for: behind the rope the full curve is continuous.

![Figure 6. Left, a jump of 1 span does not fit into a band of 0.1 around a curve without jumps. Right, for each mark inside the ring the rope finds a place halfway to the edge.](figs/06-en.svg)

And the marks between the rope and the edge? Take mark $0.98$. We tie the rope at $0.99$, halfway to the edge, and now mark $0.98$ is behind a rope. This can be done for each mark inside the ring, because there is always a halfway. So the curve is continuous on the whole ring, though no single number of wicks serves the whole ring. For a jump one looks at one mark and its neighbours, and one rope is enough for them. About the two edge marks this argument says nothing.

## The road so far

![Figure 7. One number of wicks for all marks: where it exists, and what it gives.](figs/07-en.svg)

::: {.verse}
**The Rope**

| Tie a rope before the edge,
|     One step back will do.
| Count what serves the rope itself:
|     It will serve you too.
|
| Is your mark too near the edge?
|     Halfway there is space.
| Tie the rope between the two,
|     Then you have your place.
:::

That evening the ropes stayed at $-0.9$ and $0.9$, and $88$ wicks burned. The visitors were content. Alice took a long straight lath and tried to hold it against the wall so that it only touched the curve of light, at mark $0.5$. How steep is this curve? Each single wick makes a curve $c_nx^n$, and its slope we know. May one ask the wicks one by one, and add up their answers?

## The mathematical secret

> Let $\sum c_nx^n$ have the radius $R$, and let $0<r<R$. For all $x$ with $|x|\le r$ and all $k$:
>
> $$\left|f(x)-s_k(x)\right|\le\sum_{n\ge k}|c_n|\,r^n$$
>
> The right side does not contain $x$, and it goes to $0$ when $k$ grows. So the series converges uniformly on $[-r,r]$, and the sum $f$ is continuous on the whole ring $(-R,R)$.

$f(x)$ is the full sum and $s_k(x)=c_0+c_1x+\cdots+c_{k-1}x^{k-1}$ is what the first $k$ wicks give. The sign $\sum_{n\ge k}$ adds from wick $k$ on. "Uniformly" means: for each error $\varepsilon>0$ there is one $N$, such that for all $k\ge N$ and all $x$ in the interval the error is at most $\varepsilon$. In $[-r,r]$ the ends are included, in $(-R,R)$ they are not. If $R=\infty$, $r$ may be any number. On $(-R,R)$ itself the convergence need not be uniform. If $\sum|c_n|R^n$ is finite, one may take $r=R$. This is the test of Weierstrass for sums of functions, with the bounds $|c_n|r^n$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| What is missing | The shares of the wicks that do not burn | Know how good a height is |
| Uniform convergence | The keeper names a number first, then Oliver picks a mark | One polynomial for a whole interval |
| Not on the whole ring | Against $k$ wicks Oliver stands at $\frac k{k+1}$ | Do not trust the edge |
| Behind a rope | The worst mark is at the rope | One bill for all marks |
| No jump | A thin band around a curve without jumps | The sum is continuous |
| The rope halfway | Between a mark and the edge there is always room | Reach each mark of the ring |

## Think about it

1. For the first lamp, how many wicks are enough on the marks from $-0.5$ to $0.5$ if $\frac1{50}$ of a span may be missing?
2. We want to know whether the curve of the first lamp has a jump at mark $0.7$. Where can the rope stand? Is $0.7$ itself a good place?
3. Oliver says: "At each mark of the ring the lamp can be read. So let the keeper take the largest number of wicks that any mark needs." What is wrong?

::: {.answers}
**Answers.** 1. The worst mark is $0.5$, where $\frac{0.5^k}{0.5}$ is missing after $k$ wicks. After $6$ wicks this is $\frac1{32}$, after $7$ it is $\frac1{64}$. So $7$ wicks are enough. 2. Anywhere between $0.7$ and $1$, for example at $0.85$. At $0.7$ itself the neighbours on the right would lie between the rope and the edge, and for a jump one must look at both sides. 3. There is no largest number. The marks $\frac12,\frac23,\frac34,\ldots$ need more and more wicks, without a limit.
:::

## History notes

**The man of the lenses.** Philipp Ludwig von Seidel wrote his thesis in 1846 on the best form of the mirrors in telescopes. Six months later he handed in a second one, on analysis. Later he calculated how lenses bend light, and five kinds of error of a lens are known as the Seidel sums. He also introduced the idea of convergence that is not uniform. He was not the only one who came near it: an article on this story has the names Cauchy, Stokes and Seidel in its title, and asks if there was a fourth man. He used probability in astronomy, and he applied it to the question how often certain diseases occur. Problems with his eyes forced him to retire early.

*Source: "Philipp Ludwig von Seidel", and the list of articles in "George Gabriel Stokes", MacTutor, University of St Andrews.*
