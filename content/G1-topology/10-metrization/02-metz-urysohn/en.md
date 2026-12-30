---
title: The Ruler That Hung on the Wall
form: 2
quote: "Delivered: paintings, infinitely many. Total weight: one kilogram. Please check that none is missing."
by: "The porter's delivery note"
---

The oldest drawer in Nagata's shop opened only if one pulled the drawer below it, and the drawer below it had no handle. Nagata had known this for thirty years and saw no fault in it. A drawer that opens at once, he said, is full of things that one needs every day, and nobody puts a treasure there.

In the drawer lay a drawing with the title *Ruler after Urysohn*. Below it stood a list of parts. No wood was on it, no brass and no marks. The ruler was to be made of paintings, one for each of the numbers $1,2,3,\dots$, and of a nail for each painting.

Oliver had bet his school ruler that he could fill the empty box with the label *The ruler for any world*, and he had hoped for something that fits into a box. The city for which the ruler was meant had never been measured. It had only its open sets, those sets in which each resident has some room around him. How can one find out from pictures how far it is from the bakery to the mill?

## A distance made of shades

A **painting** in Topolia gives each place $x$ of the city $X$ a shade $f(x)$ between $0$ and $1$. White is $0$ and black is $1$. It must have no jump: around each place there is an open set in which the shade hardly changes, however strictly one takes the word "hardly". This is what a mathematician calls a **continuous function** $f\colon X\to[0,1]$, and nobody needs a distance to say it.

The first painting on the drawing showed the city as seen by a lover of rivers. All that was at the river was black, and the farther streets were grey and then white. The second painting loved the square and the third loved the hill. They hung side by side, and Nagata asked Oliver to look for the bakery and the mill on each and to say how different their shades were.

But an infinite number of differences can have an infinite sum. So each painting has a **weight**: the first counts one half, the second one quarter, the third one eighth, and each has half the weight of the one before.

$$d(x,y)=\tfrac12\,|f_1(x)-f_1(y)|+\tfrac14\,|f_2(x)-f_2(y)|+\tfrac18\,|f_3(x)-f_3(y)|+\cdots$$

The two upright lines mean that one takes the difference without its sign.

| Painting | Bakery | Mill | Difference | Weight | Part of the distance |
|---|---:|---:|---:|---:|---:|
| 1, river | 0.2 | 1 | 0.8 | 1/2 | 0.4 |
| 2, square | 1 | 0.4 | 0.6 | 1/4 | 0.15 |
| 3, hill | 0.4 | 0 | 0.4 | 1/8 | 0.05 |
| 4, market | 0.5 | 0.5 | 0 | 1/16 | 0 |
| 5, bridge | 1 | 0 | 1 | 1/32 | 0.03125 |
| 6, gate | 0.36 | 1 | 0.64 | 1/64 | 0.01 |

![Figure 1. The first six paintings, with the bakery B and the mill M. Below each hangs its part of the distance.](figs/01-en.svg)

The six parts add up to $0.64125$. Then Oliver asked for painting number seven, and Alice told him to sit down. No painting has a difference greater than $1$. So all the paintings from the seventh on add at most $\frac1{128}+\frac1{256}+\cdots=\frac1{64}$, which is less than $0.016$. The distance lies between $0.641$ and $0.657$, and for a loaf of bread this is good enough. If somebody wants it more exactly, he may look at more paintings, but never at all of them.

## The porter

The paintings were delivered in the afternoon. One porter brought them, all of them, under one arm. On the drawing a weight is only a factor in a sum, but the frame maker had taken the word in earnest: the first painting weighed half a kilogram, the second a quarter, and all together, without end, one kilogram. After the tenth the whole rest was lighter than a gram.

::: {.verse}
**The Porter**

| He came with pictures, row on row,
|     And no row was the last.
| He did not groan, he was not slow,
|     He whistled as he passed.
|
| "The first is half my load," said he,
|     "The next is half the rest.
| From number ten they seem to me
|     A feather at the best.
|
| "But I must have a name for each,
|     And that is why I'm late.
| There's always one beyond my reach,
|     So sign, and sign, and wait."
:::

