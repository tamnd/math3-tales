---
title: Alice Meets the Three Machines Again
form: 2
quote: "Visitors are asked to leave their average at the door. It will be given back to them on the way out."
by: "Notice on the first machine"
---

The three machines were an hour late, because at the footbridge each of them had stopped to let the other two go first. In the end Oliver pushed all three across in one go, which they thought rude. Now they stood in a row between the irises, and each of them wore a small empty card on its front, as people do at a meeting where nobody knows anybody.

Alice knew them well. They live in the red brick shed behind Professor Abel's garden, and in Chapter 13 they could do the work of any other machine: the first one turns, the second one stretches, and the last one turns again. The professor had brought them because of Margaret's notebook. But a notebook is not a machine. It moves nothing. What can one do with three machines and a table full of flowers? And could they find the directions of the last tale without first making the matrix $S$?

![Figure 1. The three machines among the irises, with their three cards.](figs/01-en.svg)

## Three cards

They began with something small. The five pumpkin leaves went in, centred, as a table $Z$ with five rows and two columns. The machines hummed for a moment. Then there was something written on each card.

![Figure 2. The centred table of the leaves is the product of three cards.](figs/02-en.svg)

| Card | Letter | What is written on it | For the leaves |
|---|---|---|---|
| The recipes | $W^{\mathsf T}$ | The principal directions, one in each row | $(0.71,\ 0.71)$ for size and $(-0.71,\ 0.71)$ for shape |
| The strengths | $\Sigma$ | How long the column of the scores is along each direction | $6$ and $2$ |
| The places | $U$ | Where each leaf stands along each direction, one row for each leaf | Leaf 4 has $0.47$ and $0.71$ |

In Chapter 13 the first card had the letter $V$. Here we write $W$, because its rows are the weights $\mathbf w_1$ and $\mathbf w_2$ of the last tale. On paper the first card stands at the right end, because it is next to the thing that goes in.

Multiply the three cards, and the table comes back. Leaf 4, for example, is $1$ centimetre wider than the average. Its size gives place times strength times weight, and its shape gives the same kind of product:

$$0.47\cdot6\cdot0.71+0.71\cdot2\cdot(-0.71)\approx2-1=1.$$

The leaf is large, and that makes it $2$ centimetres wider. It is also long for its width, and that takes $1$ centimetre away.

So a table is a kind of machine after all. Put in the weights of a mixture, and out come the scores of all five leaves. That is what $Z\mathbf w$ did in the last tale, when nobody thought of calling it a machine.

## How they find the cards

The first machine had never heard of the matrix $S$. It takes hold of two columns of the table and asks one question: do they stand at a right angle? Two columns do so when their products, row by row, add up to $0$. For width and length the sum is $16$. So the machine turns the two axes, as Alice turned her ruler, until the sum is $0$.

| Leaf | 1 | 2 | 3 | 4 | 5 | Length of the column |
|---|---:|---:|---:|---:|---:|---:|
| Width − 4 | −3 | −1 | 0 | 1 | 3 | 4.47 |
| Length − 5 | −3 | −1 | 0 | 3 | 1 | 4.47 |
| First column after the turn | −4.24 | −1.41 | 0 | 2.83 | 2.83 | 6 |
| Second column after the turn | 0 | 0 | 0 | 1.41 | −1.41 | 2 |

We have seen the last two lines before. They are the scores of the leaves for size and for shape.

The second machine measures each new column. Its length is the square root of the sum of its squares, and these lengths, $6$ and $2$, are the **singular values**. The last machine divides each column by its length. That does not sound like the turn of Chapter 13, and yet it is the same machine. The columns that it writes on its card have the length $1$ and stand at right angles. A table like that carries an arrow somewhere else without changing its length, as a turn or a mirror does. All the lengths have gone to the second machine, and what is left tells only the places.

If there are more than two columns, the first machine takes them two by two, again and again, until each pair stands at a right angle.

The three cards together are the **singular value decomposition** of the centred table, or SVD for short. We write $Z=U\Sigma W^{\mathsf T}$.

