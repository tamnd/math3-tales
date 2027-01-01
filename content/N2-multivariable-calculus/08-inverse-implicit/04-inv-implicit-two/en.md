---
title: How Far North, If This Far East?
form: 2
quote: "Please send no more drawings. We have folded the last one into the letter box, and now it is a hat."
by: "The telegraph clerk, to all mapmakers"
---

The telegraph office in the valley sends numbers and charges by the word, and it cannot send a line.

But the valley needed a line. The farmers want to dig a ditch for water, high up, round the summit of the mountain, and a ditch must neither climb nor fall much. So they asked Sevlumma the mapmaker for her height line of $1400$ metres, today, by telegraph. Sevlumma drew two columns on a sheet. On the left she wrote how far one is to the east of the hut, in kilometres, and on the right she wanted to write how far one must then be to the north.

Oliver dictated from the map: "East $1$, north $0$." At the same moment Alice, who was holding the other edge of the map, dictated: "East $1$, north $1.73$." Sevlumma put the pencil down. Both had read correctly. Which number does the valley get, and how does one tell a line to somebody who has only room for one number?

## One east, two norths

![Figure 1. The line of 1400 metres runs round the summit as a ring. The upright line at east 1 meets it twice. At the western end, at (0, 1), the ring only just touches an upright line.](figs/01-en.svg)

The height of this country is known from Chapter 7. With $p(t)=3t-t^3$ it is

$$h(x,y)=1200+100\,\bigl(p(x)+p(y)\bigr),$$

in metres, $x$ kilometres to the east and $y$ kilometres to the north of the hut. So on the line of $1400$ metres $p(x)+p(y)=2$. Oliver's place $(1,0)$ has $p(1)=2$ and $p(0)=0$. At Alice's place $(1,\sqrt3)$ there is $p(\sqrt3)=3\sqrt3-3\sqrt3=0$ as well.

Alice made the list for both of them:

| East | Oliver's north, on the south side | Alice's north, on the north side |
|---|---|---|
| $0.25$ | $0.453$ | $1.461$ |
| $0.5$ | $0.211$ | $1.617$ |
| $1$ | $0$ | $1.732$ |
| $1.5$ | $0.301$ | $1.562$ |

A list gives one answer to each question. The ring is a good line, and still it is not a list, because going round it one comes past each east twice.

"Then we send two lists," said Oliver, and this was sensible. He takes the south side and Alice the north side. But where does one cut the ring in two? And would it help always to cut?

## A box round one place

Sevlumma put a small frame of wire on the map, at Oliver's place $(1,0)$. Inside the frame one saw only a short piece of the line, and each upright line through the frame met it exactly once. Within the frame the piece is a list.

Then she moved the frame to the western end, $(0,1)$. Here the ring turns back. On the right of this place each upright line meets the ring twice, a little above and a little below. On the left no upright line meets it at all. She took a smaller frame, and a still smaller one. At east $0.01$ there are two norths again, $0.898$ and $1.098$. However small the frame is, it does not become a list.

![Figure 2. Two frames on the same ring. In the left one, at (1, 0), each upright line meets the ring once. In the right one, at (0, 1), it meets it twice or not at all.](figs/02-en.svg)

But turn the question round. How far east, if this far north? Then the western end is as good as any other place, for each level line through the frame meets the ring once. A piece of a line can be a list for one question and not for the other.

Is there a sign, at the place itself, that tells us which question we may ask?

## What the east takes, the north gives back

Stand on the line with a spirit level. One step to the east, and you are higher or lower than $1400$ metres. To come back onto the line, a step to the north must take away exactly this much.

How much height a step brings is told by the two slopes of Chapter 3. They are here

$$h_x=300\,(1-x^2),\qquad h_y=300\,(1-y^2),$$

in metres of height for one kilometre. Take the place with $x=0.5$ and $y\approx0.211$. There $h_x=225$ and $h_y\approx287$. Go $100$ metres to the east, and you climb about $22.5$ metres. To get rid of them you must go about $78.5$ metres to the south, for $0.0785\cdot287\approx22.5$.

![Figure 3. At the place (0.5, 0.211). The step to the east climbs by 22.5 metres, the step to the south falls by the same amount, and both together stay on the line, except for a small mistake.](figs/03-en.svg)

In general a step $s$ to the east and $k$ to the north keeps the height, as far as the slopes can tell, if $h_x\,s+h_y\,k=0$. So the line itself has here the slope

$$\frac ks=-\frac{h_x}{h_y}.$$

For this one divides by $h_y$, and that is the sign we were looking for:

| Place | $h_x$ | $h_y$ | Slope of the line |
|---|---|---|---|
| $(1,\ 0)$ | $0$ | $300$ | $0$ |
| $(0.5,\ 0.211)$ | $225$ | about $287$ | about $-0.785$ |
| $(0,\ 1)$ | $300$ | $0$ | none |

Where the height does not change towards the north, no step to the north can make good what the step to the east has done. That is the western end of the ring.

For $x=0.6$ the slope predicts $0.2115-0.0785=0.133$. The truth is $0.140$. After $100$ metres to the east the list is wrong by $7$ metres, and for a shorter step it is much better.

## Why the list exists

So far we have calculated with a list, as if we knew that there is one. Why is there, near a place with $h_y\ne0$, exactly one north for each east?

Draw a box round the place $(0.5,\ 0.211)$, with the east from $0.3$ to $0.7$ and the north from $0$ to $0.45$. In this box $h_y$ is positive everywhere. Whoever goes straight to the north in it climbs all the way. On the lower edge the height is at most $1376$ metres, and on the upper edge at least $1413$.

Now choose any east in the box and walk from the lower edge straight to the upper one. You begin below $1400$ and end above. The height does not jump, so on the way you come to exactly $1400$. And since you only climb, you come there only once. That is the one north which belongs to this east.

![Figure 4. The box round (0.5, 0.211). Below, all places are lower than 1400 metres, above, all are higher. On each upright line one climbs and passes 1400 exactly once.](figs/04-en.svg)

Nothing here is special to our mountain. If $h_y$ is positive at a place and changes continuously, it is positive in a whole box round the place. A little above the place it is then higher than $1400$, a little below it is lower, and this stays true for a small distance to the east and west. If $h_y$ is negative, one falls instead of climbing, and everything else stays the same.

An equation between $x$ and $y$ therefore hides a function inside it, though nobody has freed the letter $y$. It is called an **implicit function**, and the sentence about the box is called the **implicit function theorem**. One slope at one place decides, and the promise holds near this place.

## A planet and a clock

Many functions are known only in this way. In the sky there is a famous one. A planet runs on an ellipse, a flattened circle, and the sun does not stand in the middle of it. The planet is fast near the sun and slow far from it. Its clock $x$ begins at the place nearest to the sun. To tell the place of the planet we draw a round circle about the ellipse and push the planet straight outwards onto it, as in Figure 5. The angle $y$ says how far round this circle it has come. It is measured at the middle, and not at the sun. Time and angle belong together by Kepler's equation. If the sun stands halfway between the middle and the nearest place, it reads

$$y-\tfrac12\sin y=x.$$

One turn is $2\pi$, for the angle and for the clock. From an angle one gets the time at once. But an astronomer knows the time and looks for the angle. No formula with the usual functions frees the $y$.

Write $F(x,y)=y-\frac12\sin y-x$. Then $F_y=1-\frac12\cos y$ is never smaller than $\frac12$. So $y-\frac12\sin y$ climbs all the way, from the lowest values to the highest, and comes to each time exactly once. Here the list holds for all times, and not only near one. Its slope is

$$-\frac{F_x}{F_y}=\frac{1}{1-\frac12\cos y}.$$

Near the sun, at $y=0$, this is $2$, and at the far end, at $y=\pi$, it is $\frac23$. There the angle grows only a third as fast. From the place nearest to the sun to the far end takes half a turn of the clock. Cut this into four equal times, and in them the angle grows by about $72$, $44$, $34$ and $30$ degrees.

![Figure 5. Left: the orbit with the planet at nine equal moments, and the angle y for moment 1, measured at the middle of the dashed circle. Near the sun the dots are far apart. Right: the angle as a function of the time.](figs/05-en.svg)

## When the slope is 0

If $h_y=0$, the theorem is silent. It does not say that there is no list. Three places show what can then happen.

- At the western end of the ring the line turns back, and there is no list.
- The equation $y^3-x=0$ has $F_y=3y^2=0$ at $(0,0)$. Still there is exactly one $y$ for each $x$, the cube root. But there it stands upright and has no slope.
- At the passes of our country, on the line of $1200$ metres, both slopes are $0$. There two branches cross, and neither question has one answer.

![Figure 6. Three places where the slope to the north is 0: the line turns back, it stands upright, it crosses itself.](figs/06-en.svg)

In the last case one cannot even turn the question round. But if at least one of the two slopes is not $0$, then at least one of the two questions has an answer near the place. For the ring round the summit this is so at each of its places.

## The road so far

![Figure 7. Which question may be asked here? Two slopes give the answer.](figs/07-en.svg)

