---
title: How Far Does It Shine?
form: 2
quote: "I sat exactly at the edge. My left half has read the whole newspaper."
by: "A visitor of the rope walk, who wants half of his money back"
---

The old rope walk by the river is so long and so dark that a man who loses his hat at one end buys a new one before he reaches the other. No ropes are made there now. One lamp hangs in the middle, and a lamp keeper lives below it with a bucket of white paint.

He needed the paint for two strokes. Along the floor runs a line with marks. Mark $0$ is under the lamp, one step is $0.1$, and the marks to the left have a minus. On the right he wanted a white stroke where the light ends, and one more on the left. But where does the light of this lamp end, and is it as far to the left as to the right?

## A lamp with endlessly many wicks

It is no common lamp. It has a wick $0$, a wick $1$, a wick $2$, and no last wick. It does not make the hall bright either. It throws one point of light on the wall behind each mark, and all that a visitor can read is how high his point stands. Heights are counted in spans, a span being a hand with its fingers stretched.

On each wick hangs a label with a number, $c_0,c_1,c_2,\ldots$, and it says how strong the wick is. At mark $x$ the wick $n$ takes its label and multiplies it by $x$, and does this $n$ times. So it moves the point by $c_nx^n$ spans, up for a plus and down for a minus. We call this the *share* of wick $n$. All wicks together make

$$c_0+c_1x+c_2x^2+c_3x^3+\cdots$$

This is a **power series**, a polynomial without a last term. It needs only adding and multiplying, and it can make curves that no polynomial can make. ($x^0$ is $1$ here, also for $x=0$: wick $0$ does the same everywhere.)

On the lamp of the keeper each label is $1$. Alice went to mark $0.5$. There the shares are $1,\frac12,\frac14,\frac18,\ldots$, and her point climbed by less and less and came to rest at $2$ spans.

![Figure 1. The wall behind Alice, who stands at mark 0.5. Each wick lifts the point by half as much as the wick before, and the point comes to rest at 2 spans.](figs/01-en.svg)

If the running heights go to one number, we say that one can read the lamp at this mark. The series converges there. If they go to no number, there is nothing to read, and the keeper calls such a mark dark, also when the point flies away upwards.

## Oliver and the ceiling

Oliver took a notebook and tried five marks, one after the other. The keeper lit the wicks and called out how many were burning.

| Wicks that burn | Mark 0.5 | Mark 0.9 | Mark 1 | Mark 1.1 | Mark −1 |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.00 | 1.00 | 1 | 1.00 | 1 |
| 2 | 1.50 | 1.90 | 2 | 2.10 | 0 |
| 3 | 1.75 | 2.71 | 3 | 3.31 | 1 |
| 6 | 1.97 | 4.69 | 6 | 7.72 | 0 |
| 11 | 2.00 | 6.86 | 11 | 18.53 | 1 |
| 21 | 2.00 | 8.91 | 21 | 64.00 | 1 |

At mark $0.9$ one must be patient, but the point comes to rest, at $10$ spans. At mark $1$ each wick lifts it by one whole span, and it never rests. At mark $1.1$ each wick does more than the wick before. The ceiling of the rope walk is $20$ spans high, and the twelfth burning wick sent the point through it.

At mark $-1$ the shares are $1,-1,1,-1,\ldots$. The point hops between $1$ and $0$ and goes to neither. So this lamp can be read between $-1$ and $1$, and at the marks $-1$ and $1$ themselves it cannot. This is the geometric series, with the sum $\frac1{1-x}$.

![Figure 2. The running height at four marks. At 0.5 and 0.9 it goes to a number. At 1.1 it leaves through the ceiling, and at −1 it hops.](figs/02-en.svg)

::: {.verse}
**At Mark One Point One**

| It started at one and it climbed up to three,
|     It hurried past seven and ten,
| It went through the roof, and as far as I see
|     It will not come down here again.
:::

## Nearer is safer

The keeper dipped his brush, and stopped. "How do I know," he said, "that there is no dark mark somewhere in the middle?"

It cannot happen, and one needs no list of the labels to see it. Suppose we know only this: at mark $2$ some lamp can be read. Then its shares there go to $0$, for a sum that comes to rest must stop moving. So there is a largest share. Let the shares at mark $2$ be, for example, $6,-3,2,-\frac32,\frac65,\ldots$. None of them is longer than $6$ spans.

Now go to mark $1$, half as far from the lamp. Wick $n$ is multiplied by the mark $n$ times, and each time by one half of what it was. So its share is $\frac1{2^n}$ of the share at mark $2$, and it is at most

$$6,\quad\frac62,\quad\frac64,\quad\frac68,\quad\ldots,\quad\frac6{2^n},\quad\ldots$$

All these bounds together are $12$. Now put the shares with a plus on one heap and the shares with a minus on another. Each heap only grows, and neither can pass $12$, so each comes to rest, and the point comes to rest too. One can read the lamp at mark $1$. The same holds at mark $-1$, for there the shares have the same sizes. At mark $1.8$ or $-1.8$ each factor is $0.9$ of what it was, the bounds are $6\cdot0.9^n$, and their total is $60$.

