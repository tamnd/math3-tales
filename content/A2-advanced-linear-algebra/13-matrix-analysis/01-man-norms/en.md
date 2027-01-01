---
title: The Worst Push
form: 2
quote: "I have measured the noise three times, and I was right each time."
by: "The third notice on the door"
---

On the door of the hall with the echo hung three notices, one below the other, and no two of them agreed. The first said that nothing in the hall was louder than $7$. The second said $9$. The third, in small and careful letters, said $6.71$, and somebody had underlined the hundredths.

The hall is a part of the Dark Works, which lie under the Valley of Engines and see the sun only on postcards. Alice, who likes to know why, and Oliver, who likes to be first, had come down in the lift with old Professor Abel to visit it. The forewoman, Dunmirra, was waiting at the door. She shuts her eyes when she listens to a machine, so she sees notices only when she is bored.

She told them that three people had measured the same machine, and that each had measured with care. She had never taken a notice down, because she had never caught any of them in a mistake. How can one machine have three loudest noises?

## The plate on the wall

The machine was a brass plate with four numbers. In the Dark Works a **push** is a pair of numbers, one for each of two dials, so it is a vector. A plate takes a push and gives back another one. It is a matrix, and one use of it is called one beat.

$$A=\begin{pmatrix}3&0\\4&5\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}3x\\4x+5y\end{pmatrix}$$

The push $(1,0)$ comes back as the first column, $(3,4)$. The push $(0,1)$ comes back as the second column, $(0,5)$. Any other push is a mixture of these two, and so is its answer.

![Figure 1. Two pushes and their answers. The answer to the first is the first column of the plate, and the answer to the second is the second column.](figs/01-en.svg)

A plate can answer as loudly as you like, if you only push hard enough. So the three people had agreed on one thing before they fell out: they would use only pushes of size $1$ and write down the size of the largest answer. They had not noticed that there was a word in this sentence on which they did not agree. It was the word "size".

## Three rulers

How large is the answer $(3,4)$? The first of the three added up the entries and said $7$. The second looked for the largest entry and said $4$. The third drew the arrow, asked Pythagoras, and said $\sqrt{3^2+4^2}=5$. In the other volumes size mostly meant this length. Here it is one ruler of three.

| Ruler | How one measures $(x,y)$ | Sign | Size of $(3,4)$ | Whose notice |
|---|---|---|---:|---|
| Sum | $\lvert x\rvert+\lvert y\rvert$ | $\lVert\mathbf x\rVert_1$ | 7 | the first |
| Length | $\sqrt{x^2+y^2}$ | $\lVert\mathbf x\rVert_2$ | 5 | the third |
| Largest entry | the larger of $\lvert x\rvert$, $\lvert y\rvert$ | $\lVert\mathbf x\rVert_\infty$ | 4 | the second |

The upright strokes round a number rub out a minus sign, so that $-3$ and $3$ are equally large. The double strokes say "the size of", and the small sign beside them names the ruler.

Not everything may call itself a ruler. Professor Abel asks for three good habits. Only the push that does nothing has the size $0$, and all others have a size above $0$. A push that is three times as strong, or three times as strong the other way, is three times as large. And two pushes together are at most as large as their two sizes added. A rule with these three habits is called a **norm**. All three rulers have them.

Now each of them drew, in chalk on the floor, all the pushes that had size $1$ for him. For the length this is a circle. For the sum it is a diamond: $(1,0)$ is on it, and $(\frac12,\frac12)$, and $(0,1)$, with straight lines between. For the largest entry it is a square, and even the corner $(1,1)$ has size $1$.

![Figure 2. All pushes of size 1, for each ruler. The diamond lies in the circle, and the circle lies in the square.](figs/02-en.svg)

## Oliver bets on five

Oliver looked at the four numbers and at once saw how this would end. The largest number on the plate is $5$, so a push of size $1$ can come back with size $5$ at most, whatever the ruler. He was ready to put his hat on it.

Alice tried a push that uses a little of both dials, and measured with the length, because that is the ruler Oliver trusts. The push $(0.6,\ 0.8)$ has length $1$, since $0.36+0.64=1$. Its answer is $(1.8,\ 6.4)$, and the length of this is $\sqrt{44.2}$, about $6.65$. The hat changed hands.

