---
title: About as Many as
form: 2
quote: "I promised about forty minutes. It is still coming along nicely."
by: "The soup"
---

Oliver's card said "about seven", and at seven o'clock exactly one guest was there. The other chairs filled up little by little during the evening. Each guest swore that he had come at about seven, and nobody was lying.

::: {.verse}
**At About Seven**

| At seven sharp the soup was hot,
|     The candles burnt up straight.
| Alice was there upon the dot.
|     The other guests were late.
|
| Tullakarr had some lamps to light
|     And came at half past nine.
| The host walked in at ten that night
|     And said the time was fine.
|
| "Three hours are nothing in a year,"
|     He told us. "What's the fuss?"
| The cat came sharp at seven here
|     And ate the fish for us.
:::

Oliver had a point, even if he had no fish. Three hours are an eighth of a day. Of a year they are about a three-thousandth part. Whether something is "about" right depends on what one measures it by. This is the word on which the whole chapter ends, and up to now nobody has said what it means.

![Figure 1. Three hours, measured by a day and by a year. The bar of the year has the same piece, but it is too thin to draw.](figs/01-en.svg)

## Two ways to be nearly equal

If one wants to compare two numbers, one can subtract or divide. For two numbers that grow, this makes a large difference. Take $x^2$, and next to it $x^2+x$:

| $x$ | $x^2$ | $x^2+x$ | Difference | Quotient |
|---:|---:|---:|---:|---:|
| 10 | 100 | 110 | 10 | 1.1 |
| 100 | 10,000 | 10,100 | 100 | 1.01 |
| 1,000 | 1,000,000 | 1,001,000 | 1,000 | 1.001 |

The difference grows without end, and still the quotient comes closer and closer to 1. A difference of 1,000 weighs little against a million.

For things that grow without end, one therefore asks for the quotient. Two functions $f$ and $g$ are **asymptotic**, written $f(x)\sim g(x)$, if $f(x)/g(x)$ goes to 1 as $x$ grows. To "go to 1" is a promise with an exact meaning. You may name any small tolerance you like, one percent or a millionth. Then there is a stone from which on the quotient never leaves this tolerance again. The word says nothing about where that stone is. And it says nothing about the difference, which may grow for ever.

## A fence is less

There is a weaker word, and we have used it without a name. In tale 10.4 there were two fences: the number of houses up to $x$ is at most a constant times $x/\log x$, and at least a smaller constant times $x/\log x$. One writes $f(x)=O(g(x))$ if, from some stone on, $f(x)$ is at most a fixed multiple of $g(x)$. The letter is a large O, and one says "$f$ is O of $g$". (The sign $=$ is only a habit here.) So one fence says $\pi(x)=O(x/\log x)$. The other says the same with the two sides exchanged.

A fence tells the truth, but it promises little. When Oliver wrote that up to $x$ there are not more than $x$ houses, that was an $O$ too, $\pi(x)=O(x)$.

Do two fences perhaps make an "about" together? Here the sleepwalker from tale 10.4 comes in again. Let $S(x)$ be the largest power of 2 that is not larger than $x$. So $S(64)=64$, and $S$ stays at 64 up to stone 127, and at stone 128 it jumps to 128. The quotient $S(x)/x$ is never more than 1 and always more than $\frac12$. These are two good fences. But at each power of 2 it is 1, and just before the next one it is almost $\frac12$. It goes on like this for ever, and it never settles.

![Figure 2. The sleepwalker. The quotient S(x)/x stays between its two fences and never comes to rest. Each doubling of x is drawn with the same length.](figs/02-en.svg)

So fences alone cannot give a limit. Chebyshev had fences that were much closer than ours, and he knew that if the quotient of the houses settles anywhere, then it settles at 1. But for more than forty years nobody could rule out that it walks from side to side like $S(x)/x$.

## The sleepwalker comes to rest

In 1896 Jacques Hadamard and Charles-Jean de la Vallée Poussin proved, each on his own, that it does come to rest:

$$\pi(x)\sim\frac x{\log x}.$$

This is the **prime number theorem**. Its proof uses functions of complex numbers, and it is far too long for our road. We take it on trust, and look at what it says.

| Up to stone $x$ | Houses | $x/\log x$ | Quotient | Difference |
|---:|---:|---:|---:|---:|
| 1,000 | 168 | 145 | 1.161 | 23 |
| 1,000,000 | 78,498 | 72,382 | 1.084 | 6,116 |
| 1,000,000,000 | 50,847,534 | 48,254,942 | 1.054 | 2,592,592 |

It is the table of $x^2$ and $x^2+x$ once more. The quotient goes to 1, although slowly. The difference grows and grows. If somebody showed you only the last column, you would take the rule for a bad one.