## Why the two roads meet

Are the recipes really the principal directions? Let us make $S$ this once, but write the three cards in place of the table. For $Z^{\mathsf T}Z$ we need the table laid on its side. In tale 14.2 we saw what this does to a product: each factor is laid on its side, and their order is reversed. So $Z^{\mathsf T}=W\Sigma U^{\mathsf T}$, where $\Sigma$ looks the same as before. Now the two cards with the places stand next to each other. The columns of $U$ have length $1$ and stand at right angles, so $U^{\mathsf T}U$ is the matrix that changes nothing, and it drops out:

$$Z^{\mathsf T}Z=W\Sigma U^{\mathsf T}U\Sigma W^{\mathsf T}=W\Sigma^2W^{\mathsf T}.$$

Send the arrow $\mathbf w_1$ through this product. The first machine turns it to $(1,\ 0)$. The strengths work twice and make $(36,\ 0)$ of it. Then $W$ turns it back, to $36\,\mathbf w_1$. In the end $\mathbf w_1$ has only been stretched, by the square of the first singular value, and so it is an eigenvector. To get from $Z^{\mathsf T}Z$ to $S$ we divide by $n-1$, which is $4$ for five leaves.

| Direction | Singular value | Its square | Divided by 4 | Variance in tale 14.3 |
|---|---:|---:|---:|---:|
| Size | 6 | 36 | 9 | 9 |
| Shape | 2 | 4 | 1 | 1 |

A singular value is a length and not a variance. If you want to know the share of a direction, take the squares. The first direction holds $36$ parts of $40$, which is 90 per cent. With $6$ parts of $8$ you would get 75 per cent, and this is a common mistake.

## The machine that was proud of itself

Now came the irises, and Oliver wanted to save time. He copied the five flowers straight from the notebook and put them in without taking off the average. The first machine turned for a while, blew a whistle, and pointed. According to the second card, this one direction held 96 per cent of everything. Oliver fetched a spade, in case it was treasure.

::: {.verse}
**The Proud Machine**

| The great machine went round and round,
|     It hummed a little tune,
| It pointed at a piece of ground
|     That sunny afternoon.
|
| So Oliver ran up to stare.
|     It gave a cheerful whistle.
| He looked, and there was only air,
|     Some grass, and half a thistle.
|
| It was the middle of the bed,
|     As all the garden knew.
| "First take that off," the old man said,
|     "And see what it will do."
|
| They took it off. It hummed once more,
|     And now it turned its head
| To show what no one saw before:
|     The way the flowers spread.
:::

Alice compared the recipe with the average flower. The average flower has the measurements $(5.74,\ 3.16,\ 3.68,\ 1.20)$, and an arrow of length $1$ towards it is easy to calculate.

| | Sepal length | Sepal width | Petal length | Petal width |
|---|---:|---:|---:|---:|
| The machine's direction, raw table | 0.74 | 0.40 | 0.51 | 0.17 |
| Arrow towards the average flower | 0.75 | 0.42 | 0.48 | 0.16 |
| The machine's direction, centred table | 0.28 | −0.04 | 0.88 | 0.39 |

The first two lines are nearly the same. The machine had worked hard and found out where the flowers are.

![Figure 3. Two features of the five irises. Without centring, the arrow goes from the origin to the cloud. With centring, it lies along the cloud.](figs/03-en.svg)

The reason is that the machines measure everything from the origin. In the raw table, the origin is a flower with four zeros. All real flowers are far away from it, and all in nearly the same direction, so this direction wins. A large share therefore does not prove that you did the right thing. First take off the average, and then the origin is in the middle of the cloud, and the only thing left to find is how the flowers differ.

## One layer after another

After that, the centred irises went in, and the strengths came out as $4.83$, $0.53$, $0.22$ and $0.07$. Each strength has one column of places and one row of recipes. Multiply these three, and you get a whole table of five rows and four columns. We call it a **layer**. The four layers, added up, are the centred table.

