---
title: The Ledger of the Wind
form: 2
quote: "Column one: what I was given. Column two: what was taken. Column three: where the goose sat."
by: "From the ledger"
---

On the last evening the ledger lay on the kitchen table, and the goose lay on the ledger. Nobody wanted to argue with her. So whoever would like to know a sum has to find it alone. Beside the goose there are a ball of blue wool, a salt shaker, a bowl of water and a little tea. Everything may be used.

## The laboratory

### First experiment: Walks from vane to vane

You stand at the pole $(0,0)$ and walk in steps of 1, always straight to the east, north, west or south. There are two pages of wind: the wind of the hill $xy$, which is $(y,x)$, and the round wind $(-y,x)$. On such a step the part of the wind along the step stays the same from its beginning to its end. So each step needs only one multiplication. On the page of the hill a step to the east gives $y$ and a step to the north gives $x$. On the page of the round wind a step to the east gives $-y$. To the west and to the south the sign is turned round.

::: {.play #wind-walk}
![Figure 1. The two pages. On the left the wind (y, x), on the right the wind (−y, x). Arrows are drawn at a fifth of their length.](figs/01-en.svg)

**Does the walk give plus, minus or nothing?** Choose a page, walk a few steps, and guess. After your guess the ledger on the screen shows each step.

On paper: take each of the five walks in the table, first guess the sign on both pages, then add up the steps.
:::

| Walk | Steps |
|---|---|
| A | east, east, east, north, north |
| B | north, north, east, east, east |
| C | east, north, east, north, east |
| D | A, and then west three times and south twice |
| E | B, and then south twice and west three times |

On one page three of the walks give the same number. On the other page no two of the five agree. Which page is which, and why?

### Second experiment: The eight

Draw a big lying eight on a sheet of newspaper, with arrows and a starting place as in the picture. Tie one end of the wool tightly round the neck of the salt shaker. Put the shaker on the place A. Hold the other end and lead it once over the whole eight with your finger, until you are back where you began. Keep the wool taut, and never lift it over the shaker.

![Figure 2. The eight and three places for the shaker.](figs/02-en.svg)

- How many rounds will lie on the neck of the shaker? Guess before you begin, with the sign.
- Do the same with the shaker at B and at C.
- Draw a closed line for which the shaker gets two rounds, and then one for three.

### Third experiment: Two leaves in a bowl

Two of our winds go round in circles. Now we read the length of the wind as a speed: at the distance $r$ the round wind $(-y,x)$ carries a leaf along with the speed $r$, and the wind of the turn of 12.6 with the speed $\frac1r$. Suppose a tea leaf floats at the distance 1 from the middle and another one at the distance 2. How long does each need for one round, in the one wind and in the other?

![Figure 3. The bowl from above, with two leaves at the distances 1 and 2.](figs/03-en.svg)

Calculate first. Then fill a wide bowl with water, stir it round a few times and take out the spoon. When the water is smooth, lay one leaf near the middle and one twice as far out. Which of the two is home first? To which of the two winds is your bowl more like? Put a third leaf right at the edge as well.

## Puzzles

1. Everywhere on the land the same wind blows, $(3,0)$. What does a walk from $(0,0)$ to $(4,5)$ give? Why did nobody tell you the way?
2. What does the wind $(y,x)$ give from $(1,2)$ to $(3,4)$?
3. A walk of 7 minutes gave 4. Somebody goes the same way back in half the time. What does the same wind give him?
4. The professor walks three full rounds round the pole, and he chooses the direction of each round freely. Can the thread of his sleeve end with the number 0?
5. The wind $(2x,2y)$ blows straight away from the pole. What does it give on the half circle from $(1,0)$ over $(0,1)$ to $(-1,0)$? And on the straight way along the axis? Here the wind at the pole itself is 0, so one may walk there.
6. Which of these winds have a hill on the whole plane? $(x,y)$, $(y,-x)$, $(2xy+1,\ x^2)$, $(\cos y,\ -x\sin y)$. Find the hills.
7. Oliver found a closed way on which the wind $(-y,x)$ gives exactly 0, and it is no way there and back. Find one. Does it show that this wind has a hill?
8. Walk round a field with the corner $(c,d)$, $a$ long to the east and $b$ long to the north, counterclockwise in the wind $(-y,x)$. Show that the sum does not depend on $c$ and $d$.
9. From $(0,0)$ to $(3,2)$ one takes three steps to the east and two to the north, in any order. Which sums can come out in the wind $(-y,x)$? What changes if one swaps an east step and the north step that follows it?
10. At the rim the wind is at one's back all the way round (12.5). Somebody wants to help and heaps up a big hill there. Its wind $\nabla f$ is added to the old one. Can the sum of the round become 0 in this way?

::: {.answers}
**Answers.**

*First experiment.*

| Walk | In the wind $(y,x)$ | In the wind $(-y,x)$ |
|---|---:|---:|
| A | $0+0+0+3+3=6$ | $0+0+0+3+3=6$ |
| B | $0+0+2+2+2=6$ | $0+0-2-2-2=-6$ |
| C | $0+1+1+2+2=6$ | $0+1-1+2-2=0$ |
| D | $6-2-2-2+0+0=0$ | $6+2+2+2+0+0=12$ |
| E | $6-3-3+0+0+0=0$ | $-6-3-3+0+0+0=-12$ |

The page $(y,x)$ has the hill $xy$. At $(3,2)$ it is 6 high, and so A, B and C must agree. The round trips D and E agree too, for both give 0. The round wind has no hill, and there the sum depends on the way.

*Second experiment.* At A there is one round, $+1$, for the left half of the eight is walked counterclockwise. At B it is $-1$: one round as well, but the wool lies the other way round the neck. At C nothing is left on the neck. For the number 2 draw the loop inside a loop of 12.6 and put the shaker into the inner loop. For 3 draw one more loop inside.

*Third experiment.* A round at the distance $r$ is $2\pi r$ long. In the round wind it takes $2\pi r/r=2\pi$ for both leaves, so they are home together. In the wind of the turn the time is $2\pi r$ divided by $\frac1r$, so $2\pi r^2$. That is $2\pi$ for the inner leaf and $8\pi$ for the outer one, four times as long. Your bowl will be neither the one nor the other exactly. But near the middle the stirred water turns almost like one solid piece. So there it is more like the round wind, and the two leaves need nearly the same time. If one of them does come home first, it should be the inner one, because the water at the edge clings to the bowl and holds back its neighbours. So the third leaf falls behind, and with time everything becomes slower.

*Puzzles.*

1. It gives 12. This wind has the hill $3x$, which is 0 at the start and 12 at the end. So the way does not matter.
2. The hill is $xy$, so $3\cdot4-1\cdot2=10$.
3. It gives $-4$. The direction changes the sign, and the clock changes nothing (12.3).
4. No. Each round is $+1$ or $-1$, and three such numbers add up to 3, 1, $-1$ or $-3$.
5. Both times 0. The hill is $x^2+y^2$, and it is 1 high at both ends. On the half circle the wind is always crosswise. Along the axis it first takes 1, up to the pole, and then gives 1 back.
6. The second has none, for $\partial P/\partial y=1$ and $\partial Q/\partial x=-1$. The others pass the test, and the plane is star-shaped. The hills are $\frac12(x^2+y^2)$, $x^2y+x$ and $x\cos y$.
7. For example an eight of two squares: east, north, west, south, and then south, west, north, east. The first square gives 2, the second is walked clockwise and gives $-2$. It shows nothing about a hill. For a hill every closed way must give 0, and the first square alone does not.
8. The side to the east gives $-da$, the one to the north $(c+a)b$, the one to the west $(d+b)a$, and the one to the south $-cb$. Together that is $2ab$. The terms with $c$ and $d$ cancel.
9. A swap from "east, north" to "north, east" makes the sum smaller by 2. At the corner $(x,y)$ the first order gives $-y+(x+1)$, the second $x-(y+1)$. From A to B one needs six such swaps, one for each square of the field. So the sums are 6, 4, 2, 0, $-2$, $-4$ and $-6$.
10. No. On a closed way $\nabla f$ gives 0, whatever the hill looks like. The sum stays as it was.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What does one add along a way? | Only the part of the wind along the step, $F\cdot d\mathbf r$ | Cut a bent way into pieces and go to the limit |
| Does the clock matter? | No, only the way and its direction | Only if the wind does not change with time |
| When do only the two ends count? | When the wind has a hill: $f(B)-f(A)$ | The hill must be there along the whole way |
| How does one see that there is no hill? | One round that is not 0, or two different slopes in the test | One round with 0 proves nothing |
| When is the test enough? | On star-shaped land | One missing point can spoil it |
| What counts the rounds? | The winding number, a whole number | The pole must not lie on the way |

::: {.verse}
**With and Against**

| A wind from the side only ruffles your hair,
|     It gives you no push on your way.
| The help from behind and the headwind you bear
|     Are all that the ledger will say.
|
| The snail and the runner are written as one,
|     The hill only looks at the ends,
| And wool round a pole, when the walking is done,
|     Is blind to the bumps and the bends.
:::

## The next door

Alice had pushed the goose gently to one side, as far as walk D. Its sum was 12. She drew the field that the walk goes round, three squares long and two squares wide. Then she walked round each of the six squares alone. By puzzle 8 each of them gives 2, wherever it lies, and $6\cdot2=12$.

![Figure 4. The round of the whole field gives 12. Each of the six squares gives 2.](figs/04-en.svg)

Oliver looked at the fence between two squares. One walks along it twice, he said, once for each neighbour, and in opposite directions. Alice nodded and looked at the field once more. The walker had kept to the edge the whole time and had never set foot inside. What does a walk round a field know about its inside?
