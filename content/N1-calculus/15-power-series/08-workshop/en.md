---
title: The Room Behind the Lamp
form: 2
quote: "Turn me a little to the left. No, my left. Now look what you have done to the hill."
by: "Handle number two"
---

The room behind the lamp was as wide as a bed and as warm as an oven. In fact there was an oven in it, and a pan on it, and next to the pan a tin of biscuits, for the keeper had not finished supper for years. On the table stood a lamp that Alice had not yet seen. It had only three wicks, and on each wick a handle.

"The big one out there does what its labels say," said the keeper. "With this one you may say it yourself. But first the biscuits."

You need a tin of biscuits (or strips of paper), a thread, a round pan and a pocket calculator. The rest you have met in the hall.

## The laboratory

### First experiment: biscuits in a row

There are two kinds of biscuits in the tin. The short ones are $1$ long, the long ones are $2$ long. Lay a row that is exactly $5$ long. In how many ways can you do this, if the order counts? Guess first, then lay them all.

![Figure 1. All rows of the length 5, sorted by the number of biscuits. Short biscuits are blue, long ones are orange.](figs/01-en.svg)

For the lengths $1,2,3,4,5$ the numbers of rows are $1,2,3,5,8$. Those are the labels of the rabbit lamp, from wick $1$ on. One can see it from the last biscuit. If it is short, a row of $4$ stands before it, and if it is long, a row of $3$. So the number for $5$ is the number for $4$ plus the number for $3$.

The lamps also say it in another way. Make a small lamp for one biscuit: $x+x^2$. Wick $1$ stands for the short one, wick $2$ for the long one. Now multiply this lamp by itself. Each pane of the window pairs a first biscuit with a second one, and the power of $x$ is the length of both together. So

$$(x+x^2)^2=x^2+2x^3+x^4$$

counts the rows of two biscuits: one has the length $2$, two have the length $3$, and one has the length $4$. The third power counts the rows of three biscuits, and so on.

| Biscuits | $x$ | $x^2$ | $x^3$ | $x^4$ | $x^5$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 | 0 | 0 |
| 2 | 0 | 1 | 2 | 1 | 0 |
| 3 | 0 | 0 | 1 | 3 | 3 |
| 4 | 0 | 0 | 0 | 1 | 4 |
| 5 | 0 | 0 | 0 | 0 | 1 |
| All | 1 | 2 | 3 | 5 | 8 |

Add all powers of $x+x^2$, beginning with $1$ for the empty row. Each term is the one before, times $x+x^2$. So this is a geometric series with $x+x^2$ in the place of $x$, and for marks near $0$ its sum is $\frac1{1-(x+x^2)}$. So the fraction of the rabbits counts biscuits as well. Now put a third kind into the tin, $3$ long. Which fraction counts these rows, and how many rows of the length $5$ are there? (The answer stands under the puzzles.)

### Second experiment: a pan, a thread and one step back

Lay a thread once around a round pan and measure it. Divide by the width of the pan. For a pan that is $24$ centimetres wide you will read $75$ or $76$ centimetres, and this gives $3.125$ or about $3.17$. So the thread does not give even two decimals of $\pi$. Can a lamp do better?

In tale 6 there was a sum with the value $\frac\pi4$. It came from the area lamp of the gentle hill $\frac1{1+x^2}$. We call the area from $0$ to $x$ here $A(x)$:

$$A(x)=x-\frac{x^3}3+\frac{x^5}5-\frac{x^7}7+\cdots$$

At mark $1$ this gives $\frac\pi4$, but mark $1$ is the edge, and there the shares are $1,\frac13,\frac15,\frac17$. They shrink so slowly that for $\pi$ itself, with an error of one millionth, one would light about a million wicks. Deep inside the ring it is different. At mark $\frac15$ each share is less than one twentieth of the share before. And there is a rule that leads from the edge to the inside:

$$\frac\pi4=A(1)=4\,A\!\left(\tfrac15\right)-A\!\left(\tfrac1{239}\right)$$

