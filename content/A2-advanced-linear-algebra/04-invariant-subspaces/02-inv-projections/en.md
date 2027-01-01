---
title: Once Is as Good as Twice
form: 2
quote: "A tidy floor is a floor whose things are somewhere else."
by: "Notice by the wall of the Dark Works"
---

A fire door does not close on a chair. So the floor in front of the doors must be clear in the evening, and it never is. Somebody puts down a bucket for a moment, the moment gets longer, and after a year people walk around the bucket as if it had been built there.

For this the hall next door has a tidying machine. A lamp hangs on the long wall, and a place on the floor has two numbers. The first says how far along the wall it is, to the right of the lamp. The second says how far it is out from the wall. Rails lie across the whole floor, and all of them run aslant, along $(2,1)$: two steps to the right for each step out. When Dunmirra pulls the lever, a beam pushes each thing back along its rail until it touches the wall. There it may stay.

Alice still had her folded slip from the lunch, the one that keeps a number and throws the other away. She looked at the rails and had a suspicion.

## Where does the chair go?

A chair stands at $(3,2)$, so it is 2 steps out from the wall. On each step back towards the wall the rail takes it 2 steps to the left. The push therefore takes away $2\cdot(2,1)=(4,2)$, and the chair arrives at $(-1,0)$. A thing at $(x,y)$ is $y$ steps out, so the rule for all places is as follows. (It works behind the wall too, where $y$ is negative.)

$$(x,y)-y\,(2,1)=(x-2y,\,0)$$

| Thing | Stands at | The push takes away | Arrives at |
|---|---|---|---|
| Bucket | $(4,1)$ | $(2,1)$ | $(2,0)$ |
| Chair | $(3,2)$ | $(4,2)$ | $(-1,0)$ |
| Broom | $(0,1)$ | $(2,1)$ | $(-2,0)$ |
| Euclid the cat | $(5,0)$ | $(0,0)$ | $(5,0)$ |

Euclid was sitting against the wall already. The machine found nothing to correct in him.

![Figure 1. Each thing slides along a rail to the wall. The cat is there already.](figs/01-en.svg)

Now Alice was sure. Take the wall as one corridor and the rail through the lamp as another. These two lines have a direct sum, so each place has one slip. The slip of the chair is "−1 and 2", because $(3,2)=-1\cdot(1,0)+2\cdot(2,1)$. The machine keeps the first number and throws the second one away. It is her folded slip, built of iron. Slips can be added and stretched number by number, so the machine is a linear map. People call it the projection onto the wall along the rails.

## Once more, to be sure

Oliver was allowed to pull the lever. The bucket, the chair and the broom slid to the wall. He pulled it again, since he is thorough, and nothing moved. He pulled it ten more times. Nothing moved. Could he have known this before?

A thing at the wall has the second number 0, and the push takes away $0\cdot(2,1)$. So the second pull has no work to do. Let us call the machine $P$. Running it twice is written $P^2$, and so $P^2=P$. The plate says the same. (A plate is what the handbook calls a matrix, and rods are the vectors of a basis.) Its columns are the places where $(1,0)$ and $(0,1)$ arrive (A1, Chapter 3), and these are $(1,0)$ and $(-2,0)$:

$$P=\begin{bmatrix}1&-2\\0&0\end{bmatrix},\qquad \begin{bmatrix}1&-2\\0&0\end{bmatrix}\begin{bmatrix}1&-2\\0&0\end{bmatrix}=\begin{bmatrix}1&-2\\0&0\end{bmatrix}$$

An operator with $P^2=P$ is called a **projection**. (An operator is a linear map from a space to itself.) This is a strange definition. It says nothing about a wall, and nothing about rails. Might there be quite different machines that also do nothing the second time?

Suppose that somebody gives us such a $P$ and no drawing. Where would its wall be? It would be the set of the places where things arrive, that is, the image of $P$. And the rails? For a thing $\mathbf v$ the push takes away $\mathbf v-P\mathbf v$. Send this through the machine:

$$P(\mathbf v-P\mathbf v)=P\mathbf v-P^2\mathbf v=\mathbf 0$$

