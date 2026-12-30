---
title: Two Counts Fill One Field
form: 2
quote: "I am not planting trees with her. I am planting trees. That she is there as well is her affair."
by: "Pirrakarr, over his shoulder"
---

Nobody had mown the common field for eleven years, because each of the two keepers was waiting for the other to begin. The grass stood as high as Oliver. In the middle of it stood Pirrakarr with a spade, and he was not mowing either. Alice had shown him Quennadom's slate, on which there was one dot for each stroke of the bell, and it had turned out that he had a slate too.

On his own dial with seven marks he had walked with steps of eleven. Three walks are half the way there, of $11$, $22$ and $33$ stones, and they go round the dial once, three times and four times. That makes $1+3+4=8$ strokes, an even number, and so $11$ is a square on his dial. An even number of strokes means a square and an odd number means none: this was yesterday's lemma, and it holds as long as the steps are odd. On her slate were seven dots, an odd number, and $7$ is no square on hers.

A dot on a slate can be wiped off by any sleeve. Pirrakarr wanted something that would stay, and proposed a tree for each dot. Before he had finished the sentence, they heard a second spade beyond the fog, on the other side of the field.

If two people who do not speak plant their trees in one field, how do they keep out of each other's way?

## Two slates, one field

Her slate has the number of the walk along the bottom, from $1$ to $5$, and the strokes going up. The highest dot stands at $3$. His slate has three walks, and his strokes go up to $4$. So the two slates do not have the same shape. But Oliver had found out what to do on the evening before. His slate is laid on its side. Then his walks are counted upwards, along the side of the field, and his strokes go to the right.

Then all dots fit in a field with five columns and three rows. Her longest walk has five steps and is $35$ stones long. That is less than three and a half rounds of eleven, so there are at most three strokes. His longest walk has three steps and is $33$ stones long. That is less than five and a half rounds of seven, so there are at most five.

![Figure 1. Her slate, and his slate laid on its side. Each has places for five columns and three rows.](figs/01-en.svg)

Oliver was worried. Seven trees and eight trees, planted by two people who refuse to look at each other: he expected the spades to meet, some places to get two trees and others none.

## A rope across the field

To see what happens, take one place, the third column and the second row. Does a tree of hers belong there? Walk $3$ on her dial is $3\cdot7=21$ stones long. A second stroke needs $2\cdot11=22$ stones. She is one stone short, so there is no second stroke, and no tree of hers. And his? Walk $2$ on his dial is $2\cdot11=22$ stones long. A third stroke needs $3\cdot7=21$ stones. He has them, and one to spare. So the tree is his.

Both have compared the same two numbers, $21$ and $22$! At column $x$ and row $y$ the question is always which of $7x$ and $11y$ is greater. If $7x$ is greater, the bell on her dial has rung $y$ times by the end of walk $x$, and the tree is hers. If $11y$ is greater, it is his. No tree can be claimed by both, and none can be forgotten, unless the two numbers are equal somewhere.

| Row and column | $x=1$ | $x=2$ | $x=3$ | $x=4$ | $x=5$ |
|:---|:---:|:---:|:---:|:---:|:---:|
| $y=3$: compare $33$ with | 7 his | 14 his | 21 his | 28 his | **35 hers** |
| $y=2$: compare $22$ with | 7 his | 14 his | 21 his | **28 hers** | **35 hers** |
| $y=1$: compare $11$ with | 7 his | **14 hers** | **21 hers** | **28 hers** | **35 hers** |

Pirrakarr is a rope maker. The places where $7x=11y$ lie on a straight line. It begins in the corner, at $(0,0)$, and leads to $(11,7)$, far beyond the field. He drove in a peg and stretched a rope. Everything to the right of the rope and below it is hers, and everything above it is his.

