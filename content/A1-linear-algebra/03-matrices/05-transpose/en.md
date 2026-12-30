---
title: The Two Clerks
form: 2
quote: "We have agreed on all six numbers for years. That is no reason to speak to him."
by: "The clerk of the shelves, to the candle"
---

Edmund did everything twice, and so he had two clerks. They sat at one desk, face to face, with one candle and one bottle of ink between them, and each of them kept a book about the same two parcels. The shop sells a small parcel and a large one. The clerk of the shelves had to know what must be taken from each shelf. The clerk of the parcels had to know what must go into each parcel.

When Alice and Oliver came to bring back a cigar box that Edmund had forgotten, the two gentlemen had not spoken to each other since breakfast.

| The clerk of the shelves | Small parcel | Large parcel |
|---|---:|---:|
| Tea | 1 | 2 |
| Sugar | 2 | 3 |
| Candles | 0 | 4 |

| The clerk of the parcels | Tea | Sugar | Candles |
|---|---:|---:|---:|
| Small parcel | 1 | 2 | 0 |
| Large parcel | 2 | 3 | 4 |

"His book lies on its side," said the first clerk to the candle. "His book lies on *its* side," said the second one to the ink. The six numbers were the same. Is one of the books wrong, and if not, why should anybody need both?

## A mirror on the diagonal

Neither of them is wrong. What is a row in one book is a column in the other. Alice stood a pocket mirror on the first table, from the upper left corner downwards across the numbers, along the places with equal row and column. This slanting line is the **main diagonal**. The numbers on the line stay where they are. All the others change sides: what stood in row 3 and column 2 now stands in row 2 and column 3.

The new table is called the **transpose** of the old one. If the matrix is $K$, we write $K^{\mathsf T}$ with a small T:

$$K=\begin{pmatrix}1&2\\2&3\\0&4\end{pmatrix}\qquad K^{\mathsf T}=\begin{pmatrix}1&2&0\\2&3&4\end{pmatrix}$$

A table with 3 rows and 2 columns becomes one with 2 rows and 3 columns. If you do it twice, you have the first table again. We have met such a pair already: of the two shears that Edmund took out of a machine, to the right and upwards, each one is the transpose of the other.

![Figure 1. The diagonal runs through 1 and 3, and these stay. The row of the tea becomes a column, and so do the other rows.](figs/01-en.svg)

::: {.verse}
**Two Clerks and One Candle**

| Two clerks kept one shop, and they shared the same light.
| The one wrote across what the other wrote down.
| "Your book," said the left one, "is wrong," and the right
| Said, "Yours is the silliest book in the town."
|
| They counted the tea and they counted the string,
| The candles, the corks, and the mice on the floor,
| And both had the same, to the very last thing,
| And both of them quarrelled a little bit more.
:::

## Forty-one small parcels

Is that all, a table that has been turned round? Oliver thought that there was more in it. The book of the first clerk is a machine: parcels go in, goods come out. An order for 5 small and 2 large parcels gives

$$\begin{pmatrix}1&2\\2&3\\0&4\end{pmatrix}\begin{pmatrix}5\\2\end{pmatrix}=\begin{pmatrix}9\\16\\8\end{pmatrix}$$

that is, 9 tea, 16 sugar and 8 candles. The second book takes goods and gives parcels. So it must be the way back, Oliver decided, the lever BACK in the form of a book. He put the 9, 16 and 8 into the turned table and wrote the result on a slip for the packer.

An hour later there were small parcels on the counter, on the stairs and on the clerk of the shelves. The slip said 41 small ones and 98 large ones.

![Figure 2. The order goes through the table, and then through the turned table. It does not come home.](figs/02-en.svg)

