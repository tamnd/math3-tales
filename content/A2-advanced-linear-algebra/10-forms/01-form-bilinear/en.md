---
title: Same Plate, Other Trade
form: 2
quote: "I have held up that machine for thirty years, and it has never once asked me what I think of it."
by: "The floor of Hall Ten"
---

The floor layer of the Dark Works spent her life on her knees, so she knew people by their shoes. "Good morning, brown laces," she said to Oliver. "You are standing on my wet cement."

She was laying the bed for a machine, and she wanted advice. On the machine there was a small brass plate with four numbers, which was nothing new. But another brass plate was screwed into the floor beneath, with the same four numbers, although nothing down there ever moved. On both plates stood

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}.$$

"One of us has made a copy too many," said the floor layer, and she looked reproachfully at the floor.

Alice, who had taken off her shoes to be on the safe side, stepped on it. To the left and right of the plate two brass soles lay on rollers, just far enough apart for two feet. Each could be pushed a little way in any direction. Between them was a dial. Alice pushed the left sole one step forward, and the hand of the dial stayed at 0. Then she pushed the right one, and the hand moved.

## One number for two arrows

The plate on the machine is known from the first chapter of this book. A push $\mathbf u$ goes in, and a push $A\mathbf u$ comes out. In this hall such a thing is called a **mover**. The thing in the floor lets two arrows in, one under each foot, and what comes out is no arrow. It is one number on a dial. The floor layer called it a **meter**.

![Figure 1. Above, one arrow goes in and one arrow comes out. Below, two arrows go in and one number comes out. Both plates have the same four numbers.](figs/01-en.svg)

Professor Abel lifted the brass lid. Under each sole were three gauges. The first reads the first number of the push, the second reads the second number, and the third reads the sum of both. The meter multiplies each left gauge by its partner on the right and adds the three products. Take $\mathbf u=(1,0)$ on the left and $\mathbf v=(1,1)$ on the right:

| Gauge | Left, for (1, 0) | Right, for (1, 1) | Product |
|---|---:|---:|---:|
| First number | 1 | 1 | 1 |
| Second number | 0 | 1 | 0 |
| Sum of both | 1 | 2 | 2 |
| **The dial** | | | **3** |

So the dial weighs the left push against the right one, gauge by gauge. Now do it with letters. The three products are $u_1v_1$, $u_2v_2$ and $(u_1+u_2)(v_1+v_2)$, and together they make

$$2u_1v_1+u_1v_2+u_2v_1+2u_2v_2.$$

Here are the four numbers of the plate! The number in row $i$ and column $j$ stands before $u_iv_j$. In the language of matrices this is $\mathbf u^{\mathsf T}A\mathbf v$. The small T lays the left arrow down as a row, as in A1.

What kind of rule is it? Alice held the left sole at $(1,0)$ and moved only the right one. The dial then shows $2v_1+v_2$, which is a linear functional, a gauge of Chapter 3. Add two pushes on the right, and the readings add. Double the push on the right, and the reading doubles. If the right sole is held, the same is true on the left.

![Figure 2. The left arrow is held at (1, 0). Right arrows that end on one line give the same reading, and the lines have equal distances.](figs/02-en.svg)

A rule $B(\mathbf u,\mathbf v)$ that takes two vectors, gives a number of the field and is linear in each place while the other is held is called a **bilinear form**. At home a form is a sheet of paper with blanks to fill in, and this one has two. It is not linear in both together. From $(1,0)$ and $(1,1)$ came $3$. If both arrows are doubled, the dial shows $12$, because each doubling counts for itself.

## Oliver saves a walk

Now the bed was finished, and it lay slantwise. So the workshop decided to measure with new **rods**. The old ones were $(1,0)$ and $(0,1)$. The new ones, written in old numbers, are $\mathbf r_1=(1,0)$ and $\mathbf r_2=(1,1)$. They are a basis, and a basis is a choice: no push changes because somebody else measures it, only its two numbers do.

