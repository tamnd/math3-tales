---
title: How Wrong Can It Be?
form: 2
quote: "I am never lost by more than two streets. That is why nobody has to come and look for me."
by: "A postman who carries letters at night"
---

Over the copyist's desk hung a sentence in a frame. *To know how wrong I am, I would first have to know what is right.* It had been written in beautiful letters, and later the copyist herself had drawn a red line through it.

On this day the swimming pool had ordered a wave. It was to be sawn out of planks and hung over the entrance, one metre high above the middle line, and it was to run three metres to the right of its nail. The mice had eaten the drawing. The manager wrote that the wave had to fit a frame that was already on the wall, and that the frame would forgive one centimetre. Would the copyist please state in writing how wrong her copy would be?

Oliver found this unfair. If she knew the mistake, she could take it away, and then there would be none. How can anybody say how wrong a copy is without knowing the right curve?

## The driver who would not say where he went

One can say it with two words, and these are "at most". Chapter 8 had a driver like that. He does not know which way he took, but he never drove faster than $60$ kilometres an hour, and he drove for half an hour. So he is at most $30$ kilometres away. Nobody has to know where he is. A limit for the speed gives a limit for the distance.

::: {.verse}
**The Driver**

| "The road was dark. I cannot say
|     Which way I went," he said,
| "But sixty was, for all the way,
|     The most the needle read."
|
| He drove for half an hour, no more,
|     So thirty is the end.
| He may be at his neighbour's door
|     Or far around the bend.
:::

![Figure 1. The way of the driver. He can be anywhere between the two lines, and after half an hour at most 30 kilometres from the start.](figs/01-en.svg)

For the wave one needs such a limit too. The curve is $\sin x$, and one unit is one metre. Its slope is $\cos x$, its bend is $-\sin x$, and so on in a circle of four. (These rules are proved in Chapter 16. Here we take them on trust.) A sine or a cosine is never greater than $1$ and never less than $-1$. So the copyist knew something about the wave without having seen it: *each of its derivatives stays between $-1$ and $1$, at each place.* Such a limit we call a **cap**.

## Down the stairs

Her first copy came from the numbers $0,1,0,-1,0$ at the nail:

$$T_4(x)=x-\frac{x^3}{6}.$$

She did not look at the wave now, and not at the copy. She looked at the difference $d$, the wave minus the copy. This is the mistake, and it has two good properties. At the nail its height, its slope, its bend, its third and its fourth number are all $0$, because there the copy has the same numbers as the wave. And its fifth derivative is that of the wave alone, because $x^3$ becomes $3x^2$, then $6x$, then $6$, and after that $0$. So the fifth derivative of $d$ has the cap $1$.

Now she went down, one step at a time. Let $s$ be the way from the nail.

- The fourth derivative of $d$ starts at $0$, and its slope is at most $1$. Like the driver, after the way $s$ it is at most $s$.
- The third derivative starts at $0$, and its slope is at most $s$. Now $\frac{s^2}2$ also starts at $0$, and its slope is exactly $s$. If two start at the same height and one never climbs faster than the other, then it never gets above the other. So the third derivative is at most $\frac{s^2}2$.
- In the same way the bend of $d$ is at most $\frac{s^3}6$, because this has the slope $\frac{s^2}2$.
- The slope of $d$ is at most $\frac{s^4}{24}$.
- And $d$ itself is at most $\frac{s^5}{120}$.

The fifth derivative is also never below $-1$. The same steps then show that $d$ is never below $-\frac{s^5}{120}$. To the left of the nail one walks the other way and finds the same numbers. At the end of the wave, at $s=3$, the steps have these heights:

| Step | Fourth derivative | Third | Bend | Slope | The mistake $d$ |
|---|---:|---:|---:|---:|---:|
| At most | $s$ | $\frac{s^2}{2}$ | $\frac{s^3}{6}$ | $\frac{s^4}{24}$ | $\frac{s^5}{120}$ |
| At $s=1$ | 1 | 0.5 | 0.167 | 0.042 | 0.008 |
| At $s=3$ | 3 | 4.5 | 4.5 | 3.4 | 2.0 |

![Figure 2. The stairs. Each curve is the slope of the next one, and each starts at 0. The last one is the limit for the mistake.](figs/02-en.svg)

One metre from the nail the copy is wrong by at most $8$ millimetres. Nobody had to know the wave for that. Three metres from the nail it can be wrong by two metres, and with such a wave one could frighten the swimmers. She needed more numbers. Nothing on the stairs depends on the $4$. If the copy uses $n$ derivatives and $M$ is a cap for the next one on the whole way, then the same steps lead to

