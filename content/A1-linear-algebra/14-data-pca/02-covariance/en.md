---
title: Features That Walk Together
form: 2
quote: "I was promised that if I were pressed flat I would grow long. I have kept my part of the bargain."
by: "Leaf 1, under the dictionary"
---

If two guests are late for tea on the same day, it is an accident. If they are late on the same days all summer, somebody ought to ask where they have been. Alice had begun to think this way about petals. In Margaret's notebook, the irises with long petals had long sepals too, and the irises with short petals had short sepals, as if the two lengths had come to some arrangement.

"You won't get a word out of an iris," said Margaret. "Try the pumpkins. They have no secrets." Margaret owned the garden and had measured every flower in it, so she knew who could be trusted.

In her greenhouse stood five young pumpkin plants, sown one after another, a week apart. Alice measured the largest leaf of each, once across and once from top to tip. On the whole the wide leaves were also the long ones. But "on the whole" is not a number. How strongly do two measurements go together, and can one number say it?

## Five pumpkin leaves

![Figure 1. The five leaves, drawn from their measurements at the same scale.](figs/01-en.svg)

Oliver looked at leaf 5, which was wider than it was long, and at leaf 4, which was longer than it was wide. He concluded that width and length were not on speaking terms.

He was comparing the wrong things. Nobody asks whether the width *equals* the length. The question is whether a leaf that is wide *for a leaf* is also long *for a leaf*. So each measurement must first be compared with its own average. The average width is $4$ centimetres and the average length is $5$. When we subtract them, we get two columns of differences. This step is called **centring**.

| Leaf | Width | Length | Width − 4 | Length − 5 | Product |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | −3 | −3 | 9 |
| 2 | 3 | 4 | −1 | −1 | 1 |
| 3 | 4 | 5 | 0 | 0 | 0 |
| 4 | 5 | 8 | +1 | +3 | 3 |
| 5 | 7 | 6 | +3 | +1 | 3 |
| **Sum** | | | **0** | **0** | **16** |

Now leaf 5 tells a different story. It is wide for a leaf, and it is long for a leaf as well.

## The product knows which side you are on

The last column of the table multiplies the two differences. If a leaf is above both averages, both differences are positive, and so is the product. If a leaf is below both, minus times minus is again positive. The product is negative only when the leaf is above one average and below the other. A leaf $2$ centimetres wide and $7$ long would give $(-2)\cdot2=-4$. No such leaf grew in the greenhouse. In a picture, the size of the product is the area of a rectangle between the point and the two averages.

![Figure 2. Each leaf makes a rectangle with the two averages, and its area is the size of the product. Leaf 3 is exactly average, so it has no rectangle. The blue rectangle belongs to an invented leaf, and its product is negative.](figs/02-en.svg)

A sum of the two differences would not do. For leaf 1 it is $-6$ and for leaf 5 it is $+4$, although both leaves agree that wide goes with long.

The products add up to $16$. We divide by $5-1=4$ and get $4$. This is the **covariance** of the width and the length. We divide by one less than the number of leaves for the same reason as with the variance in tale 14.1: the averages were taken from these same leaves. (Some school books divide by $n$. The sign is the same either way.)

A positive covariance says that the two features tend to be on the same side of their averages. A negative one says that they tend to be on opposite sides.

If you multiply the width by the width itself, each product is a square. The result is $(9+1+0+1+9)/4=5$, the **variance** of the width. So variance is the covariance of a feature with itself, and here the length has variance $5$ as well.

## The leaf under the dictionary

Oliver was won over at once, and he went too far in the other direction. If wide leaves are long, he said, then a leaf that is made wider must become longer. He cut the smallest leaf, laid it under Margaret's dictionary, and sat on the dictionary until bedtime.

In the morning the leaf was perfectly flat. It smelled faintly of old paper, and it was exactly $2$ centimetres long.

::: {.verse}
**The Leaf under the Dictionary**

| "The wide are long," said Oliver,
|     "So this is what I'll do:
| I'll press this little leaf out wide,
|     And it will lengthen too."
|
| He shut it in the dictionary
|     And sat on A to Z.
| He thought of pumpkins ten feet long
|     And took himself to bed.
|
| At breakfast time he let it out.
|     It had not grown at all.
| It lay beside the marmalade,
|     Extremely flat and small.
|
| For Wide and Long go side by side,
|     But neither leads the way.
| It's Time that walks between the two
|     And feeds them, day by day.
:::