The largest number on the plate is only the largest thing one dial can do to one dial. But an answer collects from all dials at the same time, and here the $4$ and the $5$ help each other. So one has to look for the **worst push**: among all pushes of size $1$, the one with the largest answer. The size of its answer is called the **operator norm** of the plate:

$$\lVert A\rVert=\text{the largest }\lVert A\mathbf x\rVert\text{ among all }\mathbf x\text{ with }\lVert\mathbf x\rVert=1$$

Each ruler has its own worst push.

## The worst push for each ruler

**The sum.** A push on the diamond is a mixture of $(1,0)$ and $(0,1)$, perhaps with minus signs, and the two shares add up to $1$. So its answer is a mixture of the two columns with the same shares. The columns have the sums $7$ and $5$, and a mixture of a seven and a five is never more than seven. The worst push is $(1,0)$, which spends everything on the first column. There is the $7$ of the first notice: the largest column sum.

**The largest entry.** On the square both dials may have the full strength $1$. The first entry of the answer, $3x$, is at most $3$. The second, $4x+5y$, is at most $4+5=9$, and the push $(1,1)$ reaches it. There is the $9$ of the second notice: the largest row sum. If a row has a minus sign, as in $2$, $-3$, one pushes the second dial the other way, and the parts help each other again: $(1,-1)$ gives $2+3=5$.

**The length.** Here there is no corner to go to, because the circle is equally round everywhere. Take the square of the length of the answer:

$$(3x)^2+(4x+5y)^2=25x^2+40xy+25y^2$$

On the circle $x^2+y^2=1$, so this is $25+40xy$, and only $xy$ is left to make large. Now $(x-y)^2$ is never negative, and that says $2xy\le x^2+y^2=1$. So the square is at most $25+20=45$. It is reached when $x=y$, by the push with both entries $\frac1{\sqrt2}\approx0.71$. The loudest answer has the length

$$\sqrt{45}=3\sqrt5\approx6.71$$

and the third notice was right too, to the hundredth.

![Figure 3. The length of the answer, while the push walks once round the circle. The direction 45° and its opposite, 225°, touch the ceiling 6.71.](figs/03-en.svg)

![Figure 4. The small shape in the middle holds the pushes of size 1, and the large blue shape holds the answers. The orange arrow is the largest answer for each ruler.](figs/04-en.svg)

| Ruler | Worst push | Its answer | Size of the answer |
|---|---|---|---:|
| Sum | $(1,0)$ | $(3,4)$ | 7 |
| Length | about $(0.71,\ 0.71)$ | about $(2.12,\ 6.36)$ | about 6.71 |
| Largest entry | $(1,1)$ | $(3,9)$ | 9 |

So the three had not quarrelled about the machine at all. They had pushed different pushes and laid different rulers on the answers. Dunmirra opened one eye, took a pencil, and wrote under each notice the name of its ruler.

The first two recipes work for every plate, with any number of dials, and for the same reasons. The third has a longer name. The square of the length of $A\mathbf x$ is $\mathbf x^{\mathsf T}A^{\mathsf T}A\,\mathbf x$, and its largest value on the circle is the largest eigenvalue of the symmetric matrix $A^{\mathsf T}A$, which tale 13.5 will show. Here that matrix has the rows $25$, $20$ and $20$, $25$, and the eigenvalues $45$ and $5$. The root of the largest one is the largest singular value $\sigma_1$ of the plate. In the middle part of Figure 4 the answers fill an ellipse, and $\sigma_1$ is its longest half axis.

![Figure 5. How to read the first two sizes from the plate: add down the columns, or add along the rows, without minus signs, and take the largest.](figs/05-en.svg)

## What the worst push is good for

Why would anybody want to know the worst? Because it is a promise about all the others. Any push is a push of size $1$ made longer or shorter, except the push that does nothing, whose answer has the size $0$. And a plate that gets a push three times as strong answers three times as loudly. So for every push, once the ruler is chosen,

$$\lVert A\mathbf x\rVert\le\lVert A\rVert\,\lVert\mathbf x\rVert$$

