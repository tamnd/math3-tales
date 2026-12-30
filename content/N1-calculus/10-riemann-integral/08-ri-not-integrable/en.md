---
title: The Meadow Nobody Could Buy
form: 2
quote: "It is a small bed. But I have never got to the end of weeding it."
by: "Professor Abel, with a watering can"
---

The last place on the list was one metre long and one metre deep. It had a fence, a gate as high as a shoe box and a watering can, and it belonged to Professor Abel. "My trial bed," he said, and he asked everybody to roll up their sleeves before they leaned over it.

From the road the bed looked green all over. From nearby one saw that it had an order. At each place whose distance from the gate is a fraction of a metre, such as $\frac12$, $\frac13$, $\frac23$ or $\frac14$, and also at $0$ and at $1$, there lay a blade of grass one metre long, from the road to the back fence. At all other places the earth was bare. No shop sells such blades, because they have a length but no width at all. So this is a bed to think about, and one can weed it only in one's head.

The depth of the green is therefore $1$ at each fraction and $0$ everywhere else. This rule is called **Dirichlet's function**. It is the first piece of land on our river that has no integral.

![Figure 1. The bed with its blades. Only the fractions with a bottom of at most 16 are drawn. In truth there is a blade at each fraction.](figs/01-en.svg)

First the riddle of the two sums. Both had cut the metre into ten strips. Alice had put her cushion at the first post of each strip, at $0$, $0.1$, $0.2$ and so on. These are fractions, and so she measured one metre each time. Oliver does not like to sit on a post. From each post he had moved on by the diagonal of a small tile with sides of one centimetre. This diagonal is $\sqrt2$ centimetres long, about $1.414$, and $\sqrt2$ is not a fraction. Then his seats were no fractions either. For if a post plus the diagonal were a fraction, one could take the post away again, and the diagonal alone would be a fraction. So Oliver sat on bare earth ten times.

| Equal strips | Alice's seats | Her sum | Oliver's seats | His sum |
|---:|---|---:|---|---:|
| 10 | at the posts | 1 | the diagonal of a 1 cm tile further on | 0 |
| 100 | at the posts | 1 | the diagonal of a 1 mm tile further on | 0 |
| 1000 | at the posts | 1 | the diagonal of a 0.1 mm tile further on | 0 |

![Figure 2. The same ten strips with other seats. On the left Alice's sum, on the right Oliver's.](figs/02-en.svg)

## In every strip there is both

"Then we need finer posts," said Mrs Rood. They had helped on every piece of land so far.

But take any strip at all, however narrow. It contains a fraction. For if it is wider than two thousandths of a metre, then at least two of the thousandths fall into it, because they are only one thousandth apart. If it is narrower, one takes millionths, or something finer still. And it contains a bare place. From the left one of these two fractions one goes on by the diagonal of a tile, and the tile may be so small that one stays inside the strip.

So each strip of each row of posts has a place of depth $0$ and a place of depth $1$. Alice's board must not be deeper than the shallowest place, so it has no area at all. Mrs Rood's sheet must reach the deepest place, so it goes to the back fence. For every row of posts

$$\text{boards}=0,\qquad\text{sheets}=1.$$

![Figure 3. A narrow strip under a glass, and a narrower strip in it under a stronger glass. Each time there are blades and bare places.](figs/03-en.svg)

Now remember the bet. Somebody names a difference, and there must be posts for which the sheets have less than this much more than the boards. Here somebody names half a square metre and has won, because the doubt is a whole square metre, whatever the posts are. So the bed is **not integrable**. The man from the Road Office had his form with him. From inside the bed was worth nothing, from outside three pennies, and there was no line on the form for that.

## One blade after the other

"How does one plant a thing like this?" asked Mrs Rood.

One after the other. The professor had a list, ordered by the lower number of the fraction: $0$, $1$, $\frac12$, $\frac13$, $\frac23$, $\frac14$, $\frac34$, $\frac15$ and so on. In this list each fraction has its turn at some time. He had needed one day for the first blade, half a day for the second, a quarter of a day for the third, and so after two days they were all in.

Suppose we had come by after the fifth blade. Then the bed is bare except at five places. We put a strip one millimetre wide around each of them. Only there the sheets are not empty, and they cover at most $5$ thousandths of a square metre. With narrower strips it is less, as little as anybody asks. So this bed has an integral, and it is $0$. The same works for a thousand blades and for each finite number.

| Blades in the bed | 5 | 1000 | a million | all |
|---|---:|---:|---:|---:|
| Integral | 0 | 0 | 0 | none |

