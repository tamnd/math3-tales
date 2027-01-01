---
title: The Casting That Wobbles
form: 2
quote: "I have been stirred, sipped, spilled and forgotten, but until I came to this shop nobody had ever read me."
by: "The turner's tea, to the milk"
---

The turner kept a book in which he wrote down losses. Between "one drill, bent" and "one glove, left hand" there now stood a new line: *half a mug of tea, Oliver.*

It had happened like this. The turner never listens to a lathe. He puts his mug on the bed, the long iron bench under the machine, and looks into the tea. If it lies there like a mirror, all is well. If it has rings, the casting wobbles, and he switches off before the lathe begins to walk through the shop.

## Two castings, four kept lines

The first casting had the chalk mark, the small right angle that means "normal". Each machine has a partner, whose plate has rows and columns exchanged and $i$ replaced by $-i$. The mark says that the machine and its partner give answers of equal length to each push. The dials of this casting could show turning numbers, that is complex ones, and on its plate stood

$$A=\begin{pmatrix}2&i\\i&2\end{pmatrix}.$$

Alice looked for lines that it keeps. The push $(1,1)$ has the answer $(2+i,\,2+i)$, which is $2+i$ times the push. The push $(1,-1)$ has the answer $(2-i,\,-2+i)$, which is $2-i$ times the push. These were two lines at a right angle, so the turner put a rod on each. The tea lay still.

The second casting had no mark, and Oliver had picked it out himself. What is a mark worth, he said, if one can see two kept lines? The plate was

$$W=\begin{pmatrix}1&1\\0&2\end{pmatrix}.$$

It sends $(1,0)$ to $(1,0)$ and $(1,1)$ to $(2,2)$. So it keeps two lines, with the numbers $1$ and $2$, and Oliver clamped it on these two. Then he switched on. First there was one ring in the tea, then there were seven, and then there was half a mug of tea on Oliver's shoes.

![Figure 1. The mug from above. Left the marked casting, right the one that Oliver picked out.](figs/01-en.svg)

"But I have my two lines!" said Oliver.

The turner nodded and wrote down the tea.

## What the rods must carry

Alice wanted to see what each rod has to carry. Take the push $(0,1)$. On the rods of the first casting it splits into two pieces:

$$(0,1)=\left(\tfrac12,\tfrac12\right)+\left(-\tfrac12,\tfrac12\right).$$

By Pythagoras the squared length of each piece is $\frac14+\frac14=\frac12$. Together this is $1$, and the push has the squared length $1$ as well. On the rods of Oliver the same push is

$$(0,1)=(1,1)-(1,0).$$

The pieces have the squared lengths $2$ and $1$, together $3$. One went in, and the two rods have to carry three.

![Figure 2. The same push (0, 1), split along the rods of the first casting and along the rods of Oliver. The numbers are the squared lengths of the pieces.](figs/02-en.svg)

| Push | Its squared length | Pieces at right angles, sum of squares | Pieces on Oliver's rods, sum of squares |
|---|---:|---:|---:|
| (0, 1) | 1 | 1 | 3 |
| (1, −1) | 2 | 2 | 6 |
| (2, 1) | 5 | 5 | 3 |

If the rods stand at a right angle, the push is the long side of a right-angled triangle whose short sides are the pieces, and the two sums agree for each push. On Oliver's rods the sum is sometimes too large and sometimes too small, and in this shop the difference goes into the bed of the lathe and from there into the tea. Any machine clamped on these two rods would make rings. But $W$ keeps no other lines, so Oliver could not have found better ones.

The tea therefore tests two things at once. It is flat only if the rods stand at right angles and the machine keeps each of them. If one of the two fails, there are rings.

Was the first casting lucky, or must each marked one have such rods?

## The empty corner

In the first tale the turner had made a set-up with right angles for any machine, if complex numbers are allowed. The first rod lies on a kept line, and the second stands at the square to it, whether the machine likes it or not. The plate is then upper triangular: below the diagonal there is a $0$, and above it there may be something.

For $W$ the old dials are already such a set-up. Now give the push $(1,0)$, the first rod, to $W$ and to its partner:

$$W\,(1,0)=(1,0),\qquad W^{*}(1,0)=(1,1).$$

The machine answers with the first column of its plate, and the partner answers with the first row. (If there are complex numbers in the row, the partner has their conjugates, and these have the same size.) The squared lengths are $1$ and $1+1$. The second is larger, and the extra $1$ comes from the upper corner.

So take a marked casting, set it up like this, and let the plate be $\begin{pmatrix}a&t\\0&d\end{pmatrix}$. The knock on the first rod gives $|a|^2$ for the machine and $|a|^2+|t|^2$ for the partner. But the mark says that the two are equal. Then $|t|^2$ is $0$, and the corner is empty. The second rod no longer leans on the first, and it lies on a kept line itself.

