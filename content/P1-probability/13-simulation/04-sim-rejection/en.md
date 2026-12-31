---
title: Throw Away What Does Not Fit
form: 2
quote: "The hot-water bottle came at nine twenty-one. I had not ordered it, but I must admit that I was cold."
by: "From the book of complaints in the hotel of Bodmur"
---

In the kitchen of the hotel there is a flat drawer for the big carving knives. Alice put the knives to bed on a towel, laid white paper in the empty drawer and drew the curve of the hot-water bottles on it. The front edge became the hour: nine o'clock is at the left end and ten o'clock at the right end.

The curve came from Bodmur's notes of many winters. For a part $x$ of the hour it has the height

$$ f(x)=20x(1-x)^3 . $$

At nine and at ten this is $0$. A quarter past nine is $x=\frac14$, and there the height is $20\cdot\frac14\cdot\frac{27}{64}=2.109$. The slope of the curve is $20(1-x)^2(1-4x)$. Before $x=\frac14$ it is positive and after it negative, so there is the top. This height is not a chance, for it is larger than $1$. A chance is an area under this curve, and the whole area is $1$.

| Out of 1000 bottles | 9:00 to 9:15 | 9:15 to 9:30 | 9:30 to 9:45 | 9:45 to 10:00 |
|---|---:|---:|---:|---:|
| ordered | 367 | 445 | 172 | 16 |

![Figure 1. The curve of the hot-water bottles. The four areas are the shares of the four quarters of an hour.](figs/01-en.svg)

To read backwards one would first need the curve that adds up the areas from nine o'clock on, and that is a formula with $x^5$ in it. They saw no way to solve it for $x$. "Then we don't solve it," said Alice, and she asked for dried peas.

## Peas in a drawer

The back wall of the drawer just touched the top of the curve, so it lay $2.109$ behind the front edge. Each pea got two fair numbers from the machine. The first told how far to the right it lay. The second, multiplied by $2.109$, told how far back. They called this the height of the pea, because the height of the curve is measured in the same direction, from the front edge to the back. In this way no spot in the drawer was preferred to any other. That holds if the two numbers are fair and know nothing of each other, and as on every evening they assumed it.

Then there was one rule. If the pea lies under the curve, that is, between the front edge and the curve, it stays, and its place on the front edge is the time for a bottle. If it lies behind the curve, it leaves the drawer.

| Pea | First number | Height of the pea | Height of the curve there | What happens |
|---|---:|---:|---:|---|
| 1 | 0.0164 | 0.484 | 0.313 | out |
| 2 | 0.7712 | 0.349 | 0.185 | out |
| 3 | 0.8112 | 1.718 | 0.109 | out |
| 4 | 0.7937 | 1.299 | 0.139 | out |
| 5 | 0.5225 | 1.804 | 1.138 | out |
| 6 | 0.3544 | 1.633 | 1.907 | stays: 9:21 |

![Figure 2. The first nine peas in the drawer. The peas 6, 8 and 9 lie under the curve.](figs/02-en.svg)

Five peas had been thrown out, and not one bottle had been filled. Bodmur looked at the five peas in the bowl and then at Alice. The sixth pea stayed. It lies at $60\cdot0.3544=21.3$ minutes past nine. After $39$ peas they had their twenty times, the first at three minutes past nine and the last at eight minutes to ten.

## Why the curve comes out

Is it allowed to sort peas until one likes them? Alice took three narrow strips of the drawer, all of the same width, and asked what becomes of the peas that fall into them.

| Strip | Height of the curve | Out of 27 peas in the strip there stay |
|---|---:|---:|
| at 9:15 | 2.109 | 27 |
| at 9:30 | 1.25 | 16 |
| at 9:45 | 0.234 | 3 |

All strips get equally many peas on the average, since they have the same width. At a quarter past nine the curve reaches up to the back wall, so every pea stays. At half past nine it covers only the part $\frac{1.25}{2.109}=\frac{16}{27}$ of the strip. The peas that stay are in the ratio $27:16:3$, and the heights of the curve are in the same ratio.

![Figure 3. Three strips of the same width. In each strip the share of the peas that stay is the height of the curve divided by the height of the wall.](figs/03-en.svg)

