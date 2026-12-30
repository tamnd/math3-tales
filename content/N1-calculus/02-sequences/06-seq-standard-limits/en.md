---
title: The Pilot's Little Book
form: 2
quote: "They have never finished the cake. My whole family lives on the rest."
by: "A mouse in the kitchen of the inn"
---

Palsev's book had been in the river four times, and it was drying over the stove between two socks.

It was the size of a matchbox. On each page stood one sequence, and next to it the place where it goes. These were her neighbours for the fog: when she met a formula that she did not know, she looked for two old friends in the book, one on each side. "Four pages are enough for most weather," she said. "A fifth would not fit into the pocket."

On the table stood a cake. A card was stuck in it with a fork, and it was the rule of the house: *One guest each day. The guest eats half of what is there.* The guest was Oliver, and he read the card twice.

![Figure 1. The cake on the first days. Each day half of the rest is eaten.](figs/01-en.svg)

## Page one: the slow ones

The first page was easy to read, except for a spot of fish oil. There stood $\frac1n$, the lamp of the first evening, which goes to 0. Below it stood $\frac1{n^2}$, $\frac1{n^3}$ and so on. They are between 0 and $\frac1n$, so the squeeze takes them to 0 too. Alice recognized the geese.

At the bottom stood $\frac1{\sqrt n}$, and next to it: *lazy.* If one wants it to be less than 0.01, one has to wait until $n$ is above 10,000. But it comes. Each of these sequences is one divided by something that passes every number.

## Page two: the cake

After $n$ days there is $\left(\frac12\right)^n$ of the cake left. It had weighed one kilogram. After ten days it is about a gram, and after twenty days about a milligram, which one eats with tweezers. That this goes to 0 surprised nobody at the table.

But next to it lay a cheese, and from it each guest cuts only a tenth. So 0.9 of it is left each day. Does it disappear as well? One could think that a guest who is so polite never gets anywhere.

| Days $n$ | 1 | 5 | 10 | 20 | 50 |
|---|---|---|---|---|---|
| Cake $0.5^n$, rounded | 0.5 | 0.031 | 0.001 | 0.000001 | almost nothing |
| Cheese $0.9^n$, rounded | 0.9 | 0.59 | 0.349 | 0.122 | 0.005 |

![Figure 2. What is left of the cake and of the cheese. The cheese only needs more time.](figs/02-en.svg)

The table looks good for the mice. A reason would be better, and it must work for 0.999 too. Palsev turned the page over. It is easier to see that something grows than that something shrinks, so she looked at $\frac1{0.9}=\frac{10}9$. This is a bit more than 1, namely $1+\frac19$. How big does $\left(1+\frac19\right)^n$ get?

Think of money in a bank. It starts with 1, and each day it gets a ninth **of what is there**. There is always at least the first 1, so each day at least $\frac19$ is added. After $n$ days there is at least $1+\frac n9$. For any growth $h$ in place of $\frac19$ this reads

$$(1+h)^n\ge1+nh.$$

It is called **Bernoulli's inequality**. The right side is the interest without the interest on the interest. It is much too small, but it is a neighbour on the right side.

![Figure 3. The growth with h = 0.25. The real amount is never below the staircase with equal steps.](figs/03-en.svg)

And the staircase with equal steps passes every number, like the raft without a rope. So for the cheese

$$0.9^n\le\frac1{1+\frac n9}=\frac9{9+n}.$$

The right side goes to 0, and the cheese is squeezed. After 90 days it promises less than $\frac1{11}$. The truth is less than a ten-thousandth. The bound is rough, but it needs no table and it holds for all days.

The same trick works for each $r$ between 0 and 1, because $\frac1r$ is then $1+h$ with some positive $h$. If $r$ is negative, as $-0.9$, the sign jumps, but the size goes to 0 all the same. And outside?

| $r$ | What $r^n$ does |
|---|---|
| between $-1$ and 1 | goes to 0 |
| 1 | stays 1 |
| $-1$ | jumps: $-1,1,-1,1$ |
| above 1 or below $-1$ | is not bounded, by Bernoulli |

::: {.verse}
**Half a Cake**

| "Take half of what is there," she said.
| I ate, and dreamed of cake in bed.
| Next day again I took my half,
| And thought I heard the baker laugh.
|
| On day eleven, with a lens,
| I shared the crumb among nine hens.
| They left one half, as good hens do,
| And there is half of that for you.
:::

## Page three: roots that calm down

The third page had $\sqrt[n]{1000}$. This is the number that gives 1,000 when one multiplies it by itself $n$ times. For $n=3$ it is 10. For $n=10$ it is about 1.995, for $n=100$ about 1.072, and for $n=1000$ about 1.007. It goes to 1.

Bernoulli knows why. Write the root as $1+h$. Then $1000=(1+h)^n\ge1+nh$, so $h$ is at most $\frac{999}n$. A thousand has to be reached in $n$ steps, and with many steps each one may be tiny. The same is true for each fixed number $c>0$, in place of 1,000.

