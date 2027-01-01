---
title: Square Corners First
form: 2
quote: "I can draw a circle too, but people do not hang you on a nail for that."
by: "The square, to the compasses"
---

Above the lathe there hung a lamp, a square and a sentence. The square was a tool with two steel arms that meet at a right angle, and it had a nail to itself, as a grandfather has in other people's houses. The sentence was written on the wall in chalk: *Square corners first.* It had been wiped off by sleeves and written again so many times that the wall was hollow there.

Under the lamp the turner was eating his bread. This was the turning shop of the Dark Works, and on the shelves lay castings, which had come from the foundry as rough and grey as potatoes. Each casting was a small machine. Before one can turn a thing on a lathe one must clamp it, and the turner had a casting on his bench that he could clamp in only one place. He had looked at it for an hour, and now he had begun to look at Oliver.

## A line that the machine keeps

The machine had two dials and a brass plate:

$$A=\begin{pmatrix}1&1\\-1&3\end{pmatrix}$$

Whoever knocks on such a machine gives it a push, which is a list of two numbers, and the dials show the answer. The first column of the plate is the answer to the push $(1,0)$ and the second is the answer to $(0,1)$. Each other push is made of these two, so its answer is too. The push $(2,1)$, for instance, is twice the first and once the second, and its answer is $2\cdot(1,-1)+(1,3)=(3,1)$.

The turner clamps a casting between rods. A **rod** is a push that somebody has chosen to measure with. With two dials one needs two rods in different directions, and then each push is so much of the first and so much of the second. Two such rods are a basis, and in the turning shop a basis is called a **set-up**. Somebody chooses it, and this somebody is then to blame.

The best rod lies on a line that the machine keeps. For a push on this line the answer lies on the same line. The push only becomes longer or shorter, or is turned right round, and the whole machine is one number along this line. Such a push is an eigenvector and the number is its eigenvalue. If there are two such lines, one puts a rod on each and the work is done.

Oliver was sure that every machine with two dials has two such lines, and that one only has to look long enough. He took off his jacket and began to knock.

| Push | Answer | What happened to the arrow |
|---|---|---|
| (1, 0) | (1, −1) | turned to the right |
| (0, 1) | (1, 3) | turned to the right |
| (2, 1) | (3, 1) | turned to the right |
| (1, 2) | (3, 5) | turned to the right |
| (1, −1) | (0, −4) | turned to the right |
| (1, 1) | (2, 2) | kept, two times as long |

![Figure 1. Eight pushes (blue) and the directions of their answers (orange). The arrows show directions, not lengths. Six answers are turned to the right. On the dashed line push and answer lie on each other.](figs/01-en.svg)

By noon he had one line, that of $(1,1)$, and a blister. Alice asked the plate instead. A push $(x,y)$ has the answer $(x+y,\,-x+3y)$. If the line is kept, the answer has the same proportions as the push, so $(x+y)\,y=(-x+3y)\,x$. Put all of it on one side, and it becomes

$$x^2-2xy+y^2=(x-y)^2=0.$$

A square is $0$ only if $x=y$. So there is one kept line and no second one, however long one knocks.

## Two rods that stand too close

Oliver did not come back from his work without a second rod. The push $(99,100)$ has the answer $(199,201)$, and that is very nearly the same direction. He clamped the machine between $(1,1)$ and $(99,100)$ and stepped back. The two rods stood so close together that the turner took them for one and hung his cap on it.

They are a basis. But look what they make of the small push $(0,1)$. To reach it, one must take the second rod once and the first rod $-99$ times:

$$(0,1)=(99,100)-99\cdot(1,1)$$

A push of length $1$ falls into two pieces that are each about $140$ long and nearly cancel. If somebody reads one of them wrong by one part in a hundred, the mistake is larger than the push.

![Figure 2. Left: the rods of Oliver, drawn with the same length. Right: the first rod, and a second one that was put there with the square.](figs/02-en.svg)