Leaf 1 was small in both directions because its plant was the youngest. Age made the leaves wide, and age made them long. A covariance tells us that two features go together. It never tells us why. One may cause the other, or a third thing may cause both, or it may be chance, especially when there are only five leaves.

## When the number is nothing

If the positive and the negative products cancel, the covariance is $0$. Oliver was inclined to read this as "they have nothing to do with each other". Margaret showed him an old page about five pots of beans. Each pot had been given a different amount of water.

| Cups of water in a week | Growth (cm) | Cups − 3 | Growth − 4 | Product |
|---:|---:|---:|---:|---:|
| 1 | 2 | −2 | −2 | 4 |
| 2 | 5 | −1 | +1 | −1 |
| 3 | 6 | 0 | +2 | 0 |
| 4 | 5 | +1 | +1 | 1 |
| 5 | 2 | +2 | −2 | −4 |
| **Sum** | | **0** | **0** | **0** |

The covariance is $0$. Oliver put down the watering can with some relief. Then he saw what the page said: the first pot had been thirsty and the last had been drowned. Water had everything to do with it.

![Figure 3. Four clouds with their covariances. The last two both have covariance 0, but the beans follow a curve.](figs/03-en.svg)

Up to three cups, more water helps. After that it harms, and the two halves cancel. The covariance looks for one straight trend, up or down. When it is $0$, there is no straight trend. There can still be a curve, so it is wise to draw the points before you trust the number.

## All pairs in one table

An iris in the notebook has four measurements, and four features make six pairs. Six separate calculations would be a dull afternoon. But look at the centred table of the leaves, and call it $Z$. Lay a copy of it on its side, so that its columns become rows. The copy is written $Z^{\mathsf T}$. Now multiply the two. A matrix product, as in Chapter 3, multiplies each row on the left with each column on the right and adds up, and that is just what we did by hand.

![Figure 4. One multiplication finds all the sums of products. Divided by 4, they form the covariance matrix.](figs/04-en.svg)

The result, divided by $n-1$, is the **covariance matrix**

$$S=\frac1{n-1}Z^{\mathsf T}Z=\begin{bmatrix}5&4\\4&5\end{bmatrix}.$$

Here $n$ is the number of leaves. The variances stand on the diagonal, from the top left to the bottom right. The covariances stand beside it, and each comes twice, because width with length is the same as length with width. A matrix like this, equal to its own mirror image in the diagonal, is called **symmetric**.

With this tool Alice went back to the first five irises of the notebook. Their centred table has five rows and four columns, so $S$ has four rows and four columns.

![Figure 5. The covariance matrix of the five irises. The variances are in bold type.](figs/05-en.svg)

Petal length and sepal length have the covariance $1.45$, which is positive. The sepal width goes the other way. Its covariances with the other three are negative, but they are small: $-0.04$, $-0.21$ and $-0.10$. In these five flowers a wide sepal tends to go with a short petal, though not strictly.

## The table answers questions that nobody asked

A leaf has a width $w$ and a length $l$. "And which leaf is the biggest?" asked Oliver, who wanted one answer and not two. So Alice invented two more features. The sum $w+l$ is large for a large leaf, so it measures the size. The difference $w-l$ sets the breadth against the length. On average a leaf is $1$ centimetre longer than it is wide. Centred, the difference is positive for a leaf that is broader than this and negative for one that is longer, so we call it the shape. It counts centimetres, not proportions: leaf 1 is twice as long as it is wide, but the two differ by just $1$ centimetre, so its number is $0$.

| Leaf | Size $w+l$, centred | Shape $w-l$, centred |
|---|---:|---:|
| 1 | −6 | 0 |
| 2 | −2 | 0 |
| 3 | 0 | 0 |
| 4 | +4 | −2 |
| 5 | +4 | +2 |
| **Variance** | **18** | **2** |

She could have saved herself the table. When we square a sum, $(a+b)^2=a^2+b^2+2ab$. So the variance of the size is one variance, plus the other, plus twice the covariance: $5+5+2\cdot4=18$. For the shape the last part changes its sign: $5+5-2\cdot4=2$. All these numbers were already in $S$.

