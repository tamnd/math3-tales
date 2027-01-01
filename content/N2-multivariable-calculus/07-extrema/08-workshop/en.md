---
title: The Workshop of the Round Hut
form: 2
quote: "I lie down wherever they let me go. In this hut they call it research."
by: "A dry pea, asked about its profession"
---

Since Professor Abel fetches the water, there is time at the Round Hut. He keeps to his stride of $0.01$ and is seldom back before supper. So the kitchen table is free in the afternoon, and Alice and Oliver have put out everything that the kitchen can spare: squared paper, an egg tray, a dry pea, a wooden skewer, and a tube of potato crisps of which it is not certain how long they will last.

## The laboratory

### 1. Five cards

In the last tale each walker chose one stride and kept it. Now you may choose anew before each step. The valley is the same: you start at $(4,1)$, one unit is $100$ metres, and you stand $130$ metres above the well. On the map the lines lie $5$, $20$, $45$, $80$ and $125$ metres above the well. You have five cards with the strides $0.05$, $0.1$, $0.2$, $0.5$ and $1$, and you may use each as often as you like. After ten steps it is dark.

::: {.play #card-walk}
![](figs/01-en.svg)

**With how few steps can you come exactly to the well, and which cards could you throw away?** Say both guesses aloud before you choose the first card.

On paper it goes like this. Write the five strides on five slips and write down your place, $x=4$ and $y=1$. For each step, choose a slip $t$, multiply $x$ by $1-t$ and $y$ by $1-10t$, and mark the new place on squared paper. Two people can play against each other. Whoever needs fewer steps wins.
:::

This is what comes out. Read it after your guess.

| Cards | Where one is at the end | Height above the well |
|---|---|---:|
| ten times $0.05$ | about $(2.39,\ 0.001)$ | about 29 m |
| ten times $0.1$ | about $(1.39,\ 0)$ | about 10 m |
| ten times $0.2$ | about $(0.43,\ 1)$ | about 51 m |
| $0.1$ and then $1$ | $(0,0)$ | 0 m |
| $1$ and then $0.1$ | $(0,0)$ | 0 m |

Two steps are enough, and the card that looked like the worst is one of the two. The stride $0.1$ has the factor $1-10\cdot0.1=0$ for $y$, so it finishes the steep direction at once. The stride $1$ has the factor $1-1=0$ for $x$, so it finishes the gentle one. After that a zero stays a zero, whatever comes later. One step is never enough, because no number $t$ makes both factors $0$.

So the cards that you could throw away are the other three. With $0.05$, $0.2$ and $0.5$ no factor is ever $0$. They bring you nearer at best, but never exactly to the well, and every walk that ends there has used both $0.1$ and $1$.

It is worth looking at the second of these walks from above. With the card $1$ first, one lands at $(0,-9)$, and there one stands $4050$ metres above the well. The next step leads straight into it. A stride that would ruin everything if one kept it can be right for a single step.

Why does not everybody walk like this? The two good strides are $1$ divided by the two bends, $\frac1{10}$ and $\frac11$, and one has to know the bends for that. In the fog one does not.

### 2. Counting on an egg tray

Take an egg tray without eggs, of any size, and a dry pea. Let go of the pea at many places. It lies still in a cup. From a peak between four cups it runs away on every side. Between two neighbouring cups there is a place where it runs down into one cup or the other, but comes back if you push it a little towards one of the peaks. That is a pass.

![Figure 1. The tray for six eggs. A pass lies between two neighbouring cups, a peak between four.](figs/02-en.svg)

Count the cups, the passes and the peaks of your tray. Leave out the rim, because there the ground ends. Then calculate cups minus passes plus peaks. What will a friend get who has a tray of another size? Guess before you read on.

| Tray | Cups | Passes | Peaks | Cups − passes + peaks |
|---|---:|---:|---:|---:|
| 2 rows of 3 | 6 | 7 | 2 | 1 |
| 2 rows of 5 | 10 | 13 | 4 | 1 |
| 5 rows of 6 | 30 | 49 | 20 | 1 |

It is always $1$. Begin with a single row of $m$ cups. It has $m-1$ passes and no peak, and $m-(m-1)=1$. Now put a second row beside it. This brings $m$ new cups. It brings $m$ passes to the old row and $m-1$ passes inside the new one. And it brings $m-1$ peaks. In the sum that is

$$m-\bigl(m+(m-1)\bigr)+(m-1)=0.$$

So a new row changes nothing, and neither does the one after it. Passes are not rare exceptions between the cups and the peaks. A tray with more cups and peaks must also have more passes, and one can say how many without looking.

### 3. A skewer on a crisp

You need a crisp from a tube, the kind that is bent like a saddle, and a straight thin skewer. Lay the crisp on the table so that its two long ends point upwards. Lay the skewer on it, always through the middle, and turn it slowly from the long direction to the short one. In how many directions does the skewer lie on the crisp along its whole length, without a gap?

This is what comes out. Read it after you have tried, and before somebody eats the instrument.

| Direction of the skewer | It lies on | Bend of the crisp in this direction |
|---|---|---|
| along | the two ends, with a gap in the middle | positive |
| across | the middle, and both ends are free | negative |
| slanted, twice | the whole length | 0 |

![Figure 2. The skewer in three directions, and below each the cut along the skewer. The black dots show where the two touch: at both ends, in the middle, or all along.](figs/03-en.svg)

While the skewer turns, the bend under it goes from a positive number to a negative one. It does not jump, so somewhere on the way it must be $0$. For a pure square form, the height along a walk through the middle is $t^2$ times a fixed number, and if this number is $0$, the whole walk is level and straight. On the other side of the long direction the same happens again. So each saddle that is a pure square form has exactly two such directions, and a bowl has none. In the second tale the soup escaped between these two directions, on the low side. A real crisp is a square form only roughly, so a small gap may stay.

## Puzzles

The first three need only a pencil, and the next five some patience. The ninth is much harder than the rest and uses the secret of the seventh tale, so you may well leave it for another day.

1. Three grounds have the height $0$ at $(0,0)$: $x^2+4xy+y^2$, $3x^2+2xy+y^2$ and $-x^2+xy-y^2$. Which one is a cap, which a bowl and which a saddle?
2. Find the two level places of $x^3-3x+y^2$, and say what kind each one is. Is the lower one the lowest place of all?
3. The goat stands on a round pasture with the radius $1$ and the height $x^2+xy+y^2$. Where is it lowest, and where is it highest? On the fence you may write $x=\cos u$ and $y=\sin u$, and $\cos u\,\sin u=\frac12\sin2u$.
4. Four poles stand on the corners of a square. At $(0,0)$ the height is $1$, at $(1,0)$ and $(0,1)$ it is $2$, and at $(1,1)$ it is $5$. Find the best board $p+qx+ry$. What strikes you in the four misses?
5. Find the level places of $x^4+y^4-4xy$ and their kinds. Then show without any bend that the height is nowhere below $-2$. A hint: try the squares of $x^2-1$, $y^2-1$ and $x-y$.
6. The goat gets a feed box without a lid. It must hold $32$ litres, and it should need as little wood as possible. How long, how wide and how high is it? A litre is a cube with sides of $1$ decimetre.
7. In three directions, $f(x,y,z)=x^2+2y^2+3z^2+2xy+2yz-2z$. Find the lowest value and its place. Squares are enough.
8. On a convex ground there are two places that are both lowest. What can you say about the straight way between them?
9. The height $(1-x)^2+100(y-x^2)^2$ has a bent gutter along $y=x^2$. Where is the lowest place? The bends there are $802$ to the east, $200$ to the north and $-400$ for the mixed one. How large may a fixed stride be near this place, and about how many steps does it take with the best one to halve the way?

::: {.answers}
**Answers.**

1. The number $ac-b^2$ decides, where $a$ and $c$ stand in front of the squares and $b$ is half of the number in front of $xy$. It is $1-4=-3$, so the first is a saddle. For the second it is $3-1=2$ with $a=3>0$, a bowl. For the third it is $1-\frac14=\frac34$ with $a=-1<0$, a cap.
2. The slopes are $3x^2-3$ and $2y$, so the places are $(1,0)$ and $(-1,0)$. The bends are $a=6x$ to the east and $c=2$ to the north, and the mixed one is $b=0$. So $ac-b^2=12x$.

   At $(1,0)$ this is $12$ with $a=6>0$, a hollow with the height $-2$. At $(-1,0)$ it is $-12$, a saddle with the height $2$.

   The hollow is not the lowest place of all: at $(-3,0)$ the height is $-18$, and farther west it falls without end.
3. Inside, the slopes $2x+y$ and $x+2y$ are both $0$ only at $(0,0)$, and there the height is $0$. On the fence the height is $1+\frac12\sin2u$, from $\frac12$ to $\frac32$. So the lowest place is the middle, and the highest are the two places of the fence with $\sin2u=1$, that is $x=y=\frac1{\sqrt2}$ and $x=y=-\frac1{\sqrt2}$. Both have the height $\frac32$.
4. The board is $\frac12+2x+2y$. The misses, pole minus board, are $\frac12,-\frac12,-\frac12,\frac12$, with the sum of squares $1$. They are all equally large, and only the signs differ.

   This is no accident. Take the poles in the order $(0,0)$, $(1,0)$, $(0,1)$, $(1,1)$ and call the misses $m_1,m_2,m_3,m_4$. As in the sixth tale, the best board is the one that no lifting and no tilting can improve. Lifting gives $m_1+m_2+m_3+m_4=0$. Tilting to the east moves only the poles with $x=1$ and gives $m_2+m_4=0$. Tilting to the north gives $m_3+m_4=0$.

   So $m_2=m_3=-m_4$, and then $m_1=m_4$. The misses are always a multiple of $(1,-1,-1,1)$, whatever the heights of the four poles are.
5. The slopes $4x^3-4y$ and $4y^3-4x$ are $0$ if $y=x^3$ and $x=y^3$, so $x=x^9$ and $x$ is $0$, $1$ or $-1$.

   At $(0,0)$ the number $ac-b^2$ is $0\cdot0-(-4)^2=-16$, a saddle. At $(1,1)$ and $(-1,-1)$ it is $12\cdot12-16=128$ with $a=12>0$, and both are hollows with the height $-2$.

   And $(x^2-1)^2+(y^2-1)^2+2(x-y)^2-2$ gives the same formula. Three squares are never negative, so the height is at least $-2$.
6. With the sides $x$ and $y$ the height of the box is $32/(xy)$, and the wood is $xy+64/x+64/y$. The slopes are $0$ if $y=64/x^2$ and $x=64/y^2$, and this gives $x=y=4$ and the height $2$. The wood is $48$ square decimetres. The bends are $2$ and $2$, the mixed one is $1$, and $4-1=3>0$, so it is a hollow.

   It is also the lowest place of all. Keep only the places at which none of $xy$, $64/x$ and $64/y$ is larger than $100$. This set is closed and bounded, so it has a lowest place. On its edge and outside it the wood is at least $100$, so this place lies inside, and there is only one level place.
7. The formula is $(x+y)^2+(y+z)^2+2(z-\frac12)^2-\frac12$. The lowest value is $-\frac12$. All squares are $0$ only for $z=\frac12$, $y=-\frac12$, $x=\frac12$.
8. Every place on it is also lowest. A rope between the two is level, at the lowest height. The ground between them is not above the rope, and it cannot be below the lowest height. So it lies exactly at the rope.
9. Both squares are $0$ at $(1,1)$, and the height there is $0$.

   The greatest and the smallest bend, over all directions, are the eigenvalues of the matrix with the rows $(802,-400)$ and $(-400,200)$. Their sum is $1002$ and their product is $802\cdot200-400^2=400$, so they are about $1001.6$ and $0.4$.

   A fixed stride has to be smaller than $2/1001.6$, about $0.002$. The best one leaves the factor $(1001.6-0.4)/1002$, about $0.9992$, at each step, and then it takes about $870$ steps to halve the way.

   All this holds for the bowl that follows the ground at $(1,1)$, so for the ground itself it is right only near this place.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Where can a highest or lowest place be? | Where the board lies level, where there is no board, or on the edge | A level board does not say what kind of place it is |
| What kind of place is it? | Look at the bends: $D=ac-b^2>0$ is a cap or a bowl, $D<0$ a saddle | If $D=0$, the bends say nothing |
| Do four directions suffice? | No, but one circle around the middle does for a square form | For other grounds not even all straight walks suffice |
| Is there a highest and a lowest place at all? | Yes on a closed and bounded set, if the height does not jump | Without the edge, or without a bound, there may be none |
| No board touches all the poles. Which one is best? | The one with $A^{\mathsf T}A\mathbf u=A^{\mathsf T}\mathbf h$ | It is the only one if the columns are independent |
| How does one get down without an equation? | $\mathbf x-t\,\nabla f(\mathbf x)$, again and again | A fixed stride must stay below $2/\lambda_{\max}$ |
| When is level also lowest? | On a convex ground, always | It may have no level place |

::: {.verse}
**What the Board Did Not Say**

| The board lies level on the ground
|     And gives no more away.
| I ask the bends the whole way round,
|     And most times they can say.
|
| If all bend down, it is the top.
|     If all bend up, the bowl.
| Some up, some down: the mule won't stop,
|     The pass has been his goal.
|
| Last, ask the goat beside the fence.
|     It stands up high to chew,
| And no flat board, for all its sense,
|     Would send me up there too.
:::

## The next door

In the evening Alice sat on the bench with her notebook. For each place of the map she had written down two numbers, the slope to the east and the slope to the north, and all through the chapter she had looked only for the places with $0$ and $0$. Now she laid her hand over the left column, where the places stood, and read aloud only the numbers: $225$ and $225$.

The keeper knew his mountain. He nodded at once towards the northeast, to $(0.5,\ 0.5)$, on the way to the summit, because there both slopes are $300(1-0.5^2)=225$. Oliver had looked for it at the same time, and he pointed just as surely to $(-0.5,\ -0.5)$, on the other side of the hut. Both were right. In $1-x^2$ it makes no difference whether $x$ is $0.5$ or $-0.5$, and the same is true of $y$. So there are four places with these two numbers.

![Figure 3. Four places on the map of the hut with the same two slopes.](figs/04-en.svg)

If one already knows that one stands near the keeper's place, the numbers are enough, because the other three are a kilometre away or more. But Alice found a place where not even this helps. At $(0,\ 0.5)$ the slopes are $300$ and $225$. If one goes $100$ metres from there to the east, they are $297$ and $225$, and $100$ metres to the west they are $297$ and $225$ as well. However small one makes the two walks, as long as they are equally long, they end at the same two numbers.

She closed the notebook over her finger. Then Professor Abel came round the corner with a full bucket, and supper could begin. When do two numbers lead back to a single place, at least near by? And how does one find this place, if nobody can turn the formula round?