With the largest entry, the push $(2,-1)$ has size $2$, so nobody needs to try it to know that the answer has at most the size $9\cdot2=18$. In truth it is $(6,3)$, with size $6$. So the promise can be far from the truth, but never below it.

It also works for two plates in a row. In the product $AB$ the plate $B$ works first and enlarges a push at most $\lVert B\rVert$ times. Then $A$ enlarges what comes out at most $\lVert A\rVert$ times. So

$$\lVert AB\rVert\le\lVert A\rVert\,\lVert B\rVert$$

Send the push through our plate two times, and the promise for the sum is $7\cdot7=49$. The plate of both beats together has the rows $9$, $0$ and $32$, $25$, and its largest column sum is $41$. The worst push of the first beat comes out as $(3,4)$, and this is not the worst push for the second beat. So there is room under the ceiling.

This is what an engineer reads from the number: how much a small tremble at the entrance can be at the exit, in the worst case. If $0.01$ may be wrong in each dial, then after this plate at most $0.09$ is wrong.

## A size that belongs to no ruler

One can also measure a plate without pushing it. Square all its entries, add, and take the root, as if the plate were one long arrow. This gives $\sqrt{9+0+16+25}=\sqrt{50}\approx7.07$. It is called the **Frobenius norm**, it is quick to calculate, and it has the three habits.

But no ruler for pushes stands behind it, and here is how one can tell. The plate that does nothing, with the rows $1$, $0$ and $0$, $1$, gives back each push as it is. A largest answer to a push of size $1$ must then be $1$, whatever the ruler. The Frobenius norm says $\sqrt2$.

For the length it is a safe upper bound. Each entry of the answer is the dot product of a row with the push. If the push has length $1$, this is at most the length of the row. So the square of the length of the answer is at most $9+41=50$, the squares of all entries added. The same argument, used for each column of a second plate, shows that the Frobenius norm obeys the rule for two plates in a row.

And the largest entry of the plate, on which Oliver had put his hat? It has the three habits as well. It fails at two plates in a row: the plate with four ones has the largest entry $1$, and used two times it has the entry $2$, which is more than $1\cdot1$.

## Do the three rulers ever quarrel?

They give different numbers. But look at Figure 2 again: the diamond lies in the circle, the circle lies in the square, and a diamond twice as large would hold the whole square. So the sizes of the two entries, added, give at least the largest size and at most two times the largest size. With $n$ dials it is at most $n$ times.

$$\lVert\mathbf x\rVert_\infty\le\lVert\mathbf x\rVert_2\le\lVert\mathbf x\rVert_1\le n\,\lVert\mathbf x\rVert_\infty$$

So if a row of pushes dies away for one ruler, it dies away for all three, and that means that each single entry goes to $0$. Any two norms agree in this way about what dies away, as long as the number of dials is finite. We take this on trust. The proof needs a little analysis, and it stands in the Math 3.0 handbook, the textbook behind these tales, in section 1.3 of the volume on multivariable calculus. With endlessly many dials the three rulers no longer agree. A push that sets $n$ dials to $\frac1n$ has the sum $1$ for each $n$, and its largest entry sinks to $0$.

So one may choose the ruler that makes the work easy, but one must write its name beside the number. The three notices had not done that.

## The road so far

![Figure 6. From a ruler for pushes to a size for plates.](figs/06-en.svg)

::: {.verse}
**Three Notices**

| One added down each column's line
|     And wrote a seven on the door.
| The next took rows and came to nine
|     And would not hear of less or more.
|
| The third man took the length instead
|     And found it lay a bit below.
| "They cannot all be right," they said.
|     They could. But no one thought to show
|
| Which ruler each held in his hand,
|     Which chalky shape he walked around.
| So name it. Then we understand
|     The curious number that you found.
:::

Before they left the door, Dunmirra pushed the plate once more and shut her eyes. This is a hall with an echo. The answer flew to the far wall, came back, and went into the plate again as the next push. Alice looked at the $7$, the $9$ and the $6.71$, which all say that a push can grow. Will it grow at every beat?

## The mathematical secret

