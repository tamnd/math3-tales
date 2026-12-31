---
title: Three Rods Change Places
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

Oliver said that nothing can stay here, since everything is moved. That was a good reason, and he was wrong.

| Push | After 1 beat | After 2 beats | After 3 beats | Sum of the three numbers |
|---|---|---|---|---:|
| (5, 3, 1) | (1, 5, 3) | (3, 1, 5) | (5, 3, 1) | 9 |
| (1, 1, 1) | (1, 1, 1) | (1, 1, 1) | (1, 1, 1) | 3 |
| (2, −1, −1) | (−1, 2, −1) | (−1, −1, 2) | (2, −1, −1) | 0 |

If three equal caps hang on the nails, nobody sees that they have moved. The push $(1,1,1)$ is kept, with the number $1$. And there is no other real line. A kept push is multiplied by some number at each beat, and after three beats it is back again. So the third power of this number is $1$, and among the real numbers only $1$ can do that. It leaves the push as it is, so $c=a$, $a=b$, $b=c$, and one is on the line of $(1,1,1)$ again.

The table shows a second thing that stays. The sum of the three numbers is the same in each line. If it is $0$ at the start, it is $0$ for ever. The pushes with the sum $0$ form a plane, and since the sum is the inner product with $(1,1,1)$, this is the plane at right angles to the kept line. The machine keeps the plane, although it moves the pushes in it.

![Figure 2. The kept line of (1, 1, 1) and the plane at a right angle to it. The three pushes in the plane come from the last line of the table.](figs/02-en.svg)

This is no luck of this one machine. If a normal machine $T$ keeps the line of a push $\mathbf u$, then so does its partner $T^{*}$, as we saw in the tale of the bread. Now take any push $\mathbf w$ at a right angle to $\mathbf u$. Then $\langle\mathbf u,T\mathbf w\rangle=\langle T^{*}\mathbf u,\mathbf w\rangle$, and $T^{*}\mathbf u$ is only a multiple of $\mathbf u$. So this is $0$, and the answer is at a right angle to $\mathbf u$ too.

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

A complex push has a real part and an imaginary part, and each part is a real push. She took the push for the last of the three numbers apart:

$$\mathbf z=\mathbf x+i\,\mathbf y,\qquad \mathbf x=(2,-1,-1),\quad \mathbf y=\sqrt3\,(0,1,-1).$$

There they were again, the two rods in the plane. They are at a right angle, and they are equally long, since $\mathbf y$ has the squared length $3\cdot2=6$ as well. The two missing lines had not run away. Each of them was the whole plane, folded into one complex line, and the second was the first with $-i$ in the place of $i$.

Must the two rods always be so well-behaved? For a real plate, yes, if it is normal. Together with $\mathbf z$ the push $\overline{\mathbf z}=\mathbf x-i\,\mathbf y$ is kept too, with the conjugate number. The two numbers are different, so the two pushes are at a right angle:

$$0=\langle\overline{\mathbf z},\mathbf z\rangle=\|\mathbf x\|^2-\|\mathbf y\|^2+2i\,\langle\mathbf x,\mathbf y\rangle.$$

A complex number is $0$ only if both its parts are $0$. The real part says that the lengths are equal, and the other part says that there is a right angle.

So each real normal machine is made of lines and planes. It stretches the lines. In each of the planes it is a block $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$, which turns the plane and stretches it equally in all directions. Its two complex numbers are $a+ib$ and $a-ib$.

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
| But ask where the casting runs quiet and straight:
|     It is there, on my line, it is found.
:::

## An egg with the numbers of a circle

Oliver now took all castings with the numbers $1+i$ and $1-i$ and put them into one crate, since they had the same numbers and so were the same. There were two.

$$N=\begin{pmatrix}1&-1\\1&1\end{pmatrix},\qquad E=\begin{pmatrix}2&-2\\1&0\end{pmatrix}.$$

Their numbers are the same indeed. In both the diagonal has the sum $2$ and the determinant is $2$, so both have the equation $x^2-2x+2=0$. The turner sent a round washer through each. The first came back round, larger and turned by half a right angle. The second washer came back as an egg, or, as Professor Abel put it, as an ellipse.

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

One thing was still to be learned from the three nails. Whoever divides three things into pairs has one left over. So a normal machine with three dials has at least one line, whatever planes it has. And a turn of space, which keeps all lengths and is no mirror, has a line on which nothing moves: if there is a plane with a turn in it, then the line that is left over must have the number $1$, for with $-1$ it would be a mirror after all. A ball that is rolled about for a whole day, and brought back to its place, has two opposite points that are where they were in the morning.

The turner hung up his cap. Then he pulled a box from under the bench, and there were three marked castings in it that belonged together. He had tea for one clamping only. Can one set-up be right for three machines?

## The mathematical secret

> **Real normal form:** let $T$ be a normal operator on a real inner product space of finite dimension. Then there is an orthonormal basis in which the matrix of $T$ has only blocks on its diagonal. Each block is a real eigenvalue, of size $1$, or a block $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ with $b>0$, of size $2$. The eigenvalues of this block are $a+ib$ and $a-ib$.
>
> **Turn and stretch:** $\begin{pmatrix}a&-b\\b&a\end{pmatrix}=r\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$ with $r=\sqrt{a^2+b^2}$.
>
> **The rest is kept too:** if a normal $T$ keeps the line of $\mathbf u$, it also keeps the room of all vectors orthogonal to $\mathbf u$.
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

**Who put two turns together.** Leonhard Euler showed that each turn of space has an axis. What comes out if one turn follows another about a different axis was still a hard question: there must be a new axis and a new angle, but which ones? In 1840 Olinde Rodrigues published a formula for it, found entirely by geometry. By trade he was a banker. In 1811 he had come first in the entrance examination of two famous schools in Paris and then entered neither of them. He gave money for the railways, wrote for mutual aid among workers, and said that women would one day win equality without any restriction. His formula begins with two axes and gives the third.

*Source: J. J. O'Connor and E. F. Robertson, "Olinde Rodrigues", MacTutor History of Mathematics.*
