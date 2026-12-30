---
title: The Machine That Would Not Go through the Door
form: 2
---

The sparrows were the first to notice that the new machine was not coming in. It stood in front of the red brick shed like a cow that has changed its mind. Edmund measured the door twice, and it was the same width both times. Then he measured the machine. It had sixteen windows, four rows of four.

He had ordered it for two of his shops. One is in the upper village, on the mountain, where there are bees and goats. The other is in the lower village, by the river. From the numbers of parcels it works out what must be fetched from the stores.

| | Upper village, small parcels | Upper village, large parcels | Lower village, small parcels | Lower village, large parcels |
|---|---:|---:|---:|---:|
| Honey | 2 | 1 | 1 | 0 |
| Cheese | 1 | 1 | 2 | 1 |
| Tea | 0 | 0 | 1 | 1 |
| Sugar | 0 | 0 | 1 | 2 |

"One could cut it," said Oliver, and all of them looked at him, and then at Edmund's saw. Can you cut a matrix into pieces, use the pieces one by one, and still get what the whole one would have given?

## The first cut

Edmund cut once downwards, between the villages, and once across, between the cheese and the tea. Four pieces lay on the grass. Each was a machine with four windows, and that size goes through any door.

$$M=\begin{pmatrix}A&B\\0&D\end{pmatrix}\qquad A=\begin{pmatrix}2&1\\1&1\end{pmatrix}\quad B=\begin{pmatrix}1&0\\2&1\end{pmatrix}\quad D=\begin{pmatrix}1&1\\1&2\end{pmatrix}$$

The pieces are called **blocks**, and a matrix that is written in this way is a **block matrix**. The large 0 stands for a whole block of zeros. No number has changed, and none has moved. We only look at the table from further away, so that four numbers look like one.

![Figure 1. Two cuts make four blocks. Rows are goods, columns are parcels.](figs/01-en.svg)

::: {.verse}
**The Machine in the Door**

| The machine was too wide, and the door was too small.
| "Then make the door wider," said someone. "The wall?"
| "Then make the thing thinner." "It's made out of oak."
| "Then leave it outside." And then nobody spoke,
|
| Till Edmund came by with a saw and a rule,
| A pencil, a sandwich, a three-legged stool.
| He measured it once, and he measured once more,
| And in it went, piece after piece, through the door.
:::

## Why the pieces are enough

The first order came: 3 small and 1 large parcel for the upper village, 2 small and 4 large ones for the lower village. The large machine would have worked out the honey in one line:

$$2\cdot3+1\cdot1+1\cdot2+0\cdot4=9$$

Now look at this sum with the cut in mind. The first two terms use only the block $A$ and the upper village. They make 7. The last two terms use only the block $B$ and the lower village. They make 2. A sum may be done in two parts, and blocks rest on nothing more than this. The two small machines work separately, and in the end somebody adds:

$$\begin{pmatrix}9\\12\end{pmatrix}=A\begin{pmatrix}3\\1\end{pmatrix}+B\begin{pmatrix}2\\4\end{pmatrix}=\begin{pmatrix}7\\4\end{pmatrix}+\begin{pmatrix}2\\8\end{pmatrix}$$

If we call the two halves of the order $\mathbf x$ and $\mathbf y$, this is $A\mathbf x+B\mathbf y$. For tea and sugar there is the same rule with the lower blocks, $0$ and $D$. They give 6 and 10.

![Figure 2. The sum for the honey, cut in two. Each part belongs to one block.](figs/02-en.svg)

Oliver had helped too. He had cut the order slip while the others were busy with the saw, and he had cut it after the first number. One piece of paper had the 3 on it, and the other one had 1, 2 and 4. He held the first piece to the slot of $A$. The machine $A$ waited. It has two columns, so it wants two numbers, and it stood there humming until Alice glued the paper together again and cut it in the middle.

So this is the rule, and it is the only one: **the columns of the machine and the rows of what goes in must be cut in the same places.** Where you cut the rows of the machine does not matter for this. That cut only decides how the answer is cut.

![Figure 3. On the left the paper is cut after the first number, and the pieces do not fit. On the right the cuts match.](figs/03-en.svg)

If the cuts match, you may treat blocks as if they were numbers. Two block matrices are multiplied row by column, as we are used to:

$$\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}P&Q\\R&S\end{pmatrix}=\begin{pmatrix}AP+BR&AQ+BS\\CP+DR&CQ+DS\end{pmatrix}$$

In one respect blocks are not like numbers. They are matrices, so their order counts. It must be $AP$ and never $PA$.

## The piece that weighed nothing