![Figure 2. The field with fifteen young trees, seen from the north, so that Quennadom's hill in the west is on the right. Her trees are below the rope, his are above it.](figs/02-en.svg)

In so narrow a field, said Oliver, the rope must run into some tree. It does come close. The young trees stand two metres apart, and the rope passes the one at $(3,2)$ at a distance of fifteen centimetres. But it touches none, and it cannot. A tree on the rope would have $7x=11y$. Then $11$ would divide $7x$, and because $11$ is prime and does not divide $7$, it would divide $x$. But $x$ is one of the numbers $1$ to $5$, and $11$ divides none of them.

::: {.verse}
**The Rope**

| The rope set out at break of day
|   to cross a field of trees.
| It did not push a branch away
|   or say, "Excuse me, please."
|
| The third tree saw it coming, too,
|   with not much room to spare.
| It held its breath and let it through
|   and never turned a hair.
|
| To right of it stood seven trees,
|   to left of it stood eight,
| and not a single one of these
|   had ever made it wait.
:::

## Fifteen

By evening the field was full. On both sides they had planted with their backs to the rope, and neither had said a word, except that Pirrakarr remarked to his spade that somebody was digging late. Seven trees stood below the rope and eight above it. Together they filled the field exactly, five columns of three:

$$7+8=5\cdot3=15.$$

Alice looked at this for a while. Fifteen is odd. So the two counts cannot both be even, and they cannot both be odd. One is even, and there the answer is yes. One is odd, and there the answer is no. This is the quarrel of the two hills. To know that the answers are opposite, one needs only the size of the field.

And now the numbers $7$ and $11$ can go. Take any two different odd primes $p$ and $q$.

- **The strokes.** The bell for steps of $q$ on the dial of $p$ says whether $q$ is a square there, by even or odd. The bell for steps of $p$ on the dial of $q$ says it for $p$.
- **The trees.** At column $x$ and row $y$ we compare $qx$ with $py$, as we compared $7x$ with $11y$. So the strokes of the first bell are the trees below the rope from the corner towards $(p,q)$, and those of the second bell are the trees above it. No tree stands on the rope.
- **The field.** So the two numbers of strokes add up to the number of all trees, $\frac{p-1}2\cdot\frac{q-1}2$.

If this number is even, both counts are even or both are odd, and the two answers agree. If it is odd, they are opposite. That is the law of quadratic reciprocity, for every pair of different odd primes. Two days ago it was a pattern in a table. Now it is proved.

![Figure 3. From the bell to the law, in three steps.](figs/03-en.svg)

Professor Abel took off his hat to the field. The places of the trees, he said, are called **lattice points**: points whose two coordinates are whole numbers.

## Who was to blame

For eleven years each hill had known who had begun the quarrel. Now one could look it up.

| Columns, dial of | Rows, dial of | Field | Below and above the rope | The two answers |
|:---:|:---:|:---:|:---:|:---|
| 11 | 7 | $5\cdot3=15$ | 7 and 8 | no and yes |
| 3 | 7 | $1\cdot3=3$ | 2 and 1 | yes and no |
| 7 | 5 | $3\cdot2=6$ | 3 and 3 | no and no |
| 11 | 5 | $5\cdot2=10$ | 4 and 6 | yes and yes |
| 13 | 7 | $6\cdot3=18$ | 9 and 9 | no and no |

A product is odd only if both factors are odd. So the answers are opposite only if both sides of the field are odd, and a side $\frac{p-1}2$ is odd exactly when $p$ leaves $3$ when it is divided by $4$. That is where the strange three came from. Neither Pirrakarr nor Quennadom was to blame for the quarrel.

![Figure 4. The fields of the five pairs. Only an odd number of columns with an odd number of rows gives an odd number of trees.](figs/04-en.svg)

The table also shows what the field does not say. For $5$ and $7$ it says "agree", and for $5$ and $11$ it says "agree" too, but the first pair agrees on no and the second on yes. To know which, one has to count at least one of the two heaps.

## A tree on the rope

Where did we use that the numbers are primes? Once for the lemma of the bell, and once for the rope. Let us take a field for dials with $15$ and $9$ marks, seven columns and four rows, and stretch the rope from the corner towards $(15,9)$. At $(5,3)$ stands a tree, for $9\cdot5=45=15\cdot3$, and the rope runs through the middle of its trunk. The bell of the one dial claims this tree, and the bell of the other claims it as well. They count $14$ and $15$ strokes, together $29$, and the field has $28$ trees.

![Figure 5. A field for 15 and 9 marks. The rope hits the tree at (5, 3), since 15 and 9 have the common factor 3.](figs/05-en.svg)

Both numbers contain the factor $3$, and that is why the rope meets a tree inside the field. For $11$ and $9$ nothing of the kind happens, although $9$ is not prime, and the count of the trees is right again: $5\cdot4=20$. So for the field it is enough that the two numbers have no common factor. Whether the bell on a dial with nine marks still knows anything about squares is a different matter, and we shall come to it.

## The road so far

![Figure 6. The road so far.](figs/06-en.svg)

::: {.verse}
**Back to Back**

| One planted seven, one planted eight,
|   and neither turned a head.
| "Somebody's digging rather late,"
|   was all that once was said.
|
| But five times three is odd, and so
|   one heap is odd, one even.
| The hills must answer yes and no,
|   and both can be forgiven.
:::

The next morning a quince lay on Pirrakarr's side of the rope. He looked at it for some time, and said that it must have rolled. The field is level.

He was not altogether content. He admitted that the trees prove the law. But a tree, he said, does not tell you why two dials should know of each other. It only tells you that the numbers come out. He would like a reason that one can hear. Is there a proof in which nobody counts anything, and in which the squares of a dial speak all at once?

## The mathematical secret

> **Lattice point:** a point $(x,y)$ whose coordinates are both integers.
>
> **Two counts fill a rectangle:** let $p$ and $q$ be odd positive integers without a common factor, $h=\frac{p-1}2$ and $k=\frac{q-1}2$. Then
> $$\sum_{x=1}^{h}\Bigl\lfloor\frac{qx}p\Bigr\rfloor+\sum_{y=1}^{k}\Bigl\lfloor\frac{py}q\Bigr\rfloor=h\cdot k.$$
>
> **Proof of the law:** let $p$ and $q$ be different odd primes, and call the two sums $T_1$ and $T_2$. By Eisenstein's lemma $\left(\frac qp\right)=(-1)^{T_1}$ and $\left(\frac pq\right)=(-1)^{T_2}$. So
> $$\left(\frac pq\right)\left(\frac qp\right)=(-1)^{T_1+T_2}=(-1)^{\frac{p-1}2\cdot\frac{q-1}2}.$$

The symbol $\left(\frac pq\right)$ is no fraction. It is $1$ if $p$ is a square on the dial of $q$, and $-1$ if it is not. The brackets $\lfloor\ \rfloor$ drop everything after the whole number, so $\bigl\lfloor\frac{qx}p\bigr\rfloor$ is the number of trees in column $x$ below the rope.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two slates, one on its side | Walks along the bottom, walks up the side | Puts two counts into one field |
| $7x$ or $11y$ | Who has one stone to spare | Gives each tree to exactly one keeper |
| The rope | It passes a tree at fifteen centimetres | No tree is claimed twice, because $11$ is prime |
| $T_1+T_2=hk$ | $7+8=15$ | Proves the law |
| Odd times odd | Five columns, three rows | Explains the case of the two threes |
| A tree on the rope | Two bells ring for one trunk | Shows what a common factor destroys |

## Think about it

1. Draw the field for the dials with $5$ and $3$ marks. How many trees are there, whose are they, and what do they say about $3$ and $5$?
2. Quennadom knows that the field for $13$ and $7$ has $18$ trees and that $9$ of them are hers. What does she know about the answer on the other hill? Which of the two numbers did she need exactly?
3. Take the dials with $15$ and $5$ marks. How many trees stand on the rope now? Why can one see this without a drawing?

::: {.answers}
**Answers.** 1. It has two columns and one row, so two trees. One is below the rope, $3\cdot2>5\cdot1$, and one above it, $3\cdot1<5\cdot1$. Both counts are $1$ and odd, so $3$ is no square on the dial of $5$, and $5$ is none on the dial of $3$. 2. The other $9$ trees are his, an odd number, so his answer is no, like hers. She needed neither number exactly. It is enough to know that $18$ is even and that her heap is odd. 3. Two, at $(3,1)$ and $(6,2)$. The rope towards $(15,5)$ is also the rope towards $(3,1)$, since both numbers can be divided by $5$. So it meets a tree every three columns, and the field has seven columns.
:::

## History notes

**Twenty-three papers in one year.** The rope and the field go back to a geometric proof by Gotthold Eisenstein, which makes a proof by Gauss simpler. Eisenstein had become a student in Berlin in the autumn of 1843. In 1844, the year in which he turned twenty-one, a mathematical journal there printed twenty-three of his papers. He was often ill and died at the age of twenty-nine. About his childhood he told this: "As a boy of six I could understand the proof of a mathematical theorem more readily than that meat had to be cut with one's knife, not one's fork."

*Source: R. C. Laubenbacher and D. J. Pengelley, "Eisenstein's Misunderstood Geometric Proof of the Quadratic Reciprocity Theorem" (only the summary was read), in Who Gave You the Epsilon?, Mathematical Association of America, 2009; J. J. O'Connor and E. F. Robertson, "Ferdinand Gotthold Max Eisenstein", MacTutor.*