What had gone wrong? Look at how the 41 is made: $1\cdot9+2\cdot16+0\cdot8$. That is tea times tea and sugar times sugar. Nobody who wants to open parcels multiplies tins of tea by tins of tea. The transpose only lets rows and columns change places, and that is usually not the way back. For an inverse we would need a square table in any case. Even then the two are different as a rule: the shear to the right is undone by a shear to the left, and not by a shear upwards. There are exceptions. The quarter turn has the rows $(0,-1)$ and $(1,0)$, and its transpose, with the rows $(0,1)$ and $(-1,0)$, really is the quarter turn back.

## What the second book is for

So what is the second book good for? The professor's answer was to put something else into it, and he took the price list from the wall. A tin of tea costs 4 coins, a bag of sugar 3 and a candle 2. What does a small parcel cost? One tea, two sugar, no candles, that is $4+6+0=10$. A large one costs $8+9+8=25$. For this we need everything that is in one parcel, and just that is a row in the second book:

$$\begin{pmatrix}1&2&0\\2&3&4\end{pmatrix}\begin{pmatrix}4\\3\\2\end{pmatrix}=\begin{pmatrix}10\\25\end{pmatrix}$$

The first book turns numbers of parcels into numbers of goods. The second one turns prices of goods into prices of parcels. The goods go one way and the prices go the other way, and it is the same six numbers that carry both.

Now the bill can be written in two ways.

| Who | What he multiplies | The bill |
|---|---|---:|
| The clerk of the shelves | Goods and prices of goods: $9\cdot4+16\cdot3+8\cdot2$ | 100 |
| The clerk of the parcels | Parcels and prices of parcels: $5\cdot10+2\cdot25$ | 100 |

![Figure 3. Above, the order becomes goods. Below, the prices of the goods become prices of the parcels. Both ways give one bill.](figs/03-en.svg)

It has to be so. Both clerks add up the same coins. One goes along the shelves, and the other goes from parcel to parcel.

Such a bill is a **dot product**, as in Chapter 1: multiply the numbers that belong together and add. With the transpose it can be written as a product of matrices. A list of numbers is a table with one column, its transpose is one row, and a row times a column is one number:

$$\begin{pmatrix}4&3&2\end{pmatrix}\begin{pmatrix}9\\16\\8\end{pmatrix}=4\cdot9+3\cdot16+2\cdot8=100$$

Mind the order. A column times a row, the other way round, is not a number but a table with nine entries.

## The mirror turns the order round

The parcels must be weighed too. On a card at the scales there is a second machine: from goods it makes weight and price. If $K$ goes first and the card $C$ second, then $CK$ makes weight and price from parcels at once:

$$CK=\begin{pmatrix}1&2&1\\4&3&2\end{pmatrix}\begin{pmatrix}1&2\\2&3\\0&4\end{pmatrix}=\begin{pmatrix}5&12\\10&25\end{pmatrix}$$

The clerk of the parcels wants this in his own way, on its side. May he turn each of the two tables and multiply? If he leaves them in their order, he gets a table with three rows and three columns, and there are no three parcels. The right way is

$$(CK)^{\mathsf T}=K^{\mathsf T}C^{\mathsf T}$$

and the reason is in each single number.

Look at the 25. It comes from the row "price" of $C$ and the column "large" of $K$. In a product the rows come from the left table and the columns from the right one. After the turn "large" is a row and "price" is a column. So the table with "large" must stand on the left now, and that is $K^{\mathsf T}$.

![Figure 4. The number 25 before and after the turn. What was a row is a column, so the two tables change places.](figs/04-en.svg)

Oliver, who was still sitting among his parcels, now saw why the two bills must agree without counting any coins. The goods are $K\mathbf x$, where $\mathbf x$ is the order, and the prices are $\mathbf p$. The first clerk multiplies goods by prices. As a row times a column this is $(K\mathbf x)^{\mathsf T}\mathbf p$. Now use the rule for the product $K\mathbf x$. Its transpose is $\mathbf x^{\mathsf T}K^{\mathsf T}$, so the same bill is $\mathbf x^{\mathsf T}K^{\mathsf T}\mathbf p$. In a product of three we may begin with the last two. $K^{\mathsf T}\mathbf p$ is the list of the parcel prices, 10 and 25, and $\mathbf x^{\mathsf T}$ is the row with 5 and 2. Their product is the bill of the second clerk. This time Oliver was right, and he said so to each clerk separately.

