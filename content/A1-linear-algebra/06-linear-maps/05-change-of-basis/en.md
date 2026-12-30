---
title: One Gate, Two Descriptions
form: 2
quote: "Every number in this plan is correct. Please lie down before you read it."
by: "The second draughtsman, from the hammock"
---

Professor Abel, the old mathematician who came to the shop on most evenings, read both plans, held them against the light, and asked in which corner of the workshop the draughtsmen had been sitting.

It was a strange question, but Edmund knew the answer, because he had paid for the furniture. The first draughtsman had sat on a chair with his back to the wall. The second had drawn everything from a hammock, which hung slantwise across the room from one corner to the other. Both had measured the same gate. Each plan was a matrix, like the ones on Alice's small paper:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}\qquad\text{and}\qquad B=\begin{pmatrix}3&0\\0&1\end{pmatrix}$$

Oliver tested them at once. He gave the arrow $(3,1)$ to the first plan and got $(7,5)$. He gave $(3,1)$ to the second plan and got $(9,1)$. "Two results, so two gates," he said, "and we have only paid for one." Edmund began to write a cheerful letter.

Is that right? Can one arrow come out of one gate at two different places?

## One arrow, two pairs of numbers

Alice lay down in the hammock. From there the floor looked different. The man in the hammock had not counted steps to the right and steps forward. His first step went along the hammock, and his second step went straight across it. On the floor these two are the arrows $\mathbf b_1=(1,1)$ and $\mathbf b_2=(1,-1)$. They are a basis too.

Now take the arrow that the wall calls $(3,1)$. From the hammock it is $2$ steps along and $1$ step across, because

$$2\,(1,1)+1\,(1,-1)=(3,1)$$

![Figure 1. One arrow on the floor. From the wall it is 3 and 1, from the hammock it is 2 and 1. The dashed lines on the right mark the steps of the hammock.](figs/01-en.svg)

The arrow has not moved. Only the numbers are different, because numbers count steps, and the two men use different steps. That was Oliver's mistake: he gave both plans the same numbers, and so he gave them two different arrows. In the hammock $(3,1)$ means $3(1,1)+(1,-1)$, and that is the arrow $(4,2)$ on the floor.

::: {.verse}
**The Hammock**

| "From here," said the man with his back to the wall,
| "I count three to the right, and then one, and that's all."
| "From here," said the man in the hammock, "I see
| Two steps along canvas, and one across me."
|
| They argued till supper. The arrow lay there
| And pointed as always between wall and chair.
:::

So we must translate before we compare. The hammock plan gets the hammock numbers $(2,1)$, and it answers $(6,1)$. That is an answer in hammock numbers. On the floor it means $6(1,1)+1(1,-1)=(7,5)$, which is the place that the first plan gave. Edmund tore up the letter.

| | From the wall | From the hammock |
|---|---|---|
| The arrow that goes in | $(3,1)$ | $(2,1)$ |
| The plan | $A$ | $B$ |
| The arrow that comes out | $(7,5)$ | $(6,1)$ |

## The interpreter

The translation can itself be written down as a matrix. Put the two hammock arrows into the columns, in the numbers of the wall:

$$P=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad P\begin{pmatrix}2\\1\end{pmatrix}=\begin{pmatrix}3\\1\end{pmatrix}$$

This is the **change of basis matrix**. It takes hammock numbers and gives wall numbers. Many people expect the opposite, since the hammock arrows are written in it. But look at what it does with $(2,1)$. It takes the first hammock arrow $(1,1)$ twice and the second one $(1,-1)$ once, and so it arrives at $(3,1)$, the place on the floor as the wall counts it.

For the way back we need the inverse matrix $P^{-1}$, which undoes what $P$ has done. Here it takes half the sum and half the difference of the two wall numbers. From $(3,1)$ it makes $\frac{3+1}{2}=2$ and $\frac{3-1}{2}=1$.

Now we can make one plan out of the other without going to the gate. Begin with hammock numbers. Translate them for the wall with $P$. Let the first plan $A$ do its work. Translate the answer back with $P^{-1}$. The matrix that acts first stands on the right, so

$$B=P^{-1}AP$$

![Figure 2. Two ways from the hammock numbers of an arrow to the hammock numbers of its result. Both end at (6, 1).](figs/02-en.svg)

So $P$ and $P^{-1}$ do the work of an interpreter between the two draughtsmen.

## Why anyone would lie in a hammock

