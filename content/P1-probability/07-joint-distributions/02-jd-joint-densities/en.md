---
title: The Sum at the Edge
form: 2
quote: "I have read everything that was ever written in this house, and all of it from the wrong side."
by: "A sheet of blotting paper"
---

Euclid had slept very well. He is a black cat, so nobody could see on him what he had slept on. One could see it on the paper. In the middle of the kite maker's sheet, where nine numbers had been, there was now a grey cloud with two ears.

The sums at the edge were still there. The kite maker had copied them in the morning, and they had been dry for hours. Only the ink of the nine cells had still been wet. The "at most" table would have given back all nine with the corner rule. But it had gone into the stove with the old sheet.

"Three days of flying," said the kite maker, and she looked out of the window at the wind. Oliver took a pencil. A number that stands at the edge has been made from the numbers inside, he said. So one had only to go back the same way. Is there a way back?

![Figure 1. What the cat has left. The sums at the edge are dry, the nine cells are not to be read.](figs/01-en.svg)

## Adding goes one way

First look at the way there. The top row was 1, 8 and 21, and these are all the kites with pull 3. A kite cannot have two heights at once, so no kite was counted twice, and at the edge stands $1+8+21=30$. In the same way each column adds up to the number of kites with one height.

Now draw one of the hundred kites blind, as in the last tale, with the fifteen for the pier still among them. Its height is $X$ and its pull is $Y$. A cell is then the chance of a pair, for example $P(X=3,\,Y=2)=0.13$. The table of these chances is the joint distribution, and one can add in it too:

$$P(X=3)=0.21+0.13+0.02=0.36.$$

That is the general rule for a pair with a table. To get the distribution of the height alone, take one height and add over all pulls. To get that of the pull alone, take one pull and add over all heights. Because one writes these sums in the margin of the page, each of the two is called a **marginal distribution**.

After half an hour Oliver had a full table. He had begun with the first cell, chosen something that fitted, and gone on.

| Oliver's table | Height 1 | Height 2 | Height 3 | Together |
|---|---:|---:|---:|---:|
| **Pull 3** | 8 | 11 | 11 | 30 |
| **Pull 2** | 12 | 17 | 16 | 45 |
| **Pull 1** | 7 | 9 | 9 | 25 |
| **Together** | 27 | 37 | 36 | 100 |

Every sum was right. But the kite maker still had the bill of the harbour master. She had found 15 kites with height 3 and a pull of at most 2, and in Oliver's table there are $16+9=25$.

## The trade of four

He had made no mistake in adding. The trouble lies deeper, and Alice showed it with four kites.

Take a table that fits. Choose two rows and two columns. They meet in four cells, like the corners of a rectangle. Now add 2 at one corner, take away 2 at the next, add 2 at the one after it, and take away 2 at the last. In each of the two rows one cell has grown by 2 and one has shrunk by 2. The same is true for the two columns. So no sum at the edge has moved.

![Figure 2. A trade of four on the true table. Four cells change, and the edges do not.](figs/02-en.svg)

As long as no cell falls below 0, the new table is as good as the old one, as far as the edges can tell. There are many such trades, and one can do one after the other. A small program that tried all whole numbers found 129,440 tables with these edges. One of them is true.

::: {.verse}
**What the Edge Knows**

| Nine numbers stuck to Euclid's fur,
|     The edge was dry and stayed.
| Ask it what all the numbers were:
|     It knows what sums they made.
|
| Four kites changed places in the night,
|     The edges never knew.
| Each row was right, each column right,
|     And four cells were untrue.
:::

Yet the edges are worth something. On the slate by the door stood Tuesday's order for the balcony, with height at most 2 and pull at most 2: $17+6+9+23=55$. That is a block of two rows and two columns. With these four numbers and the edges the kite maker found the others by taking away. The first column needs $27-17-9=1$ at the top, the second $37-6-23=8$. The bottom row needs $25-17-6=2$, the middle one $45-9-23=13$. For the last cell $30-1-8=21$ remain. So she did not have to fly the kites again. Without the slate she would have had to.

## Two price lists

She pinned the new sheet to a beam, higher than a cat jumps. Then she thought about prices. The first idea was one coin for each hundred metres of height and one coin for each kilogram of pull. A kite with the numbers $x$ and $y$ costs $x+y$ coins. The second idea was to multiply, so that it costs $x\cdot y$ coins.

