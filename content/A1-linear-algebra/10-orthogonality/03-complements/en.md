---
title: The World outside a World
form: 2
quote: "I have tried every direction there is. I can report that everything is paper."
by: "The ant on the reading desk"
---

As far as a sheet of paper can tell, there is nothing in the world except the sheet of paper. An ant who lives on it can go right and left, up the page and down the page, and in every mixture of these. If the sheet had no end, she could walk for a year and would never arrive at a place that is not paper.

The sheet in question was pinned to the reading desk in Professor Abel's library. This desk is as steep as a roof, and it has a wooden lip along the bottom, because otherwise the books would arrive on the carpet before the reader did. The professor had gone fishing and had left his pencil behind. Oliver had promised to stand it on the sheet so that it was exactly square to the paper, and he had bet his supper on it. Alice wanted to know what else there is outside a sheet, and whether one could make a list of it.

Oliver stood the pencil straight up, like a lamp post. Then he laid the iron square of William against it, along the bottom edge of the sheet. It fitted without a gap.

"Ninety degrees," he said. "Supper is safe."

The cat Euclid had been asleep on the encyclopaedia. He got up, walked round the desk, and looked at the pencil from the side. Then he put out one paw, and the pencil rolled down the page, over the lip and under the bookcase.

![Figure 1. The same pencil from the front and from the side. The first test finds a right angle, and the second one does not.](figs/01-en.svg)

## One test is not enough

Seen from the side there was no doubt. The desk sloped, and the pencil stood up straight, so it leaned away from the paper by a good deal. It had been square to one line of the sheet and not to the others.

Alice wrote it down in numbers. The bottom edge runs in the direction $\mathbf a=(2,-1,0)$. She drew a second line on the sheet, across the first, in the direction $\mathbf b=(0,1,-1)$. A thing is at a right angle to a line when the sum of the products is $0$, so she needed only two sums for each pencil. For a pencil $(x,y,z)$ they are $2x-y$ and $y-z$. To make both of them $0$ she chose $x=1$, and then $y$ had to be $2$ and $z$ had to be $2$ as well.

| Pencil | With a | With b | Square to the sheet? |
|---|---:|---:|---|
| straight up, (0, 0, 1) | 0 | −1 | no |
| (1, 2, 2) | 0 | 0 | yes |

But why does the last line say "yes"? There are endless directions on a sheet of paper, and she had tried two. Must one not try the others?

Every direction on the sheet is a mixture of $\mathbf a$ and $\mathbf b$, or a linear combination, as it is called in Chapter 1. Take $\mathbf a+2\mathbf b=(2,1,-2)$. The product is linear, so the pencil's answer to the mixture is the same mixture of its answers: $0+2\cdot0=0$. The numbers agree: $1\cdot2+2\cdot1+2\cdot(-2)=0$. No mixture of noughts is anything but nought. So two tests do the work of endlessly many. The two lines must cross, though. If both had run along the bottom edge, their mixtures would never leave this edge, and the pencil could have leaned as it liked.

![Figure 2. The pencil (1, 2, 2) is square to two lines that cross, and so to every line on the sheet.](figs/02-en.svg)

::: {.verse}
**The Pencil on the Desk**

| The pencil passed the test they set
|     Along the paper's edge.
| "It's square," said Oliver. "I'll bet
|     The soup, the pie, the veg."
|
| The cat walked round. The cat sat down.
|     The cat put out a paw,
| And showed them, with a little frown,
|     The slope that no one saw.
|
| One line is not a test at all,
|     For many tilts will do.
| A pencil's square to one and all
|     When square to crossing two.
:::

## The room of the right angles

All the arrows in space that are square to every arrow of the sheet have a name together. If $W$ is the sheet, they are its **orthogonal complement**, written $W^\perp$ and read as "W perp". Here it is the line on which the pencil stands: $(1,2,2)$, everything twice as long or half as long, the same thing backwards, and the arrow of length $0$.

