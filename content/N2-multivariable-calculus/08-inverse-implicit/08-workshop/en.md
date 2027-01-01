---
title: What Sevlumma Left Behind
form: 2
quote: "People come to me to look round a corner. Then they see their own hair, and the corner is forgotten."
by: "The pocket mirror of a mapmaker"
---

Sevlumma left at five in the morning and took such care with the door that only the mule heard her go. The mule told everybody.

So Alice and Oliver came into the kitchen much too early. On the table lay the three things from the evening, each with a slip of paper on it. On the crumpled map it said "Prick me", on the sheet of paper "Follow me", and on the mirror "Turn me until nothing breaks".

"She could have written what it is for," said Oliver. Here is what they found out before breakfast. You need a pin, a pencil, squared paper and a small mirror without a frame.

## The laboratory

### First experiment: a pin through a folded map

A whole map is too much for the beginning. Cut a strip of paper $24$ cm long and write the centimetres from $0$ to $24$ on it. Fold it at $10$ and fold it back at $14$, so that it lies flat in three layers, like a letter. Now lay it along a ruler, with its beginning at $0$. Each place of the strip now has a number, the one below it on the ruler. The pin asks the other way round: which places of the strip have this number?

![Figure 1. Above the strip with its two creases, below the folded strip from the side, with the layers drawn apart. The pin goes down at 8 on the ruler.](figs/01-en.svg)

Guess first: if you push the pin through at $8$, how many holes will the strip have, and where? Then prick it, unfold it and read.

| Pin at | Holes in the strip at | How many |
|---:|---|---:|
| $4$ | $4$ | $1$ |
| $6$ | $6$ and $14$ | $2$ |
| $8$ | $8$, $12$ and $16$ | $3$ |
| $10$ | $10$ and $18$ | $2$ |
| $13$ | $21$ | $1$ |

Three places have the same number $8$. Whoever reads only the ruler cannot say which was meant. But put a finger on the hole at $12$. Near this finger the strip lies in one layer, and if the pin moves a little, to $8.3$, then the hole near the finger moves to $11.7$ and to no other place. So each of the three holes has its own way back: $s=p$ near the first, $s=20-p$ near the second, $s=p+8$ near the third, where $p$ is the place on the ruler and $s$ the place on the strip.

At a crease there is no such way back. Close to the crease at $10$ there are always two places with the same number, $9.9$ and $10.1$ for example. No part of the strip near this crease lies at $10.1$ on the ruler.

![Figure 2. The same strip as a graph. To the right the place on the strip, upwards the place on the ruler. The dashed line is the pin at 8.](figs/02-en.svg)

Oliver looked at the last column and said that one or three holes are fine, and two holes only come from hitting a crease. Would it stay so with more folds? Fold your strip as often as you like, wherever you like, always flat. Put the pin anywhere between the two ends of the folded strip, but not on a crease. Count. Alice got $5$, then $3$, then $5$ again, and never an even number.

The reason is a walk. Go along the strip from its beginning to its end. The beginning lies on one side of the pin, the end on the other. At each hole you pass the pin, once from left to right, the next time from right to left, and so on in turn. In the end you are on the other side. So you have passed it an odd number of times.

Now crumple a real map, press it flat and prick it. Nobody can tell you beforehand how many holes it will have. But round each hole that is not on a crease there is a small piece of map that lies smooth, and for this piece the way back is safe.

### Second experiment: follow me

This experiment needs the moor of the first tale. A place $x$ to the east and $y$ to the north of the pole, in hundreds of paces, has the two numbers $x^2-y^2$ and $2xy$. Alice sits at the hat rock $(1,\ 0.5)$, and its numbers are $0.75$ and $1$. Oliver's snail sits at $(-1,\ -0.5)$ and has the same numbers.

Now somebody changes the numbers a little, and Alice goes to the place that has the new numbers. There are two such places, and she always takes the nearer one. Then the numbers change again, and so on. She never jumps.

The task: *lead the numbers on a walk that ends at $0.75$ and $1$ again, and bring Alice to the snail.* Do you think that it can be done? If nothing ever jumps, should she not come home when the numbers come home?

