---
title: How to Weigh a Cat Who Does Not Wish It
form: 2
quote: "Please state the weight of the cat without the basket, the weight of the basket without the cat, and the reason for the scratches."
by: "Form of the lift maker, first page"
---

The basket lift on the north hill carried parcels, soup and small animals up to the observatory, and its maker was a strict man. He wanted a letter with two numbers: the weight of every passenger, and the weight of every basket that a passenger might sit in. So on Tuesday morning Henry pushed the star maps aside, put his kitchen scales on the table, and asked the cat Euclid to be so kind.

They weighed three times. First the cat stood on the scales alone, but he had left his tail on the table, where he might need it. Then they weighed the empty basket. Then the cat lay down in the basket and could not be moved, so they weighed both together, with Oliver holding on to the edge to keep the peace.

| On the scales | Reading |
|---|---:|
| The cat | 3 kg |
| The basket | 4 kg |
| The cat in the basket | 10 kg |

![Figure 1. The three weighings. Three and four do not make ten.](figs/01-en.svg)

::: {.verse}
**On the Scales**

| There once was a cat on a scale
| Who left on the table his tail.
|     The pointer said "Three,"
|     But as far as I see,
| It had weighed him without that detail.
|
| They weighed him again in his bed
| With a boy leaning over his head.
|     The pointer said "Ten!"
|     That was wrong once again,
| But it only can say what it's fed.
:::

Oliver wanted to write "cat 3, basket 4" and to forget the third weighing, which had scratched him. Henry shook his head. The first reading lacked a tail, the third had a hand too much, and the pointer of those scales had never stood quite still for anybody. "Each of them is a little wrong," he said, "and we do not know by how much. Which one would you like to forget?" The honest cure was to weigh the cat again. But the cat was on top of the cupboard by now, and he did not look like somebody who comes down before Wednesday.

## Two numbers for three readings

Let $c$ be the weight of the cat and $k$ the weight of the basket. The three readings are three equations:

$$c=3,\qquad k=4,\qquad c+k=10$$

No pair of numbers obeys all three. In such a case we look for the **least squares** answer: the one whose misses, squared and added, make the smallest sum. We could try pairs until the kettle boils. This tale has a quicker way, and its name is the **normal equations**. "Normal" is an old word of geometry for "at a right angle", and we shall soon need one.

First we write the readings as $A\mathbf x\approx\mathbf b$. Each unknown has one column, and each weighing has one row. A $1$ says "was on the scales", and a $0$ says "was not".

$$A=\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix},\qquad \mathbf x=\begin{pmatrix}c\\k\end{pmatrix},\qquad \mathbf b=\begin{pmatrix}3\\4\\10\end{pmatrix}$$

What can the scales say if they are perfect? Whatever the two weights are, the third reading is the sum of the first two. All the points $(c,k,c+k)$ together form a flat plane in space, like a tilted table that goes on for ever. This is the column space of $A$, because each of its points is $c$ times the first column plus $k$ times the second. Our readings are not on this table. They hang above it, because $10$ is more than $3+4$.

![Figure 2. All that two weights can say is a plane. The three readings are a point b above it. The nearest point of the plane is p, which is made from the two columns.](figs/02-en.svg)

## The cord above the table

So here is the whole question: which point of a table is nearest to a lamp that hangs above it?

Professor Abel tied a cord to the lamp and pulled it down to the table, now here, now there. Each time he pinched the cord where it touched the wood. The shortest cord was the one that stood straight up from the table.

![Figure 3. The cord to p stands at a right angle to the table. The cord to any other point q is the long side of a right triangle.](figs/03-en.svg)

One can see why it must be so. Let $\mathbf p$ be the foot of the straight cord and $\mathbf q$ any other point of the table. The lamp, $\mathbf p$ and $\mathbf q$ form a triangle with a right angle at $\mathbf p$. The cord to $\mathbf q$ is the long side of this triangle, and the long side is always longer than each of the other two. So every other point of the table is farther from the lamp than $\mathbf p$.

The straight cord is the residual $\mathbf r=\mathbf b-\mathbf p$, that is, what was read minus what the answer says. So we do not need to search for a small number any more. We need a right angle, and a right angle can be tested.

## Two edges are enough

But a table has directions without end. Must the cord be tested against each of them? Ask a carpenter. To see whether a leg stands square to a table, he holds his square against one edge and then against another, and goes to lunch.

He is right. Two arrows stand at a right angle when their dot product is $0$. (Multiply number by number and add, as in Chapter 1.) If $\mathbf r$ has the dot product $0$ with the first column and with the second column, then it has the dot product $0$ with $c$ times the first plus $k$ times the second, and that is every arrow in the table. One test for each column is enough. The residual is $\mathbf r=(3-c,\ 4-k,\ 10-c-k)$, so the tests are:

$$\begin{aligned}(1,0,1)\cdot\mathbf r&=(3-c)+(10-c-k)=0\\(0,1,1)\cdot\mathbf r&=(4-k)+(10-c-k)=0\end{aligned}$$