"Pretty," said the turner. "Now give me my cap." He took the square from its nail, laid one arm along $(1,1)$, and put the second rod where the other arm was. That is the direction of $(-1,1)$. He made both rods $1$ long. A rod $(1,1)$ has the length $\sqrt2$ by Pythagoras, so he divided:

$$\mathbf q_1=\tfrac1{\sqrt2}(1,1),\qquad \mathbf q_2=\tfrac1{\sqrt2}(-1,1).$$

Such a set-up is called **orthonormal**: its rods stand at right angles to each other, and each has the length $1$. With it no piece of a push is ever longer than the push, because the push is the long side of a right-angled triangle.

But the machine does not keep the second rod. Oliver pointed this out at once.

## The plate for the new rods

What the machine does to the second rod can be asked with one knock. The push $(-1,1)$ has the answer $(0,4)$. Now read this answer with the new rods. It is made of both of them, and each of them twice:

$$(0,4)=2\cdot(1,1)+2\cdot(-1,1).$$

The factor $\frac1{\sqrt2}$ stands on both sides and changes nothing. So somebody who knows only the new rods writes another plate for the same machine:

$$T=\begin{pmatrix}2&2\\0&2\end{pmatrix}$$

![Figure 3. The answer (0, 4) to the push (−1, 1) is made of two steps along the first rod and two steps along the second.](figs/03-en.svg)

The first column says: the first rod comes back doubled. The second says: the second rod comes back doubled and drags two of the first along. The $0$ in the lower corner is what the kept line has given us. A plate with nothing but $0$ below its main diagonal is called **upper triangular**, and with such a plate one can calculate from the bottom to the top. Suppose that the readings $(4,2)$ have come out, and somebody asks what went in. The last line says that twice the second number is $2$, so it is $1$. Then the first line says that twice the first number and $2$ make $4$, so the first number is $1$ too.

Alice tested the new plate on the push $(0,1)$. It is $\frac12(1,1)+\frac12(-1,1)$. A rod of length $1$ is only $\frac1{\sqrt2}$ of $(1,1)$, so one needs more of it, and the readings along $\mathbf q_1$ and $\mathbf q_2$ are both $\frac{\sqrt2}2$, about $0.71$. The plate $T$ makes $2\sqrt2$ and $\sqrt2$ of them, about $2.83$ and $1.41$. On the old dials this is

$$2\sqrt2\,\mathbf q_1+\sqrt2\,\mathbf q_2=2\cdot(1,1)+1\cdot(-1,1)=(1,3),$$

and that is what they had shown in the morning.

![Figure 4. Two ways to the same answer. The upper way uses the old plate, the lower way goes through the readings along the new rods, rounded to two places.](figs/04-en.svg)

The lower way in Figure 4 can be written in one line. Put the rods as columns into a matrix $Q$. Then $Q$ leads from the readings along the rods to the old dials. The way back is $Q^{*}$, the adjoint of $Q$, because each entry of $Q^{*}\mathbf v$ is the inner product of one rod with $\mathbf v$, and with rods of length $1$ at right angles that is the reading. (For real numbers $Q^{*}$ is $Q$ with its rows and columns exchanged.) So

$$A=Q\,T\,Q^{*}$$

and one reads it from the right: measure with the rods, use the simple plate, go back to the dials.

## One dial fewer after each rod

"With two dials that is a trick," said Oliver. "The next one will have three."

The turner went to the shelf and got one with three. He looked for one kept line and put the first rod on it. Everything at a right angle to this rod is a room with only two dimensions. The machine need not keep this room, for its answers can lean over towards the first rod. He wrote down in the top row how far they lean, as with the $2$ in the upper corner of $T$, and did not look at that part any more. What was left was a smaller machine on a room with two dimensions, and with that he began again. So the second rod lies on a line that the smaller machine keeps. The whole machine need not keep it, for there the second rod may lean on the first.

![Figure 5. Three dials. After each rod the rest is a smaller machine. A star is a number that can be anything.](figs/05-en.svg)