This room is a world of its own, a subspace. If two arrows are square to the sheet, so is their sum, and so is every multiple. The reason is again that noughts can only make noughts.

Oliver thought that "complement" must mean all the rest, all of space without the paper. That is a different thing and much larger. A fly was sitting just then on a thread of cobweb in the middle of the air, neither on the sheet nor on the line of the pencil, and almost every place in space is like that.

![Figure 3. The sheet, the line of the pencil, and a fly that is on neither.](figs/03-en.svg)

## Where the fly is

And yet the two rooms are enough for the fly. Measured from the foot of the pencil, it was at $\mathbf x=(3,3,0)$. Alice asked the pencil direction $\mathbf n=(1,2,2)$ the question of the last tale, with the division, because $\mathbf n$ is not of length $1$:

$$\frac{\langle\mathbf n,\mathbf x\rangle}{\langle\mathbf n,\mathbf n\rangle}=\frac{3+6+0}{1+4+4}=\frac99=1$$

So the way to the fly contains exactly one pencil arrow. Take that off, and $(3,3,0)-(1,2,2)=(2,1,-2)$ is left. This rest is an old friend, the mixture $\mathbf a+2\mathbf b$ of the two lines, so it lies on the sheet:

$$(3,3,0)=(2,1,-2)+(1,2,2)$$

Was that luck? No. The rest is always square to the pencil, for the whole pencil part has been taken off it. Here $2+2-4=0$. And whatever is square to the pencil lies on the sheet. For if $x+2y+2z=0$, then $y=-\tfrac x2-z$, and one can write down the mixture at once:

$$(x,y,z)=\tfrac x2\,\mathbf a-z\,\mathbf b$$

To reach the fly, one walks on the paper for a while and then climbs along the pencil. Every place in space can be reached so. First ask how much pencil there is in it, and the rest belongs to the paper. In a larger space one can begin with the world $W$ itself. One asks each of its directions in turn, provided that they are square to each other, and what is left at the end is square to all of $W$. So it lies in $W^\perp$ by the very meaning of this name. Tale 10.5 shows how to find such directions.

Can two people reach the fly by two different ways of this kind? Then the two walks on the paper would differ by some arrow, and the two climbs would differ by the same arrow turned round. That arrow would lie in both rooms. But an arrow in both rooms is square to itself, so its length is $0$. There is only one way. This is also why the rooms share nothing but the point where the pencil stands.

Now they could count. The sheet has dimension $2$, the line of the pencil has dimension $1$, and $2+1=3$, the dimension of space. This is no accident. Take the two directions $\mathbf a$ and $\mathbf b$ of the sheet and the one direction $\mathbf n$ of the pencil. Their mixtures reach every place, and each place in one way only, so the three together are a basis of space. And all bases of a space have equally many members (Chapter 5). In a space with $10$ dimensions, a world $W$ of dimension $7$ has a complement of dimension $3$. Nobody can see either of them, but we know how large they are. And what is square to $W^\perp$? Everything in $W$ is, so $W$ lies inside the room we ask for. But this room has dimension $10-3=7$, no more than $W$ has. So $W$ fills it, and the room is $W$ again.

| The world W | Its complement | Dimensions |
|---|---|---|
| The sheet of paper | The line of the pencil | 2 + 1 = 3 |
| The line of the pencil | The sheet of paper | 1 + 2 = 3 |
| Only the point 0 | All of space | 0 + 3 = 3 |
| Seven dimensions out of ten | Three dimensions | 7 + 3 = 10 |

## The two walls

"The back wall and the side wall," said Oliver from under the bookcase, where he was looking for the pencil. "They are at a right angle too, so they are complements."

Every builder would agree with the first half. But $2+2$ is $4$, and the library had only $3$ dimensions. Alice followed the corner between the walls with her finger, from the floor to the ceiling. This edge lies in both walls. An arrow along it belongs to the first wall and to the second, and it is certainly not square to itself. So the walls are not complements. The complement of the back wall is only the one direction that comes straight out of it into the room.

