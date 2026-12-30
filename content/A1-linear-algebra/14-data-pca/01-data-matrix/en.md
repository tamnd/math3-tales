---
title: The Notebook of a Thousand Flowers
form: 2
quote: "The average flower was charming, and it was a great pity that she did not exist."
by: "Alice, on the first page of the notebook"
---

To reach Margaret's garden you had to cross a wooden bridge, which was so narrow that two polite people could never get past each other, since each of them would stop to let the other go first. On the far side, small paths wandered among the flower beds as if they had forgotten where they meant to go. In spring the whole garden was full of irises, and if you stood still for long enough you could hear them open, with a sound like the turning of a page.

The iris is a flower in a hurry. It opens in the morning, and a few days later it is gone. So every day, before she watered the plants, Margaret went out with a small ruler and a notebook, bent down to each new flower, and wrote down its size as carefully as a tailor who measures a very important customer. Flowers fade, but numbers do not know how to. By this spring there were a thousand flowers in the notebook.

Oliver opened it and expected to find a garden. He found only numbers. They stood in straight rows on page after page, like soldiers who have stood to attention for so long that nobody can remember what it was for.

"I thought this was a book about flowers," he said, rather sadly.

"So it is," said Margaret. "But the flowers in there speak in numbers, and I am too old to follow them all at once. I should like to know which of them are alike, and whether they keep together in groups."

It was too late to ask the flowers. Most of those in the notebook had dropped their petals in other springs. If anybody was going to answer Margaret, they would have to learn the language of the numbers.

## Four measurements of one flower

An iris has three large sepals, which spread out like the skirts of a coat, and three smaller petals that grow between them. Margaret measured the length and the width of one sepal, and then the length and the width of one petal. So each flower left four numbers behind it in the world.

![Figure 1. The four measurements of an iris. This is flower 3 in the table below.](figs/01-en.svg)

Alice copied out five of the flowers. All the measurements are in centimetres.

| Flower | Sepal length | Sepal width | Petal length | Petal width |
|---|---:|---:|---:|---:|
| 1 | 5.1 | 3.5 | 1.4 | 0.2 |
| 2 | 4.9 | 3.0 | 1.4 | 0.2 |
| 3 | 6.3 | 3.3 | 4.7 | 1.6 |
| 4 | 6.5 | 3.0 | 5.8 | 2.2 |
| 5 | 5.9 | 3.0 | 5.1 | 1.8 |

Then she sharpened her pencil and called the flowers back. She drew each sepal and each petal just as long and as wide as its numbers said. One after another, five flowers that had faded long ago appeared on the paper, with the sizes they had on the day they opened.

![Figure 2. One sepal and one petal of each flower, drawn from the measurements at the same scale.](figs/02-en.svg)

The petals of flowers 1 and 2 were short and very narrow, like a slip of the pen. The petals of the other three were long and wide and altogether more dignified. With only five flowers, the eye could already see two groups. But there were a thousand in the notebook, and the pencil would very likely run out before the flowers did. The numbers would have to learn to do this work by themselves.

## The garden becomes a matrix

The four measurements of a flower, written in their proper order, form a vector. The first flower is:

$$\mathbf x_1=(5.1,\ 3.5,\ 1.4,\ 0.2)$$

Alice stacked the five vectors, one flower to a row. The garden, with all its bees and its smell of wet earth, folded itself up into a small table of numbers that you could cover with your hand. Each of its columns is one **feature**, which is something that was measured in the same way on every flower. A table of numbers with rows and columns is a **matrix**, and this one is the **data matrix**, and its name is $X$.

![Figure 3. The data matrix of the five flowers. Read along a row to meet one flower. Read down a column to meet one feature.](figs/03-en.svg)

It is a curious sort of page, because it makes sense in both directions. Read along row 3, and you have the whole life story of flower 3. Read down column 3, and you have the story of the petal length, told by all five flowers in turn.

