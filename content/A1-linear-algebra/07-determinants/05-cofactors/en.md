---
title: The Castle in Small Pieces
form: 2
quote: "Dear Sir, at ten you ordered forty-two sacks of feathers for your tower, and at noon thirty. Is the tower unwell?"
by: "The feather merchant, by return of post"
---

Nine owners had lived in the castle, and each of them had felt that it lacked one room. So there were rooms on top of rooms, a staircase that ended in a cupboard, and a tower that leaned over the lake because its builder had liked the view. The tenth owner wanted no more rooms. He could not bear echoes, and he had decided to fill the tower with feathers.

Feathers are sold in sacks of one cubic metre. The surveyor had measured the three edges that begin at the foot of the tower, and he had written them as rows:

$$A=\begin{pmatrix}2&0&1\\3&4&0\\1&2&5\end{pmatrix}$$

He knew by heart how to do this for a field, where $ad-bc$ is enough. Can one find a large determinant when one only knows how to do small ones?

![Figure 1. The leaning tower and its three edges.](figs/01-en.svg)

## Who sits in the first chair

The long formula of tale 7.4 has six products for this matrix. Each product takes one number from every row and every column, like guests who share the chairs. Alice sorted the six by the choice of the first row.

Suppose that row 1 takes the number in column 1, which is $2$. Then column 1 is used up. The rows 2 and 3 have only the columns 2 and 3 left. They can do it in two ways, and the two products are $2\times4\times5$ and $-2\times0\times2$. Take the $2$ out of both, and $4\times5-0\times2$ is left. That is a determinant again, but a smaller one, with four numbers. We find these four numbers if we cross out row 1 and column 1.

![Figure 2. The first row has three choices. Cross out the row and the column of the chosen number, and four numbers are left.](figs/02-en.svg)

The determinant of what is left after row $i$ and column $j$ are crossed out is called the **minor** $M_{ij}$. For the first row we need three of them:

$$M_{11}=4\times5-0\times2=20,\quad M_{12}=3\times5-0\times1=15,\quad M_{13}=3\times2-4\times1=2$$

Then every minor is multiplied by its own number, and the three results are put together. In the middle there is a minus, and we shall come to it soon.

$$\det A=2\times20-0\times15+1\times2=42$$

The tower needs $42$ sacks of feathers. The number $0$ was a pleasure. It wipes out its whole minor, so nobody had to calculate the $15$.

One can also see these pieces with one's own eyes. The first edge $(2,0,1)$ goes $2$ to the east and $1$ up. So the tower may be broken into two towers with the same second and third edge. One has the first edge $(2,0,0)$ and the other has $(0,0,1)$. In the first one, the other two edges can be pushed along the east until they do not go east at all. The base is then a field in the plane of north and up, with the edges $(4,0)$ and $(2,5)$, and its area is the minor $20$. Two steps to the east make a volume of $40$ out of it. The other tower has the volume $2$. It looks nearly as large in the picture, but it is as flat as a door.

![Figure 3. The tower is as large as two simpler towers together.](figs/03-en.svg)

## The other side of the tower

The owner liked the number, but he was a careful man, and he asked for it a second time from another side. Oliver took this over. Rows and columns have the same rights, so he went down the first column with the numbers $2$, $3$ and $1$. The $2$ had the minor $20$, as before. For the $3$ he crossed out row 2 and column 1, and for the $1$ he crossed out row 3 and column 1:

$$M_{21}=0\times5-1\times2=-2,\quad M_{31}=0\times0-1\times4=-4$$

He multiplied, he added up everything, and he got

$$2\times20+3\times(-2)+1\times(-4)=30$$

Since breakfast the tower had lost twelve cubic metres. The owner ran out to look for them in the lake.

::: {.verse}
**The Tower That Shrank**

| "At ten this tower held forty-two.
|     It's noon, and thirty's all!"
| The owner looked it through and through
|     And measured every wall.
|
| "Perhaps it shrinks when it is warm."
|     "Perhaps it caught a cold."
| "Perhaps we had a thunderstorm."
|     "All towers shrink when old."
|
| But Alice found it, on her knees,
|     Beside the second line:
| "There was a square of black in these,
|     And Oliver lost the sign."
:::

The tower was as large as ever. The mistake lay with the $3$ in row 2, which should have been counted with a minus:

$$2\times20-3\times(-2)+1\times(-4)=40+6-4=42$$

## Why there is a chessboard

