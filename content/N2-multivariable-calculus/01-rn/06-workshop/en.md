---
title: Four Glasses and Two Pins
form: 2
quote: "Four glasses, two pins, one tea towel, and a mule, if you have one."
by: "Shopping list for the laboratory"
---

The kitchen table came first. It was too large for every door in the mountains, and so Sevlumma's hut was built round it. She is the mapmaker here. She draws a thing only after she has stood beside it, and her kitchen is the one room of which there is a complete map.

On this table Alice and Oliver laid out what stood on the list. The pins came from the map, the towel was the one that nobody would miss, and the glasses had to be given back clean. A mule was not to be had at short notice. But one stood outside and looked in at the window, and Professor Abel said that this would do.

![Figure 1. Everything on the shopping list. The mule is outside.](figs/01-en.svg)

All three experiments work in your kitchen too. Each begins with a guess. Write it down before you touch anything. The results stand at the end of the puzzles, with the answers.

## The laboratory

### First experiment: all the inns at once

You need squared paper on a piece of cardboard, two pins, a pencil and a string.

In tale 1.2 the landlord of "The Short Cut" had pulled his inn from place to place, to find one where the way over the inn is short. He could have done it with a string. Stick the pins into the paper, $6$ centimetres apart. They are the ends of the road. Tie the string to both, so that exactly $10$ centimetres lie between them. Pull it tight with the pencil. Where the tip stands, there could be an inn, and for the crow the way over this inn is $10$ centimetres long. Now let the pencil run, and keep the string tight.

![Figure 2. One inn. From the left pin over the pencil to the right pin it is 10 centimetres, wherever the pencil goes.](figs/02-en.svg)

- What kind of line do all these inns make? How far from the road do you get above its middle, and how far beyond each pin?
- What is left of the line if the string has only $6$ centimetres? And what with $5$?

Then ask the mule. It goes only east, west, north and south, and its ruler is the sum from tale 1.3. Draw two huts on two corners of squares, one $4$ squares further east and $3$ squares further north than the other. The direct way costs the mule $7$.

- At how many corners can an inn stand so that the way over it costs the mule $7$ too, and not one step more? Count the corners with the two huts as well. For the crow there would be just these two.

### Second experiment: the towel that leans

You need the towel, a saucer, a pen that can be washed out, and a second person. Draw round the saucer. One person holds the lower edge of the towel on the table. The other pulls the upper edge to the right, without lifting it and without letting it come lower.

In tale 1.4 a bar had slid in this way under a sleeping cat, and the arrow $(x,y)$ had become $(x+y,y)$. The direction that stretched most was not north and not north-east. It lay near $58°$, counted from the east, and the factor there was about $1.618$. This time you choose how far the bar slides. If it slides $s$ squares for each square of height, then

$$(x,y)\to(x+s\,y,\ y).$$

- Let the bar slide twice as far as in the tale, so $s=2$. Does the best direction move towards north or towards east? Where is it?
- There is also a direction that shrinks most. What angle lies between the two?
- Now let the bar slide by almost nothing. Where does the best direction go?

