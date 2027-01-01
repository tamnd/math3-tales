---
title: Cap, Square and Mug
form: 2
quote: "Of three brothers two always have each other to dance with. I hold the coats."
by: "The first rod, asked about its evenings"
---

At a quarter past nine the turner put a mug of tea on his head.

He has three nails in the wall and never looks at them. On the first hangs his cap, on the second the square, on the third his mug. That morning Oliver had tied the arm of a casting to the nails to see what the machine does, and at the first beat it had moved each thing one nail further, and the thing from the last nail to the first. The turner reached for the first nail as he had done for thirty years. The tea was only lukewarm, which he counted in Oliver's favour.

![Figure 1. The three nails before the first beat and after the first, the second and the third.](figs/01-en.svg)

It was the machine whose two missing lines nobody had found. It has three dials, and one beat, which is one use of it, makes $(c,a,b)$ out of the push $(a,b,c)$.

$$S=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix}$$

It bore the chalk mark, so it was normal, and by the spectral theorem of the last tale it had a set-up of kept lines at right angles. But the theorem needs complex numbers, and the dials here showed only real ones.

## What stays when all is moved

Oliver said that nothing can stay here, since everything is moved.

| Push | After 1 beat | After 2 beats | After 3 beats | Sum of the three numbers |
|---|---|---|---|---:|
| (5, 3, 1) | (1, 5, 3) | (3, 1, 5) | (5, 3, 1) | 9 |
| (1, 1, 1) | (1, 1, 1) | (1, 1, 1) | (1, 1, 1) | 3 |
| (2, −1, −1) | (−1, 2, −1) | (−1, −1, 2) | (2, −1, −1) | 0 |

If three equal caps hang on the nails, nobody sees that they have moved. The push $(1,1,1)$ is kept, with the number $1$. And there is no other real line. A kept push is multiplied by some number at each beat, and after three beats it is back again. So the third power of this number is $1$, and among the real numbers only $1$ can do that. It leaves the push as it is, so $c=a$, $a=b$, $b=c$, and one is on the line of $(1,1,1)$ again.

The table shows a second thing that stays. The sum of the three numbers is the same in each line. If it is $0$ at the start, it is $0$ for ever. The pushes with the sum $0$ form a plane, and since the sum is the inner product with $(1,1,1)$, this is the plane at right angles to the kept line. The machine keeps the plane, although it moves the pushes in it.

![Figure 2. The kept line of (1, 1, 1) and the plane at a right angle to it. The three pushes in the plane come from the last line of the table. The thin arrows 1, 2 and 3 are the directions of the three dials.](figs/02-en.svg)

Each normal machine does this. If a normal machine $T$ keeps the line of a push $\mathbf u$, then so does its partner $T^{*}$, as we saw in the tale of the bread. Now take any push $\mathbf w$ at a right angle to $\mathbf u$. Then $\langle\mathbf u,T\mathbf w\rangle=\langle T^{*}\mathbf u,\mathbf w\rangle$, and $T^{*}\mathbf u$ is only a multiple of $\mathbf u$. So this is $0$, and the answer is at a right angle to $\mathbf u$ too.

## Seen from the end of the rod

"Then go and stand at the end of the rod," said the turner, whose hair was nearly dry.

He meant that one should look along the line of $(1,1,1)$, straight down on the plane. There the push $(2,-1,-1)$ and its two answers are three arrows of the same length, each with the squared length $4+1+1=6$. The inner product of each two of them is $-3$, for example $2\cdot(-1)+(-1)\cdot2+(-1)\cdot(-1)=-3$. The inner product divided by the lengths is the cosine of the angle (A1, Chapter 1), and here it is $-\frac36=-\frac12$. That is an angle of $120$ degrees, a third of a full turn.

![Figure 3. The plane, seen from the end of the first rod. Each beat turns it by a third of a full turn.](figs/03-en.svg)

So the machine that moves caps is a turn. It lets one line stand and turns the plane around it. For the set-up the turner put the first rod on $(1,1,1)$ and the other two into the plane, along $(2,-1,-1)$ and $(0,1,-1)$. These three are at right angles to one another. He cut each to the length $1$, and then the plate reads

$$\begin{pmatrix}1&0&0\\0&-\tfrac12&-\tfrac{\sqrt3}2\\0&\tfrac{\sqrt3}2&-\tfrac12\end{pmatrix}.$$

In the upper corner is the kept line, a block of size $1$. Below it is a block of size $2$, a turn by $120$ degrees with its cosine $-\frac12$ and its sine $\frac{\sqrt3}2$. The other places are $0$. The plate is not diagonal, but it comes apart as far as real rods can take it.

![Figure 4. The same machine with the three nails as its dials and on the three rods of the turner. The numbers are rounded.](figs/04-en.svg)

## Where the two lines had gone