So it is with every strip and with every row of strips. The peas that stay are spread evenly over the area under the curve. How many of them lie over a quarter of an hour depends only on the area there, and the area is the chance that was wanted. If one now forgets how far back a pea lies and keeps only its place on the front edge, one has a time that follows the curve. The peas that had been thrown out were part of the method. They made a quarter to ten as rare as it should be.

::: {.verse}
**The Drawer**

| A pea that lands behind the line
|     Goes back into the bowl,
| And neither pushing nor advice
|     Shall help it to its goal.
|
| If all the peas were pushed in front,
|     No curve would then remain:
| As many late as early ones,
|     And all our work in vain.
|
| So out with it, and throw once more
|     With two new numbers, please.
| When twenty lie before the line,
|     The soup gets back its peas.
:::

## Two ways to spoil it

Oliver was sorry for the peas in the bowl. A pea that lies too far back, he said, could simply be pushed forward until it lies under the curve. Its place on the front edge would stay the same, and no pea would be lost. They tried both ways with the same $600$ peas.

| The same 600 peas | 1st quarter | 2nd quarter | 3rd quarter | 4th quarter |
|---|---:|---:|---:|---:|
| expected by the curve, of 296, rounded | 109 | 132 | 51 | 5 |
| Alice, 296 stayed | 107 | 140 | 45 | 4 |
| Oliver, all 600 pushed forward | 161 | 166 | 142 | 131 |

Each of Alice's counts is less than one standard deviation off; these are about $8$, $9$, $6$ and $2$. With Oliver all quarters are nearly alike. That must be so, for if every pea stays, then the curve is no longer asked at all. Only the first number counts, and it is spread evenly over the hour. So a pea that is thrown out must take its first number with it, and the next pea gets two new ones.

![Figure 4. The 600 peas of the evening. The 296 blue ones lie under the curve.](figs/04-en.svg)

![Figure 5. The peas that stayed, counted in each quarter, and the same count if all peas are pushed forward. The orange lines show what the curve demands, on the right for 600 peas: 220, 267, 103 and 9.](figs/05-en.svg)

The second mistake is harder to see. The drawer for the napkins was handier, but its back wall stood at $1.5$. A piece of the curve did not fit into it. The peas do not show it, and more of them stay than before. But between the two points where the curve leaves the drawer, all strips now keep every pea, whether the curve is a little too high there or much too high. Out of $1000$ bottles the four quarters would get about $355$, $427$, $199$ and $18$. The rush after nine is flattened.

![Figure 6. The drawer for the napkins cuts off the top of the curve. The bottles then follow the lower shape.](figs/06-en.svg)

Therefore the wall is checked before the first throw: at every place it must be at least as high as the curve. If it stands too high, the times are still right. Then only more peas go back into the bowl.

## What the peas cost

The drawer is $1$ wide and $2.109$ high, so it has the area $2.109$. The area under the curve is $1$. A pea stays with the chance $\frac{1}{2.109}=0.474$. For the time until the first success there is a rule from Chapter 5: if each try succeeds with the chance $p$, one needs $\frac1p$ tries on the average. Here that is $2.11$ peas for a bottle, and about $42$ for twenty. They had needed $39$.

The mean cost is therefore the area of the drawer divided by the area under the curve. How many peas one had to throw says nothing about the time that one gets, for each new pea has the same chances as the first.

At the end Bodmur confessed that he could never remember the $20$ in his formula. Alice showed him that he may forget it. If one leaves it out, the curve becomes twenty times lower, and its top is $\frac{27}{256}=0.105$. Then the wall is set twenty times lower too. Each pea has the same second number as before, and it lies under the new curve exactly when it lay under the old one. The $20$ is there only to make the area $1$. For the peas the shape is enough.

## The road so far

![Figure 7. From the curve in the drawer to the twenty bottles.](figs/07-en.svg)

The twenty times stood on their sheet, and Bodmur fetched another one. For years he has measured how far each teacup stands from the middle of its saucer when the tray has arrived. These errors follow the hill of Chapter 6, which runs out to both sides without an end. No drawer is wide enough for that, and its area has no formula. Oliver proposed to look only at the distance and to turn the cup round afterwards. Could it be that two hills together are easier than one?

## The mathematical secret