![Figure 3. Three dials. The first column has one number, so by equal lengths the first row has only one. Then the same is true for the second, and so on.](figs/03-en.svg)

With three dials or more it goes on in the same way. The first row has nothing beside its first number. Then the second column has only one number left, so the second row has only one as well, and one goes down like this to the last rod. At the end all numbers other than $0$ stand on the diagonal.

And the other way round? If a machine has such a set-up, its plate there has numbers on the diagonal only. Its partner has their conjugates in the same places, and in both orders one gets the squared sizes $|a|^2$, $|d|^2$ and so on. So the machine is normal. The mark and the good set-up always come together.

"Must I measure the right angle each time?" asked Alice. Not if the two numbers are different. Let a marked machine $T$ keep the rods $\mathbf u$ and $\mathbf v$ with the numbers $\lambda$ and $\mu$. We know from the last tale that the partner keeps the same rods with the conjugate numbers. In the ruler a machine may change sides, and there it becomes the partner:

$$\mu\langle\mathbf u,\mathbf v\rangle=\langle\mathbf u,T\mathbf v\rangle=\langle T^{*}\mathbf u,\mathbf v\rangle=\lambda\langle\mathbf u,\mathbf v\rangle.$$

(The ruler conjugates the first list, so $\overline\lambda$ comes out as $\lambda$.) If $\mu$ and $\lambda$ are different, both ends can only agree if $\langle\mathbf u,\mathbf v\rangle=0$. This is the right angle.

Professor Abel called this the **spectral theorem**. The list of the eigenvalues of a machine is its spectrum.

::: {.verse}
**What the Tea Said**

| Two lines that are kept, and you think you are done?
|     Look down, there's a ring in the tea.
| You gave them a push, and the square of it's one,
|     But the squares of the pieces make three.
|
| But stand them up square, and you'll find that the sum
|     Of the squares of the pieces is fair:
| It's the square of the push, and not more by a crumb,
|     And the tea doesn't tremble a hair.
:::

## Split, stretch, add

What is a good set-up good for? The turner took down a marked casting with real numbers only:

$$M=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

It has the same rods as the first one. The push $(1,1)$ becomes $(3,3)$, and $(1,-1)$ stays. So its numbers are $3$ and $1$. To find the answer to $(3,1)$ one splits it, stretches each piece by its own number, and adds:

$$(3,1)=(2,2)+(1,-1)\ \longrightarrow\ 3\cdot(2,2)+1\cdot(1,-1)=(7,5).$$

![Figure 4. The push (3, 1) is split into (2, 2) and (1, −1). The first piece becomes three times as long, the second stays, and the sum is (7, 5).](figs/04-en.svg)

"Pretty slow," said Oliver. "With the plate I am done in one line."

"And ten beats of it?" asked Alice.

One beat is one use of the machine. Oliver multiplied plates until the bench was white with chalk. Alice used the pieces. The machine can never mix them, because each stays on its own line. So ten beats make the first piece $3^{10}=59\,049$ times as long and leave the second as it is:

$$59\,049\cdot(2,2)+(1,-1)=(118\,099,\ 118\,097).$$

And because one only has to change the numbers, one can see from them what kind of machine it is. The partner has the same rods and the conjugate numbers. So a normal machine is self-adjoint if each number is equal to its conjugate, that is, if all are real. The other kinds of the last tale have their own places too.

| The normal machine is | if all its numbers lie | because | Example |
|---|---|---|---|
| self-adjoint | on the real line | $\overline\lambda=\lambda$ | $M$ with $3$ and $1$ |
| skew | on the imaginary line, through $0$ and $i$ | $\overline\lambda=-\lambda$ | $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$ with $2i$ and $-2i$ |
| unitary | on the circle with radius $1$ | $\overline\lambda\,\lambda=1$ | quarter turn with $i$ and $-i$ |

($\lambda$ stands for any of the eigenvalues.) The first casting has the numbers $2+i$ and $2-i$. They lie on none of these three, and the casting is normal all the same.

![Figure 5. The plane of the complex numbers with the eigenvalues of four normal machines. A cross in the free part belongs to a machine of none of the three kinds.](figs/05-en.svg)

## The road so far

![Figure 6. Why the mark is a promise.](figs/06-en.svg)

Oliver put his shoes on the stove. The turner poured himself a new mug, and behind the line in his book he wrote the name of the theorem, since the space was still free.

Then he took the next marked casting from the shelf. It had three dials, and they were of the old kind, on which only ordinary numbers can be seen. He looked for three kept lines and found one. The machine had the mark. The tea was flat. Where were the other two?

