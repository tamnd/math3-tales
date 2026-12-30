---
title: The Direction That Tells the Most
form: 2
quote: "There are thirty-one of us, and we have received one cup of water. Would the young man please count from somewhere else?"
by: "The irises of the longest bed, in a letter to Margaret"
---

Seen from the gate, Margaret's longest flower bed had exactly one flower in it. Oliver had been sent to count the irises, because each of them needed a cupful of water. He looked over the gate, counted to one, and came back with a cup.

Margaret took him by the shoulders and led him round to the path at the side. There were thirty-one. They had been planted in a single row that ran straight away from the gate, and the first one, being tall, had hidden all the others behind its back.

![Figure 1. One row of irises, seen from two places. The bed is the same.](figs/01-en.svg)

::: {.verse}
**The View from the Gate**

| He stood at the gate and he counted to one,
|     And he said, "That was quick, and my counting is done."
| But the bees in that bed made a noise like a crowd,
|     And one single flower does not hum so loud.
| So he walked round the side, by the pump and the pear,
|     And the one became thirty and one, standing there.
| They had not been hiding. They stood as they grew.
|     It was only the boy who had chosen the view.
:::

Alice was still thinking about the pumpkin leaves of the day before. They were a cloud of points too, and a cloud can be looked at from many sides. From which side do the points stand farthest apart? And must one walk all the way round to find out?

## One number for each leaf

Here are the five leaves again, centred. The two numbers say how much wider and how much longer than average each leaf is.

| Leaf | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Width − 4 | −3 | −1 | 0 | 1 | 3 |
| Length − 5 | −3 | −1 | 0 | 3 | 1 |

Suppose that there is room for only one number on the label of each leaf. Oliver would write the width. Alice would write the length. Both have the variance $5$, so neither is better at telling the leaves apart.

There are many more choices. Draw any line through the origin, and go from each point to the line at a right angle. The place where you arrive is the shadow of the point on the line. Its distance from the origin, with a plus on one side and a minus on the other, is the **score** of that leaf.

![Figure 2. The shadows of the five leaves on three lines. On the slanting line they lie farthest apart.](figs/02-en.svg)

To calculate a score, describe the line by an arrow $\mathbf w$ of length $1$. We met this shadow in Chapter 10: multiply each number of the leaf by the number of the arrow that belongs to it, and add. For the arrow $(0.6,\ 0.8)$, leaf 4 has the score $1\cdot0.6+3\cdot0.8=3$. So a score is a mixture of the features, like the size and the shape in the last tale, and the two numbers of the arrow are its weights.

Why must the length be $1$? An arrow twice as long would double every score, and the variance would be four times as large, though the leaves are no farther apart. With arrows of any length, the best one would always be a longer one. Length $1$ makes the contest fair.

A direction in which the scores have the largest variance is the first **principal direction** of the cloud.

## Turning the line

Alice laid her ruler across the middle of the picture and turned it little by little. At each angle she calculated the variance of the five scores. The arrow for 0° is $(1,\ 0)$ and the arrow for 90° is $(0,\ 1)$. At 45° an arrow goes equally far in width and in length. The arrow $(1,\ 1)$ does so, but it is $\sqrt2$ long, and so the arrow of length $1$ is $(1,\ 1)/\sqrt2\approx(0.71,\ 0.71)$.

![Figure 3. The variance of the scores when the line turns. The angle is counted from the axis of the width.](figs/03-en.svg)

| Angle | 0° | 45° | 90° | 135° | 180° |
|---|---:|---:|---:|---:|---:|
| Variance | 5 | 9 | 5 | 1 | 5 |

The best line stands at 45°, halfway between width and length. At 135° the shadows huddle together, as the irises did from the gate. The best line and the worst line are exactly a quarter turn apart. Can that be an accident?

Turning a ruler is good enough for two features. An iris has four, and in a space with four dimensions there is no end to the ways in which one can turn. We need a better method than trying.

## Arrows that will not turn

It lies in the covariance matrix $S$. We can multiply an arrow by $S$, and usually the arrow that comes out points in another direction. The arrow $(1,\ 0)$ becomes $(5,\ 4)$. But the two arrows that Alice met at 45° and at 135° keep their line:

$$\begin{bmatrix}5&4\\4&5\end{bmatrix}\begin{bmatrix}1\\1\end{bmatrix}=\begin{bmatrix}9\\9\end{bmatrix}=9\begin{bmatrix}1\\1\end{bmatrix},\qquad\begin{bmatrix}5&4\\4&5\end{bmatrix}\begin{bmatrix}-1\\1\end{bmatrix}=\begin{bmatrix}-1\\1\end{bmatrix}.$$

![Figure 4. The matrix S turns the first arrow. The other two only become longer or stay as they are.](figs/04-en.svg)

An arrow that a matrix does not turn away from its line is an **eigenvector**, and the number by which it is stretched is the **eigenvalue**. We know them from Chapter 8, which also shows how to find them without a ruler. Here the first arrow lies at 45° and its eigenvalue is $9$. The second lies at 135° and its eigenvalue is $1$. The two eigenvalues are the two variances that she found with her ruler.

It was no accident. To see why, take another arrow, the $(0.6,\ 0.8)$ from before. The formula of the last tale gives the variance of its scores: $5\cdot0.6^2+5\cdot0.8^2+2\cdot0.6\cdot0.8\cdot4=8.84$. There is a second way to the same number. The matrix $S$ makes $(6.2,\ 6.4)$ of the arrow. The dot product of the arrow with this stretched arrow is $0.6\cdot6.2+0.8\cdot6.4=8.84$ again. It is always so: the variance along an arrow is the dot product of the arrow with what $S$ makes of it.

Now walk to the tip of the arrow in two steps, a step $c$ along the first eigenvector and a step $s$ along the second. Their lengths are the shadows of the arrow on the two lines: $c=(0.6+0.8)/\sqrt2\approx0.99$ and $s=(0.8-0.6)/\sqrt2\approx0.14$. The squares are $c^2=1.96/2=0.98$ and $s^2=0.04/2=0.02$. Together they make $1$, as Pythagoras wants it, because the steps are at a right angle and the arrow has the length $1$.

The matrix makes the first step $9$ times as long and leaves the second as it is. In the dot product, steps at a right angle to each other give $0$. So the first step $c$ is multiplied only by $9c$, the second step $s$ only by $1s$, and the variance along any arrow of length $1$ is

$$9c^2+1s^2,\qquad\text{with}\qquad c^2+s^2=1.$$

For our arrow this is $9\cdot0.98+1\cdot0.02=8.82+0.02=8.84$, for the third time.

The formula is an average of $9$ and $1$, in which $c^2$ and $s^2$ say how much each of them counts. An average is never larger than the larger number. To reach $9$ you must put all the weight on it, and that means $c^2=1$: the arrow must lie along the first eigenvector itself. The axis of the width is halfway between the two, so $c^2=s^2=\tfrac12$, and the average is $5$, as in the table.

The argument needs only that the eigenvectors stand at right angles to each other and that there are enough of them. Chapter 12 promised both for every symmetric matrix, and a covariance matrix is always symmetric. With four features there are four eigenvectors. The one with the largest eigenvalue is the first principal direction, and nobody has to walk round anything.

## What the second direction adds

A second number on the label should tell something new. So we look for the best line among those at a right angle to the first one. By the same argument it is the eigenvector with the second largest eigenvalue. In our picture only one line is left, the one at 135°.

![Figure 5. The five leaves on their new axes, drawn from their measurements.](figs/05-en.svg)

Along the first direction, width and length get the same weight, so the first score measures the size of a leaf. Along the second, length counts for and width against, so the score measures the shape. Leaf 4, which is long for its width, stands above the line, and leaf 5, which is broad for its length, stands below. Leaf 1 is on the line, because this shape counts centimetres and not proportions.

In the last tale Alice invented size and shape because Oliver wanted one answer. Here they come out of the cloud by themselves. Only the variance of the size is $9$ and not $18$. The weights $(1,\ 1)$ of the last tale make an arrow that is $\sqrt2$ long, so each score was $\sqrt2$ times as large as here, and its square twice as large.