But the theorem had promised three lines, and Alice wanted to have them. Among the complex numbers there are three with the third power $1$. They are $1$ and the two numbers $-\frac12+\frac{\sqrt3}2i$ and $-\frac12-\frac{\sqrt3}2i$. These have the cosine and the sine of the turn in them.

A complex push has a real part and an imaginary part, and each part is a real push. She began a list with $2$ and multiplied twice by $-\frac12+\frac{\sqrt3}2i$. Then she gave it to the machine:

$$\mathbf z=(2,\,-1+\sqrt3i,\,-1-\sqrt3i),\qquad S\mathbf z=(-1-\sqrt3i,\,2,\,-1+\sqrt3i).$$

The answer is $-\frac12-\frac{\sqrt3}2i$ times the push. So $\mathbf z$ is on one of the missing lines. She took it apart:

$$\mathbf z=\mathbf x+i\,\mathbf y,\qquad \mathbf x=(2,-1,-1),\quad \mathbf y=\sqrt3\,(0,1,-1).$$

These are the directions of the two rods in the plane. They are at a right angle, and $\mathbf x$ and $\mathbf y$ are equally long, since $\mathbf y$ has the squared length $3\cdot2=6$ as well. Now she multiplied out $S\mathbf z=\left(-\frac12-\frac{\sqrt3}2i\right)(\mathbf x+i\,\mathbf y)$ and wrote the real part and the imaginary part in two lines:

$$S\mathbf x=-\tfrac12\,\mathbf x+\tfrac{\sqrt3}2\,\mathbf y,\qquad S\mathbf y=-\tfrac{\sqrt3}2\,\mathbf x-\tfrac12\,\mathbf y.$$

The numbers in these two lines are the two columns of the block in the plate of the turner. One kept complex line says as much as one real plane with its turn. The other missing line is that of $\mathbf x-i\,\mathbf y$, and it belongs to the same plane.

Are the two rods always at a right angle and equally long? For a real plate, yes, if it is normal. Together with $\mathbf z$ the push $\overline{\mathbf z}=\mathbf x-i\,\mathbf y$ is kept too, with the conjugate number. The two numbers are different, and then the two pushes are at a right angle, as we saw in the last tale:

$$0=\langle\overline{\mathbf z},\mathbf z\rangle=\|\mathbf x\|^2-\|\mathbf y\|^2+2i\,\langle\mathbf x,\mathbf y\rangle.$$

A complex number is $0$ only if both its parts are $0$. The real part says that the lengths are equal, and the other part says that there is a right angle.

If the number of $\mathbf z$ is $a-ib$, the same two lines read $T\mathbf x=a\mathbf x+b\mathbf y$ and $T\mathbf y=-b\mathbf x+a\mathbf y$. So the block is $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$. It turns the plane and stretches it equally in all directions, and its two complex numbers are $a+ib$ and $a-ib$.

What is left at right angles to such a plane is kept as well. The partner keeps $\mathbf z$ and $\overline{\mathbf z}$, so it keeps their plane, and the reason is then the same as for a line. The rest is a smaller normal machine, and one goes on with it. In the end each real normal machine has come apart into lines and planes. On each line it multiplies by a real number, which may also be negative or $0$.

![Figure 5. A normal machine with five dials may look like this in a good set-up: one line and two planes.](figs/05-en.svg)

::: {.verse}
**The First Rod**

| The nine o'clock whistle, the dance has begun,
|     And round go my brothers, the two,
| A third at each beat; and when three beats are done
|     They stand where they stood, and are through.
|
| There is nothing for me but to stand and to wait,
|     The rod that the others go round.
| But search the whole casting, both early and late:
|     I'm the line where no movement is found.
:::

## An egg with the numbers of a circle

Oliver now took all castings with the numbers $1+i$ and $1-i$ and put them into one crate, since they had the same numbers and so were the same. There were two.

$$N=\begin{pmatrix}1&-1\\1&1\end{pmatrix},\qquad E=\begin{pmatrix}2&-2\\1&0\end{pmatrix}.$$

Their numbers are the same indeed. In both the diagonal has the sum $2$ and the determinant is $2$, so both have the equation $x^2-2x+2=0$. The turner sent a round washer through each. The first came back round, larger and turned by half a right angle. The second washer came back long and narrow. "An egg," said Oliver. Exactly it is an ellipse.

![Figure 6. The circle of the pushes of length 1 (dashed) and the answers of N and of E. The dots belong together.](figs/06-en.svg)

| Push | Its squared length | Answer of $N$, squared length | Answer of $E$, squared length |
|---|---:|---:|---:|
| (1, 0) | 1 | 2 | 5 |
| (1, 1) | 2 | 4 | 1 |
| (−1, 1) | 2 | 4 | 17 |

