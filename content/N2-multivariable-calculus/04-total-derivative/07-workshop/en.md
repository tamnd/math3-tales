---
title: The Mountain on the Kitchen Table
form: 2
quote: "Please do not eat the mountain. It is needed again tomorrow."
by: "Notice on the kitchen door of the hut"
---

In the evening Edmund laid a cloth over the plaster mountain and counted the slices. One was missing, as always. Then he took the lamp and went into the kitchen, where Alice and Oliver had already begun to build mountains of their own.

There were potatoes, a pencil, a stack of coins and a balloon that somebody had left at the hut after a birthday. Edmund fetched his stamps, just in case. This page tells what the three of them tried, and how you can do it too. The answers stand at the end, after the puzzles. Guess first.

## The laboratory

### First experiment: the board on the coins

You need a stiff square board, for example a piece of thick card, $20$ centimetres long and $20$ wide, and some coins. Call its sides east and north, as on a map. The corner in the southwest lies on the table, and a strip of tape holds it there. Push a stack $2$ centimetres high under the corner in the southeast, and a stack $4$ centimetres high under the corner in the northwest. The board now stands on these three points, and its fourth corner hangs in the air. The tape is needed: the middle of the board lies just above the line from stack to stack, so without the tape the board could tip over to the fourth corner.

![Figure 1. The board on the table. Three corners have a height already. Which height has the fourth? The pencil lies from west to east, and it rolls down to the south.](figs/01-en.svg)

1. How high is the fourth corner? Write down a number, and then measure.
2. Lay a round pencil on the board. In most directions it rolls away. In which direction does it stay? Calculate the arrow of the board first, and draw it.
3. Exchange the two stacks. What becomes of the arrow?

The pencil is the one from the end of 4.6. In Figure 1 it lies from west to east, so it can roll only to the north or to the south. It rolls, because the board has a slope in this direction. Turn the pencil, and the direction in which it can roll turns too. Look for the position in which the slope in the rolling direction is $0$.

### Second experiment: the arrow in the fog

Early in the morning there is fog, and nobody sees the mountain. You stand at a post. You may choose a direction, walk a few steps, come back, and say how steep it was. Somewhere in the fog there is the steepest way up. How many directions must one measure to know it?

On a screen you can choose a direction with the slider and measure. Press "This way is up!" when you are sure.

