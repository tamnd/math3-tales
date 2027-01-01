---
title: The Four Sides of a Bed
form: 2
quote: "I was asked to lie still and grow. Nobody mentioned arithmetic."
by: "A cabbage seed, second row from the door"
---

The hay farmer owns six fields, one pond and one bed for cabbages. The bed lies beside her kitchen door, two metres long and one metre wide, and round it stand eleven notices. All eleven say KEEP OFF, for the seed was sown on Monday, and seed does not care for boots. The farmer obeys the notices herself. She has not set foot on the bed since Monday, not even to straighten the third notice, which leans.

But she walks round it. Each evening at six, when the wind comes over the kitchen roof, she pushes a measuring wheel once round the bed and counts what the wind does for her on the way. Then she stands at the corner where she began. She has picked nothing, and still there is a $1$ in her book each evening.

Where does the $1$ come from?

## The wheel and the flag

The wheel counts the metres, and a flag on its handle shows the wind. One counts as in Chapter 12: strength times metres, and only the part of the wind that blows along the path. A wind of strength $3$ from behind, for two metres, is $+6$. The same wind in the face is $-6$. A wind from the side is $0$. If the strength changes on the way, one goes in small steps and adds them all up.

The farmer knows her wind by heart. She calls the south-west corner of the bed $(0,0)$ and goes $x$ metres to the east and $y$ metres to the north. At the place $(x,y)$ the evening wind blows to the east with the strength $y^2$, and at the same time to the north with the strength $3xy$. Both together are the arrow $(y^2,\,3xy)$. A rule that gives an arrow at each place is called a **vector field**, and it is the one kind of field on this farm that nobody can mow.

| The place $(x,y)$ | To the east, $y^2$ | To the north, $3xy$ |
|---|---:|---:|
| $(0,0)$, the corner at the start | 0 | 0 |
| $(1,\frac12)$, the middle of the bed | 0.25 | 1.5 |
| $(0,1)$, the north-west corner | 1 | 0 |
| $(2,1)$, the north-east corner | 1 | 6 |

![Figure 1. The cabbage bed from above, with the evening wind. Each arrow starts at its place, and a small ring means no wind. The blue line is the walk, with the bed on the left hand. Three of the eleven notices are drawn, and the third one leans.](figs/01-en.svg)

Oliver took the wheel. He had no doubt about the result. Whoever comes back to the start, he said, has had the wind behind him as much as in his face, so the answer is $0$, and the farmer has made the same mistake each evening. He walked with the bed on his left hand, and Alice wrote.

| Side | Walked to the | The wind along the path | Metres | Counted |
|---|---|---|---:|---:|
| South, $y=0$ | east | $y^2=0$ | 2 | $0$ |
| East, $x=2$ | north | $3xy=6y$, grows evenly from 0 to 6, on average 3 | 1 | $+3$ |
| North, $y=1$ | west | $y^2=1$, in his face | 2 | $-2$ |
| West, $x=0$ | south | $3xy=0$ | 1 | $0$ |

That makes $0+3-2+0=1$. Oliver shook the wheel and walked once more, this time the other way round. Now each wind from behind was a wind in the face, each sign changed, and he had $-1$. So before anybody counts, it must be agreed which way one walks. The rule of the farm, and of all mathematics, is this: **the field is on the left hand.** That is counterclockwise, and it is called the positive direction.

![Figure 2. What stands in the book after each side. The third side takes back two of the three.](figs/02-en.svg)

## What lies between two sides

Alice did not look at the total. She put the sides side by side that lie opposite each other. The south side is walked to the east and the north side to the west. If the same wind blew over both, one would give back what the other had taken. Something is left only because the wind is not the same on both sides. And whatever changes between the south side and the north side changes on the way across the bed.

Take the east side and the west side first, and follow one row from west to east. On the west side the wind to the north is $0$. With each metre to the east, the strength $3xy$ grows by $3y$. In the row at $y=\frac12$ that is $1.5$ for each metre: first $0$, after one metre $1.5$, after two metres $3$. What the east side has more than the west side is the sum of all these small growths. This is the fundamental theorem of calculus from the volume N1: the small changes along a line add up to the difference between its ends. Each row does the same with its own $y$: along it the wind grows by $3y$ for each metre. Now lay all rows side by side. Their ends are the east side and the west side, and so these two sides together give the sum of $3y$ over the whole bed. The average of $y$ in the bed is $\frac12$ and its area is $2$, and this makes $3\cdot\frac12\cdot2=3$.