![Figure 4. Two walls share an edge, so they are not complements. The complement of the back wall is a single line.](figs/04-en.svg)

## What the matrix does not hear

Alice now put her two tests into a matrix, one test in each row, and added their sum as a third row:

$$A=\begin{pmatrix}2&-1&0\\0&1&-1\\2&0&-1\end{pmatrix}$$

To multiply $A$ by $\mathbf x$ is to ask $\mathbf x$ these three questions. For the fly the answers are $(3,3,6)$. For the pencil arrow they are $(0,0,0)$, for that was how she had chosen it. And for the part on the sheet alone, $(2,1,-2)$, they are $(3,3,6)$ once more.

![Figure 5. The matrix gives the same answer for the fly and for the part of the fly on the sheet.](figs/05-en.svg)

In the house with four rooms (Chapter 5), all mixtures of the rows were called the **row space**, and everything that is sent to $\mathbf 0$ was the **null space**. Read the equation $A\mathbf x=\mathbf 0$ row by row. It says that $\mathbf x$ is square to the first row, square to the second and square to the third. So it is square to every mixture of rows. The null space is the orthogonal complement of the row space, for every matrix, because this is what the equation says. The matrix forgets just the part of $\mathbf x$ that is square to all its questions.

The other two rooms are on the side of the answers. One is the **column space**, the mixtures of the columns, and these are the answers $A\mathbf x$ that can occur. Here too there is a right angle. The third question was the sum of the first two, so every list of answers must have $b_1+b_2=b_3$. That is one right angle: $\mathbf b$ must be square to $(1,1,-1)$. The multiples of $(1,1,-1)$ are the fourth room. They are the lists that are square to every column. The columns of $A$ are the rows of the transpose $A^{\mathsf T}$, so this room is the null space of $A^{\mathsf T}$, written $N(A^{\mathsf T})$.

Nothing more is asked of $\mathbf b$, for the lists with this right angle make a sheet of $3-1=2$ dimensions. The columns $(2,0,2)$ and $(-1,1,0)$ lie in this sheet and point in different directions, so their mixtures fill it. One small sum now tells us whether $A\mathbf x=\mathbf b$ has a solution at all. For $(3,3,6)$ the sum is $3+3-6=0$, and a solution exists. For $(3,3,7)$ it is $-1$, and one may stop looking.

![Figure 6. The four rooms stand in two pairs, and each pair is square and fills its whole space.](figs/06-en.svg)

## The road so far

![Figure 7. From two tests to the four rooms of a matrix.](figs/07-en.svg)

So there was a list after all, and it was short. What is outside a sheet of paper is made of one new direction, the direction of the pencil, and of mixtures of it with the sheet. Oliver found the pencil at last, together with two others and a biscuit. He stood it on the desk in the direction $(1,2,2)$, tried the iron square along the edge and then across it, and both times it fitted. He had to hold the pencil, because a thing that is square to a steep desk does not stay there by itself. The bet was settled fairly. Oliver had lost with the first pencil and won with the second, so he ate half of his supper, and Euclid, who had found the mistake, got the half with the fish.

The fly had meanwhile gone to the window. One could see the old road from there, and the clock tower, which does not stand beside the road but some way off in the field. The part of the fly on the sheet had been the place straight below it, seen from the paper. Is that also the nearest place? And which point of the road is nearest to the tower, if one does not want to try every stone?

## The mathematical secret

