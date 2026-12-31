---
title: If the Table Is a Product
form: 2
quote: "May: sixteen days without hill wind and fifteen with. What the sea did I do not know. I did not ask."
by: "The shepherd, in his book"
---

Once a year the town has a feast of kites, and somebody must choose the day a year before. A feast of kites is hard to please. It wants a fair wind from the sea, because a calm sea lifts nothing and a wild one tears the strings. And it wants no wind at all from the hill, because the hill wind blows everything into the water, with the cake.

About the sea wind there was a book, which the harbour had written for thirty years. About the hill wind there was a book too, and a shepherd had written it. Both had the same habit. At the end of each month they wrote down how many days of each kind there had been, and not which days. The kite maker laid the two books side by side and thought of her brown one and her blue one.

"Two lists again," said Oliver. "And we know that two lists are not enough."

They were not enough for the kites. Is there a reason why they could be enough here?

![Figure 1. A kite between two winds. The feast needs a fair wind from the sea and none from the hill.](figs/01-en.svg)

## What the shepherd does not ask

First the books, for the three months in which there is cake:

| Month | Days with a fair sea wind | Days with a calm hill |
|---|---:|---:|
| May | 55 of 100 | 50 of 100 |
| June | 70 of 100 | 30 of 100 |
| September | 30 of 100 | 60 of 100 |

June is best for the sea and September for the hill. The feast needs both on the same day. If the books named the days, one could lay them side by side and count the days on which both winds were good. But they have only the sums of the months.

Alice thought of a thousand days in May. On 550 of them the sea wind is fair. On how many of these is the hill calm? The kite maker knew both winds well. The sea wind comes when the land gets warm before noon. The hill wind comes from the snow behind the mountains. As far as she knew, neither takes any notice of the other. If this is so, then the hill is calm on half of these 550 days, just as it is on half of all days. That makes 275.

This is the independence of Chapter 2: news about the one thing does not change the chance of the other, and then the chance of both is the product. For June it gives $0.7\cdot0.3=0.21$, for September $0.3\cdot0.6=0.18$, and for May $0.55\cdot0.5=0.275$. So the best month is May, which is the first in neither book.

## Every cell at once

The feast asks about one cell of a table. The other cells can be found too. Write $X$ for the sea wind and $Y$ for the hill wind, each with the value 0 for calm, 1 for fair and 2 for wild. For May the books say that $X$ takes them with the chances $0.12$, $0.55$ and $0.33$, and $Y$ with $0.5$, $0.4$ and $0.1$. If the winds take no notice of each other, each cell of the table for both is found in the same way. For a thousand days it is this:

| May | Sea calm | Sea fair | Sea wild | Together |
|---|---:|---:|---:|---:|
| **Hill wild** | 12 | 55 | 33 | 100 |
| **Hill fair** | 48 | 220 | 132 | 400 |
| **Hill calm** | 60 | 275 | 165 | 500 |
| **Together** | 120 | 550 | 330 | 1000 |

Here one may fill in the cells from the edges. Two random variables $X$ and $Y$ with such a table, where each cell is the product of its two edge chances, are called **independent**.

And with the cells all other questions multiply too. Take the days on which the sea is not calm and the hill is not wild. These are four cells, $220+132+275+165=792$. From the edges it is $0.88\cdot0.9=0.792$. It is the same, because $(0.55+0.33)\cdot(0.5+0.4)$, multiplied out, is a sum of just these four products. So an event that speaks only of $X$ and an event that speaks only of $Y$ are always independent.

One can see this. Cut a square from top to bottom, so that the widths are the chances of the sea wind. Then cut each strip across in the shares of the hill wind. Each tile has the area of its cell.

![Figure 2. May as a square of tiles. The cuts for the hill run straight through, because every strip has the same shares.](figs/02-en.svg)

In every strip the cuts are at the same heights, so they join to straight lines. The mosaic of the kites, with the height across and the pull upward, is different.

![Figure 3. The mosaic of the hundred kites. The cuts jump from strip to strip. Who knows the height knows something about the pull.](figs/03-en.svg)

Here one also sees what Oliver had done in the first tale. He had taken 36 hundredths of 70 and got 25 kites. This is the product, and it is right for a loft in which the pull takes no notice of the height. In the kite maker's loft there were 15.

::: {.verse}
**Two Winds**

| The sea wind never asks the hill,
|     The hill wind never tells.
| One fills a sail, or leaves it still,
|     And one rings small sheep bells.
|
| So cut the square for one of these,
|     And every strip in three.
| If neither minds the other's breeze,
|     Straight lines are what you see.
:::

## The day of the thunderstorm

A harbour man who had come for the book shook his head. In some years there are thunderstorms in May, he said, and then everything blows at once. He drew a table of his own.

| May with storms | Sea calm | Sea fair | Sea wild | Together |
|---|---:|---:|---:|---:|
| **Hill wild** | 0 | 55 | 45 | 100 |
| **Hill fair** | 48 | 220 | 132 | 400 |
| **Hill calm** | 72 | 275 | 153 | 500 |
| **Together** | 120 | 550 | 330 | 1000 |

The edges are as before, so the two books cannot tell this May from the other. In the middle column each cell is still the product, $0.55\cdot0.5$ and so on. But at the top on the left there is a 0. A wild hill is possible and a calm sea is possible, and both together never happen. The product says 12 days. One such cell is enough to know that the winds are not independent. To know that they are, one must look at all the cells.

![Figure 4. A May with thunderstorms. Five cells are products, four are not.](figs/04-en.svg)

So the 275 days stand on two books and on an assumption, that the winds take no notice of each other. The books cannot check it, because they do not name the days. The kite maker had a reason for it, and the man from the harbour had one against it. (For the feast it happened to make no difference, since the column of the fair sea wind is the same in both tables.)

