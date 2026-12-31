---
title: Two Numbers from One Kite
form: 2
quote: "I have gone up two hundred metres and pulled two kilograms. Nobody has ever asked me about both on the same day."
by: "A blue kite, third hook from the window"
---

The kite maker had two books, and between them they knew everything about her hundred kites, except which kite was which. In the brown book stood the heights to which the kites fly, in order of size. In the blue book stood their pulls on the string, in order of size too. Once there had been a card for each kite with both numbers on it. But a hundred cards are untidy and two books are tidy, so she had copied the cards into the books and lit the stove with them.

On Monday a letter came from the harbour master. He needed kites with lamps for the end of the pier. They must fly at 300 metres, or no ship will see them. They must pull with at most 2 kilograms, because the boy who holds the string is small. How many such kites did she have?

She opened the brown book and the blue book, and she looked from one to the other for a long time. Alice and Oliver had come up because the loft was so nicely warm that morning. How many was it?

![Figure 1. The kite maker with the brown book and the blue book. The cards are in the stove.](figs/01-en.svg)

## What two books can say

She measures heights in whole hundreds of metres and pulls in whole kilograms. Counted together, the books say this:

| | 1 | 2 | 3 | Together |
|---|---:|---:|---:|---:|
| Brown book: height in hundreds of metres | 27 | 37 | 36 | 100 |
| Blue book: pull in kilograms | 25 | 45 | 30 | 100 |

So 36 kites fly at 300 metres, and $25+45=70$ kites pull with at most 2 kilograms. Oliver took 36 hundredths of the 70 and got a little more than 25.

Alice put a hundred matches in a row instead. The matches for the 36 high kites she marked from the left, and those for the 70 gentle kites from the right. That makes $36+70=106$ marks on only 100 matches, so at least 6 matches had both. Then she marked the gentle ones from the left as well, and now all 36 had both. By moving the marks one at a time she could reach each number between.

![Figure 2. The same two books, laid in two ways. In the first, 6 kites are high and gentle. In the second, 36 are.](figs/02-en.svg)

The books allow 6 kites, or 36, or anything between, and they do not say which. Oliver's 25 is one of these numbers. It would need a reason, and the books give none.

Nothing was left but to fly all the kites again, and this time the kite maker wrote both numbers into one table. It took three days.

| | Height 1 | Height 2 | Height 3 | Together |
|---|---:|---:|---:|---:|
| **Pull 3** | 1 | 8 | 21 | 30 |
| **Pull 2** | 9 | 23 | 13 | 45 |
| **Pull 1** | 17 | 6 | 2 | 25 |
| **Together** | 27 | 37 | 36 | 100 |

The harbour master can have $13+2=15$ kites. It is far less than Oliver thought. High up the wind is stronger, and so most of the kites that fly high also pull hard. This was on the cards, and it is in neither of the books.

::: {.verse}
**Ashes**

| The brown book knows how high they go,
|     The blue how hard they strain.
| Ask which is which: they do not know,
|     And will not know again.
|
| The cards knew both of every kite,
|     A height and pull for each.
| They warmed the loft from morning light,
|     And now are out of reach.
:::

## One kite, one point

All the kites hang in one large net. The kite maker shuts her eyes and takes one, so that each kite has the chance $\frac1{100}$. The kite in her hand has a height and a pull, and she does not know them yet. In Chapter 3 a number that chance decides was called a random variable. Here are two of them, and one hand has drawn both.

Call the height $X$ and the pull $Y$. The two together are the **pair** $(X,Y)$, also called a random vector. One draw gives one point in the plane, with $X$ to the right and $Y$ up. There are 13 kites with height 3 and pull 2, so

$$P(X=3,\,Y=2)=\frac{13}{100}.$$

Read the comma as "and": it is the chance that the drawn kite has height 3 and pull 2.

![Figure 3. Each kite is a dot, and the dots of equal kites stand together. The order of the harbour master is a region of the plane.](figs/03-en.svg)