![Figure 2. All the paintings laid end to end as one bar. Each fills half of what is missing, so they never weigh more than one kilogram.](figs/02-en.svg)

While Nagata signed, Oliver tried the ruler on two benches in the park, the upper one and the lower one. On the first three paintings they had the same shades, $0.6$ and $0.3$ and $0$. As far as these paintings knew, the distance between two different benches was $0$, and that is forbidden. The three other promises of a distance cost nothing here, because each single difference of shades keeps them, and so does the sum. But two different places have a distance greater than $0$ only if at least one painting gives them two shades.

Which paintings does one need, then? There must not be too many of them. If all together weigh one kilogram, then at most two weigh half a kilogram or more, at most four a quarter or more, at most eight an eighth or more, and so on. Number the first few, then the next few, then the next. Each painting that weighs anything at all gets its number in this way. A heap that is too large to be numbered cannot hang on this wall.

## Which paintings one needs

Victor, the painter of Topolia, paints them. Give him two closed sets that do not meet, in a city where such sets can always be kept apart by open sets, that is, in a *normal* city. Then he makes a painting that is black on the first, white on the second and has no jump. This is the lemma of Urysohn from Chapter 7. What he needs is somebody who tells him where to be black.

For this the city must have a list. Think of each open set as a rug. In a good city there are rugs $B_1,B_2,B_3,\dots$, numbered like the days, so that each open set can be laid out with rugs from the list. The rugs may lie over each other, but none may stick out. On a street the pieces between two fractions are enough: the rugs from $0$ to $1.4$, from $0$ to $1.41$, from $0$ to $1.414$ and so on fill the piece from $0$ to $\sqrt2$. Such a list is a **countable basis**.

Take two rugs of the list, a small one $B$ and a large one $B'$. Call them a **good pair** if the small one lies in the large one even together with its edge. The rug with its edge is the closure $\overline B$, so this says $\overline B\subseteq B'$. For each good pair Victor makes one painting, black on $\overline B$ and white outside $B'$.

On a long street with the houses at all numbers, take the rug from $2$ to $3$ on the rug from $1$ to $4$. The street is black from $2$ to $3$, white before $1$ and after $4$, and at $1.5$ it is grey with the shade $0.5$.

![Figure 3. A good pair of rugs on a street and its painting. The dashed ends do not belong to the rugs.](figs/03-en.svg)

How many good pairs are there? At most as many as there are pairs of numbers, and these one can number: first the pair $(1,1)$, then $(1,2)$ and $(2,1)$, then the three pairs with the sum $4$, and so on. Whoever goes through this list and leaves out the pairs that are not good gets a painting $1$, a painting $2$, a painting $3$, and each good pair gets its nail.

![Figure 4. Four rugs of a street and their pairs in one list. The number is the turn of the pair, and an orange cell with a nail is a good pair.](figs/04-en.svg)

And are these enough? Take any place $x$ and any open set $U$ around it. There is a rug $B'$ of the list with $x$ on it that lies in $U$. Now the city must have one more property, and it is called **regular**: in each open set around $x$ there is a smaller one around $x$ that lies in it even with its edge, and each single place is a closed set. So below $B'$ there is room for a rug $B$ with $x$ on it that makes a good pair with $B'$. The painting of this pair is black at $x$ and white everywhere outside $U$. In short: whoever stands outside $U$ is seen on some painting as different from $x$.

With this the two benches are safe. Take for $U$ the whole city without the lower bench. This set is open, because a single place is closed. So some painting has the upper bench black and the lower bench white.

## Does it spoil the city?

A ruler has its own open sets: those in which each place has a ball around it. A ruler *fits* if these are the open sets that the city had before. Nagata made two tests, and he never sold a ruler without them.