At other times a wrong assumption costs a lot. The lamp on the pier goes out in one night of a hundred, and so does the spare lamp beside it. If the two are independent, both are out in $\frac1{100}\cdot\frac1{100}$, one night of ten thousand. But if it is always the same high wave that puts them out, both are dark in one night of a hundred. Whoever wants two safe lamps does not put them on the same stone.

## A flat triangle

With a thickness in the place of cells the rule is the same: $X$ and $Y$ are independent if the joint density can be written as the product of the two marginal ones, $f(x,y)=f_X(x)\,f_Y(y)$. The kite that fell on the square field in the first tale is such a case. Both densities are 1 between 0 and 1, and $1\cdot1=1$ is the thickness on the whole field.

Oliver thought of the two ribbons on the cord. Their joint density is 2. There is neither an $x$ nor a $y$ in it, he said, so neither can have anything to do with the other.

But it is 2 only on the triangle where $x<y$. Suppose the left ribbon lies in the right half of the cord. Then the other one lies there too, so both knots came into this half, and the chance is $\frac12\cdot\frac12=\frac14$. In the same way the right ribbon lies in the left half with the chance $\frac14$. The product is $\frac1{16}$, and the truth is 0, because the right one cannot lie to the left of the left one. The number 2 is flat, but its region has a slanted edge, and in this edge the two are tied together.

![Figure 5. On the field the slices are all alike. On the triangle they are not, and so the left ribbon says something about the right one.](figs/05-en.svg)

## A flag and a bell

For the feast the harbour hoists a flag when the sea wind is fair, and the shepherd rings a bell when the hill is calm. Must one now find out if the flag and the bell are independent? No. "The flag is up" speaks only of $X$, and "the bell rings" speaks only of $Y$, and such events are independent, as we saw above. So if $X$ and $Y$ are independent, then whatever one calculates from $X$ alone and whatever one calculates from $Y$ alone are independent too.

This ends where somebody uses both. The strength of both winds together is made from $X$ and $Y$, and it can depend on $X$.

## The road so far

![Figure 6. From two books to one day.](figs/06-en.svg)

In this town one says how sure one is. So the invitation was printed like this: *Feast of the kites on the 14th of May, with the chance 0.275. Cake with the chance 1.*

The date was now printed, whatever the winds would do on that day. One thing was left. A red kite and a blue kite will hang on the same hook, each with a pull of its own, and nobody has asked the hook. How hard do both pull together?

## The mathematical secret

> **Independent:** $X$ and $Y$ are independent if for all sets $A$ and $B$ of numbers (Borel sets)
>
> $$P(X\in A,\;Y\in B)=P(X\in A)\cdot P(Y\in B).$$
>
> **How to see it.** Each of these says the same:
>
> - for discrete $X$ and $Y$ (with cells), $P(X=x,\,Y=y)=P(X=x)\,P(Y=y)$ for all $x$ and $y$,
> - with a joint density, $f(x,y)=f_X(x)\,f_Y(y)$ (it may fail on a set of area 0, such as a line, because this changes no chance),
> - in every case, $F(x,y)=P(X\le x)\,P(Y\le y)$ for all $x$ and $y$.
>
> **Functions:** if $X$ and $Y$ are independent, so are $g(X)$ and $h(Y)$.

The first line follows from the cells by multiplying out, as with the 792 days. That it follows from $F$ alone too is taken on trust from the volume on measure (N6). For three and more variables the product must hold with all of them at once, for every choice of the sets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Independent | Straight cuts through the square | Get the table from its edges |
| All cells | A good column in a stormy May | One wrong cell is enough for "no", all are needed for "yes" |
| An empty cell | Wild hill, calm sea, never both | See at once that two things are tied |
| Density as a product | A field and a triangle | Look at the region and not only at the formula |
| Functions | A flag and a bell | No new check for $g(X)$ and $h(Y)$ |
| An assumption | Two lamps on one stone | Ask what could hit both |

## Think about it

1. In June the harbour's book says fair on 70 of 100 days, and the shepherd's book says calm on 30 of 100. Without any assumption, what is the smallest and the largest number of days on which both can happen?
2. Throw a usual die. Let $X$ be 1 if the number is even and 0 if not, and $Y$ be 1 if the number is at most 4 and 0 if not. Are they independent?
3. A dart lands on a round board with radius 1, and no part is preferred. Are the two coordinates $X$ and $Y$ of its place independent?

::: {.answers}
**Answers.** 1. Since $70+30=100$, there may be no such day at all. The largest number is 30. With independence it is 21. 2. Even and at most 4 are the numbers 2 and 4, with the chance $\frac13$. The edges are $\frac12$ and $\frac23$, and their product is $\frac13$ too. The other three cells agree in the same way ($\frac16$, $\frac13$, $\frac16$), so they are independent, although one die makes both. 3. No. $X>0.9$ is possible and $Y>0.9$ is possible, but both together lie outside of the board. The thickness is flat, and the region is not a rectangle.
:::

## History notes

**The peculiar stamp.** In 1933 Andrei Kolmogorov published a thin book in which he built the theory of probability from a few axioms. A chance is there a measure, like a length or an area. One may ask what is then left of its own, so that the theory is more than a part of the theory of measures. In the fifth section he gives his answer. Historically, he writes, the independence of experiments and random variables is the very concept that has given the theory of probability its "peculiar stamp". He defines it by products, as we did with the cells of May.

*Source: A. N. Kolmogorov, "Foundations of the Theory of Probability", first chapter, section 5, in the English translation of N. Morrison (Chelsea). The German original appeared in 1933.*
