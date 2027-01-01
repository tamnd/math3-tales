---
title: The Meter Reader's Evening Off
form: 2
quote: "I have the evening off, and the workshop is closed. I shall be sitting in it. Please do not ask me anything."
by: "Note on a bucket"
---

For the first time in thirty years the meter reader had an evening off, and he didn't know what one does with it. So he sat down on his bucket in the workshop beside the wall and looked at nothing in particular. Alice and Oliver had the place to themselves. On the bench lay a box of spare gauges, seven coins, a knife, a piece of string and an orange. The orange was his supper, and he had asked them to remember that.

## The laboratory

### 1. Set a gauge

A gauge $ax+by$ has two screws, one for $a$ and one for $b$. Here are three pairs of rods. For each pair the gauge shall show 1 for rod 1 and 0 for rod 2. At the start it is set to $x$ and shows 1 for both rods of pair A. Before you turn a screw, say which of the three pairs will give you trouble, and whether one setting can serve two pairs.

::: {.play #spare-gauge}
![](figs/01-en.svg)

**Can you set the gauge so that it shows 1 for rod 1 and 0 for rod 2?** The screws move in steps of one half.

On paper it goes like this. Draw the two rods from $(0,0)$ on squared paper. Draw line 0 of your gauge along rod 2 and a parallel line through the tip of rod 1. That one is line 1. From $(0,0)$ go one step to the right and read the gauge there: this is $a$. Go back, make one step up and read again: this is $b$. If a step gets only half way to the next line, it counts $\frac12$. If it goes to the other side of line 0, away from line 1, the number has a minus sign.

An example that is not among the three pairs: rod 1 is $(0,1)$ and rod 2 is $(2,1)$. One step up ends on line 1, so $b=1$. One step to the right ends below line 0, half a line away, so $a=-\frac12$. The gauge is $-\frac12x+y$. It shows 1 for $(0,1)$ and $-1+1=0$ for $(2,1)$.

Rod 1 is always $(1,2)$. Rod 2 is $(1,1)$ in pair A, $(2,0)$ in pair B and $(2,4)$ in pair C.
:::

This is what comes out. Read it after your guess.

| Pair | Rod 1 | Rod 2 | Gauge |
|---|---|---|---|
| A | $(1,2)$ | $(1,1)$ | $-x+y$ |
| B | $(1,2)$ | $(2,0)$ | $\frac12y$ |
| C | $(1,2)$ | $(2,4)$ | there is none |

Rod 1 is the same in all three pairs, but its gauge is not. At $(2,0)$ the gauge of pair A shows $-2$, so it can't serve pair B. In pair C rod 2 is rod 1 taken twice. Each gauge is fair to multiples, so it shows twice as much for rod 2 as for rod 1, and if the one reading is 1, the other one is 2. The two rods are not a basis, and so there is no dual basis.

### 2. The coin that was turned

You need seven coins and a friend. Lay the coins in a row and think of the places as numbered from 1 to 7. Heads counts 1 and tails counts 0, and we calculate on the clock with two hours. So a gauge only says whether the number of heads is odd or even. We use three gauges, and each looks at four places.

| Gauge | It looks at the places | It is worth |
|---|---|---:|
| first | 4, 5, 6, 7 | 4 |
| second | 2, 3, 6, 7 | 2 |
| third | 1, 3, 5, 7 | 1 |

Lay the coins at 3, 5, 6 and 7 as you like. Then choose the coins at 4, 2 and 1 so that all three gauges show 0, that is, each of them sees an even number of heads. One such row is $0110011$. Now turn your back, and let your friend turn over one single coin. You don't look at the row any more. For each gauge your friend only tells you whether the number of heads at its four places is odd or even. Do these three answers give you the place of the coin?

![Figure 1. The coin at place 5 was turned. Coloured dots are heads, grey dots are tails. The first and the third gauge see an odd number of heads and show 1.](figs/02-en.svg)

They do. Odd means that the gauge shows 1. Add what those gauges are worth that show 1. In the picture the first and the third one show 1, and $4+1=5$. It is the coin at place 5.

Why does it work? The rows for which all three gauges show 0 are a room as in the fourth tale. The three gauges are independent, for place 4 is seen only by the first one, place 2 only by the second and place 1 only by the third. So the room has dimension $7-3=4$, so there are $2^4=16$ rows in it. Turning a coin adds to the row a push that has a 1 at one place only. The gauges do not see the row from the room, because for it they show 0. They see only the push. And each place is looked at by a different choice of gauges: place 5 by the first and the third, place 6 by the first and the second, place 7 by all three.

Now let your friend turn two coins. Try it with 5 and 6. The gauges then point to place 3, which nobody has touched. The list is long enough for one error and too short for two.

### 3. An orange with three cuts

How many cubic centimetres has an orange? You need a piece of string, a ruler and, if the owner agrees, a knife. Lay the string round the orange at its thickest place and measure it. For an orange $8$ centimetres high it is about $25.1$ centimetres, which makes a circle with the radius 4. Now imagine that the orange is cut level at each height. The cuts are circles. At the very bottom the area is 0, in the middle it is $\pi\cdot4^2\approx50.3$, and at the very top it is 0 again.

![Figure 2. Left, the three cuts. At the top and at the bottom the cut is only a point, in the middle it is a circle. Right, the area of the cut at each height, and the amounts one, four, one.](figs/03-en.svg)

The volume is the area under the curve on the right side. To see this, think of the orange as cut into very thin slices. The volume of a slice is nearly the area of its cut times its thickness. On the right, the same slice is a narrow strip: as high as the area of the cut, as broad as the slice is thick. All the strips together fill the area under the curve. Kepler thought of his wine barrels in this way.

So we can take the paint rule of the last tale. There the wall was 2 long and the rule was one third of "first plus four times the middle plus last". For a height $h$ it is

$$\frac h6\,(\text{first}+4\cdot\text{middle}+\text{last})$$

For the orange this gives $\frac86\cdot4\cdot50.3\approx268$ cubic centimetres. Guess first how the rule does with the two other things in the table, and then check it with water.

| Thing | Height | Cuts: bottom, middle, top | The rule says |
|---|---:|---|---:|
| orange | 8 | 0, 50.3, 0 | 268 |
| glass, radius 3 below and 4 above | 12 | 28.3, 38.5, 50.3 | 465 |
| bottle, body 20 high and neck 10 high | 30 | 40, 40, 5 | 1,025 |

For a ball and for a glass with straight sides the rule is exact. At the height $x$ the cut through our ball has the area $\pi x(8-x)$, and in the glass the radius grows evenly, so the area has degree 2 as well. The bottle has promised nothing of this kind. It holds $20\cdot40+10\cdot5=850$, and the rule says far too much. But if one takes the body and the neck each for itself, it is right again.

To check the orange, fill a bowl with water to the edge and press the orange under. What runs over is its volume. A real orange is a little flat, so you will not get exactly 268.

## Puzzles

The first ones are easy. For the last two take a bucket and sit down.

1. Which of these are linear functionals of the push $(x,y)$: $3x-y$, $x+2$, $x^2$, the gauge that always shows 0?
2. A gauge shows 3 for $(2,1)$ and 1 for $(1,1)$. What does it show for $(5,3)$? Do it without its formula first.
3. Rod 1 is $(2,1)$, and for rod 2 the boilerman has found $(1,2)$. What are the two gauges of this pair?
4. In the space of all $(x,y,z)$ a room is made from $(1,1,0)$ and $(0,1,1)$. What is on its list?
5. Seven coins as in the second experiment, and one of them was turned or none. Why can't two gauges be enough to find out which?
6. A machine makes $p=x+y$ and $q=x-y$. Which gauge at its exit comes home as $x$? Is there one on the clock with two hours too?
7. A plate has 3 rows and 5 columns, and its rank is 3. How many dimensions have the pushes that are forgotten, and how many have the gauges that are lost? Now somebody writes the sum of the first two rows below as a fourth row. What changes?
8. A wall has an edge of degree 2 at most and the heights 2, 0 and 4 at $x=0$, 1 and 2. How much paint does the rule order? Find the edge. What is odd about this wall?
9. Two gauges $\varphi$ and $\psi$ on a space $V$ are both not nailed at 0, and they show 0 for exactly the same pushes. Show that one is a multiple of the other, also on an endless shelf.

::: {.answers}
**Answers.**

1. The first and the last. $x+2$ shows 2 for the push $(0,0)$. $x^2$ shows 1 for $(1,0)$ and 4 for the double push.
2. $(5,3)=2\,(2,1)+(1,1)$, so it shows $2\cdot3+1=7$. The formula is $2x-y$, and $10-3=7$.
3. $\frac{2x-y}3$ and $\frac{-x+2y}3$. The first shows $\frac{4-1}3=1$ and $\frac{2-2}3=0$, the second shows 0 and 1.
4. A gauge $ax+by+cz$ must have $a+b=0$ and $b+c=0$. So $b=-a$ and $c=a$. On the list are $x-y+z$ and its multiples, and $2+1=3$.
5. Two gauges on this clock have only four different pairs of readings. But there are eight cases, seven places and "none". Three gauges have $2^3=8$ triples of readings, just enough.
6. $p+q=2x$, so it is $\frac12p+\frac12q$. On the clock with two hours $x-y$ is the same as $x+y$. Both pointers come home as $x+y$, and from that one makes only $x+y$ and 0. There is no such gauge.
7. Forgotten are $5-3=2$ dimensions, lost are $3-3=0$. With the fourth row the rank is still 3, so 2 dimensions are forgotten as before. But now $4-3=1$ dimension of gauges is lost: first plus second less fourth comes home as 0.
8. It orders $\frac{2+0+4}3=2$. The edge is $3x^2-5x+2$. Between $x=\frac23$ and $x=1$ it is negative, so there the wall lies under the floor, and the rule has taken this piece off.
9. Choose a push $v$ with $\varphi(v)=1$. For each push $u$ the push $u-\varphi(u)v$ has the reading 0 at $\varphi$, so also at $\psi$. This means $\psi(u)=\psi(v)\,\varphi(u)$. The factor $\psi(v)$ is the same for all $u$. The proof uses neither a basis nor a dimension, so it holds on an endless shelf too.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| What is a gauge? | A linear map from $V$ to the field $F$ | It is a function on the space and no vector in it |
| Who counts the pulls of a rod? | The gauge of the dual basis, $\varphi_i(b_j)=\delta_{ij}$ | It belongs to the whole basis, not to one rod |
| Who reads whom? | $\operatorname{ev}_v(\varphi)=\varphi(v)$, and $V^{**}=V$ | Only in finite dimension. Between $V$ and $V^{*}$ one must choose a basis |
| How does one describe a room from outside? | By $W^0$, with $\dim W+\dim W^0=\dim V$ | The list is not the perpendicular space |
| How does one read the exit at the entrance? | $T'(\psi)=\psi\circ T$, with the transposed matrix | Back does not mean undo |
| Why do rows and columns agree? | $\operatorname{rank}T'=m-(m-r)=r$ | The rank can depend on the field |
| How many values fix a curve? | $n+1$ for degree $n$ at most | Without the promise about the degree no number is enough |

::: {.verse}
**The Evening Off**

| He sat an hour, he sat for two,
| He did not read a dial.
| He asked himself what people do,
| And thought of it awhile.
|
| Then someone pushed, and something stirred,
| One hand began to climb.
| He said the number, just one word,
| And had a lovely time.
:::

## The next door

The orange was eaten in the end, and the owner had most of it. Then he took his coat and wanted to go home. But on the way out stands Number Eight, the machine with eight dials, and he stopped before it.

In each beat every new dial is calculated from the old ones. In the sixth tale the gauges told us from which ones. New dial 1 comes home as old dial 2, new dial 5 as old dial 6 with a minus sign, and so on. Alice drew it on the floor with chalk. From each dial she drew an arrow to the dials that it asks.

![Figure 3. Which dials does each new dial ask? Dials 5 and 6 ask only each other. Dials 3 and 4 ask nobody, for they always show 0 after a beat.](figs/04-en.svg)

The chalk made four islands. Dial 1 asks dial 2, and dial 2 asks dial 3. Dial 4 has nobody. Dials 5 and 6 ask each other. Dial 7 asks dial 8, and dial 8 asks dial 7 and itself. No arrow leads from one island to another.

Without a word the meter reader hung his coat over the dials 1 to 4, and his hat and the orange peel over 7 and 8. Only two dials were left to see. Oliver let the machine beat, once, twice, ten times, and Alice said each time in advance what the two would show. She didn't need the others.

The gauges see one number each, and they have told us much. But here two dials live as if the other six did not exist. Was that luck, because somebody has painted the dials so neatly? Or is there in each machine a part that never asks the other parts anything?
