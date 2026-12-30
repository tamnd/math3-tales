---
title: A Bag for Forty Numbers
form: 2
quote: "The map was right nearly everywhere, and I am dry nearly everywhere."
by: "Professor Abel, in borrowed trousers"
---

The Tidy Valley was laid out by a gardener who could not bear a number that occurred only once.

He cut it into eight rows of eight fields and gave each field a height, in whole metres above the cellar of the mill. When he had finished, every height that occurred at all occurred exactly eight times, and he is said to have died happy. He had forgotten only the water. It stands $8$ metres above the cellar and runs into every field that is lower. So the Tidy Valley has eight ponds, each of them one metre deep.

![Figure 1. The heights of the Tidy Valley in metres. The blue fields are 7 metres high and lie under water.](figs/01-en.svg)

Professor Abel was to give a talk there. He owned a map of the valley, in an atlas which two men could lift if they were on good terms. But the train allows one small bag. When the slippers were in it, and the sandwiches, there was room for exactly $40$ numbers. The map has $64$.

## Three ways to pack

Oliver packed the five upper rows, since a baker lived there, and a friend, and a swing. The three lower rows he left empty.

"And what about the people down there?" asked Alice.

"They haven't got a swing," said Oliver.

Alice packed the forty largest heights, because she thought that large numbers are important ones. But a height is of no use if one does not know where it belongs. With the number of its row and the number of its column each height takes up three places, and then the bag is full after thirteen. The others kindly overlooked this.

Professor Abel packed no field at all. He held the map at arm's length, took off his spectacles and looked at it until it was properly blurred. Now there were four large blocks, high, low, low, high. He wrote this down in $34$ numbers, and six places were left over.

"Four blocks are four numbers," said Oliver.

"If somebody has tidied the valley into blocks for you, and everybody knows it," said the professor. His own way asks for no order at all. It works for any table, and that costs a little more.

To compare the three bags, take for each field how far the packed map misses the true height, where an empty field counts as $0$. Square all the misses, take their average, and then the root. This is the professor's measure from the fair, shared out among the fields. We call it the typical miss.

| Who | What is in the bag | Numbers | Typical miss |
|---|---|---|---|
| Oliver | five rows | 40 | 13.98 m |
| Alice | the forty largest | 40, and no places | 5.60 m |
| Professor Abel | the blurred map | 34 | 4.58 m |

![Figure 2. The three packed maps. Fields with a stroke are empty.](figs/02-en.svg)

## A piece instead of a page

How does one write down any blurred map? One does not choose fields. One takes the valley apart into pieces of which each covers the whole valley, as we took a machine apart into players.

A piece is a strip of eight numbers along the left edge, a strip of eight numbers along the top, and one weight. The height in a field is the weight times the number at its left times the number above it. In the first piece all the numbers on the strips are $1$ and the weight is $20$. So it says that the whole valley is $20$ metres high. As a map this is poor, but it treats everybody alike.

The second piece has the weight $10$, and each of its strips is four times $1$ and then four times $-1$. Where the two signs are the same, it adds $10$ metres, and where they differ, it takes $10$ away. Both pieces together give the four blocks, $30$ and $10$, $10$ and $30$.

![Figure 3. The second piece. Each field is 10 times the number at its left times the number above it.](figs/03-en.svg)

The professor had not invented these strips. A table of heights can also be read as a machine, which takes in eight numbers and gives eight. So it has its two crosses, and the strips are the arms of the crosses. The test is the dot product of chapter 10, which must be $0$ for a right angle. The first strip with the second gives four times $1$ and four times $-1$, together $0$, and with every other pair of the five the plus and the minus cancel as well.

An arm has the length $1$, but a strip of eight numbers $1$ or $-1$ has the length $\sqrt8$. If you shorten both strips of a piece to the length $1$, you divide by $\sqrt8$ twice. To get the same heights, the weight must become $\sqrt8\cdot\sqrt8=8$ times as large, and then it is the singular value.

| Piece | Weight on the map | Singular value | What it adds to a field |
|---|---|---|---|
| 1 | 20 | 160 | 20 everywhere |
| 2 | 10 | 80 | 10 or −10 |
| 3 | 4 | 32 | 4 or −4 |
| 4 | 2 | 16 | 2 or −2 |
| 5 | 1 | 8 | 1 or −1 |

The pieces stand in the order of their weights, and all five together give every field to the metre, ponds included. If you stop earlier, you get a coarser map. If you stop after $k$ pieces, we call the map $A_k$.

![Figure 4. The valley after one, two, three, four and five pieces.](figs/04-en.svg)

A piece costs $8+8+1=17$ numbers, whatever is in it.

