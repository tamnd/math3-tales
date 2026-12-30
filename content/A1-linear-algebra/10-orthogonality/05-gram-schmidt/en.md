---
title: Straightening the Slanted Roads
form: 2
quote: "Bar four: two shadows taken off, nothing left over. The owner may collect it at any time."
by: "Receipt from William's workshop"
---

Three bars of ash wood stood in a corner of William's workshop, and each of them leaned on the other two, like the last three guests of a wedding.

They were meant for the new shed behind the clock tower, two for the roof and the third for a flagpole. The beams of the roof leaned towards each other too, and since the business with the sparrow everybody knew what that costs. One cannot just add shadows, and there are equations to solve for every single sparrow. Alice and Oliver had therefore come to ask William whether slanted beams can be made straight.

"I can straighten anything," said William. "But the shed must stay where it is. Every place that one can reach along the old beams must be within reach of the new ones as well. And whatever I take off, I write a receipt for it."

This last thing was new. Since the affair of the two certificates William did not trust work without paper.

![Figure 1. Three bars from one corner. Each is $\sqrt2$ long and the product of each pair is 1, so the cosine is ½ and each pair makes 60 degrees. The paper presses space flat, and so the three gaps look different.](figs/01-en.svg)

## The first bar and the second

He began with two smaller bars, which lay flat on his bench: $\mathbf a_1=(2,1)$ and $\mathbf a_2=(1,3)$. Their product is $2+3=5$ and not $0$, so they lean.

The first bar stays as it is. One bar alone cannot be crooked, for there is nothing that it could lean on. The second bar consists of two parts, as we know from the tower: its shadow on the first bar, and a rest that is square to it. The shadow is the part that leans. So William took it off. No saw cuts a shadow from a bar, but the end of a bar can be moved. He pushed the end of the second bar back along the direction of the first, by the length of the shadow, and sawed off what now stuck out. The shadow was

$$\frac{\langle\mathbf a_1,\mathbf a_2\rangle}{\langle\mathbf a_1,\mathbf a_1\rangle}\,\mathbf a_1=\frac55\,\mathbf a_1=(2,1),$$

exactly one whole first bar. The end moved from $(1,3)$ to $\mathbf u_2=(1,3)-(2,1)=(-1,2)$. The product with the first bar is now $-2+2=0$.

![Figure 2. The second bar is its shadow and a rest at a right angle. An arrow is only a direction and a length, so the rest may be drawn at the corner as well: that is the new bar.](figs/02-en.svg)

William wrote on the receipt: "Taken off bar 2: once bar 1." Alice looked at this receipt for a while and saw that the shed was safe. It says that $\mathbf a_2=\mathbf u_2+1\,\mathbf a_1$. So whoever has the new bars can put the old one together again, and every mixture of the old bars is also a mixture of the new ones. Read backwards it says $\mathbf u_2=\mathbf a_2-1\,\mathbf a_1$, and so it is true the other way round as well. Both pairs span the same subspace, which means that their mixtures fill the same places.

![Figure 3. One place, reached in two ways: with the old bars, and with the new ones.](figs/03-en.svg)

Oliver had begun at the other end of the bench. He kept $(1,3)$ and took off the shadow of $(2,1)$ on it. The shadow was half of $(1,3)$, and he got $(2,1)-(0.5,\ 1.5)=(1.5,\ -0.5)$. His pair looked different from William's pair. It was square just the same, and it reached the same places.

| Who stays | What is taken off the other one | What is left of it |
|---|---|---|
| (2, 1) | one whole (2, 1) | (−1, 2) |
| (1, 3) | half of (1, 3) | (1.5, −0.5) |

![Figure 4. Two orders and two frames. Each of them has a right angle, and both fill the same plane.](figs/04-en.svg)

There is not just one straight frame for a pair of bars, and the result depends on who comes first. If somebody else is to get the same frame, one must tell him the order as well.

## Old bar or new bar?

