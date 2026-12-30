---
title: The Machine That Put Out Its Tongue
form: 2
quote: "If the machine puts out its tongue, please look at your question. The machine has looked at it already."
by: "Rules for the brass machine, under Illnesses"
---

The machine had put out its tongue at Henry before, but never because of a tree. It is made of brass and has a crank, a dial and four small windows. In the windows stand the first four figures of a number, and the dial says how many places the number has. Whatever comes after the fourth figure is rounded away. And when a sum cannot be done at all, the machine pushes out a strip of blank paper and waits.

This time Henry had only asked for the slope of a line. The tree was the same as before, with the heights $2,3,5,5,8$. But he had copied the five Sundays from the big book of the observatory, where the weeks are counted from the first night, and there they are the weeks $1560$ to $1564$. The slope is $1.4$, as we know. Oliver turned the crank a second time, slowly, and he read each number aloud, in case the machine had misheard. The tongue came out again, a little further.

![Figure 1. The machine is asked to divide 100 by 0, and answers with its tongue.](figs/01-en.svg)

What had it swallowed?

## Two loaves and a crumb

With the weeks of the big book the normal equations look like this:

$$\begin{aligned}5a+7{,}810\,b&=23\\7{,}810\,a+12{,}199{,}230\,b&=35{,}940\end{aligned}$$

To get rid of $a$, take five times the second equation and subtract $7{,}810$ times the first. This is what the machine did. Here is its work, beside the same work on paper, where a number may be as long as it likes.

| | On paper | In four windows |
|---|---:|---:|
| $5\cdot35{,}940$ | 179,700 | 179,700 |
| $7{,}810\cdot23$ | 179,630 | 179,600 |
| Difference: the right side | **70** | **100** |
| $5\cdot12{,}199{,}230$ | 60,996,150 | 61,000,000 |
| $7{,}810\cdot7{,}810$ | 60,996,100 | 61,000,000 |
| Difference: the number beside $b$ | **50** | **0** |

On paper $50b=70$, so $b=1.4$. The machine read $0\cdot b=100$, and there is no such $b$. It was not broken. Each of its roundings was correct.

Professor Abel compared it with a baker who wishes to know the weight of one crumb. He weighs the loaf with the crumb, he weighs the loaf without it, and he subtracts. On a scale for loaves the two weights are the same. The crumb here is $50$, the loaves are $61$ million each, and the crumb lies behind the last window.

![Figure 2. The two products differ for the first time in the seventh figure. After rounding, both windows show 6100.](figs/02-en.svg)

Oliver wanted a machine with eight windows. For this tree it would do. But in an observatory a hundred times as old, the two products would have twelve figures each, and they would still differ by $50$. It is better to ask where the loaves come from.

They come from the columns. One column is $(1,1,1,1,1)$, the other is $(1560,\dots,1564)$, and the second is almost $1562$ times the first. As arrows they point in nearly the same direction. The angle between them is a twentieth of a degree, and the hands of a clock are that far apart about half a second after noon. In the columns themselves the difference can still be seen, for $1560$ and $1562$ differ in the fourth figure. But $A^{\mathsf T}A$ multiplies columns by columns, and after that the difference stands in the seventh. The products need almost twice as many figures as the columns.

![Figure 3. On the left the two columns, nearly parallel (the angle is drawn much too large). On the right the same Sundays counted from the middle week.](figs/03-en.svg)

## Counting from the middle

Alice crossed out the big weeks and counted from the middle Sunday instead. Two weeks before it became $-2$, and two weeks after it $2$. The tree grows in the same way, whatever we call the weeks, but the equations became much smaller.

| Weeks counted from | They are called | Normal equations |
|---|---|---|
| the first night | $1560,\dots,1564$ | $5a+7{,}810b=23$ and $7{,}810a+12{,}199{,}230b=35{,}940$ |
| the first Sunday | $0,1,2,3,4$ | $5a+10b=23$ and $10a+30b=60$ |
| the middle Sunday | $-2,-1,0,1,2$ | $5a=23$ and $10b=14$ |