![Figure 6. Two mixtures of the same two features. The leaves differ much in size and only a little in shape.](figs/06-en.svg)

The size takes the width once and the length once. The shape takes the length with a minus. A sum in which each feature is first multiplied by a number of its own is called a **mixture**, and these numbers are its **weights**. With the weight $a$ for the width and $b$ for the length, the same squaring gives the variance $5a^2+5b^2+2ab\cdot4$, and $S$ holds all that one needs.

This variance is never negative, whatever the weights are, since a variance is a sum of squares divided by a positive number. This is a real restriction on the table. The matrix with $1$ on the diagonal and $3$ beside it looks innocent, but the difference would have the variance $1+1-2\cdot3=-4$. No leaves in the world have such a covariance matrix. If no choice of weights gives a negative number, a symmetric matrix is called **positive semidefinite**. Every covariance matrix is of this kind.

## A number without centimetres

Is a covariance of $4$ strong or weak? Write the widths in millimetres. Each width becomes $10$ times as large, and the covariance becomes $40$. The leaves have not moved. So the size of a covariance depends on the ruler, and by itself it cannot say "strong".

The cure is the one from tale 14.1. We divide by the two standard deviations, which are the square roots of the variances. They grow with the unit in the same way, so the unit drops out. The result is the **correlation**:

$$r=\frac{4}{\sqrt5\cdot\sqrt5}=0.8,\qquad\text{in millimetres}\qquad r=\frac{40}{\sqrt{500}\cdot\sqrt5}=0.8.$$

![Figure 7. A new unit stretches the picture and changes the covariance. The correlation stays the same.](figs/07-en.svg)

The correlation always lies between $-1$ and $1$, and the two mixtures show why. If we divide each feature by its standard deviation, both have variance $1$ and their covariance is $r$. Then their sum has the variance $1+1+2r=2+2r$, and their difference has $1+1-2r=2-2r$. Neither can be negative, so $r$ cannot go below $-1$ or above $1$. If $r=1$, the difference has no spread at all, and all points lie on one rising line. If $r=-1$, they lie on one falling line.

| Use | When |
|---|---|
| Covariance | The features have the same unit, and a larger spread should count for more |
| Correlation | The units differ, or only the strength of the straight trend matters |

Correlation has the same price as standardizing: a feature that hardly varies speaks as loudly as one that varies a great deal. It does not say how steep the trend is, either. If a feature does not vary at all, there is no correlation, because we cannot divide by $0$.

Put the correlations of all pairs into a table like $S$, and you have the **correlation matrix**.

![Figure 8. The correlation matrix of the five irises.](figs/08-en.svg)

So, do flowers make arrangements? Petal length and sepal length have the correlation $0.958$. The two walk together almost in step, as Alice had suspected. The numbers do not say who arranged it. The margin of the notebook gives a hint: flowers 1 and 2 belong to one species, and the other three belong to two larger ones. Petal length and petal width reach $0.999$. If you know one of them, you can very nearly guess the other, so four columns may be more than the garden needs.

## The road so far

![Figure 9. From two columns to one number, and to a table for all pairs. The last step is for features with different units.](figs/09-en.svg)

Alice wrote the rules inside the cover of the dictionary, where Oliver would be sure to find them:

::: {.verse}
**A Rule for Walking in Pairs**

| Both over average? That's a plus.
| Both under? That's a plus for us.
| But when one's over, one below,
| A minus makes the sum sink low.
| And if the sum comes out at nought,
| There may be more than you have caught:
| It only says, no line runs through.
| A curve may still have work to do.
| Divide by both the spreads, and then
| No ruler spoils the sum again.
:::

The size of the leaves had the variance $18$ and the shape only $2$. Some mixtures spread the leaves far apart, and others hardly tell them from one another. Is there a mixture that does it best? And how can one find it without trying them all?

## The mathematical secret