What does a drawn kite cost on the average? In Chapter 4 the mean, also called the expected value $E$, was a sum: each value times its chance. Here each cell of the table has a price and a chance, and the rule is the same. For the second list it gives, row by row,

$$\begin{gathered}\tfrac1{100}\bigl(3\cdot1+6\cdot8+9\cdot21\\{}+2\cdot9+4\cdot23+6\cdot13\\{}+1\cdot17+2\cdot6+3\cdot2\bigr)=4.63.\end{gathered}$$

| Mean price | True table | Oliver's table |
|---|---:|---:|
| First list, $x+y$ | 4.14 | 4.14 |
| Second list, $x\cdot y$ | 4.63 | 4.29 |

For the first list Oliver's table is good enough. Think of the hundred kites on the counter. One can pay all the coins for the heights first, and those for the pulls afterwards. The heights together are $27+2\cdot37+3\cdot36=209$ coins, the pulls together $25+2\cdot45+3\cdot30=205$. So the mean is $2.09+2.05=4.14$, and only the edges were needed. This is why the mean of a sum is always the sum of the means, whether the two numbers have to do with each other or not.

The second list cannot be paid in two parts. It asks which height meets which pull, and that is written inside. In the true table high kites pull hard, so large numbers meet large ones, and the mean price is higher.

![Figure 3. The same edges, two insides. The mean of the sum is the same, that of the product is not.](figs/03-en.svg)

## Two ribbons on a cord

A kite needs a tail. The kite maker takes a cord of one metre and ties two ribbons to it, each at a place that she does not choose: every part of the cord is as good as every other, and the second ribbon does not care about the first. Call the place of the left ribbon $X$ and that of the right one $Y$, measured from the left end in metres. What can one say about this pair?

There are no cells, for each single place has the chance 0. So draw the plane. The first ribbon tied at $u$ and the second at $v$ give a point of the square with the side 1, and there a chance is an area. But the cord does not show which ribbon was the first. If the first comes to $0.3$ and the second to $0.8$, the cord looks the same as with $0.8$ first and $0.3$ second. In both cases $X=0.3$ and $Y=0.8$. So the two points $(0.3,\,0.8)$ and $(0.8,\,0.3)$ of the square become one point, and this happens if one folds the square along its diagonal. Then all of it lies on the triangle where $x<y$, in two layers.

![Figure 4. The square is folded. On the triangle the chance has the thickness 2.](figs/04-en.svg)

In Chapter 3 a density was a thickness over a line, and a chance was an area. Now the thickness lies over a plane. It is the **joint density** $f(x,y)$, and a chance is a volume: the thickness, added up over the region. Here it is 2 on the triangle and 0 elsewhere. The area of the triangle is $\frac12$, so all together is $2\cdot\frac12=1$, as it must be.

Let us ask it something. What is the chance that the ribbons are more than half a metre apart? This is the region $y>x+\frac12$, a smaller triangle with two sides of $\frac12$ and the area $\frac18$. The chance is $2\cdot\frac18=\frac14$.

If the thickness is not the same everywhere, one cuts the block into slices, adds along each slice, and then adds the slices. An integral does such a sum of very many thin parts, as in the volume on calculus (N1). That the order of the two sums makes no difference is taken on trust from the volume on calculus with several variables (N2).

And where is the edge? Hold $x$ fast. The slice there goes from $y=x$ up to $y=1$. It is $1-x$ long and 2 thick, and its area is

$$f_X(x)=\int_x^{1}2\;dy=2\cdot(1-x).$$

The integral is read like this: add up the thickness 2, from $y=x$ to $y=1$.

This is the **marginal density** of the left ribbon alone, with a small $X$ to show whose it is. It is the sum at the edge again, with a slice in the place of a column. The left ribbon is most often near the left end, where the slices are long. The chance that it is in the first half of the cord is the area under this line from 0 to $\frac12$, a trapezium with the heights 2 and 1, so $\frac{2+1}2\cdot\frac12=\frac34$.

![Figure 5. The slice at x is added up and becomes a height at the edge.](figs/05-en.svg)

## A pair without a thickness