The machine had its own mechanic, and he made its new plate as in Chapter 6 of A1. He sent each rod through the machine and wrote the result with the new rods. The first rod comes out as $(2,1)$, which is $\mathbf r_1+\mathbf r_2$. The second comes out as $(3,3)$, which is $3\mathbf r_2$. These are the columns:

$$\text{the mover, with new rods:}\quad\begin{pmatrix}1&0\\1&3\end{pmatrix}.$$

Oliver was to carry the plate down the ladder. On the way he had a thought. If two plates were equal before, they are equal afterwards! He had a copy made, screwed it into the floor and was home before tea.

The floor layer did not trust it, and she tried the arrow $\mathbf w=(2,1)$ under both feet. Before the change it had given $2\cdot4+2+2+2\cdot1=14$. With the new rods $\mathbf w$ is $\mathbf r_1+\mathbf r_2$, so it has the numbers $(1,1)$. Oliver's plate gives

$$1\cdot1+0\cdot1+1\cdot1+3\cdot1=5.$$

Nobody had touched the gauges, the soles or the arrow. A floor that says $14$ on Monday and $5$ on Tuesday, because somebody has bought new rods, measures nothing at all.

![Figure 3. One arrow and two pairs of rods. With the old rods it has the numbers 2 and 1, with the new ones 1 and 1. The arrow is the same.](figs/03-en.svg)

How does one find the right plate? Alice read once more what the four numbers mean. The number in row $i$ and column $j$ is what the dial shows when rod $i$ lies under the left foot and rod $j$ under the right. So she put the new rods under her feet, two at a time.

![Figure 4. Four readings with the new rods. They are the four numbers of the new plate.](figs/04-en.svg)

$$\text{the meter, with new rods:}\quad\begin{pmatrix}2&3\\3&6\end{pmatrix}$$

For $\mathbf w$ it gives $2+3+3+6=14$, as it should.

## Why the two trades have two rules

Oliver wanted to know what he had done wrong, for the plates really had been equal. The professor asked him to forget the slanted rods and to take two rods that are twice as long as the old ones.

With long rods every arrow gets half the numbers. For the mover this makes no difference. Its numbers go in halved, and what comes out should be halved too, so the old plate does it. For the meter two halved arrows go in. The product of two halves is a quarter. But what comes out is a reading, and nobody measured it with a rod. It must be the same as before. So the plate has to make up for a quarter:

$$\begin{pmatrix}2&1\\1&2\end{pmatrix}\ \text{stays, or becomes}\ \begin{pmatrix}8&4\\4&8\end{pmatrix}.$$

The difference is at the exit. The mover gives out an arrow, and an arrow is written down with rods. The meter gives out a reading, and it takes in two arrows instead of one.

Any new rods work in this way. Write them as columns into a matrix $P$. It is the dictionary of A1: if $\mathbf u'$ holds the new numbers of an arrow, then $P\mathbf u'$ gives the old ones. The mover needs the dictionary once going in and once, turned back, going out:

$$\text{mover:}\qquad P^{-1}AP.$$

The meter needs it for the left arrow and for the right one:

$$(P\mathbf u')^{\mathsf T}A\,(P\mathbf v')=\mathbf u'^{\,\mathsf T}\bigl(P^{\mathsf T}AP\bigr)\mathbf v'.$$