## Tables that are their own mirror image

Besides the shop in the village Edmund has a stall at the mill and another one at the harbour. The clerks keep a table of the roads between these places, in kilometres.

| From, to | Village | Mill | Harbour |
|---|---:|---:|---:|
| Village | 0 | 3 | 5 |
| Mill | 3 | 0 | 4 |
| Harbour | 5 | 4 | 0 |

This was the only page about which they had never quarrelled. A road is as long there as it is back, so the mirror changes nothing: $R^{\mathsf T}=R$. Such a matrix is called **symmetric**. It must be square, or the mirror image would have another form. If the table held the time on foot, and the mill were on a hill, the way up would take longer than the way down, and there would be something to quarrel about again.

![Figure 5. A road is as long there as it is back. Equal colours are the same road.](figs/05-en.svg)

Two symmetric tables multiplied do not always give a symmetric one, because the mirror turns the order round and makes $BA$ from $AB$. A stretch and a reflection show it:

$$\begin{pmatrix}2&0\\0&1\end{pmatrix}\begin{pmatrix}0&1\\1&0\end{pmatrix}=\begin{pmatrix}0&2\\1&0\end{pmatrix}$$

But one product is always symmetric, whatever table you begin with: the mirror image of the table times the table itself. In $(K^{\mathsf T}K)^{\mathsf T}$ the two factors change places and each is turned, and so $K^{\mathsf T}K$ comes out again. For the parcels it is

$$K^{\mathsf T}K=\begin{pmatrix}5&8\\8&29\end{pmatrix}$$

Each number here is the dot product of two parcels. The small one with itself gives $1\cdot1+2\cdot2+0\cdot0=5$, and the small one with the large one gives $1\cdot2+2\cdot3+0\cdot4=8$. Think of a parcel as an arrow in a room. Each tin of tea is a step to the right, each bag of sugar a step forwards, and each candle a step upwards. Then 5 and 29 are the squares of the two lengths, and the 8 tells us about the angle. In Chapter 1 the cosine of an angle was the dot product divided by the two lengths. Here that is $\frac{8}{\sqrt5\,\sqrt{29}}\approx0.66$. The cosine is 1 for two arrows in the same direction and 0 for a right angle, so our two parcels lie somewhere between. If they had no goods in common, there would be 0 instead of the 8, and the arrows would stand at a right angle.

So this small table keeps all lengths and angles, and we shall need it in Chapter 11, when we look for the best answer to a question that has none.

![Figure 6. The two parcels as arrows. The 5 and the 29 in the table give their lengths, and with the 8 we get the cosine of the angle between them.](figs/06-en.svg)

## The road so far

![Figure 7. From two books to the table that is its own mirror image.](figs/07-en.svg)

Neither book was wrong, and the shop needs both: one for the goods that go out, and one for the prices that come back. The same thing happens in much larger shops. When a computer program learns, numbers run forwards through its matrices and an answer comes out. If the answer is wrong, the program must find out how much each number on the way had to do with the mistake. For this it goes back and multiplies by the transposes, as the second clerk does with the prices.

::: {.verse}
**One Hundred Coins**

| Down the road went the sugar, the candles, the tea,
| In seven brown parcels, as neat as could be.
| Up the road came the money, in one heavy sack,
| For the parcels go out and the prices come back.
| One clerk did the sum from the shelf to the door,
| The other by parcels, laid out on the floor,
| And each of them found, to his deepest regret,
| That the other was right, and he hasn't smiled yet.
:::

Edmund had hoped to end the quarrel once and for all. He had ordered a machine that says what must be fetched from the shelves, and it does so for two villages at once, his own and the one on the mountain. It came the same afternoon on a cart, and Alice and Oliver went along to the red brick shed, where all the machines are kept. The machine was wider than the door. What do you do with a matrix that does not go through the door?

