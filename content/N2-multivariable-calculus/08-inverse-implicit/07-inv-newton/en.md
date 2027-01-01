---
title: The Third Guess
form: 2
quote: "For eleven years nobody missed me. Then they came with a crowbar, and they were looking for somebody else."
by: "A spoon, under the kitchen floor"
---

By eight o'clock Oliver had lifted eleven planks of the kitchen floor, and he had found a spoon.

He had begun beside the stove, where it was warm. Alice sat on the only chair that still stood on something, with the egg in her lap and the book of the hut on top of it. The stove stands in the south-west corner of the kitchen, so from there one counts to the east and to the north. "Two big steps in a straight line," she read once more, "and the two numbers, multiplied, make one." Sevlumma has steps of exactly one metre, and she has a mallet to put planks back again. She asked for fewer holes.

Oliver stopped where he was, two steps to the east and one step to the north, with the crowbar in his hand. Can one find the key from there, without lifting everything in between?

## Two lines in chalk

Let $x$ be the steps to the east and $y$ the steps to the north. By Pythagoras the book says

$$x^2+y^2=4,\qquad x\,y=1.$$

Alice drew both rules on the floor with chalk. The first is a piece of a circle round the corner of the stove, the second a bent line that comes near to both walls. They cross, and there the key should be. But her chalk line was as wide as a finger, and on a floor with holes in it she did not trust it.

![Figure 1. The kitchen floor from above, in steps of one metre from the corner of the stove. The two rules are two bent lines. Oliver stands at (2, 1).](figs/01-en.svg)

Where Oliver stood, the first rule gives $2^2+1^2=5$, which is $1$ too much. The second gives $2\cdot1=2$, also $1$ too much. So he was wrong, and he knew by how much, twice.

"Then you have to solve both rules at the same time," he said. He put $y=\frac1x$ into the first one and got $x^4-4x^2+1=0$. Here somebody with patience gets through. But if the book had asked for three numbers and three worse rules, he would have been sitting there on the next evening. What is hard is that the rules are bent. What if they were not?

## Where both boards meet the floor

Hang over each place of the floor the number by which the first rule is wrong there, $x^2+y^2-4$, as a height. This gives a bent sheet. It cuts the floor exactly in the chalk line, and over Oliver's feet it is $1$ high. At this place we lay the flat board of Chapter 4 on the sheet. Its slopes are $2x=4$ to the east and $2y=2$ to the north. Near Oliver it is almost the same as the sheet, and where a board meets the floor is easy to say: along a straight line. A step of $h$ to the east and $k$ to the north leads there if the board goes down by $1$ on the way,

$$4h+2k=-1.$$

The second rule has its own sheet, $xy-1$, and its own board, with the slopes $y=1$ and $x=2$:

$$h+2k=-1.$$

Both boards meet the floor at one place only. We take the second line away from the first and get $3h=0$. So $h=0$ and $k=-\frac12$. Oliver has to go half a step to the south, to $(2,\ \frac12)$.

![Figure 2. Left, from the side: the sheet of the first rule over the line y = 1, and the board at the guess. Right, from above: each board meets the floor in a straight line, and the two lines cross at (2, 0.5).](figs/02-en.svg)

This is not yet the place of the key, because the boards are not the sheets. At the new place the rules give $4.25$ and $1$. The second is right, the first is still $\frac14$ too much. So he does the same again, and since he now stands somewhere else, he reads the slopes again:

$$4h+k=-\tfrac14,\qquad \tfrac12h+2k=0.$$

This gives $h=-\frac1{15}$ and $k=\frac1{60}$, and the third guess is

$$\bigl(\tfrac{29}{15},\ \tfrac{31}{60}\bigr)\approx(1.9333,\ 0.5167).$$

To replace the rules by their boards, to go where all boards meet the floor, and to lay new boards there, is **Newton's method**. Each step is a small system of equations as in Volume A1, with the table of slopes on its left side and the mistakes of the rules on its right.

## Half a metre, a finger, a hair

In the third tale Alice also went to a goal step by step, but with the same table all the time. There each step left about a fifth of the mistake. She expected that a fresh table would do a little better, and she wrote both ways side by side. The exact place of the crossing is known here, it can be calculated from Oliver's equation: about $(1.93185,\ 0.51764)$.

| Guess | Mistake with a new table each time | Mistake with Oliver's first table each time |
|---|---|---|
| 1 | $487$ mm | $487$ mm |
| 2 | $70$ mm | $70$ mm |
| 3 | $1.8$ mm | $28$ mm |
| 4 | $0.0015$ mm | $11$ mm |
| 5 | about $0.000\,000\,001$ mm | $4.6$ mm |

With the old table a little less than half of the mistake remains each time. With new tables the fourth guess is nearer than the width of a hair, and the fifth could not be drawn by anybody. This is no longer "a fixed part of it".

![Figure 3. The same goal under three magnifying glasses. In each window the last guess stands at the edge and the next one almost on the goal. The windows are 1.2 metres, 160 millimetres and 4 millimetres wide.](figs/03-en.svg)