![Figure 3. The shares of one lamp. At mark 2 they get smaller slowly. At mark 1 none is larger than its bound 6, 3, 3/2, 3/4, and so on.](figs/03-en.svg)

So a lamp that can be read at one mark can be read at each mark that lies nearer, to the right and to the left. And if a mark is dark, each mark farther away is dark too, for otherwise the dark one would lie nearer than a readable one. About mark $-2$ we learn nothing, because it is not nearer than $2$. In our example it is dark: there the shares are $6,3,2,\frac32,\ldots$, all with a plus. This is $6$ times $1+\frac12+\frac13+\frac14+\cdots$. In that sum $\frac13+\frac14$ is more than $\frac12$, the next four shares are together more than $\frac12$, the next eight again, and so it passes each number.

Now walk away from the lamp. Where it has become dark once, it stays dark, so the light ends only once. Each lamp has therefore one distance $R$, the same on both sides: nearer than $R$ one can read, farther than $R$ all is dark. It is called the **radius of convergence**. The keeper calls the readable part his ring of light. On our line it is the piece from $-R$ to $R$, and its edge is just these two marks.

A lamp can also hang above another mark. Above mark $2$ a wick counts the distance $x-2$ from there, and the series is $c_0+c_1(x-2)+c_2(x-2)^2+\cdots$. With $R=3$ it can be read between $-1$ and $5$.

## Asking one share about the last

How does one find $R$ without walking? Compare each share with the share before it. Take the labels $\frac n{2^n}$. From wick $n$ to wick $n+1$ the share changes by the factor

$$\frac{n+1}{2^{n+1}}\cdot\frac{2^n}{n}\cdot|x|=\frac{n+1}{2n}\cdot|x|,$$

and for large $n$ this is nearly $\frac{|x|}2$. If $|x|$ is less than $2$, the shares shrink in the end by a factor below $1$, and the sum converges. If $|x|$ is greater than $2$, they grow. So $R=2$. This is the ratio test for sums. In the table $n!$ is the product $1\cdot2\cdot3\cdots n$, so $4!$ is $24$.

| Labels | Factor from share to share, for late wicks | R |
|---|---|---|
| $1,1,1,1,\ldots$ | $\lvert x\rvert$ | $1$ |
| $\frac n{2^n}$ | goes to $\frac12\lvert x\rvert$ | $2$ |
| $\frac1{n!}$ | $\frac1{n+1}\lvert x\rvert$, goes to $0$ | no end: all marks |
| $n!$ | $(n+1)\lvert x\rvert$, grows without a limit | $0$: only mark $0$ |
| $1,0,2,0,4,0,8,\ldots$ | $2x^2$, from one burning wick to the next | $\frac1{\sqrt2}$, about $0.707$ |

In the last lamp every second wick is out, and a label cannot be divided by a zero. There one compares only the wicks that burn. If the labels jump about still more wildly, the ratio may give no answer at all. Then one takes the roots $\sqrt[n]{|c_n|}$. In the last lamp they are $0$ and $\sqrt2$ in turn. The zeros belong to the wicks that are out. The root $\sqrt2$ says that a burning wick has a share of the size $(\sqrt2\,|x|)^n$, and this goes to $0$ only if $|x|$ is less than $\frac1{\sqrt2}$. So the largest root counts, and $R$ is one divided by it. The formula for all lamps stands in the secret below.

## The two strokes

The keeper painted his strokes at $-1$ and $1$. "And the strokes themselves?" asked Alice. "Are they in the light?" This the number $R$ does not say. Here are four lamps with $R=1$, and no two of them do the same at the edge.

| Shares, from wick 1 on | At mark −1 | At mark 1 |
|---|---|---|
| $x^n$ | dark, it hops | dark, it grows |
| $\frac{x^n}n$ | can be read | dark, it grows slowly |
| $\frac{(-1)^{n+1}x^n}n$ | dark | can be read |
| $\frac{x^n}{n^2}$ | can be read | can be read |

We know already that $1+\frac12+\frac13+\cdots$ passes each number. With $\frac1n$ and changing signs the point swings up and down, each time by less than before, and comes to rest. And from $n=2$ on, $\frac1{n^2}$ is less than $\frac1{n-1}-\frac1n$. These differences together make $1$, so the sum of $\frac1{n^2}$ stays below $2$. At the edge one must look at the sum itself, once for each stroke.

![Figure 4. The four lamps. A full dot is a mark that can be read, and an open one is dark.](figs/04-en.svg)

One lamp was left in the cupboard, and it gave the keeper no peace. Its wicks with odd numbers are out, and the others have the labels $1,-1,1,-1,\ldots$, so it makes $1-x^2+x^4-x^6+\cdots$. This is the geometric series with $-x^2$ in the place of $x$, and its sum is $\frac1{1+x^2}$. The curve $\frac1{1-x}$ of the first lamp goes through each ceiling as one comes to mark $1$, so its light must stop there. But the curve $\frac1{1+x^2}$ is a gentle hill. It is $1$ span high in the middle, sinks to both sides, and has no fault at any mark.

