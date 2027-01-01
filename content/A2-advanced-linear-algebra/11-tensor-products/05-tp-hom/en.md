---
title: A Gauge Tied to an Arrow
form: 2
quote: "The scissors are inside the parcel. Please cut the string carefully."
by: "A note on a parcel"
---

The gauge could only tell how much, and the arrow could only tell where to. They lay on the two trays, and nothing happened.

The gauge shows $3x+y$ when it is given the push $(x,y)$. The arrow is $(1,2)$. The clerk had no list for the left tray and no custom for such a visit, so he took the string from the parcel and tied the gauge to the arrow. The rule for the string was his own. The gauge reads the push, and then as many copies of the arrow go out as the gauge shows.

| Push | The gauge shows | What goes out |
|---|:---:|---|
| $(1,0)$ | $3$ | $3\cdot(1,2)=(3,6)$ |
| $(0,1)$ | $1$ | $1\cdot(1,2)=(1,2)$ |
| $(1,1)$ | $4$ | $4\cdot(1,2)=(4,8)$ |
| $(1,-3)$ | $0$ | $0\cdot(1,2)=(0,0)$ |

![Figure 1. A gauge tied to an arrow. The push (1, 1) goes in, the number 4 runs along the string, and four copies of the arrow go out.](figs/01-en.svg)

## A machine made of two halves

So a push goes in and a push comes out. With twice the push, the gauge shows twice as much and twice as many copies go out, and sums go through as sums. The gauge and the arrow have become a linear machine. Its plate has the answers to $(1,0)$ and $(0,1)$ in its columns:

$$\begin{pmatrix}3\cdot1&1\cdot1\\3\cdot2&1\cdot2\end{pmatrix}=\begin{pmatrix}3&1\\6&2\end{pmatrix}$$

The clerk knew this table. It has every product of a number of the gauge, $3$ or $1$, with a number of the arrow, $1$ or $2$. That is a ticket, with the gauge on the left tray and the arrow on the right one. It is only turned over:

$$\text{ticket}\ \begin{pmatrix}3&6\\1&2\end{pmatrix}\qquad\text{plate}\ \begin{pmatrix}3&1\\6&2\end{pmatrix}$$

On the ticket each row belongs to a number of the gauge. On the plate each column does.

A gauge may lie on a tray, then. We know from Chapter 3 that the gauges for the pushes of a space $V$ can be added and multiplied by numbers, so they form a space of their own, the dual space $V^*$. The tray asks for no more than that. If $\alpha$ is a gauge on $V$ and $\mathbf w$ is an arrow of $W$, the pair has the ticket $\alpha\otimes\mathbf w$, and we read it as the machine that sends $\mathbf v$ to $\alpha(\mathbf v)\,\mathbf w$.

Such a machine is narrow. Whatever one pushes in, the answer lies on the line through $(1,2)$. And the pushes for which the gauge shows $0$ are lost.

![Figure 2. Left, the pushes: on each grey line the gauge shows one number. Right, the answers: all of them lie on one line. A push and its answer have the same colour.](figs/02-en.svg)

## How many ties make a machine?

Most machines are not so narrow. The plate with the rows $1,4$ and $2,3$ sends $(1,0)$ to $(1,2)$ and $(0,1)$ to $(4,3)$, and these are two different lines. No single tie can do that. Two can. One gauge shows only the first number of the push, and it is tied to the first column. The other shows only the second number, and it is tied to the second column.

$$\begin{pmatrix}1&4\\2&3\end{pmatrix}=\begin{pmatrix}1&0\\2&0\end{pmatrix}+\begin{pmatrix}0&4\\0&3\end{pmatrix}$$

![Figure 3. The machine is taken apart column by column. Each column is an arrow, and it is tied to the gauge that reads its place.](figs/03-en.svg)