> **Norm.** A rule $\lVert\cdot\rVert$ on $\mathbb R^n$ or $\mathbb C^n$ is a norm if $\lVert\mathbf x\rVert>0$ for $\mathbf x\ne\mathbf 0$, if $\lVert c\mathbf x\rVert=\lvert c\rvert\,\lVert\mathbf x\rVert$, and if $\lVert\mathbf x+\mathbf y\rVert\le\lVert\mathbf x\rVert+\lVert\mathbf y\rVert$.
>
> **Operator norm.** $\lVert A\rVert=\max\limits_{\lVert\mathbf x\rVert=1}\lVert A\mathbf x\rVert$. Then $\lVert A\mathbf x\rVert\le\lVert A\rVert\lVert\mathbf x\rVert$, $\ \lVert AB\rVert\le\lVert A\rVert\lVert B\rVert$ and $\lVert I\rVert=1$.
>
> **The three formulas.**
> $$\begin{gathered}\lVert A\rVert_1=\max_j\sum_i\lvert a_{ij}\rvert,\qquad\lVert A\rVert_\infty=\max_i\sum_j\lvert a_{ij}\rvert\\ \lVert A\rVert_2=\sigma_1=\sqrt{\lambda_{\max}(A^{\mathsf H}A)}\end{gathered}$$
>
> **Frobenius.** $\lVert A\rVert_F=\sqrt{\sum_{i,j}\lvert a_{ij}\rvert^2}$, and $\lVert A\rVert_2\le\lVert A\rVert_F$.

How to read the signs: $a_{ij}$ is the number in row $i$ and column $j$. The sign $\max_j\sum_i$ says "add up each column, then take the largest sum", and $\max_i\sum_j$ says the same for the rows. The sign $\lambda_{\max}$ is the largest eigenvalue. $A^{\mathsf H}$ is the plate laid on its side, rows as columns, with each complex number replaced by its conjugate. For real numbers it is the transpose $A^{\mathsf T}$.

The largest value in the definition is really reached. In finite dimension the pushes of size $1$ form a closed and bounded set, and a continuous function has a largest value on it. This is a theorem of analysis, and we take it from there.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Norm | Diamond, circle, square | Say how large a push is |
| Operator norm | The worst push and its answer | A ceiling for every push |
| Sum of the columns, of the rows | Arrows down, arrows across | Find the ceiling by adding |
| Two plates in a row | Two ceilings multiplied | Follow an error through several beats |
| Frobenius norm | The plate as one long arrow | A quick size, not a largest answer |
| All norms agree up to a factor | A square in a larger diamond | Choose the easiest ruler |

## Think about it

1. A plate has the rows $1$, $-2$ and $0$, $4$. What is its size for the sum, and for the largest entry? Name a worst push for the largest entry.
2. For the length, which push of length $1$ gets the smallest answer from the plate of the tale? How long is this answer?
3. Oliver finds a rule: the size of a push is the size of its first entry alone. Which habit is missing?

::: {.answers}
**Answers.** 1. The columns add up to $1$ and $2+4=6$, so the sum gives $6$. The rows add up to $1+2=3$ and $4$, so the largest entry gives $4$. Any push of size $1$ with a full $1$ on the second dial is a worst push, for example $(0,1)$, which gives $(-2,4)$. 2. The square is $25+40xy$, so $xy$ must be as small as possible, which is $-\frac12$, for $y=-x$. The square is then $25-20=5$, and the length is $\sqrt5\approx2.24$. 3. The first one. The push $(0,1)$ does something, and the rule gives it the size $0$.
:::

## History notes

**A theory from the coffee house.** Vector spaces with a norm are at the centre of the book "Théorie des opérations linéaires" by Stefan Banach, which appeared in 1932. If such a space has no holes, which is called complete, it bears his name today. Banach liked to work in the cafés of Lwów, because noise and music did not disturb him. Stanisław Ulam remembered the sessions in the Scottish Café: they discussed problems that somebody proposed on the spot, and often there was no solution even after several hours. On the next day Banach was likely to appear with some small sheets of paper and the outline of a proof.

*Source: J. J. O'Connor and E. F. Robertson, "Stefan Banach", MacTutor History of Mathematics, University of St Andrews.*