The name of the species, such as setosa or virginica, has to wait outside. It is a label and not a measurement, and nobody knows what you get when you add a setosa to a virginica. Margaret kept it in the margin, like a card with a guest's name on it, so that she could check later whether the numbers had put the flowers into the right groups.

If there are $n$ objects with $d$ features each, the data matrix has $n$ rows and $d$ columns. The whole notebook is a $1000\times4$ matrix. And flowers are not the only things that will stand in line like this:

| Each row is | The columns can be |
|---|---|
| A flower | Length and width of the sepals and petals |
| A planet | Mass, radius, temperature |
| A photograph | Brightness of each pixel |
| A city | Population, area, rainfall |
| A piece of music | Strength of each frequency |

Once they are in line, a planet and a flower are treated just the same. Whatever we are about to do to the flowers, we can do to the planets too.

## Alike means close together

Alice chose two of the features, drew two axes, and made each flower into a point. The points came down on the paper like birds on a field, where those that know each other settle side by side.

![Figure 4. Each flower is a point. This picture uses only two of the four measurements.](figs/04-en.svg)

When two flowers have nearly the same measurements, their points are close together. The two groups appeared at once, each in its own corner of the paper.

But a flower has four measurements, so its true home is a space with four dimensions. Nobody can draw that space, not even Professor Abel, who had spoiled a good deal of paper in trying. Fortunately, you need not see a place in order to measure the distances in it. On paper, Pythagoras does it: the two differences are the short sides of a right-angled triangle, and the distance is the long side. A third measurement stands at a right angle to the whole sheet of paper. So the distance that we have just found and the third difference are again the two short sides of a right-angled triangle, and Pythagoras can be called in once more. The fourth measurement goes the same way. Each time he adds one more square. So take the difference of each measurement, square it, add the squares, and take the square root. From flower 1 to flower 2:

$$\sqrt{0.2^2+0.5^2+0^2+0^2}\approx0.54$$

Do this for every pair, and you have a table of all the distances between the five flowers.

![Figure 5. The distances between the flowers, calculated from all four measurements. The lighter the cell, the more alike the two flowers are.](figs/05-en.svg)

The light cells had gathered into two blocks: flowers 1 and 2, and flowers 3, 4 and 5. These were the two groups of Figure 2, and this time nobody had looked at a petal. It helped, to be fair, that the flowers of a group stood in neighbouring rows. In another order the distances would be the same, but the light cells would lie scattered over the table. Margaret had asked her question in the language of flowers. Now it was translated into the language of numbers: which points are close to which?

But the margin has three species, and the table has only two blocks. Flower 5 is a virginica, and yet it is nearer to flower 3, a versicolor, than to flower 4 of its own species. A distance knows who is near. It does not know anybody's name, and with these five flowers it cannot tell the last two species apart.

## The average flower does not exist

Every flower is a point, so a thousand flowers make a cloud. To show somebody where a cloud is, you do not point at every drop. You point at the middle. Alice tried this with her five flowers. She took the average of each column, and the result was a new flower, one that nobody had ever planted:

$$\mathbf m=(5.74,\ 3.16,\ 3.68,\ 1.20)$$

Oliver reasoned as follows. Average means ordinary. Ordinary things are everywhere. Therefore the average flower was everywhere, and anybody with a ruler could find one before tea. He took the ruler and ran.

When he came back the tea was cold and there was earth on both his knees. The flowers with the right sepals had the wrong petals, and the flowers with the right petals had the wrong sepals. Nobody in the garden had been willing to lie still for him except a snail. It was just $3.7$ centimetres long, and it had neither sepals nor petals. During tea Alice wrote this on the edge of a paper napkin:

::: {.verse}
**The Average Flower**