Put the unknowns on one side:

$$\begin{aligned}2c+k&=13\\c+2k&=14\end{aligned}$$

Now there are two equations for two unknowns, and they agree with each other. Twice the first minus the second is $3c=12$, so $c=4$, and then $k=13-8=5$. The best answer is a cat of $4$ kilograms in a basket of $5$. No weighing had said that the cat is $4$ or that the basket is $5$.

| Which readings Oliver trusts | Cat | Basket | Residual | Sum of squares |
|---|---:|---:|---:|---:|
| The first and the second | 3 | 4 | 0, 0, 3 | 9 |
| The first and the third | 3 | 7 | 0, −3, 0 | 9 |
| The second and the third | 6 | 4 | −3, 0, 0 | 9 |
| None of them completely | 4 | 5 | −1, −1, 1 | 3 |

The best answer shares the trouble out. Each reading gives way by one kilogram, and nobody has to carry all three.

## The equations in one line

A matrix can do both tests at once. Lay the columns of $A$ down as rows. This is the transpose $A^{\mathsf T}$, which we met in Chapter 3. Each row of $A^{\mathsf T}$ now meets the residual, and "all tests give $0$" is written $A^{\mathsf T}(\mathbf b-A\hat{\mathbf x})=\mathbf 0$. Multiply out the bracket, and bring the part with $\hat{\mathbf x}$ to the other side:

$$A^{\mathsf T}A\,\hat{\mathbf x}=A^{\mathsf T}\mathbf b$$

These are the **normal equations**. The hat on $\hat{\mathbf x}$ says "the best answer, not a perfect one".

![Figure 4. Three readings become two equations. The matrix counts how often each thing was on the scales, and how often two things were there together.](figs/04-en.svg)

The small matrix has a plain meaning here. The cat was on the scales $2$ times, together with the basket $1$ time, and the readings with a cat in them add up to $13$. A thousand weighings of the same cat and the same basket would still give two equations. The size depends on the number of unknowns and not on the number of readings.

For one unknown there is one test. When three rulers say that a rod is $10$, $12$ and $11$ centimetres long, the normal equation is $3\hat x=33$, so $\hat x=11$, the mean. So the mean of the last tale also comes out of a normal equation.

## The cat who never leaves the basket

Do the normal equations always have one answer? Suppose the cat refuses to get up, and they weigh cat and basket together three times: $9$, $10$ and $8$. Both columns of $A$ are now $(1,1,1)$, and both tests are the same test:

$$3c+3k=27$$

The total is $9$, and that is all we know. It can be a cat of $4$ in a basket of $5$, or a cat of $8$ in a basket of $1$. All that the scales can say is now one line in space and no longer a plane, because the second column shows no new direction.

![Figure 5. When both columns are the same, each point of the line c + k = 9 is a best answer. The fit is the same for all of them.](figs/05-en.svg)

So there is a condition. If the columns of $A$ are **independent**, which means that none of them can be built from the others, there is exactly one best answer. Here is the reason. A square system can fail to have exactly one answer only if its matrix sends some $\mathbf x\ne\mathbf 0$ to $\mathbf 0$. Suppose that $A^{\mathsf T}A$ does so. Take the dot product of $\mathbf x$ with $A^{\mathsf T}A\mathbf x$. In our first three weighings it is $c(2c+k)+k(c+2k)$, and this is the same as $c^2+k^2+(c+k)^2$: the three perfect readings, squared and added. It is so for each matrix, because the numbers of $\mathbf x$ only mix the tests with the columns: $\mathbf x\cdot A^{\mathsf T}A\mathbf x=A\mathbf x\cdot A\mathbf x$. If $A^{\mathsf T}A\mathbf x$ is $\mathbf 0$, as we supposed, this sum of squares is $0$. Then each square is $0$, so $A\mathbf x=\mathbf 0$, and one column could be built from the others. So with independent columns this cannot happen. With dependent columns there are many best answers, but the fit $A\hat{\mathbf x}$ is one and the same, because the table still has only one nearest point.

## A machine for shadows