Three of the pieces were in the shed. Oliver carried in the fourth one with great care and had already put it down when he noticed that he could have carried it on one finger. All its windows showed 0. He thought that Edmund had been cheated.

But what does this block say? Its rows are tea and sugar, its columns are the parcels of the upper village. No parcel for the upper village has tea or sugar in it, because the people up there drink milk with honey. A **zero block** means that one group has no influence on another one. However many parcels they order on the mountain, the store of tea does not notice.

![Figure 4. Who has an influence on what. From the upper village to tea and sugar there is no arrow, and that is the zero block.](figs/04-en.svg)

Nobody needs to work with a zero block. One must only remember where it was. So it was put out into the garden, and the sparrows moved in.

In winter it gets better still. The road over the mountain is closed, and the parcels for the lower village are packed without honey and cheese. Then $B$ is zero too. Only $A$ and $D$ are left, one on each side of the mountain, and each village can do its sums without waiting for the other one. This form is called **block diagonal**. One large problem has become two small ones.

| Form | What it says | What you can do |
|---|---|---|
| $\begin{pmatrix}A&0\\0&D\end{pmatrix}$ block diagonal | The groups have nothing to do with each other | Solve two small problems at the same time |
| $\begin{pmatrix}A&B\\0&D\end{pmatrix}$ block triangular | The influence goes one way only | Solve the lower part first, then the upper part |
| $\begin{pmatrix}A&B\\C&D\end{pmatrix}$ no zero block | Each group has an influence on the other | Multiply by blocks, but you cannot separate the groups |

## The way back begins at the bottom

One evening the two shops had lost their order slips. They only knew what had been taken from the stores: 9 honey, 12 cheese, 6 tea, 10 sugar. How many parcels had it been? That is four equations with four unknown numbers. But the lower two contain only the parcels of the lower village, so Alice began there and used the inverse of the small machine $D$:

$$\begin{pmatrix}2&-1\\-1&1\end{pmatrix}\begin{pmatrix}6\\10\end{pmatrix}=\begin{pmatrix}2\\4\end{pmatrix}$$

So 2 small and 4 large ones went to the lower village. These parcels had used 2 honey and 8 cheese, as we know from $B$. She took them away from the 9 and the 12, and 7 and 4 were left for the upper village. The inverse of $A$ makes 3 and 1 from them. That was the order of the first day.

![Figure 5. First the lower village, then take its honey and cheese away, then the upper village.](figs/05-en.svg)

Oliver wanted to build this way back as one machine. He took the inverse of each block and put it where the block had been. For $A$ and $D$ that was right. For $B$ it was wrong. His machine said that 3 small and 13 large parcels had gone up the mountain, and the goats could not have eaten so many. $B$ is not there to be undone by itself. What must be undone is the amount that the lower village has taken from the upper store, and on this way one first goes back through $D$, then through $B$, then takes away, and then goes back through $A$:

$$M^{-1}=\begin{pmatrix}A^{-1}&-A^{-1}BD^{-1}\\0&D^{-1}\end{pmatrix}$$

Read the corner from the right, and you find Alice's steps in it. With the numbers of that evening, $D^{-1}$ makes 2 and 4 from the 6 and the 10, $B$ makes 2 and 8 from these, and $A^{-1}$ makes $-6$ and 14. From the 9 and the 12, $A^{-1}$ alone makes $-3$ and 15. Take away what the corner found, and there remain $-3+6=3$ and $15-14=1$, as before. The formula works if the square blocks $A$ and $D$ have an inverse, and only then. The block $B$ may be anything, it does not even need to be square.

## Oliver and the cellar stairs

Blocks also help where nothing is zero. A computer keeps its many numbers in a large memory that is slow, and only a few of them in a small one that is fast. We can try this at home. The large memory is the cellar. The small one is the kitchen table. Between them are the stairs, and on the stairs is Oliver with a tray that holds 16 numbers.

Two tables with 8 rows and 8 columns are to be multiplied. If you work row by row, each row of the first table needs the *whole* second table, which is 64 numbers or four trays. There is no room to keep them on the kitchen table, so the next row needs them again. That makes $8\cdot4=32$ trips for the second table alone. Now cut both tables into tiles of $4\times4$. A tile is just one tray. The rule for blocks gives 8 products of tiles, and each of them needs one tile of the second table. That makes 8 trips.

![Figure 6. The same product, once by rows and once by tiles. The number of multiplications is the same. The number of trips is not.](figs/06-en.svg)

Each time there were $8\cdot8\cdot8=512$ multiplications. Oliver, who had expected fewer sums, was at first disappointed, and then he sat down, because for that there was time now. Programs that multiply large matrices work with tiles for this reason.

## The road so far