| There is a flower, so they say,
|     And Average is her name.
| They laid a place for her at tea,
|     But still she never came.
|
| He looked behind the potting shed,
|     He looked beside the gate.
| Where petals fitted, sepals failed,
|     And, goodness, it was late!
|
| He met a snail of proper length,
|     Who did not mind at all,
| But had no petals to be shown,
|     And went on up the wall.
|
| "Where is she, then?" he asked the wind.
|     "You'll find her," it replied,
| "Just where the long ones and the short
|     Would balance, side by side."
:::

The wind in the poem was right. Imagine that the petal length is marked along a wooden plank, and that each flower is a ball which sits at its own mark. All five balls have the same weight.

![Figure 6. The average is the support that keeps the plank level. None of the five flowers is there.](figs/06-en.svg)

The average is the one place for the support where the plank does not tip. The total amount below the average, on the left, is equal to the total amount above it, on the right. And the support falls in the gap between the two groups, where there is no ball at all.

The centre of gravity of a ring is like this too. It is in the middle of the hole, where there is not a speck of gold. The average shows us the centre of the cloud. It does not promise that anybody is at home. It is also easily led astray. If Margaret had forgotten one decimal point and written $51$ for the petal of flower 5, the support would have run after that one ball, and the average petal would have been $12.86$ centimetres long, which is longer than any real petal in the notebook.

## Moving the garden to the origin

The sepals of flower 3 are $6.3$ centimetres long. Is that long or short? A number by itself cannot say, just as a person who lives alone on an island cannot say whether they are tall. There must be somebody to compare with. The average flower did not exist, but for this work she was perfect.

Alice subtracted the average from each flower:

$$\mathbf z_i=\mathbf x_i-\mathbf m$$

The small $i$ is the number of the flower, so this one line speaks for all five. This is called **centring** the data. The new rows form the matrix $Z$. The average flower itself becomes $(0,\ 0,\ 0,\ 0)$, and the point where every measurement is $0$ is called the **origin**. So the whole garden has moved, and its middle now stands at the origin.

![Figure 7. The centred matrix. The colour shows whether each measurement is above or below the average, and by how much.](figs/07-en.svg)

Now every number said on which side of the average it was. The sepals of flower 3 announced that they were $0.56$ centimetres longer than average. In the petal length column, the first two flowers were as blue as a late evening and the other three glowed orange, so there were the two groups again. Each column added up to $0$, because the plank was still level.

But Oliver was uneasy. Not one number was the same as before. Suppose the flowers that used to be alike had become strangers?

Professor Abel was reading a newspaper under the oak tree. He did not explain anything. He only slid the newspaper out of the sun and into the shade. The whole page was now in a different place, and yet every word still had the same neighbours.

![Figure 8. Centring moves the whole cloud to the origin. The shape of the cloud does not change.](figs/08-en.svg)

It is the same with the cloud. All the points move by the same amount in the same direction, so the distances between them stay as they were. When we compare two flowers, the $\mathbf m$ that was subtracted from both of them quietly cancels:

$$(\mathbf x_i-\mathbf m)-(\mathbf x_j-\mathbf m)=\mathbf x_i-\mathbf x_j$$

"We don't need to know where the garden is," said the professor, without looking up from his newspaper. "We need to know how the flowers differ." Centring forgets the place and keeps the differences.

## Which feature varies the most?

Look at Figure 7 again. The petal length column is the brightest, and the sepal width column is as pale as mist. How can we say that with one number? It is no use to add up the column, because the sum is always $0$: whatever one side does, the other side undoes. To stop this, we square each difference before we add. After that, no number is negative any more. We could also have rubbed out the minus signs. But squares are what Pythagoras adds, so with squares the spread of a cloud and the distances in it are measured in the same way.

| Flower | Petal length | Difference from average | Square |
|---|---:|---:|---:|
| 1 | 1.4 | −2.28 | 5.20 |
| 2 | 1.4 | −2.28 | 5.20 |
| 3 | 4.7 | +1.02 | 1.04 |
| 4 | 5.8 | +2.12 | 4.49 |
| 5 | 5.1 | +1.42 | 2.02 |
| **Sum** | | **0** | **17.95** |

