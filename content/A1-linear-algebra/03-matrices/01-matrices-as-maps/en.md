---
title: The Machine with Four Numbers
form: 2
quote: "The house leans, grows and stands on its head. I stay here. Somebody has to."
by: "The origin, in the corner of the house"
---

Behind the currant bushes, at the end of Professor Abel's garden, there was a red brick shed that thumped. The sparrows on its roof had grown so used to the thumping that they slept through it, and flew up in alarm only when it stopped. It stopped on the morning when the professor gave Alice and Oliver the key, and asked them to go and see what was the matter.

Nothing was the matter. The machines had only run out of paper. They stood in a long row, each of them a wooden box with a slot on one side, a tray on the other, and four small windows in the front, two above and two below. In each window there was a number, and under each window there was a dial to change it.

The windows of the first machine showed 2 and 0 above, and 0 and 1 below. Oliver drew a small house on squared paper and held it out to the slot, as one holds out a biscuit to a strange dog. The machine thumped. The house came out on the tray exactly as tall as before and twice as wide, with a front door that would have suited a cow.

![Figure 1. The first machine. The house keeps its height and gets twice its width.](figs/01-en.svg)

Oliver looked at the house, but Alice looked at the windows. A sheet of paper has more points than anybody can count, and each of them had just been sent to a new place. How can four numbers know where to send them all?

## Two arrows are enough

Give each point of the sheet two numbers, how far it is to the right and how far it is up. The corner of the house, where both numbers are 0, is called the **origin**. An arrow from the origin to a point is written with the same two numbers. So $(3,1)$ is an arrow that goes 3 squares to the right and 1 square up.

The professor turned the dials of the second machine until the windows showed new numbers. Then he put in two arrows and nothing else. They were the shortest ones that he could draw along the lines of the paper, one square to the right and one square up.

| What goes in | What comes out |
|---|---|
| One square to the right, $(1,0)$ | $(2,1)$ |
| One square up, $(0,1)$ | $(-1,1)$ |

![Figure 2. The two short arrows go in, and the places where they land are written in the windows, one in each column.](figs/02-en.svg)

Now Alice saw what the windows were saying. Read down the left column, 2 and 1, and you have the place where the first arrow landed. Read down the right column, $-1$ and 1, and you have the place where the second one landed. So the four numbers are two landing places.

A rectangle of numbers like this is called a **matrix**. We write it with a large letter and two brackets:

$$A=\begin{pmatrix}2&-1\\1&1\end{pmatrix}$$

It has two rows and two columns. Each number in it is an **entry**, and its address gives the row first and the column second. So $a_{12}$ is the entry in row 1 and column 2, which is $-1$, and $a_{21}$ is the entry in row 2 and column 1, which is $1$.

## Oliver writes to every point

Two arrows were settled. But what about the arrow $(3,1)$, and all the others?

Oliver was sure that each point needs an order of its own, and he sat down on an empty crate to write them. He began in a corner of the house and went along the bottom and up one wall, a tenth of a square at a time. When the bell rang for tea he had written to thirty-one points, his pencil was as short as a bean, and between any two of his points there were still more points without an order than he could ever write to.

::: {.verse}
**Oliver's List**

| Oliver wrote, and his writing was fine,
| To point number eight and to point number nine.
| He wrote until teatime. The points in the queue
| Were as many as when he had written to two.
|
| Alice wrote twice, and lay under a tree:
| One *along* and one *up*, and the others went free.
| For all other points can be built from those two,
| And the recipe's kept when the paper goes through.
:::

This is what Alice had seen. The arrow $(3,1)$ is three times the first short arrow and one time the second. She guessed that the machine keeps this recipe. Then the arrow must land at three times the first column and one time the second:

$$A\begin{pmatrix}3\\1\end{pmatrix}=3\begin{pmatrix}2\\1\end{pmatrix}+1\begin{pmatrix}-1\\1\end{pmatrix}=\begin{pmatrix}5\\4\end{pmatrix}$$

