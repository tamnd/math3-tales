---
title: Clear the Cross Terms
form: 2
quote: "Only the last corner is left. I shall come by next week and finish it."
by: "A floor layer, in the year before the house was sold"
---

"A hump I can lay," said the floor layer. "A dent I can lay. But what in the world is *that*?" She held the order at arm's length, and her thumb lay on a number in the middle.

A machine with a crooked foot was to be set up, and the floor under it had to be crooked too. At the place $(x,y)$ its height in centimetres was to be

$$x^2+4xy+y^2.$$

The floor layer builds such floors from sheets of tin. The bender at the end of the yard makes them, but his machine is old. It bends a sheet in one direction only, like a roof tile, so that a pencil can still lie flat in the gutter. And the floor of this order curves up along one line and down along another.

![Figure 1. The ordered floor. The marks stand at (1, 1), where the floor is high, and at (1, -1), where it is low.](figs/01-en.svg)

Oliver had an answer at once. One sheet for $x^2$, one sheet for $y^2$, lay one on the other, and the heights add. What about $4xy$? "It is only the bit in the middle," he said. "Nobody looks there."

Alice looked there. She had the order in one hand and a folding rule in the other.

| Place | Oliver's floor | The order |
|---|---:|---:|
| (1, 0) | 1 | 1 |
| (0, 1) | 1 | 1 |
| (1, 1) | 2 | 6 |
| (1, -1) | 2 | -2 |

On the two rods Oliver was right to the millimetre, and between them he was wrong everywhere. A **cross term** such as $4xy$ is asleep as long as you walk along a rod. It wakes up as soon as both numbers are at work.

## A square with a debt

What can the bender make? One sheet with one gutter has a height such as $x^2$ or $y^2$, but also $(x+2y)^2$. Along the line $x+2y=0$ this one is flat, and that is where the pencil lies. So each sheet is a number times the square of one gauge. Alice opened a bracket:

$$(x+2y)^2=x^2+4xy+4y^2.$$

There it was, the bit in the middle! But too much of $y^2$ had come with it, four pieces where the order wanted one. So three have to go back:

$$x^2+4xy+y^2=(x+2y)^2-3y^2.$$

![Figure 2. A square with the side x + 2y. The order has the coloured pieces. Three pieces y² are borrowed, and they must be paid back.](figs/02-en.svg)

This is called **completing the square**. Take all terms with $x$, make them the beginning of one square, and see what is left. What is left has no $x$ any more.

At $(1,1)$ the two sheets give $9-3=6$, and at $(1,-1)$ they give $1-3=-2$. Two sheets are enough, the first bent up and the second bent down.

![Figure 3. One sheet that is bent up and one that is bent down. Their heights add up to the floor.](figs/03-en.svg)

## Which rods are these?

The meter of the last tale can show the height. Its plate is $\begin{pmatrix}1&2\\2&1\end{pmatrix}$, and if you push the same arrow under both feet, it reads $x^2+4xy+y^2$. The plate has the $2$ twice, and together they make the $4$. Now the plate depends on the rods. Which rods clear the $2$?

Each sheet has its gauge, $x+2y$ or $y$, and each new rod should read $1$ on its own gauge and $0$ on the other. For the first rod $x+2y=1$ and $y=0$, so it is $\mathbf r_1=(1,0)$. For the second $x+2y=0$ and $y=1$, so it is $\mathbf r_2=(-2,1)$, and it lies in the gutter of the first sheet. Alice put them under her feet, two at a time:

$$B(\mathbf r_1,\mathbf r_2)=1\cdot(-2)+2\cdot1=0,\qquad B(\mathbf r_2,\mathbf r_2)=4-8+1=-3.$$

The rod $\mathbf r_1$ is an old friend and still reads $1$ with itself. So the new plate is $\begin{pmatrix}1&0\\0&-3\end{pmatrix}$. Nothing stands beside the diagonal, and on it are the numbers of the two sheets.

Two vectors with $B(\mathbf u,\mathbf v)=0$ are called **orthogonal for the form**, and a basis in which any two are so is an **orthogonal basis** for it. Oliver held a set square against the drawing and protested. Between $(1,0)$ and $(-2,1)$ there is an angle of about $153$ degrees! But who says that the set square is the judge here? It belongs to one meter, the dot product. Another meter has other pairs that read $0$.

![Figure 4. The rods (1, 0) and (-2, 1) do not look perpendicular. For this meter they are, because the dial shows 0.](figs/04-en.svg)

## When there is nothing to begin with