We divide this sum by $5-1=4$ and get about $4.49$ square centimetres. This is the **variance** of the petal length. Why $4$, when there are five flowers? The five differences add up to $0$, so if you know four of them, the fifth has no choice. Only four of them can tell us anything new. Some school books divide by $5$ instead and get $3.59$, so it is wise to ask which rule a book uses. The square root of the variance, about $2.12$ centimetres, is the **standard deviation**. It tells us roughly how far a flower usually strays from the average.

The sepal width had the smallest variance of all, only $0.053$. Oliver felt sorry for it, so he wrote that one column again in millimetres. At a stroke of the pen every number in it became $10$ times as large, and its variance became $100$ times as large. The most modest feature in the garden puffed itself up like the frog who wanted to be as big as an ox.

![Figure 9. The variance of the four features, each in the square of its own unit. A new unit in one column changes the order, although the flowers are the same.](figs/09-en.svg)

The feature that varied the least was suddenly the one that varied the most. Yet out in the garden not one flower had noticed anything. Only the ruler was different.

Alice did not like the look of this, and she calculated the distances from flower 1 once more. The third line holds the cure, and we shall come to it in a moment.

| From flower 1 to flower | 2 | 3 | 4 | 5 | The nearest is |
|---|---:|---:|---:|---:|---|
| All in centimetres | 0.54 | 3.79 | 5.06 | 4.14 | flower 2 |
| Sepal width in millimetres | 5.00 | 4.28 | 7.09 | 6.47 | flower 3 |
| Standardized | 2.19 | 2.87 | 4.18 | 3.45 | flower 2 |

In the second line, flower 1 had left flower 2, which it had resembled all its life, and had taken up with flower 3. Margaret had asked which flowers are alike, and the answer depended on the pencil of a boy who felt sorry for a column.

The cure is in the third line. Divide each column by its own standard deviation. This is called **standardizing**. The unit is in the number and also in the standard deviation, so it cancels, and centimetres and millimetres now give exactly the same table. A column whose standard deviation was $2.12$ has the standard deviation $2.12/2.12=1$ afterwards, so every column has variance $1$, as in the last part of Figure 9.

If one column is in centimetres and another is in grams, we must do this before we compare. If all columns have the same unit, we may choose. Then standardizing has a price: a feature that hardly varies speaks as loudly as one that varies a great deal, and the two groups are not so far apart as they were. On the other hand, the nearest neighbour of flower 5 is now flower 4, of its own species. Which view is better depends on what you want to know.

## The road so far

![Figure 10. From the notebook to the answer. We need to standardize only when the columns have different units.](figs/10-en.svg)

Alice had taken only five flowers, and Margaret had a thousand. But nothing new is necessary for the others. Each step is the same for a thousand rows as for five, and only the table of the distances grows, to a million cells, which is work for a machine. In tale 14.6 a whole garden will walk along this road.

Evening came, and Margaret closed the notebook. She said that if you put your ear to the cover, and knew how to listen, you could hear the numbers singing very softly:

::: {.verse}
**The Notebook's Song**

| A row for every flower that grew,
| A column for each thing we knew.
| And two alike, as you will find,
| Are never very far behind.
| The average keeps the plank from tilting,
| Though nothing blooms there, fresh or wilting.
| Then slide the garden down the hill:
| The distances are with it still.
| And should the ruler play a trick,
| Divide by spread, and mend it quick.
:::

Alice listened, but her eyes were still on Figure 4. The flowers with long petals had long sepals too, as if the two features had arranged it between themselves. Can flowers make arrangements? That is the next story.

## The mathematical secret