What is taken away goes to the lamp, so it lies in the kernel, the set of all vectors that $P$ sends to $\mathbf 0$. With the chair you can check it: $(4,2)$ arrives at $(4-4,0)$. So each $\mathbf v$ is the sum of $P\mathbf v$ in the image and $\mathbf v-P\mathbf v$ in the kernel. Is this splitting the only one? Think of a vector that lies in both. It has arrived already, so $P$ leaves it where it is. It is also in the kernel, so $P$ sends it to $\mathbf 0$. Then it was $\mathbf 0$ from the start, and the sum is direct:

$$V=\operatorname{im}P\oplus\ker P$$

So there are no others. Each operator that does nothing the second time has a wall, its image, and rails, its kernel, and it is the tidying machine for the two.

![Figure 2. The chair falls into two parts: the part at the wall, which the machine keeps, and the part along the rail, which it takes away.](figs/02-en.svg)

## What was taken away

A girl with a ledger stood by the lever and wrote down each push: bucket $(2,1)$, chair $(4,2)$. With the ledger one can put all things back where they stood. This is hardly needed, said Dunmirra. Somebody does it every morning without a ledger.

The ledger is a machine too. It turns $\mathbf v$ into $\mathbf v-P\mathbf v$, so it is $I-P$, where $I$ is the machine that leaves everything alone. It is also a projection, and only the parts are exchanged: it pushes onto the rail through the lamp, along the wall. One line shows it:

$$(I-P)^2=I-2P+P^2=I-P$$

On the wall $P$ stretches by 1, on the rail it stretches by 0. So if we measure with the rods $(1,0)$ and $(2,1)$, the plate of the machine is as plain as a plate can be. All that is hard in $P$ was in the choice of the two lines.

![Figure 3. The same machine with two sets of rods. On the right one rod lies along the wall and one along the rail.](figs/03-en.svg)

## One wall, four directions

The wall alone does not say where a thing will arrive. The rails could have been laid in another direction. Say that a trunk stands at $(2,2)$, and send it to the same wall four times:

| Rails along | The push takes away | The trunk arrives at |
|---|---|---:|
| $(0,1)$ | $(0,2)$ | $(2,0)$ |
| $(2,1)$ | $(4,2)$ | $(-2,0)$ |
| $(1,1)$ | $(2,2)$ | $(0,0)$ |
| $(-1,1)$ | $(-2,2)$ | $(4,0)$ |

![Figure 4. One wall, one trunk, four directions of the rails and four places at the wall.](figs/04-en.svg)

Only rails along the wall itself are of no use, because a thing would slide on them for ever and never arrive. Each other line through the lamp will do. Such a line is a **complement** of the wall: the two together reach the whole floor, and they share only the lamp. "The part of the trunk that lies at the wall" means nothing until somebody says which complement is used.

Does each subspace $U$ have a complement? In a space of finite dimension it is easy to build one. Choose rods for $U$ and add rods until the whole space is reached. The rods that were added span a complement. If the space has size $n$ and $U$ has size $m$, then $n-m$ rods were added, and by the count of tale 4.1 each complement of $U$ has this size. In a space without a finite basis one needs Zorn's lemma, the tool of Chapter 1, and with it a complement exists there too.

## The broom is farther away than before

Oliver had found a mistake, or so he thought. Before the push the broom stood 1 step from the lamp. After the push it lies at $(-2,0)$, 2 steps from the lamp. Should a tidied broom not be nearer?

::: {.verse}
**The Tidy Broom**

| A broom stood one step from the lamp.
|     "That broom is in the way!"
| The engine pushed, and off it went.
|     The broom had little say.
|
| It now lies two steps from the lamp,
|     Where nobody has been.
| It is no nearer than it was,
|     And yet the floor is clean.
|
| They pushed again. They pushed all night.
|     The broom lay where it lay.
| What has arrived against the wall
|     No push will push away.
:::

The machine brings things to the wall, and nobody said that this is nearer to the lamp. If the rails almost follow the wall, the way there becomes long. With rails along $(10,1)$ the broom would arrive at $(-10,0)$. You know this from your own shadow in the evening.

With one direction it is different. If the rails stand at a right angle to the wall, then $(x,y)$ goes to $(x,0)$. The square of its distance from the lamp was $x^2+y^2$, and now it is $x^2$. This never grows. It is the **orthogonal projection** that measured nearest points in A1, Chapter 10.

![Figure 5. The broom on two kinds of rails. The slanted rail takes it 2 steps from the lamp, the rail at a right angle takes it to the lamp itself.](figs/05-en.svg)