Each bed on the way could be measured, and always with the same result. The bed that comes out in the limit can't. So a limit of functions with an integral need not have an integral.

![Figure 4. The bed after 5, 12 and 40 blades, and after all of them. The integral is 0 three times, and then there is none. The last bed cannot be drawn, and the plain green only stands for it.](figs/04-en.svg)

## Shorter blades

Is it the fault of the many jumps? At each fraction the depth jumps up to one metre and down again, and there are infinitely many fractions. The professor had a second bed, and it speaks against this. There a blade is the shorter, the larger the lower number of its fraction is. At $\frac12$ it is half a metre long, at $\frac13$ and $\frac23$ a third, at $\frac{5}{7}$ a seventh. At $0$ and $1$ it is one metre long. The fractions must be in lowest terms, so $\frac24$ counts as $\frac12$. This is **Thomae's function**. Here too the depth jumps at every fraction, because each blade has some length, and there is bare earth as near to it as you like.

And yet the bet can be won on it. The boards are $0$ as before. Let somebody name a fifth of a square metre. How many blades are longer than ten centimetres? Only those with a lower number from $1$ to $9$, and that makes $29$ blades. Alice puts each of them into a strip of its own, three millimetres wide. All these strips together are at most $87$ millimetres wide, and the sheets over them are at most one metre deep. In the rest of the bed no blade is longer than ten centimetres. So the sheets have at most

$$0.087\cdot1+1\cdot0.1=0.187$$

square metres, and this is less than a fifth.

![Figure 5. The second bed. Only 29 blades are longer than ten centimetres. Each gets a narrow strip, drawn here wider than three millimetres, and everywhere else a low sheet is enough.](figs/05-en.svg)

If somebody names less, she draws the line lower than ten centimetres. Above any such line there are only finitely many blades, and finitely many strips can be made as narrow as she needs. So the second bed has an integral, and it is $0$.

## Ribbons

What is the difference between the two beds? The blades lie at the same places. Let us see first how much room these places take.

Take the professor's list and a pair of scissors. The first blade gets a ribbon five centimetres wide, laid across its place on the road. The second gets one of two and a half centimetres, the third half of that, and so on. What is still missing from ten centimetres is always as much as the last ribbon, so all of them together never make more than ten. And no fraction is left out, since each one has its turn in the list. If one begins with half a centimetre, all the fractions are covered with one centimetre of ribbon.

A set of places that can be covered like this, with a list of ribbons whose widths together are as small as one likes, **has measure zero**. The fractions lie so close together that no strip is free of them, and still they have measure zero. For a whole metre this can't be done: ribbons that cover it are together at least one metre wide. This sounds natural, but for infinitely many ribbons it needs a proof, and we take it on trust.

![Figure 6. The ribbons for the first blades of the list, each half as wide as the one before. Put side by side, they never make more than ten centimetres.](figs/06-en.svg)

Now we ask in each bed where the depth jumps. In the second bed it jumps at the blades. At a bare place it does not. Take the place $\frac{\sqrt2}2$, about $0.7071$. The nearest blade longer than ten centimetres lies at $\frac57$, more than seven millimetres away. So within seven millimetres nothing is longer than ten centimetres, and for one centimetre or one millimetre there is such a distance too, because only finitely many blades are longer. In the first bed, however, there are blades of a full metre as near as you like to each bare place. There the depth jumps everywhere.

This decides it. Henri Lebesgue proved: **a bounded piece of land has an integral exactly when the places where its depth jumps have measure zero.** The proof needs more than this chapter has, so this is the second thing here that we take on trust.

| Land | Where the depth jumps | Measure zero? | Integral? |
|---|---|---|---|
| The meadow by the river | nowhere | yes | yes |
| A side that only rises, with steps | at a list of places | yes | yes |
| The bed with shorter blades | at each fraction | yes | yes |
| The bed with full blades | everywhere | no | no |

In the second row the steps can be put in a list because the whole rise is finite. Only finitely many steps are higher than one metre, only finitely many higher than one centimetre, and so on. And what is in a list can be covered with ribbons.

::: {.verse}
**The Trial Bed**

| A blade at a half and a blade at a third,
| A blade at each fraction of which you have heard,
| And none has a neighbour, for halfway between
| There is always another blade, narrow and green.
|
| "It is nothing," says Oliver, seated on clay.
| "It is all of it," Alice says, one step away.
| You may narrow the strips till your pencil is gone,
| There is grass in each strip and bare earth to sit on.
:::

## The road so far

![Figure 7. One question and two answers. Both beds have a blade at each fraction, and only the places of the jumps differ.](figs/07-en.svg)