The next line of the order said $4xy$, and that was all. No $x^2$, no $y^2$, so no square to complete. The floor layer sat down on her bucket.

Alice took a walk on the paper instead. Along each rod the height stays $0$. But along the diagonal, where $y=x$, it is $4x^2$, and there is a square after all. If the rods have no square, a sum of two rods can have one. So she took the two diagonals $(1,1)$ and $(1,-1)$. With themselves they read $4$ and $-4$, and with each other $0$.

On the order for the bender stand other numbers. In the new rods the arrow $(x,y)$ has the numbers $\frac{x+y}2$ and $\frac{x-y}2$. Each half is squared, which makes a quarter, and that uses up the $4$:

$$4xy=4\Bigl(\frac{x+y}2\Bigr)^2-4\Bigl(\frac{x-y}2\Bigr)^2=(x+y)^2-(x-y)^2.$$

## Can one get stuck?

With more rods there are more cross terms, and somebody might fear that clearing one brings back another. Let us look at the method once without its squares. We have a symmetric form $B$, and the space has finite dimension.

First we need an arrow $\mathbf v$ that does not read $0$ with itself. Is there always one? Two arrows and their sum are tied together:

$$B(\mathbf u+\mathbf v,\mathbf u+\mathbf v)=B(\mathbf u,\mathbf u)+2B(\mathbf u,\mathbf v)+B(\mathbf v,\mathbf v).$$

If every arrow read $0$ with itself, then $2B(\mathbf u,\mathbf v)=0$ for all pairs. Then the plate is full of zeros already, and we can go home. That was the walk along the diagonal.

Then every other arrow $\mathbf w$ is made orthogonal to $\mathbf v$. As in Chapter 8, we take away just so much of $\mathbf v$ that the reading with $\mathbf v$ becomes $0$:

$$\mathbf w'=\mathbf w-\frac{B(\mathbf v,\mathbf w)}{B(\mathbf v,\mathbf v)}\,\mathbf v.$$

For our floor, $\mathbf v=(1,0)$ and $\mathbf w=(0,1)$ read $2$ with each other and $\mathbf v$ reads $1$ with itself. So $\mathbf w'=(0,1)-2(1,0)=(-2,1)$, the rod from before. The arrows that are orthogonal to $\mathbf v$ obey one equation, so they make a subspace of one dimension less. Whatever we do inside it, $\mathbf v$ keeps its zeros. We go on there with the same meter, and after at most $n$ rounds nothing is left to do.

Somewhere we divided by $2$. On the clock with two hours, where $1+1=0$, this cannot be done. There the form $u_1v_2+u_2v_1$ reads $0$ for each arrow with itself, but $1$ for $(1,0)$ and $(0,1)$. No rods clear it. And if a form is not symmetric, no rods help either: a plate with zeros beside its diagonal is symmetric, and we saw that symmetry does not depend on rods.

## The same with a pencil

On the plate one can do all this without any letters. Subtract multiples of the first row, so that its column becomes empty, and do the same to the columns. That is $P^{\mathsf T}AP$ step by step, for a matrix on the right changes the columns and one on the left the rows. For three variables take

$$x^2+4y^2+6z^2+4xy+6xz+10yz.$$

![Figure 5. A plate with three rows. Rows 2 and 3 lose twice and three times row 1, and the columns do the same. Then row 3 clears row 2, which loses a third of it, and column 2 does the same.](figs/05-en.svg)

The first square is $(x+2y+3z)^2$. It has $4y^2$, $9z^2$ and $12yz$ in it, and the order wants $4y^2$, $6z^2$ and $10yz$. So what is left is $-3z^2-2yz$, without a $y^2$. But there is a $z^2$, and one begins with that:

$$-3z^2-2yz=-3\bigl(z+\tfrac13y\bigr)^2+\tfrac13y^2.$$

Altogether the floor is

$$(x+2y+3z)^2-3\bigl(z+\tfrac13y\bigr)^2+\tfrac13y^2.$$

People who measure land and people who calculate bridges have huge symmetric plates, with thousands of rows. They clear them in this way, only with more care about the order of the rows. Because both sides of the diagonal always agree, half of the plate and about half of the work are enough.

::: {.verse}
**The Bit in the Middle**

| The middle term is neither flat
| Nor bent one way, and that is that.
| So find a square that takes it in,
| And pay the rest in other tin.
|
| If not a single square is there,
| Walk x plus y, and you've a square.
| Two sheets will do, and in between
| No middle term is to be seen.
:::