She put it in to see whether she was right. It came out at $(5,4)$.

![Figure 3. The recipe is the same before and after the machine: three of the first arrow and one of the second.](figs/03-en.svg)

So this is what a **matrix times a vector** means. (A vector is an arrow, or the list of its numbers.) The numbers of the vector say how much to take of each column. There is a shorter way to do the same sum, and most people use it: go along a row, multiply each entry by its partner in the vector, and add. The first row gives $2\cdot3+(-1)\cdot1=5$, and the second row gives $1\cdot3+1\cdot1=4$. The rows are quicker for the hand, and the columns show what happens to the arrows.

## The two promises

But why does the machine keep the recipe? The professor opened the lid. There was no gear wheel that knew anything about houses. There was only the recipe: take so much of column one, take so much of column two, and add.

Two promises follow from this. The first one is about joining arrows. To join two arrows, put the second one at the tip of the first. The steps to the right add up, and so do the steps up: $(1,1)$ and $(2,0)$ joined are $(3,1)$. In the table, a letter in bold type such as $\mathbf x$ stands for a whole arrow.

| Promise | In symbols | Why it holds |
|---|---|---|
| Join two arrows before the machine or after it, and the result is the same | $A(\mathbf x+\mathbf y)=A\mathbf x+A\mathbf y$ | The two recipes add up |
| Make an arrow four times as long before the machine or after it, and the result is the same | $A(4\mathbf x)=4(A\mathbf x)$ | Four times as much of each column is four times the result |

You can check the first promise with the two arrows that we have just joined. The machine sends $(1,1)$ to $(1,2)$ and $(2,0)$ to $(4,2)$, and joined these are $(5,4)$, the place where $(3,1)$ landed.

The second promise holds for each number, and not only for 4. A map with both promises is called **linear**. It also works the other way round. If some other machine, however strange inside, keeps both promises, then its results are fixed by what it does with the two short arrows, for each arrow is so much of the one and so much of the other. So it can be described by one matrix, and by only one.

The promises can be seen on a sheet of squared paper. A straight line stays straight, because a walk of equal steps in one direction becomes a walk of equal steps in another direction. (Only if these steps become 0 is nothing left of the line but a point. We shall soon meet a machine that can do this.) Lines that stood at equal distances still do. The squares can become leaning windows, but they all lean in the same way.

![Figure 4. The net before and after the machine A. The origin stays, and each square becomes the same leaning window. Blue lines run along the first arrow, orange lines along the second.](figs/04-en.svg)

## What the dials can do

The rest of the afternoon went on the dials. Oliver turned them, Alice wrote down the numbers, and the same small house went in again and again and never complained.

| Matrix | First arrow lands at | Second arrow lands at | What happens to the house |
|---|---|---|---|
| $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ | $(0,1)$ | $(1,0)$ | It is reflected in the diagonal, and right and up change places |
| $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | $(1,0)$ | $(1,1)$ | It leans over. This is a **shear** |
| $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | $(0,1)$ | $(-1,0)$ | It makes a quarter turn against the clock |
| $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | $(1,0)$ | $(0,0)$ | It is pressed flat, and only its shadow on the ground is left |

![Figure 5. The same house after four machines. The dot is the origin.](figs/05-en.svg)

The table also shows how to build a machine to order. Do not think about the house. Ask where the two short arrows should land, and write these places down as columns. Take a turn by 30 degrees. The first arrow has the length 1, so its tip stays on the circle with radius 1 around the origin. If you draw it, you can measure where the tip lands: 0.87 to the right and 0.5 up. This is the first column. The second arrow is always a quarter turn ahead of the first. A quarter turn sends $(2,1)$ to $(-1,2)$, and each point $(x,y)$ to $(-y,x)$, as the machine in the third row of the table shows. So the second arrow lands at $(-0.5,\,0.87)$, and this is the second column.