*First test: has each open set of the city a ball around each of its places?* Take $x$ in the open set $U$. Some painting is black at $x$ and white outside $U$, let us say number $5$. Then each place outside $U$ has the difference $1$ on this one painting, and is at least $\frac1{32}$ away from $x$. So the ball with radius $\frac1{32}$ around $x$ does not leave $U$. One painting was enough.

*Second test: is each ball of the ruler open in the city?* Take the ball with radius $\frac14$ around $x$. The paintings from the fourth on weigh together only $\frac18$, so they can never make a greater distance than that, whatever they show. The first three have no jump. So there are three open sets around $x$, and in each of them one of the three paintings changes by less than $\frac18$. In the part that the three sets share, the first three paintings together give less than $\frac12\cdot\frac18+\frac14\cdot\frac18+\frac18\cdot\frac18$, and this is less than $\frac18$ again. So all of this shared part is nearer to $x$ than $\frac18+\frac18=\frac14$. For a smaller radius one needs more paintings, but always finitely many, and finitely many open sets share an open set. Another place $y$ of the ball has some distance $s$ from $x$, less than $\frac14$. Around $y$ one does the same with $\frac14-s$ in place of $\frac14$, and by the promise about detours nobody there leaves the ball around $x$.

![Figure 5. The two tests. On the left one painting keeps all strangers outside the ball. On the right three open sets share a part in which the first three paintings hardly change.](figs/05-en.svg)

So the weights do two things. They keep the sum finite, and they make sure that only the first few paintings decide about what is near.

## Where the plan stops

This is the **theorem of Urysohn** as one states it today: a regular city with a countable basis has a ruler that fits. (The painter wants a normal city, and a regular one with a countable basis is always normal. We take this from Chapter 6.) Without one of the two conditions the plan fails.

| City | What is missing | What goes wrong |
|---|---|---|
| Two stones that share all their open sets | It is not regular | Each painting without a jump gives both stones the same shade, so $d=0$ |
| Arrow Street, where all windows look to the right and the open sets are made of pieces $[a,b)$ | It has no countable basis | Paintings enough, but too many to be numbered, and no ruler at all fits |
| A city with too many residents to be numbered, each living alone in an open set | It has no countable basis | The plan stops, and still a ruler fits: the one that says $1$ for each two places |

The last line made Oliver happy and Nagata thoughtful. A ruler always brings regularity with it, but it does not have to bring a countable basis. So the theorem never promises a ruler where there is none, but it does not find all of them. It finds exactly those cities with a ruler that also have a numbered list of places which come into every open set, as the fractions do on a street. From such places and the balls with the radii $1,\frac12,\frac13,\dots$ around them one gets a list of rugs. And from a list of rugs one gets such places, if one takes one place on each rug.

## The road so far

![Figure 6. From a list of rugs to a ruler that fits.](figs/06-en.svg)

On the wall of the shop, between painting $3$ and painting $4$, hung the directions for use:

::: {.verse}
**How to Use It**

| Look at two places, shade by shade,
|     And halve from frame to frame.
| Add up the differences you weighed,
|     And nought will mean "the same".
|
| One painting keeps the strangers out,
|     The first few let friends in.
| Without a list of rugs, no doubt,
|     The plan cannot begin.
:::

The ruler was finished and it was right, but it did not go into the box. It needed a wall, and the wall needed to be rather long. Alice noticed something else. In front of the paintings each place had become a list of shades: the bakery was $(0.2,\,1,\,0.4,\dots)$ and the mill $(1,\,0.4,\,0,\dots)$. Such a list reads like an address in a palace with infinitely many rooms, one number for each room.

At that moment a note from Bernard the librarian came under the door. He looked after just such a palace, and each of its rooms had a ruler of its own. Can one make a single ruler out of infinitely many?

## The mathematical secret