![Figure 4. The centred table of the five irises and its layers. The stronger the colour, the farther the number is from 0. The numbers are rounded at the end, so a sum can miss by 0.1.](figs/04-en.svg)

In the first layer all rows have the same pattern, only stronger or weaker or with the signs turned round. That is why the layer can be told so shortly: one recipe, and one number for each flower. For flower 3 this number is $4.83\cdot0.25\approx1.20$, its first score.

Let us build flower 3 again. Begin with the average flower, add the first layer, then the second, and so on.

| Flower 3, built from | Sepal length | Sepal width | Petal length | Petal width |
|---|---:|---:|---:|---:|
| The average only | 5.74 | 3.16 | 3.68 | 1.20 |
| and 1 layer | 6.08 | 3.11 | 4.73 | 1.67 |
| and 2 layers | 6.27 | 3.33 | 4.69 | 1.64 |
| and 3 layers | 6.30 | 3.31 | 4.68 | 1.64 |
| and all 4 layers | 6.30 | 3.30 | 4.70 | 1.60 |

After two layers no number of this flower is wrong by more than half a millimetre. For all five flowers the largest error is about one millimetre, and Margaret's ruler was not much better than that. So the two smallest strengths can go, and with them the two last numbers of each flower.

## Which road to take

Both roads lead to the same directions, so one may ask why we need the machines. For Margaret's thousand flowers the matrix $S$ has only four rows and four columns, and it is quickly made. But the old road has two weak places.

The first is accuracy. Suppose that somebody measures four stalks with two rulers, and that the rulers nearly agree. The centred columns are $(1,\ -1,\ 0.0001,\ -0.0001)$ and $(1,\ -1,\ -0.0001,\ 0.0001)$. The matrix $Z^{\mathsf T}Z$ needs the sums of the products, $2.00000002$ and $1.99999998$. A calculator with eight digits writes $2.0000000$ for both. Now the two columns look exactly equal, and the small difference between the rulers is gone for ever. The machines turn the columns of the table itself. After the turn the small difference stands alone in a column of its own, and there it can be measured. The strengths are $2$ and $0.0002$, and a calculator with eight digits can hold both.

The second is size. Think of a hundred photographs, each with $64$ rows of $64$ points. Each photograph is an object and each point is a feature, so the table has $100$ rows and $4{,}096$ columns.

![Figure 5. A table of a hundred photographs and its matrix S, drawn to the same scale.](figs/05-en.svg)

The matrix $S$ has more than sixteen million entries, about forty times as many as the table, and they say nothing that is not in the table. And there is not much to find. The differences of the hundred photographs from their average add up to $0$, so the last one follows from the other ninety-nine. At most $99$ strengths are different from $0$.

| | Through the matrix $S$ | Straight from the table |
|---|---|---|
| Good when | There are many rows and few columns | There are many columns, or small differences count |
| Weak place | Squares swallow small numbers, and $S$ may be huge | More work for a very long table |
| What it gives | Directions and variances. The scores need one more product | Directions, strengths and places together |
| Still necessary | Centring, and a choice of the units | Centring, and a choice of the units |

The machines find the same directions as the last tale, so they fail in the same places: a ring, a slip of the pen, a small difference that matters. If two strengths are equal, their directions are not fixed. And if the machine turns a recipe round, with a minus in place of each plus, it does the same with the places. The product is as before.

## The road so far

![Figure 6. From the table to the scores by the short road.](figs/06-en.svg)

Before they left, the machines gave Alice their three cards. She pinned them to the door of the garden shed, with a rhyme under them:

::: {.verse}
**The Three Cards**

| The first card shows you where to look,
|     The second tells how wide
| The flowers of the garden book
|     Are spread from side to side.
|
| The third card gives each flower its place,
|     A row for every one.
| Now multiply, and in its space
|     Each number is. You're done.
|
| You need not multiply the whole
|     Big table by its twin.
| Take off the average. That's the toll.
|     Then let the table in.
:::