$$|f(x)-T_n(x)|\le M\cdot\frac{s^{n+1}}{(n+1)!},\qquad s=|x-a|.$$

This we call the promise of the copy. For the wave $M=1$ always works.

| The copy ends with | Its height at 3 metres | Promise: wrong by at most | True mistake |
|---|---:|---:|---:|
| $x^3$ | −1.5000 | 2.0250 | 1.6411 |
| $x^5$ | 0.5250 | 0.4339 | 0.3839 |
| $x^7$ | 0.0911 | 0.0542 | 0.0500 |
| $x^9$ | 0.1453 | 0.0044 | 0.0042 |
| $x^{11}$ | 0.1409 | 0.0003 | 0.0002 |

The copyist could see only the first three columns. The last one was measured much later, when somebody found the old wave in a cellar. She took the row with $x^9$, wrote *wrong by at most 5 millimetres* into the corner of the sheet, and signed.

![Figure 3. The wave in grey and four of its copies. At three metres the copy with the ninth power is on the wave as far as the eye can see.](figs/03-en.svg)

## Oliver's shorter way

Oliver had looked at the table and found that the stairs were not needed. After $x^9$ the next piece would be $\frac{x^{11}}{11!}$, and at $x=3$ this is $0.0044$. So the mistake is at most the first piece that is left out! He offered to sign the horn of the last tale by this rule. Its copy $T_2=1+x+\frac12x^2$ has at the mouth, at $x=1$, the height $2.5$. The next piece is $\frac16x^3$, and with ten centimetres for one unit that is $1.7$ centimetres.

But the radius of the horn is $27.2$ centimetres there, and that of the copy $25$. The mistake is $2.2$ centimetres.

Where did the rule go wrong? The next piece takes the third number at the nail, and there it is $1$. On the way to the mouth it does not stay $1$. The horn is its own third derivative, so it grows from $1$ to $2.72$. With the smallest value the stairs give $\frac16$, with the largest $\frac{2.72}6=0.45$, and the true mistake must lie between the two. It does: it is $0.218=\frac{1.31}6$. And $1.31$ is a value that the third number takes on the way, at $x\approx0.27$.

![Figure 4. The third derivative of the horn on the way from the nail to the mouth. At one place it is 1.31, and with this value the next piece gives the mistake exactly.](figs/04-en.svg)

It is always like this. The mistake has the form of the next piece, but its derivative is taken at some place $c$ on the way:

$$f(x)-T_n(x)=\frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}.$$

This is the **Lagrange form of the remainder**. The reason is what we just saw. If the derivative has a smallest and a largest value on the way, the mistake lies between the two stairs. So it belongs to some value between the smallest and the largest. A derivative that is $1$ at one place and $2.72$ at another is $1.31$ somewhere between, because it does not jump over a value (Chapter 8). For $n=0$ it is the mean value theorem: one moment at which the speed is the average speed. That it also holds without a smallest and a largest value, we take on trust.

Where is $c$? The theorem does not say. For the horn we could work it out only because we knew the mistake already. So one uses the cap: wherever $c$ is, the derivative there is at most $M$. For the wave Oliver's rule was right by luck, because the next number at the nail was as large as the cap.

## Two helpers and a bad day

Two things make a promise small. The first is the power of $s$. The promise of $T_2$ contains $s^3$. One centimetre from the nail and not ten, this is a thousand times smaller. The second is the factorial below the line, and it helps even far away. For $s=3$ the numbers $\frac{3^k}{k!}$ are

$$3,\quad4.5,\quad4.5,\quad3.4,\quad2.0,\quad1.0,\quad0.4,\quad0.16,\quad0.05,\quad\ldots$$

Each is the one before it times $3$ and divided by $k$. As long as $k$ is smaller than $3$, they grow. From $k=6$ on each is at most half of the one before. For $s=100$ this is so only from $k=200$ on, and before that the numbers become enormous. In the end the factorial wins there too.

![Figure 5. The numbers 3^k/k!. First they grow, then the factorial wins.](figs/05-en.svg)

So with the cap $1$ the promise for the wave sinks to $0$ at each place, if one takes more and more numbers. The endless sum gives the wave itself:

$$\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\frac{x^7}{7!}+\cdots$$

The horn on the way from $0$ to $x$ has one cap for all its derivatives too, namely its largest height there. So $e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots$ for each $x$. Such an endless sum is called a **Taylor series**.