The number 0.87 is called the cosine of 30 degrees, and 0.5 is called the sine. They say how far to the right and how far up the tip lies. For an angle that is not yet chosen one writes the Greek letter $\theta$, theta, and the machine that turns by it is

$$R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$$

![Figure 6. A turn by 30 degrees. The first arrow lands 0.87 to the right and 0.5 up, and these two numbers are the first column.](figs/06-en.svg)

## The house that would not move

Then Oliver wanted something quite modest. The house should not lean or turn. It should move one square to the right. He tried the dials until his thumb was sore. The house grew, fell over and stood on its head, but its left corner stayed where it was, as if somebody had nailed it down.

![Figure 7. What Oliver wanted, and what he got. For the blue house the windows showed 1.5 and 0 above, 1 and 1 below.](figs/07-en.svg)

The nail is in the recipe. The origin is the point $(0,0)$, and its order says: nothing of column one, and nothing of column two. Whatever the columns are, nothing of both is $(0,0)$. So a matrix never moves the origin, and a plain slide to the right cannot be the work of a matrix. The same is true for everything that bends. A machine that makes a round wall out of a straight one breaks the promises, and no numbers in the windows will do it.

(People who draw with computers still slide their houses with matrices. They give each point a third number that is always 1. Then the third column is always taken once, and it can hold the slide. With the rows 1, 0, 1 and 0, 1, 0 and 0, 0, 1 the point $(1,2,1)$ goes to $(2,2,1)$, one square to the right.)

## Edmund brings his scales

Edmund, who sells tea, sugar and flour in the village and weighs everything twice, had come to ask about something else. He uses the same scales and the same prices for a hundred orders. Could he put the scales themselves into a box?

The professor pulled a machine from the back of the shed. It had two rows of windows and three columns, and Edmund told him what to write in them.

| | One tin of tea | One bag of sugar | One sack of flour |
|---|---:|---:|---:|
| Weight in kilograms | 1 | 2 | 5 |
| Price in coins | 4 | 3 | 2 |

An order for 2 tins, 1 bag and 1 sack is the vector $(2,1,1)$. It went in at the slot, with three numbers, and it came out on the tray with two:

$$\begin{pmatrix}1&2&5\\4&3&2\end{pmatrix}\begin{pmatrix}2\\1\\1\end{pmatrix}=\begin{pmatrix}9\\13\end{pmatrix}$$

![Figure 8. An order goes in, and the weight and the price come out. Each column belongs to one kind of goods.](figs/08-en.svg)

Nine kilograms, thirteen coins. Edmund weighed the parcel twice, and it was so. The two promises are plain good sense in a shop: two orders together weigh what they weigh one by one, and four times the order costs four times as much. (If Edmund gave a discount for large orders, the second promise would fail, and he could throw the machine away.)

A matrix with $m$ rows and $n$ columns is called an $m\times n$ matrix. It takes in a vector with $n$ numbers, one for each column, and gives out a vector with $m$ numbers, one for each row. An order with only two numbers does not fit into Edmund's machine, because nobody has said how much flour he should take.

## The road so far

![Figure 9. From two arrows to a machine for everything that is linear.](figs/09-en.svg)

That was the answer to Alice's question. Four numbers can send every point to its place, because the points are all built from two arrows, and the machine keeps the recipe. Here is what the sparrows heard that evening through the roof:

::: {.verse}
**The Song of the Shed**

| Two arrows took a ride one day
| And wrote down where they came to stay.
| Two columns, neatly side by side:
| The shed has nothing else to hide.
| The numbers of a point will state
| How much of each goes on the plate.
| What starts out even, even stays,
| Though squares may lean in curious ways.
| With none of either, none comes through:
| The corner stays, as corners do.
:::

Oliver took the wide house from the tray of the first machine and dropped it into the slot of the next one, which made quarter turns. It thumped twice. If two machines stand in a row, is there one machine that does the work of both? And does it matter which of them comes first? That is the next story.

