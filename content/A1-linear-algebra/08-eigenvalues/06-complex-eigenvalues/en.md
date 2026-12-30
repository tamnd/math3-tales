---
title: The Cat Who Came Out Sideways
form: 2
---

Euclid the cat went through the round gate with his face to the milk, and came out with his face to the wall. He looked at the wall for some time, as if he had wanted it. Then he walked round the gate and went through it again, and now he had his back to the milk. After the fourth time he saw the milk in front of him, and he drank it like somebody who has made no mistakes.

Every gate behind the station has a label with an equation, and the solutions of this equation are the numbers of the gate, its eigenvalues. The label of the round gate said $\lambda^2+1=0$. That asks for a number whose square is $-1$. Alice tried $1$ and got $1$. She tried $-1$ and got $1$ as well. Does the gate have no number at all? And if it has none, how is it that Euclid can rely on it after four times?

![Figure 1. Euclid from above, before the gate and after one, two, three and four passes. The milk is always in the north and the wall in the west.](figs/01-en.svg)

::: {.verse}
**Euclid at the Round Gate**

| A cat who set out for his tea
| Walked in at the gate, and said he:
|     "I went in quite straight,
|     So it must be the gate
| That has pointed the wrong way at me."
|
| He tried it again, and went down
| With his tail to the milk and a frown.
|     A third, and a fourth,
|     And his nose pointed north,
| And he drank like a mayor in his gown.
:::

## Nobody keeps his line

The gate turns every arrow to the left by a quarter turn. Steps to the east become steps to the north, and steps to the north become steps to the west:

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad R\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}-y\\x\end{pmatrix}$$

An eigenvector would have to leave the gate on the line on which it came. After a quarter turn no arrow does that. And the equation agrees, since the square of a number is never below zero. Oliver wrote "none" into the list of eigenvalues and shut the book. With the numbers that he knew, he was right.

Now look at two passes together. They make a half turn, and a half turn sends every arrow $\mathbf v$ to $-\mathbf v$. This does have a number, and for all arrows at once: it is $-1$. So the gate used twice is the number $-1$. If the gate used once is a number too, it must be one that gives $-1$ when we multiply by it twice. The label asked for the same thing.

## One step above nought

Where can such a number be? Draw the line of the ordinary numbers and put your finger on $1$. Multiplying by $-1$ carries it over to $-1$. You may think of this as a jump. You may also think of it as a half turn round $0$, and then it can be done in two halves. After the first half your finger is not on the line at all. It is one step above $0$. The number that lives there is called $i$.

![Figure 2. Multiplying by i is a quarter turn round 0. Two of them lead from 1 to −1, and four lead back to 1.](figs/02-en.svg)

It is reached from $1$ by a quarter turn, and by one more you come to $-1$, so $i^2=-1$. No trick was needed. We only stopped insisting that all numbers must stand in one line. A **complex number** $a+bi$ is a point in the plane, $a$ steps to the right and $b$ steps up. You calculate with it as usual and write $-1$ wherever $i^2$ turns up. For example, $i\cdot(3+2i)=3i+2i^2=-2+3i$. The point $(3,2)$ has gone to $(-2,3)$, which is a quarter turn, as it should be.

| Passes | Where Euclid looks | Number so far |
|---:|---|---:|
| 0 | north, to the milk | $1$ |
| 1 | west, to the wall | $i$ |
| 2 | south | $-1$ |
| 3 | east | $-i$ |
| 4 | north, to the milk | $1$ |

So the gate has a number after all. In fact the equation has two solutions, $i$ and $-i$, because $(-i)^2$ is $-1$ as well.

## Two arrows that change places

And who is the eigenvector? Alice looked for an arrow $(x,y)$ with $R(x,y)=i(x,y)$, that is, $-y=ix$ and $x=iy$. She took $x=1$ and found $y=-i$. It works:

$$R\begin{pmatrix}1\\-i\end{pmatrix}=\begin{pmatrix}i\\1\end{pmatrix}=i\begin{pmatrix}1\\-i\end{pmatrix}$$

What is an arrow with an $i$ in it? You cannot chalk it on the floor. But you can take it apart into two arrows that you can chalk, a plain one and one that carries the $i$:

$$\begin{pmatrix}1\\-i\end{pmatrix}=\mathbf p+i\,\mathbf q,\qquad\mathbf p=\begin{pmatrix}1\\0\end{pmatrix},\quad\mathbf q=\begin{pmatrix}0\\-1\end{pmatrix}$$

Multiplying by $i$ gives $i\mathbf p-\mathbf q$. So the equation says two ordinary things: the gate sends $\mathbf p$ to $-\mathbf q$, and it sends $\mathbf q$ to $\mathbf p$. The two arrows hand their places on to each other. A complex eigenvector is a pair of real arrows that belong together, and together they span a plane that the machine keeps, although it keeps no line in it.