![Figure 4. The roots of 1,000. The more steps there are, the nearer each step is to 1.](figs/04-en.svg)

## Page three, lower half: a tug of war

Then Oliver saw $\sqrt[n]{n}$. He laughed, because here the number under the root grows too. The root pulls down and the $n$ below it pulls up, and he bet a plate on the $n$. The first trials were on his side.

| $n$ | 1 | 2 | 3 | 4 | 5 | 10 | 100 | 1,000 |
|---|---|---|---|---|---|---|---|---|
| $\sqrt[n]n$, rounded | 1 | 1.414 | 1.442 | 1.414 | 1.380 | 1.259 | 1.047 | 1.007 |

Up to 3 it rises. After that it falls and falls, and goes to 1. Oliver washed the plate.

![Figure 5. The root wins. The largest value is at n = 3, and then it goes down towards 1.](figs/05-en.svg)

Can Bernoulli prove it? Write $\sqrt[n]n=1+h$ again. He gives $n\ge1+nh$, so $h\le\frac{n-1}n$. This is almost 1 and no help at all. He threw away the interest on the interest, and here we need it.

So multiply out. In $(1+h)^n$ there are $n$ brackets, and from each one takes the 1 or the $h$. If one takes the $h$ from exactly two brackets, one gets $h^2$. This can be done in as many ways as there are **pairs** of brackets: $\frac{n(n-1)}2$. For five brackets there are ten pairs.

![Figure 6. Five brackets and their ten pairs. Each pair gives one h².](figs/06-en.svg)

All other terms are positive, so we may drop them:

$$n=(1+h)^n>\frac{n(n-1)}2\,h^2,\qquad\text{so}\qquad h^2<\frac2{n-1}.$$

Now $h$ is less than $\sqrt{\frac2{n-1}}$, and this goes to 0. For $n=201$ it says: less than 0.1. (The truth is about 0.027.) The tug of war is decided, because the number of pairs grows like $n^2$, and $n$ alone cannot stand against it.

## Page four: the tortoise and the interest

The last page was about races. On one track runs a power like $n^2$, on the other a growth like $2^n$. Who is ahead? Look at the quotient $\frac{n^2}{2^n}$:

| $n$ | 1 | 2 | 3 | 4 | 5 | 10 | 20 |
|---|---|---|---|---|---|---|---|
| $\frac{n^2}{2^n}$ | 0.5 | 1 | 1.125 | 1 | about 0.78 | about 0.098 | about 0.0004 |

![Figure 7. The quotient first rises, and after n = 3 the growth takes over.](figs/07-en.svg)

Again it begins in the wrong direction. The reason for the end is the trick with the pairs, one step further. In $2^n=(1+1)^n$ take three brackets at a time. There are $\frac{n(n-1)(n-2)}6$ **triples**, and this number grows like $n^3$. So $\frac{n^2}{2^n}$ is at most something like $\frac{6}{n}$, and it goes to 0. If the power is $n^{10}$, one takes eleven brackets at a time. There is always one more than the power has.

How long can the wrong direction last? Palsev had one more line for this, underlined: $\frac{n^{10}}{1.1^n}$. At $n=10$ it is about 4 billion. At $n=105$ it is about 7 million billion, and whoever stops there would swear that it grows for ever. That is its peak. At $n=1000$ it is about 0.000000000004.

![Figure 8. The quotient of the tenth power and 1.1ⁿ, compared with its peak at n = 105. The first hundred terms say the opposite of the truth.](figs/08-en.svg)

So a table can lie for a hundred lines. This is why the book gives reasons.

## How to use the book

Take $\frac{3\cdot2^n+n^2}{2^n+5}$. The strongest runner is $2^n$, so divide by it:

$$\frac{3+\frac{n^2}{2^n}}{1+5\cdot\left(\frac12\right)^n}\to\frac{3+0}{1+0}=3.$$

Page four took care of the top, page two of the bottom, and the rules of the washing line did the rest. This is how most limits are found: one looks for the strongest part, divides by it, and meets old friends.

## The road so far

![Figure 9. Four pages, and two tricks that prove them.](figs/09-en.svg)

Bernoulli counts the first interest only, and that is enough for powers and for roots of a fixed number. For $\sqrt[n]n$ and for the races one counts pairs, triples or more. And the first terms prove nothing.

Behind page four there was something after all. It was the cover, and on the cover, in pencil, one more lamp. Next to it stood no number, but an arrow that pointed up, and the words: *I hung it on a kite.* Where does a lamp go that comes near to nothing?

## The mathematical secret