| Pieces | Numbers | Largest miss in a field | Typical miss |
|---|---|---|---|
| 1 | 17 | 17 m | 11 m |
| 2 | 34 | 7 m | 4.58 m |
| 3 | 51 | 3 m | 2.24 m |
| 4 | 68 | 1 m | 1 m |
| 5 | 85 | 0 | 0 |

Two pieces fit into the bag. Four pieces already cost more than the $64$ heights themselves, so pieces pay only if one needs few of them. The larger the table, the better they pay. With a thousand rows and a thousand columns, a piece costs $2001$ numbers and the whole table a million.

## How wrong one is, without looking

To find the typical miss we went through all $64$ fields. That was unnecessary. What is missing from the small map is exactly what stayed at home, the pieces three, four and five. Together they are a table too, and we know its crosses and its pulls already, $32$, $16$ and $8$.

So we can read off both measures from the fair. The operator norm of the error is the longest pull that is left, $32$, which is simply the next singular value. No single field can miss by more than that, and here the worst one misses by $7$. The Frobenius norm is the root of the sum of the squares:

$$\sqrt{32^2+16^2+8^2}=\sqrt{1344}\approx36.66$$

Shared out among the $64$ fields, which means divided by the root of $64$, this is $4.58$ again. One can also ask how much came along. The squares of all five singular values add up to $33\,344$, and the first two of them to $32\,000$. That is $96$ percent.

![Figure 5. The five singular values. The orange ones are in the bag, and the grey ones are the error.](figs/05-en.svg)

## Can somebody do better?

Oliver was sure that a clever person could find two better strips for the left and two better ones for the top. He looked for them until his supper was cold. It cannot be done, and one can see why.

Begin with a map of one piece, and let anybody choose its strips. As a machine this is a band with a single player, as in 13.3, and he has one ear. Of an arrow that comes in he measures one number, how far it goes along the upper strip, and everything else depends on this. Now take the two strongest arms of the true valley, those that become $160$ and $80$ times as long, and look at all the arrows in the flat sheet that these two span. A sheet has two directions. For one ear that is too much, so there is an arrow in the sheet for which it hears $0$, and the map answers $0$. Give this arrow the length $1$. The valley makes every arrow of the sheet at least $80$ times as long, because $80$ is the pull of the weaker arm. So the valley answers with an arrow of length $80$ or more, the map answers $0$, and the error of the map has an operator norm of at least $80$.

![Figure 6. A map of one piece answers 0 on the dashed line, whichever strips one chooses. The valley makes the arrow on this line at least 80 times as long.](figs/06-en.svg)

With two pieces there are two ears, and one takes the three strongest arms. Three directions are too many for two ears. Again there is an arrow with the answer $0$, and the valley makes it at least $32$ times as long. So no map of two pieces has an error smaller than $32$, and the professor's has exactly $32$.

By the other measure, the sum of the squares, his map also beats all maps of at most two pieces. For that one needs a second argument, which is longer, and it is not in this tale. And notice who is taking part in the contest: maps that are put together from at most two pieces. About somebody who packs forty numbers in quite another way, the proof says nothing.

## Before you pack

Whether a small bag is enough can be seen from the row of singular values. Here two pieces are kept each time.

| The singular values | What came along | What it means |
|---|---|---|
| 160, 80, 32, 16, 8 | 96% | They fall fast, and the bag is enough |
| 100, 90, 80, 70, 60 | 55% | They fall slowly, and nearly half is missing |
| 70, 70, 70, 70, 70 | 40% | All pieces are worth the same |

![Figure 7. Three rows of singular values. In orange, the two pieces that are kept.](figs/07-en.svg)

In the last row there is not even one best choice. If the last piece that you keep and the first that you leave have equal weights, you can exchange them and the error stays the same. Somebody else will pack another map, and it will be just as good as yours.

## The professor takes a walk

He left with two pieces, and he put a pear into the empty places. The train was on time. At half past nine in the evening he walked through the first row of fields, with the map in his hand and a lantern, from left to right. For the last four fields the map said $10$, and the water stands at $8$. So it was two metres above the water, and he did not look down.

The true heights there are $9$, $7$, $11$ and $13$.

![Figure 8. The last four fields of the first row. The dashed line is the packed map.](figs/08-en.svg)

::: {.verse}
**What Was in the Bag**

| The map said ten, the map said dry,
|     The map was nearly right.
| He walked along, his chin held high,
|     At half past nine at night.
|
| He had the hills, he had the plain,
|     He had them neat and small.
| The pond had missed the morning train
|     And got him after all.
:::

In this field the map was wrong by $3$ metres. That is less than the typical miss, and no promise had been broken. But a sum of squares counts metres, and it has never heard of water. To the map all misses of $3$ metres are equal. To the professor one of them came up to the hip.

So a small piece need not be unimportant. If you want to know where the hills are, two pieces are enough. If you want to walk at night, take a list of the ponds with you. Nobody can say which pieces may stay at home before he knows what the map is for.

