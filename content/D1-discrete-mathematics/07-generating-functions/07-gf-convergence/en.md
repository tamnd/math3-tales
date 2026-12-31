---
title: May One Put a Number In?
form: 2
quote: "The line was in good health until somebody asked it for a number."
by: "Complaint book of the wash-house, last entry"
---

The handle came from an old mangle, and Oliver had screwed it to the post at the window.

It was Saturday, and he wanted to add up a whole line at last. Whoever turns the handle chooses a number $x$. Then the card on peg $n$, with the number $a_n$ on it, weighs $a_nx^n$. A scale at the window shows what the line weighs altogether. A negative weight pulls upwards, like a balloon.

![Figure 1. The handle sets x to one half. The cards of the line of ones all have a 1, but they do not weigh the same.](figs/01-en.svg)

The laundress shook her head. All week $x^n$ had been the name of a peg, and nobody had asked how much $x$ is. "You need not add at all," said Oliver. "It's on the label." The line of ones has the label $\frac1{1-x}$. So the scale has to show the value of the label, whatever number one sets. Is that so?

## First one half, then two

First he set $x=\frac12$. The label says $\frac1{1-\frac12}=2$. The cards weigh $1,\frac12,\frac14,\frac18,\dots$, and Alice wrote down the running totals: $1$, then $1\frac12$, then $1\frac34$, then $1\frac78$. What is missing to $2$ is always just as much as the last card weighs. So the totals come as near to $2$ as one likes, and they never pass it. The label was right.

![Figure 2. The weights for x = 1/2, one after the other. Each card fills half of the gap that is left.](figs/02-en.svg)

Then he set $x=2$. The label says $\frac1{1-2}=-1$. So the line would pull upwards, and Oliver held on to the post. But the cards weighed $1,2,4,8,16,\dots$ The line groaned, sank into the canal and tore. For an hour they fished for cards.

| Cards up to peg | 0 | 1 | 2 | 3 | 4 | Label |
|---|---:|---:|---:|---:|---:|---:|
| $x=\frac12$ | $1$ | $1.5$ | $1.75$ | $1.875$ | $1.9375$ | $2$ |
| $x=-1$ | $1$ | $0$ | $1$ | $0$ | $1$ | $\frac12$ |
| $x=2$ | $1$ | $3$ | $7$ | $15$ | $31$ | $-1$ |

What had gone wrong? If the cards up to peg $n$ are multiplied by $1-x$, all but two cancel, and one has

$$1+x+x^2+\cdots+x^n=\frac{1-x^{n+1}}{1-x}.$$

This is true for each number except $1$. (For $x=1$ each card weighs $1$, and the totals $1,2,3,4,\dots$ grow without end.) But the label has no $x^{n+1}$ in it. One may leave this out only if it goes to $0$ far out, and that happens for $-1<x<1$ and for no other number. For $x=2$ it is the piece left out that sinks the line. For $x=-1$ it jumps to and fro between $1$ and $-1$, and the scale never comes to rest.

So we say: a line **holds** at the number $x$ if its running totals go to one number. This number is then the value of the line at $x$. If they do not, the line **tears** there. In books the line *converges* in the first case and *diverges* in the second.

![Figure 3. The running totals for x = −1 and for x = 2. In both cases they do not go to one number.](figs/03-en.svg)

::: {.verse}
**The Handle**

| He set a half. The line held fast.
|     The scale crept near to two.
| Each card weighed half of what the last
|     Had weighed, and so it grew.
|
| He set a two. "It's minus one,"
|     The label said. Not so!
| It tore, and cards flew in the sun
|     And fell down far below.
:::

## How far one may turn

So lines tear at $1$, Oliver wrote into the complaint book. Alice hung up the line of the paver, $1,1,2,3,5,8,13,\dots$ with the label $\frac1{1-x-x^2}$, and turned slowly. At $x=\frac1{10}$ the scale showed

$$1+0.1+0.02+0.003+0.0005+\cdots=\frac{100}{89}=1.1235955\ldots$$

One can read the first cards in the digits. But this line tore long before $1$.

What decides is how the weight changes from one peg to the next. The weight on peg $n+1$ is the weight on peg $n$ times $\frac{a_{n+1}}{a_n}\cdot x$. Let the quotients $\frac{a_{n+1}}{a_n}$ go to a number $L$ far out. Then far out each card weighs nearly $Lx$ times as much as the one before it. If $Lx$ lies between $-1$ and $1$, the line behaves like the line of ones with a small turn, and it holds. If $Lx$ is greater than $1$ or less than $-1$, the weights grow in size, and it tears. So what counts is the size of $L$ without its sign, and the border is at $|x|=\frac1{|L|}$.

For the paver the quotients are $1,2,1.5,1.667,1.6,1.625$, and as we saw on Tuesday they go to the golden ratio $1.618\ldots$ So his line holds up to $\frac1{1.618\ldots}=0.618\ldots$

