---
title: Shirts within Shirts
form: 2
quote: "Kindly look inside your shirt before you complain that one is missing."
by: "Reply of the laundress to the town choir"
---

"Not beside it," said the laundress on Wednesday, with a peg between her teeth. "Into it."

She was in the drying loft with the shirts of the town choir. They were all alike, and there were far more of them than there was rope. So she had begun to button some shirts into others. A shirt can hold several shirts, hanging in a row in its front, and each of these can hold a row of its own.

Oliver handed her the next shirt and wondered how many choices she had. In how many ways can one hang up $n$ like shirts, if they may go inside one another?

## Five ways for three shirts

First we must say what counts as the same. The shirts are all alike, so it does not matter which one is outside. The order from left to right does matter, on the rope and also inside a shirt. If one shirt is empty and the one on its right holds another, that is one way. If the full one hangs on the left, that is a second way.

One shirt can hang in one way only. For two shirts there are $2$ ways, side by side or one inside the other. For three there are $5$.

![Figure 1. The five ways to hang three like shirts.](figs/01-en.svg)

An empty rope is one way to hang no shirts. The laundress writes the numbers on a line, as always: the peg gives the number of shirts, and the card gives the number of ways.

| Shirts | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Ways | 1 | 1 | 2 | 5 | ? | ? |

Oliver looked at $1,2,5$ and had the rule at once: three times the last number, minus one. It gives $3\cdot1-1=2$ and $3\cdot2-1=5$. So four shirts would have $3\cdot5-1=14$ ways, and five shirts $3\cdot14-1=41$. He sat down on the laundry basket and drew the ways for four. There were $14$ of them, exactly. Then he began on the ways for five, pulled a blanket round his shoulders, and was not seen for an hour.

## The shirt at the left end

Alice did not trust the rule. It told her what the numbers were, but it had nothing to do with shirts. She looked at a full rope and asked where one could take it apart.

Each rope with at least one shirt has a first shirt, at the left end. This shirt splits the others into two groups: those inside it, and those to the right of it. The ones inside form a row, and the ones to the right form a row. Each of these rows is again a rope full of shirts within shirts, only shorter.

![Figure 2. The first shirt splits the n others. Here k of them hang inside it, and n − k hang to its right.](figs/02-en.svg)

With four shirts, three are left when the first one hangs. Inside the first can be $0$, $1$, $2$ or $3$ of them, and the rest are on the right. Each way to fill the first shirt goes with each way to hang the rest, so we multiply. Then we add the four cases:

$$1\cdot5+1\cdot2+2\cdot1+5\cdot1=14.$$

![Figure 3. All fourteen ways for four shirts, sorted by the number of shirts inside the first one: 5, 2, 2 and 5.](figs/03-en.svg)

So Oliver's $14$ was right. For five shirts four are left, and the sum has five parts:

| Inside the first shirt | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Right of it | 4 | 3 | 2 | 1 | 0 |
| Ways | $1\cdot14$ | $1\cdot5$ | $2\cdot2$ | $5\cdot1$ | $14\cdot1$ |

Together these are $14+5+4+5+14=42$, and not $41$.

At this moment Oliver came out from behind the baskets with forty-one drawings. He had looked everywhere, he said, and there were no more. Alice went through the sheets. The way with all five shirts one inside the other was missing. Then Professor Abel asked Oliver to take off his blanket. The loft was cold, and under the blanket he was wearing five shirts, one inside the other.

Oliver's rule fitted the first four numbers, and that proves nothing. Alice's rule has a reason, for one can cut at the first shirt whatever the number of shirts is. The numbers $1,1,2,5,14,42,\dots$ are called **Catalan numbers**, and one writes $C_n$ for the number of ways with $n$ shirts. With $n+1$ shirts, $n$ are left when the first one hangs. If $k$ of them are inside, $n-k$ are on the right:

$$C_{n+1}=C_0C_n+C_1C_{n-1}+\cdots+C_nC_0.$$