One evening the kite maker was tired and tied both ribbons with one knot. Its place on the cord was still a matter of chance. Now $Y=X$, and all points $(X,Y)$ lie on the diagonal. Each ribbon alone has a density, namely 1 along the whole cord. The pair has none. A line has the area 0, and any thickness times 0 is 0, but the whole chance is 1.

![Figure 6. One knot for both ribbons. All the chance lies on a line, and no thickness can hold it.](figs/06-en.svg)

The pair still has a joint distribution, for one can say of each region how much of the diagonal lies in it. It has only no density.

## The road so far

![Figure 7. From the cells to the edge, and why there is no way back.](figs/07-en.svg)

The edge is made from the inside, by adding. To go back one needs more than the edge. Oliver asked if it was then forbidden to fill in a table from its edges. The kite maker did not think so. She knew two winds, she said, one from the sea and one from the hill, and as far as she could tell they have nothing to do with each other. For such a pair the edges would be enough.

What does one write into the cells then?

## The mathematical secret

> **Discrete pair, with cells:** if $X$ and $Y$ take single values with the chances $p(x,y)=P(X=x,\,Y=y)$, then the marginal distributions are
>
> $$P(X=x)=\sum_yp(x,y),\qquad P(Y=y)=\sum_xp(x,y).$$
>
> **Continuous pair, with a thickness:** $(X,Y)$ has the joint density $f\ge0$ if the chance of each region $B$ is the volume over $B$,
>
> $$P((X,Y)\in B)=\iint_Bf(x,y)\,dx\,dy.$$
>
> The whole volume is 1. The marginal densities are
>
> $$f_X(x)=\int f(x,y)\,dy,\qquad f_Y(y)=\int f(x,y)\,dx.$$
>
> **Mean:** $E[g(X,Y)]$ is the sum of $g(x,y)\,p(x,y)$, or the integral of $g(x,y)\,f(x,y)$, if it converges also with $\lvert g\rvert$ in place of $g$.
>
> **No way back:** the marginal distributions do not fix the joint one.

The sign $\sum_y$ means: add over all values of $y$. Two signs $\iint$ mean that one adds thin boards in two directions, over the region $B$. An integral without limits runs here over the whole line, and outside of the triangle it adds only zeros. The condition with $\lvert g\rvert$ means: also when one leaves out all minus signs, the sum stays finite. In a table with nine cells this is always so.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Marginal distribution | The dry edge of the sheet | Get the law of one number from the table of both |
| Trade of four | Two up, two down, at four corners | See that the edge does not fix the inside |
| Mean of a sum | Pay the heights first, then the pulls | Use only the edges |
| Mean of a product | High kites pull hard | Know when the inside is needed |
| Joint density | A folded square, 2 thick | Turn a chance into a volume |
| Marginal density | A slice, added up | Get one number from a thickness |
| No density | One knot for two ribbons | Remember that a line has no area |

## Think about it

1. Make a table with two rows and two columns in which all four edge sums are 50 and one cell is 0. Then make another with the same edges and no cell 0.
2. For the two ribbons, what is the chance that the right one is more than twice as far from the left end as the left one?
3. What is the marginal density of the right ribbon? Why does the answer look like that of the left one in a mirror?

::: {.answers}
**Answers.** 1. For example 50, 0 in the first row and 0, 50 in the second. A trade of 25 at the four corners gives 25 everywhere. 2. In the region $y>2x$ the slice at $x$ goes from $2x$ to 1, and it exists for $x$ up to $\frac12$. The region is a triangle with the area $\frac12\cdot1\cdot\frac12=\frac14$, and the chance is $\frac12$. 3. The slice at the height $y$ goes from $x=0$ to $x=y$, so $f_Y(y)=2y$. If one turns the cord round, the right ribbon becomes the left one.
:::

## History notes

**The rake of the census office.** In 1940 the census of the United States asked some questions only of a sample of the people. For the sample there were tables with all their cells. For the whole people, of some things only the sums at the edge were known. The two did not agree exactly. W. Edwards Deming and Frederick Stephan showed in a paper of 1940 how to change the sample table a little, so that it gets the right edges. A quick form of their method makes the rows right, then the columns, then the rows again, and so on. At the census office it was called raking. It needs the inside of the sample to begin with, because the edges alone do not have it.

*Source: S. E. Fienberg, "W. Edwards Deming", in Statisticians of the Centuries, Springer, reprinted in the Encyclopedia of Mathematics.*
