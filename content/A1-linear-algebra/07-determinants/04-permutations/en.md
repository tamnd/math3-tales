---
title: The Party Where the Numbers Changed Places
form: 2
quote: "How often they changed chairs I cannot say. It was an odd number, for I am lying on my face."
by: "The coin on the dinner table"
---

The invitation said that dinner was at seven, and that nobody would be allowed to stay in his chair. There were three guests and three chairs, with numbers on both. Alice was number 1, Oliver was number 2 and the surveyor was number 3. Professor Abel had cooked six courses, and before each course the guests had to sit down in an order that had not been used yet. He wanted to know where the six products in his table came from, and he thought that this was the way to find out.

A coin lay in the middle of the table. It had a plus on its bright side and a minus on its dark side, and it began with the bright side up. The professor had made one rule for it. Each time two guests exchanged their chairs, the coin had to be turned over.

![Figure 1. The first course. Everyone sits in the chair with his own number, and the coin shows plus.](figs/01-en.svg)

## Six courses

Six courses were exactly enough. For chair 1 there are three guests to choose from. For chair 2 there are two left, and the last guest takes the last chair. That makes $3\times2\times1=6$ orders. With $n$ guests there are $n\times(n-1)\times\dots\times1$ of them, and this product is written $n!$.

An order of the numbers $1$ to $n$ is called a **permutation**. We write down who sits in chair 1, in chair 2 and in chair 3. The permutation $3\ 1\ 2$ means that the surveyor sits in chair 1, Alice in chair 2 and Oliver in chair 3.

The coin was the strange part. Somebody could go from $1\ 2\ 3$ to $3\ 1\ 2$ with two exchanges, or with four, or with a long and foolish number of them. The professor claimed that the coin would show plus every time. It seemed to know the order of the guests and to forget how they had got there.

Oliver did not believe this about a coin.

::: {.verse}
**The Obstinate Coin**

| "One little swap," said Oliver, "and then
| I'll have us all in our first seats again,
| And yet the coin will show its darker side."
| "We do not mind," the other two replied.
|
| He tried with one, and needed one swap more.
| He tried with three, and had to finish four.
| He tried with nine, and ten it had to be.
| The soup went cold, and after it the tea.
|
| The chairs grew weak, the cloth was on the floor.
| The cat had had the pudding, and some more.
| And every time that all of them sat right,
| The coin lay in its place, and it was bright.
:::

## Why the coin cannot be cheated

Alice took some string. From each chair she led a string to the chair whose number the guest carried. If everybody sits right, the strings hang side by side. For $3\ 1\ 2$ two of them cross the third.

![Figure 2. The six orders. Above are the guests as they sit, and below are the chairs. A string leads from each guest to his own chair. An even number of crossings belongs to plus, and an odd number to minus.](figs/02-en.svg)

Two strings cross exactly when a larger number sits before a smaller one. Such a pair is called an **inversion**. In $3\ 1\ 2$ the inversions are $3,1$ and $3,2$, and there are no others.

Now let two neighbours exchange their chairs. The only pair whose order changes is their own. If it was wrong, it is now right, and if it was right, it is now wrong. Therefore the number of inversions goes up by one or down by one. An even number becomes odd, and an odd number becomes even. That is just what the coin does.

What if the two do not sit side by side? Then we can do their exchange in small steps. Let the guests in chairs 1 and 4 change places. Guest 1 goes past three neighbours to the right. Guest 4 now has only two neighbours to pass on his way to the left. That is $3+2=5$ small exchanges, and everyone else is back where he was. For chairs that are $k$ apart it is $k+(k-1)=2k-1$, and this is always odd. So every exchange, near or far, turns even into odd and odd into even.

![Figure 3. An exchange across three chairs is made of five exchanges of neighbours.](figs/03-en.svg)

The coin therefore shows whether the number of inversions is even or odd, and this number depends only on who sits where. The right order has no inversion at all. No clever path can lead back to it and leave the coin dark. Oliver had to admit it, and the pudding was gone in any case.

| Order | Pairs in the wrong order | How many | Coin |
|:---:|---|:---:|:---:|
| 1 2 3 | none | 0 | + |
| 1 3 2 | 3 before 2 | 1 | − |
| 2 1 3 | 2 before 1 | 1 | − |
| 2 3 1 | 2 before 1, 3 before 1 | 2 | + |
| 3 1 2 | 3 before 1, 3 before 2 | 2 | + |
| 3 2 1 | 3 before 2, 3 before 1, 2 before 1 | 3 | − |

What the coin shows is the **sign** of the permutation. For a permutation $\sigma$ (the Greek letter sigma) it is written $\operatorname{sgn}\sigma$, and it is $+1$ or $-1$.

## The grain store comes to dinner

With the fourth course the professor put a paper next to the plates. It showed the grain store of tale 7.3, whose three edges are the rows