The same works for each plate, with one tie for each column. So in finite dimension every linear machine is a sum of ties. How well do the two worlds fit, the tickets of a gauge and an arrow here, and the machines there? The rule "tie them" is linear in each half, so the promise on the wall makes it one linear map from tickets to machines. Let $\mathbf f_i$ be a vector of the basis of $W$. In the Works such a vector is called a rod, because one measures with it. A gauge that reads place $j$, tied to the rod $\mathbf f_i$, gives the plate with a single $1$ in row $i$ and column $j$. These tickets are a basis on the one side, those plates are a basis on the other. So the match is exact: each machine from $V$ to $W$ has one ticket in $V^*\otimes W$, and each ticket is one machine.

Often one can do with fewer ties than columns. By tale 11.3 the least number is the rank of the table, and this is the rank of the machine. That can save a lot of paper. A plate of size $40$ has $1600$ entries. If its rank is only $3$, then three gauges and three arrows say the same with $3\cdot(40+40)=240$ numbers. The singular value decomposition in our volume A1, Chapter 13, is a sum of this kind for real plates. It uses the least possible number of ties, and its arrows stand at right angles to each other.

On endless shelves one has to take care. Take the machine that changes nothing, on the space of all polynomials. Whatever a sum of five ties sends out is a combination of five polynomials. The machine that changes nothing has to send out $1,x,x^2,x^3,x^4$ and $x^5$, which are six independent ones. Five ties are too few, and any other finite number fails in the same way. So if the shelves of $V$ and of $W$ are both endless, only the machines of finite rank have a ticket. If one of the two is finite, every machine has one.

::: {.verse}
**How Long and Which Way**

| One knew the way, but not how long.
|     One knew how long, but not the way.
| A bit of string, not very strong,
|     Now holds the two, and there they stay.
|
| You push. The gauge calls out a three:
|     Three times the arrow makes its run.
| It calls a nought, and quietly
|     The arrow sits and sends out none.
:::

## The gauge reads its own arrow

Oliver bent the string round until the arrow pointed into its own gauge. The hand went to $3\cdot1+1\cdot2=5$.

Is one allowed to ask this? A ticket does not remember its two halves. The gauge $6x+2y$ with the arrow $(\tfrac12,1)$ makes the same plate, because a $2$ has crossed the counter. This time the gauge shows $6\cdot\tfrac12+2\cdot1=5$ again. It had to, since the rule "let the gauge read the arrow" is linear in each half. By the promise it is one linear gauge for tickets, and it does not see which pair somebody used. It is called the **contraction**.

On the plate the $5$ is not far to seek. The products $3\cdot1$ and $1\cdot2$ stand on the diagonal, $3+2$. For a sum of ties one adds the readings. The plate with the rows $1,4$ and $2,3$ was made of two ties. The first gauge reads $1$ from its arrow $(1,2)$, the second one reads $3$ from $(4,3)$, and $1+3=4$ is the sum of its diagonal too. So contraction is the good old **trace**.

![Figure 4. The string is bent round to a ring. No push goes in and none comes out, and what is left is a number.](figs/04-en.svg)

And now something can be seen that volume A1 had to calculate. Nobody needs rods in order to let a gauge read an arrow. So the trace cannot depend on the rods. Let us measure with the rods $(1,0)$ and $(1,1)$ in place of the old ones. The machine sends the first to $(3,6)=-3\,(1,0)+6\,(1,1)$ and the second to $(4,8)=-4\,(1,0)+8\,(1,1)$. All four entries of the plate are new, and the diagonal is not:

$$\begin{pmatrix}3&1\\6&2\end{pmatrix}\ \longrightarrow\ \begin{pmatrix}-3&-4\\6&8\end{pmatrix}\qquad 3+2=-3+8=5$$

The gauge must of course be able to read what goes out. If a machine takes pushes with two numbers and sends out pushes with three, the string cannot be closed, and there is no trace.

## The gauge in the middle