## The mathematical secret

> An $m\times n$ **matrix** $A$ is a rectangle of numbers $a_{ij}$ with $m$ rows and $n$ columns, where $i$ is the row and $j$ is the column. Let $\mathbf a_1,\dots,\mathbf a_n$ be its columns.
>
> **Matrix times vector:** $A\mathbf x=x_1\mathbf a_1+x_2\mathbf a_2+\dots+x_n\mathbf a_n$. The number in row $i$ of $A\mathbf x$ is $a_{i1}x_1+a_{i2}x_2+\dots+a_{in}x_n$.
>
> **Linear:** $A(\mathbf x+\mathbf y)=A\mathbf x+A\mathbf y$ and $A(c\mathbf x)=c(A\mathbf x)$ for each number $c$. So $A\mathbf 0=\mathbf 0$.
>
> **Two arrows are enough:** let $\mathbf e_j$ be the vector with $1$ in place $j$ and $0$ in all other places. Then $A\mathbf e_j=\mathbf a_j$, and each linear map is the map of exactly one matrix.

A letter in bold type, such as $\mathbf x$, is a vector, and $x_1$ is its first number. The dots stand for the terms that we did not write. The vector $\mathbf 0$ has only zeros. In two dimensions, $\mathbf e_1$ and $\mathbf e_2$ are the two short arrows of the story.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Matrix | Four windows, two landing places | Describe a whole change with a few numbers |
| Column | The place where a short arrow lands | Build a machine to order |
| $A\mathbf x$ | Three of this column, one of that one | Find where any point goes |
| Linear | The net with equal leaning windows | Know that two arrows are enough |
| The fixed origin | The house with a nail in its corner | See at once what a matrix cannot do |
| $m\times n$ | Edmund's machine, three numbers in and two out | Turn a list of one kind into a list of another kind |

## Think about it

1. All four windows of a machine show 0. What happens to the house, and to every other drawing?
2. A machine sends the arrow $(1,0)$ to $(3,1)$ and the arrow $(1,1)$ to $(4,3)$. Where does it send $(0,1)$? Why can you know this without seeing the windows?
3. Edmund adds 1 coin for the string to each order, however large it is. Can his machine still find the price?

::: {.answers}
**Answers.** 1. Each point goes to the origin, because it takes some amount of two columns that have only zeros. The house becomes one dot, and so does every other drawing. 2. The arrow $(0,1)$ is $(1,1)$ take away $(1,0)$, and the machine keeps this recipe. So it lands at $(4,3)$ take away $(3,1)$, which is $(1,2)$. 3. Not alone. An order for nothing would cost 1 coin, but a matrix sends the zero vector to the zero vector. The machine can find the price of the goods, and Edmund must add the string afterwards.
:::

## History notes

**Matrix or block?** In 1850, James Joseph Sylvester needed a name for a rectangle of numbers. He called it "a Matrix out of which we may form various systems of determinants". A determinant is one number that is made from a square table, and *matrix* is an old word for the place from which something else comes. His friend Arthur Cayley then gave these tables an algebra of their own. Not everybody liked the name. In a book of 1867, Charles Dodgson, whom most people know as Lewis Carroll, wrote that he preferred the word "Block". A matrix, he said, is rather "the mould, or form, into which algebraical quantities may be introduced". The professor's box with its windows is a mould of just this kind.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter M, MacTutor, University of St Andrews.*

**A fish goes through the machine.** In 1917, the zoologist D'Arcy Thompson drew a small ocean fish, *Argyropelecus olfersi*, on a net of squares. Then he drew the same outline again on a net whose axes met at an angle of 70 degrees. He wrote that the result was "a very good figure of an allied fish", called *Sternoptyx diaphana*, and he named the change a simple shear. It is the same kind of change as the shear in Oliver's row of houses.

*Source: D'Arcy W. Thompson, On Growth and Form, Cambridge University Press, 1917, pages 748 and 749.*
