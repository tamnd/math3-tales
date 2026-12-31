---
title: Flat at the Top
form: 2
quote: "Climbed all morning. Then it stopped going up, so I sat down."
by: "Entry in the visitors' book of a small hill"
---

Oliver had four sandwiches and nothing to carry them in. What he did have was a sheet of tin, twelve centimetres long and twelve wide, that had once been the bottom of a biscuit box. If he cut the same small square out of each corner and bent up the four sides, he would have an open box. Small squares give a wide, low box, and large squares give a narrow, high one. A sheet of tin can be cut only once, so he wanted to know beforehand which box holds the most. While he thought about it he ate three of the sandwiches, to make the problem smaller.

How does one find the best size without trying all of them?

## One sheet, many boxes

Call the side of a small square $x$, in centimetres. The sides that are bent up are then $x$ high. The bottom has lost a piece $x$ at both ends, so it is a square with the side $12-2x$. The box holds

$$V(x)=x\,(12-2x)^2$$

cubic centimetres, and $x$ can be anything from $0$ to $6$. At $0$ nothing has been bent up, and at $6$ nothing is left of the bottom. Neither of them holds a sandwich.

![Figure 1. The sheet with its four small squares, and the box that comes out of it.](figs/01-en.svg)

| $x$ in cm | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Side of the bottom | 12 | 10 | 8 | 6 | 4 | 2 | 0 |
| Holds, in cm³ | 0 | 100 | **128** | 108 | 64 | 20 | 0 |

Oliver had bet on the cube, because its length, width and height are all the same, and that looked fair to him. In the table it stands at $x=4$. It holds $64$, exactly half of what the box with $x=2$ holds.