> **Theorem of Urysohn:** a regular space $X$ with a countable basis $\mathcal B$ is metrizable. (Regular includes here that each point is a closed set.)
>
> **The ruler:** for each pair $B,B'\in\mathcal B$ with $\overline B\subseteq B'$ take a continuous $f\colon X\to[0,1]$ with $f=1$ on $\overline B$ and $f=0$ outside $B'$. Number these functions $f_1,f_2,\dots$ and put $d(x,y)=\sum_{n=1}^\infty2^{-n}|f_n(x)-f_n(y)|$.
>
> **Why it fits:** for $x\in U$ with $U$ open there is an $n$ with $f_n(x)=1$ and $f_n=0$ outside $U$, so $B(x,2^{-n})\subseteq U$. In the other direction, $\sum_{n>N}2^{-n}=2^{-N}$, so near $x$ finitely many $f_n$ decide.
>
> **Embedding:** $x\mapsto(f_1(x),f_2(x),\dots)$ makes $X$ a subspace of $[0,1]^{\mathbb N}$. For a regular space, a countable basis is the same as metrizable with a countable dense set.

The sign $\sum$ says that one adds for $n=1,2,3$ and so on, and $2^{-n}$ is $\frac1{2^n}$, the weight of painting $n$. The words "$f=1$ on $\overline B$" say that $f$ has the value $1$ at each point of $\overline B$. The space $[0,1]^{\mathbb N}$ has as its points all lists $(t_1,t_2,t_3,\dots)$ of numbers from $0$ to $1$. A subspace is a part of a space, and its open sets are what the open sets of the whole leave in this part.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\sum2^{-n}\lvert f_n(x)-f_n(y)\rvert$ | Two places in front of a row of paintings | Make a distance out of shades |
| Weights | A porter with one kilogram under his arm | Keep the sum finite and the far paintings quiet |
| Good pair | A small rug on a large one, edge and all | Say which paintings one needs |
| Countable basis | A list of rugs, numbered like the days | Give each painting a nail |
| Regular | Room for a smaller rug below each rug | Find a painting for each place and each open set |
| The two tests | One painting outside, three paintings inside | Prove that the ruler fits |

## Think about it

1. Two places have the same shade on the first ten paintings. What can you say about their distance?
2. Somebody hangs the paintings in another order, so that the painting of the hill is first and that of the river third. Does the distance from the bakery to the mill change? Do the open sets change?
3. Why can nobody give all paintings the same weight, however small it is?

::: {.answers}
**Answers.** 1. It is at most $\frac1{1024}$, because all the later paintings together weigh no more. It need not be $0$. 2. The distance changes: the hill now counts $\frac12\cdot0.4=0.2$ and the river $\frac18\cdot0.8=0.1$. The open sets stay the same, because both tests work for each order. 3. If infinitely many paintings show a difference of $1$ between two places, then the sum of equal parts is infinite. And with equal weights the far paintings would never become quiet, so the second test would fail.
:::

## History notes

**The morning of 17 August.** Pavel Urysohn was born in 1898. In the summer of 1924 he travelled with his friend Pavel Aleksandrov through Europe. A letter of Felix Hausdorff from 11 August already discusses Urysohn's theorem on metrics. Then the two friends had a holiday in a fishing village in Brittany, and went on working there. On the morning of 17 August Urysohn began to write a new paper. Later that day he drowned while he was swimming in the Atlantic. He was 26 years old. Aleksandrov spent a part of the next two years with Brouwer in Holland and prepared Urysohn's paper for publication.

*Source: J. J. O'Connor and E. F. Robertson, "Pavel Samuilovich Urysohn" and "Pavel Sergeevich Aleksandrov", MacTutor.*

**Normal or regular?** The paper with the theorem was printed in 1925. It says that a Hausdorff space with a countable basis is metrizable exactly when it is normal. A year later Andrei Tychonoff showed that one may put "regular" in the place of "normal". So the theorem in the form of this tale belongs to both.

*Source: D. Rolfsen, "Alternative metrization proofs", Canadian Journal of Mathematics 18 (1966), 750 to 757.*