There was string left, so they tied a second pair, the gauge $x+y$ to the arrow $(1,-1)$, and let the first machine feed the second. The push $(1,0)$ makes the first gauge show $3$, and $(3,6)$ goes on to the second machine. Its gauge shows $9$, and $(9,-9)$ comes out.

It can be had in a shorter way. In the middle, where nobody outside looks, the second gauge meets the arrow of the first machine. It reads $1+2=3$ from it, once and for all. What is left is the first gauge, the last arrow and this $3$:

$$\begin{pmatrix}1&1\\-1&-1\end{pmatrix}\begin{pmatrix}3&1\\6&2\end{pmatrix}=3\cdot\begin{pmatrix}3&1\\-3&-1\end{pmatrix}$$

![Figure 5. Two machines, one after the other. The gauge of the second reads the arrow of the first, and only a number stays in the middle.](figs/05-en.svg)

That is why plates are multiplied as they are. The second machine has the plate on the left, and the first machine has the plate on the right. Cut the left plate into rows and the right one into columns. Each row is a gauge, each column is an arrow, and in the middle each of these gauges reads each of these arrows. The row $(1,1)$ reads $3+6=9$ from the column $(3,6)$, and $9$ stands in the upper left corner of the product. "Row times column" is a contraction.

## Euclid and the ring

A machine on a string is a bead with two ends. If two beads are threaded and the string is closed, one gets a ring with two readings on it. Our second gauge reads $3$ from the first arrow, and our first gauge reads $3\cdot1+1\cdot(-1)=2$ from the second. Together that is $3\cdot2=6$. Which machine comes first? A ring has no beginning, so nobody can say. Let $T$ be our first machine and $S$ the second. We have just written down $ST$, first $T$ and then $S$, and its trace is $9-3=6$. The other way round, $TS$ is

$$\begin{pmatrix}3&1\\6&2\end{pmatrix}\begin{pmatrix}1&1\\-1&-1\end{pmatrix}=\begin{pmatrix}2&2\\4&4\end{pmatrix}$$

with the trace $2+4=6$. The plates are different, and the ring is the same. If the machines are sums of ties, this happens for each tie of the one with each tie of the other. So $\operatorname{tr}(ST)=\operatorname{tr}(TS)$ holds for all machines in finite dimension that can feed each other.

Euclid the cat had been looking at the string for some time. The clerk threaded three beads: $A$ is the gauge $y$ tied to $(1,0)$, $B$ is the gauge $x$ tied to $(0,1)$, and $C$ is the gauge $x$ tied to $(1,0)$. Euclid gave the ring a push with his paw. The beads went round, and all the readings stayed as they were. Then he jumped, the string broke, and Oliver threaded the beads again as they came.

| Order | The three readings on the ring | Trace |
|---|:---:|:---:|
| $ABC$, $BCA$, $CAB$ | $1\cdot1\cdot1$ | $1$ |
| $BAC$, $ACB$, $CBA$ | $1\cdot0\cdot0$ | $0$ |

In the first ring $A$ reads the arrow of $B$, $B$ reads that of $C$, and $C$ reads that of $A$. In the second, $B$ reads the arrow of $A$, and there it finds a $1$. But $A$ now reads $(1,0)$ from $C$, and its gauge $y$ shows $0$. A ring may be turned, but one may not change its order. Two beads have only one order on a ring. With three beads there are two.

![Figure 6. The number between two beads is what the gauge of the one reads from the arrow of the next, going with the clock.](figs/06-en.svg)

## The road so far

![Figure 7. The road of this tale.](figs/07-en.svg)

On Monday the quarter turn was sent back, the hand with the $4$ beats. The customer wrote that it was a disappointing machine. It had no eigenvector, not a single line that it kept, and would they please repair it. But not one digit on its plate was to be changed. How does one repair a machine without touching it?

## The mathematical secret