![Figure 3. Two rows of the bed. The wind to the north grows from the west side to the east side, and it grows faster in the upper row.](figs/03-en.svg)

Now the south side and the north side. The wind to the east is $y^2$, which is $0$ in the south and $1$ in the north. At the height $y$ it grows at the speed $2y$ for each metre to the north. The sum of $2y$ over the bed is $2\cdot\frac12\cdot2=2$. But the north side, where the wind has grown, is walked against it. So this growth counts with a minus: $-2$.

Put the two together. At each place of the bed there is a number $3y-2y=y$, and the sum of these numbers over the bed is $\frac12\cdot2=1$. This is the $1$ of the farmer. It came out of the bed, a little from each place, and nobody had put a foot on it.

![Figure 4. The bed in eight tiles with sides of half a metre. Each tile holds its area times the average of y in it. Together they make 1.](figs/04-en.svg)

The eight tiles show one thing more. Three quarters of the $1$ come from the northern half of the bed. The walk does not tell you that, for the edge knows only the sum.

::: {.verse}
**Notice Number Twelve**

| You may not weed, you may not tread,
|     The seed is sown and sleeps,
| But you may walk around the bed
|     And count the sum it keeps.
|
| The wind that grows from side to side
|     Comes out in what you add.
| You learn by keeping well outside
|     How much the inside had.
:::

## The number that belongs to a place

What we did with the bed can be done with each rectangle $R$ and each wind $(P,Q)$ whose parts do not jump and have slopes that do not jump. $P$ is the part to the east and $Q$ the part to the north. Take a place and ask there: how fast does $Q$ grow if one goes east, and how fast does $P$ grow if one goes north? The first slope minus the second,

$$\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y},$$

is the **scalar curl** of the wind at this place. In the evening wind it is $y$: in the middle of the bed $\frac12$, at the north edge $1$, at the south edge $0$. So far this is only a number on each tile. What one can see at a place with a large curl, two straws and a pin will show in Chapter 13.6.

The two pairs of sides then read as follows, if the bed goes from $x=a$ to $x=b$ and from $y=c$ to $y=d$:

$$\begin{gathered}\text{east and west: }\int_c^d\bigl(Q(b,y)-Q(a,y)\bigr)\,dy=\int_c^d\!\!\int_a^b\frac{\partial Q}{\partial x}\,dx\,dy,\\[4pt]\text{south and north: }\int_a^b\bigl(P(x,c)-P(x,d)\bigr)\,dx=-\int_a^b\!\!\int_c^d\frac{\partial P}{\partial y}\,dy\,dx.\end{gathered}$$

In the first line one adds along the rows first, in the second along the columns. Chapter 10 says that both orders give the double integral if the slopes do not jump, and this is why we asked for it. Add the two lines, and you have **Green's theorem** for a rectangle:

$$\oint_{\partial R}P\,dx+Q\,dy=\iint_R\Bigl(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Bigr)\,dA.$$

On the left stands the walk: a line integral, as in Chapter 12. The small circle on the integral sign says that the walk closes. A step $dx$ counts plus to the east and minus to the west, a step $dy$ plus to the north and minus to the south. And the round letter $\partial$ has two meanings here. In $\frac{\partial Q}{\partial x}$ it marks a slope in one direction. In $\partial R$ it is the edge of $R$, walked with $R$ on the left.

## Three winds, one bed

One may use the law from either end. Here are three winds on the same bed of two square metres, with the edge and the inside calculated separately.

| Wind | South, east, north, west | Round | Scalar curl | Curl summed over the bed |
|---|---|---:|---:|---:|
| $(y,\,x)$ | 0, 2, −2, 0 | 0 | $1-1=0$ | 0 |
| $(-y,\,x)$ | 0, 2, 2, 0 | 4 | $1-(-1)=2$ | $2\cdot2=4$ |
| $(y^2,\,3xy)$ | 0, 3, −2, 0 | 1 | $3y-2y=y$ | $\frac12\cdot2=1$ |

![Figure 5. The three winds on the same bed. In the first one Oliver is right. The second one turns like a plate.](figs/05-en.svg)