Look at the second plan again. Its zeros say something. A step along the hammock comes out three times as long, in the same direction. A step across the hammock comes out as it was. That is the whole gate, and one can see it at a glance. In the first plan the two directions are mixed, and nobody would guess it from there.

![Figure 3. The steps of the wall both come out in a new direction. The steps of the hammock keep theirs.](figs/03-en.svg)

It also saves work. Suppose that ten such gates stand in a row. From the wall you must use the matrix $A$ ten times. From the hammock you multiply the first number ten times by $3$ and leave the second alone. So $(2,1)$ becomes $(2\cdot 59\,049,\ 1)$, since $3^{10}=59\,049$. Then you translate once, and the arrow is $(118\,099,\ 118\,097)$.

Often one goes the other way: the good basis is easy to see, and the plan for the wall is wanted. In the tailor's shop hangs a mirror along the slanted line $y=2x$. What does it do to an arrow? The arrow $(1,2)$ lies along the mirror and stays. The arrow $(-2,1)$ stands square to it and is turned round. These two are the good basis. For the plan of the wall we ask where $(1,0)$ and $(0,1)$ go. First we write $(1,0)$ in the good basis, then the mirror turns the second part round, and then we add up on the floor:

$$(1,0)=\tfrac15(1,2)-\tfrac25(-2,1)\quad\longrightarrow\quad\tfrac15(1,2)+\tfrac25(-2,1)=\left(-\tfrac35,\tfrac45\right)$$

In the same way $(0,1)=\frac25(1,2)+\frac15(-2,1)$ goes to $\frac25(1,2)-\frac15(-2,1)=\left(\frac45,\frac35\right)$. These are the two columns:

$$A=\frac15\begin{pmatrix}-3&4\\4&3\end{pmatrix}$$

The three steps were a translation, the work in the good basis, and a translation back. With $P$ for the matrix with the columns $(1,2)$ and $(-2,1)$, and $B$ for the plan in the good basis, they are $A=PBP^{-1}$.

![Figure 4. The slanted mirror. The arrow along it stays, the arrow square to it turns round.](figs/04-en.svg)

Not every gate has such a good hammock. A quarter turn leaves no direction of the plane as it was, so there is nothing for the hammock to lie along. Chapter 8 goes in search of good hammocks and says when there is one.

## False twins

Two square matrices $A$ and $B$ with $B=P^{-1}AP$ are called **similar**. They are plans of one gate, drawn from two places. What can be seen in both plans? Edmund compared them with a magnifying glass:

| | Plan $A$ | Plan $B$ | Compared |
|---|---|---|---|
| Single numbers | $2,1,1,2$ | $3,0,0,1$ | differ |
| Sum along the main diagonal | $2+2=4$ | $3+1=4$ | the same |
| Rank | $2$ | $2$ | the same |

The main diagonal is the slanting line from the top left to the bottom right, and the sum along it is called the **trace**. It is always the same in similar matrices, and so is the rank. For the rank the reason is short: it counts the directions that come out, and those belong to the gate and not to the paper. For the trace there is a small rule: $XY$ and $YX$ have the same trace. Try it with

$$X=\begin{pmatrix}1&2\\3&4\end{pmatrix}\qquad\text{and}\qquad Y=\begin{pmatrix}0&1\\5&1\end{pmatrix}$$

The trace of $XY$ is $(1\cdot0+2\cdot5)+(3\cdot1+4\cdot1)=17$, and the trace of $YX$ is $(0\cdot1+1\cdot3)+(5\cdot2+1\cdot4)=17$. They are the same four products, added in another order, and it is so for all square matrices. Now let $X$ be $P^{-1}$ and let $Y$ be $AP$. Then $P^{-1}AP$ has the same trace as $APP^{-1}$, and that is $A$, because $PP^{-1}$ changes nothing.

Edmund now wanted to put away all plans with the same trace and the same rank as one gate. Alice laid two of them on the table:

$$I=\begin{pmatrix}1&0\\0&1\end{pmatrix}\qquad\text{and}\qquad N=\begin{pmatrix}1&1\\0&1\end{pmatrix}$$

Both have trace $2$ and rank $2$. The first gate leaves everything in its place, and that looks the same from every hammock in the world: $P^{-1}IP=I$. The second gate moves $(0,1)$ to $(1,1)$. So they are two gates. If trace or rank differ, you surely have two gates. If they agree, you know nothing yet.

![Figure 5. False twins. Both matrices have trace 2 and rank 2, but only one of the gates moves the square.](figs/05-en.svg)