The order is a region in this picture. In it lie the points with $X=3$ and $Y\le2$, and 15 of the 100 dots are there. So the drawn kite suits the harbour master with the chance $\frac{15}{100}$. In this way each region of the plane gets a chance: count the dots in it and divide by 100. This rule, a chance for each region, is the **joint distribution** of $X$ and $Y$.

A shoe shop needs the same. A list of the lengths of all feet and a list of their widths do not say how many shoes to order that are long and narrow.

## The table with the words "at most"

Orders love the words "at most". On Tuesday of the next week somebody asked for a kite for a balcony, at most 200 metres high and with at most 2 kilograms. That is four cells, $17+6+9+23=55$. To save herself this work the kite maker made a second table. In each place stands the number of all kites whose height is at most that of the column and whose pull is at most that of the row.

| | Height at most 1 | at most 2 | at most 3 |
|---|---:|---:|---:|
| **Pull at most 3** | 27 | 64 | 100 |
| **Pull at most 2** | 26 | 55 | 70 |
| **Pull at most 1** | 17 | 23 | 25 |

Chapter 3 had such a table for one number. For two numbers it is called the **joint distribution function**. As a chance it is

$$F(x,y)=P(X\le x,\,Y\le y).$$

It belongs to a corner of the plane: everything to the left of the point $(x,y)$ and below it counts. For example $F(2,2)=\frac{55}{100}$.

Look at the top row, 27, 64, 100. No kite pulls with more than 3 kilograms, so in this row the pull forbids nothing, and it is the "at most" table of the height alone. The right column, 25, 70, 100 from below, is that of the pull alone. So the two books are still there, at the edge of the table.

Can one get back the kites themselves? Suppose somebody wants a height above 1 and a pull above 1. Alice took a pencil and four numbers. All kites with height at most 3 and pull at most 3 are 100. Take away those with height at most 1, which are 27, and those with pull at most 1, which are 25. Now the 17 kites with both small numbers have been taken away twice, so they come back once:

$$100-27-25+17=65.$$

The first table agrees: $23+8+13+21=65$.

![Figure 4. The corner rule. What has been taken away twice comes back once.](figs/04-en.svg)

This works for each rectangle, for the same reason. If $a<b$ and $c<d$, then

$$\begin{aligned}&P(a<X\le b,\;c<Y\le d)\\&\quad=F(b,d)-F(a,d)-F(b,c)+F(a,c).\end{aligned}$$

## Minus twenty kites

Oliver did not wish to wait three days for each new hundred of kites. He invented an "at most" table at his desk. It needed only to grow to the right and to grow upward, he said, for one who allows more gets more. This was a part of it:

| | Height at most 2 | at most 3 |
|---|---:|---:|
| **Pull at most 3** | 60 | 70 |
| **Pull at most 2** | 20 | 50 |

It grows to the right and it grows upward. Then the kite maker asked how many of his kites had height 3 and pull 3. The corner rule says $70-60-50+20=-20$.

