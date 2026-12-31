---
title: The Pot That Was Glued
form: 2
quote: "I was in one piece until somebody admired me."
by: "The pot, from the floor"
---

The pot came up from three metres down, standing in the bucket like a person who has ordered a lift. It was brown and round and had not a scratch, and it had been under the ground for longer than the village had been above it. The well digger set it on the table. Professor Abel lifted it with both hands to look for a mark, found the mark, and in his joy he raised one hand to call the children.

The pot fell. It broke into two clean pieces, along a line as smooth as a drawn curve, and old brown glue stuck to both edges. Somebody had broken this pot before, long ago, and had put it together with so much care that nobody could have seen it. Alice and Oliver waited for the digger to be angry. He took off his hat with the candle and thanked the professor warmly. Now, he said, one could see how it was made.

Then he put a slip of paper beside the pieces. It was the bill for the next well, from $2$ to $4$ metres, and it said how many hours one metre costs at the depth $x$:

$$\frac{5x+1}{(x-1)(x+2)}.$$

Alice looked through the top drawer, where the tools for the usual functions are. There was none for this. The slip was a pot that somebody had glued.

## Gluing is easy

How does one glue fractions? One brings them to one bottom. Take $\frac2{x-1}$ and $\frac3{x+2}$:

$$\frac2{x-1}+\frac3{x+2}=\frac{2(x+2)+3(x-1)}{(x-1)(x+2)}=\frac{5x+1}{(x-1)(x+2)}.$$

That is the slip. At the depth $3$ it says $\frac{16}{2\cdot5}=1.6$, and the pieces say $\frac22+\frac35=1+0.6$. What is the use of pieces? The drawer has a tool for each of them. For $\frac1x$ it has $\ln x$, and a straight inside $ax+b$ asks only that we divide by $a$, which is $1$ here. So $\frac2{x-1}$ opens with $2\ln(x-1)$ and $\frac3{x+2}$ with $3\ln(x+2)$, and the well costs

$$2(\ln3-\ln1)+3(\ln6-\ln4)\approx2.20+1.22 .$$

Together that is about $3.41$ hours, since $2.197+1.216=3.413$.

![Figure 1. The bill for one metre is the sum of two bills. The orange area stands on the grey one, and together they fill the area under the curve of the slip.](figs/01-en.svg)

But we have gone the wrong way round: we knew the pieces and made the pot. On the slip the pot is already glued, and the $2$ and the $3$ have disappeared into $5x+1$. How does one find them again?

## A thumb on the seam

First, where are the seams? The digger held the slip against the light and pointed to the places where the bottom is $0$: at $x=1$ and at $x=-2$. No well goes there, but the formula does not know that.

Now look at the neighbourhood of $1$. There $x-1$ is tiny, so the piece with $x-1$ below is enormous. The other piece is an ordinary number there. So close to its own seam one piece does nearly all the work, and that is the place to ask for its number. But one must first take away the thing that makes it enormous. The digger did it with his thumb. He laid it on the factor $x-1$ and read what was left: $\frac{5x+1}{x+2}$.

| $x$ | $1.1$ | $1.01$ | $1.001$ | $1$ |
|---|---:|---:|---:|---:|
| what the thumb leaves | 2.0968 | 2.0100 | 2.0010 | 2 |

Why does the other piece not spoil this? To cover the factor means to multiply by $x-1$. Do it with both pieces:

$$\frac{5x+1}{x+2}=2+\frac{3(x-1)}{x+2}.$$

The first piece has lost its bottom and shows its bare $2$. The second one has been multiplied by $x-1$, which is $0$ at the place $1$, so there it is silent. One does not even need a table. Cover the factor, put in the place where it is $0$, and read: $\frac{5\cdot1+1}{1+2}=2$. For the other seam cover $x+2$ and put in $-2$: $\frac{5\cdot(-2)+1}{-2-1}=\frac{-9}{-3}=3$.

![Figure 2. The thumb covers one factor. What is left goes to 2 at the place 1, and that is the number of the piece.](figs/02-en.svg)

::: {.verse}
**The Thumb**

| Two pieces sing at once, and I
|     Can't tell their notes apart.
| I lay my thumb where one is high,
|     And listen to its heart.
|
| For at the place where it is loud
|     The other makes no sound.
| So go to each one in the crowd,
|     And ask on its own ground.
:::

## Why there is always a piece

So far we have found the numbers only because we knew that there were pieces. Oliver was not content. Perhaps some pots were never glued, and then the thumb reads a number that belongs to nothing.

The digger took the slip and lifted out the piece that the thumb had found:

$$\frac{5x+1}{(x-1)(x+2)}-\frac2{x-1}=\frac{5x+1-2(x+2)}{(x-1)(x+2)}=\frac{3(x-1)}{(x-1)(x+2)}.$$

The top is $5x+1-2(x+2)=3x-3$, and it is $0$ at $x=1$, because the thumb had chosen the $2$ in just this way. So $x-1$ stands above and below, and it cancels. What remains is $\frac3{x+2}$, with one factor fewer below.