The machine $N$ makes each square twice as large. The machine $E$ makes one push longer and another one shorter, so it is no turn with a stretch in any set-up at right angles. It never had the mark: at $(1,0)$ its partner answers $(2,-2)$ with the squared length $8$, and not $5$. The numbers tell what a normal machine does. For the others they tell only a part of it.

"You can't put a nut on an egg," said the turner, and he took the crate back.

## The road so far

![Figure 7. A real normal machine comes apart into lines and planes.](figs/07-en.svg)

One thing was still to be learned from the three nails. Whoever divides three things into pairs has one left over. So a normal machine with three dials has at least one line. Now take a turn of space. It keeps all lengths, and its determinant is $1$, since it is no mirror. Suppose first that it has a plane and a line. The block of the plane is a turn with the determinant $1$, so the line must have the number $1$. Otherwise it has three lines. Each has the number $1$ or $-1$, and the product is $1$, so there are two $-1$ or none, and at least one number is $1$. In both cases there is a line on which nothing moves. Roll a ball about for a whole day and bring it back to its place: two opposite points are where they were in the morning.

The turner hung up his cap. Then he pulled a box from under the bench, and there were three marked castings in it that belonged together. He had tea for one clamping only. Can one set-up be right for three machines?

## The mathematical secret

> **Real normal form:** let $T$ be a normal operator on a real inner product space of finite dimension. Then there is an orthonormal basis in which the matrix of $T$ has only blocks on its diagonal. Each block is a real eigenvalue, of size $1$, or a block $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ with $b>0$, of size $2$. The eigenvalues of this block are $a+ib$ and $a-ib$.
>
> **Turn and stretch:** $\begin{pmatrix}a&-b\\b&a\end{pmatrix}=r\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ with $r=\sqrt{a^2+b^2}$.
>
> **The rest is kept too:** if a normal $T$ keeps the line of $\mathbf u$, it also keeps the space of all vectors orthogonal to $\mathbf u$. The same is true for a plane that $T$ and $T^{*}$ both keep.
>
> **Euler's theorem:** each orthogonal $3\times3$ matrix with determinant $1$ has the eigenvalue $1$. So it is a turn about an axis.

| Real matrix | Blocks of size 1 | Blocks of size 2 |
|---|---|---|
| symmetric | any real numbers | none |
| skew-symmetric, $A^{T}=-A$ | only $0$ | turns by a right angle, with a stretch, $a=0$ |
| orthogonal, $A^{T}A=I$ | only $1$ and $-1$ | turns without a stretch, $a^2+b^2=1$ |

How to read the signs: $\theta$ is the angle of the turn and $r$ the factor of the stretch. $A^{T}$ is $A$ with rows and columns exchanged, and for a real matrix this is the adjoint. The determinant of a turn is $1$ and that of a mirror is $-1$. If $b$ were $0$, the block would be two equal lines, and if it were negative, one would exchange the two rods.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Kept line | Three equal caps on three nails | The first rod |
| Kept plane | The sum stays 0 | The rest is a smaller machine |
| One complex line is two real rods | Two equal rods at a right angle | Go from complex numbers to a real picture |
| Same numbers, other machine | A washer and an egg | Ask for the mark first |
| One is left over | Three things in pairs | Each turn of space has an axis |

## Think about it

1. A real normal machine with three dials has the numbers $2$, $1+i$ and $1-i$. Write its plate in a good set-up. Is it symmetric, skew or orthogonal?
2. Why does every skew machine with three dials send some push other than the vector $0$ to the vector $0$?
3. The machine $\frac13\begin{pmatrix}2&-1&2\\2&2&-1\\-1&2&2\end{pmatrix}$ keeps $(1,1,1)$ and all lengths. By which angle does it turn the plane? Follow the push $(2,-1,-1)$. What do two beats of it do?

::: {.answers}
**Answers.** 1. A block $2$ and a block $\begin{pmatrix}1&-1\\1&1\end{pmatrix}$. It is none of the three: it has a number that is not real, so it is not symmetric. It has the block $2$, so it is not skew. It makes the first rod longer, so it is not orthogonal. 2. Three is odd, so there is at least one block of size $1$, and for a skew machine it is $0$. 3. The push goes to $(1,1,-2)$. The inner product with $(2,-1,-1)$ is $2-1+2=3$, and $\frac36=\frac12$, so the angle is $60$ degrees. Two beats turn by $120$ degrees. The second beat leads to $(-1,2,-1)$, so they do what one beat of the machine with the nails does.
:::

## History notes

**Who put two turns together.** Leonhard Euler showed that each turn of space has an axis. What comes out if one turn follows another about a different axis was still a hard question: there must be a new axis and a new angle, but which ones? In 1840 Olinde Rodrigues published a formula for it, found entirely by geometry. By trade he was a banker. In his formula one puts in the two axes and the two angles, and it gives the third axis and the third angle.

*Source: J. J. O'Connor and E. F. Robertson, "Olinde Rodrigues", MacTutor History of Mathematics.*