So it goes on with any finite number of dials. Each rod costs one dimension, and after the last rod nothing is left. In the finished plate all the places below the diagonal are $0$.

The diagonal has the eigenvalues, each one as often as it is a root of the characteristic polynomial. This polynomial is the determinant of $\lambda I-T$, and it is the same for every set-up. For a triangular plate the determinant is the product of the numbers on the diagonal, here $(\lambda-2)(\lambda-2)$. So the number $2$ stands there twice, although there was only one line for it.

::: {.verse}
**The Turner's Rule**

| Find me one line that the engine will keep,
|     And that is the place for rod one.
| The next must be square to it, slanting or steep,
|     And then all the clamping is done.
|
| It need not be kept, and it need not be neat,
|     It may lean on the first, if it must.
| But the first never leans on the second one's feet,
|     And that is a zero to trust.
:::

One question is open: is there always a first line to begin with? Take the quarter turn, which sends $(1,0)$ to $(0,1)$ and $(0,1)$ to $(-1,0)$. It turns every arrow by a right angle, so among the real numbers it keeps no line at all, and the turner cannot even begin. With the turning numbers, which other people call complex, he can. The number $i$ is itself a quarter turn, for $i\cdot i=-1$. The push $(1,-i)$ has the answer $(i,1)$, and this is $i$ times the push. The push $(1,i)$ comes back multiplied by $-i$.

Are these two at a right angle? For complex lists the ruler of Chapter 8 takes the first list with its conjugates, so that $-i$ becomes $i$. The two pushes give $1\cdot1+i\cdot i=0$, so yes.

| The quarter turn | Kept lines | Plate on the best set-up at right angles |
|---|---|---|
| with real numbers | none | it stays $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ |
| with complex numbers | those of $(1,-i)$ and $(1,i)$ | $\begin{pmatrix}i&0\\0&-i\end{pmatrix}$ |

Over the complex numbers each polynomial has a root, so the characteristic polynomial has one, and this gives the first line, whatever the machine is. (That each polynomial has a root is the fundamental theorem of algebra. We take it on trust here, and the later volume A3 will prove it.)

If all the eigenvalues of a real plate are real, as with our $2$ and $2$, the real numbers are enough. The polynomial of the whole machine is $\lambda-\lambda_1$ times the polynomial of the smaller one. So the smaller machine has only real eigenvalues too, and there is a real line for each rod.

## The 2 that would not leave

Oliver was still not content with the $2$ in the upper corner. If the lower corner could be made $0$, he thought, one only had to turn the rods a little further to get rid of the other corner as well. He turned them by some degrees and read the plate again. The $2$ had become smaller. But now there was something in the lower corner.

| First rod along | Plate | Sum of the squares of its four numbers |
|---|---|---:|
| (1, 0) | $\begin{pmatrix}1&1\\-1&3\end{pmatrix}$ | 1 + 1 + 1 + 9 = 12 |
| (3, 4) | $\begin{pmatrix}2.28&1.96\\-0.04&1.72\end{pmatrix}$ | 5.20 + 3.84 + 0.00 + 2.96 = 12.00 |
| (1, 1) | $\begin{pmatrix}2&2\\0&2\end{pmatrix}$ | 4 + 4 + 0 + 4 = 12 |

The sum in the last column stays the same. Here is the reason. The sum of the squares in one column is the squared length of this column, and $Q^{*}$ keeps all lengths, so $Q^{*}A$ has the same sum as $A$. For the $Q$ on the other side the same is true with the rows. So $Q^{*}AQ$, which is the new plate, has the sum of $A$.

![Figure 6. The squares of the four numbers for the three set-ups. They change places, and their sum is 12 each time.](figs/06-en.svg)

If the lower corner is $0$, the diagonal has the eigenvalues, and their squares use up $4+4=8$ of the $12$. The other $4$ must go somewhere, and there is only the upper corner. So the size of the $2$ was decided before anybody touched a rod. If nothing is left for the corner, the machine comes apart completely along right angles.

## The road so far