A determinant changes its sign when two neighbouring rows or two neighbouring columns change places. The first place of the matrix, row 1 and column 1, keeps its plus. If the chosen number stands in row $i$ and column $j$, we bring it there. Its row goes up past $i-1$ rows, and its column goes left past $j-1$ columns. All other rows and columns keep their order, so the minor is not touched. That is $i+j-2$ changes of sign, and the sign at the end is $(-1)^{i+j}$.

One need not count each time. A step to the next place, right or down, is one more exchange and turns the sign. So the signs lie on the matrix like the colours of a chessboard, with plus in the first corner. White is plus and black is minus.

![Figure 4. The signs of the places. Each step to a neighbour turns the sign.](figs/04-en.svg)

The minor with the sign of its place is called the **cofactor**:

$$C_{ij}=(-1)^{i+j}M_{ij}$$

This sign belongs to the place and not to the number that stands there. On a black square a negative product becomes positive. That happened to Oliver's second summand, and it is the reason why he lost twelve and not six.

![Figure 5. The first column, without the signs of the board and with them.](figs/05-en.svg)

With cofactors, every row and every column tells the same number. A row can always be brought to the top, and columns do what rows do. The owner had all six ways written on his wall.

| Along | Three summands | Sum |
|---|---:|---:|
| row 1 | 40 + 0 + 2 | 42 |
| row 2 | 6 + 36 + 0 | 42 |
| row 3 | −4 + 6 + 40 | 42 |
| column 1 | 40 + 6 − 4 | 42 |
| column 2 | 0 + 36 + 6 | 42 |
| column 3 | 2 + 0 + 40 | 42 |

This way of taking a determinant apart is called the **Laplace expansion**.

## The line with the most zeros

If every line gives the same answer, we may take the one with the least work. Look at a matrix of size 4, with four numbers in each row. Nobody can build a tower in four directions, but the rules of calculation are the same:

$$\begin{pmatrix}2&0&1&0\\3&4&0&0\\1&2&5&0\\7&8&9&3\end{pmatrix}$$

The last column has only one number that is not $0$. It stands in row 4 and column 4, on a white square. So the determinant is $3$ times one minor, and that minor is the old tower: $3\times42=126$. The numbers $7$, $8$ and $9$ never come in.

![Figure 6. Three of the four minors are multiplied by 0. The one that is left is the old tower.](figs/06-en.svg)

If no line has enough zeros, we can make some. A push does not change a determinant, and we may push columns as well as rows. In the matrix of the tower, take twice the last column away from the first. The first column becomes $2-2\times1=0$, $3-2\times0=3$ and $1-2\times5=-9$. So the first row is now $(0,0,1)$, and the rest is one small determinant with the rows $(3,4)$ and $(-9,2)$. It is $3\times2-4\times(-9)=42$. Good calculators do both: first they push, then they cross out.

## Too many rooms

Oliver was already making a plan for size 20. Each step makes the problem smaller, he thought, so the work must become small. But each step also makes more problems. A determinant of size 4 has four minors of size 3. Each of these has three of size 2, so there are twelve, and at the bottom there are $24$ single numbers.

![Figure 7. One determinant of size 4 becomes 4 of size 3, 12 of size 2 and 24 single numbers.](figs/07-en.svg)

At size 20 the plan needs about $6{,}600{,}000{,}000{,}000{,}000{,}000$ steps of calculation, multiplications and additions together. A computer that does a thousand million in a second would work for more than two hundred years. The long formula, written out product by product, took it more than 1,500 years in tale 7.3. The plan is faster, because all the products in one minor share their work. Elimination needs about five thousand steps for the same number. So it depends on the matrix.

| The matrix | Better way | Why |
|---|---|---|
| Size 2 or 3 | Expansion | There are only a few products |
| Many zeros | Expansion along the emptiest line | Whole minors disappear |
| Letters in it | Expansion | Elimination would divide by a letter that may be 0 |
| Large and full of numbers | Elimination | The number of minors grows like $n!$ |

The line about letters matters most later in this book. A letter can ask a question about many matrices at the same time. For which $t$ is this tower flat?

$$\det\begin{pmatrix}t&1&0\\1&t&1\\0&1&t\end{pmatrix}=t\,(t^2-1)-1\,(t-0)=t^3-2t$$

It is flat when $t^3-2t=t\,(t^2-2)=0$. A product is $0$ only if one of its factors is $0$. So $t=0$ or $t^2=2$, and the second means $t=\sqrt2$ or $t=-\sqrt2$. We did not have to try a single number.

## The road so far

