---
title: A Sign for Edmund's Door
form: 2
quote: "My colleague and I agreed on everything except who should go first. The result is hanging at the back door."
by: "The stretching machine, in its own defence"
---

Edmund needed a sign for his shop, and there was only one place for it. That was the wooden pillar beside the door, which is tall and so narrow that a cat can sit in front of it and hide it. The picture for the sign was ready. It was a candle on a square card. He had painted it late at night, and the candle lay on its side, because he had been lying on his side as well.

A square card on a narrow pillar looks like a stamp on a broomstick. But Alice and Oliver knew two machines that could help. The first of them makes everything twice as wide. The second one makes a quarter turn. If the card went through the first and then through the second, the candle would be long, and then it would stand.

The machines in the shed stand on a belt that runs from right to left. Nobody knows why it was built like that, but Professor Abel says that it saves him a great deal of explaining. Alice put the card on the belt at the right end. It came out at the left end tall and slender, with the flame on top, as if it had been painted for the pillar.

![Figure 1. The belt runs from right to left. The card meets the stretching machine first and the turning machine second.](figs/01-en.svg)

Edmund does everything twice, so he wanted a second sign for the back door. This time Alice looked at the two boxes and wondered. Two machines, eight windows. Could one machine with four windows do the work of both?

## Two arrows ride the belt

We know how to read a machine from the last tale: its columns are the places where the two short arrows land, $(1,0)$ and $(0,1)$. So Alice did not send the card. She sent the two arrows, and she watched each of them at both stations.

| The arrow | After the first machine, $S$ | After the second machine, $R$ |
|---|---|---|
| One square to the right, $(1,0)$ | $(2,0)$ | $(0,2)$ |
| One square up, $(0,1)$ | $(0,1)$ | $(-1,0)$ |

![Figure 2. The two short arrows at each station of the belt. Read from right to left.](figs/02-en.svg)

The last column of the table holds all that we need. The places $(0,2)$ and $(-1,0)$ are the columns of the new machine. It is called the **product** of $R$ and $S$, and we write it $RS$:

$$RS=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}2&0\\0&1\end{pmatrix}=\begin{pmatrix}0&-1\\2&0\end{pmatrix}$$

Look at the order of the letters. An arrow $\mathbf x$ stands on the right of the machine, as in $S\mathbf x$. If $R$ is to work on that, it must come in from the left: $R(S\mathbf x)$. So the machine next to the arrow works first, and a product is read from right to left, just as the belt runs.

The rule works for each pair $A$ and $B$. The first arrow lands at the first column of $B$, and then $A$ sends this column on. So the first column of $AB$ is $A$ times the first column of $B$, the second is $A$ times the second, and so on.

## Oliver takes the short way

Oliver thought that this was a lot of riding for four numbers. He laid the two tables on top of each other and multiplied each number by the number under it: $0\cdot2$, then $-1\cdot0$, then $1\cdot0$, then $0\cdot1$. He set the dials to the results, sent an old card through, and waited at the tray.

What came out was a very small dot.

All four of his results were zero, and a machine with four zeros sends each point to the origin. You *can* multiply two tables entry by entry, and there are places where people do it. But it tells you nothing about two machines in a row, because an entry of $R$ does not wait for the entry of $S$ in the same window. It waits for whatever the first machine puts down in its slot.

The second attempt went wrong in a more interesting way. Oliver carried the two real machines to the back door and put them on the ground side by side. He is used to books, so he began at the left. The card for the back door went through the turning machine first and through the stretching machine second. It had the same picture as the first card, and the machines were the same two.

![Figure 3. The two doors of the shop. Both cards went through the same two machines, but not in the same order.](figs/03-en.svg)

::: {.verse}
**The Candle and the Cheese**

| A candle that lay on its side for the night
| Was pulled to a length that was slender and right,
| Was stood on its end, and was hung by the door,
| And people bought candles, and came back for more.
|
| Its brother was stood on its end at the start,
| And afterwards pulled, and came out like a tart.
| The card was the same, the machines were the same,
| And only the order was left for the blame.
|
| A lady looked in, and she said, "If you please,
| I noticed your picture. A pound of that cheese."
:::

If the candle lies while it is pulled, it gets longer. If it already stands, the pull goes across it, and it gets fat. The two arrows say it in numbers:

$$SR=\begin{pmatrix}2&0\\0&1\end{pmatrix}\begin{pmatrix}0&-1\\1&0\end{pmatrix}=\begin{pmatrix}0&-2\\1&0\end{pmatrix}$$

So $RS$ and $SR$ are two different machines. For ordinary numbers, $3\cdot5$ and $5\cdot3$ are the same. For matrices, **the order matters**. There are pairs that do not mind. Two turns can change places, because the angles add up in either order. So can a stretch to the side and a stretch upwards, because each of them works in its own direction. We say that such a pair **commutes**. But this is luck and must be checked each time.

## Rows, columns and breakfast