::: {.verse}
**The First Shirt**

| The first shirt hangs beside the wall.
|     Look in, and count with care:
| It may hold none, it may hold all
|     The others hanging there.
|
| Take ways inside times ways beside:
|     So every case is done.
| Then add the cases you have tried,
|     From none to all but one.
:::

## A line inside itself

This rule asks for all the cards before. But look at its right side. The small numbers add up to $n$ in each term. That is the card on peg $n$ when the line is multiplied by itself, as on Monday.

Let $C$ be the line of the Catalan numbers. Alice multiplied it by itself, peg by peg: $1$, then $1+1=2$, then $2+1+2=5$, then $5+2+2+5=14$. The cards of $C\cdot C$ were the cards of $C$ once more, only without the first $1$. If one moves them one peg out and puts the $1$ back on peg $0$, one has $C$ again:

$$C=1+x\,C^2.$$

![Figure 4. The line C, the line C times C, and the same line moved by one peg with a 1 put in front. The last line is C again.](figs/04-en.svg)

In words this is what we know already. A rope is empty, that is the $1$. Or it has a first shirt, that is the $x$, and two more ropes, one inside and one to the right, that is $C\cdot C$. The label of the line would be easy to write, if only $C$ did not stand on both sides.

## The square root of a washing line

In school one solves an equation with $C$ and $C^2$ by making a full square. The professor did the same on the back of an invoice. He multiplied $C=1+xC^2$ by $4x$, took $4xC$ and $4x$ to the other sides, and added $1$:

$$\begin{gathered}4xC=4x+4x^2C^2\\1-4xC+4x^2C^2=1-4x.\end{gathered}$$

The left side is a full square, because $(1-u)^2=1-2u+u^2$, here with $u=2xC$. So the line $D=1-2xC$ has the square $1-4x$, and in this square there is no $C$ any more.

Alice wanted to see it on the pegs. In $D$ there is a $1$ on peg $0$, and after it come the Catalan numbers times $-2$: $1,-2,-2,-4,-10,-28$. In $D\cdot D$ there is $-2-2=-4$ on peg $1$. On peg $2$ there is $-2+4-2=0$, on peg $3$ there is $-4+4+4-4=0$, and on peg $4$ there is $-10+8+4+8-10=0$.

![Figure 5. The line D and its square. All cards of the square from peg 2 on are 0.](figs/05-en.svg)

So the endless line $D$, multiplied by itself, gives a line with two cards. A line whose square is $1-4x$ is called a **square root** of $1-4x$. If its first card is $1$, there is only one, because one can find its cards one after the other. Suppose we know $1$ and $-2$, and the next card is $d$. On peg $2$ of the square $1\cdot d$, $(-2)\cdot(-2)$ and $d\cdot1$ come together. This is $2d+4$ and must be $0$, so $d=-2$. In the same way each later card comes in twice, and all the rest on its peg is known. So $D=\sqrt{1-4x}$, and from $D=1-2xC$ we get the label of $C$:

$$C=\frac{1-\sqrt{1-4x}}{2x}.$$

To divide by $2x$ is allowed here, although $x$ has no inverse. On peg $0$ of $1-D$ there is a $0$, so all cards can move one peg towards the window, and nothing falls into the kitchen.

## The laundress goes along the line

A label with a root is short, but how does one read the card on peg $10$ from it? One could fill the pegs one by one, as we just did, but each card needs all the cards before it. The laundress has a trick with her hands that makes this shorter. She goes along a line, multiplies each card by the number of its peg, and hangs it one peg nearer to the window. The card on peg $0$ becomes $0$ and is taken away. The new line is called the **derivative** and is written with a small stroke, $D'$. Those who know the word from the slopes of curves will find the same rule there, but here it is only a rule for cards.

For $D$ the pegs give $1\cdot(-2)$, $2\cdot(-2)$, $3\cdot(-4)$, $4\cdot(-10)$, so $D'=-2-4x-12x^2-40x^3-\cdots$.