To see the reason, ask what a board leaves out. Suppose the goal lies $h$ to the east and $k$ to the north of the guess. Then between the guess and the goal the two rules change by exactly

$$\begin{gathered}2x\,h+2y\,k+(h^2+k^2),\\ y\,h+x\,k+h\,k.\end{gathered}$$

The board knows the first two parts of each line. It knows nothing of the last part. So the new guess misses the goal only because of $h^2+k^2$ and $hk$, and in these the old mistake is multiplied by itself. Measured in metres, a mistake of $0.07$ has the square $0.0049$, and a mistake of $0.0018$ has the square $0.000\,003$. The table of slopes, used backwards, turns these leftovers into a distance on the floor. Near our crossing this makes them about half as large. Thus each new mistake is about half the *square* of the old one.

![Figure 4. The first number of each guess. The digits that are right stand in colour: none, none, three, six, thirteen.](figs/04-en.svg)

A square helps only if the mistake is already small. The square of $3$ is larger than $3$. So this is again a promise about a neighbourhood, like all promises in this chapter.

And how can one know the mistake if nobody has told one the goal? By the next step. From the third guess to the fourth it is $1.8$ mm, and this is the mistake of the third, up to a few thousandths of a millimetre. Whoever needs a plank may stop there. A satellite receiver can find its place in the same way. It has four unknown numbers, three for the place and one for its own clock, and one condition for each of four satellites. It calculates, looks at the length of the step, and stops when the step is short enough.

## A spoon and a hole in the sum

They lifted the plank at the third guess. Under it lay a spoon.

Oliver said that he could have had that without tables. Alice went through the sum again and found no mistake in it. Then she read the book again, and there it stood: the steps to the east *times* the steps to the north. One may exchange the two numbers, and both rules stay true. So $(0.518,\ 1.932)$ is a crossing too. With minus signs there are two more, but they lie on the other side of the wall. Under the plank in the north lay the key.

Would another start have led there? Alice tried it. From $(1,\ 1)$ she wanted to go on, and she could not. The rules there are wrong by $-2$ and $0$, and the boards ask for

$$2h+2k=2,\qquad h+k=0.$$

These are two parallel lines. No step does both, for the table of slopes has the determinant $2(x^2-y^2)$, and it is $0$ on the whole line $x=y$. Right beside this line there is a step, but a wild one. From $(1,\ 0.9)$ it leads to about $(6.3,\ -3.8)$, through the wall and out into the meadow. From there, by the way, the method walks back, and after six more steps it stands on the plank with the spoon.

![Figure 5. Left: at (1, 1) the two boards meet the floor in parallel lines, and there is no step. Right: if the circle is so small that it only touches the other line, the determinant is 0 at the goal itself.](figs/05-en.svg)

It is worse if the determinant is $0$ at the goal. Let the book say $x^2+y^2=2$ in place of $4$. Then the two chalk lines only touch, at $(1,\ 1)$. From $(2,\ 1)$ the mistakes, in steps, are then $1$, $0.37$, $0.18$, $0.088$, $0.044$. The method still arrives, but now it only halves. The table used backwards makes the leftovers larger and larger, and the gain from the squares is gone.

## Three jars on a map

From $(0.2,\ 1.2)$ the method went to the plank with the key. "Of course," said Oliver. "You start somewhere and get the nearest one." On this floor he is right, and Question 3 shows why.

Professor Abel asked whether it is also so with three goals, and wrote two other rules on the bread paper:

$$x^3-3xy^2=1,\qquad 3x^2y-y^3=0.$$

They are true together at exactly three places, all at the distance $1$ from the middle: $A=(1,\ 0)$, $B\approx(-0.5,\ 0.87)$ and $C\approx(-0.5,\ -0.87)$. Sevlumma put a jam jar on each of them. Oliver chose the start $(0.3,\ 0.5)$. The nearest jar is $A$, and $B$ is only a little farther. He did the steps, and looked up, and did them again:

| Guess | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $x$ | $0.3$ | $-0.26$ | $-0.75$ | $-0.57$ | $-0.51$ |
| $y$ | $0.5$ | $-0.53$ | $-1.11$ | $-0.91$ | $-0.87$ |

He had arrived at $C$, the farthest of the three. Then Sevlumma took three coloured pencils. She wanted to give every start the colour of the jar at which it ends, and she thought that she would need three borders with straight edges.