Riding is good for understanding, and too slow for a large table. The quick rule came from Edmund's counter. He sells two kinds of box, and he knows what is in each kind and what each thing weighs and costs.

| | Breakfast box | Baking box |
|---|---:|---:|
| Tins of tea | 2 | 1 |
| Bags of sugar | 1 | 2 |
| Sacks of flour | 1 | 3 |

This table is a matrix $B$. It takes in a number of boxes and gives out goods. The scales of the last tale are a matrix $A$, which takes in goods and gives out weight and price. One after the other, they turn boxes into weight and price:

$$AB=\begin{pmatrix}1&2&5\\4&3&2\end{pmatrix}\begin{pmatrix}2&1\\1&2\\1&3\end{pmatrix}=\begin{pmatrix}9&20\\13&16\end{pmatrix}$$

Where does the 20 come from? It is the weight of one baking box. A tin of tea weighs 1 kilogram, and there is 1 tin. A bag of sugar weighs 2, and there are 2 bags. A sack of flour weighs 5, and there are 3 sacks. That makes $1\cdot1+2\cdot2+5\cdot3=20$. We went along the first row of $A$ and down the second column of $B$, multiplied in pairs, and added.

![Figure 4. One entry of the product. Go along a row of the first matrix and down a column of the second one.](figs/04-en.svg)

That is the rule for each entry: the entry of $AB$ in row $i$ and column $j$ is **row $i$ of $A$ times column $j$ of $B$**. The weight of a box is a sum over everything that is in the box, and the row and the column are the two lists for this sum.

The same story shows when a product exists. The goods come out of $B$ and go into $A$, so both tables must speak of the same three goods. In numbers, the columns of $A$ and the rows of $B$ must be equally many. An $m\times n$ matrix times an $n\times p$ matrix is an $m\times p$ matrix, and the $n$ in the middle disappears. The scales times the scales is nonsense: weights and prices do not go into a slot that waits for tea, sugar and flour.

![Figure 5. The sizes of a product. What comes out of B must be what goes into A.](figs/05-en.svg)

## Three on the belt

With three machines on the belt, $A$, $B$ and $C$, we can replace $B$ and $C$ by one, or $A$ and $B$. Oliver expected trouble, because he had just been told that order matters. But nobody changes places here. The sheet goes through $C$, then $B$, then $A$, whichever two of them share a box:

$$(AB)C=A(BC)$$

![Figure 6. Two ways to put three machines into boxes. The sheet goes through the same three machines in the same order.](figs/06-en.svg)

So a product of three needs no brackets. The result is the same, but the work is not. To multiply two tables with 1000 rows and 1000 columns, you need 1000 multiplications for each of a million entries, which makes a thousand million. But if only one arrow $\mathbf x$ is to go through, there is no need to multiply the tables. $B\mathbf x$ costs a million multiplications, $A$ times the result costs another million, and so $A(B\mathbf x)$ costs two million.

With many arrows it is the other way round. Think of a flat dragon in a cartoon. It may have 100,000 corners, and each corner is turned, stretched and tilted, let us say by five machines. A corner has two numbers, and a machine with four windows uses each window once, so this costs 4 multiplications. For the whole dragon that makes $5\cdot4\cdot100{,}000=2{,}000{,}000$.

Now multiply the five matrices first. That takes four products, and each of them has four entries with 2 multiplications each, so the cost is $4\cdot8=32$. After that each corner goes through one machine only, and the whole dragon costs $32+400{,}000=400{,}032$. This has to happen again for each picture of the film, so it is worth the trouble.

One machine can also stand on the belt many times. Then we write powers: $R^2=RR$ is a half turn, and $R^4$ is a full turn, after which everything is as it was before. The matrix that does nothing is called the **identity matrix** $I$. It has 1 on the **main diagonal**, which runs from the upper left to the lower right, and 0 in all other places, because each short arrow must land where it started. It plays the part of the number 1: $AI=A$ and $IA=A$.

![Figure 7. The powers of the quarter turn, from right to left like the belt. After four of them the card is back.](figs/07-en.svg)

There is one more habit from ordinary numbers that we must leave outside the shed. If a product of numbers is 0, one of them is 0. Now look at this machine. A point that is 3 squares high lands 3 squares to the right, on the ground. How far to the right it was before is lost:

$$N=\begin{pmatrix}0&1\\0&0\end{pmatrix}\qquad N^2=\begin{pmatrix}0&0\\0&0\end{pmatrix}$$

The first run leaves the house as a line on the ground. The line has no height, so the second run leaves nothing. But $N$ is not zero. For the same reason we cannot cancel: from $AB=AC$ it does not follow that $B=C$, because $A$ may have thrown away just the thing in which $B$ and $C$ differ. The machine $N$ moves the lower row of a table up, and the old upper row is thrown away:

$$N\begin{pmatrix}1&2\\3&4\end{pmatrix}=N\begin{pmatrix}5&6\\3&4\end{pmatrix}=\begin{pmatrix}3&4\\0&0\end{pmatrix}$$