The man from the Road Office wrote "not for sale" beside the last place, and with this the list was finished. Then he weighed the pile of papers in his hand. Nobody in his Office would ever read it, he said. They wanted the whole matter on one table, with things that a person can pick up. But where does one get a river bank that fits on a table?

## The mathematical secret

> **Dirichlet's function.** Let $D(x)=1$ if $x$ is rational and $D(x)=0$ if $x$ is irrational. For $a<b$ and each partition $P$ of $[a,b]$
>
> $$L(D,P)=0,\qquad U(D,P)=b-a.$$
>
> So $D$ is not integrable on $[a,b]$.
>
> **Measure zero.** A set $A$ of real numbers has measure zero if for each $\varepsilon>0$ there is a finite or infinite list of open intervals that cover $A$ and whose lengths have a sum less than $\varepsilon$.
>
> **Lebesgue's criterion** (without proof). A bounded function on $[a,b]$ is integrable if and only if the set of its points of discontinuity has measure zero.

How to read the signs: rational numbers are the fractions, irrational numbers are all the others. $L$ and $U$ are the boards and the sheets. The intervals are the ribbons, and $\varepsilon$ is the length of ribbon that one may use. For a list $a_1,a_2,a_3,\dots$ give $a_n$ an interval of length $\frac{\varepsilon}{2^{n+1}}$. The sum is then at most $\frac\varepsilon2$.

**What the bed also shows.** On $[0,1]$ take equal strips and always the right end. Then each Riemann sum of $D$ is $1$. So these sums have a limit, although $D$ has no integral. And let $f=2D-1$. It is $1$ at the rational numbers and $-1$ at the others, and it is not integrable for the same reason as $D$. But $|f|$ is $1$ everywhere and has the integral $1$.

**Bounded is needed.** Let $g(x)=\frac1x$ for $0<x\le1$ and $g(0)=0$. It jumps only at $0$. But on the first strip, from $0$ to $x_1$, one can take the seat $\frac{x_1}K$, and this strip alone gives

$$\frac K{x_1}\cdot x_1=K,$$

as much as you like. There is no sheet that is deep enough, and so there is no integral in the sense of this chapter.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dirichlet's function | Grass and bare earth in every strip | Not every bounded function has an integral |
| A limit can lose the integral | One blade after the other, and then all | Do not exchange limit and integral without a reason |
| Thomae's function | 29 long blades in narrow strips | Infinitely many jumps can be harmless |
| Measure zero | Ribbons, each half as wide as the last | Measure how much room a set takes |
| Lebesgue's criterion | Ask where the depth jumps | Decide without posts whether there is an integral |

## Think about it

1. In a third bed the blade at the fraction $x$ is $x$ metres long, and at the other places nothing grows. What are the boards and the sheets for ten equal strips? Can the bet be won with more strips?
2. Cover the places $1,\frac12,\frac13,\frac14,\dots$ with finitely many ribbons that are together less than ten centimetres wide. *Hint: one ribbon can take almost all of them.*
3. At the places $1,\frac12,\frac13,\frac14,\dots$ stands a blade of one metre, and everywhere else from $0$ to $1$ there is nothing. Has this bed an integral?

::: {.answers}
**Answers.** 1. The boards are $0$. The sheets are $\frac1{10}\left(\frac1{10}+\frac2{10}+\dots+\frac{10}{10}\right)=0.55$. For $n$ equal strips they are $\frac{n+1}{2n}$. For any row the sheets lie over the whole triangle below the line $y=x$, so they are at least $\frac12$, and the bet can't be won. 2. A ribbon from $-1$ to $51$ millimetres covers $\frac1{20}$ of a metre and all that come after it. For the other $19$ places take ribbons of two millimetres. That is $52+38=90$ millimetres. 3. Yes. The depth jumps at these places and at $0$. One more ribbon covers the $0$, so this is a set of measure zero. The boards are $0$, and so the integral is $0$.
:::

## History notes

**A teacher in Nancy.** Peter Lejeune Dirichlet wrote in 1837 what a function is. As an example he gave one on the interval from $0$ to $1$ that is discontinuous at every point. In his version the rational numbers had the value $0$ and the irrational ones the value $1$. Henri Lebesgue taught at the Lycée Centrale in Nancy from 1899 to 1902. In these years he made his theory of measure and a new integral that extends the one of Riemann. He presented his dissertation, "Intégrale, longueur, aire" (Integral, length, area), in Paris in 1902. It has 130 pages, and it was printed in Milan in the same year.

*Source: J. J. O'Connor and E. F. Robertson, "The function concept" and "Henri Léon Lebesgue", MacTutor History of Mathematics.*