$$A=\begin{pmatrix}2&1&1\\4&3&3\\2&2&4\end{pmatrix}$$

The first edge goes $2$ to the east, $1$ to the north and $1$ up. So it is a sum of three short edges, and each of them goes along one direction. The same is true for the other two rows. A determinant may be broken up along each edge, as we saw in tale 7.2. Broken along all three, the crooked store becomes $3\times3\times3=27$ boxes. Each box takes one number from each row.

Most of these boxes are worth nothing. If two rows choose the same column, two edges of the box have the same direction, and the box is flat. What remains are the choices with three different columns. And three rows that choose three different columns are three chairs that receive three different guests. Of the $27$ boxes only $6$ are left.

![Figure 4. All 27 choices of a column for each row. In the grey ones a column is chosen twice, and the box is flat.](figs/04-en.svg)

Each of the six is an upright box, and its size is the product of its three numbers. The order $2\ 3\ 1$ takes the second number of row 1, the third of row 2 and the first of row 3, which gives $1\times3\times2=6$. Its three edges point north, up and east. To bring them into the order east, north, up, we exchange the first with the third, and then the last two. Each exchange turns the sign of a determinant, as it turns the coin. Two exchanges give plus, and this box counts $+6$.

![Figure 5. The six boxes of the grain store. Each takes one number from every row and every column.](figs/05-en.svg)

$$\det A=24+6+8-6-16-12=4$$

Four carts of grain, as before. This time nobody pushed anything.

## The formula

For $n$ edges it works in the same way. For every order $\sigma$ take one number from each row, multiply, let the coin decide the sign, and add everything up. We write $a_{12}$ for the number in row 1 and column 2, and $\sigma(1)$ for the guest in chair 1. Then the whole evening fits into one line:

$$\det A=\sum_{\sigma}\operatorname{sgn}\sigma\; a_{1\sigma(1)}\,a_{2\sigma(2)}\cdots a_{n\sigma(n)}$$

The large $\sum$ means that we add for all $n!$ permutations. For the order $2\ 3\ 1$ we have $\sigma(1)=2$, $\sigma(2)=3$ and $\sigma(3)=1$, so its product is $a_{12}\,a_{23}\,a_{31}$, which is the $1\times3\times2$ from above. This is the **Leibniz formula**.

In tale 7.2 three laws had left room for one number at most. But three laws can also contradict each other, and then no number obeys them all. That this does not happen, at any size, was still a promise. The formula keeps it, because we can check that it obeys all three laws.

| Law | Why the formula obeys it |
|---|---|
| If one row is twice as long, the number doubles, and if a row is a sum, the numbers add | Each product contains exactly one number from that row |
| Two equal rows give 0 | The products go in pairs, equal in size and with opposite coins, and cancel |
| The unit box gives 1 | Only the order 1 2 3 meets no 0, and its product is 1 |

Why do the products go in pairs? Suppose that rows 1 and 2 are equal. Take any order and let the guests in chairs 1 and 2 exchange. The same numbers are multiplied, but the coin has been turned over once. If both rows are $(2,1,0)$ and the third row ends in $3$, then the orders 1 2 3 and 2 1 3 give $2\times1\times3=6$ and $-1\times2\times3=-6$.

One guest was still waiting for an answer. The surveyor had always written his edges as columns, and Alice wrote them as rows. Why did they agree? Turn the strings upside down. A string that led from chair 1 to number 2 now leads from 2 to 1, so rows and columns have changed their parts. But no crossing has gone and none has come, so each product keeps its sign. The orders $2\ 3\ 1$ and $3\ 1\ 2$ become each other, and the other four stay as they are. All six still occur, each of them once, and the sum is the same. For more guests it is no different, because a second turn brings every order back. This is $\det A^{\mathsf T}=\det A$, where $A^{\mathsf T}$ is the transpose of tale 3.5, that is, $A$ with its rows written as columns.

![Figure 6. Upside down, the strings of 2 3 1 become those of 3 1 2. They still have two crossings.](figs/06-en.svg)

## What it is good for, and what not

Many people learn the six products as a pattern. They write the first two columns once more behind the matrix. Then they draw three diagonals down with plus, and three up with minus. This is the rule of Sarrus, and for size 3 it is correct. For size 4 the pattern has only $8$ products, and the formula needs $4!=24$. The loss is real. Take the unit box in four dimensions and exchange its first two edges. Its determinant is $-1$. No diagonal of the pattern meets the four ones together, so the pattern says $0$, as if the box were flat.

![Figure 7. On the left the diagonals work. On the right no diagonal of the pattern goes through all four ones. Behind the dotted lines the first columns are written once more.](figs/07-en.svg)