The professor gave his talk in borrowed trousers. Its subject was accuracy.

## The road so far

![Figure 9. How to pack a small bag.](figs/09-en.svg)

On Sunday the bag stood open to dry, and Euclid lay in it. He filled it completely, although nobody had chosen him for his weight.

Alice wrote in her notebook what she had wanted to know. One may leave out as much as the question allows, and before one packs, one can read the error from the singular values that stay at home. The first of them is the longest pull of the error, and the root of all their squares is the measure of the professor. But she did not quite trust the valley. It had been put in order by a gardener, so that five pieces were enough for everything. In the world outside, nobody puts the numbers in order first. Does it work for a real photograph?

## The mathematical secret

> Let $A$ have $m$ rows, $n$ columns and the singular values $\sigma_1\ge\sigma_2\ge\dots\ge\sigma_r>0$. For $k<r$ the first $k$ pieces give
>
> $$A_k=\sigma_1\mathbf u_1\mathbf v_1^{\mathsf T}+\dots+\sigma_k\mathbf u_k\mathbf v_k^{\mathsf T}$$
>
> **The theorem of Eckart and Young:** for every matrix $B$ of the same shape with rank at most $k$,
>
> $$\begin{aligned}\lVert A-B\rVert&\ge\lVert A-A_k\rVert=\sigma_{k+1},\\ \lVert A-B\rVert_F&\ge\lVert A-A_k\rVert_F=\sqrt{\sigma_{k+1}^2+\dots+\sigma_r^2}\end{aligned}$$
>
> **The cost** of $A_k$: $k(m+n+1)$ numbers instead of $mn$.
>
> **If $\sigma_k=\sigma_{k+1}$,** there is more than one best $B$.

Here $B$ is any other map from at most $k$ pieces, and $A-B$ is the table of its misses. The double lines without a letter are the operator norm, the longest pull, and those with the small $F$ are the Frobenius norm. The letter $\mathbf u$ stands for a left strip of length $1$ and $\mathbf v^{\mathsf T}$ for an upper one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A piece | A strip at the left, a strip on top, one weight | Say something about the whole table with few numbers |
| The map $A_k$ | The valley as four blocks | Keep the coarse things, leave the fine ones |
| Cost | 17 numbers for each piece | See when it does not pay |
| Error | The grey bars that stayed at home | Know how wrong one is before one looks |
| Best | One ear is too few for two directions | Stop looking for better strips |
| Limits | The pond at 7 metres | Ask what the map is for |

## Think about it

1. A table has the singular values $10$, $3$, $1$ and $0.5$. You keep two pieces. How large is the error in the operator norm, and how large in the Frobenius norm?
2. A table has $200$ rows and $300$ columns. What do ten pieces cost? From how many pieces on does it no longer pay?
3. The machine $\begin{pmatrix}5&0\\0&5\end{pmatrix}$ is to be replaced by a single piece. Name a best one and its error. Is it the only one?

::: {.answers}
**Answers.** 1. In the operator norm $1$, the next singular value. In the Frobenius norm $\sqrt{1+0.25}\approx1.118$. 2. A piece costs $200+300+1=501$ numbers, and ten cost $5010$ instead of $60\,000$. With $119$ pieces one is still below $60\,000$, and with $120$ above it. 3. The piece $\begin{pmatrix}5&0\\0&0\end{pmatrix}$ has the error $5$. This is best, because the next singular value is $5$. The piece $\begin{pmatrix}0&0\\0&5\end{pmatrix}$ is just as good, so it is not the only one.
:::

## History notes

**A theorem from the study of the mind.** In September 1936 Carl Eckart and Gale Young published a paper of eight pages in the first volume of *Psychometrika*, a journal for measuring in psychology. The title says exactly what this tale is about: "The Approximation of One Matrix by Another of Lower Rank". Their matrix was a table of scores. In the summary they write that the problem always has a solution, and that it is "usually unique". The word "usually" is there for the case that we met with the five equal weights, where one can exchange two pieces and nobody notices.

*Source: C. Eckart and G. Young, "The Approximation of One Matrix by Another of Lower Rank", Psychometrika 1, 1936, pages 211 to 218, title page and summary.*

**Found before it was found.** The theorem carries the names of Eckart and Young, and G. W. Stewart calls this incorrect. Erhard Schmidt had proved it in 1907, in a work on integral equations. There a function of two variables stands in the place of the table, a valley with infinitely many fields, so to speak, and Schmidt asked how well one can put it together from a few pieces. Eckart and Young found the result again for tables of numbers. In 1960 Leon Mirsky showed that the same $A_k$ also wins by every other measure that does not change when one turns the arrows, and so by the nuclear norm of the third judge at the fair.

*Source: G. W. Stewart, "On the Early History of the Singular Value Decomposition", SIAM Review 35, 1993, pages 551 to 566.*
