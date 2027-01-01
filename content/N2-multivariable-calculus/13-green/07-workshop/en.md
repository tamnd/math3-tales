---
title: Roast Meats to the East
form: 2
quote: "The roast meats went one way, the puddings went the other way, and I got dizzy in between."
by: "The lid of the plum jam"
---

All six fields were mown, and the eleven notices stood in the barn with their faces to the wall. The farmer sat in her kitchen and did not know what to do with an evening on which nobody stepped on anything. On the table there was squared paper, which the grandmother had used for her accounts. Beside it stood a saucer, a pot of plum jam, and two cookery books, *Roast Meats* and *Puddings*.

"Could one do all this again," asked Alice, "without a field?"

One could. They needed the table, and later also the lid of the jam. This page tells you what they did, so that you can do it too.

## The laboratory

### First experiment: a field of paper

You need squared paper, a pencil, a die and a coin. Draw a field of six large tiles in two rows. It has $17$ small hedges: nine that run to the east and eight that run to the north. For each of them throw the die, and then a coin. A six counts as $0$. Heads means plus, and tails means minus. Write the number on the hedge. It says what the wind does for somebody who walks along this hedge to the east or to the north. For somebody who walks the other way it has the other sign.

Here is the field that Oliver made:

![Figure 1. Oliver's field with a number on each of the 17 small hedges. The arrows say in which direction the number counts.](figs/01-en.svg)

Now one of you walks round each of the six tiles, counterclockwise, and adds the six rounds. The other one walks only round the large field, on the outside. The south-west tile, for example, has the south side $2$, the east side $3$, the north side $-4$ and the west side $-1$, together $0$.

Before you begin and before you look at Figure 2, guess. The six small rounds use all $17$ numbers, and the large round uses only ten of them. By how much will the two results differ?

![Figure 2. On the left the six small rounds, on the right the large one.](figs/02-en.svg)

They do not differ at all. It is $5$ both times. Oliver's numbers came from a die and a coin, and there was no wind behind them and no formula. But each of the seven inner hedges is walked twice, once in each direction, and falls out.

The farmer did not trust this. She took the inner hedge with the $0$ and wrote $100$ on it. The two tiles beside it changed from $-6$ to $-106$ and from $-2$ to $98$. The sum stayed $5$.

For the next game we need only the round of each tile. Copy the twelve numbers in Figure 3. Choose some tiles and draw the fence round them. The round of your field is the sum of its numbers, and the length of the fence is counted in sides of a tile. The field must be in one piece, which means that one can go from each tile to each other one through whole sides. Two wishes:

- The round is $8$, and the fence is not longer than $8$.
- The round is as large as it can be.

::: {.play #common-hedges}
![Figure 3. Twelve tiles with their numbers. The field of three tiles has the round 3 − 2 + 5 = 6 and a fence of 8.](figs/03-en.svg)

On paper: shade the tiles of your field, add their numbers, and draw a line only where a shaded tile has no shaded neighbour. The two tiles with $3$ and $5$ alone also have the sum $8$ and a fence of $8$. But they touch only in a corner, so they are two pieces.
:::

### Second experiment: the saucer

You need squared paper, a pair of compasses and a pencil. Put the point of the compasses on a crossing of the lines and draw a circle whose radius is the length of $5$ squares. It is the saucer. (The real saucer is round too, but nobody can find its middle while there is jam on it.)

1. Go round the circle and mark each crossing of the paper that lies exactly on it. There are $12$.
2. Join neighbours with straight lines. Now you have a field with $12$ corners. Find its area with the cross products from Chapter 13.5.
3. Count the crossings inside this field, without those on the fence.

![Figure 4. The circle with the radius 5 and the twelve crossings on it.](figs/04-en.svg)

The first corners are $(5,0)$, $(4,3)$, $(3,4)$ and $(0,5)$. The cross products are $5\cdot3-4\cdot0=15$, then $4\cdot4-3\cdot3=7$, then $3\cdot5-0\cdot4=15$. In the other three quarters the same numbers come again.

| Way | Calculation | Area in squares |
|---|---|---:|
| Walk round the field | $\frac12\cdot4\cdot(15+7+15)$ | $74$ |
| Count crossings | $69+\frac{12}2-1$ | $74$ |
| The whole circle | $\pi\cdot5^2$ | about $78{.}5$ |

The circle has about $4{.}5$ squares more, in the twelve thin pieces between the straight lines and the bend. The second line is new. If all corners of a field are crossings, and the fence does not cross itself, then the area is the number of crossings inside, plus half the number of crossings on the fence, minus $1$. Georg Pick found this rule in $1899$. Here it is taken on trust. Puzzle 7 shows a part of the reason: if the rule is right for two fields on both sides of a hedge, it is right for the two together.

Now take your own hand, with the fingers closed. Draw its outline on squared paper and choose crossings near the line as corners, about twenty. Walk round and calculate, then count. The two results must be equal.

### Third experiment: two books and a lid

You need two heavy books, the lid of a jam jar, and a table. Make a mark on the edge of the lid. Lay the lid flat on the table and push the two books against it, one from the north and one from the south, so that it is held gently between them. Now slide the books along, always in the direction of their edges, and see that the lid does not slip.

The lid from the plum jam was $7$ centimetres wide, so its edge was about $22$ centimetres long. The lower book stays where it is, and the upper one slides $22$ centimetres to the east, one whole edge of the lid. How many times does the lid turn? Guess before you look at Figure 5. Oliver said: once.

![Figure 5. Three ways to slide two books, seen from above. All ways are in centimetres.](figs/05-en.svg)

It is half a turn. The lid itself also goes east, but only half as far as the book, $11$ centimetres. So it rolls $11$ centimetres along the lower book, which does not move. A wheel that rolls $11$ centimetres lays $11$ centimetres of its edge down on the ground. For the lid this is half of the $22$, and so it is half a turn.

| Upper book | Lower book | The lid goes | The lid turns |
|---:|---:|---:|---|
| $22$ to the east | $0$ | $11$ to the east | half a turn, clockwise |
| $11$ to the east | $11$ to the west | $0$ | half a turn, clockwise |
| $11$ to the east | $11$ to the east | $11$ to the east | not at all |

No book went in a circle, and yet the lid turned. It goes with the mean of the two books, and it turns with their difference. This is the wind $(y,0)$ from Chapter 13.6 on a kitchen table: what turns is the change from south to north, and not the speed itself.

On the last piece of paper Alice drew a wind with four dials:

$$P=ax+by,\qquad Q=cx+dy.$$

Each dial stands at $-1$, $0$ or $1$. For $a=c=d=0$ and $b=1$ it is the wind of the lid. Around the unit square the wind gives $c-b$ along the fence and $a+d$ across it, because these are its scalar curl and its divergence, and they are the same at each place. *Find a wind that really blows, but does not turn the straw cross and carries as much in as out.*

::: {.play #two-dials}
![Figure 6. The four dials stand on the wind (y, 0), drawn round the place (0, 0). It turns the cross clockwise and carries as much in as out.](figs/06-en.svg)

On paper: choose the four numbers, draw the arrows at the places $(\pm1,0)$, $(0,\pm1)$ and $(\pm1,\pm1)$, and calculate $c-b$ and $a+d$. There are $81$ positions of the dials. One of them is no wind at all, and eight others do what you want.
:::

## Puzzles

1. Oliver walks counterclockwise round the field with the corners $(0,0)$, $(1,0)$ and $(0,1)$. The wind is $(x+y,\,2x-y)$. What does he have in his book? Do it without the three sides.
2. A field has the corners $(1,0)$, $(5,1)$, $(4,4)$ and $(0,3)$, in this order. What is its area? The farmer's nephew wrote the corners down as $(1,0)$, $(4,4)$, $(5,1)$, $(0,3)$ and got another result. Which one, and what did he walk?
3. How many crossings of the squared paper lie inside the field of Puzzle 2? Do not count them one by one.
4. Round the outer fence of a field Alice finds $50$. Round the pond in it she finds $8$. She walked both counterclockwise. What is the sum of the scalar curl over the field without the pond? If the scalar curl is $2$ everywhere there, how large is this field?
5. The wind from Chapter 13.4 blows round a pole at $(0,0)$. What does it give along each of these walks: twice round the pole counterclockwise, once round it clockwise, and once round the rectangle with $x$ from $1$ to $2$ and $y$ from $-1$ to $1$?
6. (This one is harder.) The great-grandfather left a flower bed with four points. Its edge is $(\cos^3t,\,\sin^3t)$ with $t$ from $0$ to $2\pi$. What is its area? It helps to take half of the sum of $x\,dy-y\,dx$.
7. Two fields of squared paper lie side by side. Their common hedge is one unbroken line, and they touch nowhere else. On this hedge lie $k$ crossings, with both ends. Suppose that the rule of Pick is right for each of the two fields. Show that it is right for the large field that one gets without the hedge.
8. Find a wind whose flux out of each field is the area of this field. Is there only one?

::: {.answers}
**Answers.**

1. The scalar curl is $2-1=1$ at each place. So the book says $1$ times the area, $\frac12$.
2. The cross products are $1\cdot1-5\cdot0=1$, $5\cdot4-4\cdot1=16$, $4\cdot3-0\cdot4=12$ and $0\cdot0-1\cdot3=-3$. Half of the sum $26$ is $13$. The nephew got $4-16+15-3=0$. His walk crosses itself, like a bow tie. One half lies on his left and the other on his right, and the two areas are equal.
3. On the fence only the four corners are crossings. Pick's rule says $13=I+\frac42-1$, so $I=12$.
4. The pond must be walked clockwise, with the field on the left, so it counts $-8$. The sum is $50-8=42$. With the scalar curl $2$ everywhere the field has the area $21$.
5. $4\pi$, $-2\pi$ and $0$. In the last walk the pole is outside, and inside the rectangle the scalar curl is $0$ everywhere.
6. $x\,dy-y\,dx=\bigl(3\cos^4t\sin^2t+3\sin^4t\cos^2t\bigr)\,dt=3\sin^2t\cos^2t\,dt$, because $\cos^2t+\sin^2t=1$. This is $\frac34\sin^22t\,dt$, and the mean of $\sin^22t$ is $\frac12$. So the sum over the round is $\frac34\cdot\frac12\cdot2\pi=\frac{3\pi}4$, and the area is half of it, $\frac{3\pi}8\approx1{.}18$.
7. The two ends of the hedge stay on the fence, and the $k-2$ crossings between them are now inside. So $I=I_1+I_2+k-2$. On the fence the two fields together counted each of the $k-2$ twice, and each of the two ends twice as well. So $B=B_1+B_2-2(k-2)-2$. Then $I+\frac B2-1=I_1+I_2+\frac{B_1}2+\frac{B_2}2-2$, and this is the sum of the two areas. The hedge falls out here too.
8. The divergence must be $1$ at each place. For example $(x,0)$, $(0,y)$ or $\bigl(\frac x2,\frac y2\bigr)$. There are as many as you like, because one can add each wind whose divergence is $0$.

*The common hedges.* The first wish: the three tiles with $4$ and $-1$ in the north row and $5$ below the $-1$, together $8$. The second wish: $16$, with all tiles but those with $-5$, $-1$ and $-5$. The seven positive numbers have the sum $21$, and the cheapest way to join them in one piece is to take the $-2$ and the $-3$ as well.

*The four dials.* One needs $c=b$ and $d=-a$. The eight winds are $(x,-y)$, $(y,x)$, $(x+y,\,x-y)$, $(x-y,\,-x-y)$, and the same four with all signs changed.
:::

## The notebook of the chapter

Later Alice wrote the whole chapter on the back of the grandmother's accounts. To save space she wrote $Q_x$ for $\frac{\partial Q}{\partial x}$, the slope of $Q$ to the east, and $P_y$ for $\frac{\partial P}{\partial y}$, the slope of $P$ to the north. $P_x$ and $Q_y$ are meant in the same way.

| Tale | The question | What one writes down | Take care |
|---|---|---|---|
| The cabbage bed | What does a round in the wind give? | $\oint P\,dx+Q\,dy=\iint(Q_x-P_y)\,dA$ | It is a sum. It says nothing about one place |
| The stream | What if an edge is bent? | Strips to the north for $P$, strips to the east for $Q$ | Each strip must be in one piece |
| The hedge | What if the field is a horseshoe or has a pond? | Common hedges fall out. Walk the pond clockwise | The wind must be the same on both sides of the hedge |
| The goat | How crooked may the fence be? | As you like, if it does not cross itself | No pole may stand inside where the wind breaks down |
| The rent | How large is the field? | $\oint x\,dy$, or half of the cross products | Clockwise it is negative |
| The hay | What blows across the fence? | $\oint P\,dy-Q\,dx=\iint(P_x+Q_y)\,dA$ | Out is on the right hand |

::: {.verse}
**Out of Habit**

| She walked round the field, and she walked round the pond,
|     She never set foot in the hay.
| She knew what was in it and what lay beyond
|     And how much the wind blew away.
|
| She walked with a wheel and she walked with a string,
|     Round puddles, a goat and a pole.
| And always the edge told her only one thing:
|     One number, the sum of the whole.
|
| Now the grass has been cut and been raked into heaps,
|     There is nothing to harm on the ground.
| She could cross in the middle with jumps and with leaps.
|     She still, out of habit, goes round.
:::

## The next door

At ten o'clock somebody heard the first drops, and everybody remembered the hay. They ran out. Behind the barn stood the haystack, round as half a ball. The farmer pulled a sheet of cloth over it, and it fitted so well that it must have been sewn for this heap.

Oliver walked once round its foot, with the heap on his left. That was habit by now. The foot was a circle with the radius $2$ metres, and his walk gave $4\pi$, about $12{.}6$ square metres. That was the ground under the hay. The cloth above it was larger, and of this his walk said nothing.

So he took a sheet of squared paper to count squares, and laid it against the cloth. On the table the paper had been flat. Here it made one crease after another, and in each crease squares lay on top of each other, and many of them only in part. Which ones should he count?

![Figure 7. The cloth over the hay, and a sheet of squared paper that does not want to lie on it.](figs/07-en.svg)

All fields of this chapter were flat. How does one measure a cloth that is bent?