The first wind is the kind that Oliver had in mind. Its arrows show uphill on the hill of height $xy$, and for a hill Chapter 12 found that each round gives $0$: one comes back to the height where one began. Now we see the same from inside, because for such a wind the two slopes are equal at each place. The second wind turns round the corner $(0,0)$ like a plate. Its curl is $2$ everywhere, so each bed gives twice its own area.

And this is what the law is for. If nobody may go in, the edge is enough for the sum. If the edge is tedious and the inside is simple, one adds up the inside and stays in the kitchen.

## The road so far

![Figure 6. From one walk to a sum over the inside.](figs/06-en.svg)

The farmer wrote a second number beside the $1$ that evening, and it was the same number.

::: {.verse}
**The Book Beside the Door**

| The east side gives, the north side takes,
|     The rest have naught to say,
| And what is left the garden makes
|     Between them on the way.
|
| So I need neither spade nor hoe
|     To ask the ground its sum.
| I keep it on my left and go,
|     Till round again I come.
:::

Then she looked over the hedge. Her first hay field lies along the stream. It has one straight side and one that bends with the water, and no side is opposite to any other. What does one do with a bed that has no opposite sides?

## The mathematical secret

> **Positive direction:** the edge $\partial R$ is walked with $R$ on the left, so counterclockwise. The other way round changes the sign of the sum.
>
> **Scalar curl:** for $\mathbf F=(P,Q)$ the number $\operatorname{curl}\mathbf F=\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}$ at each place.
>
> **Green's theorem for a rectangle:** if $P$ and $Q$ have continuous partial derivatives on an open set that contains $R=[a,b]\times[c,d]$, then $\oint_{\partial R}P\,dx+Q\,dy=\iint_R\operatorname{curl}\mathbf F\,dA$.
>
> **Two cases:** if $\mathbf F$ is a gradient with continuous slopes, both sides are $0$. If $\operatorname{curl}\mathbf F=2$ everywhere, the round is twice the area.

"Continuous" is the school word for "does not jump", and a partial derivative is the slope in the direction of one axis. The sign $\iint_R\dots\,dA$ is the sum over the area: cut $R$ into small tiles, multiply each value by the area of its tile, add, and let the tiles become smaller and smaller.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Field on the left | The wheel goes round counterclockwise | Know the sign before one counts |
| Opposite sides | Two walks in opposite directions | See that only the change is left |
| $\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}$ | A number on each tile | Ask what one place gives to the round |
| $\oint_{\partial R}=\iint_R$ | The $1$ in the farmer's book | Choose the easier side |
| The sum and not the place | Three quarters in the north | Do not read too much from the edge |

## Think about it

1. A bed goes from $x=0$ to $x=1$ and from $y=0$ to $y=3$. The wind is $(xy,\,x^2)$. Find the round from the four sides, and then from the inside.
2. What stands in the farmer's book if she walks round the cabbage bed twice, with the bed on the left? And what if she walks once with the bed on the right?
3. A round gives $0$. Does it follow that the curl is $0$ everywhere in the bed? Try the wind $(0,\,x^2)$ and a bed from $x=-1$ to $x=1$ and from $y=0$ to $y=1$.

::: {.answers}
**Answers.** 1. South $0$, east $1\cdot3=3$, north $-3\cdot\frac12=-\frac32$, west $0$, together $\frac32$. Inside the curl is $2x-x=x$, with the average $\frac12$ and the area $3$, and this is $\frac32$ too. 2. Twice round gives $2$. With the bed on the right she finds $-1$. 3. No. The east side gives $+1$ and the west side $-1$, so the round is $0$. But the curl is $2x$: plus in the eastern half, minus in the western half, and $0$ only in the middle.
:::

## History notes

**A miller and fifty-one readers.** George Green worked in his father's mill near Nottingham in England. As a child he had been at school for four terms. He studied mathematics on the top floor of the mill, and in 1828 he had an essay on electricity and magnetism printed. It had $51$ subscribers, who paid seven shillings and sixpence each. There he compares a sum over a solid body with a sum over its skin. The law for a flat field, which carries his name today, does not stand in the essay. The historian Victor Katz writes that one can get it from Green's formula by a short calculation, and that there is no evidence that Green ever did so.

*Source: J. J. O'Connor and E. F. Robertson, "George Green", MacTutor; V. J. Katz, "The History of Stokes' Theorem", Mathematics Magazine 52, 1979.*