![Figure 3. The houses divided by x/log x. The quotient comes down towards 1, but at a thousand million it is still five percent away.](figs/03-en.svg)

## A better "about"

Tullakarr looked at the second row. If she ordered 72,382 cans, 6,116 lamps would stay dark. "Your theorem is true," she said, "and I am short of oil."

So let us see where the formula loses its houses. At stone $t$ the average distance between houses is about $\log t$, as we saw in tale 10.1. So near stone $t$ there is about $1/\log t$ of a house to each stone. The formula $x/\log x$ takes the value at the last stone, $1/\log x$, and uses it for the whole road. But at the beginning of the road the houses stand closer together. It would be fairer to ask each stone for its own share, and to add up all the shares. This sum is an area under a curve, and it is called the **logarithmic integral**:

$$\operatorname{li}(x)=\int_2^x\frac{dt}{\log t}.$$

One reads the left side "l, i of $x$". The long sign on the right is an old letter S, for "sum": add up the shares $\frac1{\log t}$ of all small pieces of road from 2 to $x$. The sum begins at 2, where the first house stands. At stone 1 it would not work, since $\log1=0$ and nobody can divide by 0.

![Figure 4. The curve 1/log t up to stone 100. The box takes the height at the last stone for the whole road. The area under the curve also has the part above the box.](figs/04-en.svg)

| Up to stone $x$ | Houses | $\operatorname{li}(x)$ | Too many |
|---:|---:|---:|---:|
| 1,000 | 168 | 177 | 9 |
| 1,000,000 | 78,498 | 78,627 | 129 |
| 1,000,000,000 | 50,847,534 | 50,849,234 | 1,700 |

At a thousand million, $x/\log x$ is wrong by five percent. The area is wrong by only 1 part in 30,000.

And now something that sounds like a contradiction: both are "about" right in exactly the same sense. We have $\operatorname{li}(x)\sim x/\log x$ too. This is because the logarithm grows so slowly. Of all stones up to a thousand million, nine tenths lie beyond stone 100,000,000, and on this whole piece $\log t$ only goes from 18.4 to 20.7. So for most stones it matters little whether one takes their own value or the last one, and in the long run it does not matter at all. The sign $\sim$ says that the quotient goes to 1. How fast it goes there, it does not say.

## Less oil in the lantern

The lantern gets its share as well. In tale 10.5 it got oil for $n$ steps at stone $n$, that is, for a way as long as the one behind it. That was enough at each stone. Would a tenth of it do?

By the prime number theorem there are about $\frac n{\log n}$ houses up to stone $n$, and about $\frac{1.1n}{\log(1.1n)}$ up to stone $1.1n$. On this short way the logarithm hardly changes. It grows by $\log1.1$, and this is less than 0.1, whatever $n$ is. At a million it goes from 13.8 to 13.9. So the two logarithms cancel in the long run, and $\pi(1.1n)/\pi(n)$ goes to $1.1$. From some stone on, this quotient is larger than 1. But then there are more houses up to $1.1n$ than up to $n$, so there is a house in between. It works in the same way with a hundredth or a thousandth instead of a tenth. Only the stone from which on one may rely on it moves farther away. Alice went through all stones up to a million:

| Oil for this part of the way so far | The last start from which the light does not reach the next house |
|---|---:|
| the whole | never |
| a tenth | 115 |
| a hundredth | 2,478 |
| a thousandth | 48,682 |

![Figure 5. The widest step to the next house, as a share of the way so far. The first bar is for the road from 10 to 100, the second for 100 to 1,000, and so on up to a million.](figs/05-en.svg)

In short, the quotient of a house and the one before it goes to 1. The dark parts still become as long as one likes. They become small only in comparison with the way so far. And no limit can tell Tullakarr how far it is to the next lamp tonight.

## The road so far

![Figure 6. From a dinner to the order for the oil.](figs/06-en.svg)

For the million, she needed no "about" in the end. She had the book of the two sides, with 39,322 houses on the right and 39,175 on the left. With the house 2, in the middle, that makes 78,498. This number she wrote on the form, between the two fences, and took it to the post. For the road beyond it, where nobody has lit a lamp yet, she wrote: "Up to stone $x$, about $\operatorname{li}(x)$ cans." Alice asked her to write the sign $\sim$ for the word "about", so that the merchant would know what had been promised.

::: {.verse}
**The Order Goes to the Post**