![Figure 8. From a large determinant to small ones.](figs/08-en.svg)

In the evening the feathers came, forty-two sacks, and the echo moved into the cellar. Alice had pinned a chessboard to the door of the tower, with a note for the eleventh owner:

::: {.verse}
**How to Take a Castle**

| Look for a line with noughts to spare.
| Take the first number standing there.
| Cross out its row, its column too,
| And measure what is left to you.
| Then multiply. On white you add.
| On black the signs are changed, my lad.
| Go to the next, and do once more
| Exactly what you did before.
| And if the pieces are too tall,
| Take them apart till they are small.
:::

The way home from the castle led through two gates, one close behind the other. A field that went through the first came out six times as large. The second made every field twice as large. Oliver walked through both, and he was already adding. Should he have been?

## The mathematical secret

> **Definition.** Let $A$ be an $n\times n$ matrix with $n\ge2$. The minor $M_{ij}$ is the determinant of the matrix that is left when row $i$ and column $j$ of $A$ are crossed out. The cofactor is $C_{ij}=(-1)^{i+j}M_{ij}$.
>
> **Laplace expansion.** For each row $i$, $\det A=a_{i1}C_{i1}+a_{i2}C_{i2}+\dots+a_{in}C_{in}$. For each column $j$, $\det A=a_{1j}C_{1j}+a_{2j}C_{2j}+\dots+a_{nj}C_{nj}$.
>
> **Cost.** For a full matrix with $n\ge3$, the expansion of every minor down to single numbers needs more than $n!$ multiplications.

The number $a_{ij}$ stands in row $i$ and column $j$, and the first index is always the row. The sign $(-1)^{i+j}$ is plus if $i+j$ is even, and minus if it is odd. So $C_{23}$ has a minus, because $2+3=5$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Minor | Two crossed lines and what they leave | Turn a large determinant into a smaller one |
| Cofactor | The minor on its square of the chessboard | Put each minor in with the correct sign |
| Laplace expansion | Six walls of the tower, each with 42 | Begin with any row or any column |
| A line with zeros | The column with three zeros above the 3 | Save whole minors |
| Making zeros first | A push before the pencil crosses out | Join elimination and expansion |
| Cost | The tree with 24 leaves | Keep the method for small, empty or lettered matrices |

## Think about it

1. A matrix has the rows $(1,2,3)$, $(4,5,6)$ and $(7,8,10)$. Find the minor $M_{23}$ and the cofactor $C_{23}$.
2. A matrix has the rows $(5,0,0)$, $(1,2,3)$ and $(4,0,1)$. Choose a good row and find the determinant.
3. Row 1 of a matrix is $(0,0,7)$. Oliver says that the determinant is $7$ times a minor. Alice asks which size the matrix has before she decides about the sign. Must she?

::: {.answers}
**Answers.** 1. Cross out row 2 and column 3. What is left has the rows $(1,2)$ and $(7,8)$, so $M_{23}=1\times8-2\times7=-6$. The place is black, so $C_{23}=6$. 2. The first row has two zeros. The determinant is $5\times(2\times1-3\times0)=10$. 3. She need not ask. The row has three numbers, so the size is 3. The $7$ stands in row 1 and column 3, on a white square, and the sign is plus: $\det A=7M_{13}$.
:::

## History notes

**Two beginnings.** The Japanese mathematician Seki Takakazu was the first to study determinants, in 1683. He had no word for them and explained them with examples, from size 2 to size 5. Ten years later and far away, Leibniz described determinants in a letter to l'Hôpital. He had found them independently of Seki. Seki used them to remove an unknown number from equations. He was not thinking of volumes or feathers, but he too had to find out which products get a plus and which a minus, and this is the question of the chessboard.

*Source: J. J. O'Connor and E. F. Robertson, "Takakazu Seki" and "Matrices and determinants", MacTutor.*

**The other Alice.** Charles Dodgson taught mathematics in Oxford. As Lewis Carroll he wrote a book about a girl called Alice, which came out in 1865. One year later he published a new way to find determinants, called condensation. It uses only determinants of size 2, taken from neighbouring numbers, and divides by the numbers in the middle. For our tower the four small ones are $8$, $-4$, $2$ and $20$. Then $8\times20-(-4)\times2=168$, and division by the middle number $4$ gives $42$. If the middle number is $0$, the method stops.

*Source: E. W. Weisstein, "Condensation", MathWorld. C. L. Dodgson, "An Elementary Treatise on Determinants", 1867.*