## The mathematical secret

> The **transpose** $A^{\mathsf T}$ of a matrix $A$ has the rows of $A$ as its columns. If $A$ has $m$ rows and $n$ columns, then $A^{\mathsf T}$ has $n$ rows and $m$ columns, and $(A^{\mathsf T})^{\mathsf T}=A$.
>
> **Dot product:** for two columns $\mathbf x$ and $\mathbf y$ of the same length, $\mathbf x\cdot\mathbf y=\mathbf x^{\mathsf T}\mathbf y$.
>
> **Products:** $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$. The order turns round. So $(A\mathbf x)\cdot\mathbf p=\mathbf x\cdot(A^{\mathsf T}\mathbf p)$.
>
> **Symmetric:** a square matrix is symmetric if $A^{\mathsf T}=A$. For each matrix $A$ the product $A^{\mathsf T}A$ is symmetric, and its entries are the dot products of the columns of $A$.
>
> **Not the inverse:** in general $A^{\mathsf T}$ does not undo $A$.

The raised T is not a power. It says "turn the table over its main diagonal". The dot between two lists means "multiply the pairs and add", and $\mathbf x$ and $\mathbf p$ can be read as the order and the prices.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Transpose $A^{\mathsf T}$ | Two books, one on its side | Change rows into columns |
| $(A\mathbf x)\cdot\mathbf p=\mathbf x\cdot(A^{\mathsf T}\mathbf p)$ | Goods go out, prices come back | Write one bill in two ways |
| $\mathbf x^{\mathsf T}\mathbf y$ | One row of prices, one column of goods | Write a dot product as a product |
| $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$ | "Price" was a row and is a column now | Turn a product correctly |
| Symmetric matrix | The road is as long there as it is back | Keep distances and other mutual things |
| $A^{\mathsf T}A$ | What two parcels have in common | Read lengths and angles from a table |

## Think about it

1. Write the transpose of $\begin{pmatrix}1&0&2\\3&-1&4\end{pmatrix}$. Which numbers stay in their place?
2. The machine $\begin{pmatrix}2&1\\1&1\end{pmatrix}$ is symmetric, and its inverse is $\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$. This is symmetric too. Must that be so for each symmetric matrix with an inverse?
3. Oliver wants to split $\begin{pmatrix}1&4\\2&3\end{pmatrix}$ into a symmetric table and one that changes all its signs in the mirror. Can he?

::: {.answers}
**Answers.** 1. $\begin{pmatrix}1&3\\0&-1\\2&4\end{pmatrix}$. The numbers on the main diagonal stay, that is 1 and $-1$. 2. Yes. Take $AA^{-1}=I$ and turn both sides. The order changes, and $I$ is its own mirror image, so $(A^{-1})^{\mathsf T}A^{\mathsf T}=I$. This says that the turned inverse undoes $A^{\mathsf T}$. If $A^{\mathsf T}=A$, it undoes $A$, and so it is $A^{-1}$ itself. 3. Yes. In the places with 4 and 2 he puts the mean 3 into the first table and the rest, 1 and $-1$, into the second: $\begin{pmatrix}1&3\\3&3\end{pmatrix}+\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. On the main diagonal of the second table there must be zeros, because only 0 is equal to its own opposite.
:::

## History notes

**A square on a red wall.** In 1868 a piece of painted plaster was found in Cirencester in England. In the second century somebody had scratched five Latin words into it, one under the other: ROTAS, OPERA, TENET, AREPO, SATOR. In English that is about "Arepo the sower holds the wheels carefully". Nobody has met the name Arepo anywhere else. The same square was found in Pompeii too. You can read it across or downwards, and the words are the same. A mathematician would say that this table of letters is symmetric, and the two clerks could have read it together without a quarrel.

*Source: Roman Inscriptions of Britain, RIB 2447.20.*