> Let $W$ be a subspace of $\mathbb R^n$. Its **orthogonal complement** is
>
> $$W^\perp=\{\mathbf x\in\mathbb R^n:\ \langle\mathbf x,\mathbf w\rangle=0\ \text{for every}\ \mathbf w\in W\}$$
>
> **Test:** if $\mathbf w_1,\dots,\mathbf w_k$ span $W$, it is enough to test $\langle\mathbf x,\mathbf w_i\rangle=0$ for each $i$.
>
> **One way only:** each $\mathbf x\in\mathbb R^n$ is $\mathbf w+\mathbf z$ with $\mathbf w\in W$ and $\mathbf z\in W^\perp$, in exactly one way.
>
> **Dimensions:** $\dim W+\dim W^\perp=n$, and $(W^\perp)^\perp=W$.
>
> **Four rooms:** for a matrix $A$ with $m$ rows and $n$ columns, $N(A)=C(A^{\mathsf T})^\perp$ in $\mathbb R^n$, and $N(A^{\mathsf T})=C(A)^\perp$ in $\mathbb R^m$. So $A\mathbf x=\mathbf b$ has a solution exactly when $\mathbf b$ is square to every $\mathbf y$ with $A^{\mathsf T}\mathbf y=\mathbf 0$.

The sign $\in$ means "is in", and the curly brackets are read as "all $\mathbf x$ with this property". To "span" $W$ means that the mixtures of these vectors fill $W$. $C(A)$ is the room of all mixtures of the columns, $C(A^{\mathsf T})$ is the same for the rows, $N(A)$ and $N(A^{\mathsf T})$ are the null spaces of the two matrices, and $\dim$ is the dimension.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Orthogonal complement | The line of the pencil on the sheet | Say what is square to a whole world |
| Test on a spanning set | An iron square on two crossing lines | Replace endless tests by a few |
| One splitting | Walk on the paper, then climb the pencil | Take every vector apart |
| Dimensions | 2 + 1 = 3 | Know the size of what one cannot see |
| Row space and null space | A matrix that does not hear the pencil part | See what a matrix forgets |
| Column space and its complement | The answers with $b_1+b_2=b_3$ | Know if a solution exists |

## Think about it

1. In the plane, $W$ is the line of $(1,1)$. What is $W^\perp$? Split $(4,1)$ into its two parts.
2. A space has $5$ dimensions. Can two planes in it be orthogonal, so that each arrow of the first is square to each arrow of the second? Can they be complements?
3. The rows of a matrix are $(1,0,-1)$ and $(1,1,1)$. Which arrows does it send to $\mathbf 0$?

::: {.answers}
**Answers.** 1. The line of $(1,-1)$. The question to $(1,1)$ gives $5/2$, so the part on $W$ is $(2.5,\ 2.5)$ and the rest is $(1.5,\ -1.5)$. 2. They can be orthogonal, for example the plane of the first two directions and the plane of the next two. They cannot be complements, because $2+2$ is only $4$, and the fifth direction is missing. 3. All that are square to both rows. From $x_1=x_3$ and $x_1+x_2+x_3=0$ we get the multiples of $(1,-2,1)$.
:::

## History notes

**A letter to a boy of ten.** In about 1391 the poet Geoffrey Chaucer wrote a book about the astrolabe, an instrument for measuring the sky, for his son Lewis, who was ten years old and knew only a little Latin. In it the boy is told to hang a weight on a line, higher than his head, so that it hangs "evene perpendiculer" between the pole of the sky and his eye. This is the first use of the word in English that is known. A weight on a line finds what is square to level ground. For a steep desk one needs two tests on the desk itself.

*Source: G. Chaucer, "A Treatise on the Astrolabe", edited by W. W. Skeat, Project Gutenberg; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter P, MacTutor.*

**Two rooms and two rooms.** Gilbert Strang, who taught linear algebra at MIT for many years, tells the story of a matrix as the story of four subspaces, two in $\mathbb R^n$ and two in $\mathbb R^m$. He divides it into three parts. The first counts the dimensions. The second says which rooms are at right angles, and the third chooses the best bases for them. Alice and Oliver have now seen the first two parts. The third waits in Chapter 13.

*Source: G. Strang, "The Four Fundamental Subspaces: 4 Lines", Massachusetts Institute of Technology.*