Now for the big bars, $\mathbf a_1=(1,1,0)$ and $\mathbf a_2=(0,1,1)$ for the roof, and $\mathbf a_3=(1,0,1)$ for the flag. The first stayed. Half of the first was taken off the second, and $\mathbf u_2=(-\tfrac12,\tfrac12,1)$ was left. It was almost time for lunch, and Oliver offered to finish the third one alone. He took off its shadow on $\mathbf a_1$, which was $\tfrac12\mathbf a_1$, and its shadow on $\mathbf a_2$, which was $\tfrac12\mathbf a_2$. The rest was $(\tfrac12,-1,\tfrac12)$. He set it up, hung his hat on it instead of a flag, and the hat slid off.

The product with the first bar was $-\tfrac12$. The bar had leaned to one side before, and now it leaned to the other.

What had gone wrong? The old bar $\mathbf a_2$ still has a piece of the first bar in it. Whoever takes off a piece of $\mathbf a_2$ takes off a bit of $\mathbf a_1$ once more. The straightened bar $\mathbf u_2$ is square to $\mathbf a_1$. Its product with $\mathbf a_1$ is $0$, and so is the product of every multiple of it. Take off any piece of $\mathbf u_2$, and the product with the first bar stays as it was. So one must take off the shadows on the bars that are ready, and not on the old ones. The product of $\mathbf a_3$ with $\mathbf u_2$ is $-\tfrac12+1=\tfrac12$, and that of $\mathbf u_2$ with itself is $\tfrac14+\tfrac14+1=\tfrac32$. So the shadow of $\mathbf a_3$ on $\mathbf u_2$ is $\tfrac13\mathbf u_2$, and

$$\mathbf u_3=\mathbf a_3-\tfrac12\,\mathbf a_1-\tfrac13\,\mathbf u_2=\left(\tfrac23,\ -\tfrac23,\ \tfrac23\right)$$

is square to both. This time the hat stayed where it was.

| Taken off the third bar | What was left | Product with bar 1 | Product with the new bar 2 |
|---|---|---:|---:|
| ½ of bar 1 and ½ of the old bar 2 | (½, −1, ½) | −½ | −¼ |
| ½ of bar 1 and ⅓ of the new bar 2 | (⅔, −⅔, ⅔) | 0 | 0 |

![Figure 5. The third bar beside the first one. The shadow on the old second bar takes off too much, and the shadow on the new one leaves a right angle.](figs/05-en.svg)

This is the whole method, and it is called the **Gram-Schmidt process**. Keep the first bar. From each next bar take off its shadows on all the bars that are ready. If you want rulers for the pond as well, divide each bar at the end by its length, and the frame is orthonormal.

::: {.verse}
**The Bench of Mr William**