Eleven more passengers wanted to use the lift that week, each with a basket, and each was weighed by the same plan. Only the readings change then, and $A$ stays. Alice did not want to solve twelve systems. With independent columns the small matrix has an inverse (Chapter 3), the matrix that undoes it, and she could solve them once and for all: $\hat{\mathbf x}=(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf b$. Put $A$ in front of this, and one matrix leads from the readings straight to the fit $A\hat{\mathbf x}$:

$$P=A(A^{\mathsf T}A)^{-1}A^{\mathsf T}=\frac13\begin{pmatrix}2&-1&1\\-1&2&1\\1&1&2\end{pmatrix}$$

The numbers can be found one column at a time. For the readings $(1,0,0)$ the tests say $2c+k=1$ and $c+2k=0$, so $c=\frac23$ and $k=-\frac13$. The fit $(c,k,c+k)$ is $\frac13(2,-1,1)$, and that is the first column of $P$. This $P$ is called a **projection matrix**, because it drops every point straight down on the table, like a shadow when the sun is exactly overhead. The readings $(3,4,10)$ fall on $(4,5,9)$. A point that is already on the table stays where it is, so to use $P$ twice is the same as to use it once.

![Figure 6. The projection matrix sends the readings to the fit. Used again, it changes nothing.](figs/06-en.svg)

Oliver found this formula much too long. He opened the bracket, wrote $A^{-1}(A^{\mathsf T})^{-1}$, let everything cancel, and found that $P$ does nothing at all. That would mean that all readings are always perfect, even with a tail on the table. His mistake is in the first step. $A$ has three rows and two columns. Only a square matrix can have an inverse, and $A$ cannot be turned back alone. Only $A^{\mathsf T}A$ can.

Readings that contain several unknowns at once are common. When a hospital looks into a body with X-rays, each ray brings back one total for all that it passed through, as the scales bring back cat and basket together. There are many methods to find the parts from such totals, and least squares is one of them.

## The road so far

![Figure 7. From the readings to the best answer, by way of a right angle.](figs/07-en.svg)

Henry wrote to the lift maker: cat 4, basket 5.

::: {.verse}
**The Cord and the Table**

| The shortest cord from lamp to wood
| Stands upright, as a flagpole should.
| It's square to this edge, square to that,
| And so to all that lies there flat.
| Each column asks one thing of you,
| So columns two ask only two.
| But if both columns say the same,
| You know the sum, and not each name.
:::

The cat did not wait for the answer. He walked home on his own four legs, past the small tree that Henry had planted under the window of the observatory. Henry measures it every week, and the numbers climb, but they do not climb evenly. What do we do when the thing that we look for is not a weight but a straight line? That is the next story.

## The mathematical secret

> Let $A$ have $m$ rows and $n$ columns, and let $\mathbf b$ have $m$ numbers.
>
> **Theorem (normal equations).** $\hat{\mathbf x}$ makes $\lVert\mathbf b-A\mathbf x\rVert$ as small as possible exactly when $A^{\mathsf T}A\,\hat{\mathbf x}=A^{\mathsf T}\mathbf b$. This says that $\mathbf r=\mathbf b-A\hat{\mathbf x}$ is at a right angle to each column of $A$.
>
> **One answer.** $A^{\mathsf T}A$ has an inverse exactly when the columns of $A$ are independent. Then $\hat{\mathbf x}=(A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf b$ is the only best answer.
>
> **Many answers.** If the columns are dependent, all best answers are $\hat{\mathbf x}+\mathbf z$ with $A\mathbf z=\mathbf 0$. They all have the same fit.
>
> **Projection.** If the columns are independent, $P=A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ sends $\mathbf b$ to the fit $\mathbf p=A\hat{\mathbf x}$. It has $P^2=P$ and $P^{\mathsf T}=P$.

Read $\lVert\mathbf v\rVert$ as "the length of $\mathbf v$", $A^{\mathsf T}$ as "$A$ with its columns laid down as rows", and $M^{-1}$ as "the matrix that undoes $M$". The proof is in the story: a right angle gives the shortest way, and one test for each column proves the right angle.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Column space of two unknowns | The tilted table | See all that two weights can say |
| Right angle | The straight cord | Know the nearest point without a search |
| One test for each column | The carpenter and two edges | Make as many equations as unknowns |
| Normal equations | How often together on the scales | Calculate the best answer |
| Independent columns | The cat gets out of the basket | Be sure that there is one answer |
| Projection matrix | The shadow straight below | Send any readings straight to their fit |

## Think about it

1. They weigh the cat alone once more, and this time all of him is on the scales. Which entries of $A^{\mathsf T}A$ change?
2. The readings are $3$, $4$ and $7$. Where is $\mathbf b$ now, and what is the residual?
3. Oliver says that the best answer always has at least one residual equal to $0$, because one of the readings must be right. What do you show him?

::: {.answers}
**Answers.** 1. Only the count of the cat with itself: it goes from $2$ to $3$. The basket was not on the scales, so the other entries stay. 2. It is on the table already, because $3+4=7$. The residual is $(0,0,0)$, and the best answer is the ordinary solution, cat $3$ and basket $4$. 3. The residual of this story, $(-1,-1,1)$. The best answer does not pick a winner among the readings. It lets each of them give way a little.
:::

## History notes

**Why "normal"?** Gauss used the name "normal equation" in 1822, so the word has been in the books for two hundred years. In geometry a line is called normal to a plane when it stands at a right angle to it, and this fits our cord above the table very well. But we do not know that Gauss was thinking of the cord. Two historians of statistics, William Kruskal and Stephen Stigler, looked at several explanations and did not find any of them satisfactory. So the right angle helps us to remember the name, but it may not be the reason for it.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter N, at MacTutor, which reports on Kruskal and Stigler, "Normative Terminology".*