One can read the right angle from the plate. For the rails along $(0,1)$ the plate is $\begin{bmatrix}1&0\\0&0\end{bmatrix}$, and it does not change if one mirrors it in its main diagonal. The plate of $P$ does change, because $-2$ stands on one side and 0 on the other. This is a test for each projection on $\mathbb R^n$: it pushes at a right angle to its image if and only if $P^{\mathsf T}=P$.

Here is half of the reason. A dot product $\mathbf u\cdot\mathbf w$ is the row $\mathbf u^{\mathsf T}$ times the column $\mathbf w$. And a product is mirrored in the opposite order, so $(P\mathbf u)^{\mathsf T}=\mathbf u^{\mathsf T}P^{\mathsf T}$. So $P$ may go to the other side of the dot, if it is mirrored on the way:

$$(P\mathbf u)\cdot\mathbf w=\mathbf u^{\mathsf T}P^{\mathsf T}\mathbf w=\mathbf u\cdot(P^{\mathsf T}\mathbf w)$$

If $P^{\mathsf T}=P$, this is $\mathbf u\cdot(P\mathbf w)$. Now take $\mathbf u$ in the image and $\mathbf w$ in the kernel. What lies in the image has arrived already, so $P\mathbf u=\mathbf u$. And $P\mathbf w=\mathbf 0$. So $\mathbf u\cdot\mathbf w=(P\mathbf u)\cdot\mathbf w=\mathbf u\cdot(P\mathbf w)=0$, and this is a right angle. The handbook proves the other half.

When the push is at a right angle, no arrow in $\mathbb R^n$ gets longer. The two parts $P\mathbf v$ and $\mathbf v-P\mathbf v$ are then the short sides of a right triangle, and $\mathbf v$ is its long side.

## Three machines share the work

In the shaft with the three ramps there are three such machines. Each knows the slip with its three numbers. $P_1$ keeps the walk along the first ramp and drops the rest, $P_2$ keeps the walk along the second, $P_3$ the walk along the third.

| Place | $P_1$ keeps | $P_2$ keeps | $P_3$ keeps |
|---|---|---|---|
| $(2,3,5)$ | $(-1,0,0)$ | $(-2,-2,0)$ | $(5,5,5)$ |
| $(4,2,1)$ | $(2,0,0)$ | $(1,1,0)$ | $(1,1,1)$ |
| $(0,1,0)$ | $(-1,0,0)$ | $(1,1,0)$ | $(0,0,0)$ |

Add up a row, and the place is back. So $P_1+P_2+P_3=I$. And if $P_2$ gets what $P_1$ has kept, it finds nothing on its own ramp, so $P_2P_1$ sends everything to $\mathbf 0$. The same is true for each two different ones.

These two rules lead back to a direct sum. Suppose that three machines obey them. By the first rule each place is a sum of three parts, one from each machine. Could there be a second splitting $\mathbf v=\mathbf v_1+\mathbf v_2+\mathbf v_3$ of this kind? Send it through $P_1$. By the second rule $\mathbf v_2$ and $\mathbf v_3$ go to $\mathbf 0$. And $\mathbf v_1$ stays, because $\mathbf v_1=P_1\mathbf v_1+P_2\mathbf v_1+P_3\mathbf v_1$, and the last two are $\mathbf 0$. So $P_1\mathbf v=\mathbf v_1$. The first part is forced, and in the same way the other two.

![Figure 6. Three projections split the place (2, 3, 5). The three parts add up to it again.](figs/06-en.svg)

What is it good for? Whoever needs only one part of a vector lets one machine run, and need not find the whole slip first.

## The road so far

![Figure 7. From the rule P² = P to the wall, the rails and the family of machines.](figs/07-en.svg)

The fire doors closed that evening at the first try, and the bucket was sorely missed. Alice looked along the wall, where the things stood in a row and did not stir. Not many machines leave their things so quiet. Most of them move everything at each beat. But could there be a room in which things are moved about, beat after beat, and still never come out? One could close the door of that room while the machine runs.

## The mathematical secret