![Figure 7. From the first cut to the tiles.](figs/07-en.svg)

A matrix may be cut, and nothing is lost, if the cuts match and the order stays. The pieces are easier to carry. More than that, they show what depends on what.

::: {.verse}
**Oliver and the Tray**

| The numbers lived down in the cellar, in rows,
| And Oliver carried them up on his toes.
| For each single row he went down for the lot,
| And thirty-two times was the number he got.
|
| Then Alice cut both of the tables in squares,
| And eight was the number of times on the stairs.
| The sums were the same, to the last little bit.
| The difference was only how long he could sit.
:::

The machine now stood in the shed, in three pieces, and Edmund was so pleased that he told everybody about it. On the next morning a hundred orders lay on the mat. They were all for the same machine, and only the numbers at the end were different. Must one really begin again from the beginning a hundred times?

## The mathematical secret

> If the rows and columns of a matrix are cut into groups, it becomes a **block matrix**. Its blocks are smaller matrices.
>
> **Product:** if the columns of the first matrix are cut in the same places as the rows of the second one, blocks are multiplied like numbers, row by column, and the order of the factors stays:
>
> $$\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}\mathbf x\\\mathbf y\end{pmatrix}=\begin{pmatrix}A\mathbf x+B\mathbf y\\C\mathbf x+D\mathbf y\end{pmatrix}$$
>
> **Block triangular:** if $C=0$ and $A$ and $D$ are square and invertible, solve $D\mathbf y=\mathbf g$ first and then $A\mathbf x=\mathbf f-B\mathbf y$. The inverse is
>
> $$\begin{pmatrix}A&B\\0&D\end{pmatrix}^{-1}=\begin{pmatrix}A^{-1}&-A^{-1}BD^{-1}\\0&D^{-1}\end{pmatrix}$$
>
> **Block diagonal:** if $B=0$ too, both parts are separate problems.

Capital letters are blocks here. The letters $\mathbf x$ and $\mathbf y$ are the two parts of what goes in, and $\mathbf f$ and $\mathbf g$ are the upper and the lower part of what comes out. The 0 is a block of zeros.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Block | A piece that fits through the door | Look at a large matrix from further away |
| Cuts that match | A pair of numbers for a machine with two columns | Multiply by blocks |
| $A\mathbf x+B\mathbf y$ | Two small machines work, and somebody adds | Do a sum in parts |
| Zero block | No arrow from the mountain to the tea | See what has no influence |
| Block diagonal | The road is closed in winter | Two small problems at the same time |
| Block triangular | First the lower village, then the upper one | Solve from the end |
| Tiles | One tile is one tray | Fewer trips to a slow memory |

## Think about it

1. Cut $\begin{pmatrix}1&2&0\\3&4&0\\0&0&5\end{pmatrix}$ so that it is block diagonal, and find the inverse.
2. A matrix has 4 columns, and they are cut into 1 and 3. How must the rows of the second matrix be cut? What about its columns?
3. Work out $\begin{pmatrix}I&B\\0&I\end{pmatrix}^2$ with blocks. Which tool from Edmund's cigar box does this remind you of?

::: {.answers}
**Answers.** 1. Cut after the second row and the second column. The blocks are $\begin{pmatrix}1&2\\3&4\end{pmatrix}$ and $5$, and each has its own inverse: $\begin{pmatrix}-2&1\\\frac32&-\frac12\end{pmatrix}$ and $\frac15$. The rest is zeros. 2. The rows also into 1 and 3. The columns may be cut as you like, or not at all. 3. $\begin{pmatrix}I&2B\\0&I\end{pmatrix}$. It is like the third tool, which adds a multiple of one row to another: used twice, it adds twice as much. Here the multiple is a whole block.
:::

## History notes

**Sixty-four thousand people who count.** In 1922 Lewis Fry Richardson imagined a factory for the weather. It is a hall like a theatre, with a map of the globe on its walls. In it sit 64,000 people, and each group works out the weather for its own piece of the map. On a tall pillar stands the man in charge. He turns a beam of rosy light on a region that is ahead of the rest, and a beam of blue light on those who are behind. This is a calculation in blocks, long before there was a computer that could do it.

**Fewer trips.** The LAPACK Users' Guide has a table of measured speeds. On one computer of its time, with matrices of order 1000, the product of a matrix and a vector ran at 210 million steps in a second. The product of two matrices, where blocks can be used, ran at 555 million. The limit, says the guide, is how fast numbers move between the levels of the memory. Oliver could have told them.

*Source: L. F. Richardson, Weather Prediction by Numerical Process, 1922, pp. 219 and 220. LAPACK Users' Guide, "The BLAS as the Key to Portability", Table 3.1.*