## The mathematical secret

> **The spectral theorem, complex:** let $T$ be an operator on a complex inner product space of finite dimension. $T$ is normal if and only if there is an orthonormal basis of eigenvectors of $T$. For matrices: $A^{*}A=AA^{*}$ if and only if $A=UDU^{*}$ with $U$ unitary and $D$ diagonal.
>
> **Different numbers, right angles:** eigenvectors of a normal operator for different eigenvalues are orthogonal.
>
> **Spectral decomposition:** $T=\lambda_1P_1+\dots+\lambda_mP_m$, where $\lambda_1,\dots,\lambda_m$ are the different eigenvalues and $P_k$ is the orthogonal projection onto the eigenspace of $\lambda_k$. Then $p(T)=p(\lambda_1)P_1+\dots+p(\lambda_m)P_m$ for each polynomial $p$.
>
> **Averages:** if $T$ is normal and $\|\mathbf v\|=1$, then $\langle\mathbf v,T\mathbf v\rangle=\sum_k|c_k|^2\lambda_k$ with $\sum_k|c_k|^2=1$, where the $c_k$ are the pieces of $\mathbf v$ on an orthonormal basis of eigenvectors.
>
> **Real case:** a real matrix has an orthonormal basis of real eigenvectors if and only if it is symmetric.

How to read the signs: the columns of $U$ are the rods, and $D$ has the eigenvalues on its diagonal. The projection $P_k$ takes from a vector its piece in the $k$-th eigenspace. For $M$ the two projections have the plates

$$P_1=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad P_2=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad M=3P_1+1P_2.$$

They send $(3,1)$ to its pieces $(2,2)$ and $(1,-1)$. The squared lengths of the pieces are $8$ and $2$, together $10$. For the push $\frac1{\sqrt{10}}(3,1)$ of length $1$ the average is therefore $\frac8{10}\cdot3+\frac2{10}\cdot1=2.6$, between the two eigenvalues. Over the real numbers the theorem is false as it stands: the quarter turn is normal and has no real eigenvector. For the symmetric matrices, which are the real self-adjoint ones, all eigenvalues are real, and then real rods are enough (A1, Chapter 12).

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two kept lines are not enough | Half a mug of tea on Oliver's shoes | Ask for the right angle too |
| Pythagoras for pieces | A push of 1 that became 3 | See why skew rods wobble |
| Empty corner | The first column and the first row have equal lengths | The reason of the spectral theorem |
| Split, stretch, add | (3, 1) becomes (7, 5) | Powers without multiplying plates |
| Where the numbers lie | A line, a line, a circle | Know the kind of a normal machine |

## Think about it

1. Find two rods for $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ and the two numbers. Are the rods at a right angle?
2. A machine has kept lines at right angles with the numbers $3$ and $1$. Let it run for five beats and then subtract the first push from the result. Which numbers does this combined machine have?
3. A gauge shows $\langle\mathbf v,T\mathbf v\rangle$ for pushes of length $1$. For $M$ it never shows more than $3$. For $W$, with the eigenvalues $1$ and $2$, take $\mathbf v=\frac1{\sqrt5}(1,2)$. What does it show, and why can this happen?

::: {.answers}
**Answers.** 1. The push $(1,i)$ has the answer $(i,-1)=i\cdot(1,i)$, and $(1,-i)$ comes back multiplied by $-i$. The ruler conjugates the first list, so it gives $1\cdot1+(-i)(-i)=1-1=0$, a right angle. Both have the length $\sqrt2$, so one divides them by $\sqrt2$. 2. The pieces are multiplied by $3^5-1=242$ and by $1^5-1=0$. 3. $W(1,2)=(3,4)$, and $\frac15(1\cdot3+2\cdot4)=\frac{11}5=2.2$. This is more than $2$. For a normal machine the reading is an average of the eigenvalues, because the squares of the pieces add up to $1$. On skew rods the pieces do not do this.
:::

## History notes

**A small circle in the right place.** A bolt that comes from the forge must be centred before it is turned, that is, one must find its axis at both ends. James Nasmyth, the engineer who also built steam hammers, wrote in his autobiography that this was done "by trial and frequent error" and was "a most tedious process". In 1836 he built a small tool for it. The bolt lies in two V-shaped supports and is slowly turned against a steel point, and the point scratches a small circle round the true centre. "Any boy" could now find it, he wrote. The axis is the line that the turning bolt keeps, and the next tale looks for one.

*Source: James Nasmyth, "James Nasmyth, Engineer: An Autobiography", list of inventions, entry of 1836. Project Gutenberg, text 476.*