::: {.play #follow-me}
![Figure 3. Left the moor with the pole in the middle, the hat rock, the snail and Alice. Right the two numbers as a point. The point has eight stations on a circle, and for each station there are two places on the moor, drawn as rings.](figs/03-en.svg)

On paper: the eight stations on the right are numbered. Begin at the hat rock. For station 1 look at the two rings with a 1, mark the one that is nearer to Alice, and go on from there to station 2. After station 7 comes station 0 again, the numbers of the beginning. Where does she stand now? Then choose a walk of your own. If the numbers go to the distance $r$ and the angle $\alpha$, measured from the east, the two places lie at the distance $\sqrt r$ and at the angles $\frac\alpha2$ and $\frac\alpha2+180^\circ$.
:::

When you have done it, try two things more. Lead the numbers on a second round of the same kind. Then lead them on a round as large as the square frame on the right allows, but so that Alice comes home. What makes the difference between the two kinds of rounds? The answer stands at the end of the puzzles.

### Third experiment: turn me until nothing breaks

On squared paper draw the curve $x^2+2y^2=3$ with $5$ cm for each $1$. It is the cut through the egg of the sixth tale. In centimetres, these points lie on it, and with their mirror images in both axes you have enough for the whole curve:

| To the right | $0$ | $2.5$ | $5$ | $7.5$ | $8.7$ |
|---|---:|---:|---:|---:|---:|
| Up | $6.1$ | $5.9$ | $5$ | $3.1$ | $0$ |

Put the mirror upright on the point $5$ to the right and $5$ up, straight across the curve. In the mirror the curve goes on, but it has a corner at the glass. Turn the mirror slowly until the corner is gone and the curve runs into its own image without a break. Hold it still and draw a pencil line along its foot.

![Figure 4. The mirror stands across the curve at the point (1, 1). Left it points to the middle, and the curve breaks at the glass. Right it has been turned until nothing breaks. The dashed part is what one sees in the mirror.](figs/04-en.svg)

Where does this pencil line meet the long axis? Oliver was sure that it goes to the middle. Do it for three points and measure. Then compare:

| Point, to the right | Mirror line meets the long axis at |
|---:|---:|
| $2.5$ cm | $1.25$ cm |
| $5$ cm | $2.5$ cm |
| $7.5$ cm | $3.75$ cm |

It is always half as far. Your line may miss this by some millimetres, for it is hard to see a very small corner. Nothing breaks when the mirror stands at a right angle to the curve. Then it stands along the arrow of the height $x^2+2y^2$, and this arrow is $(2x,\ 4y)$. Go from the point $(x,\ y)$ along the pencil line down to the axis. For each $4y$ down the line goes $2x$ to the left, so for $y$ down it goes $\frac x2$ to the left, half the way to the middle. The mirror has found the arrow without any slopes.

In the end draw a large figure eight and put the mirror on the crossing. Look at one branch only, and turn the mirror until this branch goes on in its own direction. The other branch gives a second position. The arrow at this point is $0$ and gives none. You will also find two positions, along the two axes of the eight, in which nothing breaks at all. There each branch runs into the image of the other one, and so they are no answer for a single branch.

## Puzzles

1. Somebody on the moor calls the numbers $3$ and $4$. At which two places can he be? He adds that he hears the snail breathing. Which place is it?
2. A folded strip has been pricked once, somewhere between its two ends. It has four holes. What do you know about the pin?
3. A photocopy of a map, at three quarters of its size, lies anywhere on the map, which measures $60$ cm from corner to corner. Point to any place, find this place on the copy, point to what lies under it, and so on. After how many steps are you surely within $1$ mm of the point that lies exactly on its own place?
4. At a rock the two numbers are $5$ and $2$, and the table of slopes there has the rows $(3,\ 1)$ and $(2,\ 1)$. Somebody near this rock calls $5.1$ and $2.1$. In which direction do you look for him first?
5. The curve $x^2+xy+y^2=7$ goes through $(1,\ 2)$. What is its slope there? At which two places of the curve can $x$ not lead?
6. Three numbers obey $x+y+z=6$ and $xyz=6$. Near $(1,\ 2,\ 3)$, can $z$ lead and the others follow? If $z$ grows a little, what do $x$ and $y$ do?
7. A country has the height $x^3-3x+y^2$. At which heights must one go and look whether the height line crosses itself? What does one find there?
8. Newton's method is to solve $x^2=y$ and $y^2=x$. Start at $(2,\ 2)$ and do two steps. Where does this lead? Why is there no step from $(\frac12,\ \frac12)$?

::: {.answers}
**Answers.**

1. $(2,1)$ and $(-2,-1)$, since $4-1=3$ and $2\cdot2\cdot1=4$. The snail sits at $(-1,-0.5)$, and $(-2,-1)$ is the nearer of the two.
2. It hit a crease. Away from the creases the number of holes is odd.
3. After $23$ steps. The distance is at most $600$ mm in the beginning, and each step multiplies it by $\frac34$. After $22$ steps the bound is $1.07$ mm, after $23$ steps $0.80$ mm.
4. Exactly to the north. The step must satisfy $3h+k=0.1$ and $2h+k=0.1$, so $h=0$ and $k=0.1$.
5. The slopes of the condition are $2x+y=4$ and $x+2y=5$, so the curve has the slope $-\frac45$. $x$ cannot lead where $x+2y=0$. With $x=-2y$ the condition becomes $3y^2=7$, and the two places are about $(-3.06,\ 1.53)$ and $(3.06,\ -1.53)$. There the curve stands upright.
6. Yes. The columns of $x$ and $y$ in the table are $(1,\ 6)$ and $(1,\ 3)$, and their determinant is $3-6=-3$. For the slopes one has $x'+y'=-1$ and $6x'+3y'=-2$, so $x'=\frac13$ and $y'=-\frac43$. $x$ grows slowly and $y$ falls.
7. The arrow is $(3x^2-3,\ 2y)$, and it is $0$ at $(1,\ 0)$ and $(-1,\ 0)$. The heights are $-2$ and $2$. At $(1,\ 0)$ lies a hollow, and the height line has a single point there. At $(-1,\ 0)$ lies a pass, and there the line of the height $2$ crosses itself.
8. By symmetry both steps are equal, and $4h-h=-2$. This leads to $(\frac43,\ \frac43)$, then to $(\frac{16}{15},\ \frac{16}{15})$, and on to $(1,\ 1)$. At $(\frac12,\ \frac12)$ the table has the rows $(1,\ -1)$ and $(-1,\ 1)$, and its determinant is $0$.

*Follow me.* A walk of the numbers once round $0$ brings Alice to the snail, for her angle is half the angle of the numbers. A second round brings her home. A walk that does not go round $0$ brings her home, however large it is. And if the numbers go through $0$ itself, then Alice stands at the pole, and there nobody can say which of the two ways is hers.
:::

## The notebook of the chapter

Alice wrote on the back of the crumpled map, because there was most room.

| Tale | The question | What one checks | What one gets | Take care |
|---|---|---|---|---|
| Two rocks | Do the numbers tell the place? | $\det DF(a)\ne0$ | One way back near $a$ | Far away there may be a twin |
| The map on the floor | Does a point lie on its own place? | A fixed factor below $1$, and nobody leaves | Exactly one such point | "Nearer" alone is not enough |
| There and back | How does one find the way back? | The same table at each step | A rule that comes nearer and nearer | The disc may be small |
| A list for a line | Can $x$ lead? | $F_y\ne0$ | $y=g(x)$ near the place, with the slope $-\frac{F_x}{F_y}$ | Where the line stands upright, let $y$ lead |
| The ring on the ball | Which numbers lead, if there are many? | The determinant in the columns of the followers | The others follow | To count the conditions is not enough |
| The crossing | Where is a height line surely one smooth line? | The arrow is not $0$ | A smooth piece, with a tangent space | Where the arrow is $0$, go and look |
| The third guess | How does one come near a solution in few steps? | A good start, and a new table each time | The mistake is squared | The start decides which solution |

Oliver read the column "What one checks" aloud from top to bottom. Only the map on the floor can do without slopes. In five rows one asks the slopes at one place, and the answer holds near this place. In the last row one asks them again at each new guess.

::: {.verse}
**Three Holes**

| The pin went down through fold on fold
|     and left three holes behind.
| Each hole leads home, when I am told
|     which one you have in mind.
|
| The numbers took a walk, and then
|     came home, all safe and sound.
| But I was not at home again:
|     they had gone once around.
|
| So ask four slopes, and they will say
|     what lies before your door.
| They know the first steps of the way,
|     and they know nothing more.
:::

## The next door

Under the mirror lay a fourth slip, which nobody had seen. "I take the straight path that runs past the summit," Sevlumma had written. "I do not go up, my bag is too heavy. But at the highest place of my path I shall wave a red scarf at seven o'clock."

It was ten to seven. Oliver ran to the window and turned the telescope to the summit. Alice told him that she would not be there. The path does not go there.

![Figure 5. The map round the summit with its height lines, and the straight path that runs past it. It crosses the line of 1400 metres twice.](figs/05-en.svg)

On the path it goes up at first, and later down again. So somewhere there is a highest place. But the country itself is not level there: whoever leaves the path towards the summit still goes up. So the rule of Chapter 7, "look for the places where all slopes are $0$", finds nothing on this path. Where must Oliver point the telescope?