![Figure 5. Oliver's table grows in both directions. One of its cells still holds minus twenty kites.](figs/05-en.svg)

"I have been short of kites before," said the kite maker, "but never like this."

For one number, Chapter 3 asked that the "at most" function grows from near 0 to near 1. Where it jumps, as from 27 to 64 at the height 2, it already has the upper value there. For two numbers there is one condition more: the corner rule may not give a negative number for any rectangle.

## A kite that comes down anywhere

One day later a string broke. The kite came down on the field behind the loft, a square with a side of 100 metres. Take the side as 1, and suppose that no part of the field is preferred. Then the chance of a region is its area. For one number between 0 and 1, in Chapter 1, it was the length.

Now the pair is the landing place, and it has no table. There are too many places, and each single one has the area 0 and so the chance 0. The regions have chances all the same. At one corner of the field stands a post with a goat on a string of 100 metres. The goat reaches a quarter of a disc of radius 1. So it finds the kite with the chance

$$\frac{\pi\cdot1^2}4\approx0.785.$$

The function $F$ is there too. For $x$ and $y$ between 0 and 1 the corner region is a rectangle with the sides $x$ and $y$, and so $F(x,y)=xy$. For example $F(0.5,\,0.6)=0.3$.

![Figure 6. On the field a chance is an area. Left the quarter disc of the goat, right the corner region of the point (0.5, 0.6).](figs/06-en.svg)

The quarter disc is not a rectangle. But one can fill it with small rectangles, and with smaller ones along its edge, and the corner rule gives the chance of each. So $F$ knows the chance of the goat as well. That $F$ always fixes the whole joint distribution, for each region that has a chance at all, we take on trust here. The proof belongs to the volume on measure (N6).

## The road so far

![Figure 7. From two books to one table.](figs/07-en.svg)

By then the sheet with the two tables was full of sums and thumb marks, so the kite maker took a clean one. In the morning she copied the sums at the edge from her two books, and in the evening the nine cells. The "at most" table she left out, because one can always make it from the first by adding. She lit the stove with the old sheet and laid the new one under the window, so that the ink could dry. The wood there was still warm from the sun, and Euclid the cat had been looking for a warm place all day.

If one part of a table is gone, how much of it can one find again?

## The mathematical secret

> **Pair:** two random variables $X$ and $Y$ of the same experiment make a random vector $(X,Y)$, a random point in the plane.
>
> **Joint distribution:** it gives to each region $B$ of the plane (each Borel set) the chance $P((X,Y)\in B)$.
>
> **Joint distribution function:** $F(x,y)=P(X\le x,\,Y\le y)$. It fixes the joint distribution completely.
>
> **Corner rule:** for $a<b$ and $c<d$
>
> $$\begin{aligned}&P(a<X\le b,\;c<Y\le d)\\&\quad=F(b,d)-F(a,d)-F(b,c)+F(a,c)\ge0.\end{aligned}$$
>
> **The single ones:** if $y$ grows without end, $F(x,y)$ goes to $P(X\le x)$. If $x$ grows without end, it goes to $P(Y\le y)$. These two do not fix $F$.

The sign $\in$ is read "lies in". A Borel set is a set that one can build from rectangles step by step. There may be endlessly many steps, if one can number them 1, 2, 3 and so on. Each region that one can draw is of this kind. Chapter 1 told why one cannot take simply all sets.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The pair $(X,Y)$ | One hand, one kite, two numbers | Ask about both numbers at once |
| Joint distribution | Dots in a region of the plane | Answer each question about both |
| $F(x,y)$ | A corner, open to the left and down | Answer "at most" without a new count |
| Corner rule | Taken away twice, given back once | Get each rectangle from $F$ |
| Never negative | Oliver's minus twenty kites | See if a table can be true |
| Two single lists | Two books and warm ashes | Remember what they do not say |

## Think about it

1. How many kites have height 2 and a pull of at least 2? Find it from the first table, and then from the "at most" table.
2. The harbour master changes his mind: height 3 and pull 1. What is the smallest and what is the largest number that the two books allow?
3. On the field, what is the chance that the kite lands with $0.25<X\le0.75$ and $0.2<Y\le0.6$?

::: {.answers}
**Answers.** 1. In the first table $23+8=31$. From the other one it is $64-27-23+17=31$, with the corners of $1<X\le2$ and $1<Y\le3$. 2. The books say 36 high kites and 25 with pull 1. Since $36+25$ is less than 100, perhaps no kite has both, and at most all 25 have. The truth is 2. 3. It is the area $0.5\cdot0.4=0.2$. With $F(x,y)=xy$ the corner rule gives $0.45-0.15-0.15+0.05=0.2$ too.
:::

## History notes

**Fifty-nine numbers from one woman.** The size of a dress was often taken from one number, the bust. The Bureau of Home Economics in Washington wished to know if that is enough. From July 1939 to June 1940 helpers weighed 14,698 women and measured each of them at 58 places, and the 59 numbers of one woman stayed on one sheet. So Ruth O'Brien and William Shelton could make tables of pairs. They found that women with a bust of 46 or 47 inches were on the average no taller than women with 32 inches. For the sizes they recommended two numbers together, the height and the weight.

*Source: R. O'Brien and W. C. Shelton, "Women's Measurements for Garment and Pattern Construction", U.S. Department of Agriculture, Miscellaneous Publication 454, 1941.*