Each line has such a border $R$, even if the quotients go nowhere. Take the cards $1,2,1,2,1,2,\dots$ Their quotients jump between $2$ and $\frac12$. At $x=1$ no card weighs more than $2$. At $x=\frac12$ the card on peg $n$ then weighs at most $2\cdot\left(\frac12\right)^n$. That is twice as much as on the line of ones, which holds at $\frac12$. So this line holds there too.

The same works for each line. Suppose that at some number $r>0$ no weight is greater in size than a fixed number $K$. Now turn back to an $x$ nearer to $0$. There the card on peg $n$ weighs in size at most $K\cdot q^n$ with $q=\frac{|x|}r$, and $q$ is less than $1$. So the line holds at each such $x$. The border $R$ is called the **radius of convergence**: the line holds for each $|x|<R$, and it tears for each $|x|>R$. At $R$ and $-R$ themselves there is no common rule.

| Line | Cards | Quotients go to | Border $R$ |
|---|---|---:|---:|
| Line of ones | $1,1,1,1,1$ | $1$ | $1$ |
| Powers of two | $1,2,4,8,16$ | $2$ | $\frac12$ |
| The paver's paths | $1,1,2,3,5$ | $1.618\ldots$ | $0.618\ldots$ |
| Shirts within shirts | $1,1,2,5,14$ | $4$ | $\frac14$ |
| One basket, $E$ | $1,1,\frac12,\frac16,\frac1{24}$ | $0$ | none |
| All orders, undivided | $1,1,2,6,24$ | grow without end | $0$ |

![Figure 4. Where each line holds. For E there is no border, and the line with the cards n! holds only at 0. The open circles say nothing about the ends themselves.](figs/04-en.svg)

## The border is on the label

Now look at the label of the paver. Its bottom part is $1-x-x^2$, and this is $0$ at $x=0.618\ldots$ There the label has no value, and just there is the border of the line. This is so for each fraction: the border is as far from $0$ as the nearest zero of the bottom, once nothing more can be cancelled. The proof needs more calculus than we have here, so we take this rule on trust.

One example looks like an exception. The line $1-x^2+x^4-\cdots$ of $\frac1{1+x^2}$ tears at $1$, although $1+x^2$ is never $0$ on the number line. But there are also the complex numbers, which fill a whole plane. One of them is $i$, with $i\cdot i=-1$. So $1+x^2$ is $0$ at $i$ and at $-i$, and both have the distance $1$ from $0$.

![Figure 5. The label of the paver as a curve, and the running totals up to peg 3 and up to peg 8. At 0.618 the curve goes up without end.](figs/05-en.svg)

This is useful to anyone who wants to know how a count grows. One looks for the nearest zero $R$, and far out the cards grow from peg to peg nearly by the factor $\frac1R$, if the quotients go to a number at all.

## What holds inside

Inside the border, a line is a function, and sums and products of lines are sums and products of their values. And if two lines have the same values near $0$, they have the same card on each peg. These two facts belong to the calculus, and we take them from there without a proof.

They pay at once. On Wednesday $C=1+xC^2$ had to be solved for the line of the Catalan numbers. For a number $x$ this is a quadratic equation, and it has two solutions, with a plus and with a minus before the root. At $x=0.1$ they are $8.873$ and $1.127$. The scale shows $1+0.1+0.02+0.005+0.0014+\cdots$, and that goes to $1.127$. So the minus is right. Near $0$ a line weighs little more than its card on peg $0$, and the other solution grows without end there.

![Figure 6. The two solutions of C = 1 + xCC for x up to 1/4. The dots are what the scale shows for five numbers x.](figs/06-en.svg)

Two more small sums. A fair coin is thrown until heads comes up. This takes one throw with chance $\frac12$, two throws with chance $\frac14$, three with $\frac18$. In $1000$ rounds, about $500$ take one throw, $250$ take two, $125$ take three. So the mean number of throws is $1\cdot\frac12+2\cdot\frac14+3\cdot\frac18+\cdots$ That is the line $x+2x^2+3x^3+\cdots=\frac x{(1-x)^2}$ at $x=\frac12$, and its label gives $\frac12:\frac14=2$. Since $\frac12$ lies inside the border $1$, one may trust it.

And the hooks of Friday? The share of the orders with no shirt on its own hook was the running total of $1,-1,\frac12,-\frac16,\dots$ Those are the weights of $E$ at $x=-1$. $E$ has no border, so the totals go to a number, $E(-1)$. The value $E(1)=1+1+\frac12+\frac16+\cdots=2.71828\ldots$ is called $e$, and $E(1)\cdot E(-1)=1$. So the share goes to

$$E(-1)=\frac1e=0.36788\ldots$$