> **The four pages.** For a fixed $k=1,2,3,\ldots$ and fixed numbers $r$ and $c>0$:
>
> $$\frac1{n^k}\to0,\qquad r^n\to0\ \text{ if }|r|<1,$$
>
> $$\sqrt[n]c\to1,\qquad\sqrt[n]n\to1,$$
>
> $$\frac{n^k}{r^n}\to0\ \text{ if }r>1.$$
>
> **Bernoulli's inequality.** For $h\ge0$ and $n=1,2,3,\ldots$
>
> $$(1+h)^n\ge1+nh.$$

How to read the signs: $r^n$ is $r$ multiplied by itself $n$ times. The root $\sqrt[n]c$ is the positive number whose $n$-th power is $c$. The number $k$ is fixed, while $n$ runs. In $n^k$ the running number is below, and in $r^n$ it is above, and that decides the race.

**Proof of Bernoulli's inequality.** For $n=1$ both sides are $1+h$. If it is true for $n$, multiply by $1+h$:

$$(1+h)^{n+1}\ge(1+nh)(1+h)=1+(n+1)h+nh^2\ge1+(n+1)h.$$

**Proof for** $r^n$. For $r=0$ all is 0. Else write $\frac1{|r|}=1+h$ with $h>0$. Then $|r^n|=\frac1{(1+h)^n}\le\frac1{1+nh}<\frac1{nh}$, and this goes to 0.

**Proof for** $\sqrt[n]c$. If $c\ge1$, the root is $1+h_n$ with $0\le h_n\le\frac{c-1}n\to0$. If $c<1$, then $\frac1c>1$, and $\sqrt[n]c$ is one divided by $\sqrt[n]{1/c}$, which goes to $\frac11=1$.

**Proof for** $\frac{n^k}{r^n}$. Write $r=1+h$. From all products with $k+1$ times the $h$ we get, for $n>2k$,

$$r^n>\frac{n(n-1)\cdots(n-k)}{(k+1)!}\,h^{k+1}>\left(\frac n2\right)^{k+1}\frac{h^{k+1}}{(k+1)!},$$

because each of the $k+1$ factors is more than $\frac n2$. So $\frac{n^k}{r^n}$ is less than a fixed number divided by $n$. Here $(k+1)!$ is $1\cdot2\cdots(k+1)$, the number of orders of $k+1$ things.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $r^n\to0$ for $\lvert r\rvert<1$ | Half of the cake, a tenth of the cheese | See that what shrinks by a fixed part disappears |
| Bernoulli's inequality | A staircase with equal steps | Turn growth into a simple neighbour |
| $\sqrt[n]c\to1$ | 1,000 in many small steps | Forget a fixed factor under a root |
| $\sqrt[n]n\to1$ | The tug of war | Know that the root is stronger than $n$ |
| Pairs of brackets | Five points and ten lines | Get more when Bernoulli is too weak |
| $\frac{n^k}{r^n}\to0$ | A peak at 105, then almost nothing | Know who wins, whatever the start says |

## Think about it

1. After how many days does Bernoulli promise that less than 0.01 of the cheese is left? When is it really so? (Use a calculator.)
2. Where does $\sqrt[n]{5n}$ go?
3. Where does $\frac{n^3+2^n}{3^n}$ go?

::: {.answers}
**Answers.** 1. The bound $\frac9{9+n}$ is less than 0.01 for $n$ above 891, so from day 892 on. Really it is so from day 44 on: $0.9^{43}$ is about 0.0108 and $0.9^{44}$ about 0.0097. 2. It is $\sqrt[n]5\cdot\sqrt[n]n$, and both parts go to 1, so it goes to 1. 3. Split it: $\frac{n^3}{3^n}+\left(\frac23\right)^n$. Page four and page two send both parts to 0, so it goes to 0.
:::

## History notes

**A book of which only the praise is left.** Omar Khayyam lived in Persia about nine hundred years ago. He is famous for his poems, but in his algebra he also tells of another work of his. There he had shown how to find the sides of "the square-square, quatro-cube, cubo-cube" and so on "to any length", which means the fourth root, the fifth, the sixth and all others. This, he says, "has not been made before now". The work is lost. Historians think that he used the expansion of $(1+h)^n$ into all its products, the same one from which Palsev took her pairs.

*Source: J. J. O'Connor and E. F. Robertson, "Omar Khayyam", MacTutor History of Mathematics Archive, University of St Andrews.*

**A race that frightened a country.** In 1798 Thomas Malthus wrote: "Population, when unchecked, increases in a geometrical ratio. Subsistence increases only in an arithmetical ratio." He took Britain with 7 million people and let them double in each 25 years: 14, 28, 56, 112 million. For the food he allowed the same step each time, enough for 14, 21, 28, 35 million. The mathematics of this race is Bernoulli's staircase, and it is right. The assumptions were less sure. Since then harvests have grown much faster than he thought possible, and families in many countries have become smaller.

*Source: T. R. Malthus, "An Essay on the Principle of Population", 1798, Project Gutenberg.*