## The road so far

![Figure 6. Wall, hammock and the way between them.](figs/06-en.svg)

The bill was right. There is one gate, and there are two plans of it. Edmund pinned them side by side on the wall, with $P$ between them, and Alice added:

::: {.verse}
**The Interpreter**

| Translate the numbers, work the plan,
| Translate the answer: then you can
| Compare it with the other sheet,
| And at one place the two will meet.
| Two plans may differ, line by line,
| And yet describe one gate's design.
| But when their traces disagree,
| You have two gates there, certainly.
:::

That evening the cloakroom of the hall was full of coats, and on each coat there was a ticket. Edmund ran the whole cloakroom from his chair and looked at nothing but the tickets. When can one thing stand for another so well that nothing gets lost?

## The mathematical secret

> **Change of basis matrix.** Let $\mathbf b_1,\ldots,\mathbf b_n$ be a new basis of a space in which an old basis is in use. The matrix $P$ has the new basis vectors as columns, written in old coordinates. If $\mathbf c$ is the list of new coordinates of a vector and $\mathbf x$ the list of its old ones, then $\mathbf x=P\mathbf c$ and $\mathbf c=P^{-1}\mathbf x$.
>
> **Change of a matrix.** If a linear map of the space to itself has the matrix $A$ in the old basis, then in the new basis it has the matrix $B=P^{-1}AP$.
>
> **Similar matrices.** Square matrices $A$ and $B$ are similar if $B=P^{-1}AP$ for some invertible $P$. Similar matrices have the same trace and the same rank. The converse is false.

$P^{-1}$ is read "$P$ inverse". It is the matrix that takes back what $P$ does, and it exists here because each vector can be written in both bases in exactly one way. Invertible means that there is such a way back. If a map goes from one space to a different one, each side has its own basis and needs its own interpreter.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| New coordinates | One arrow, seen from the wall and from the hammock | Tell the arrow from its numbers |
| $P$ | The hammock arrows as columns | From new numbers to old ones |
| $P^{-1}AP$ | Translate, use the plan, translate back | Get a plan for another basis |
| A basis that fits | The hammock along which the gate only stretches | See what a gate does, and repeat it cheaply |
| Trace and rank | What both plans have in common | Prove that two gates differ |
| False twins | A square that stays and a square that leans | Remember that equal traces prove nothing |

## Think about it

1. A new basis is $(2,1)$ and $(1,1)$. Which new numbers has the arrow that the wall calls $(3,4)$?
2. The second draughtsman buys a hammock that is twice as long and counts with steps twice as long. What happens to the numbers of an arrow, and what happens to his plan of the gate?
3. Can $\begin{pmatrix}1&0\\0&2\end{pmatrix}$ and $\begin{pmatrix}1&0\\0&3\end{pmatrix}$ be two plans of one gate?

::: {.answers}
**Answers.** 1. We need $c_1(2,1)+c_2(1,1)=(3,4)$, so $2c_1+c_2=3$ and $c_1+c_2=4$. The difference gives $c_1=-1$, and then $c_2=5$. 2. If both steps are twice as long, all numbers of an arrow become half as large, because fewer steps are needed. The plan does not change. The numbers before the gate and the numbers after it are halved together, and a step along the hammock still comes out three times as long. 3. No. The traces are $3$ and $4$, and similar matrices have the same trace.
:::

## History notes

**The same operator.** When matrices were young, not everybody saw that a matrix and a gate are two things. In 1891 a paper by Carvallo said it in one sentence: if one changes the coordinate system, one obtains "a different matrix to represent the same vector function, but the same operator". Operator is the word there for what we call a gate. The matrix is what the draughtsman brings home, and it depends on where he sat.

*Source: J. J. O'Connor and E. F. Robertson, "Abstract linear spaces", MacTutor History of Mathematics Archive.*

**A spacecraft without an interpreter.** On 23 September 1999 the Mars Climate Orbiter reached Mars, and its signal was lost. The board that looked for the cause found that one computer file gave its numbers in pound-seconds, while the program that read them expected newton-seconds. The two differ by a factor of $4.45$. The spacecraft had been meant to pass the planet at a height of $226$ kilometres. The later estimate was $57$. The numbers were good, but they had been read in the wrong steps, as when Oliver gave the numbers of the wall to the plan of the hammock.

*Source: Mars Climate Orbiter Mishap Investigation Board, Phase I Report, NASA, 10 November 1999.*
