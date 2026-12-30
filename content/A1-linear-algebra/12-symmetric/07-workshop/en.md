---
title: Two Keys, Three Eggs and a Marble
form: 2
quote: "There are three places in an egg box where I can lie still, and only one where I dare to sleep."
by: "The marble"
---

The clay of a whole chapter is hard to wash off. Frederick will stand at the basin for some time, and that is time enough for three experiments. The first needs two keys and some string, the second a pencil, and the third an egg box and a marble. Before each one, say aloud what you expect.

## The laboratory

### Two keys on one string

Stretch a string between the backs of two chairs, but not quite tight. Hang two keys of the same weight from it, on two threads of the same length, about a hand's width apart. Now a key can swing forwards and backwards, across the string. There are three ways to begin.

| How you let go | As an arrow | What you see |
|---|---|---|
| Both forwards | $(1,1)$ | They swing in step, and they stay in step |
| One forwards, one backwards | $(1,-1)$ | They swing against each other, and they go on like that |
| Only the first one | $(1,0)$ | The first key gives its swing away. After a while it hangs still, and the second one swings |

![Figure 1. Left: the string with the two keys, seen from the front. Right: the three ways to begin, seen from above. The arrows show how far each key is pulled aside.](figs/01-en.svg)

The third row is the strange one. But look at the other two first. The string carries a push from one key to the other, and it carries it both ways alike. So the matrix of the two keys is symmetric. Because the keys are alike too, the two numbers on the diagonal are equal: $\begin{pmatrix}a&b\\b&a\end{pmatrix}$. It sends $(1,1)$ to $(a+b,\,a+b)$ and $(1,-1)$ to $(a-b,\,b-a)$. So its axes are $(1,1)$ and $(1,-1)$, whatever $a$ and $b$ are. A swing that begins on an axis stays on it.

The first key alone lies on no axis. But it is a sum of two arrows that do:

$$(1,0)=\tfrac12(1,1)+\tfrac12(1,-1)$$

Both steady swings go on at the same time, and one of them is a little faster than the other. They fall out of step. When the faster one is half a swing ahead, it points the other way. Then the plus has become a minus, and $\tfrac12(1,1)-\tfrac12(1,-1)=(0,1)$. Now the second key has the whole swing, and the first has nothing. Later they are in step again, and the swing is back.

![Figure 2. The first key alone was pulled aside. In the time of this picture one steady swing goes 10 times and the other 11 times. In the middle the first key hangs still.](figs/02-en.svg)

::: {.verse}
**Two Keys**

| I pushed one key, and one stood by.
| It swung along, then seemed to sigh,
| And gave its swing, by slow degrees,
| To number two, that hung at ease.
|
| I pushed them both. They would not trade.
| They kept in step the swing I'd made,
| For each already had its share,
| And there was nothing left to spare.
:::

Then make one thread longer and begin with the first key alone. The two numbers on the diagonal are no longer equal, so the axes lie somewhere else, and the first key keeps a part of its swing. (In every case the air takes a little too, and in the end both keys hang still.)

### The egg by post

The museum owns three more stone eggs. This time the straw was wet, and the ink has run. On each card you can read only the number of the rim. But the museum answers letters. You name a point, and by return of post you get the value of the expression at this point. Each letter costs a stamp, so think before you write.