Here one sees the factor $x-1$ in $3x-3$. Is it there in a longer top too? A top is a polynomial, that is, a sum of powers of $x$ with numbers in front. Divide it by $x-1$. The top is then $(x-1)$ times another polynomial, plus a number that is left over. Now put in $x=1$. The top is $0$ there and $x-1$ is $0$ too, so the number that is left over is $0$. The factor is always there.

One condition is needed. The **degree** of a polynomial is its highest power of $x$, and the degree of the top must be lower than the degree of the bottom, as it is here with $1$ and $2$. Then it goes in the same way for each bottom that is a product of different straight factors. Lift out one piece, and one factor below is gone, and the top still has the lower degree. Lift out the next. At the end one factor is left, with a number above it, and this is the last piece.

![Figure 3. One piece is lifted out. The top becomes 0 at the seam, the factor cancels, and the bottom is shorter.](figs/03-en.svg)

## A seam that was glued twice

The next slip said $\frac1{x(x+1)^2}$. Here the bottom is $0$ at $0$ and at $-1$, but the second factor stands there twice. Oliver gave it two pieces, one for each seam: a number over $x$ and a number over $(x+1)^2$. The thumb on $x$ says $1$. He lifted this piece out. The top became $1-(x+1)^2=-x^2-2x=-x(x+2)$, so an $x$ cancelled:

$$\frac1{x(x+1)^2}-\frac1x=\frac{1-(x+1)^2}{x(x+1)^2}=-\frac{x+2}{(x+1)^2}.$$

A plain number should have stood on top, and there stands $x+2$. But $x+2$ is $(x+1)+1$, and so what is left falls apart once more:

$$\frac1{x(x+1)^2}=\frac1x-\frac1{x+1}-\frac1{(x+1)^2}.$$

At $x=1$ this says $\frac14=1-\frac12-\frac14$, and it is right. A seam that was glued twice can leave two pieces, one over $x+1$ and one over its square, and a seam glued three times can leave three. Both kinds open with old tools: $\frac1{x+1}$ gives $\ln(x+1)$, and $\frac1{(x+1)^2}$ gives $-\frac1{x+1}$. From $1$ to $2$ metres the bill is $\ln\frac43-\frac16\approx0.121$.

![Figure 4. The three pieces at the place 1. Start at 1, go back by one half and by one quarter, and stop at one quarter.](figs/04-en.svg)

## A piece without a seam

On the third slip stood $\frac1{x(x^2+1)}$. The digger searched the factor $x^2+1$ with his thumb and found no place to press. A square is never below $0$, so $x^2+1$ is at least $1$, and no number makes it $0$. (Compare $x^2-1$, which is $0$ at $1$ and at $-1$.) Such a factor stays whole. The top only needs a lower degree than the bottom, and below there is a square. So above it there may be a number and also an $x$. Take out the piece at $0$, which is $\frac1x$ again:

$$\frac1{x(x^2+1)}-\frac1x=\frac{1-(x^2+1)}{x(x^2+1)}=-\frac x{x^2+1}.$$

And this is an old acquaintance: $x$ is half the derivative of $x^2+1$, so the tool is $\frac12\ln(x^2+1)$. From $1$ to $2$ metres the bill is $\ln2-\frac12\ln\frac52\approx0.235$. If a plain number stands on top, $\frac1{x^2+1}$ opens with $\arctan x$. With the straight inside $\frac{x+1}2$ the same tool opens $\frac2{(x+1)^2+4}$, and it gives $\arctan\frac{x+1}2$.

![Figure 5. The curve of x² − 1 goes through 0 at two places, and there it can be split. The curve of x² + 1 stays above 0.](figs/05-en.svg)

Can there be other bottoms, still harder ones? No. Each polynomial is a product of straight factors and of such squares without a zero. This is a deep theorem about polynomials, and we take it on trust. A square without a zero can also stand there twice or more. Then it has a piece for each power, like a seam that was glued twice, but we shall not open such a slip here.

## When the top is too high

The last slip looked harmless: $\frac{x^2}{x^2-1}$. Alice covered $x-1$ and $x+1$ in turn and read $\frac12$ and $-\frac12$. Then she tested her two pieces at three places. At $x=3$, for example, they give $\frac14-\frac18=\frac18$.

| $x$ | the two pieces | the slip | missing |
|---|---:|---:|---:|
| $3$ | $\frac18$ | $\frac98$ | $1$ |
| $10$ | $\frac1{99}$ | $\frac{100}{99}$ | $1$ |
| $-7$ | $\frac1{48}$ | $\frac{49}{48}$ | $1$ |

Why is it the same $1$ each time? Go far out. Each piece has a number above and something large below, so the pieces go to $0$. But $\frac{x^2}{x^2-1}$ goes to $1$. No sum of such pieces can do that. Here is the condition again: the top must have the lower degree, and here both are squares. So first divide, as one does with $\frac98=1+\frac18$:

$$\frac{x^2}{x^2-1}=1+\frac1{x^2-1}=1+\frac{1/2}{x-1}-\frac{1/2}{x+1}.$$

The whole part is a polynomial, and the drawer opens it at once.

![Figure 6. Far out the pieces sink to 0, and the fraction goes to 1. The missing part is the 1 that one gets by dividing first.](figs/06-en.svg)

## The road so far

![Figure 7. From the slip to the tools. The bottom decides which pieces there are.](figs/07-en.svg)

::: {.verse}
**How to Break a Pot**

| Is it too high? Divide the top,
|     Then look along the bottom.
| At every zero you must stop:
|     Press there, and you have got 'em.
|
| Each single seam will give one piece,
|     And two may come from double.
| The square plus one has not a crease,
|     So save yourself the trouble.
:::

The professor glued the brown pot again, and since then one can find his own thumb in the seam. The digger was already reading the next slip: $\sqrt{1-x^2}$. There is nothing to split here, and no partner stands beside the root. The digger went to the third drawer, and from under the straight tools he took out a round one. What does one do with a round tool, when a square stands under a root?

## The mathematical secret

> **Partial fractions.** Let $P$ and $Q$ be polynomials with real coefficients, and let the degree of $P$ be lower than the degree of $Q$. Then $\frac PQ$ is a sum of pieces, in one way only:
>
> - For a factor $(x-r)^m$ of $Q$ there are the pieces $\frac{c_1}{x-r}+\frac{c_2}{(x-r)^2}+\cdots+\frac{c_m}{(x-r)^m}$.
> - For a factor $(x^2+px+q)^m$ without a real zero there are $\frac{b_1x+c_1}{x^2+px+q}+\cdots+\frac{b_mx+c_m}{(x^2+px+q)^m}$.
>
> **Cover-up rule.** If $x-r$ stands in $Q$ just once, then its number is what $\frac PQ$ with the factor $x-r$ covered gives at $x=r$.
>
> If the degree of $P$ is not lower, divide first. Each piece can be integrated with logarithms, powers and arctangents.
>
> **On trust.** Each real polynomial is a product of such factors. The story shows the splitting for different straight factors and in examples of the other two kinds. The general case, and the tools for higher powers of a square without a zero, are also on trust here.

The small numbers $c_1$, $c_2$ are names: "the first number", "the second number". A real zero is a number on the line where the polynomial is $0$. An integral of the fraction must stay on one side of each seam, for example from $2$ to $4$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Pieces | A pot that breaks along the old glue | Each piece has a tool in the top drawer |
| Cover-up | A thumb on the factor | The number of a piece in one line |
| Lift out one piece | The factor stands above and below | Why there are always pieces |
| Glued twice | $1-\frac12-\frac14=\frac14$ | A piece for each power |
| No zero | A thumb finds no place to press | $\ln$ and $\arctan$ of $x^2+1$ |
| Divide first | A curve that lies too low by $1$ | When the top is not of lower degree |

## Think about it

1. Split $\frac1{(x-2)(x-5)}$. What is its integral from $6$ to $8$?
2. What are the pieces of $\frac{x^3}{x^2-1}$? What does it look like far out?
3. The bottom of $\frac{x+3}{x^2+2x+5}$ is $(x+1)^2+4$, so it has no zero. Split the top into $(x+1)+2$ and find the integral from $-1$ to $1$.

::: {.answers}
**Answers.** 1. Covering gives $\frac1{2-5}=-\frac13$ at $2$ and $\frac1{5-2}=\frac13$ at $5$. The antiderivative is $\frac13\ln\frac{x-5}{x-2}$ for $x>5$, and the integral is $\frac13(\ln\frac12-\ln\frac14)=\frac13\ln2\approx0.231$. 2. Dividing gives $x+\frac x{x^2-1}$, and covering gives $\frac{1/2}{x-1}+\frac{1/2}{x+1}$ for the second part. Far out it looks like the straight line $x$. 3. The first part gives $\frac12\ln((x+1)^2+4)$, the second one $\arctan\frac{x+1}2$. Together this is $\frac12\ln2+\frac\pi4\approx1.132$.
:::

## History notes

**The square that Leibniz could not split.** In 1702 Leibniz stated that $x^4+t^4$ could never be written as a product of two real factors of degree two. If he had been right, our list of pieces would be too short. He had not seen that the square root of $\sqrt{-1}$ can itself be written with $\sqrt{-1}$ and usual numbers. Euler showed in 1742, in letters to Nicolaus Bernoulli and Goldbach, that the example was wrong. A first serious attempt to prove that each real polynomial splits came from d'Alembert in 1746. Leibniz's own example does split, into $x^2+\sqrt2\,xt+t^2$ and $x^2-\sqrt2\,xt+t^2$.

*Source: J. J. O'Connor and E. F. Robertson, "The fundamental theorem of algebra", MacTutor.*