::: {.play #tea-towel}
![Figure 3. A circle on the towel and an arrow of length 1 that points to 30°. What the towel looks like after the pull stays covered until you have guessed.](figs/03-en.svg)

On paper: draw an arrow of length $1$ in your direction and read off $x$ and $y$. For $s=2$ the new arrow is $(x+2y,y)$, and its length is $\sqrt{(x+2y)^2+y^2}$. Here are the first three tries:

| Direction | Arrow before | Arrow after, $s=2$ | Length after |
|---|---|---|---:|
| $0°$ | $(1,0)$ | $(1,0)$ | $1$ |
| $45°$ | $(0.707,\,0.707)$ | $(2.121,\,0.707)$ | $2.236$ |
| $90°$ | $(0,1)$ | $(2,1)$ | $2.236$ |
:::

### Third experiment: the officer and the glasses

You need four glasses, a spoon, some water and a flower that is thirsty. Put $1$, $3$, $4$ and $5$ spoonfuls into the glasses. That makes $13$. The customs officer of tale 1.5 allows $6$ for all four together, so $7$ spoonfuls go to the flower. He does not say from which glass.

![Figure 4. The four glasses before the officer came.](figs/04-en.svg)

Write down what you pour out as a list. It is an arrow with four numbers, and you look for the shortest one. You can only pour out, and a glass can give no more than it has. Here are two tries:

| Poured out of glasses 1 to 4 | The crow's ruler | The mule's ruler, the sum | The ruler of the two men, the largest number |
|---|---:|---:|---:|
| $(0,0,2,5)$ | $\sqrt{29}\approx5.39$ | $7$ | $5$ |
| $(0,1,2,4)$ | $\sqrt{21}\approx4.58$ | $7$ | $4$ |

- What does the recipe of tale 1.5 say, the one that goes back against the pole $(1,1,1,1)$? Try to do it with the glasses.
- Which list is the shortest for the crow that your glasses can carry out?
- What do the mule and the two men with the shovels say about your list?

## Puzzles

1. The hut with the soup is at $(3,1)$, the hay shed at $(4,3)$. What is the walk from the hut to the shed, and where is its middle? Where do you come out if you start at the shed and do the same walk twice?
2. From the inn to the mill it is $7$, from the mill to the quarry $2$. What can you say about the way from the inn to the quarry, if all three are measured by the crow?
3. Look at all roads that are $5$ long for the crow. Which are the cheapest for the mule, and which are the dearest?
4. Oliver has made a third ruler: the larger of the two numbers minus the smaller one, both without their signs. He likes it, because each road exactly to the north-east is free. Which of the three rules of an honest ruler does it break?
5. A machine makes $(x,y)$ into $(x+y,\,x+y)$. What is its operator norm? Is there an arrow that it loses altogether?
6. Find two machines that have the operator norm $2$ each, and which together, one after the other, make $\mathbf 0$ out of each arrow.
7. A snow slope goes through $(6,0,0)$, $(0,3,0)$ and $(0,0,2)$, in metres. Write it down with one pole and one number. How far is it from $(0,0,0)$?
8. A disc of radius $1$ lies in the square with the corners $(\pm1,\pm1)$. The corner sticks out of the disc by $\sqrt2-1\approx0.41$. Now do the same in $\mathbb R^4$ and in $\mathbb R^{100}$: a ball of radius $1$, and a box in which each number lies between $-1$ and $1$. How far does a corner of the box stick out there?
9. Is the oval of the string the same kind of oval as the one on the towel? Take the circle $x^2+y^2=1$ and the machine $(x,y)\to(5x,4y)$. Show that each arrow that comes out ends at a place from which the ways to $(-3,0)$ and $(3,0)$ are together $10$ long.

::: {.answers}
**Answers.**

1. The walk is $(4,3)-(3,1)=(1,2)$, and the middle is $(3.5,\,2)$. From the shed you come to $(4,3)+2\,(1,2)=(6,7)$.
2. It is at most $7+2=9$, by the triangle inequality. And it is at least $5$: if it were shorter, the way from the inn over the quarry to the mill would be shorter than $5+2=7$.
3. The cheapest go straight along one direction, such as $(5,0)$, and cost $5$. The dearest lie exactly between, such as $(3.54,\,3.54)$, and cost about $7.07$. This is the inequality of Cauchy and Schwarz with the arrow $(1,1)$: $\lvert x\rvert+\lvert y\rvert\le\sqrt2\cdot5$. The road $(3,4)$ with its $7$ is nearly the dearest.
4. Two of them. The walk $(1,1)$ is not $\mathbf 0$ and gets the number $0$. And a detour can be shorter: $(1,1)$ and $(1,-1)$ cost $0$ each, but together they are $(2,0)$, and that costs $2$. The rule about stretching holds.
5. The length afterwards is $\sqrt2\,\lvert x+y\rvert$, and $\lvert x+y\rvert$ is at most $\sqrt2$ times the length of $(x,y)$. So the factor is at most $2$, and $(1,1)\to(2,2)$ reaches it. The arrow $(1,-1)$ becomes $\mathbf 0$.
6. For example, first $(x,y)\to(2x,0)$ and then $(x,y)\to(0,2y)$. The first leaves only the east part, and the second throws it away. The product of the norms is $4$, and the true value is $0$.
7. We look for $\mathbf a$ with $\mathbf a\cdot\mathbf x=6$ at all three places: $x+2y+3z=6$. The pole is $(1,2,3)$ with the length $\sqrt{14}$, and the distance is $6/\sqrt{14}\approx1.60$ metres.
8. The corner $(1,1,1,1)$ has the length $2$ and sticks out by $1$. In $\mathbb R^{100}$ the corner has the length $\sqrt{100}=10$ and sticks out by $9$, although the ball touches each side of the box. This is the factor of tale 1.3 that grows with $n$.
9. Take the place $(5x,4y)$ with $x^2+y^2=1$. The square of its distance from $(3,0)$ is $(5x-3)^2+16y^2=25x^2-30x+9+16-16x^2=(5-3x)^2$. So this way is $5-3x$ long. In the same way the other is $5+3x$. Together they make $10$.

*The string.* The inns make an oval with the name **ellipse**. Above the middle both halves of the string are $5$ long, half the road is $3$, and by Pythagoras the height is $4$. Beyond a pin you get $2$ centimetres: $8$ there and $2$ back. With $6$ centimetres only the road itself is left. With $5$ there is no inn at all, and the string does not even reach from pin to pin. That is the triangle inequality, made of string.

*The mule.* There are $20$ corners: all those of the rectangle between the two huts. Whoever goes only towards east and north wastes nothing. For the mule, an inn that is no detour need not lie on the straight road.

![Figure 5. Left the line of all inns for 10 centimetres, by the crow. Right the twenty corners at which an inn costs the mule nothing extra.](figs/05-en.svg)

*The towel.* For $s=2$ the best direction moves towards north. It lies at $67.5°$, exactly in the middle between $45°$ and $90°$, where the lengths are equal.

| Slide $s$ | Longest at | Length | Shortest at | Length |
|---|---:|---:|---:|---:|
| $0.5$ | $52.0°$ | $1.281$ | $142.0°$ | $0.781$ |
| $1$ | $58.3°$ | $1.618$ | $148.3°$ | $0.618$ |
| $2$ | $67.5°$ | $2.414$ | $157.5°$ | $0.414$ |

The two directions stand at a right angle each time, before the pull and after it. Put the arrow in the direction $\theta$ (a Greek t) into the machine and multiply out. The square of the new length is $1+\frac{s^2}2+s\sin2\theta-\frac{s^2}2\cos2\theta$, an even wave that goes up and down twice in a full turn. So from a top to the next valley it is a quarter of a turn. Before the pull the two arrows are two sides of a square with the area $1$. Sliding changes no area, and the lengths afterwards have the product $2.414\cdot0.414\approx1$ too. A leaning parallelogram has less area than the product of its sides, so the right angle is still there. If the slide goes to $0$, the best direction goes to $45°$. Hardly anything stretches then, but what stretches most is the arrow in the middle.

![Figure 6. The towel for s = 2. The two arrows stand at a right angle on the circle, and they still do so on the oval.](figs/06-en.svg)

*The glasses.* The recipe takes $\frac74$ of a spoonful from each glass. The change would have the length $3.5$, but the first glass has only $1$ spoonful, and it would end at $-\frac34$. The plan is a good point of $\mathbb R^4$ and a bad glass of water. So the first glass gives all it has, and the other three share the rest: $(1,2,2,2)$ with the length $\sqrt{13}\approx3.61$. Nothing is shorter, not even with parts of spoonfuls, and this can be seen with a shadow. Let $\mathbf d$ be any allowed list. Its sum is $7$ and its first number $d_1$ is at most $1$. Then $\mathbf d\cdot(1,2,2,2)=2\cdot7-d_1\ge13$. Divided by $\sqrt{13}$, the length of $(1,2,2,2)$, this says that the shadow of $\mathbf d$ on that arrow is at least $\sqrt{13}$ long. And no arrow is shorter than its shadow.

*The other rulers.* The mule says $7$ to each list, for it only counts spoons. The two men say $2$, and less is not possible: the last three glasses must give at least $6$ together, so one of them gives at least $2$.
:::

## The notebook of the chapter

Alice dried the glasses, and because the towel was in use, she dried them with Oliver's scarf. Then she wrote the whole chapter on one page.

| Tale | The question | The answer | Take care |
|---|---|---|---|
| Three East, One North | What does a list of numbers say? | A place, or a walk: $\mathbf q-\mathbf p$ is "there minus here" | A place needs an origin, a walk does not |
| The Hut in Between | How long is a walk? | $\lVert\mathbf x\rVert=\sqrt{x_1^2+\dots+x_n^2}$, and no detour is shorter | $\mathbf x\cdot\mathbf y$ is the length of a shadow only if one of the two has the length $1$ |
| How a Mule Measures | Who says so? | Each ruler that keeps three rules | All of them agree about "near", but the factor grows with $n$ |
| How Far Can It Stretch? | How far can a machine stretch? | $\lVert A\mathbf x\rVert\le\lVert A\rVert\,\lVert\mathbf x\rVert$ | The largest entry is often too small, and north alone is not enough |
| One Pole for a Whole Slope | How does one write down a slope? | $\mathbf a\cdot\mathbf x=b$, with the distance $\lvert\mathbf a\cdot\mathbf q-b\rvert/\lVert\mathbf a\rVert$ | Divide by the length of the pole |

::: {.verse}
**What the Kitchen Knows**

| Two pins, a string, a pencil point,
|     And inns stand in a ring.
| The landlord moves from place to place
|     And cannot fool the string.
|
| A towel pulled along its edge
|     Must lean, and has to learn
| That what grew most and what grew least
|     Stand square at every turn.
|
| The smallest glass had one to give,
|     And now there is a drought.
| The mule has counted seven spoons,
|     Whoever pours them out.
:::

## The next door

In the evening Sevlumma took the map from the line. One thing was still missing on it. Behind the hut lies a meadow with a fence, and she wished to draw the fence. So she would have to stand beside it.

She looked out of the window, and there was no meadow. There was white from the window sill on. Two posts could be seen, and a third if one believed in it. Somewhere behind them a sheep was being counted by somebody who was not sure of the number.

![Figure 7. The view from the kitchen window. Where does the fence go?](figs/07-en.svg)

"We can measure," said Oliver. "We have three rulers and a mule."

"We can measure how far it is," said Alice. "But nobody can see it. One takes a small step, and then perhaps one is still in the meadow. And then a smaller one." She looked at the third post, which was no longer there. How near is "near", at a fence that nobody can see?