![Figure 6. Each card is multiplied by the number of its peg and moves one peg towards the window.](figs/06-en.svg)

The trick fits well with products. A pair of cards from the pegs $i$ and $j$ lands on peg $i+j$, so there it is multiplied by $i+j$. That is once $i$ and once $j$. The $i$ belongs to the first line and the $j$ to the second, and this gives the product rule

$$(A\cdot B)'=A'\cdot B+A\cdot B'.$$

Now take $D\cdot D=1-4x$ and apply the trick to both sides. The left side gives $D'D+DD'$, that is $2D\,D'$. The right side gives $-4$. Half of this is $D\,D'=-2$. Multiply both sides by $D$ once more: $D^2D'=-2D$. And $D^2$ is $1-4x$:

$$(1-4x)\,D'=-2D.$$

This equation can be read peg by peg. Let $d_n$ be the card of $D$ on peg $n$, and look at peg $4$. On peg $4$ of $D'$ hangs $5d_5$. On peg $4$ of $4xD'$ hangs $4$ times the card that $D'$ has on peg $3$, and this is $4\cdot4d_4$. So $5d_5-16d_4=-2d_4$, or $5d_5=14d_4$. With $d_4=-10$ it gives $d_5=-28$, as it should.

On peg $n$ the same steps give $(n+1)d_{n+1}=(4n-2)\,d_n$. For $n\ge1$ these cards are $d_{n+1}=-2C_n$ and $d_n=-2C_{n-1}$. We divide by $-2$ and by $n+1$:

$$C_n=\frac{4n-2}{n+1}\,C_{n-1}.$$

Now each card needs only the card just before it. From $14$ comes $\frac{18}6\cdot14=42$, and from $42$ comes $\frac{22}7\cdot42=132$. The factor is always less than $4$, and far out it is nearly $4$.

One can even do all the steps at once. The factor is $\frac{2(2n-1)}{n+1}$. Multiply it above and below by $n$, and it becomes $\frac{2n(2n-1)}{n(n+1)}$. If one multiplies these factors for $1,2,\dots,n$, then above stand all the numbers from $1$ to $2n$. Below stand $n!$ and $(n+1)!$. So

$$C_n=\frac{(2n)!}{n!\,(n+1)!}=\frac1{n+1}\binom{2n}n.$$

For four shirts it is $\frac15\cdot70=14$, and for ten shirts $\frac1{11}\cdot184\,756=16\,796$.

## Relatives of the shirts

A shirt that opens and closes is a pair of brackets. So the five ways for three shirts are also the five ways to write three pairs of brackets: `()()()`, `()(())`, `(())()`, `(()())`, `((()))`. If one goes up for each opening bracket and down for each closing one, one gets a path over hills that never goes below the ground. Other relatives look less alike, but each can be cut at one place into two smaller ones of its own kind, and any two can be joined at such a place. So the rule is the same.

| What is counted | Where one cuts |
|---|---|
| Shirts within shirts, $n$ of them | At the first shirt |
| Paths with $n$ steps up and $n$ down, never below the ground | At the first return to the ground |
| Ways to cut a polygon with $n+2$ corners into triangles, corner to corner | At the triangle on the bottom edge |
| Orders in which one can do the $n$ multiplications in $a_0a_1\cdots a_n$ | At the multiplication that is done last |

![Figure 7. Four families for n = 3. Each column shows one member of each family, cut in the same way: the piece is blue, the first part orange, the second green.](figs/07-en.svg)

The last family matters to computers. A matrix is a table of numbers, and tables can be multiplied too. The product of ten of them is the same in each order, but the work is not, and a program has $C_9=4862$ orders to choose from.

## The road so far

![Figure 8. From the first shirt to the formula.](figs/08-en.svg)

The choir received its shirts back in one very thick parcel. On the paper Alice had written:

::: {.verse}
**The Root of a Line**