It never gets there. The cards change their sign and get smaller, so each total jumps over the goal: with $4$ shirts it is a little too high, with $5$ a little too low.

![Figure 7. The share for 0 to 7 shirts. It jumps over 1/e each time, and each jump is smaller.](figs/07-en.svg)

## The road so far

![Figure 8. From the handle to the hooks.](figs/08-en.svg)

There remained the line of all orders, $1+x+2x^2+6x^3+24x^4+\cdots$ It tears at each number except $0$. At $x=\frac1{10}$ the weights get smaller at first, but from peg $10$ on they grow and grow. Oliver wanted to throw this line away. The laundress hung it up again without the handle. One can add it, multiply it and even divide by it: its inverse begins $1,-1,-1,-3,-13$. Nobody needs to know for this what $x$ is. Then she unscrewed the handle and gave it back to the mangle.

::: {.verse}
**Name or Number**

| As long as x is just a name,
|     You hang up what you please.
| Put in a number, and the same
|     Old line may break with ease.
|
| Turn less than R: the scale will rest.
|     Turn more: the line will tear.
| And if you turn to R, it's best
|     To test what happens there.
|
| The nearest zero down below
|     Says where the line gives way,
| And also how the cards will grow
|     On pegs far, far away.
:::

On Sunday nobody washes. The loft is free, and there are paper strips, coins and two dice in it. What can one find out there with one's own hands?

## The mathematical secret

> **Radius of convergence:** for each line $\displaystyle\sum_{n\ge0}a_nx^n$ there is a border $R$, a number $\ge0$ or $\infty$. The sum has a value for each $x$ with $|x|<R$ and no value for each $x$ with $|x|>R$. For $|x|=R$ one must look at each line.
>
> **Quotients:** if $\left|\dfrac{a_{n+1}}{a_n}\right|$ goes to $L$, then $R=\dfrac1L$. For $L=0$ it is $R=\infty$, and if the quotients grow without end, $R=0$.
>
> **Fractions:** for a fraction of two polynomials with no common factor, and with a bottom that is not $0$ at $x=0$, $R$ is the distance from $0$ to the nearest zero of the bottom. Complex zeros count too. (Taken on trust here.)
>
> **Inside the border** the value of a sum or a product of lines is the sum or the product of the values. Lines with the same values near $0$ have the same cards.
>
> **Examples:** $\dfrac1{1-x}$ holds for $|x|<1$. $E(x)=\displaystyle\sum_{n\ge0}\frac{x^n}{n!}$ holds for each $x$, $E(1)=e$, and $\dfrac{W_n}{n!}$ goes to $\dfrac1e$.

$|x|$ is the distance of $x$ from $0$, and $\infty$ in the place of $R$ means that there is no border. "Has a value" means: the running totals go to one number.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Put a number in | A handle and a scale | Turn a line into a function |
| Radius $R$ | How far one may turn | Know when the label tells the truth |
| Quotients | Each card compared with the one before | Find $R$ from the cards |
| Nearest zero | The curve that goes up without end | Find $R$ from the label, and so the growth |
| $R=0$ | The line without the handle | See that lines need no numbers |
| $\frac1e$ | A share that jumps over its goal | Many shirts, none on its own hook |

## Think about it

1. The line with the cards $1,3,9,27,\dots$ has the label $\frac1{1-3x}$. What is its $R$, and what does the scale show at $x=\frac16$ and at $x=\frac12$?
2. How far does the line of $\frac1{(1-2x)(1-3x)}$ hold, and by what factor do its cards grow far out?
3. With $7$ shirts, is the share of the orders with none on its own hook higher or lower than $\frac1e$?

::: {.answers}
**Answers.** 1. $R=\frac13$. At $\frac16$ the label gives $\frac1{1-\frac12}=2$, and this is right. At $\frac12$ the label gives $-2$, but the line tears, since the weights $1,\frac32,\frac94,\dots$ grow. 2. The zeros are $\frac12$ and $\frac13$. The nearest is $\frac13$, so $R=\frac13$, and the cards grow nearly by the factor $3$. 3. Lower. The last card, $-\frac1{7!}$, has a minus, and so the total has just jumped below the goal, as with $1$, $3$ and $5$ shirts.
:::

## History notes

**The world out of nothing.** Guido Grandi was a monk and a professor in Pisa. In a book of $1703$ he put $x=1$ into $\frac1{1+x}=1-x+x^2-x^3+\cdots$ On the left he got $\frac12$. On the right he got $1-1+1-1+\cdots$, and if one takes the terms in pairs, that is $0+0+0+\cdots$ In his first draft he wrote that this shows how God could make the world out of nothing. The censor let the mathematics pass, but this remark had to go. In the second edition of $1710$ Grandi was allowed to print it.

*Source: J. J. O'Connor and E. F. Robertson, "Luigi Guido Grandi", MacTutor History of Mathematics.*