![Figure 3. The two real arrows inside the complex eigenvector. After one pass, q lies where p was, and p lies opposite the old q.](figs/03-en.svg)

With $-i$ it is the same story in the other direction, with the arrow $(1,i)$. The two numbers are different, so the two arrows are independent, and the gate can be diagonalized if we allow complex numbers. We send in a real arrow, it is cut into two complex parts, and when the parts are put together again, everything with $i$ cancels. What comes out is real.

## Gates that turn and stretch

The town has more round gates, and some of them change your size as well. They look like this, with two real numbers $a$ and $b$:

$$C=\begin{pmatrix}a&-b\\b&a\end{pmatrix},\qquad\lambda=a\pm bi$$

The arrow $(1,0)$ goes to $(a,b)$, which is the point where the number $a+bi$ lives. Its distance from $0$ is $r=\sqrt{a^2+b^2}$, called the **modulus**, and the angle that it makes with the line of $1$ is $\theta$. The arrow $(0,1)$ goes to $(-b,a)$, which is $(a,b)$ after a further quarter turn. So the two short arrows are still at a right angle and still equally long. The whole square between them is turned by $\theta$ and made $r$ times as large in one piece, and every arrow is carried along with it.

| Gate | Eigenvalues | $r$ | $\theta$ | Length 1 after eight passes |
|---|---|---:|---:|---:|
| Growing gate | $1\pm i$ | 1.414 | 45° | 16 |
| Carousel | $0.8\pm0.6i$ | 1 | 36.9° | 1 |
| Shrinking gate | $0.6\pm0.6i$ | 0.849 | 45° | 0.27 |

![Figure 4. The path of the arrow (1, 0) through three gates. It winds outwards when r is above 1, inwards when r is below 1, and stays on the circle when r is 1. The dashed circle has the radius 1, so the picture on the left is drawn much smaller.](figs/04-en.svg)

Oliver had expected that a complex eigenvalue always means going round in a circle. That is only so when $r=1$. Euclid was offered the shrinking gate with a fish behind it, and he declined.

## Always in pairs

Why does the number $a-bi$ always come with $a+bi$? Take the growing gate. Its label says $\lambda^2-2\lambda+2=0$. Put in $1+i$, and you get $2i-2-2i+2=0$. Put in $1-i$, and you get the same line with every $i$ turned into $-i$, that is $-2i-2+2i+2$, and this is $0$ too. It is so for every real machine. Its label has real numbers only, and for the sums all that counts is $i^2=-1$, which is true of $-i$ as well. So if $a+bi$ solves the equation, its mirror image $a-bi$ does so too.

![Figure 5. The eigenvalues of the three gates. Each has its twin under the line, and the dashed circle divides growing from shrinking.](figs/05-en.svg)

Two things follow. If a machine has two rows, the sum of the pair is $2a$ and the product is $a^2+b^2$, so you can read both numbers from the trace and the determinant. And if the number of rows is odd, the pairs cannot use up all the eigenvalues. One at least must stay alone, and it is real. That is why every turning in space has an axis. Turn a ball by a quarter turn. The matrix has three rows, so one number at least is real. Multiplied together, the three numbers give the determinant. For a turning this is $1$, because it changes no volume and makes no mirror image. The pair has the product $a^2+b^2=1$, because no length changes. So the third number is $1$, and its line is the axis: every arrow on it stays where it is. Any other angle gives the same result. In a half turn the pair is $-1$ and $-1$, with the product $1$ again.

And no number is missing any more. With complex numbers, every machine with $n$ rows has exactly $n$ eigenvalues, if a number that solves the equation twice is counted twice. The proof of this belongs to another book.

## A turn in disguise

Not every turning machine looks like $C$. This one has only small whole numbers and no sign of a circle:

$$L=\begin{pmatrix}1&-2\\1&-1\end{pmatrix}$$

Its trace is $0$ and its determinant is $-1+2=1$, so its label says $\lambda^2+1=0$, just like the label of the round gate. Follow the arrow $(1,0)$. It goes to $(1,1)$, then to $(-1,0)$, then to $(-1,-1)$, and after four passes it is at home.

![Figure 6. The machine L leads the arrow (1, 0) round in four passes. The path is a circle that has been pulled aslant.](figs/06-en.svg)

It is the round gate, seen through a crooked window. The same holds for every real machine with two rows and a complex pair: describe it along the right two arrows, and it turns by $\theta$ and stretches by $r$.

## A swing that comes to rest