> Let $Z$ be the centred data matrix of $n\ge2$ objects with $d$ features. Its entry $z_{ij}$ is feature $j$ of object $i$, minus the average of that feature.
>
> **Covariance of the features $j$ and $k$:** $s_{jk}=\dfrac1{n-1}\displaystyle\sum_{i=1}^n z_{ij}z_{ik}$. For $j=k$ it is the variance $s_j^2$.
>
> **Covariance matrix:** $S=\dfrac1{n-1}Z^{\mathsf T}Z$. It has $d$ rows and $d$ columns, and $S^{\mathsf T}=S$.
>
> **Mixture with the weights $\mathbf w$:** the numbers $Z\mathbf w$ have the variance $\mathbf w^{\mathsf T}S\mathbf w=\dfrac{\lVert Z\mathbf w\rVert^2}{n-1}\ge0$.
>
> **Correlation:** $r_{jk}=\dfrac{s_{jk}}{s_js_k}$ when $s_j\ne0$ and $s_k\ne0$, and $-1\le r_{jk}\le1$.

The sign $\sum$ with $i=1$ below and $n$ above means: do this for each object, from the first to the last, and add. The bars in $\lVert Z\mathbf w\rVert$ mean the length of a list of numbers, the square root of the sum of the squares. As in tale 14.1, $\mathbf w$ stands upright as a column in a formula, and $\mathbf w^{\mathsf T}$ is the same list laid down as a row. For the size of the leaves, $\mathbf w=(1,1)$, and $\mathbf w^{\mathsf T}S\mathbf w=5+4+4+5=18$. The formula for the variance of a mixture holds because each column of $Z$ has the average $0$, so $Z\mathbf w$ has it too. The sum of its squares is $(Z\mathbf w)^{\mathsf T}$ times $Z\mathbf w$. When a product is laid on its side, its factors change places, so $(Z\mathbf w)^{\mathsf T}=\mathbf w^{\mathsf T}Z^{\mathsf T}$. The sum is therefore $\mathbf w^{\mathsf T}Z^{\mathsf T}Z\mathbf w$, and after the division by $n-1$ the matrix $S$ stands in the middle.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Covariance | Rectangles between a point and the two averages | See if two features rise together |
| Covariance 0 | Beans with too little and too much water | Know that only a straight trend is missing |
| Covariance matrix | A table times its copy on its side | Keep all pairs in one place |
| Mixture | Size and shape of a leaf | Find new features and their variance |
| Correlation | A stretched picture with the same 0.8 | Compare pairs with different units |
| No cause | A plant that grows older makes both numbers larger | Remember to ask why |

## Think about it

1. Every leaf in a basket is exactly twice as long as it is wide, and the leaves have different sizes. What is the correlation of width and length? Can you say what the covariance is?
2. Margaret's ruler is worn, so she writes each width $0.5$ centimetres too large. Which numbers of the covariance matrix change?
3. Suppose that ice cream and sunburn have a large positive correlation over the days of a year. What may cause both? Would it help to forbid ice cream?

::: {.answers}
**Answers.** 1. The correlation is $1$, because all points lie on one rising line. The covariance depends on how much the sizes differ and on the unit, so we cannot say. 2. None. Each width and the average width become too large by the same amount, and the error cancels when we subtract. 3. Sunny days can cause both. Without ice cream there would be as much sunburn as before, and less joy.
:::

## History notes

**An arm and a head.** In 1888 Francis Galton wrote about "co-relations". He had measurements of about 350 men from his laboratory in South Kensington. Among them was the cubit, the distance from the elbow to the tip of the middle finger. First he expressed each difference from the middle value in a unit that fitted that measurement, and only then did he compare them.

| Two measurements | Galton's number |
|---|---:|
| Middle finger and cubit | 0.85 |
| Height and cubit | 0.8 |
| Height and middle finger | 0.7 |
| Head length and head breadth | 0.45 |
| Height and head length | 0.35 |

He used the middle value where we use the average, but the idea is the same: first remove the ruler, and then see how closely two things vary together.

*Source: F. Galton, "Co-relations and their Measurement, chiefly from Anthropometric Data", Proceedings of the Royal Society of London, 45, 1888.*

**The unit that nobody checked.** On 23 September 1999 the spacecraft Mars Climate Orbiter reached Mars and was lost. The board that looked into it found that one program had given its numbers in English units, with pounds of force, while another program expected newtons. One pound of force is $4.45$ newtons. The errors were small each time, but they added up over a journey of nine months. The spacecraft came in about 170 kilometres lower than planned. A number that depends on the ruler is safe only while everybody knows which ruler it was.

*Source: Mars Climate Orbiter Mishap Investigation Board, Phase I Report, NASA, 10 November 1999.*