::: {.play #egg-post}
![](figs/03-en.svg)

**The egg by post.** Which way does the egg lie? Choose a point, and the museum sends you its value. A value below the number of the rim means that the point is inside the egg, and a value above it means that it is outside. Turn the dashed line until you think that it runs along the egg, and lay the box there. There are three eggs. *On paper, for two:* one player secretly writes down $5x^2+6xy+5y^2$ or another expression with its own three numbers, and says the number of the rim. For an egg, the first and the last number must be positive, and the square of the middle number must be less than four times their product. The other player names points, gets their values, and draws the line along the egg. Fewer questions win.
:::

Small values are good news. Where the value climbs slowly, the rim is far away, and there the egg is long. But you need not hunt for them. For each egg three letters are enough, if you choose the right three points. That is Puzzle 5.

### Hills in an egg box

Take an empty egg box of cardboard, the kind with cones between the cups, and a marble. Look for three places where the marble could lie still, if you put it down with great care: at the bottom of a cup, on the tip of a cone, and on the low wall between two neighbouring cups. Then push it a little, in different directions.

| Place | What the push does | Eigenvalues | Name |
|---|---|---|---|
| Bottom of a cup | It comes back from every side | both positive | bowl |
| Tip of a cone | It rolls off on every side | both negative | hilltop |
| Between two cups | Towards the cones it goes up, towards the cups it goes down | one of each | saddle |

![Figure 3. An egg box from above. There is one saddle between each two neighbouring cups.](figs/04-en.svg)

At all three places the ground is level. So a level place tells you nothing yet. Only the shape around it decides, and the signs of two eigenvalues describe it.

In an egg box you can see the shape. On a bowl of clay it is often too slight for the eye. Here are four bowls from the shelf, and a marble.

::: {.play #marble-test}
![](figs/05-en.svg)

**The marble decides.** Does the marble come back to the middle from every line? A groove along the dashed line keeps the marble on it. Turn the line and let the marble go. If you think that it comes back from all of them, keep the bowl. If there is a line from which it does not come back, the bowl goes into the tub and is clay again. There are four bowls. *On paper:* draw a circle with a radius of $10$ centimetres and twelve lines through its middle, with $15$ degrees between them. Where a line meets the circle, measure $x$ and $y$ with a ruler and divide them by $10$. At $15$ degrees you get about $(0.97,0.26)$. Put the two numbers into the height of the bowl. If the result is positive, the marble comes back, and you colour the line blue. If it is negative, the marble runs away, and the line becomes orange. If it is $0$, the marble stays where it is, and the line stays white. A ruler is never exact, so take a result below $0.05$ in size as $0$.
:::

These are the matrices of the four bowls, with their heights:

| Bowl | Matrix | Height at $(x,y)$ |
|---|---|---|
| 1 | $\begin{pmatrix}3&1\\1&3\end{pmatrix}$ | $3x^2+2xy+3y^2$ |
| 2 | $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ | $x^2+4xy+y^2$ |
| 3 | $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ | $x^2+2xy+y^2$ |
| 4 | $\begin{pmatrix}4&6\\6&8\end{pmatrix}$ | $4x^2+12xy+8y^2$ |

If you kept the fourth bowl, do not be sad. All four numbers of its matrix are positive, and on ten of the twelve lines the marble comes home. At $135$ degrees it stays where it is, and only at $150$ degrees it runs away, slowly. Whoever tests a few lines can miss the bad one. The determinant finds it without any test: $4\cdot8-6^2=-4$ is negative, so there is a way down.

## Puzzles

1. The matrix of two keys is $\begin{pmatrix}4&2\\2&4\end{pmatrix}$. What are its axes and its eigenvalues?
2. A matrix has the eigenvector $(1,0)$ with the eigenvalue $2$ and the eigenvector $(1,1)$ with the eigenvalue $3$. Can it be symmetric?
3. Bowl, trough or saddle? $3x^2+2xy+3y^2$, then $x^2+2xy+y^2$, then $x^2+6xy+2y^2$.
4. An egg has the equation $2x^2+2xy+2y^2=3$. Which way does it lie, and how long and how wide must its box be?
5. The museum has answered three letters. The value is $4$ at $(1,0)$, again $4$ at $(0,1)$, and $6$ at $(1,1)$. Find the whole expression. Which way does this egg lie?
6. For $A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$, use the axes to find where $A^5$ sends the arrow $(2,0)$, without multiplying a matrix by itself.
7. Cut $\begin{pmatrix}4&2\\2&5\end{pmatrix}$ into two halves $LL^{\mathsf T}$. Which numbers may stand in the place of the $5$, if the matrix is to be a bowl?
8. A symmetric matrix with two rows has the eigenvalues $8$ and $3$. An arrow of length $1$ has the shadows $u$ on the winner and $v$ on the loser, so that $u^2+v^2=1$. Its score is $7.9$. How large is $u^2$, and by about how many degrees does the arrow miss the winner?
9. Take $M=\begin{pmatrix}1&4\\0&1\end{pmatrix}$, which is not symmetric. Is $M^{\mathsf T}M$ symmetric? Is it a bowl?

::: {.answers}
**Answers.**

1. $(1,1)$ goes to $(6,6)$ and $(1,-1)$ goes to $(2,-2)$. So these are the axes, with $6$ and $2$.
2. No. For a symmetric matrix, eigenvectors with different eigenvalues are perpendicular, but the dot product of these two is $1$.
3. A bowl, because $3\cdot3-1^2=8$ and $3$ are positive. A trough, because it is $(x+y)^2$, which is $0$ along $(1,-1)$. A saddle, because $1\cdot2-3^2=-7$. At $(1,-1)$ it has the value $-3$.
4. The matrix $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ has $3$ on $(1,1)$ and $1$ on $(1,-1)$. The half axes are $\sqrt{3/3}=1$ and $\sqrt{3/1}\approx1.73$. The box is about $3.46$ long, in the direction $(1,-1)$, and $2$ wide.
5. At $(1,0)$ only the number in front of $x^2$ is left, and at $(0,1)$ only the one in front of $y^2$. At $(1,1)$ all three are added, so the one in front of $xy$ is $6-4-4=-2$. The expression is $4x^2-2xy+4y^2$. The eigenvalue is $3$ on $(1,1)$ and $5$ on $(1,-1)$, so the egg is long in the direction $(1,1)$.
6. $(2,0)=(1,1)+(1,-1)$. On the first axis each step multiplies by $4$, and five steps make $4^5=1024$. On the second axis each step multiplies by $2$, and five steps make $2^5=32$. The result is $1024\,(1,1)+32\,(1,-1)=(1056,992)$.
7. $L=\begin{pmatrix}2&0\\1&2\end{pmatrix}$. If $s$ stands in the place of the $5$, the last number of $L$ is $\sqrt{s-1}$. For $s=1$ it is $0$, and the bowl has become a trough. So $s$ may be any number above $1$, but not $1$ itself.
8. The score is $8u^2+3v^2$ with $v^2=1-u^2$. So $8u^2+3(1-u^2)=7.9$, and $u^2=0.98$. The shadow on the winner is $u=\sqrt{0.98}\approx0.99$, and this is an angle of about $8$ degrees.
9. Yes: $M^{\mathsf T}M=\begin{pmatrix}1&4\\4&17\end{pmatrix}$. It is a bowl, because $1$ and $1\cdot17-4^2=1$ are positive. Keep this matrix. The next chapter needs it.
:::

## The notebook of the chapter

| Tale | The idea | Picture to remember | Where to take care |
|---|---|---|---|
| 1 | A symmetric matrix has real eigenvalues, and its axes are perpendicular | Two teapots that push each other alike | Real eigenvalues alone do not make a matrix symmetric |
| 2 | $A=Q\Lambda Q^{\mathsf T}$: measure along the axes, stretch, put together again | Two teapots and their two tunes | If an eigenvalue repeats, you must choose perpendicular axes yourself |
| 3 | A symmetric matrix draws an egg, with the half axes $\sqrt{c/\lambda}$ | The paper turns, and the egg lies still | The large eigenvalue belongs to the short axis |
| 4 | All eigenvalues are positive exactly when the surface is a bowl | A marble that comes home | Positive entries prove nothing, and a corner determinant $0$ hides what comes after it |
| 5 | A bowl splits into two halves, $A=LL^{\mathsf T}$ | A mould and its mirror image | If a number under a root is not positive, the matrix is no bowl |
| 6 | The Rayleigh quotient finds the axes by a contest | An arrow that is not taken to either side | The contest is fair only for symmetric matrices |

::: {.verse}
**What the Potter Did Not Say**

| He drew a table, line by line,
| And folded it along its spine.
| Each number met its twin, and so
| The rest is what you've come to know:
|
| Its axes meet as walls should do,
| With corners that are square and true.
| An arrow there may shrink or grow,
| But off its line it will not go.
|
| If every eigenvalue's more
| Than nought, no marble leaves the floor.
| But let one minus slip inside,
| And soup will find the way to slide.
|
| A bowl will split in halves that pass
| For one half and its looking glass.
| And if you seek the strongest way,
| Point with your thumb, and mind the clay.
:::

## The next door

Frederick came back with clean hands. Under his arm he had the machine with the numbers $1$, $4$, $0$ and $1$, the one with which the contest had gone wrong. It is not symmetric. It has only one line on which arrows keep their direction, and no second one that could cross it at a right angle. After all that Alice had learned in this chapter, such a machine has no perpendicular axes, and that would be the end of the story.

Out of curiosity she laid a round sheet of clay into it. The sheet came out as a long, thin oval. She turned it round on the table and measured it. It was an oval like any other, with a longest line and a shortest one, and the two crossed at a right angle.

![Figure 4. The machine is not symmetric, and yet a circle comes out as an ellipse with two perpendicular axes. The short one is so short that the glass below shows it four times as large.](figs/06-en.svg)

So there were axes after all, but whose? No arrow on them had kept its direction. They must have been two other arrows of the circle before. Frederick wrote an address on a slip of paper: the concert hall, ask for Eleanor, the pianist. What are the axes of a machine that is not symmetric?