![Figure 7. From one kept line to the finished plate.](figs/07-en.svg)

The turner clamped his casting, put on his cap, and wiped the bread from the square. Then he nodded towards the shelf. Some of the castings there, he said, stand without a number in the upper corner either. They can be taken apart completely, and with right angles only. He had never marked them.

Must one clamp each casting on the shelf to find out which ones these are? Or can one hear it from outside, with a knock?

## The mathematical secret

> **Schur form:** a square matrix $A$ is in Schur form when it is written as $A=QTQ^{*}$, where $Q$ is unitary, that is $Q^{*}Q=I$, and $T$ is upper triangular.
>
> **Schur's theorem:** each operator on a complex inner product space of finite dimension has an orthonormal basis in which its matrix is upper triangular. So each complex square matrix has a Schur form.
>
> **The diagonal of $T$** has the eigenvalues, each as often as it is a root of the characteristic polynomial. Their order can be chosen.
>
> **The sum of squares:** $\displaystyle\sum_{j,k}|a_{jk}|^2=\sum_{j}|\lambda_j|^2+\sum_{j<k}|t_{jk}|^2$.
>
> **Over the real numbers** the theorem holds for the matrices with only real eigenvalues, with a real $Q$.

How to read the signs: the columns of $Q$ are the rods, and $Q^{*}$ is $Q$ with rows and columns exchanged and each number replaced by its conjugate. A matrix with $Q^{*}Q=I$ is called unitary, or orthogonal if it is real. It keeps all lengths. The number $a_{jk}$ stands in row $j$ and column $k$ of $A$, and $j<k$ means the places above the diagonal. The bars $|\ |$ mean the size of a complex number. The Schur form is not unique, for the rods can be taken in another order, and the numbers above the diagonal then change. The sum of their squares does not.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Kept line | The one arrow that is not turned to the right | Put the first rod somewhere useful |
| Orthonormal set-up | The square on its nail | No piece is longer than the push |
| Upper triangular plate | The second rod leans on the first | Calculate from the bottom to the top |
| Schur's theorem | One dial fewer after each rod | A set-up for each complex machine |
| Sum of squares | Twelve stays twelve | Know what no turning of rods can remove |

## Think about it

1. The plate $\begin{pmatrix}0&0\\1&0\end{pmatrix}$ is not upper triangular. Which rods must one take, and in which order, to make it so?
2. Why can the turner always begin if a real machine has three dials, even without complex numbers? And why does this not always help him with the second rod?
3. Suppose that a machine has the plate $\begin{pmatrix}2&1\\1&2\end{pmatrix}$. What does the sum of squares say about its upper corner in a Schur form, if you know that the eigenvalues are $3$ and $1$?

::: {.answers}
**Answers.** 1. The old rods $(0,1)$ and $(1,0)$, in this order. The machine sends $(0,1)$ to the vector $0$ and $(1,0)$ to $(0,1)$, so the plate becomes $\begin{pmatrix}0&1\\0&0\end{pmatrix}$. 2. The characteristic polynomial then has the degree $3$, and the curve of such a polynomial comes from one side of the axis and ends on the other, so it has a real root and there is a real kept line. The rest is a machine with two dials, and this can be a quarter turn. 3. The sum of the squares of the entries is $4+1+1+4=10$, and the eigenvalues use $9+1=10$. Nothing is left for the corner, so it is $0$.
:::

## History notes

**The man at the far end of the hall.** The theorem has its name from Issai Schur, who taught in Berlin for many years. His lectures were prepared with great care, and they were popular. Walter Ledermann remembered an algebra course with about $400$ students in the hall. If he could only get a seat at the back, he used a pair of opera glasses to see something of the speaker. In 1935 the National Socialists took Schur's chair from him because he was a Jew, and in 1939 he left Germany for Palestine. The theorem that has his name finds, for every complex square matrix, a set-up in which all numbers below the diagonal are zero.

*Source: MacTutor History of Mathematics Archive, University of St Andrews, "Issai Schur".*