![Figure 8. A house that goes through N twice, from right to left. It becomes a line as long as the house was high, and then a point.](figs/08-en.svg)

## The road so far

![Figure 9. From two machines on a belt to the rules of the product.](figs/09-en.svg)

One machine can do the work of two, and which of them comes first does matter. The pillar has its slender candle. The fat one hung at the back door for a day, and Edmund has sold cheese ever since.

::: {.verse}
**Three on a Belt**

| Three boxes stood along a line,
| And each was sure its work was fine.
| "I'll join with him before we start!"
| "No, join with me. Leave him apart."
| "The pairs," the belt said, "are for you.
| The sheet goes through, as sheets will do.
| But change your places in the row,
| And what comes out, I do not know."
:::

Oliver felt sorry for the card that had become a cheese. He took it down, held it out to the tray, where things come *out*, and asked whether a machine could be made to give back what it had been given. That depends on the machine, as we shall see.

## The mathematical secret

> Let $A$ be an $m\times n$ matrix, and let $B$ be an $n\times p$ matrix with the columns $\mathbf b_1,\dots,\mathbf b_p$.
>
> **The product** $AB$ is the $m\times p$ matrix with the columns $A\mathbf b_1,\dots,A\mathbf b_p$. It does the work of $B$ first and of $A$ second: $(AB)\mathbf x=A(B\mathbf x)$.
>
> **Entry by entry:** $(AB)_{ij}=a_{i1}b_{1j}+a_{i2}b_{2j}+\dots+a_{in}b_{nj}$, which is row $i$ of $A$ times column $j$ of $B$.
>
> **Rules that hold,** if the sizes fit: $(AB)C=A(BC)$, $A(B+C)=AB+AC$, $(A+B)C=AC+BC$ and $AI=IA=A$.
>
> **Rules that fail:** $AB$ and $BA$ are often different. From $AB=0$ it does not follow that $A=0$ or $B=0$. From $AB=AC$ it does not follow that $B=C$.

The sign $(AB)_{ij}$ means the entry of $AB$ in row $i$ and column $j$. To add two matrices of the same size, add the entries in the same places. The rule $A(B+C)=AB+AC$ is the promise of the last tale, that a machine keeps sums, used for one column after the other. A bare $0$ stands here for a matrix with only zeros. If $A$ is not square, the $I$ on its left and the $I$ on its right have different sizes.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $AB$ | One machine in place of two on the belt | Put many steps into one matrix |
| Read from the right | The belt that runs from right to left | Know which machine works first |
| Row times column | The weight of a baking box | Find one entry quickly |
| The order matters | A slender candle and a cheese | Never change places without a check |
| Sizes | Boxes, goods, weight and price | See whether a product exists |
| $(AB)C=A(BC)$ | Three machines, any two in one box | Choose the pair that costs less work |
| $N^2=0$ | A house, a line, a point | Remember that we cannot cancel |

## Think about it

1. The shear $L=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ makes the house lean. What are $L^2$ and $L^3$? What will $L^{10}$ be?
2. Take $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ and $B=\begin{pmatrix}2&0\\1&3\end{pmatrix}$. Find $AB$ and $BA$.
3. Somebody orders 3 breakfast boxes and 2 baking boxes. Find the weight and the price in two ways: first the goods and then the scales, and with $AB$ at once.

::: {.answers}
**Answers.** 1. The upper right entry counts the shears: $L^2=\begin{pmatrix}1&2\\0&1\end{pmatrix}$, $L^3=\begin{pmatrix}1&3\\0&1\end{pmatrix}$, and $L^{10}$ has a 10 there. Each shear pushes the arrow $(0,1)$ one more square to the right. 2. $AB=\begin{pmatrix}4&6\\10&12\end{pmatrix}$ and $BA=\begin{pmatrix}2&4\\10&14\end{pmatrix}$. They are different. 3. The goods are $B(3,2)=(8,7,9)$ (we write the columns lying down here, to save space), that is 8 tins, 7 bags and 9 sacks. The scales give $A(8,7,9)=(67,71)$. With $AB$ at once: $9\cdot3+20\cdot2=67$ kilograms and $13\cdot3+16\cdot2=71$ coins.
:::

## History notes

**A rule that would not leave Max Born alone.** In the summer of 1925, Werner Heisenberg, who was then the assistant of Max Born, had hay fever and took leave to go to the sea. He left a paper with Born. In it, square tables of numbers from the inside of the atom were multiplied by a strange rule. Born said later that he could not take his mind off this rule. After a week of thinking and trying, he remembered something that he had once learned from his teacher Rosanes in Breslau: the tables were matrices, and the rule was the product of matrices. In this new physics a product depends on the order, as it does on the belt with the candles.

*Source: Max Born, "The Statistical Interpretation of Quantum Mechanics", Nobel Lecture, 11 December 1954.*