Width and length went together, with the covariance $4$. The two new scores have the covariance $0$. For leaves 1, 2 and 3 the second score is $0$. Leaves 4 and 5 have the same first score, $2.83$, and the second scores $1.41$ and $-1.41$. Their products are $4$ and $-4$, and the sum is $0$. As far as straight trends go, the second number repeats nothing that the first has said.

Has the new pair made more spread than there was? No. Before, the variances were $5+5=10$, and now they are $9+1=10$. The total measures how far the points lie from the middle, and for that it does not matter how the axes are turned. Only the shares are different.

![Figure 6. The total variance stays the same. The new axes share it out less equally.](figs/06-en.svg)

The first score alone holds $9/10$ of the total. This is its **explained variance**, 90 per cent. If you can live without the rest, you may leave the second number out. If you have many features, you can take directions one after another until the sum of the shares is large enough for your work.

## One number for an iris

Alice did the same with the five irises. Their matrix $S$ has four eigenvalues: $5.844$, $0.070$, $0.013$ and $0.001$. The first alone holds 98.6 per cent of the total, so one number for each flower keeps nearly all of the spread in the four measurements.

![Figure 7. The five irises on their first principal direction, and the recipe for the score.](figs/07-en.svg)

The weights are a recipe that one can read. The petal length has by far the largest part, and the sepal width hardly takes part at all. A flower with a large score has, as a rule, long petals, wide petals and long sepals. Flowers 1 and 2 are far to the left and the other three on the right, so the two groups of Margaret's garden can be seen on a single line.

Another person, or another computer, may get the same recipe with every sign turned round. Then flowers 1 and 2 are on the right. That is not a mistake, since the arrow and its opposite lie on the same line.

## When the widest view is the wrong one

Oliver had learned his lesson about gates. When he was sent to look at the sweet peas, he went straight to the side of the bed and reported that they were red. They were red and white. There were two rows, and the red one stood in front. This time the gate was the place where one saw both.

![Figure 8. Three clouds that make trouble. In the second, one width is 14 in place of 4.](figs/08-en.svg)

| The cloud | What happens | What to do |
|---|---|---|
| A ring, equally wide all round | Every line has the same variance, so no direction is the first | Draw it, and do not trust the arrow |
| One wrong number | The arrow runs after one point. It drops from 45° to about 11° | Look for points far from all others, and check them |
| Two long rows | 91 per cent of the spread is along the bed, but the colours differ across it | Look at the small directions too |

The second row is an old acquaintance: squares make a distant point heavy, as they did with the average in tale 14.1. The third row is the most important. The method can say in which direction things differ most, but not which difference you were looking for.

The method also inherits the trouble with units. If the features have different units, first standardize the columns.

## The road so far

![Figure 9. How to find the principal directions. The last step is for the eyes.](figs/09-en.svg)

Alice wrote this on the backs of seventeen plant labels, one line on each, with the first one for the title:

::: {.verse}
**How to Find the Way**

| From every point go straight across
|     Until you meet the line.
| The place you reach is called the score,
|     A number and a sign.
|
| Now ask which arrows S will stretch
|     And will not turn aside.
| The one it stretches most of all
|     Is where the view is wide.
|
| The next one stands across the first
|     And tells you something new.
| Add up the stretches, if you like:
|     They make the spread you knew.
|
| But if a pen has slipped, or if
|     The thing you seek is small,
| The widest view in all the world
|     May miss it after all.
:::

From which side do the points stand farthest apart? Along the arrow that $S$ stretches most, and one need not walk round to find it. But this road goes by way of $S$: first one makes a table of all the pairs of features, and only then looks for its arrows. Can the centred table itself give the directions, and tell at the same time where each leaf stands?

## The mathematical secret