The curve $f(x)\ge0$ stands over the piece from $0$ to $1$. The area under it is $A$. The wall $M$ is nowhere lower than the curve.

> **One pea:** take two independent fair numbers $u$ and $v$. The pea lies at $x=u$, at the height $v\,M$.
>
> **The rule:** keep $x$ if the pea lies under the curve,
>
> $$ v\,M<f(x). $$
>
> Otherwise throw both numbers away and begin again with two new ones.
>
> **What comes out:** the kept $x$ falls into each piece of the hour with the chance (area over this piece) divided by $A$.
>
> **What it costs:** $\frac{M}{A}$ peas for one value, on the average.

Read $v\,M<f(x)$ as "how far back the pea lies is less than the height of the curve at the same place". For the bottles $A=1$ and $M=\frac{135}{64}$. In books this is called *rejection sampling*. The wall need not be flat. Any curve $g$ will do from which one can already draw, if it is stretched to a curve $c\,g$ that is at every place at least as high as $f$. One draws $x$ from $g$ and keeps it with the chance $\frac{f(x)}{c\,g(x)}$; the reason is the same comparison of strips.

With many numbers at once the loss grows. Take two numbers between $-1$ and $1$ and keep them only if their squares add up to at most $1$. Then $785$ of $1000$ tries stay, for that is a disc in a square. With three numbers $524$ stay. With ten numbers only two or three of $1000$ stay; we take this count on trust. For such cases one needs a new idea, and it comes in three evenings.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Evenly under the curve | Peas in a drawer | To draw from a law without an inverse |
| Two new numbers | The pea takes its place with it | To make rare times rare |
| The wall above the curve | The drawer for the napkins | To check before the first throw |
| Area by area | 2.11 peas for a bottle | To know the cost |
| Only the shape | The forgotten 20 | To work without the total area |

## Think about it

1. In another hotel the curve of the bottles is $f(x)=2x$. How high must the wall be at least? Does a pea with the numbers $u=0.6$ and $v=0.45$ stay? How many peas does a bottle cost?
2. The small machine for the chairs shows the numbers $0$ to $7$ equally often. How does one get a fair die with six sides from it? How many turns does one throw take on the average?
3. If a pea lies too far back, Oliver now keeps its first number and draws only the second one again, until the pea fits. Which law do his times follow?

::: {.answers}
**Answers.** 1. The largest height is $2$, at $x=1$, so the wall must stand at $2$ or higher. With the wall at $2$ the pea has the height $0.9$ and the curve has $1.2$ there: it stays. The drawer has the area $2$ and the curve the area $1$, so a bottle costs two peas on the average. 2. One keeps the numbers $0$ to $5$ and throws away $6$ and $7$. The six kept numbers have equal chances. A turn is useful with the chance $\frac68$, so one needs $\frac86=\frac43$ turns on the average. 3. Each first number is kept in the end, however often he must try. So the times are spread evenly over the hour, as if there were no curve.
:::

## History notes

**A letter about two ways.** In 1947 John von Neumann wrote to Stanislaw Ulam about ways to turn evenly spread random numbers into others. The first was Ulam's own proposal, to read the curve of the areas backwards. The second was for cases in which this is hard. It takes two independent rows of numbers and accepts a value from the first if the value from the second lies below the curve. The numbers were needed for calculations at Los Alamos about neutrons, which were part of the work on nuclear weapons.

*Source: Roger Eckhardt, Stan Ulam, John von Neumann, and the Monte Carlo Method, Los Alamos Science, Special Issue 1987, pages 131 to 137, mcnp.lanl.gov.*

**A coin that is not fair.** In a lecture that was printed in 1951, von Neumann showed how rejecting repairs a bad coin. One tosses it twice. After heads and heads, or tails and tails, one rejects both tosses and tries again. Heads and then tails counts as heads, tails and then heads as tails. If the tosses are independent, both results have the same chance, even with a badly biased coin. The result, he wrote, is "rigorously unbiased", although the process is at most 25 percent as efficient as ordinary tossing.

*Source: John von Neumann, Various Techniques Used in Connection with Random Digits, National Bureau of Standards, Applied Mathematics Series 12, 1951, pages 36 to 38, mcnp.lanl.gov.*