A thing that swings gently is such a machine. A swing has a place and a speed. At the lowest point it has all its speed and no distance, a moment later all its distance and no speed. So the pair (place, speed) goes round and round, and since the air slows it down, it also shrinks. Suppose that in convenient units one second multiplies the pair by the matrix with the eigenvalues $\pm0.95i$. Then each second is a quarter turn, a whole swing takes four seconds, and after it the swing goes only $0.95^4\approx0.81$ times as far as before.

![Figure 7. How far the swing is from the middle, second by second. The angle gives the time of one swing, and the modulus tells how fast it dies away.](figs/07-en.svg)

It is the same with the string of a guitar, only faster. There the angle decides how high the note is, and the modulus how long it can be heard. Whoever builds a bridge calculates such pairs as well, and takes care that no modulus is above $1$.

## The road so far

![Figure 8. What to do when the label has no real solution.](figs/08-en.svg)

Oliver opened the book again, crossed out "none" and wrote "$i$ and $-i$". Somebody had scratched a few lines into the gatepost, at the height of a cat:

::: {.verse}
**What the Gate Said**

| "You search your line from end to end
|     And find no number that is mine.
| Go through me twice, and then, my friend,
|     You stand reversed, with minus sign.
|
| "So once is $i$, one step upstairs,
|     And minus $i$, one step below.
| In real machines they live in pairs,
|     And where one goes, the two must go.
|
| "The angle tells how fast you spin,
|     The modulus, if you grow or fade:
| Above one, out. Below one, in.
|     At one, for ever on parade."
:::

So the gate does have its numbers. They were not on the line, and $i^4=1$ is the reason why Euclid gets his milk after four times. A farmer called Edmund had been waiting behind the cat with a notebook under his arm. He had started with a single pair of rabbits, he said, and he was not sure how many he had now. Did they keep a machine here that could tell him how many there would be in a year?

## The mathematical secret

> A **complex number** is $a+bi$ with real $a$, $b$ and $i^2=-1$. Its **modulus** is $r=\sqrt{a^2+b^2}$.
>
> **Turning and stretching:** the matrix $\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ has the eigenvalues $a\pm bi$, with the eigenvectors $(1,\mp i)$. It turns by the angle $\theta$ of $a+bi$ and stretches by $r$.
>
> **Pairs:** if $a+bi$ is an eigenvalue of a real matrix, so is $a-bi$. A real matrix with an odd number of rows has at least one real eigenvalue.
>
> **Counting:** an $n\times n$ matrix has exactly $n$ complex eigenvalues, counted with multiplicity.

The sign $\pm$ means that there are two numbers, one with plus and one with minus. In $(1,\mp i)$ the signs are turned over: the arrow $(1,-i)$ belongs to $a+bi$, and $(1,i)$ belongs to $a-bi$. This order holds if $b$ is not $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| No real eigenvector | Euclid never comes out straight | See that a machine turns |
| $i^2=-1$ | Half of a half turn | Give a number to turning |
| Complex eigenvector | Two arrows that change places | Find the plane in which it turns |
| $r$ and $\theta$ | Three spirals | Know whether it grows, stays or dies away |
| $a+bi$ with $a-bi$ | Twins above and below the line | Get the second one for nothing |
| Odd number of rows | The axis of a ball | Be sure of one real eigenvalue |
| Swinging | A swing in the garden | Read time and fading from one number |

## Think about it

1. A gate has the matrix $\begin{pmatrix}3&-2\\4&-1\end{pmatrix}$. Find its eigenvalues from the trace and the determinant. Does an arrow wind outwards or inwards?
2. How many passes through the gate with the eigenvalues $1\pm i$ make an arrow point in its old direction again, and how long is it then?
3. Can a real matrix with two rows and a negative determinant have complex eigenvalues that are not real?

::: {.answers}
**Answers.** 1. The trace is $2$ and the determinant is $-3+8=5$, so $a=1$ and $a^2+b^2=5$, which gives $1\pm2i$. The modulus is $\sqrt5\approx2.24$, above $1$, so it winds outwards. 2. Eight, because $8\cdot45°=360°$. It is $(\sqrt2)^8=16$ times as long. 3. No. The product of a pair is $a^2+b^2$, and that is never negative. So a negative determinant always means two real eigenvalues.
:::

## History notes

**A surveyor finds the place of i.** Caspar Wessel was a Norwegian who measured land and drew maps for the Danish Academy. He wrote a single mathematical paper. It was read to the Academy on 10 March 1797, not by himself, because he was not a member, and it was published in 1799. In it the complex numbers had for the first time a geometrical meaning. Jean Robert Argand found the same idea again in 1806, and because his work was the one that people read, the picture of the plane got his name. Wessel's paper was not noticed until 1895. So the step above nought had been drawn almost a hundred years before anybody thanked him for it, and he had come to it from the measuring of land.

*Source: MacTutor, "Caspar Wessel".*
