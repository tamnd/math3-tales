---
title: The Two Secret Rooms of a Matrix
form: 2
quote: "I am in no hurry. It has only been impossible since Tuesday."
by: "The gentleman on the folding chair, beside the old machine"
---

The machine in Edmund's shed has three slots in front and two outlets at the back, and Oliver wanted to know what had become of the third number.

He had put in $3$, $2$ and $0$, and $3$ and $2$ had come out. He looked under the machine. He looked, after he had asked for permission, into Edmund's pockets. Then he put in $2$, $1$ and $1$, and again $3$ and $2$ came out. Now it was not only a number that was missing. Two different things had gone in, and nobody at the back could have told which of them it had been.

Edmund rubbed the brass plate with his sleeve until the rule could be read. The first outlet gives the first number plus the third, and the second outlet gives the second plus the third.

$$A=\begin{pmatrix}1&0&1\\0&1&1\end{pmatrix},\qquad A\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}x+z\\y+z\end{pmatrix}$$

So nobody had stolen the third number. It had been added to the two others, and there it was hard to see. Two questions are left, and they are the questions that Alice had brought from the builder. What can this machine build? And what does it lose?

![Figure 1. Two different inputs, and the same output.](figs/01-en.svg)

## What it can build

Put $1$ into the first slot and nothing into the others. Out comes $(1,0)$, and this is the first column of $A$. The second slot gives the second column $(0,1)$ in the same way, and the third slot gives $(1,1)$. We write columns lying down, to save paper. If all the slots are used, the results are added. We write $\mathbf x$ in bold for the whole input $(x,y,z)$, and then

$$A\mathbf x=x\,(1,0)+y\,(0,1)+z\,(1,1)$$

The columns are the bricks, then, and the slots say how many of each are laid. All that the machine can ever build is the span of its columns. This set is the first of its two rooms. It is called the **column space** of $A$ and written $C(A)$. It is a subspace, because each span is one. For the machine in the shed it is the whole plane, for the pair $(p,q)$ comes out when $(p,q,0)$ goes in.

Next to it stands an older machine, which Edmund's grandfather bought because the second half was cheaper.

$$B=\begin{pmatrix}1&2\\2&4\end{pmatrix}$$

Its second column is twice its first. Two bricks along one road build this road and nothing else, so $C(B)$ is the line through $(0,0)$ and $(1,2)$. What comes out of the second outlet is always twice what comes out of the first. Edmund keeps an order book for both machines.

| Order | Put into the machine $A$ | Put into the old machine $B$ |
|---|---|---|
| $(3,6)$ | $(3,6,0)$ | $(3,0)$ |
| $(3,5)$ | $(3,5,0)$ | cannot be made |
| $(0,0)$ | $(0,0,0)$ | $(0,0)$ |

The gentleman who had ordered a $(3,5)$ from the old machine offered to wait. He brought a folding chair and was very polite about it. But the equation $B\mathbf x=(3,5)$ is not one whose solution has not been found yet. It has no solution, since $5$ is not twice $3$. An equation $A\mathbf x=\mathbf b$ can be solved if $\mathbf b$ lies in $C(A)$, and otherwise it cannot. So the first room tells you before you sit down whether waiting is of any use.

![Figure 2. Left: the three columns of the machine A reach the whole plane. Right: the old machine B builds only a line, and the order (3, 5) lies beside it.](figs/02-en.svg)

## What it loses

Oliver meanwhile had put in $-1$, $-1$ and $1$, and the machine had given $0$ and $0$. He said that he had not done anything, and that the machine agreed with him.

Which inputs disappear like this? We need $x+z=0$ and $y+z=0$, so $x=-z$ and $y=-z$. These are the vectors $t(-1,-1,1)$, for each number $t$. The set of all inputs that give zero is the second room. It is called the **null space** of $A$ and written $N(A)$.