In the last row the two unknowns have let go of each other. $a=4.6$ is the height in the middle week, $b=1.4$ is the slope, and no large number was subtracted from another. The reason is a dot product. In $A^{\mathsf T}A$ the numbers off the diagonal are the dot products of one column with another, and columns at a right angle have the dot product $0$. **If the columns stand at right angles, each unknown is found alone.**

But not every table has a middle that helps. A bent curve needs a third column with the squares $t^2$ of the weeks. Its dot product with the ones is the sum of these squares, and that is never $0$, from wherever we count. We need a method that makes them out of any independent columns.

## Take away the shadow

Gram and Schmidt, whom we met in Chapter 10, have such a method, and it is short. Take the columns one after the other. From each one take away its shadow on those that are already done. What is left stands at a right angle to them. Then divide it by its length, so that it has the length $1$.

The shadow is found as in the tale of the cat, with one unknown. The shadow of the weeks on the ones is $s$ times the ones, and what is left must be at a right angle to the ones: $\text{ones}\cdot(\text{weeks}-s\,\text{ones})=0$. Now $\text{ones}\cdot\text{weeks}$ is the sum $7{,}810$ of the weeks, and $\text{ones}\cdot\text{ones}$ is $5$. So $7{,}810-5s=0$ and $s=1562$. In general, divide the dot product of the two columns by the dot product of the earlier one with itself.

| Column | Its shadow on the earlier ones | What is left | Length | Arrow of length 1 |
|---|---|---|---:|---|
| ones | none, it is the first | $(1,1,1,1,1)$ | $\sqrt5=2.236$ | $\mathbf q_1$ |
| weeks | $7{,}810/5=1562$ times the ones | $(-2,-1,0,1,2)$ | $\sqrt{10}=3.162$ | $\mathbf q_2$ |

The second row has found the middle week, and nobody had told it to look for one.

![Figure 4. Taking away the shadow. What is left stands at a right angle to the column of ones.](figs/04-en.svg)

Alice was uneasy. Henry had measured a tree in the weeks $1560$ to $1564$, and now the weeks were gone. Had they changed the problem? They had not, because everything that was taken away is written down in a second, small matrix. It says how to mix the old columns from the new arrows: the ones are $\sqrt5$ times $\mathbf q_1$, and the weeks are $1562\sqrt5$ times $\mathbf q_1$ and $\sqrt{10}$ times $\mathbf q_2$.

$$\begin{bmatrix}1&1560\\1&1561\\1&1562\\1&1563\\1&1564\end{bmatrix}=\begin{bmatrix}\mathbf q_1&\mathbf q_2\end{bmatrix}\begin{bmatrix}\sqrt5&1562\sqrt5\\0&\sqrt{10}\end{bmatrix}$$

This is the **QR factorization** $A=QR$. $Q$ holds the arrows, at right angles and of length $1$. $R$ keeps the books: the lengths stand on its diagonal and the shadows above it. It has a $0$ in the lower corner, because the first column was finished before $\mathbf q_2$ was there.

![Figure 5. A = QR for the five Sundays, with four figures. Q holds the right angles, R the lengths and the shadows.](figs/05-en.svg)

## From the bottom step

::: {.verse}
**The Machine Explains Itself**

| Four little windows are my eyes,
| Four figures I can see.
| Two numbers of enormous size
| Look both the same to me.
|
| You want the crumb between the two.
| I look for it in vain.
| I put my tongue out, that is true,
| So do not ask again.
|
| Bring me the crumbs upon a plate,
| I'll count them, every one.
| But take away the loaf's great weight
| Before I have begun.
:::

Now the best line can be found without $A^{\mathsf T}A$. The fit is a mixture of $\mathbf q_1$ and $\mathbf q_2$. How much of each does it need? The heights $\mathbf y$ consist of three parts, some $\mathbf q_1$, some $\mathbf q_2$ and the residual. Take the dot product of all this with $\mathbf q_1$. The part with $\mathbf q_2$ gives $0$ and the residual gives $0$, for both stand at a right angle to $\mathbf q_1$. Only the amount of $\mathbf q_1$ is left, because $\mathbf q_1\cdot\mathbf q_1=1$. So the two amounts are

