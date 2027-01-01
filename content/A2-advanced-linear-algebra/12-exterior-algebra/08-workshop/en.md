---
title: The Parcel Room Workshop
form: 2
quote: "Visitors may tie the knots themselves. Untying is on Tuesdays."
by: "A notice on the door of the parcel room"
---

On visitors' day the porter stood at the lift with a pad of labels and wrote one for each person who came out. His own said *Porter, one*. On the long table lay thread, pins, six coins and some postcards, and next to them stood an empty carton.

## The laboratory

### 1. The row that turns round

Five edges stand in a row, $1,2,3,4,5$. Somebody turns the row round, and now it says $5,4,3,2,1$. Each edge keeps its thread. Each crossing is an exchange of two neighbours and turns the sign, as on Thursday. Does the wedge product of the row come out with a plus or with a minus?

::: {.play #turned-row}
![](figs/01-en.svg)

**Plus or minus?** On the screen, choose the number of edges and say the sign aloud. Then press *plus* or *minus*, and the card is lifted from the threads. Begin with two edges and go up to seven.

**On paper.** Write the numbers from $1$ to $n$ in a row, and far below them write the same numbers backwards. Say the sign. Then join equal numbers by lines, so that no three lines meet in one point, and count the crossings.
:::

Most people expect plus and minus in turn. Read on when you have tried a few rows.

| Edges in the row | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Crossings | 1 | 3 | 6 | 10 | 15 | 21 | 28 | 36 |
| Sign | − | − | + | + | − | − | + | + |

The signs come in pairs. To see why, let one new edge join the row at its end. When the row is turned, the new edge must go to the front, and it passes each edge that was there before. The second edge passes $1$, the third passes $2$, the fourth passes $3$. So the sign turns with the second edge, stays with the third, turns with the fourth and stays with the fifth. Together there are $1+2+\cdots+(n-1)=\frac{n(n-1)}2$ crossings, one for each pair of edges.

![Figure 1. Rows of three, four and five edges, turned round by exchanges of neighbours. The dots are the crossings.](figs/02-en.svg)

### 2. Six coins make a label

In the space with four edges a label has six numbers, for the places $12,13,14,23,24,34$. Throw six coins and lay them in a row in the order in which they fell. Heads is $1$ and tails is $0$. Now you have a label. Is there a sheet for it?

The test of Friday looks at the row from outside to inside. Multiply the two outer coins, then the second and the fifth, then the two in the middle. Take the first product, minus the second, plus the third. If $0$ comes out, and not all six coins show tails, there is a sheet. Six tails are the label $0$, and that is no sheet.

Before you start, make a guess: in twenty throws, how many are labels of a sheet? Then throw, and keep a list.

![Figure 2. One throw. The outer pair gives 1, the second pair gives 1, the inner pair gives 0, and the test says 1 − 1 + 0 = 0.](figs/03-en.svg)

The throw in the picture is $1,1,0,0,1,1$. It passes the test, and the way back from Friday gives the edges $(1,0,0,-1)$ and $(0,1,1,0)$. Check all six numbers.

About ten of your twenty throws should pass, and now and then it will be seven or thirteen. One can count all $64$ throws. A product is $1$ only if both coins show heads, which is one case of four, so it is $0$ in three cases. All three products are $0$ in $3\cdot3\cdot3=27$ throws. The second product can also cancel the first, while the third is $0$, and this happens in $3$ throws. It can cancel the third while the first is $0$, and this gives $3$ more. Of these $33$ throws one is six tails. So $32$ throws have a sheet, exactly half.

With six dice, which show the numbers from $1$ to $6$, it is much harder. A computer has gone through all $46{,}656$ throws, and only $1040$ pass the test, about one in $45$. The porter threw his die for an hour and said that he now understood the label in the lift.

### 3. The shadows of a postcard

Take a card that is $15$ centimetres long and $10$ centimetres wide, and lean it against a wall with a long side on the floor. The foot of the card is $6$ centimetres from the wall. Then the upper side is at the height $8$, because the width $10$ is the slanted side of a right triangle, and $6^2+8^2=10^2$. Look at it from straight above. It covers a strip of the floor, $15$ by $6$. Look at it from the front. It covers a strip of the wall, $15$ by $8$. These two strips are the shadows that the card has in straight light.

The card has $150$ square centimetres. The strips have $90$ and $120$, and that is $210$. So what is the right way to get $150$ out of $90$ and $120$? Try it before you look at the next line.

$$90^2+120^2=8100+14400=22500=150^2$$

![Figure 3. The leaning card, its strip on the floor and its strip on the wall.](figs/04-en.svg)

In the corner of a carton the card has three shadows. The carton should be at least $10$ centimetres long and wide and $12$ centimetres high. We count in units of $3$ centimetres.

1. Cut a square card with sides of $9$ centimetres. Its side is $3$ units and its area is $9$.
2. Find the upright line where the left wall and the right wall meet. Make a mark on it, $2$ units above the floor.
3. Make a second mark on the floor, $1$ unit from the left wall and $2$ units from the right wall.
4. Put two neighbouring corners of the card on the two marks.
5. Turn the card about the side between the marks until its highest corner is $4$ units above the floor. Somebody else may hold it while you measure.

![Figure 4. The square card in the corner of the carton, with its shadows 3, 6 and 6. Direction 1 runs along the left wall, direction 2 along the right wall, and direction 3 goes up.](figs/05-en.svg)

In the directions of Figure 4 the two marks are $(0,0,2)$ and $(2,1,0)$, and the highest corner is $(1,2,4)$. So from the first mark the two sides of the card go along $(1,2,2)$ and $(2,1,-2)$. The rule in the cover of the porter's book gives the three shadows:

| Shadow on | Rule | Area |
|---|---|---:|
| the floor | $1\cdot1-2\cdot2=-3$ | 3 |
| the left wall | $1\cdot(-2)-2\cdot2=-6$ | 6 |
| the right wall | $2\cdot(-2)-2\cdot1=-6$ | 6 |

And $9+36+36=81=9^2$. Now hold the card in some other way, measure its corners and do it again. Your sum will miss $81$ by a little, because a ruler and a hand are not exact. If it misses by much, look for a lost minus.

## Puzzles

The first ones need a pencil. The last two need more time.

1. A sheet has the edges $(1,2)$ and $(3,4)$. What is its label? Find a sheet with the same label whose first edge is $(1,0)$.
2. A row of $100$ edges is turned round. Does the sign change?
3. Wrap the sheet $35$ and the box $124$ into one parcel, in this order. Which sign stands before $e_{12345}$?
4. On a label for four edges the last number is torn off: $1,2,3,4,5,?$ It belonged to a sheet. Find the number and two edges.
5. A baker has four kinds of rolls. How many different bags with three rolls are there? In how many of them are all three rolls of different kinds?
6. A press for space multiplies the label of each sheet by $4$. By what does it multiply the full box? There are two answers.
7. Find the area of the sheet with the edges $(1,1,1)$ and $(1,2,3)$ in two ways. Then find a rod at a right angle to it.
8. In the carton the three shadows had together $3+6+6=15$ units, more than the card itself. How large can this sum become for a card with the area $9$?
9. Take $\omega=e_{12}+e_{34}+e_{56}$ in a space with six edges. Calculate $\omega\wedge\omega\wedge\omega$. Why does this show that $\omega$ is not a sum of only two sheets?

::: {.answers}
**Answers.**

1. The label is $1\cdot4-2\cdot3=-2$. The second edge must end in $-2$, for example $(0,-2)$. Its first number can be anything.
2. No. There are $\frac{100\cdot99}2=4950$ crossings, and this is even.
3. In the row $3,5,1,2,4$ a larger number stands before a smaller one five times: $3$ before $1$ and $2$, and $5$ before $1$, $2$ and $4$. The sign is a minus.
4. The test $1\cdot p_{34}-2\cdot5+3\cdot4=0$ gives $p_{34}=-2$. The tidy edges are $(1,0,-4,-5)$ and $(0,1,2,3)$, and indeed $(-4)\cdot3-(-5)\cdot2=-2$.
5. Three rolls and three papers give $\binom63=20$ bags. In $4$ of them all rolls are of different kinds, for one kind stays at home. In $4$ all three are equal, and in the other $12$ two are equal.
6. By $8$ or by $-8$. Each sheet stays in its plane, so a line in which two planes meet stays in place, too. So $e_1,e_2,e_3$ become $c_1e_1,c_2e_2,c_3e_3$, and $c_1c_2=c_1c_3=c_2c_3=4$. Then all three numbers are equal to one number $c$ with $c^2=4$. For $c=2$ the box gets $2^3=8$, and for $c=-2$ it gets $(-2)^3=-8$.
7. The label is $1,2,1$, so the area is $\sqrt{1+4+1}=\sqrt6$. The inner products are $3$, $14$ and $6$, and $3\cdot14-6^2=6$. The rod is $(1,-2,1)$.
8. Let the shadows be $a,b,c$ with $a^2+b^2+c^2=81$. Then $3\cdot81-(a+b+c)^2=(a-b)^2+(b-c)^2+(a-c)^2$, and this is never negative. So the sum is at most $\sqrt{243}=9\sqrt3$, about $15.6$. It is reached if all three shadows are equal, and this can happen: the rod on the card must point in the direction $(1,1,1)$.
9. Equal sheets give $0$ with each other, and sheets may change places without a sign. What remains is each order of the three sheets once, so $\omega\wedge\omega\wedge\omega=6\,e_{123456}$. For real numbers this is not $0$. (On a clock where $6$ counts as $0$ the product would tell us nothing.) If $\omega$ were a sum of two sheets, then in each product of three pieces one sheet would come twice, and the result would be $0$.
:::

## The notebook of the chapter

| What you hold | What you write | When to be careful |
|---|---|---|
| A sheet with a sense of turning | $u\wedge v$, and in the plane its signed area | The other order has the other sign |
| A shelf for parcels with $k$ edges | $\Lambda^kV$, with $\binom nk$ kinds | For $k>n$ there is only $0$ |
| A press and its factor | $Tv_1\wedge\cdots\wedge Tv_n=\det T\cdot v_1\wedge\cdots\wedge v_n$ | One number is enough only for the full box |
| Two parcels in one | $\alpha\wedge\beta=(-1)^{kl}\,\beta\wedge\alpha$ | A mixture of sheets can have $\omega\wedge\omega\neq0$ |
| The name of a plane | A label up to a factor | From four edges on, a label may have no sheet |
| The size of a sheet | $\sqrt{\det\,(\langle v_i,v_j\rangle)}$, or the squares of the shadows | This needs an inner product |
| What is missing | $\star\alpha$ | This needs an orientation, too |
| A bag without order | $S^kV$, with $\binom{n+k-1}k$ kinds | From three places on, bags and parcels do not fill the table |

::: {.verse}
**The Visitors' Book**

| We turned a row from end to end
|     And lost the plus at two.
| At three the sign refused to mend,
|     At four the plus came through.
|
| Three shadows had one leaning card.
|     We squared them, and the sum
| Was just its area squared. Not hard.
|     The hard ones are to come.
|
| Six coins came down, and half the time
|     There was a sheet to cut.
| The porter wrote it up in rhyme
|     Before the door was shut.
:::

## The next door

The last parcel of the day came down when the visitors had gone. It was a steel plate from Professor Abel, and on the label he had written: *Not for the count. Please listen to it.*

$$\begin{pmatrix}3&0\\4&5\end{pmatrix}$$

The porter put his ear to it. Alice did what she had done all week and sent a tile through. Its edges become $(3,4)$ and $(0,5)$, and the determinant is $3\cdot5-0\cdot4=15$. One tile makes fifteen. Then Oliver measured the two new edges, and both had the length $5$. So each edge of the tile had grown by the factor $5$, and $5\cdot5$ is not $15$, because the new sheet leans.

![Figure 5. A tile, and what the steel plate makes of it. Both edges have the length 5, and the area is 15.](figs/06-en.svg)

Alice wrote *grows by 5* on a label. She held it over the plate for a while and did not tie it on. There are more arrows in a tile than its two edges. The determinant tells how much a whole sheet grows. How much can the worst single arrow grow?