This is a kingdom too, and the three gates are quickly passed. Zero in gives zero out. For sums, look at the brass plate. If $(x,y,z)$ and $(x',y',z')$ go in as a sum, the first outlet gives $(x+x')+(z+z')$, which is the same as $(x+z)+(x'+z')$, and the second outlet does likewise. So $A(\mathbf u+\mathbf v)=A\mathbf u+A\mathbf v$, and if both parts give zero, their sum gives zero. In the same way $A(c\mathbf u)=c\,A\mathbf u$, and $c$ times zero is zero.

It looks like a room for things that do not matter. But look at the two inputs of this morning. Their difference is $(3,2,0)-(2,1,1)=(1,1,-1)$, and that is a member of the null space. This was no accident. Since $A(\mathbf u-\mathbf v)=A\mathbf u-A\mathbf v$, the outputs are the same if this is zero, and only then. So the machine confuses two inputs if their difference is in $N(A)$, and it confuses no others.

| $t$ | $(3,2,0)+t(-1,-1,1)$ | What comes out |
|---:|---|---|
| $-1$ | $(4,3,-1)$ | $(3,2)$ |
| $0$ | $(3,2,0)$ | $(3,2)$ |
| $1$ | $(2,1,1)$ | $(3,2)$ |
| $2$ | $(1,0,2)$ | $(3,2)$ |

This is more than Oliver had asked for. If you know *one* input for an order, and you know the null space, then you know *all* inputs for it. Add each member of the null space to the one that you have. You get no wrong input in this way, because the added part gives zero, and you miss none, because each other input differs from yours by such a part.

![Figure 3. The four inputs of the table, and the one output. From each to the next it is one step (−1, −1, 1).](figs/03-en.svg)

::: {.verse}
**Lost Property**

| I fed it three and two and nought,
|     And three and two came out.
| I fed it two and one and one.
|     It hummed and turned about,
|
| And gave me three and two again,
|     As if they were the same.
| It knew my face, as people do
|     Who have mislaid my name.
:::

The old machine shows it on flat paper. It gives zero if $x+2y=0$, which is the line of all $t(2,-1)$. The order $(3,6)$ is made by $(3,0)$, by $(1,1)$, by $(-1,2)$, and by each point of the line $x+2y=3$. This second line is the first one, pushed aside by the vector $(1,1)$. It does not go through zero, so it is no subspace. It is a shifted copy of one.

![Figure 4. The inputs of the old machine B. On the line through 0 everything gives (0, 0). On the shifted line everything gives (3, 6).](figs/04-en.svg)

And a machine that loses nothing? Zero is in each null space, since zero in gives zero out. If zero is alone in there, no two inputs are confused, and each order that can be made has exactly one input.

## Two rooms in two different houses

One might think that the two rooms lie side by side. But $N(A)$ is a set of inputs, which here have three numbers, and $C(A)$ is a set of outputs, which have two. For this machine they lie in two different worlds. Only a square machine such as $B$, with as many slots as outlets, has both rooms in one world, and even there they need not be the same line. Edmund's nephew built a tall machine with two slots and three outlets. It gives $x$, $x+y$ and $y$. It loses nothing, because if $x$ and $y$ are zero at the outlets, they were zero in the slots. But it cannot build everything, for its middle number is always the sum of the two others. It will never make $(1,0,1)$, because $0$ is not $1+1$.

| Machine | What it can build | What it loses |
|---|---|---|
| $A$, three slots and two outlets | the whole plane | the line of all $t(-1,-1,1)$ |
| $B$, the old one | the line of all $t(1,2)$ | the line of all $t(2,-1)$ |
| the bricks of William, $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | the whole plane | only $(0,0)$ |
| the tall one, $\begin{pmatrix}1&0\\1&1\\0&1\end{pmatrix}$ | a plane in space | only $(0,0)$ |

![Figure 5. The tall machine builds only the points of this plane. The order (1, 0, 1) floats two steps above it, and the point of the plane straight below is (1, 0, −1).](figs/05-en.svg)

## The cat on the weathercock

A camera is such a machine too, at least one that stands so far away that near things do not look bigger than distant ones. If it looks straight down on the yard, it takes a point $x$ steps to the east, $y$ steps to the north and $z$ steps up, and it gives $(x,y)$. Its null space is the line of all $(0,0,z)$. In Edmund's photograph from above, the cat and the weathercock are in one place, and Oliver concluded that the cat was sitting on the bird. In truth the cat was sitting at the foot of the pole, nine steps lower. Two points that differ by $(0,0,9)$ make the same picture.

A better lens does not help here, because the height never got into the picture. What helps is a second camera with another null space. One that stands in front of the yard gives $(x,z)$ and loses only the vectors $(0,y,0)$. What *both* cameras lose must lie in both null spaces, and there only $(0,0,0)$ is left. Together they lose nothing, and the place of the cat can be found. A hospital has a harder task, since it wants to know a whole body and not the place of one cat. So it takes pictures from many directions, but the idea is the same, for one picture finds what another has lost.

![Figure 6. The same yard from above and from the front. What one camera loses, the other one sees. (The animals are drawn from the side in both, or nobody would know them.)](figs/06-en.svg)

## The road so far

![Figure 7. From one lost number to two rooms.](figs/07-en.svg)

So nothing had become of the third number. It had gone into both the others, and what was lost was only the knowledge of how much of them it had been. Oliver wrote this on a label, for the shelf with lost property: *one line, direction $(-1,-1,1)$, to be fetched by the person who can say which $t$.*

Alice was still thinking about the two cameras. It was the first time that they had laid two subspaces side by side, and these two had shared nothing but the zero. What happens if two kingdoms want to become one?

## The mathematical secret

> **Definition.** Let $A$ be a matrix of real numbers with $m$ rows and $n$ columns. The **column space** $C(A)$ is the span of its columns, which is the set of all $A\mathbf x$ with $\mathbf x\in\mathbb R^n$. The **null space** $N(A)$ is the set of all $\mathbf x\in\mathbb R^n$ with $A\mathbf x=\mathbf 0$.
>
> **Theorem.** $C(A)$ is a subspace of $\mathbb R^m$, and $N(A)$ is a subspace of $\mathbb R^n$.
>
> **Theorem.** $A\mathbf x=\mathbf b$ has a solution exactly when $\mathbf b\in C(A)$. If $\mathbf p$ is one solution, then all solutions are the vectors $\mathbf p+\mathbf n$ with $\mathbf n\in N(A)$. The solution $\mathbf p$ is the only one exactly when $N(A)=\{\mathbf 0\}$.

How to read the signs: $\in$ means "is a member of". The number $n$ counts the slots, $m$ counts the outlets, and the letter $\mathbf n$ in bold is a vector of the null space.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Column space | Everything that can come out at the back | Know which orders can be made |
| $A\mathbf x$ mixes the columns | Each slot is one brick | See the outputs in the matrix itself |
| Null space | Three numbers in, and only zeros come out | Know what the machine cannot tell apart |
| All solutions | One input, and steps of $(-1,-1,1)$ from there | Find all answers when one is known |
| Only zero is lost | William's two bricks | Be sure that there is one answer only |
| Two cameras | The cat, the pole and the weathercock | Repair a loss with a second look from elsewhere |

## Think about it

1. The third slot of the machine $A$ is stuck at $4$. What must go into the two others, so that $(5,1)$ comes out?
2. Is there a matrix whose null space is empty?
3. Edmund changes the old machine $B$. From the second row he subtracts twice the first, and the matrix is now $\begin{pmatrix}1&2\\0&0\end{pmatrix}$. Which of the two rooms has changed?

::: {.answers}
**Answers.** 1. $x+4=5$ and $y+4=1$, so $x=1$ and $y=-3$. It is the solution $(5,1,0)$ plus $4$ times $(-1,-1,1)$. 2. No. $A\mathbf 0=\mathbf 0$ for each matrix, so $\mathbf 0$ is always in it. "Loses nothing" means that nothing else is in it. 3. The column space has changed. It was the line of all $t(1,2)$, and now it is the line of all $t(1,0)$. The null space is the same, because both matrices ask for $x+2y=0$. So row steps may be used to find $N(A)$, but not to read $C(A)$ from the result.
:::

## History notes

**An answer from the snow.** In 1955 the hospital physicist at the Groote Schuur Hospital in Cape Town resigned, and Allan Cormack, a lecturer at the university, was asked to look after the isotopes there for a day and a half a week. He did it for the first half of 1956. He saw how treatments with rays were planned, and he asked whether one can find what is inside a body from measurements outside it, if one knows for each straight line how much a ray loses on it. One such line is a machine that forgets where the loss took place. All lines together are enough, and he published a method in 1963 and 1964. There was "virtually no response", he said in his Nobel lecture. The most interesting request for a copy came from a Swiss centre for research on avalanches. The method would work for snow on mountains too, he added, if one could get the source or the detector into the mountain under the snow.

*Source: Allan M. Cormack, "Early two-dimensional reconstruction and recent topics stemming from it", Nobel lecture, 8 December 1979.*