::: {.verse}
**The Telegram**

| One north for every east, please. STOP.
| The line runs round the mountain top
| and passes every east again.
| Please send a piece. We'll dig it then.
|
| We cut the line where it stood steep
| and sent the halves that one can keep,
| and where the north would give no word
| we asked the east, and that was heard.
:::

In the evening four telegrams went down to the valley: one list for the south side, one for the north side, and two short ones for the ends, with the question turned round. The clerk put them together again with pins.

While they waited for an answer, Oliver found a brass curtain ring and dropped it over the small globe on the shelf. It stayed there, askew, and touched the ball all round. A place on the ring needs three numbers: east, north and up. But it has to obey two conditions, it must lie on the ball and in the plane of the ring. If I tell you only the first number, do you know the two others?

## The mathematical secret

> **Implicit function theorem for two variables:** let $F$ be of class $C^1$ on an open set of the plane, $F(a,b)=0$ and $F_y(a,b)\ne0$. Then there are open intervals $I$ with $a$ in it and $J$ with $b$ in it, and a function $\varphi\colon I\to J$ of class $C^1$, such that for all $x$ in $I$ and $y$ in $J$: $F(x,y)=0$ if and only if $y=\varphi(x)$.
>
> **Its slope:** $\varphi'(x)=-\dfrac{F_x(x,\varphi(x))}{F_y(x,\varphi(x))}$.
>
> **Turned round:** if $F_x(a,b)\ne0$, then near $(a,b)$ the curve is a function $x=\psi(y)$.

$F_x$ and $F_y$ are the partial derivatives. For the height line one takes $F=h-1400$. The box of the tale is the box $I\times J$, and the function $\varphi$ is the list. The formula for the slope follows from the chain rule, once one knows that $\varphi$ has a slope: $F(x,\varphi(x))$ is always $0$, so its derivative $F_x+F_y\,\varphi'$ is $0$ too. That $\varphi$ has a slope is seen as in Figure 3. Between two places of the line, a step $s$ and a step $k$ have the relation $\frac ks=-\frac{F_x}{F_y}$ exactly, with slopes taken at some place between them (the mean value theorem of Chapter 5). If the two places move together, these slopes tend to the slopes at the place itself.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A list only near here | The wire frame on the ring | To make a function of a piece of a curve |
| $F_y\ne0$ | Going north, one only climbs | To know that there is exactly one $y$ for each $x$ |
| Slope $-\frac{F_x}{F_y}$ | What the east takes, the north gives back | To find the slope without a formula for $y$ |
| $F_y=0$, $F_x\ne0$ | The western end of the ring | To ask the question the other way round |
| Both slopes $0$ | The pass | To be careful: the curve may cross itself |

## Think about it

1. On the circle $x^2+y^2=1$ stands the point $(0.6,\ 0.8)$. What is the slope of the circle there? Predict the $y$ for $x=0.7$ and compare it with the truth.
2. The equation $x^2y+y^3=2$ holds at $(1,1)$. What is the slope there, and about what is $y$ for $x=1.1$? Is there an $x$ that has no $y$ or several?
3. For $x^3+y^3=3xy$ there is a curve with a loop through $(0,0)$. What is its slope at $(\frac32,\frac32)$? What do the two slopes of $F$ say at $(0,0)$?

::: {.answers}
**Answers.** 1. The slope is $-\frac{2\cdot0.6}{2\cdot0.8}=-0.75$. It predicts $0.725$, and the truth is $\sqrt{0.51}\approx0.714$. 2. $F_x=2xy=2$ and $F_y=x^2+3y^2=4$, so the slope is $-\frac12$ and $y\approx0.95$. More exactly it is $0.9482$. For each $x$ there is exactly one $y$, because $y^3+x^2y$ climbs with $y$ from the deepest values to the highest. 3. The slope is $-1$, because $F=x^3+y^3-3xy$ has there $F_x=F_y=\frac94$. At $(0,0)$ both are $0$, and the theorem says nothing. There the curve crosses itself.
:::

## History notes

**A leaf that became a flower.** In 1638 René Descartes spoke of the curve which we write today as $x^3+y^3=3axy$. It is the curve of the third question. He found the right shape where $x$ and $y$ are positive, a leaf with its point at the middle. But he believed that the leaf comes again in each of the four quarters, like the petals of a flower. The task of finding its tangent was put to Roberval, and he also saw a flower in it, a jasmine. With the tangent the leaf gives no trouble: two slopes and one division are enough at each place, except at the one where the curve crosses itself.

*Source: "Folium of Descartes", Famous Curves Index, MacTutor.*