$$\mathbf q_1\cdot\mathbf y=\frac{23}{\sqrt5}=10.29,\qquad \mathbf q_2\cdot\mathbf y=\frac{14}{\sqrt{10}}=4.427$$

An answer $(a,b)$ mixes the old columns, and $R$ tells how much of each arrow that makes. The two amounts must agree, $R\hat{\mathbf x}=Q^{\mathsf T}\mathbf y$, and with numbers this is

$$\begin{aligned}2.236\,a+3493\,b&=10.29\\3.162\,b&=4.427\end{aligned}$$

It is a staircase, and one begins at the bottom. The last equation has only one unknown, so $b=4.427/3.162=1.400$. With this $b$ we go one step up: $a=(10.29-3493\cdot1.4)/2.236=-2182$. Every number fits into the windows. Henry turned the crank, the machine hummed, and the tongue stayed where it was.

![Figure 6. The staircase is solved from the bottom. Each step has only one new unknown.](figs/06-en.svg)

The $-2182$ made Oliver look at the grass with respect. It is the height that the line gives for week $0$, the first night of the observatory: the tree stood almost $22$ metres under the ground. Nobody should ask a line about a night so far away, but as a number it is right. For the next forecast Alice took the line from the middle week, $4.6$ and $1.4$, because a number like $-2182$ has no window left for millimetres.

## A ribbon in three pieces

Oliver hoped that the finer method had also made a finer line, with a smaller sum of squares. It had not. Measured without rounding, both roads lead to the same foot of the same perpendicular. One can see it on a ribbon as long as the squared length of the heights, $4+9+25+25+64=127$. The heights are made of three arrows at right angles, so Pythagoras cuts the ribbon into three pieces:

$$127=10.29^2+4.427^2+1.6=105.8+19.6+1.6$$

![Figure 7. The squared length of the heights in three pieces. An answer can only reach the first two.](figs/07-en.svg)

The first piece belongs to the mean height, the second to the growth, and the last to wet grass and tired leaves. By a choice of $a$ and $b$ we can only reach the first two. The $1.6$ stands at a right angle to everything that a line can say, and so no method makes it shorter.

Sometimes the method fails too. Oliver's five measurements in one afternoon had the weeks $(2,2,2,2,2)$. Take away the shadow, and nothing is left. The length is $0$, it lands on the diagonal of $R$, and nobody can divide by it. In this case the tongue is the right answer, since those measurements know nothing about a slope.

| | Through $A^{\mathsf T}A$ | Through $A=QR$ |
|---|---|---|
| Work for a long table | less, about half | more, about double |
| Figures that are needed | up to twice as many as in the columns | about as many as in the columns |
| In exact numbers | the same line | the same line |
| Good when | the columns are far from parallel | also when they are nearly parallel, as long as the machine can tell them apart |

When a statistics program lays a line through ten thousand patients, it usually goes the way of $QR$. It does not use shadows, however. If one takes shadows away again and again on a machine that rounds, the right angles themselves become a little crooked. So the programs use mirrors. A mirror throws each column into the place where $R$ wants it, and since a mirror changes no length, it does not make the small errors larger. The letters $Q$ and $R$ mean the same as here. Against bad measurements neither method helps, and the last tale of this chapter is about them.

## The road so far

![Figure 8. From nearly parallel columns to a safe answer.](figs/08-en.svg)

::: {.verse}
**Down the Stairs**

| Take from each arrow, one by one,
| The shade on those already done.
| What still is left stands square and new,
| And R notes down what you withdrew.
| Then climb the stairs, but start below:
| The last unknown is first to go.
| And what no column can explain
| Will, by whichever road, remain.
:::

Henry oiled the crank as an apology. Alice was still thinking about the middle Sunday, where the right angle had come without any work. Were there other columns that stand at right angles by themselves, not two of them but as many as one likes? Professor Abel said that there were, and that Alice had heard them that very morning, when Oliver sang in the bath.

## The mathematical secret