![Figure 5. Left, the curve of the first lamp climbs without end near mark 1. Right, the curve of the second is a gentle hill, but its lamp stops at −1 and 1 too. The thin lines are the heights after 9 and 11 wicks.](figs/05-en.svg)

The lamp stops at $1$ all the same. The shares there are $1,-1,1,-1$, and beyond they grow. So a gentle curve is no promise that its lamp shines far. Where the fault hides one cannot see on this line. A later volume puts new numbers beside the line, and there one finds it, at the distance $1$ from the lamp.

## The road so far

![Figure 6. Can one read the lamp at mark x? Compare the distance with R.](figs/06-en.svg)

::: {.verse}
**Nearer Is Safer**

| Can you read it at mark two?
|     Then at one point nine.
| Every nearer mark will do
|     On both sides of the line.
|
| One distance holds for left and right.
|     Past that, the wall is bare.
| And at the edge you look for light
|     Twice over: here, and there.
:::

The strokes were dry, and the hall opened at seven. Then the keeper looked into his can of oil. He could not light endlessly many wicks. He had to choose a number. The visitors would stand all over the ring, one at mark $0.5$ and one at $0.99$, and each wanted a height that was right to a hair. How many wicks must burn so that it is enough for all of them at once?

## The mathematical secret

> For each power series $\sum c_nx^n$ there is an $R$ with $0\le R\le\infty$ such that:
>
> - if $|x|<R$, the series converges absolutely,
> - if $|x|>R$, it diverges.
>
> At $x=R$ and $x=-R$ both can happen. If $\left|\dfrac{c_{n+1}}{c_n}\right|$ goes to $L$, then $R=\dfrac1L$.

The sign $\sum$ means the sum over all $n$ from $0$ on. "Absolutely" means that it converges also when each share is taken with a plus. $R=0$ is the lamp that can be read only at its own mark, and $R=\infty$ the lamp that can be read everywhere. In the last line $L=0$ gives $R=\infty$, $L=\infty$ gives $R=0$, and from some $n$ on no $c_n$ may be $0$. The formula of Cauchy and Hadamard is $R=1/\limsup\sqrt[n]{|c_n|}$, and limsup is the largest number to which the roots come back again and again. For a lamp above mark $a$ write $x-a$ in the place of $x$. Its ring goes from $a-R$ to $a+R$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Power series | A lamp with wicks 0, 1, 2, ... and a label on each | Polynomials that do not stop |
| One bound for all shares | At half the distance they lie below $6,3,\frac32,\ldots$ | See why nearer is safer |
| Radius of convergence | The same number of steps to the left and to the right | Know where one may read |
| The two edge marks | Four lamps, four results | Test each end by itself |
| Ratio and roots | Ask one share about the last | Find $R$ from the labels |
| The gentle hill | The hill goes on, the light does not | Do not judge a lamp by its curve |

## Think about it

1. A lamp hangs above mark $2$, and wick $n$ has the label $\frac1{n2^n}$, from wick $1$ on. Between which marks can it be read? What happens at the two ends?
2. Oliver says that he has seen a lamp above mark $0$ that can be read at mark $3$ and is dark at mark $-2$. Is it possible?
3. A lamp has the labels $1,1,3^2,1,3^4,1,3^6,\ldots$: wick $n$ has $3^n$ if $n$ is even and else $1$. What do the ratios do, and what is $R$?

::: {.answers}
**Answers.** 1. The factor from share to share goes to $\frac{|x-2|}2$, so $R=2$ and the ring goes from $0$ to $4$. At mark $4$ the shares are $\frac1n$, and it is dark. At mark $0$ they are $\frac{(-1)^n}n$, and here the point swings by less each time and comes to rest, so one can read. 2. No. Mark $-2$ is nearer to the lamp than mark $3$, so it can be read too. 3. The ratios jump between very large and very small numbers and go nowhere. The roots are $3$ and $1$ in turn, so $R=\frac13$.
:::

## History notes

**The smaller of the two.** In Kerala, in the south of India, Jyesthadeva wrote a book in the language Malayalam around 1550. In it he describes a series of Madhava, who had lived more than a hundred years before. It calculates an arc of a circle from its sine and its cosine, and it is a power series. Jyesthadeva adds a warning. One must begin with the smaller of the two, "otherwise the terms obtained by this above iteration will not tend to the vanishing magnitude". This is the first thing to ask at each mark: do the shares go to $0$? If not, the mark is dark. If they do, the answer is still open, as the lamp with the shares $\frac{x^n}n$ shows at mark $1$.

*Source: "Madhava of Sangamagrama", MacTutor, University of St Andrews.*

**A teacher who asked too much.** Jacques Hadamard, whose name is on the formula with the roots, was a teacher at two schools in Paris while he worked on his thesis. The thesis of 1892 was about functions that are defined by Taylor series. His research went very well. His lessons were less liked, probably because he demanded more of his pupils than they could do. One of them was Maurice Fréchet, who became a mathematician too, and the two wrote letters to each other for about nine years.

*Source: "Jacques Salomon Hadamard", MacTutor, University of St Andrews.*