> Let $V$ be a vector space.
>
> A linear map $P\colon V\to V$ is a **projection** (or **idempotent**) if $P^2=P$.
>
> If $V=U\oplus W$, the map that sends $\mathbf u+\mathbf w$ to $\mathbf u$, with $\mathbf u\in U$ and $\mathbf w\in W$, is the projection onto $U$ along $W$. Its image is $U$ and its kernel is $W$. Conversely, each projection is of this kind: $V=\operatorname{im}P\oplus\ker P$, and each vector splits as $\mathbf v=P\mathbf v+(\mathbf v-P\mathbf v)$.
>
> $I-P$ is the projection onto $\ker P$ along $\operatorname{im}P$.
>
> A subspace $W$ with $V=U\oplus W$ is called a **complement** of $U$. Each subspace has a complement. If $V$ has finite dimension, each complement has dimension $\dim V-\dim U$.
>
> **At a right angle:** a projection $P$ on $\mathbb R^n$ is the orthogonal projection onto its image if and only if $P^{\mathsf T}=P$. Then no vector gets longer.
>
> **A family:** if $V=V_1\oplus\dots\oplus V_k$ and $P_j$ picks out the part in $V_j$, then $P_1+\dots+P_k=I$, and $P_iP_j=0$ for $i\ne j$. Conversely, if linear maps $P_1,\dots,P_k$ from $V$ to $V$ obey these two rules, then each of them is a projection, and $V=\operatorname{im}P_1\oplus\dots\oplus\operatorname{im}P_k$.

Read $\operatorname{im}P$ as "all vectors that arrive", and $\ker P$ as "all vectors that go to $\mathbf 0$". $I$ is the operator that changes nothing. $P^{\mathsf T}$ is the plate mirrored in its main diagonal. In $P_iP_j=0$ the 0 is the operator that sends everything to $\mathbf 0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Projection | The second pull of the lever moves nothing | To pick out one part of a vector |
| Image and kernel | The wall and the rails | To know everything about a projection |
| $I-P$ | The ledger with the pushes | To get the other part |
| Complement | Each direction of the rails except that of the wall | To complete a part to the whole space |
| Right angle | With rails at a right angle nothing gets farther from the lamp | To find the nearest place |
| A family of projections | Three machines, one for each ramp | To cut a space into parts and put it together |

## Think about it

1. The rails run along $(-1,1)$ onto the same wall. Where does the broom at $(0,1)$ arrive? Write down the plate. Does this machine push at a right angle?
2. On a single line, where a machine can only stretch by a number $p$, which machines are projections?
3. A plate has the rows $\frac13\ \frac13$ and $\frac23\ \frac23$. Check that it is a projection. Where are its wall and its rails? Does it make $(1,1)$ longer?

::: {.answers}
**Answers.** 1. The broom is 1 step out, so $(0,1)-(-1,1)=(1,0)$. In general $(x,y)$ goes to $(x+y,0)$, and the plate has the rows $1\ 1$ and $0\ 0$. It is not equal to its mirror image, so the push is not at a right angle. 2. The rule is $p\cdot p=p$, so $p=0$ or $p=1$: the machine that sends everything to the lamp, and the machine that does nothing. 3. Each entry of the square is easy to check, for example $\frac13\cdot\frac13+\frac13\cdot\frac23=\frac13$. The vector $(x,y)$ arrives at $\frac{x+y}{3}\,(1,2)$. So the wall is the line along $(1,2)$. The kernel is given by $x+y=0$, so the rails run along $(1,-1)$. And $(1,1)$ arrives at $\left(\frac23,\frac43\right)$. The square of its length was 2 and is now $\frac49+\frac{16}9=\frac{20}9$. It has become longer.
:::

## History notes

**A word for doing nothing twice.** The word "idempotent" is by Benjamin Peirce. He read his work on linear associative algebra to the National Academy of Sciences in Washington in 1870 and had it printed as a lithograph. There he says that a thing which gives itself as the result, when it is raised to a square or a higher power, may be called idempotent. After his death his son C. S. Peirce had the work printed again, in 1881.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (I)", MacTutor, University of St Andrews.*

**A German word that would not move.** In 1932 M. H. Stone wrote a book on linear transformations in Hilbert space, a kind of space in which one can measure angles and which may be endless. In the school of Hilbert such an operator was called an "Einzeltransformation". Stone found that the word had no graceful or apt translation into English, and he took "projection" instead, both for the image and for the operator.

*Source: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor, University of St Andrews.*