> **QR factorization.** Let the columns of the $m\times n$ matrix $A$ be independent. Then $A=QR$, where the columns of $Q$ have length $1$ and stand at right angles, so $Q^{\mathsf T}Q=I$, and $R$ is an $n\times n$ upper triangular matrix with positive numbers on its diagonal.
>
> **Least squares by QR.** The only least squares solution of $A\mathbf x=\mathbf b$ is the solution of
> $$R\,\hat{\mathbf x}=Q^{\mathsf T}\mathbf b,$$
> and it is found from the last equation upwards.
>
> **The squared lengths.** The fit is $A\hat{\mathbf x}=QQ^{\mathsf T}\mathbf b$, and $\lVert\mathbf b\rVert^2=\lVert Q^{\mathsf T}\mathbf b\rVert^2+\lVert\mathbf b-A\hat{\mathbf x}\rVert^2$.

"Upper triangular" means that only zeros stand below the diagonal. That is the staircase. $Q^{\mathsf T}Q=I$ says that each arrow has the dot product $1$ with itself and $0$ with the others. Do not turn it round: for a long table $QQ^{\mathsf T}$ is not $I$, but the projection that takes $\mathbf b$ to its fit.

The first formula follows from the normal equations. Put in $A=QR$, and $R^{\mathsf T}Q^{\mathsf T}QR\hat{\mathbf x}=R^{\mathsf T}Q^{\mathsf T}\mathbf b$. The middle is $I$, and $R^{\mathsf T}$ has an inverse, so it can be taken off on both sides.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Lost figures | A crumb weighed together with its loaf | Know why $A^{\mathsf T}A$ can fail on a machine |
| Nearly parallel columns | Clock hands just after noon | See the danger before the sum |
| Columns at right angles | Weeks counted from the middle Sunday | Find each unknown alone |
| Gram and Schmidt | Take away the shadow, divide by the length | Make right angles out of independent columns |
| $A=QR$ | The arrows and their bookkeeper | Replace the columns and lose nothing |
| $R\hat{\mathbf x}=Q^{\mathsf T}\mathbf b$ | A staircase climbed from the bottom | Solve without $A^{\mathsf T}A$ |
| Three pieces | A ribbon of $127$, cut at right angles | See which part no answer can reach |

## Think about it

1. $A$ has the columns $(1,2,2)$ and $(3,3,0)$. Find $Q$ and $R$ by taking away the shadow.
2. Use them to find the best answer for $\mathbf b=(6,3,3)$. What is the squared length of the residual? Find it from the ribbon first and from the residual afterwards.
3. Henry's cousin counts the weeks from the founding of Rome. Which numbers in $R$ change, and which stay?

::: {.answers}
**Answers.** 1. The first column has the length $3$, so $\mathbf q_1=(1,2,2)/3$. Its dot product with the second column is $3$, and the shadow is $3\mathbf q_1=(1,2,2)$. There remains $(2,1,-2)$, again of length $3$, so $\mathbf q_2=(2,1,-2)/3$, and $R$ has the rows $(3,3)$ and $(0,3)$. 2. $\mathbf q_1\cdot\mathbf b=6$ and $\mathbf q_2\cdot\mathbf b=3$. From the bottom: $3x_2=3$, so $x_2=1$, and $3x_1+3=6$, so $x_1=1$. The ribbon has the length $36+9+9=54$, and $54-36-9=9$ is left. The fit is $(4,5,2)$, the residual is $(2,-2,1)$, and $4+4+1=9$. 3. Only the number in the upper right corner changes, the mean week times $\sqrt5$. The weeks from the mean stay the same, and so do both numbers on the diagonal.
:::

## History notes

**Two letters.** Why $Q$ and $R$? Cleve Moler, a mathematician of computing, explains that $Q$ stands in for the letter O of "orthogonal", and that $R$ comes from "right", another way to say "upper": the numbers of $R$ lie to the right of the diagonal. The way with mirrors goes back to Alston Householder, who worked at the Oak Ridge National Laboratory and published it in 1958 in the journal of the ACM. Moler also says why such matrices are good for a machine: sums with orthogonal matrices do not magnify errors, neither those that came with the data nor those that rounding brings in.

*Source: Cleve Moler, "Householder Reflections and the QR Decomposition", Cleve's Corner, 3 October 2016.*