Why it holds we do not show here. We take it on trust; the tools for it come in the next chapter. But you can test it. The shares at $\frac15$ are $0.2$, then $-0.0026667$, then $0.0000640$, then $-0.0000018$. For $A\!\left(\frac1{239}\right)$ one wick is enough, $0.0041841$. Take four times the first sum, subtract this, and you have $\frac\pi4$. Four times the result is $\pi$. With two wicks at $\frac15$ the first sum is $0.1973333$, and

$$4\cdot0.1973333-0.0041841=0.7851491,$$

$$4\cdot0.7851491=3.140596.$$

The table was calculated with more decimals, so its last digit can be a little different.

| Burning wicks | $4A(1)$, at the edge | with marks $\frac15$ and $\frac1{239}$ |
|---:|---:|---:|
| 1 | 4.000 | 3.183264 |
| 2 | 2.667 | 3.140597 |
| 3 | 3.467 | 3.141621 |
| 4 | 2.895 | 3.141592 |

![Figure 2. The gentle hill. The whole area from 0 to 1 is as large as four times the blue area, less the strip from 0 to 1/239. This strip is so narrow that it looks like a line.](figs/02-en.svg)

The true number, rounded, is $3.141593$. Four wicks and one more have beaten the thread by far, because somebody took a step back from the edge. It was John Machin. A book of 1706 reports that he had calculated $\pi$ in this way to more than $100$ decimals. In 1873 William Shanks published $707$ decimals with the same rule, after years of work. Later it turned out that he had left something out, and only the first $527$ were right.

### Third experiment: a lamp with handles

The lamp on the table shows $c_0+c_1x+c_2x^2$, and you turn the three labels yourself. On the wall behind it the gentle hill $\frac1{1+x^2}$ is drawn with a dashed line. *Turn the handles so that the light is at most $\frac1{10}$ of a span away from the hill at each mark from $-1$ to $1$.* Before you begin, guess: which labels will do it?

On a screen each handle is a slider, and below the wall stands the largest distance. The button "Labels of the hill" sets the first three labels of the true hill lamp. If you have reached the goal, try to come as near as $\frac1{20}$.