| The first may stand just as it stood,
| It is an easy piece of wood.
| The next one has a shadow there:
| Take that one off, the rest stands square.
| The third has shadows on the two.
| (The straightened ones. The old won't do.)
| And should a bar have nothing left,
| That is arithmetic, not theft.
:::

## The bar that disappeared

The last two lines are about a fourth bar, $(1,2,1)$, which Oliver had brought along to be on the safe side. Its product with the first is $3$, so $\tfrac32\mathbf a_1$ came off, and $(-\tfrac12,\tfrac12,1)$ was left. Its product with $\mathbf u_2$ is $-\tfrac12+1+1=\tfrac32$, as large as that of $\mathbf u_2$ with itself, so one whole $\mathbf u_2$ came off, and nothing was left. The clamp was empty. Oliver looked under the bench.

![Figure 6. The plane of the first two bars, seen from straight above. The fourth bar lies in it. When both shadows are taken off, the rest is the arrow of length 0.](figs/06-en.svg)

Nobody had made a mistake. The fourth bar was the sum of the first two, $(1,1,0)+(0,1,1)$, and so it lay in their plane. Such a bar has no part that is square to them. When the process ends in $\mathbf 0$, it has found a bar that depends on the ones before it, and one leaves it out. When the bars are independent, there is something left at every step, because otherwise the bar would have been a mixture of the earlier ones.

The dangerous case is the one between. If a bar lies nearly in the plane of the others, almost nothing is left, and a small error in the sums is large beside such a small rest. Take $(1,0)$ and $(1,\ 0.01)$. The rest should be $(0,\ 0.01)$. If the sum goes wrong by only $0.01$ and gives $(0.01,\ 0.01)$, the new bar leans by $45$ degrees.

It even matters then which bar one measures. William measured every shadow on the bar as it came. One can also measure the next shadow on what is still left of the bar. On paper that is the same, because the pieces taken off before are square to the next new bar and add nothing to the product. On a computer it is not the same. We shall need a mirror against this, two tales from here.

## A triangle of receipts

At the end of the day William had a box full of receipts. Alice sorted those of the two small bars first, because their numbers are short. She began by cutting both new bars to the length $1$. Each had been $\sqrt5$ long, so $\mathbf q_1=\tfrac1{\sqrt5}(2,1)$ and $\mathbf q_2=\tfrac1{\sqrt5}(-1,2)$. Now the receipt had to be written again in the new measure. It said $\mathbf a_2=1\,\mathbf a_1+\mathbf u_2$. One bar $\mathbf a_1$ is $\sqrt5\,\mathbf q_1$, and $\mathbf u_2$ is $\sqrt5\,\mathbf q_2$. So the $1$ on the receipt became $\sqrt5$, and the second old bar is $\sqrt5\,\mathbf q_1+\sqrt5\,\mathbf q_2$, while the first is $\sqrt5\,\mathbf q_1$ alone:

$$\underbrace{\begin{pmatrix}2&1\\1&3\end{pmatrix}}_{A}=\underbrace{\frac1{\sqrt5}\begin{pmatrix}2&-1\\1&2\end{pmatrix}}_{Q}\ \underbrace{\begin{pmatrix}\sqrt5&\sqrt5\\0&\sqrt5\end{pmatrix}}_{R}$$

![Figure 7. Old bars, new bars, and the receipts. Below the diagonal there is nothing, because nothing of a later bar is ever taken off an earlier one.](figs/07-en.svg)

Under the diagonal of $R$ stands a $0$. It must, for the first bar was finished before the second one came, and has nothing of it. With ten bars there would be a whole triangle of zeros. This is the **QR decomposition**: $A=QR$, with orthonormal columns in $Q$ and an upper triangle $R$, a matrix that has only zeros below the diagonal.

And what is a box of receipts good for? Suppose that we must solve $A\mathbf x=\mathbf b$ for $\mathbf b=(4,7)$. Since $A=QR$, this is $QR\mathbf x=\mathbf b$. Multiply both sides by $Q^{\mathsf T}$ from the left. On the left stands $Q^{\mathsf T}QR\mathbf x$, and $Q^{\mathsf T}Q=I$, so only $R\mathbf x=Q^{\mathsf T}\mathbf b$ remains. On the right are the products of $\mathbf b$ with the two rulers, $\tfrac{8+7}{\sqrt5}=3\sqrt5$ and $\tfrac{-4+14}{\sqrt5}=2\sqrt5$. The last row says $\sqrt5\,x_2=2\sqrt5$, so $x_2=2$. The row above it says $\sqrt5\,x_1+\sqrt5\,x_2=3\sqrt5$, that is $x_1+x_2=3$, so $x_1=1$. Try it: one $(2,1)$ and two $(1,3)$ make $(4,7)$. A triangle is solved from the bottom upwards, and each row has only one new unknown.

## The road so far

![Figure 8. From slanted bars to a straight frame, and what happens to the receipts.](figs/08-en.svg)

The beams of the shed are straight now, and the roof lies where it lay, on $(1,1,0)$ and $(-\tfrac12,\tfrac12,1)$. Oliver tried his sum again. The shadow of the sparrow $(2,2,3)$ on the first beam is $(2,2,0)$, its shadow on the new second beam is $(-1,1,2)$, and together they are $(1,3,2)$. There sat the cat. This time adding was right, since neither beam has a part of the other that could be counted twice. And if somebody asks for the answer in old beams, the receipt gives it. The cat sits at $2\,\mathbf a_1+2\,\mathbf u_2$, and $\mathbf u_2$ is $\mathbf a_2$ less half of $\mathbf a_1$, so that is $1\,\mathbf a_1+2\,\mathbf a_2$, the same numbers that the equations of the last tale gave. The work has not vanished. William did it once, with the saw, for all sparrows.

William had some brass left over, and he asked for a use for the matrix $Q$. Its columns are straight, and each is of length $1$, so it ought to make a good machine. What does a machine do whose columns are perfect rulers?

## The mathematical secret

> Let $\mathbf a_1,\dots,\mathbf a_n$ be independent. The **Gram-Schmidt process** makes $\mathbf u_1=\mathbf a_1$, and then for $k=2,\dots,n$
>
> $$\mathbf u_k=\mathbf a_k-\sum_{i=1}^{k-1}\frac{\langle\mathbf u_i,\mathbf a_k\rangle}{\langle\mathbf u_i,\mathbf u_i\rangle}\,\mathbf u_i,\qquad\mathbf q_k=\frac{\mathbf u_k}{\|\mathbf u_k\|}$$
>
> **At every step** the first $k$ new vectors span the same subspace as the first $k$ old ones, and $\mathbf u_k\ne\mathbf 0$.
>
> **If $\mathbf u_k=\mathbf 0$**, then $\mathbf a_k$ is a mixture of $\mathbf a_1,\dots,\mathbf a_{k-1}$.
>
> **QR decomposition:** a matrix $A$ with independent columns is $A=QR$, where the columns of $Q$ are orthonormal and $R=Q^{\mathsf T}A$ is an upper triangle with positive numbers on the diagonal.

The sign $\sum$ is a long plus sign. The letters under and over it say that $i$ runs through $1,2,\dots,k-1$, so one adds the shadows on all the bars that are ready. The first formula is "the bar without its shadows", and the second one cuts it to the length $1$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Gram-Schmidt | The second bar without its shadow on the first | Make a straight frame from any frame |
| The same subspace | The shed stands where it stood | Know that nothing is lost |
| Order | Two square frames for one plane | Say who comes first |
| Shadows on the new bars | A hat that stays on the third bar | Keep the right angles that one has |
| The rest is $\mathbf 0$ | An empty clamp | Find a dependent vector |
| $A=QR$ | A triangle of receipts | Solve equations from the bottom upwards |

## Think about it

1. Straighten the pair $(1,1)$, $(1,7)$. The first one stays.
2. What happens to the pair $(1,2)$, $(3,6)$?
3. Take the list $(1,2,3,4)$ and take off its shadow on $(1,1,1,1)$. What is left, and what has the number in front of $(1,1,1,1)$ to do with the four numbers?

::: {.answers}
**Answers.** 1. The products are $8$ and $2$, so four times $(1,1)$ comes off the second, and $(-3,3)$ is left. The product with $(1,1)$ is $0$. 2. The second is three times the first, and nothing is left. 3. The number is $\tfrac{10}4=2.5$, the average of the four. What is left is $(-1.5,\ -0.5,\ 0.5,\ 1.5)$, the distance of each number from the average.
:::

## History notes

**From an insurance office.** Jørgen Pedersen Gram worked for the Hafnia Insurance Company from 1875. In 1879 he became a doctor of science with a paper on series and least squares, the subject of our next chapter. Later he also had an insurance company of his own. The process has his name, although he was not the first. It seems to be a result of Laplace, and Cauchy used it in 1836. In 1916 Gram was on his way to a meeting of the Danish Academy when a bicycle hit him, and he died.

*Source: J. J. O'Connor and E. F. Robertson, "Jorgen Pedersen Gram", MacTutor, University of St Andrews.*

**The other name.** Erhard Schmidt described the process in a paper of 1907, for functions instead of bars. A year later he wrote about lists with infinitely many numbers and gave them an inner product and a length, as Alice did with the tunes. In such spaces nobody can check with an iron square whether a frame is straight. One has only the process, and the products that must come out as $0$.

*Source: J. J. O'Connor and E. F. Robertson, "Erhard Schmidt", MacTutor, University of St Andrews.*
