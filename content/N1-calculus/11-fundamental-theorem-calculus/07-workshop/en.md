---
title: Spring Cleaning in the Archive
form: 2
quote: "I have dusted both rooms. It was the same dust."
by: "The clerk of the archive, in a report to himself"
---

By Saturday noon every drawer was clean, and nothing was in it. The pages lay in one heap in the corridor, exactly between the east room and the west room, and the clerk walked round the heap with a hat in each hand. On the table stood what had been found behind the cabinet: a jug, a pad of squared paper and a pencil. You may use all of it. First help him with the heap.

## The laboratory

### 1. Four pages and four pages

On top of the heap lie four pages of How Fast, numbered 1 to 4, and four pages of How Much with the letters A to D. Each covers four days, from day 0 to day 4. The labels that told which pages belong together came off with the dust, so nobody knows any more which goes with which.

::: {.play #two-books}
![Figure 1. Four pages of How Fast above, four pages of How Much below. Each page of the upper row belongs to one page of the lower row.](figs/01-en.svg)

**Which page of How Much belongs to which page of How Fast?** Write down four pairs first. Then put two pages side by side, go from day to day, and compare the flow with the slope.

To read a slope, lay a ruler along the curve at the chosen day. Follow the edge of the ruler for one day to the right and count how far it has gone up. That number is the slope. On page A at day 1 the edge goes up by 2 in one day, so the slope is 2. If the edge goes down, the slope has a minus.

On paper it is a game for two. Write the names of the eight pages on eight slips and lay them on the table. The players take turns. In your turn you choose one slip of each book and a day. Read the flow, read the slope with the ruler, and say both numbers aloud. If they are different, your turn is over. If they are equal, go on with the next day of the same pair. When a pair has passed all five days, you keep the two slips. The player with more slips wins. At a jump of the flow, the page of How Much must have a corner with the same two slopes.
:::

Here are the heights on both kinds of page. At day 2 the flow of page 4 jumps from 3 down to $-1$.

| Page | Day 0 | Day 1 | Day 2 | Day 3 | Day 4 |
|---|---:|---:|---:|---:|---:|
| How Fast 1 | 2 | 2 | 2 | 2 | 2 |
| How Fast 2 | 4 | 3 | 2 | 1 | 0 |
| How Fast 3 | 4 | 2 | 0 | −2 | −4 |
| How Fast 4 | 3 | 3 | jump | −1 | −1 |
| How Much A | 0 | 3 | 4 | 3 | 0 |
| How Much B | 1 | 3 | 5 | 7 | 9 |
| How Much C | 0 | 3 | 6 | 5 | 4 |
| How Much D | 0 | 3.5 | 6 | 7.5 | 8 |

::: {.answers}
**Answer.** Here is what comes out if one tries all sixteen pairs. Each box names the first day on which the slope and the flow are different.

| | A | B | C | D |
|---|---|---|---|---|
| How Fast 1 | day 0 | **fits** | day 0 | day 0 |
| How Fast 2 | day 1 | day 0 | day 0 | **fits** |
| How Fast 3 | **fits** | day 0 | day 0 | day 1 |
| How Fast 4 | day 0 | day 0 | **fits** | day 0 |

At day 1 the pages A, B and C all have the height 3. So one height alone decides nothing. (The change of the height from day to day does help: it is the mean flow of that day.) Page B starts at 1 and not at 0, and it fits all the same: that is a counter that had run before. Page A has its highest place at day 2, where the flow of page 3 is 0. Page C has a corner there, because the flow of page 4 jumps, and at the corner it has no slope. The pages 2 and 3 both start with a flow of 4, and so A and D both pass the test at day 0. One day is not enough.
:::

### 2. The jug under the tap

You need a measuring jug, a watch that shows seconds, and a tap. Water the flowers with the water afterwards. Open the tap a little, and go on opening it slowly and evenly while the jug fills. A second person calls out every five seconds, and you write down where the water stands. That is a page of How Much. In our kitchen it looked like this:

| Time | 0 s | 5 s | 10 s | 15 s | 20 s |
|---|---:|---:|---:|---:|---:|
| Water in the jug, in millilitres | 0 | 100 | 250 | 450 | 700 |
| Difference to the reading before | | 100 | 150 | 200 | 250 |
| Mean flow, in millilitres a second | | 20 | 30 | 40 | 50 |

![Figure 2. Left: the readings of the jug. Right: the differences, divided by five seconds. The steps climb evenly, because the hand opened the tap evenly.](figs/02-en.svg)

The differences, divided by the time, are a page of How Fast, in steps. If you multiply each step by its five seconds and add up, all the readings in the middle cancel, and there remains the last one minus the first one, 700. So a jug and a watch are enough to use both parts of the chapter.

Now try to do it more exactly and read every second. It gets worse! A jug can be read to about 10 millilitres. So the difference of two readings may be wrong by 20. Over five seconds this is an error of 4 millilitres a second, but over one second it is 20. For the derivative the time may shrink to 0 because a formula has no error in its readings. A jug has.

### 3. Counting the ferryman's field

Take squared paper and let ten squares be the length 1, on both axes. Draw the points of $\frac1x$ at 1, 1.25, 1.5, 2, 2.5, 3 and 4, and join them with a smooth line. The square from 0 to 1 on both sides has 100 small squares, so the counting is easy: 100 squares are the area 1.

Count the squares that lie wholly under the line, and then those that it touches as well.

| Piece | Wholly under the line | With the touched ones |
|---|---:|---:|
| From 1 to 2 | 63 | 77 |
| From 2 to 4 | 58 | 79 |

Both pieces have about 69 squares in truth, and 69 lies between the two counts each time. The second piece is counted less exactly, because the line runs through more squares there. If you count each touched square as a half, you get 70 and 68.5.

![Figure 3. The field on squared paper. The dark squares lie wholly under the line, and the light ones are touched by it.](figs/03-en.svg)

You can also catch $e$ in this way. Start at 1, count column by column, touched squares as halves, and stop as soon as you are past 100. After the column that ends at 2.7 there are 99.5, and after the next one there are 103. So the 100 is reached a little behind 2.7. A pencil cannot tell us more than that.

## Puzzles

The first ones take one line. For the last ones one needs both books.

1. The flow is $3+2t$ from day 0 to day 5. The counter shows 100 at the start. What does it show at the end?
2. What is the slope of $\int_0^x\sqrt{1+t^4}\,dt$ at $x=2$? And what is the slope of $\int_0^{x^2}\sqrt{1+t^4}\,dt$ at $x=1$?
3. Find $\int_0^1x(1-x)^{20}\,dx$ and $\int_0^1x^3(1+x^4)^2\,dx$. One is a trade (by parts), the other has a clock (substitution).
4. Is there a continuous flow $f$ with $\int_0^xf(t)\,dt=x^2+x$ for all $x$? And one with $\int_0^xf(t)\,dt=x^2+1$?
5. Somebody calculates $\int_{-1}^2\frac{dx}{x^2}=\bigl[-\frac1x\bigr]_{-1}^2=-\frac32$. How can you see at once that this is wrong, and where is the mistake?
6. Use $\ell(2)\approx0.693$ and $\ell(3)\approx1.099$ and find $\ell(72)$. How many doublings does it take to have 20 units of land?
7. The flow is never below 0, and in the end nothing has gone by. Was the flow 0 at each instant? Think of a flow that may jump, and then of a continuous one.

::: {.answers}
**Answers.**

1. A page is $3t+t^2$, and $15+25=40$ goes by. The counter shows 140.
2. By the first part the slope is $\sqrt{1+16}=\sqrt{17}$. In the second case the end is a clock, $u=x^2$ with the speed $2x$. The chain rule gives $\sqrt{1+x^8}\cdot2x$, and at 1 this is $2\sqrt2$.
3. The trade gives $\int_0^1\frac{(1-x)^{21}}{21}\,dx=\frac1{21\cdot22}=\frac1{462}$. The clock $u=1+x^4$ with the speed $4x^3$ gives $\frac14\int_1^2u^2\,du=\frac14\cdot\frac73=\frac7{12}$.
4. Yes, $f(x)=2x+1$: this is the slope of the right side, and at $x=0$ both sides are 0. No for the second. At $x=0$ the left side is 0, because no time has passed, and the right side is 1.
5. The function is above 0 everywhere, so its land cannot be below 0. At $x=0$ the function has no value, and near 0 it grows past every number. It has no integral there, and tale 11.3 does not apply.
6. $72=2\cdot2\cdot2\cdot3\cdot3$, so $\ell(72)\approx3\cdot0.693+2\cdot1.099=4.277$. For 20 one needs 29 doublings, because $28\cdot0.693=19.4$ is too little and $29\cdot0.693=20.1$ is enough.
7. For a flow that may jump the answer is no. It can be 5 at one single instant and 0 otherwise, and an integral does not see one instant. For a continuous flow the answer is yes. Suppose it had a value $c$ above 0 at some instant. Then it would be above $\frac c2$ for a short time around it, and in this time some water would go by. This water cannot come back, because the flow is never below 0.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| How much has gone by until now? | The land up to $x$ is a function of its end $x$ | The end $x$ and the running letter $t$ need two names |
| How fast does the amount grow? | As fast as the river flows at this instant | The flow must be continuous there |
| How much goes by from $a$ to $b$? | Any page with the right slope, last minus first | There must be no gap between $a$ and $b$ |
| May I exchange a hard integral for an easy one? | Yes, by parts. The two together are one subtraction | Ask first what gets simpler |
| May I use another clock? | Yes: change the letter, the width and the ends | The clock must show a time at each instant |
| What is the page for $\frac1x$? | The land from 1 to $x$. It turns times into plus | Do not cross the 0 |

::: {.verse}
**The Same Dust**

| In one room lies the book How Fast,
|     How Much is down the hall.
| We took two pages, first and last,
|     And did not add at all.
|
| The newest drop alone will show
|     How fast the pages climb.
| One field is all the page we know,
|     Two clocks may tell the time.
|
| The clerk has dusted drawer and sill
|     And put the books away.
| Two rooms, one question, and he still
|     Wears both his hats today.
:::

## The next door

In the evening the drawers were full again. Only one sheet was left in the corridor, and it did not come from the cabinet. It was an order. Somebody wanted the land under $\sqrt{1+x^2}$ from 0 to 2.

The clerk looked into the drawers beside it. For $x\sqrt{1+x^2}$ he had a page since the tea: with the clock $u=1+x^2$ it is $\frac13(1+x^2)\sqrt{1+x^2}$. But without the $x$ in front the clock has no speed to work with. The powers did not fit. He tried the trade, with $u=\sqrt{1+x^2}$, $v'=1$ and $v=x$. The new integral was the one of $\frac{x^2}{\sqrt{1+x^2}}$, and he had no page for that one either.

| Function | Its page |
|---|---|
| $x^2$ | $\frac{x^3}3$ |
| $\frac1x$, for $x>0$ | $\ell(x)$ |
| $x\sqrt{1+x^2}$ | $\frac13(1+x^2)\sqrt{1+x^2}$ |
| $\sqrt{1+x^2}$ | ? |

The land is there, no doubt about it. With four strips the boards give 2.67 and the cloth gives 3.29, and with more strips they close in on 2.958. By tale 11.2 there is a page as well. But nobody in the archive can write it down.

![Figure 4. The order that was left over. The land lies between boards and cloth, and its page is missing.](figs/04-en.svg)

The clerk put on both hats, one on top of the other, and that had never happened before. What if no page of the book shows the function that one needs?