Can the directions be found without making $S$? Yes. Turn the columns of the centred table until they stand at right angles, and the directions, the strengths and the places are all there. Two layers were nearly enough for flower 3. But Alice had one doubt left. The machines look for the directions in which the flowers differ most. Suppose that somebody looks for something else, a flat sheet that passes as near as possible to all the flowers. Would that be a better map?

## The mathematical secret

> Let $Z=X-\mathbf 1\mathbf m^{\mathsf T}$ be the centred table of $n\ge2$ objects with $d$ features, and $r$ its rank, the number of layers that are not $0$. Then
>
> $$Z=U\Sigma W^{\mathsf T}=\sum_{k=1}^{r}\sigma_k\,\mathbf u_k\mathbf w_k^{\mathsf T},\qquad\sigma_1\ge\dots\ge\sigma_r>0.$$
>
> The columns $\mathbf u_k$ of $U$ are unit vectors at right angles to each other, and so are the columns $\mathbf w_k$ of $W$.
>
> **Directions:** $\mathbf w_k$ is an eigenvector of $S=\frac1{n-1}Z^{\mathsf T}Z$, with eigenvalue $\lambda_k=\dfrac{\sigma_k^2}{n-1}$.
>
> **Scores:** $T=ZW=U\Sigma$. Row $i$ holds the scores of object $i$.
>
> **Rank:** $r\le n-1$ and $r\le d$.

Read the first line like this. The letter $\mathbf 1$ is a column of ones, and $\mathbf 1\mathbf m^{\mathsf T}$ is a table in which each row is the average, so the subtraction centres the table. The sign $\sum$ with $k=1$ below and $r$ above adds up the layers, from the first to the last. A column times a row, $\mathbf u_k\mathbf w_k^{\mathsf T}$, is a whole table. If two of the $\sigma_k$ are equal, their directions can be chosen in many ways.

Why is $ZW=U\Sigma$? Multiply $Z=U\Sigma W^{\mathsf T}$ by $W$ from the right, and use $W^{\mathsf T}W=I$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| SVD of a centred table | Three machines with three cards | Get directions, spreads and scores together |
| Singular value | The length of a turned column | See how much the objects differ along a direction |
| $\lambda=\sigma^2/(n-1)$ | A length, squared and shared out | Go from the machines to the variances |
| Centring first | An arrow along the bed, not to the bed | Find how the objects differ, not where they are |
| Layer | One recipe, stronger or weaker in each row | Rebuild the table from few numbers |
| The short road | A long low table beside a huge square | Save digits and space |

## Think about it

1. A centred table has $11$ rows and two columns, and its singular values are $10$ and $5$. What are the variances along the two directions, and what is the share of the first?
2. Six objects have fifty features each. How many singular values of the centred table can be different from $0$?
3. A friend shows you a first direction with a share of 99 per cent. All its weights are positive, and they are nearly in the same proportion as the averages of the columns. What do you ask?

::: {.answers}
**Answers.** 1. $100/10=10$ and $25/10=2.5$. The share is $10/12.5$, which is 80 per cent. 2. At most five. The six rows add up to $0$, so the last row follows from the others. 3. Ask if the table was centred. The sum of each column must be $0$. If it is not, the machine has probably found the average and not the differences.
:::

## History notes

**Sixteen faces.** In 1991 Matthew Turk and Alex Pentland, at the Massachusetts Institute of Technology, wanted a computer to recognize people it knew. Their pictures had 128 rows of 128 points, so each face was one object with 16,384 features. A covariance matrix with 16,384 rows was too much work for them. But they had only sixteen faces, and they wrote that so few pictures can give no more than fifteen directions with a meaning. It was enough to solve a matrix with sixteen rows. The directions, drawn as pictures, look like faces themselves, and the authors called them eigenfaces. And before all this they did what Oliver forgot: they took off the average face.

*Source: M. Turk and A. Pentland, "Eigenfaces for Recognition", Journal of Cognitive Neuroscience 3 (1), 1991, pages 71 to 86.*