![Figure 6. Each small square has the colour of the jar at which the steps from its middle end. The ring marks Oliver's start (0.3, 0.5).](figs/06-en.svg)

Round each jar there is one calm country: this is the neighbourhood of the promise. Between the countries there are chains of islands, and between the islands smaller islands. One can prove that there is no place at all on these borders where only two colours meet. Wherever two of them meet, the third is there as well. We take this on trust. Sevlumma looked at it for a long time and then asked who pays the customs there.

## The road so far

![Figure 7. The plan of the kitchen floor that now hangs beside the pantry. Two planks fit the book, and the line x = y separates the starts that lead to them.](figs/07-en.svg)

::: {.verse}
**The Spoon**

| Our first guess missed by half a stride.
| Two boards were laid there, side by side.
| We went to where both touched the ground,
| and from that place went one more round.
|
| The third guess found the plank all right.
| We raised it by the candle light.
| There lay a spoon. No sum was wrong:
| the book had meant two planks all along.
:::

It was half past ten when the egg was eaten, by four people, with two spoons.

Sevlumma leaves tomorrow with the first light. On the table she has laid out what she does not want to carry: a map that somebody has crumpled, a sheet of paper, and the small mirror with which she looks round corners. With each of them, she says, one can lose the way back and find it again. Will you try it before we open the next door?

## The mathematical secret

> **Newton's method:** let $F$ be of class $C^1$ from an open set of $\mathbb R^n$ to $\mathbb R^n$. From a guess $x_k$ with $\det DF(x_k)\ne0$ one goes to
> $$x_{k+1}=x_k+s,\qquad DF(x_k)\,s=-F(x_k).$$
>
> **The mistake is squared:** let $F(p)=0$. In a closed ball round $p$ with the radius $r$ let $DF(x)$ be invertible with $\lVert DF(x)^{-1}\rVert\le\beta$, and let $\lVert DF(x)-DF(y)\rVert\le\gamma\,\lVert x-y\rVert$. Put $K=\beta\gamma$. If the first guess is at most $r$ and at most $\frac1{2K}$ away from $p$, then all guesses stay in the ball, and
> $$\lVert x_{k+1}-p\rVert\le K\,\lVert x_k-p\rVert^2.$$

Here $F$ collects the $n$ rules, each written so that it wants to be $0$, and $DF(x)$ is the Jacobian matrix, the table of slopes at $x$. The sign $\lVert\cdot\rVert$ is the length of an arrow, and for a matrix the largest factor by which it makes an arrow longer. The number $\beta$ bounds the table used backwards, and $\gamma$ says how fast the slopes change.

For the reason, let $e$ be the distance from $x_k$ to $p$. On the way between the two the slopes differ from those of the board by at most $\gamma e$. By the mean value inequality of Chapter 5 the rules then differ from their boards at $p$ by at most $\gamma e\cdot e$. The table used backwards makes of this at most $\beta\gamma e^2=Ke^2$. And if $e\le\frac1{2K}$, this is at most $\frac e2$, so the next guess is again in the ball.

In practice one seldom knows $K$ or $p$. Then the theorem does not say where to start. It says what one will see once the start is good.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Newton's method | Two boards on two sheets, and the place where both meet the floor | To solve bent rules by straight ones |
| The mistake is squared | Three magnifying glasses, the same picture each time | To have many digits after few steps |
| Determinant $0$ | Two parallel lines on the floor | To know why there is no step, or a wild one |
| The start decides | Three colours with islands | To check which solution one has found |

## Think about it

1. Sevlumma starts at $(1,\ 0)$. Where does her first step lead? Which plank will she lift in the end?
2. Suppose both rules are straight, for example $x+y=3$ and $x-y=1$. How many steps does Newton's method need from any start?
3. Write $u=x+y$ and $v=x-y$. Show that the two rules of the book say $u^2=6$ and $v^2=2$. Newton's method for $u^2=6$ goes from $u$ to $\frac12\bigl(u+\frac6u\bigr)$. Why does this show that on the kitchen floor every start with $u$ and $v$ not $0$ leads to the nearest solution?

::: {.answers}
**Answers.** 1. The rules are wrong there by $1-4=-3$ and $0-1=-1$, and the table of slopes has the rows $(2,\ 0)$ and $(0,\ 1)$. So $2h=3$ and $k=1$, and the step leads to $(2.5,\ 1)$. Next come about $(2.012,\ 0.595)$ and then the plank with the spoon. 2. One. Each rule is its own board, so nothing is left out. That one step is the solution of the system. 3. We have $u^2=(x^2+y^2)+2xy=4+2=6$ and $v^2=4-2=2$. The boards of a sum of rules are the sums of their boards, so the method may work with $u$ and $v$ separately. The new $u$ has the same sign as the old one, since $u$ and $\frac6u$ have the same sign, and it is the same with $v$. So nobody crosses the lines $u=0$ and $v=0$. These two lines divide the plane into four parts with one solution in each, and the four solutions are mirror images of one another in them. So the solution in one's own part is the nearest.
:::

## History notes

**A problem from Cambridge.** On 3 March 1879 Arthur Cayley finished one page for the new American Journal of Mathematics. Newton's steps, he wrote, can also be taken with points of the plane. Then there should be regions: whoever starts in one of them arrives at the point $A$, in another at $B$, and so on. For two goals he knew the regions. They are the two sides of a straight line. The next case, with three goals, "appears to present considerable difficulty". That is the whole of his report on it. He did not see the map. Ours in Figure 6 has $14\,400$ small squares, and a computer has walked from the middle of each.

*Source: A. Cayley, Desiderata and Suggestions No. 3: The Newton-Fourier Imaginary Problem, American Journal of Mathematics 2 (1879), p. 97.*