| "Go, square yourself," said someone wise.
|     The endless line obeyed.
| The cards went out before our eyes,
|     And only two cards stayed.
|
| The square is short. The root is long
|     And goes into the mist,
| And should your choir be forty strong,
|     Its number's on the list.
:::

All day the order from left to right had counted. But the next day was pay day, and coins in a purse have no left and no right. In how many ways can one pay a bill, if only the coins count and not their order?

## The mathematical secret

> **Catalan numbers:** $C_0=1$ and $C_{n+1}=C_0C_n+C_1C_{n-1}+\cdots+C_nC_0$. They begin $1,1,2,5,14,42,132,429,1430$.
>
> **Equation of the line:** $C(x)=1+x\,C(x)^2$, so $(1-2x\,C(x))^2=1-4x$.
>
> **Derivative of a line:** for $A(x)=a_0+a_1x+a_2x^2+\cdots$ it is $A'(x)=a_1+2a_2x+3a_3x^2+\cdots$, and $(AB)'=A'B+AB'$.
>
> **Formula:** $C_n=\dfrac{4n-2}{n+1}\,C_{n-1}$ for $n\ge1$, and $C_n=\dfrac1{n+1}\binom{2n}n=\dfrac{(2n)!}{n!\,(n+1)!}$.

Read $C=1+xC^2$ as "empty, or one shirt with two smaller ropes". A family of things has the Catalan numbers if three things are true. There is exactly one empty thing. Each other thing can be cut in exactly one way into one piece and two smaller things of the family. And every two things of the family may be put together in this way. Rows of empty shirts fail the third test: they can be cut at the first shirt, but nothing may be put inside it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cut at the first shirt | One row inside, one row to the right | Find the rule |
| $C=1+xC^2$ | The line that hangs in itself | Turn the rule into one equation |
| $D=\sqrt{1-4x}$ | An endless line whose square has two cards | Solve for a whole line |
| Derivative | Each card times its peg, one peg back | Change a root into a short rule |
| $\frac1{n+1}\binom{2n}n$ | Ten shirts, $16\,796$ ways | Read one card |
| Relatives | Hills, polygons, brackets | See the same rule in other things |

## Think about it

1. How many of the $42$ ways for five shirts have only one shirt directly on the rope?
2. Oliver leaves out the order from left to right. How many ways are there then for three shirts?
3. Why can the square root of $1-4x$ not be a line with an end?

::: {.answers}
**Answers.** 1. Then the other four are all inside the first one, and that is the last case of the table: $14\cdot1=14$. 2. Four. The way with an empty shirt on the left and a full one on the right becomes the same as the way with the full one on the left. 3. If a line ends with a card $c$ on a peg $m\ge1$, then its square has $c\cdot c$ on peg $2m$, and this is not $0$. But the square $1-4x$ has nothing after peg $1$, so $2m$ would have to be $1$. If the line had only a card on peg $0$, its square would have nothing on peg $1$.
:::

## History notes

**Euler writes to a friend.** In September 1751 Leonhard Euler wrote from Berlin to Christian Goldbach about cutting polygons into triangles by diagonals. He had counted the ways and had guessed a formula. He also gave the sum of the endless series that begins $1+2x+5x^2+14x^3$, with the square root of $1-4x$ in it. The polygons soon occupied Johann Segner too. He found the rule that cuts the polygon at one triangle, and he used it for a table, in which one slip made the later numbers wrong. A summary printed with his paper praised it and gave correct numbers. It was not signed, but it was by Euler.

**A name that came late.** In China, Ming Antu met the same numbers in the 1730s, when he worked out series for the sine. His book was printed only in 1839, and the numbers in it were recognised in 1988. The name comes from Eugène Catalan, a mathematician from Bruges, who wrote about them in 1838.

*Source: I. Pak, "History of Catalan numbers", 2014. J. J. O'Connor and E. F. Robertson, "Eugène Charles Catalan", MacTutor History of Mathematics.*