But everything hangs on the cap, and it may grow with $n$. The slide $\frac1{1-x}$ has the bend $\frac2{(1-x)^3}$. On the way from the nail to $x=\frac12$ this is at most $2\cdot2^3=16$. So for $T_1$ the promise is $\frac{16}2\cdot\frac14=2$. The third derivative is $\frac6{(1-x)^4}$ and there at most $6\cdot2^4=96$, so for $T_2$ the promise is $\frac{96}6\cdot\frac18=2$. The cap has grown as fast as the rest became small, and this goes on: the promise is $2$ for each $n$. The true mistake is halved each time. So a promise can be true and still be of no use.

## The road so far

![Figure 6. The way of this tale. One idea, the stairs, leads to two results.](figs/06-en.svg)

::: {.verse}
**The Signature**

| A copyist who signs "It's right"
|     Has told you not a thing.
| "At most an inch" can sleep at night
|     Whatever day may bring.
|
| And if the inch should be a mile,
|     The promise still is true.
| It hangs there with an honest smile
|     And is no use to you.
:::

At its end the wave stood four millimetres too high, as the corner of the sheet allowed, and the frame forgave it. The manager sent a season ticket. Oliver asked for the old sentence, and the copyist let him have it, with the red line and the frame.

That evening an order was pushed under the door. It asked for no curve at all. It asked for a number, with ten correct digits after the point, by midnight. Can a copy promise digits?

## The mathematical secret

> **Theorem of Taylor, Lagrange form:** let $f$ have $n+1$ derivatives on an open interval that contains $a$ and $x$, with $x\ne a$. Then there is a number $c$ strictly between $a$ and $x$ with $f(x)=T_n(x)+\dfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$.
>
> **Cauchy form:** there is also a $c$ strictly between $a$ and $x$ with $f(x)-T_n(x)=\dfrac{f^{(n+1)}(c)}{n!}(x-c)^n(x-a)$. In general it is another $c$.
>
> **The promise:** if $|f^{(n+1)}(t)|\le M$ for all $t$ between $a$ and $x$, then $|f(x)-T_n(x)|\le\dfrac{M}{(n+1)!}|x-a|^{n+1}$.
>
> **Series:** if one $M$ is a cap for all derivatives between $a$ and $x$, then $T_n(x)\to f(x)$ as $n$ grows: the copies come as near to $f(x)$ as one likes.

The word "strictly" says that $c$ is neither $a$ nor $x$. That $c$ never has to be one of the ends, we have not shown. The Cauchy form is not proved here either, we take it on trust. It can give a better promise. Take the slide with $T_1$ at $x=\frac12$. The Cauchy form says that the mistake is $\frac{2}{(1-c)^3}\left(\frac12-c\right)\frac12$, and for all $c$ from $0$ to $\frac12$ this is below $0.6$. The other promise was $2$, and the true mistake is $0.5$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The promise | "At most 5 millimetres" in the corner of the sheet | Say how wrong a copy can be without knowing the truth |
| The stairs | A driver with a speed limit, five times over | See where the power and the factorial come from |
| The Lagrange form | The third number of the horn, somewhere on the way | Know the mistake as a piece with an unknown place |
| $\frac{s^k}{k!}\to0$ | The bars that grow and then fall | Reach far places with many numbers |
| A growing cap | The slide with its promise of 2 | Notice when a promise is of no use |

## Think about it

1. A curve has the height $0$ and the slope $0$ at the nail, and its bend is never more than $2$ and never less than $-2$. How far from $0$ can it be after the way $3$?
2. What does the Lagrange form say if $f$ is itself a polynomial of degree at most $n$?
3. For $x>0$ all copies $T_n$ of the horn are too small. Why? And at $x=-1$, why is $T_1$ too small and $T_2$ too large?

::: {.answers}
**Answers.** 1. The slope is at most $2s$, so the height is at most $s^2$, and after the way $3$ this is $9$. 2. The derivative $n+1$ is $0$ everywhere, so the mistake is $0$ and $T_n=f$. 3. The mistake is $\frac{e^c}{(n+1)!}x^{n+1}$, and $e^c$ is positive. For $x>0$ the power is positive too, so the horn is higher than the copy. For $x=-1$ the sign is that of $(-1)^{n+1}$. For $n=1$ it is plus, and the copy is too small. For $n=2$ it is minus, and the copy is too large.
:::

## History notes

**Dangerous without a limit.** In 1797 Joseph-Louis Lagrange published a book on the theory of functions in Paris. In it he asks that one should be able to estimate the error that comes from the pieces that are left out. He writes that almost all methods of approximation of his time are still very imperfect in this respect, and that it is often dangerous to use them without such an estimate. His form of the remainder is the one that stands in the box above.

*Source: J.-L. Lagrange, "Théorie des fonctions analytiques", Paris 1797, in the Internet Archive.*