| Divide, and look at what you get
|     While you walk on and on.
| If it comes near to one, and yet
|     More near, till doubt is gone,
|
| You say "about". The gap may grow,
|     The quotient is the test.
| A fence is less. It lets you know
|     How far, and not the rest.
|
| The houses up to stone $x$ are
|     About $x$ over its log.
| We walked with them, and walked so far
|     Through dark and lamps and fog.
|
| The order's written, signed and sent,
|     With one can for each light.
| The cat went first, and then we went.
|     Tullakarr said good night.
:::

She lent them her lantern, though, a measuring cup and a roll of paper, for three evenings. How much of this long road fits on a kitchen table?

## The mathematical secret

> **Asymptotic:** $f(x)\sim g(x)$ means $\displaystyle\lim_{x\to\infty}\frac{f(x)}{g(x)}=1$, for positive functions $f$ and $g$.
>
> **Order of size:** $f(x)=O(g(x))$ means that there are constants $C$ and $x_0$ with $f(x)\le C\,g(x)$ for all $x\ge x_0$.
>
> **Chebyshev:** $\pi(x)=O(x/\log x)$ and $x/\log x=O(\pi(x))$.
>
> **Prime number theorem (not proved here):** $\displaystyle\pi(x)\sim\frac x{\log x}\sim\operatorname{li}(x)$.
>
> **It follows:** $p_{k+1}/p_k\to1$, where $p_k$ is the $k$th prime.

How to read the signs: $\lim$ stands for the limit, that is, the number at which the quotient settles. The sign $=$ in $f(x)=O(g(x))$ is no real equality. One cannot read it from right to left. Many books write $\operatorname{Li}(x)$, with a large L, for the integral that begins at 2. From $f\sim g$ follow both fences, but not the other way round, as $S(x)$ shows.

Other results of the chapter can be said in this language too. The exponent of $p$ in $n!$ is $(n-s_p(n))/(p-1)$, and the sum of digits $s_p(n)$ is tiny compared with $n$. So $v_p(n!)\sim\frac n{p-1}$. For $p=5$ this says that $n!$ has about $\frac n4$ zeros at its end: $100!$ has 24, and $1000!$ has 249. In tale 10.6 it was even a difference that settled: $\sum_{p\le x}\frac1p-\log\log x$ has a limit, near 0.2615. That is a stronger statement than $\sim$. And why $\operatorname{li}(x)\sim x/\log x$? Those who know integration by parts can use it here. It gives $\operatorname{li}(x)=\frac x{\log x}-\frac2{\log2}+\int_2^x\frac{dt}{(\log t)^2}$, and the last integral is small compared with $x/\log x$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $f\sim g$ | Three hours, measured by a year | Say exactly what "about" promises |
| Difference and quotient | Two that run apart and still come together | Not take a growing error for a wrong rule |
| $f=O(g)$ | A sleepwalker between two fences | Know the size without a limit |
| Prime number theorem | The sleepwalker comes to rest at 1 | Know how many houses there are in the long run |
| $\operatorname{li}(x)$ | Each stone gives its own share | Get a much better number for the same "about" |

## Think about it

1. Is $x+100\sim x$? Is $2x\sim x$? What is the difference between the two cases?
2. Somebody says: "For a thousand million, $x/\log x$ is wrong by more than two million, so the prime number theorem is false." What do you answer?
3. The quotient of neighbouring primes goes to 1. Does it follow that there is a longest dark part?

::: {.answers}
**Answers.** 1. The first is true, since $\frac{x+100}x=1+\frac{100}x$ goes to 1. The second is false, since the quotient is always 2. A fixed extra is lost in the long run, a fixed factor is not. But $2x=O(x)$ is true. 2. The theorem speaks of the quotient, and two million out of fifty million are five percent. It promises that this share goes to 0, and it promises nothing about the difference. 3. No. In tale 10.1 we saw that dark parts become as long as one likes. It only follows that they are short compared with the number of the stone where they begin.
:::

## History notes

**Two at once, and then without.** The prime number theorem was proved in 1896 by two people who worked independently, Jacques Hadamard and Charles-Jean de la Vallée Poussin. Both used the theory of functions of a complex variable. In 1949 Atle Selberg and Paul Erdős found a proof that does without these functions. They had agreed to publish side by side, each with his own share of the work. It did not come to that, and MacTutor writes that the later events are "not entirely clear". The theorem itself is not touched by this.

*Source: J. J. O'Connor and E. F. Robertson, "Prime numbers", "Atle Selberg" and "Paul Erdős", MacTutor.*

**The music critic and the letter O.** The large O comes from Paul Bachmann, who lived from 1837 to 1920 and wrote books on the theory of numbers. He was also an enthusiastic musician. In his later years in Weimar he composed, played the piano and was a music critic for several newspapers.

*Source: J. J. O'Connor and E. F. Robertson, "Paul Gustav Heinrich Bachmann", MacTutor.*