Nobody should use the long formula to calculate a large determinant. At size $20$ it would still be working when the grain had turned to dust. Its use is that it shows things without any calculation. It only multiplies, adds and subtracts, so a matrix of whole numbers has a whole determinant, even if elimination passes through fractions. If the entries change by a small enough amount, the determinant changes by as little as we like. But small enough can be tiny: a mistake of $0.01$ in one number is multiplied by the numbers of the other rows, and they may be large. And if a matrix has zeros everywhere below its diagonal, its last row must take the last number, so the row above it must take the last but one, and so on up to the top. Only one product is left, and that is why the staircase of tale 7.3 can be read off at once.

## The road so far

![Figure 8. From the chairs to the formula.](figs/08-en.svg)

At the sixth course the cat sat in chair 2, and nobody could decide what this did to the coin. Alice read the menu aloud. She had written it on the back of the paper.

::: {.verse}
**The Menu**

| Each row may choose one guest, and when that's done,
| No guest is asked by two, or asked by none.
| Then multiply the numbers that they bring,
| And lead each guest to his own chair with string.
| Count every crossing. Is the number odd?
| Then write a minus, and the coin will nod.
| Now hang the strings the other way about.
| No crossing enters, and not one drops out.
| Do this for every order. Add the lot,
| And that is how much grain the store has got.
:::

So the six products were six ways to sit at a table. For four guests the professor would need a larger table and $24$ courses, and he looked at the kitchen and did not say anything. Perhaps one could do it in parts, and first settle only who gets chair 1?

## The mathematical secret

> **Definition.** A permutation $\sigma$ of $1,2,\dots,n$ is a list $\sigma(1),\dots,\sigma(n)$ in which each of these numbers occurs exactly once. An inversion is a pair of places $i<j$ with $\sigma(i)>\sigma(j)$. The sign $\operatorname{sgn}\sigma$ is $+1$ if the number of inversions is even, and $-1$ if it is odd.
>
> **Exchange.** If two entries of the list change places, the sign changes.
>
> **Leibniz formula.** For each $n\times n$ matrix, $\displaystyle\det A=\sum_{\sigma}\operatorname{sgn}\sigma\;a_{1\sigma(1)}\cdots a_{n\sigma(n)}$, where the sum runs over all $n!$ permutations. This number obeys the three laws of the determinant, and it is the only one that does.
>
> **Transpose.** For each square matrix, $\det A^{\mathsf T}=\det A$.

In words: $a_{1\sigma(1)}$ is the number that row 1 chooses, and it stands in column $\sigma(1)$. One product therefore uses each row once and each column once, like guests who share the chairs.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Permutation | Three guests in three chairs | List the ways to choose one number from each row and column |
| Inversion | Two strings that cross | Count what is in the wrong order |
| Sign | The coin that forgets the way | Decide between plus and minus |
| Leibniz formula | 27 boxes, and 21 of them are flat | Know that the determinant exists, and prove things about it |
| Transpose | The strings upside down | Use columns wherever rows were used |

## Think about it

1. Four guests sit in the order $2\ 4\ 1\ 3$. Which pairs are inversions, and what does the coin show?
2. A matrix has the rows $(0,5,0)$, $(0,0,2)$ and $(3,0,0)$. Find its determinant from the formula.
3. Oliver says that among the $24$ orders of four guests perhaps only ten have a plus. Pair the orders in a clever way and show that it must be $12$.

::: {.answers}
**Answers.** 1. The inversions are $2,1$ and $4,1$ and $4,3$. There are three, an odd number, so the coin shows minus. 2. Only the order $2\ 3\ 1$ meets no zero. It has two inversions, so the sign is plus, and the determinant is $5\times2\times3=30$. 3. Pair each order with the one that we get when the guests in chairs 1 and 2 exchange. The two have opposite signs, and each order belongs to exactly one pair. So there are as many with plus as with minus, and that is $12$ of each.
:::

## History notes

**Eighteen hours of bells.** English bell ringers do not play tunes. They ring all their bells in one order, then in another, and never the same order twice. From one order to the next a bell may move by at most one place, so only neighbours exchange. To ring every order is called an extent. With eight bells there are $8!=40{,}320$ orders. With one ringer for each bell this seems to have been done only once, at the bell foundry in Loughborough in 1963. It lasted from early morning until after midnight, almost eighteen hours. The professor's dinner had six orders and seemed long enough.

*Source: B. Polster and M. Ross, "Ringing the changes", Plus Magazine.*

**The puzzle that cannot be solved.** In 1880 many people in America and Europe pushed fifteen numbered blocks round a square box with one empty place. Each push exchanges a block with the empty place. If the empty place comes home at the end, it has gone as often to the left as to the right, and as often up as down. So the number of exchanges is even. An order with an odd number of inversions can never be reached. W. W. Johnson proved this in 1879, and W. E. Story proved that all the even orders can be reached. A box in which only 14 and 15 have changed places keeps its secret as firmly as the professor's coin.

*Source: E. W. Weisstein, "15 Puzzle", MathWorld.*