> Let $Z$ be a centred data matrix with $n\ge2$ rows and $d$ columns, and $S=\frac1{n-1}Z^{\mathsf T}Z$.
>
> **Scores along a unit vector $\mathbf w$:** $Z\mathbf w$. Their average is $0$ and their variance is $\mathbf w^{\mathsf T}S\mathbf w$.
>
> **Eigenvectors:** since $S$ is symmetric, there are unit vectors $\mathbf w_1,\dots,\mathbf w_d$ at right angles to each other with $S\mathbf w_k=\lambda_k\mathbf w_k$ and $\lambda_1\ge\lambda_2\ge\dots\ge\lambda_d\ge0$.
>
> **Principal directions:** the largest variance along any unit vector is $\lambda_1$, along $\mathbf w_1$. Among the unit vectors at right angles to $\mathbf w_1,\dots,\mathbf w_{k-1}$, the largest is $\lambda_k$, along $\mathbf w_k$.
>
> **Shares:** $\lambda_1+\dots+\lambda_d$ is the total variance. If it is not $0$, direction $k$ explains the share $\lambda_k/(\lambda_1+\dots+\lambda_d)$. Scores along different $\mathbf w_k$ have covariance $0$.

The letter $\lambda$, a Greek l, is called lambda. The sign $\lambda_1\ge\lambda_2$ says that the first is larger than the second or equal to it. If two eigenvalues are equal, as for the ring, their two directions are not fixed, and any pair at a right angle in the same plane will do. For the leaves, $\mathbf w_1=(1,\ 1)/\sqrt2$ and $\mathbf w_2=(-1,\ 1)/\sqrt2$.

Why is the covariance of two scores $0$? It is $\mathbf w_1^{\mathsf T}S\mathbf w_2=\lambda_2\,\mathbf w_1^{\mathsf T}\mathbf w_2$, and the last product is $0$ because the arrows are at a right angle.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Score | The shadow of a point on a line | Give each object one number |
| First principal direction | The path beside the bed, with all flowers in view | See the points as far apart as possible |
| Eigenvector of $S$ | An arrow that is stretched but not turned | Find the direction without trying them all |
| Second direction | Leaf 4 above the line, leaf 5 below it | Add what the first number does not say |
| Share of the variance | Two bars of the same length | Decide how many numbers to keep |
| A warning | Red flowers that hide the white ones | Remember that large is not the same as important |

## Think about it

1. In another garden the leaves have $S=\begin{bmatrix}3&0\\0&7\end{bmatrix}$, with the width first. Which one number would you put on the label, and what share does it hold?
2. A new pumpkin leaf is $6$ centimetres wide and $9$ centimetres long. Use the old averages $4$ and $5$, and find its two scores. Is it large? Is it long for its width?
3. All the points of a cloud lie on one slanting line. What are the eigenvalues when there are two features?

::: {.answers}
**Answers.** 1. The length. The matrix stretches $(1,\ 0)$ by $3$ and $(0,\ 1)$ by $7$, so the axes themselves are the principal directions. The share is $7/10$. 2. The differences are $2$ and $4$. The first score is $(2+4)/\sqrt2\approx4.24$ and the second is $(4-2)/\sqrt2\approx1.41$. It is larger than all five leaves, and as long for its width as leaf 4. 3. The second is $0$, because there is no spread across the line. The first is the total variance.
:::

## History notes

**The mule called Dynamite.** Harold Hotelling gave this method its name in 1933, in a paper about many measurements that hang together. In it he wrote: "This we shall call the method of principal components." Years before, in the First World War, the army had decided that he was best suited to look after mules. One of them, a mule called Dynamite, kicked him and broke his leg, so he was not sent on active service, and in February 1919 he left the army.

*Source: "Harold Hotelling", MacTutor History of Mathematics Archive; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter P.*

**When some numbers are wrong.** A few slips of the pen can turn the principal directions round. In 2009 Emmanuel Candès, Xiaodong Li, Yi Ma and John Wright asked whether a table can be repaired when some of its entries are badly wrong and nobody knows which. They proved that, under suitable conditions, one can split it exactly into two tables: one that needs only a few directions, and one that is $0$ nearly everywhere and holds the errors. One of their examples is a film from a camera that watches a place. The background goes into the first table, and what moves in front of it goes into the second.

*Source: E. J. Candès, X. Li, Y. Ma and J. Wright, paper on principal components of a table with wrong entries, arXiv 0912.3599, 2009.*