![Figure 2. Oliver's cube and the box with x = 2, cut from sheets of the same size. The low box holds twice as much.](figs/02-en.svg)

Among the whole numbers $2$ wins. But the tin doesn't care about whole numbers. The best place may be at $1.9$ or at $2.07$, and between $0$ and $6$ there are more sizes than Oliver has afternoons.

## A little more to the right

Alice drew all the boxes at once, as a curve. The size $x$ goes to the right and the volume goes up. Then she asked each size the same question: what happens if the squares get a little larger?

At $x=1$ the curve goes up, so a little larger is better, and $1$ isn't the best size. At $x=3$ it goes down. There a little smaller is better, and $3$ isn't the best size either. How steeply a curve goes up is its slope, and the slope at a single place is the derivative $V'(x)$: the number that $\frac{V(x+h)-V(x)}h$ comes close to when the step $h$ gets small. Multiplied out, $V(x)=4x^3-48x^2+144x$. Chapter 7 gives the slope of $x^3$ as $3x^2$, that of $x^2$ as $2x$ and that of $x$ as $1$. So

$$V'(x)=12x^2-96x+144=12\,(x-2)(x-6).$$

At $1$ it is $60$, and at $3$ it is $-36$. At both ends, $0$ and $6$, the box is empty, so the best size lies between them. There the curve can go neither up nor down. So the slope is $0$, and that happens only at $2$ and at $6$.

![Figure 3. The volumes of all boxes. At 1 the curve goes up, at 3 it goes down, and at 2 the line that touches it is level.](figs/03-en.svg)

The $6$ is already out. So only $2$ is left, and that's the end of the search. But is it certain that a curve is level at its highest place? Couldn't it be a little crooked at the top? Alice stood at $x=2$ and took steps in both directions.

| Step $h$ from $x=2$ | −1 | −0.1 | −0.01 | 0.01 | 0.1 | 1 |
|---|---:|---:|---:|---:|---:|---:|
| Change of the volume | −28 | −0.244 | −0.002404 | −0.002396 | −0.236 | −20 |
| Change divided by $h$ | 28 | 2.44 | 0.2404 | −0.2396 | −2.36 | −20 |

The change is negative on both sides, for at the top every step leads down. But on the right we divide it by a positive step, and on the left by a negative one. So the slopes from the right are all below $0$, and the slopes from the left are all above $0$. Read the last row from both ends towards the middle. From the left and from the right the numbers come close to the slope at $2$ itself, and there is only one such number.

The same reason holds for every curve. Call its height at the place $x$ now $f(x)$. Let $c$ be the place of a top, and let the curve go on a little on both sides. No height near $c$ is above $f(c)$, so for small steps $f(c+h)-f(c)\le0$, that is, at most $0$. Now divide by $h$. For $h>0$ the quotient is $\le0$, and a limit of numbers that are never above $0$ isn't above $0$ either. So $f'(c)\le0$. For $h<0$ the quotient is $\ge0$, so $f'(c)\ge0$. Only one number is both, and it's $0$. This is **Fermat's rule**: at a top that isn't at the end, a curve with a slope has the slope $0$. At a lowest place it's the same, with both signs turned round.

::: {.verse}
**At the Top**

| If it went up, then to the right
| A higher place would be.
| If it went down, the left side might
| Look down on you and me.
|
| But nothing near looks down on us,
| Not here and not from there.
| So it is level. Why the fuss?
| It's here I'll put my chair.
:::

## The bump and the doorstep

Oliver bent the box and put the last sandwich in it. He wanted to eat at the highest place of the garden path. The path begins at the river and ends at the front door, and it is thirty metres long. If $x$ counts tens of metres, its height above the river is $f(x)=x^3-\frac92x^2+6x$ metres.

After ten metres Oliver stood on a bump. In front of him it went down, and behind him it went down. He sat, opened the box, and declared this to be the top. Then something black moved above his head. Euclid was sitting on the doorstep, two metres higher up.

![Figure 4. The garden path. The bump is a top for its neighbours, but the doorstep is higher.](figs/04-en.svg)

The bump has a name of its own. A place $c$ is a **local maximum** if there is some distance $\delta>0$ (a small Greek d, "delta") so that nothing nearer to $c$ than $\delta$ is higher. On the bump $\delta=1$ will do, ten metres in each direction. In the same way the dip at $x=2$ is a **local minimum**. Fermat's rule needs no more than that, because it looks only at small steps. That's also why it can't tell a bump from the highest place of all.

And the doorstep? The slope there is $f'(3)=6$, which is anything but level. The rule isn't broken. At the end of the path one can step only to the left, and one of our two inequalities is missing.

So Oliver needs a list. A path in one piece, without a jump and with both its ends, has a highest place somewhere. That was the extreme value theorem of Chapter 6. This place is an end, or it lies between the ends. If it lies between, and the path has a slope there, the slope is $0$. An inner place with the slope $0$ is called a **critical point**. Here $f'(x)=3(x-1)(x-2)$, so there are two of them, and the list is short.

| Place | $x=0$, the river | $x=1$, the bump | $x=2$, the dip | $x=3$, the doorstep |
|---|---:|---:|---:|---:|
| Slope | 6 | 0 | 0 | 6 |
| Height in metres | **0** | 2.5 | 2 | **4.5** |

The highest and the lowest place are both at the ends. Oliver took his box and went up to the cat. And for the tin the same list settles it: $V(0)=0$, $V(2)=128$, $V(6)=0$. No other size of box, tried or not, holds as much.

## Flat is only a suspicion

A slope of $0$ makes a place suspicious, but it is no proof of a top. The curve $x^3$ comes up from below, lies level for an instant at $0$, and goes on up, like a path with a resting place. And think of a gutter with a sharp fold. Its curve is $|x|$, the number $x$ without its minus sign, so $|-2|=2$ and $|2|=2$. At its lowest place it has no slope at all: from the left the slopes are all $-1$, from the right all $1$. So one also puts the corners on the list.

![Figure 5. Level and no top. A lowest place without a slope. A highest place that is steep, because it is the end.](figs/05-en.svg)

The same list finds the cheapest speed for a ship. A small steamer burns $100$ kilograms of coal an hour for its fire and its lamps, and at $v$ kilometres an hour another $v^2$ kilograms. One kilometre takes it $\frac1v$ hours, so the kilometre costs $\frac{100}v+v$ kilograms. The slower the thriftier, says Oliver. But a slow ship keeps its fire burning for longer. The slope is $-\frac{100}{v^2}+1$, and it is $0$ at $v=10$.

| Speed, km/h | 5 | 8 | 10 | 12.5 | 20 |
|---|---:|---:|---:|---:|---:|
| Coal for one kilometre, kg | 25 | 20.5 | **20** | 20.5 | 25 |

![Figure 6. The coal for one kilometre at speeds from 5 to 20. At 10 the curve is level, and the ends are both dearer.](figs/06-en.svg)

There's one more thing that a flat top gives away for nothing. Near $2$ the box hardly changes. If the scissors slip by a millimetre, Oliver loses a quarter of a cubic centimetre, about one crumb.

## The road so far

![Figure 7. From the sheet of tin to the list of suspects.](figs/07-en.svg)

The sandwich was eaten on the doorstep, and the box was empty for less than a minute. Euclid is a good deal larger than $128$ cubic centimetres, and he sat down in it.

::: {.verse}
**The List**

| Where is the best? Don't walk it all,
| A list will do instead:
| Each flat place, be it large or small,
| Each corner, Alice said.
|
| Both ends come last, however steep.
| Then read the heights with care.
| The largest is the one to keep,
| Unless a cat sits there.
:::

For the box we knew the formula, and the formula told us where the flat place is. But suppose somebody hides the formula and tells us only this: it went up, and later it was back at the same height. A thing like that lies in the kitchen every Sunday, in the pan. Must there have been a flat place too, even if nobody can say where?

## The mathematical secret

> **Local maximum.** Let $f$ be a function with the domain $D$, and $c$ in $D$. It has a local maximum at $c$ if there is a $\delta>0$ so that $f(x)\le f(c)$ for all $x$ in $D$ with $|x-c|<\delta$. With $\ge$ it is a local minimum.
>
> **Fermat's rule.** Let $f$ be defined on an open interval that contains $c$. If $f$ has a local maximum or minimum at $c$, and $f$ is differentiable at $c$, then $f'(c)=0$. The converse is false.
>
> **The search on $[a,b]$.** Let $f$ be continuous on $[a,b]$ and differentiable in $(a,b)$. The largest and the smallest value exist. Each of them is taken at $a$, at $b$, or at a critical point, a place $c$ in $(a,b)$ with $f'(c)=0$. Where $f'$ is missing at some inner points, these points go on the list too.

The domain is the set of all $x$ that one may put in. "Continuous" means without a jump, and "differentiable" means that there is a slope. The bars in $|x-c|$ mean the distance from $x$ to $c$. The square brackets of $[a,b]$ say that the ends belong to it, and the round ones of $(a,b)$ say that they don't.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $f'(c)=0$ at an inner top | Each step leads down, to the right and to the left | Find the best size without trying them all |
| Local maximum | The bump on the path | Say "highest" only about the neighbours |
| The ends | The cat on the doorstep | Not to forget the winner |
| Critical points are suspects | A resting place on a climb | Check before one believes |
| A corner | The fold of a gutter | Put it on the list as well |

## Think about it

1. A fence of $40$ metres is to close off a rectangle at the river. The river side needs no fence. How long are the sides of the largest rectangle?
2. Find the largest and the smallest value of $x^3-3x$ on $[0,2]$.
3. Oliver walks from $0$ to $1$ along the path $f(x)=x$. The highest place is $1$, and the slope there is $1$. Which condition of Fermat's rule is missing?

::: {.answers}
**Answers.** 1. If the two sides at the river are $x$ long, the third one is $40-2x$, and the area is $x(40-2x)$. Its slope is $40-4x$, which is $0$ at $x=10$. The ends $0$ and $20$ give the area $0$, so the best rectangle is $10$ by $20$ metres, with $200$ square metres. 2. The slope is $3x^2-3$, and inside it is $0$ only at $1$. The list is $0$, $-2$ and $2$ for the places $0$, $1$ and $2$. The largest value is $2$, at the end, and the smallest is $-2$. 3. The place $1$ is an end. The rule needs an open interval round $c$, so that there are steps in both directions.
:::

## History notes

**The quarrel about a line.** Pierre de Fermat had a method for the largest, the smallest and the tangent, and he sent it to the mathematicians in Paris. René Descartes attacked it. He was proud of his own book on geometry, and he saw that this method made it look smaller. Roberval and Étienne Pascal joined the quarrel, and in the end Girard Desargues was asked to be the referee. Fermat was right. Descartes wrote that the method was very good, and that he would not have contradicted it at all if it had been explained like this at once. The quarrel was about the line that touches a curve. At a top this line is level.

*Source: J. J. O'Connor and E. F. Robertson, "Pierre de Fermat", MacTutor History of Mathematics Archive.*
