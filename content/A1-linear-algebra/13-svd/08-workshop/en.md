---
title: The Clerk's Sunday
form: 2
quote: "I was a perfectly good shirt until somebody wanted to know my singular values."
by: "The old shirt"
---

One can. One can even try it in slippers.

On Sunday morning the telegraph clerk cleared his kitchen table. He laid out scissors, a glass, a pen, a bag of dried beans, and an old shirt that nobody would miss. Then he wrote a form for each experiment, with number and time, for that is how he was used to doing things.

## The laboratory

### First experiment: which cross stays square?

A machine with four numbers makes an ellipse of a disc. If one draws a cross at right angles on the disc, it mostly comes out askew. But one cross stays at right angles, and its two arms are then the half length and the half width of the ellipse. This is the special cross, and the lengths of the arms are the singular values. You must find it.

::: {.play #cross-turner}
![](figs/01-en.svg)

**The turner.** Turn the cross on the disc until the corner that comes out has 90 degrees. First guess whether you must turn it a little or a lot. When you think that it is square, press the button. Then read the two lengths. One of the four machines has a surprise in it.

On paper: the four machines are $\begin{pmatrix}3&0\\4&5\end{pmatrix}$, then $\begin{pmatrix}1&1\\0&1\end{pmatrix}$, then $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$, and $\begin{pmatrix}1&2\\3&1\end{pmatrix}$. The picture shows the first of them with the cross turned by 20 degrees. It sends the arrow $(x,\,y)$ to $(3x,\,4x+5y)$. Send three crosses through it, first $(1,\,0)$ and $(0,\,1)$, then $(0.8,\,0.6)$ and $(-0.6,\,0.8)$, last $(0.6,\,0.8)$ and $(-0.8,\,0.6)$. From the two arrows that come out, multiply the first numbers, multiply the second numbers, and add. This is the test for right angles from Chapter 10. You get $20$, then $5.6$, then $-5.6$. Above 0 the corner is too narrow, below 0 it is too wide, and at 0 it is square. So the right place is between the last two crosses. Where? Then try the other three machines in the same way.
:::

The clerk noted: *20, too narrow. 5.6, still too narrow. −5.6, too wide.* Somewhere between the last two the number must have been 0, for it does not jump. And this is not luck. After a quarter turn the same cross lies there again, only with one arm the other way round, and the number is $-20$ where it was $20$. On every machine with four numbers the quarter turn changes the sign in this way, so the number passes 0, if it is not 0 from the beginning.

### Second experiment: the shirt

For this one needs only the kitchen, the old shirt, and a second person who is willing to pull.

1. Lay the shirt flat, put a glass in the middle and draw a circle round it.
2. Draw a cross through the centre along the threads. Draw a second cross in another colour, turned by half a right angle. In the figure the first is orange and the second blue.
3. Let one person pull at the left and one at the right. Look at both crosses.
4. Let go, and then pull at a slant, along one arm of the second cross. Look again.

![Figure 1. The circle on the shirt with its two crosses, then the shirt pulled to the sides, then pulled at a slant. Each pull leaves another cross at right angles.](figs/02-en.svg)

If you pull to the sides, the cross along the threads stays square, and the slanted one closes like scissors. If you pull at a slant, it is the other way round. So nobody can tell from the shirt alone which cross is the special one. One must know how it will be pulled. (On a real shirt the slanted cross may miss the right angle by a little, because cloth does not give way equally in all directions.)

Now keep the shirt pulled and measure the ellipse. The clerk's glass was $6$ centimetres wide, his ellipse $9$ long and $5$ wide. So his singular values were $9/6=1.5$ and $5/6$, about $0.83$. The second one is smaller than 1, although nobody had pressed the shirt together. Cloth that is pulled one way becomes narrower the other way.

Then let both people walk round the table by a few steps, without letting go. The ellipse turns with them, and its length and width stay as they were.

In this way one can take the slanted pull apart. Let go, and turn the whole shirt by half a right angle, until one arm of the blue cross points to the two people. Now they pull to the sides. Then they walk back round the table by half a right angle, without letting go. The shirt lies there as if it had been pulled at a slant from the beginning. Turn, pull, turn: these are the three machines of Chapter 13.2, and here two people do the work of all three.

If you pull too hard, or draw the circle too near the edge, you get a lemon with corners in place of an ellipse. Then the shirt is no longer a machine with four numbers. Such a machine pulls every place alike, and a shirt does this only in the middle and only for a while.

### Third experiment: letters of beans

One piece of a table is a strip at the left and a strip on top. If the strips have only the numbers 0 and 1, one can lay it with beans. A bean goes to each place where the row has a 1 at the left and the column has a 1 on top. All other places stay empty. How many pieces does a letter need?

::: {.play #letter-beans}
![](figs/03-en.svg)

**The bean letters.** Press the numbers in the two strips, and lay the beans. Lay as few pieces as you can, until the letter is there and no place has two beans. Before you read on, guess which of the four letters L, H, X and N is the dearest.

On paper: draw a table with five rows and five columns, and cut strips with five places for the left and for the top. Write 0 or 1 in each place. Lay the beans of one piece, change the strips, and lay the next.
:::

Five digits stand here for the five places of a row, with 1 for a bean and 0 for an empty place.

| Letter | Kinds of rows in it | Pieces needed |
|---|---|---|
| L | 1 0 0 0 0 and 1 1 1 1 1 | 2 |
| H | 1 0 0 0 1 and 1 1 1 1 1 | 2 |
| X | 1 0 0 0 1 and 0 1 0 1 0 and 0 0 1 0 0 | 3 |
| N | 1 0 0 0 1 and 1 1 0 0 1 and 1 0 1 0 1 and 1 0 0 1 1 | 4 |

![Figure 2. The H from two pieces. The first lays both posts, the second the bar between them.](figs/04-en.svg)

In a single piece every row is either the upper strip or empty. With two pieces every row is mixed from the same two upper strips. But the X has three kinds of rows, and none of them is a mixture of the other two. Three such rows do not come from two strips (Chapter 4), so two pieces are not enough. For these four letters the smallest number of bean pieces is the rank, and just as many singular values are not 0.

It is not so for every table, because beans can only be added and never taken away. Lay a table with the rows 1 1 0 0, then 0 0 1 1, then 1 0 1 0, then 0 1 0 1. Its last row is the first plus the second minus the third, and its rank is $3$. But no piece can lay more than two of its eight beans without a bean in a wrong place, and so it needs four.

The singular value decomposition always manages with as many pieces as the rank. It chooses strips at right angles to one another and puts the heaviest piece first. For this it needs numbers with decimals, and some of them are below 0, so one cannot lay them with beans.

The clerk wrote his own name in beans. It needed eleven pieces, and he found that dear.

## Puzzles

1. A machine has the rows $(2,\,0)$ and $(0,\,5)$. A disc of radius $1$ goes in. How long and how wide is the ellipse, and what are the singular values?
2. The machine with the rows $(0,\,-3)$ and $(3,\,0)$ leaves no arrow in its direction. Does this machine have singular values?
3. What does the machine with the rows $(1,\,1)$ and $(1,\,1)$ make of the disc? Which arrows does it make 0?
4. A machine has the singular values $6$ and $2$. How long can an arrow of length $1$ become? What is the size of the area that comes from a square of area $1$? How much larger can a relative error be after the way back?
5. The press multiplies the first number by $4$ and makes the second one 0. Somebody brings $(8,\,3)$ and wants to know what went in. Which answer does the pseudoinverse give, and how far off is it?
6. A table has the singular values $8$, $3$ and $1$. You keep one piece. What is the longest pull of the error, and what is its Frobenius norm? And if you keep two?
7. Oliver wants to send a table with $30$ rows and $40$ columns in twenty pieces, to save numbers. What do you say to him?
8. Write E and Z in a table of five times five places, the E with three flat lines and one upright, the Z with two flat lines and one slanted. Which of the two needs more pieces?
9. If one writes the rows of a table as columns, one gets the transposed table. Why does it have the same singular values? Think of the three machines.
10. Two machines stand one behind the other. The longest pull of the first is $3$, and that of the second is $4$. Is the longest pull of both together $12$?

::: {.answers}
**Answers.**

1. It is $10$ high and $4$ wide. The singular values are $5$ and $2$, the largest first. They are half the length and half the width.
2. Yes, $3$ and $3$. The machine turns by a right angle and pulls everything to three times its length, and so the ellipse is a circle.
3. A line without width from $(-\sqrt2,\,-\sqrt2)$ to $(\sqrt2,\,\sqrt2)$, which is $4$ long. The singular values are $2$ and $0$. All arrows along $(1,\,-1)$ become 0.
4. At most $6$. The area is $6\cdot2=12$. A relative error can become three times as large, because the condition number is $6/2=3$.
5. It answers $(2,\,0)$. From this the press makes $(8,\,0)$, and that is $3$ away from $(8,\,3)$. Nothing comes nearer, and among all starts that come as near, $(2,\,0)$ is the shortest.
6. With one piece the longest pull of the error is $3$, and its Frobenius norm is $\sqrt{3^2+1^2}\approx3.16$. With two pieces both are $1$.
7. That he saves nothing. One piece costs $30+40+1=71$ numbers, twenty cost $1420$, and the whole table has only $1200$. Up to $16$ pieces it pays.
8. The Z. The E has two kinds of rows, 1 1 1 1 1 and 1 0 0 0 0, and needs two pieces. The Z has four, 1 1 1 1 1, 0 0 0 1 0, 0 0 1 0 0 and 0 1 0 0 0, and none of them is a mixture of the others. So it needs four. Its slanted stroke is dear, like the cord of the kite.
9. From $A=U\Sigma V^{\mathsf T}$ comes $A^{\mathsf T}=V\Sigma^{\mathsf T}U^{\mathsf T}$. The two turning machines have changed places, and the one in the middle pulls as before.
10. Not always. It is never more than $12$, because an arrow of length $1$ is at most $3$ long after the first machine and at most $12$ after the second. But $12$ is reached only if the first machine sends its longest arrow exactly where the second pulls most. If the first is $\begin{pmatrix}3&0\\0&1\end{pmatrix}$ and the second $\begin{pmatrix}1&0\\0&4\end{pmatrix}$, the longest pull of both together is only $4$.

**The turner.** So far must the special cross be turned, and so long are its arms when they come out:

| Machine | Turn | Arms |
|---|---|---|
| $\begin{pmatrix}3&0\\4&5\end{pmatrix}$ | $45$ degrees | $6.71$ and $2.24$ |
| $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | about $58.3$ degrees | $1.62$ and $0.62$ |
| $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$ | any | $2$ and $2$ |
| $\begin{pmatrix}1&2\\3&1\end{pmatrix}$ | about $31.7$ degrees | $3.62$ and $1.38$ |

The surprise is the third machine. It only turns and doubles, so every cross stays square.

**The bean letters.** The left strip is named first, then the upper strip.

- L: 1 1 1 1 1 with 1 0 0 0 0, then 0 0 0 0 1 with 0 1 1 1 1.
- H: as in Figure 2.
- X: 1 0 0 0 1 with 1 0 0 0 1, then 0 1 0 1 0 with 0 1 0 1 0, then 0 0 1 0 0 with 0 0 1 0 0.
- N: 1 1 1 1 1 with 1 0 0 0 1. Then 0 1 0 0 0, then 0 0 1 0 0, then 0 0 0 1 0, each with the same strip on top.
:::

## The notebook of the chapter

| Idea | Picture to remember | What it is for |
|---|---|---|
| A machine makes an ellipse of a disc (13.1) | The loaf that came out long | See the machine with one look |
| One cross stays square (13.1) | Too narrow, right, too wide | Find the axes and the singular values |
| $A=U\Sigma V^{\mathsf T}$ (13.2) | Turn, pull, turn | Build any machine from simple parts |
| Rank and the four spaces (13.3) | An upright umbrella becomes 0 | Know what gets lost and what can never be reached |
| Three norms (13.4) | One arrow, all numbers, all players | Say how strong a machine is, for the question that was asked |
| Condition number (13.4) | The tune stays soft, the slip roars | Know how far a small error can grow |
| Pseudoinverse (13.5) | The disc that went back and stayed a disc | Go back as far as possible, and stop there |
| The first $k$ pieces (13.6) | The valley as four blocks | Keep the best short version of a table |
| What the measure does not see (13.6, 13.7) | The pond and the kite | Ask what the table is for |

::: {.verse}
**What the Three Machines Say**

| One machine to turn you round,
|     One to pull you long,
| One to set you on the ground
|     Where you will belong.
|
| What was pulled by nought is gone,
|     Nobody can mend it.
| What is light, look well upon,
|     Then you drop or send it.
:::

## The next door

In the evening the clerk swept the beans together and found in his pocket a page that was not his. It must have slipped in between his forms when Eleanor's photograph lay on the counter. It came from the notebook of a lady named Margaret, who has a garden behind a narrow bridge and measures each iris that opens in it. She writes down four numbers for each flower.

With one number a flower is a dot on a ruler. With two it is a dot on a sheet of paper, and with three it hangs somewhere in the room. The clerk looked for a place for the fourth number. He looked under the table as well. Can three machines draw a map of a garden with four dimensions?