::: {.play #lamp-handles}
![Figure 3. The hill (dashed) and the light of the lamp for the labels 1, 0, −1. In the middle they agree very well, and at the marks −1 and 1 they are half a span apart.](figs/03-en.svg)

On paper: the hill has at the marks $0$, $0.25$, $0.5$, $0.75$ and $1$ the heights $1$, $0.94$, $0.8$, $0.64$ and $0.5$, and to the left it is the same. Choose three labels, calculate the five heights of your lamp and look for the largest difference. With $1,0,-1$ the heights are $1$, $0.94$, $0.75$, $0.44$ and $0$, so at mark $1$ you are $0.5$ away. If the label of wick $1$ is not $0$, calculate the marks on the left too. Change one label after the other.
:::

## Puzzles

Numbers 1 to 4 repeat the tales. Numbers 5 to 8 need one idea. Number 9 is hard.

1. Four lamps have these labels on wick $n$, from wick $1$ on: $n^2$, and $5^n$, and $\frac1{(-2)^n}$, and $\frac1{n^n}$. What is the radius of each? (Tale 1.)
2. Behind a rope at mark $0.8$ stand visitors before the first lamp, which makes $\frac1{1-x}$. All of them stand between $-0.8$ and $0.8$. How many wicks are enough, so that nobody misses more than a hair, $\frac1{1000}$ of a span? (Tale 2. A calculator is allowed.)
3. The curve $\frac{x^2}{1-x^3}$ is measured at mark $0$. How large is slope number $8$, and slope number $9$? Do not take a single slope. (Tales 3 and 4.)
4. Find $\sqrt{99}$ in your head to five decimals. (Tale 5. The number $100$ is near.)
5. On the wicks $0,1,2,\ldots$ of a lamp hang the digits of $\pi$: $3,1,4,1,5,9,2,6,\ldots$. What does this lamp show at mark $0.1$? And what is its radius? (Tale 1. The digits of $\pi$ do not end in noughts only.)
6. What is $\frac13+\frac49+\frac9{27}+\frac{16}{81}+\cdots$, with $\frac{n^2}{3^n}$ as number $n$? (Tale 3. Take the slope of the first lamp, multiply by $x$, and do this once more.)
7. Look at $1+\frac12-\frac13-\frac14+\frac15+\frac16-\frac17-\frac18+\cdots$. Under which curve is this the area from $0$ to $1$? (Tales 3 and 6.)
8. A die is a lamp too: $x+x^2+x^3+x^4+x^5+x^6$, one wick for each face. In how many ways do two dice show the sum $7$, and where does this number stand? Now take two strange dice. One has the faces $1,2,2,3,3,4$, the other $1,3,4,5,6,8$. Compare all their sums with those of two common dice. (Tale 7.)
9. With a certain lamp every mark can be read. At the marks $1,\frac12,\frac13,\frac14,\ldots$ it shows $5$ spans each time. What does it show at mark $7$? (Tales 2 and 3. Look first at mark $0$.)

::: {.answers}
**Answers.**

1. $1$, $\frac15$, $2$ and $\infty$. For the first three the ratio of the labels goes to $1$, $5$ and $\frac12$ in size. For the last one take the $n$-th root, which is $\frac1n$ and goes to $0$.
2. The worst marks are near $0.8$. After $k$ wicks at most $\frac{0.8^k}{0.2}$ is missing. For $k=38$ this is $0.00104$, for $k=39$ it is $0.00083$. So $39$ wicks are enough.
3. $\frac{x^2}{1-x^3}=x^2+x^5+x^8+\cdots$. The label of wick $8$ is $1$, so slope number $8$ is $8!=40\,320$. Wick $9$ is out, so slope number $9$ is $0$.
4. $\sqrt{99}=10\left(1-\frac1{100}\right)^{\frac12}\approx10\left(1-\frac1{200}-\frac1{80\,000}\right)=9.949875$. The true value is $9.949874\ldots$.
5. At mark $0.1$ wick $n$ gives digit number $n$ behind the point, so the lamp shows $\pi$. The radius is $1$. No digit is greater than $9$, so inside of $1$ the shares are at most $9|x|^n$, and one can read. At mark $1$ the shares are the digits themselves. They do not go to $0$, because $\pi$ is not a fraction and so never ends in noughts only. (This too we take on trust until the next chapter.)
6. $\frac32$. From $\frac1{1-x}$ comes $\frac x{(1-x)^2}$ with the labels $n$, and from this comes $\frac{x(1+x)}{(1-x)^3}$ with the labels $n^2$. At $\frac13$ this is $\frac49\cdot\frac{27}8$.
7. The slope lamp has the labels $1,1,-1,-1,1,1,\ldots$. It is the lamp of the gentle hill, multiplied by $1+x$. So the curve is $\frac{1+x}{1+x^2}$. The sum comes to rest: take the terms in pairs, then the pairs change sign and shrink to $0$. By Abel's theorem it is the area, about $1.132$.
8. In $6$ ways. The square of the lamp is $x^2+2x^3+3x^4+4x^5+5x^6+6x^7+5x^8+\cdots+x^{12}$, and $6$ is the label of wick $7$. The strange dice have the lamps $x+2x^2+2x^3+x^4$ and $x+x^3+x^4+x^5+x^6+x^8$. Their product is the same polynomial. So each sum comes in just as many ways as with common dice.
9. $5$. The light has no jump, so it shows $5$ at mark $0$, and $c_0=5$. Suppose another label is not $0$, and let $c_m$ be the first one. Then the lamp shows $5+x^m\left(c_m+c_{m+1}x+\cdots\right)$. The bracket is a lamp too. It shows $c_m$ at mark $0$, and it has no jump. So near mark $0$ it stays close to $c_m$ and is not $0$. For large $n$ the mark $\frac1n$ is that near, and there $x^m$ is not $0$ either. So the lamp would show something other than $5$ at $\frac1n$, and that is false. So all the other labels are $0$, and the lamp shows $5$ everywhere.

*Three kinds of biscuits.* The fraction is $\frac1{1-x-x^2-x^3}$, with the labels $1,1,2,4,7,13,24,\ldots$, each the sum of the three before it. So there are $13$ rows of the length $5$. At mark $0.001$ the wall shows $1.001\,002\,004\,007\,013\,024\ldots$.

*The lamp with handles.* Here are four settings. The last column looks only at the marks from $-0.3$ to $0.3$.

| Labels | Largest distance, $-1$ to $1$ | Largest distance, $-0.3$ to $0.3$ |
|---|---:|---:|
| $1,\ 0,\ 0$ | 0.500 | 0.083 |
| $1,\ 0,\ -1$ | 0.500 | 0.007 |
| $1,\ 0,\ -0.5$ | 0.086 | 0.038 |
| $0.95,\ 0,\ -0.5$ | 0.050 | 0.050 |

The table looks at all marks. With the five marks on paper you may find a little less. For the labels $1,0,-0.5$ you get $0.079$, for the light is farthest away near mark $0.64$, between two of your marks.

The surprise: the true labels of the hill are no better on the whole floor than one single wick. They are measured at mark $0$, and near mark $0$ they win by far. More wicks do not help them at mark $1$ either. There the true lamp shows $1$ and $0$ in turn, and it is always half a span away. With three wicks the best labels depend on the piece of floor that you choose. The labels of a power series do not. They come from mark $0$ alone, and they stay as they are when a new wick is lit.
:::

## The notebook of the chapter

The keeper turned the pancakes, and Alice wrote the chapter on one page.

| Tale | The question | What one looks at | What comes out | Take care |
|---|---|---|---|---|
| 1. How Far Does It Shine? | Where can the lamp be read? | $\left\vert\frac{c_{n+1}}{c_n}\right\vert$, or the roots | From $-R$ to $R$, and not outside | At the edge each lamp is different |
| 2. One Step Back from the Edge | Is one number of wicks enough for all? | What is missing at the rope | Yes, for all marks up to a rope inside the ring | Not on the whole ring |
| 3. Wick by Wick | May one ask each wick alone? | $n$ against $q^n$ | Slope and area, with the same $R$ | Test the edge again |
| 4. The Curve and Its Lamp | Which lamp makes a given curve? | The slopes at one mark | $c_n=\frac{f^{(n)}(0)}{n!}$, if there is one | The valley has a lamp of noughts |
| 5. A Power That Is Not Whole | What is a power one half? | The factor $\frac{a-n}{n+1}$ | $(1+x)^a$ for $\vert x\vert<1$ | Scale large numbers first |
| 6. At the Edge of the Light | Does the walk end at the sum? | The totals $s_n$ and their weights | Yes, if the sum comes to rest | The way back is closed |
| 7. Two Lamps, One Light | What do two lamps make together? | The slanted lines | The product, up to the smaller $R$ | Not wick by wick |

::: {.verse}
**Rules of the Rope Walk**

| It shines to the left just as far as the right,
|     And then it is dark on the wall.
| But what will you read at the edge of the light?
|     Ask each of the lamps. Ask them all.
|
| Put a rope well inside, and one number will do
|     For all who are standing behind.
| Take slopes, and take areas, wick by wick too:
|     The ring stays as large, you will find.
|
| To multiply lamps, lay the panes in a square
|     And add on the slant, line by line.
| The product is right at the marks that they share,
|     Inside of the rings where both shine.
:::

## The next door

The batter had become too thick, and the keeper looked for water. He moved the oven a little from the wall, and there were four taps, one beside the other, green with age. "They are older than the lamp," he said. "I put the oven in front of them, and I have never asked what comes out."

![Figure 4. The wall behind the oven. On the first tap hangs a label with five numbers.](figs/04-en.svg)

On the first tap hung a piece of tin. Alice rubbed it clean with her sleeve and read: $1,\ 1,\ \frac12,\ \frac16,\ \frac1{24}$. The next numbers were eaten by rust, but she could guess them, for each is the one before divided by $1$, then by $2$, by $3$, by $4$. With this lamp every mark can be read, she thought. And if one asks each wick for its slope, the same lamp comes back.

She put her hand on the tap. Growth, the logarithm and the waves are functions that everybody uses, and no polynomial makes them. Perhaps such lamps could.