> Let $V$ and $W$ be vector spaces over a field $F$, both of finite dimension.
>
> **Maps are tensors:** $V^*\otimes W\cong\operatorname{Hom}(V,W)$. The pure tensor $\alpha\otimes\mathbf w$ belongs to the map $\mathbf v\mapsto\alpha(\mathbf v)\,\mathbf w$. The least number of pure tensors for a map is its rank.
>
> **Contraction** is the linear map $V^*\otimes V\to F$ with $\alpha\otimes\mathbf v\mapsto\alpha(\mathbf v)$. For a map $T:V\to V$ it gives the **trace** $\operatorname{tr}T=\sum a_{ii}$, in every basis.
>
> **Composition** contracts the space in the middle: first $\alpha\otimes\mathbf w$, then $\gamma\otimes\mathbf u$, gives $\gamma(\mathbf w)\;\alpha\otimes\mathbf u$.
>
> **On a ring:** $\operatorname{tr}(ST)=\operatorname{tr}(TS)$ and $\operatorname{tr}(ABC)=\operatorname{tr}(BCA)=\operatorname{tr}(CAB)$. In general $\operatorname{tr}(ABC)\ne\operatorname{tr}(BAC)$.
>
> If $V$ and $W$ both have infinite dimension, only the maps of finite rank come from tensors.

How to read the signs: $\alpha$ and $\gamma$ are gauges, that is linear functionals. $V^*$ is the space of all gauges on $V$. $\operatorname{Hom}(V,W)$ is the space of all linear maps from $V$ to $W$. In a product such as $ST$ the machine on the right works first.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\alpha\otimes\mathbf w$ | A gauge tied to an arrow | The machines of rank $1$ |
| Sum of ties | Take the plate apart by columns | Each machine, in finite dimension |
| Least number of ties | Three gauges for a plate of $40$ | Rank, and less paper |
| Contraction | The gauge reads its own arrow | The trace, without rods |
| Composition | The gauge in the middle | Why rows meet columns |
| Ring | Euclid pushes, but must not jump | $\operatorname{tr}(ST)=\operatorname{tr}(TS)$ |

## Think about it

1. The gauge $x+2y$ is tied to the arrow $(3,-1)$. What is the plate, and what is its trace?
2. How many ties does one need at least for the machine that changes nothing on pushes with three numbers?
3. Alice looks for two plates $S$ and $T$ of size $2$, with real numbers, such that $ST-TS$ is the plate that changes nothing. Will she find them?

::: {.answers}
**Answers.** 1. The columns are $1$ and $2$ times the arrow, so the rows are $3,6$ and $-1,-2$. The gauge reads $3+2\cdot(-1)=1$ from its own arrow, and $3-2=1$ on the diagonal agrees. 2. Three. Everything must come out again, and two ties reach only what two arrows span. 3. No. $ST$ and $TS$ have the same trace, so $ST-TS$ has the trace $0$. The plate that changes nothing has the trace $2$.
:::

## History notes

**The second and the third.** Gibbs wrote two vectors side by side and called them a "dyad", and a sum of dyads was a "dyadic". In No. 115 of his printed notes for students he puts a multiplication sign into each dyad and gets a number, and he says that this number is "independent of the particular form in which the dyadic is expressed". No. 116 is the gauge in the middle: the product of two dyads is made of the first and the last of the four vectors, "multiplied by the direct product of the second and third".

*Source: J. W. Gibbs, "Elements of Vector Analysis", Nos. 115 and 116, in The Scientific Papers of J. Willard Gibbs, vol. 2, 1906.*

**The spoor of a machine.** The word "trace" is a translation. In German the number is called "die Spur", a relative of the English word "spoor" for the track of an animal. When H. L. Brose translated a book by Hermann Weyl on space, time and matter in 1922, he wrote "the trace (spur) of a matrix". Some English authors preferred the German word. A. C. Aitken still used "spur or trace" in 1956, and shortened it to sp.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (T)", MacTutor, University of St Andrews.*