| Trouble | Example | What to do |
|---|---|---|
| A square is there | $x^2+4xy+y^2$ | Complete it |
| No square, but a cross term | $4xy$ | Begin with $x+y$ and $x-y$ |
| Not symmetric | $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ | No rods clear it |
| $1+1=0$ | $u_1v_2+u_2v_1$ | No rods clear it |

## The road so far

![Figure 6. From a floor with a cross term to rods without one.](figs/06-en.svg)

The floor was laid in the evening, and a pencil lay in each gutter. Oliver walked across it with a full cup of tea to show that nobody would notice the middle. The floor layer mopped up behind him.

The next customer wanted only a nail. On his floor the height at $(x,y)$ is $x^2+y^2$, without any cross terms, and the nail should stand where the height is exactly $3$. But his folding rule knows only whole numbers and fractions. Which place should the floor layer mark?

## The mathematical secret

> **Orthogonal basis for a form:** let $B$ be a symmetric bilinear form on a space $V$ of finite dimension $n$ over a field in which $1+1\neq0$. Then $V$ has a basis $\mathbf r_1,\dots,\mathbf r_n$ with $B(\mathbf r_i,\mathbf r_j)=0$ for all $i\neq j$.
>
> **For matrices:** for each symmetric matrix $A$ over such a field there is an invertible $P$ such that $P^{\mathsf T}AP$ is diagonal.
>
> **For squares:** $B(\mathbf v,\mathbf v)=d_1y_1^2+\dots+d_ny_n^2$, where $d_i=B(\mathbf r_i,\mathbf r_i)$ and $y_i$ are the coordinates of $\mathbf v$ in this basis.

The theorem says "a basis", not "the basis". You had a choice at the first arrow, and a different choice can give different numbers $d_i$. It does not speak of eigenvalues either. Fractions are enough here, while the eigenvalues of a plate with whole numbers often need roots.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cross term | Asleep on the rods, awake between them | See why two readings on the rods are not enough |
| Complete the square | A square with borrowed corners | Remove all cross terms of one variable |
| $4xy$ | The walk along the diagonal | Make a square where there is none |
| Orthogonal for $B$ | The dial shows $0$, whatever the set square says | Choose rods for the meter at hand |
| Rows and columns together | Two sweeps with one broom | Clear a plate without letters |

## Think about it

1. Clear the cross term of $x^2+6xy+5y^2$. Which two sheets do you order?
2. For which numbers $c$ is one single sheet enough for $x^2+cxy+4y^2$, and in which direction does the pencil lie then?
3. Oliver clears $x^2+4xy+y^2$ and begins with $y$. What does he get, and which second rod belongs to it?

::: {.answers}
**Answers.** 1. $(x+3y)^2-4y^2$, one sheet bent up and one bent down. 2. The square is $(x+\tfrac c2y)^2$, and it brings $\tfrac{c^2}4y^2$ with it. So $\tfrac{c^2}4$ must be $4$. For $c=4$ the sheet is $(x+2y)^2$, and the pencil lies along $(-2,1)$. For $c=-4$ it is $(x-2y)^2$, and the pencil lies along $(2,1)$. 3. He gets $(y+2x)^2-3x^2$. His first rod is $(0,1)$, his second one is $(1,-2)$, and the readings are again $1$ and $-3$.
:::

## History notes

**Four strips of paper.** Al-Khwarizmi worked in Baghdad at the House of Wisdom, and he dedicated a book on calculation to the caliph al-Mamun. From a word in its title, al-jabr, we have "algebra". One of its problems says: a square and ten of its roots make 39. He draws the square and puts a strip on each of its four sides, $2\tfrac12$ wide. The figure now has the area 39, but four corners are missing, each $6\tfrac14$ in area and together 25. The full square has $64$, so its side is $8$, and the unknown side is $8-5=3$. This is the square with a debt, drawn more than a thousand years before our floor.

*Source: J. J. O'Connor and E. F. Robertson, "Abu Ja'far Muhammad ibn Musa Al-Khwarizmi", MacTutor.*

**Published by a colleague.** André-Louis Cholesky was a French officer who surveyed land, in Crete and in North Africa among other places. Surveying gives many equations with a symmetric plate, and he found a way to solve them that uses the symmetry. He died of his wounds on 31 August 1918, ten weeks before the end of the war, and he had not published his method. His fellow officer Benoit did it for him in 1924, and it got little attention for twenty years. Today a step in many programs for equations has the name Cholesky. It is our clearing of rows and columns, for plates on which each of the squares gets a plus.

*Source: J. J. O'Connor and E. F. Robertson, "André-Louis Cholesky", MacTutor.*