On the left we have used that a product changes its order when it is transposed: $(P\mathbf u')^{\mathsf T}=\mathbf u'^{\,\mathsf T}P^{\mathsf T}$. So the new plate is

$$\text{meter:}\qquad P^{\mathsf T}AP.$$

![Figure 5. The dictionary P stands at each place where an arrow goes in or comes out. A number needs none.](figs/05-en.svg)

With $P=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ this can be checked on a slip of paper:

$$\begin{pmatrix}1&0\\1&1\end{pmatrix}\begin{pmatrix}2&1\\1&2\end{pmatrix}\begin{pmatrix}1&1\\0&1\end{pmatrix}=\begin{pmatrix}2&3\\3&6\end{pmatrix}.$$

Two matrices that are joined by $P^{\mathsf T}AP$ with an invertible $P$ are called **congruent**. They are one meter in two pairs of rods. Similar matrices, joined by $P^{-1}AP$, are one mover.

::: {.verse}
**The Plate in the Floor**

| My brother takes an arrow, and
| An arrow leaves his other hand.
| He needs the dictionary twice,
| Once there, once back, to be precise.
|
| I weigh two arrows, day and night,
| The left one up against the right.
| Translate them both, and you are through:
| The reading needs no help from you.
:::

## What stays

Whoever changes rods should know what can be relied on. The professor drew a line down the middle of the blackboard.

| | The mover | The meter |
|---|---|---|
| Takes and gives | one arrow, one arrow | two arrows, one number |
| New plate | $P^{-1}AP$ | $P^{\mathsf T}AP$ |
| Determinant | stays at $3$ | times $(\det P)^2$, with long rods $3\cdot16=48$ |
| Eigenvalues $1$ and $3$ | stay | do not stay |
| Rank | stays | stays |
| Equal numbers on both sides of the diagonal | can get lost | stay |

With real numbers $(\det P)^2$ is positive, so the sign of the determinant stays too. And why does the rank stay? Some right arrows read $0$ with each left arrow. They do so in any rods, for a reading does not depend on rods. They form a space, and the rank is the number of rods minus the dimension of this space.

If $B(\mathbf u,\mathbf v)=B(\mathbf v,\mathbf u)$ for all pairs, the form is **symmetric**. This is a fact about the meter and not about its rods, and the plate shows it in each basis by its mirror image.

Why did nobody warn us in A1? There, in Chapter 12, all rods had the length $1$ and stood at right angles. For such rods $P^{\mathsf T}=P^{-1}$, and the two rules are one. Turn the old rods by a quarter turn to $\mathbf r_1=(0,1)$ and $\mathbf r_2=(-1,0)$. On the meter each of them reads $2$ with itself, and the two read $-1$ with each other. The machine sends $\mathbf r_1$ to $(1,2)=2\mathbf r_1-\mathbf r_2$ and $\mathbf r_2$ to $(-2,-1)=-\mathbf r_1+2\mathbf r_2$. So both trades get $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$. Oliver's shortcut is allowed for exactly such rods, and he made a note of it at once.

The dot product is a meter too, with the plate $\begin{pmatrix}1&0\\0&1\end{pmatrix}$. In the rods $(1,0)$ and $(1,1)$ its plate becomes $\begin{pmatrix}1&1\\1&2\end{pmatrix}$. People who study crystals use such plates, because the edges of a crystal often do not meet at right angles. With the plate they get true lengths out of slanted numbers. The arrow with the new numbers $3$ and $-1$ has the squared length $9-3-3+2=5$, and in old numbers it is $(2,-1)$ with $4+1=5$.

## A sole that nobody feels

In the store lay three more meters.

| Plate | Reading | What is odd about it |
|---|---|---|
| $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | $u_1v_1$ | $(0,1)$ gives $0$ with every arrow |
| $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ | $u_1v_1-u_2v_2$ | $(1,1)$ gives $0$ with itself, but $1$ with $(1,0)$ |
| $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ | $u_1v_1+2u_1v_2+u_2v_2$ | $(1,0)$ and $(0,1)$ give $2$, in the other order $0$ |

The first one has gone numb in one direction. A form for which some nonzero vector gives $0$ with every vector is called **degenerate**. This happens if and only if the determinant is $0$. For let $\mathbf v$ be the right arrow with $\mathbf u^{\mathsf T}A\mathbf v=0$ for every $\mathbf u$. With the first rod as $\mathbf u$ we read the first number of $A\mathbf v$, with the second rod the second number, so both are $0$ and $A\mathbf v=\mathbf 0$. On the left it is the same with $A^{\mathsf T}$, which has the same determinant. The second meter is not degenerate. An arrow may well read $0$ with itself and still be noticed by others. The third is not symmetric, so one has to say which foot is the left one.

## The road so far

![Figure 6. From two brass soles to the two rules of change.](figs/06-en.svg)

Oliver unscrewed his plate. The floor layer hung it on the wall as a picture, and in its place she put the right one, and under it, in small letters, the names of the rods.

Then she took a drawing out of her apron. It was the order for the next hall, and one of its numbers annoyed her so much that she had drawn a ring round it. The number stood beside the diagonal. If the plate of a meter depends on the rods, could one not look for rods with which such numbers are $0$?

## The mathematical secret

> **Bilinear form:** let $V$ be a vector space over a field $F$. A map $B$ that gives a number $B(\mathbf u,\mathbf v)$ of $F$ to each two vectors of $V$ is a bilinear form if it is linear in $\mathbf u$ for each fixed $\mathbf v$ and linear in $\mathbf v$ for each fixed $\mathbf u$.
>
> **Its matrix:** if $V$ has the basis $\mathbf r_1,\dots,\mathbf r_n$, then $a_{ij}=B(\mathbf r_i,\mathbf r_j)$, and $B(\mathbf u,\mathbf v)=\mathbf x^{\mathsf T}A\mathbf y$ for the coordinates $\mathbf x$ of $\mathbf u$ and $\mathbf y$ of $\mathbf v$.
>
> **Change of basis:** if the columns of $P$ are the new basis vectors in old coordinates, the matrix of a form becomes $P^{\mathsf T}AP$ (congruent), and the matrix of an operator becomes $P^{-1}AP$ (similar).
>
> **What stays:** congruent matrices have the same rank, and $\det(P^{\mathsf T}AP)=(\det P)^2\det A$. The form is degenerate if and only if $\det A=0$.

Read $a_{ij}$ as "rod $i$ on the left, rod $j$ on the right". The dimension must be finite here, because a plate has only finitely many rows. The definition itself works in every space. And if you forget which rule belongs to which trade, take rods of double length and ask what has to stay.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Bilinear form | Two soles and one dial | Compare two vectors |
| $a_{ij}=B(\mathbf r_i,\mathbf r_j)$ | Put the rods under your feet, two at a time | Read the plate off, with nothing to learn by heart |
| $P^{\mathsf T}AP$ | Two entrances, and a number at the exit | A meter in new rods |
| $P^{-1}AP$ | An entrance and an exit | A mover in new rods |
| $P^{\mathsf T}=P^{-1}$ | A quarter turn of the rods | When both rules agree |
| Degenerate | A sole that nobody feels | Find what a meter cannot see |

## Think about it

1. The new rods are three times as long as the old ones. What happens to the plate of the mover, and what to the plate of the meter?
2. Somebody swaps the two rods, so that $\mathbf r_1=(0,1)$ and $\mathbf r_2=(1,0)$. Which of our two plates $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ changes?
3. Why can no choice of rods turn a degenerate meter into one that is not degenerate? Answer once without any matrix.

::: {.answers}
**Answers.** 1. The mover keeps $\begin{pmatrix}2&1\\1&2\end{pmatrix}$. The meter gets nine times each number: $\begin{pmatrix}18&9\\9&18\end{pmatrix}$. 2. Neither. For the meter, both rods read $2$ with themselves and $1$ with each other, in whatever order they are named. For the mover, each rod is sent to twice itself plus the other. 3. If an arrow gives $0$ with every arrow, it does so whatever it is measured with, because readings do not depend on rods. With the matrix: $\det$ is multiplied by $(\det P)^2$, and $0$ stays $0$.
:::

## History notes

**Einstein needs a friend.** In August 1912 Albert Einstein came back to Zurich and could not get on with his theory of gravitation. He turned to Marcel Grossmann, whose careful lecture notes he had borrowed as a student. Grossmann showed him a calculus that Gregorio Ricci-Curbastro had worked out in Italy between 1884 and 1894, in studies of quadratic differential forms. In October Einstein wrote that he had never toiled so much, and that he had gained "enormous respect for mathematics". He had held its finer parts for "pure luxury" until then. In 1913 the first paper on the general theory appeared, the physics by Einstein and the mathematics by Grossmann. This calculus keeps a record, for each quantity, of the rule by which it changes when the rods change.

*Source: J. J. O'Connor and E. F. Robertson, "Marcel Grossmann" and "Gregorio Ricci-Curbastro", MacTutor.*