::: {.play #foggy-arrow}
![Figure 2. Three posts in the fog. At each of them two slopes were measured, in metres for a kilometre. Where does the arrow point?](figs/02-en.svg)

On paper: take the three posts of the picture. At A the slope to the east is $120$ and to the north $160$. At B it is $50$ to the east, and $0$ to the northwest. At C it is $0$ to the east, and $-80$ in the direction $(\frac35,\frac45)$. Find the arrow for each post. All three stand on ground where a board fits.
:::

Then try to hide an arrow in such a way that two measurements are not enough. There is one way to choose the two directions badly.

### Third experiment: a mountain in a plate

Cut a round potato into two halves, and lay one half on its flat side in a deep plate. This is the mountain. You also need a toothpick, a postcard and a jug of water.

1. Pour in water until it stands $1$ centimetre high, and scratch the shore into the potato with the toothpick. Pour in the next centimetre, scratch again, and go on until only an island is left. Each scratch is a contour line.
2. Pour the water away and look straight down from above. Where do the lines lie close together, and how does the potato feel there under your finger?
3. Hold the postcard so that it touches the potato at one place only and does not rock. That is the tangent plane. Now push the toothpick through the card into the potato, square to the card.
4. Look straight down again. The toothpick leans to one side. Which angle does it make with the scratch next to it, and does it lean uphill or downhill? Is there a place at which it stands upright?

![Figure 3. Left: the potato from the side, with the heights of the water and the card at one place. Right: the same potato from above. The point is the place of the card, and the toothpick stands square to the card.](figs/03-en.svg)

Then roll a piece of paper to a pointed hat, and try to lay the card on its tip. It rocks, however you hold it. Here Edmund did not get his stamp out.

### Fourth experiment: the stamp

The snow slope of 4.3 has the height $xy$, with $10$ metres as the unit to the side. Edmund has put in a new stake at $(-1,2)$, in the west, where the height is $-2$ metres. Which board gets the stamp FITS AT here?

One board has two tilts, one to the east and one to the north. For each board you can go around the stake in a circle and note, for every direction, the gap divided by the distance. Then you make the circle smaller. On a screen the machine does the noting, and you turn the two tilts until the line sinks to $0$.

::: {.play #fitting-board}
![Figure 4. All around the stake (−1, 2), for the level board. Along the bottom run the directions, and the height of the line is the gap divided by the distance. The circle has the radius 0.01, and the line still does not sink.](figs/04-en.svg)

On paper: there are three boards with the tilts $(2,1)$, $(2,-1)$ and $(1,-1)$. For each of them, go the step $(0.1,\ 0.1)$ and then the step $(0.01,\ 0.01)$ from the stake. Calculate the true height, the height of the board, and the gap divided by the distance. One direction alone cannot prove that a board fits, but it can prove that one does not.
:::

### Fifth experiment: two squares on a balloon

Draw two squares on the balloon before you blow it up: one with sides of $3$ centimetres, and one as small as the pen allows, both near the same place. Now blow. The large square gets bent sides and crooked corners. The small one still looks almost like a tile, only larger and perhaps pushed out of shape.

![Figure 5. A large and a small square, before and after. What the rubber does to the small one is almost a matrix.](figs/05-en.svg)

That is the matrix of 4.4. It belongs to one place on the rubber, and it is right for small squares there. In Figure 5 the small square also leans. Take an easier balloon, on which nothing leans: there a small square with sides of $5$ millimetres has become a rectangle with sides of $15$ and $10$ millimetres. What are the numbers of the matrix if you lay east along the longer side, and what is its determinant?

## Puzzles

1. What are the two partial derivatives of $x^2y$ at $(3,2)$?
2. At a post the arrow is $(100,50)$. Oliver walks along $(3,4)$ and says that the slope is $500$. Alice says $100$. Who is right about a slope, and what has the other calculated?
3. A glass ball with the radius $3$ has its middle at the origin. Its upper half has the height $\sqrt{9-x^2-y^2}$. Which board touches it above the place $(1,2)$? And where does the toothpick point if it is square to the board?
4. A machine takes in three numbers and gives back two: $(x,y,z)$ becomes $(xy,\ yz)$. How many rows and columns has its matrix? What does it look like at $(1,2,3)$?
5. Another machine turns $(x,y)$ into $(x^2-y^2,\ 2xy)$. What does it do to a small square near $(1,1)$? How many times as large does it get?
6. The height $\lvert xy\rvert$ has a board at $(0,0)$. Which? Can Edmund also sign his form of 4.5 there?
7. Near a post the contour line runs exactly to the northeast. To the east the slope is $200$. What is the arrow?
8. Around a pot of soup the temperature is $50-3\,(x^2+y^2+z^2)$ degrees. The numbers $x,y,z$ say how far one is from the soup to the east, to the north and upwards. The unit is $10$ centimetres. A fly hovers at $(1,2,2)$, where it has $23$ degrees. Which way must it fly to get warm as fast as possible?

::: {.answers}
**Answers.**

1. With $y$ held still, $2xy=12$. With $x$ held still, $x^2=9$.
2. Alice. The step $(3,4)$ is five units long. On the board one rises by $3\cdot100+4\cdot50=500$ on this whole step, and that is $100$ for one unit.
3. At $(1,2)$ the height is $2$, and the slopes are $-\frac12$ and $-1$. So the board is $z=2-\frac12(x-1)-(y-2)$, or $x+2y+2z=9$. The toothpick points along $(\frac12,1,1)$, and that is the direction of $(1,2,2)$. It comes straight out of the middle of the ball.
4. Two rows, one for each number that comes out, and three columns. At $(1,2,3)$ it is $\begin{pmatrix}2&1&0\\0&3&2\end{pmatrix}$.
5. At $(1,1)$ the matrix is $\begin{pmatrix}2&-2\\2&2\end{pmatrix}$. Its columns are square to each other and equally long, so a small square becomes almost a square, turned by $45$ degrees. The determinant is $8$, so its area gets about eight times as large.
6. The level board. The gap is $\lvert hk\rvert$, at most $\frac12(h^2+k^2)$, and divided by the distance $d$ it is at most $\frac d2$. But the form cannot be signed. At the place $(0,y)$ with $y\ne0$ the cut to the east has a sharp bend, so there is no slope to the east at all.
7. The arrow is square to $(1,1)$ and begins with $200$. So it is $(200,-200)$, and it points to the southeast, with the length of about $283$.
8. The arrow is $(-6x,-6y,-6z)$, and that is $(-6,-12,-12)$ at the fly. It points straight to the soup, and its length is $18$. At first it gets warmer by $18$ degrees for one unit, and that is $1.8$ degrees for a centimetre.

*The board on the coins.* On a flat board the rises add, so the fourth corner is $2+4=6$ centimetres high. The tilts are $\frac2{20}$ and $\frac4{20}$, so the arrow is $(0.1,\ 0.2)$. The pencil stays if it lies along the arrow: two parts to the north for one part to the east. Then it can roll only square to the arrow, and there the slope is $0$. After the exchange it is two parts to the east for one to the north.

*The arrow in the fog.* A: $(120,160)$, with the length $200$. B: the arrow is square to the northwest and begins with $50$, so it is $(50,50)$. C: it is $(0,-100)$, because $\frac45\cdot(-100)=-80$, so up is straight to the south. Two measurements are enough, unless the two directions lie in one line. Then the second one only tells what the first one has told already.

*The mountain in the plate.* Where the lines are close, the potato is steep. Seen from above, the toothpick makes a right angle with the scratch, and it leans downhill. It stands upright where the card lies level, for example on the top.

*The stamp.* The true heights are $-1.89$ and $-1.9899$. For $(2,1)$ the quotients are about $1.34$ and $1.41$, for $(1,-1)$ about $0.78$ and $0.71$, and for $(2,-1)$ about $0.071$ and $0.0071$. The board with the tilts $2$ and $-1$ gets the stamp. Its gap is $hk$ for each step, and $\lvert hk\rvert$ divided by the distance $d$ is at most $\frac d2$.

*The balloon.* The longer side has become three times as long, and the other one twice. The matrix is $\begin{pmatrix}3&0\\0&2\end{pmatrix}$, and the determinant is $6$: from $25$ to $150$ square millimetres.
:::

## The notebook of the chapter

| Tale | The question | What one writes down | The picture | Take care |
|---|---|---|---|---|
| 4.1 | How steep is it to the east? | $\frac{\partial f}{\partial x}$ and $\frac{\partial f}{\partial y}$ | The edge of a cut | Say the place and the direction |
| 4.2 | Are two slopes enough? | The two plaster models | The thimble that tips over | Not even all straight lines are enough |
| 4.3 | What is the derivative? | $Df(\mathbf a)$, and the gap divided by the distance goes to $0$ | The flat board | On all ways at once |
| 4.4 | And if several numbers come out? | The Jacobian matrix $J$ | The small square of cloth | A column for each variable, a row for each result |
| 4.5 | When may one leave out the test? | $f\in C^1$ | The walk around the corner | It is enough, and it is not needed |
| 4.6 | Which way is up? | $D_{\mathbf u}f=\nabla f\cdot\mathbf u$ | The arrow and the bench | Only where a board fits, and only for this place |

::: {.verse}
**Ask Again**

| An arrow shows the way from here.
|     It may be wrong next door.
| So ask again at every post,
|     As you have asked before.
|
| Lay down a board and watch the gap,
|     Then make the distance small.
| If gap by distance dies away,
|     The board has told you all.
:::

Edmund read the table twice, and found it in order. He stamped it in the lower right corner: FITS AT, and behind it he wrote, *the kitchen table*.

## The next door

Before sunrise a bell rang beside the hut. It was the cable. Two cabins hang on it, and when one goes up, the other comes down. The keeper of the cable had screwed a clock and a thermometer to the window of one of them.

Oliver got in and put his nose to the glass. At the hut the thermometer had shown one thing, and a few minutes later it showed less. He knew by now how the cold depends on the place: higher up it is colder, and an arrow says how much. But he was not standing at a place. He was sitting in a cabin, and the cabin was moving.

![Figure 6. The cable from the hut to the summit, with its two cabins. Oliver sits in the lower one. The clock says when, the thermometer says how cold.](figs/06-en.svg)

"How cold it is depends on the place," said Alice. "And the place depends on the time."

We know the slope at each place. But we move, and the cold depends on the height. How fast does it change for us?