> Take $n$ samples with $d$ features each. The **data matrix** $X\in\mathbb R^{n\times d}$ has the flower $\mathbf x_i^{\mathsf T}$ as its row $i$.
>
> **Mean:** $\mathbf m=\dfrac1n\displaystyle\sum_{i=1}^n\mathbf x_i$.
>
> **Centred data:** $Z=X-\mathbf 1\mathbf m^{\mathsf T}$, where $\mathbf 1$ is a column of $n$ ones. Each column of $Z$ adds up to $0$.
>
> **Variance and standard deviation of column $j$:** $s_j^2=\dfrac1{n-1}\displaystyle\sum_{i=1}^n z_{ij}^2$ and $s_j=\sqrt{s_j^2}$.
>
> **Standardizing:** replace $z_{ij}$ by $z_{ij}/s_j$, when $s_j\ne0$.

How to read the signs: $X\in\mathbb R^{n\times d}$ says that $X$ is a table of real numbers with $n$ rows and $d$ columns. The sign $\sum$ says "add them all up", here for $i=1$, $2$ and so on up to $n$. The number $z_{ij}$ stands in row $i$ and column $j$ of $Z$. In formulas, a vector such as $\mathbf x_i$ or $\mathbf m$ stands upright as a column. The small $\mathsf T$ lays it down as a row, and $\mathbf 1\mathbf m^{\mathsf T}$ is a table with the row $\mathbf m^{\mathsf T}$ written $n$ times.

There is a second reason for $n-1$. The five flowers speak for the whole notebook, but we measure from their own average, because we do not know the average of the notebook. Measured from their own average, the squares have a smaller sum than from any other point, so the sum is usually a little too small. The smaller divisor makes up for this.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Data matrix | A row is a flower, a column is a feature | Describe many objects in the same way |
| Distance | Two blocks of light cells | Find objects that are alike |
| Average | The support under the plank | Know where the cloud is |
| Centring | The cloud moves to the origin | Keep only the differences |
| Variance | A column with strong or pale colours | See which feature varies a lot |
| Standardizing | Flower 2 is the neighbour of flower 1 again | Compare columns with different units |

## Think about it

1. Margaret finds out that her ruler is worn, so every petal length in the notebook is $0.1$ centimetres too large. Does Figure 7 change?
2. In Figure 6, which way must the support move if we take flower 4 away?
3. A column has variance $0$. What does this tell us about the flowers? Can we standardize that column?

::: {.answers}
**Answers.** 1. No. If every number in the column is $0.1$ too large, the average is $0.1$ too large as well, and the two errors cancel when we subtract. 2. To the left. The right side loses a ball, so the support must move towards the two flowers with short petals. The new average is $3.15$. 3. All the flowers have the same value for that feature. We cannot standardize it, because we cannot divide by $0$. The column does not help us tell the flowers apart, so we can leave it out.
:::

## History notes

**The average pilot.** In 1950, the United States Air Force had the measurements of 4,063 men. Many people thought that equipment only had to fit the average man. Gilbert Daniels tried to find him. For each measurement he chose a band around the middle, and a man inside the band counted as average. In height, about one man in four was inside. After each step he kept only the men who were still average.

| Average in | Men who are left |
|---|---:|
| Height | 1,055 |
| and chest | 302 |
| and arms | 143 |
| and legs | 73 |
| and five more measurements, one by one | 28, 12, 6, 3, 2 |
| and the tenth measurement | 0 |

Like Oliver in the garden, Daniels found that the average can be a place where there is nobody at all.

*Source: G. S. Daniels, "The 'Average Man'?", Technical Note, Wright Air Development Center, December 1952.*

**These flowers are real.** The five rows in Margaret's notebook come from a famous table of 150 irises of three species: setosa, versicolor and virginica. The botanist Edgar Anderson collected the data, and R. A. Fisher printed the table in 1936. Since then, a great many students of statistics and machine learning have started with these same flowers. We will meet the whole garden in tale 14.6.

*Source: R documentation, "Edgar Anderson's Iris Data"; UCI Machine Learning Repository, "Iris".*
