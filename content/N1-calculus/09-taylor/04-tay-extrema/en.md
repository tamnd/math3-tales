---
title: The Hollow and the Hill
form: 2
quote: "I was not lost. I was only downhill."
by: "A round cheese, to the search party"
---

In the book of the Walking Club a cheese stands as the first member who ever reached the valley. It was a round one. The club had put it down for lunch on a spot of the old path that was level, as the map promised, and it had needed eleven minutes. Now the club wrote to the shop behind the market. *Please copy the old path for us at the spots where one can have lunch. Level alone will not do. We have tried level.*

The mice had been busy in the drawer with the paths too. Five scraps were left, each from under a nail, each from another part of the path. On every one of them the height was counted from the nail, so it was $0$, and the slope was $0$ as well. The copyist laid them in a row. All five spots were level, and on level spots a cheese had already been lost.

What else must one know about a level spot, before one can put a cheese on it?

## Three ways to be level

![Figure 1. Three spots on one path. At each of them the slope is zero. Only in the hollow does the cheese come back when somebody bumps into it.](figs/01-en.svg)

A path can be level at the bottom of a hollow, on the top of a hill, and on a shelf, where it only rests for a moment and then goes on in the same direction. The ramp of the first tale, the tangent, is the same level line at all three. So the slope cannot tell them apart. Alice looked for the next number on the scraps, the bend. On the first two scraps it was not zero:

| Scrap | Height | Slope | Bend | The copy |
|---|---:|---:|---:|---|
| A | 0 | 0 | 2 | $x^2$ |
| B | 0 | 0 | −2 | $-x^2$ |

One unit in these drawings is ten metres, along the path and upwards. So one metre from the nail is $x=0.1$, and there the copy of A stands at $0.1^2=0.01$, which is ten centimetres above the nail. The copy of B stands ten centimetres below it.

## What the bend does to the slope

Oliver said that this was only the copy. The true path could have other plans. So one has to see why the bend decides about the path and not only about the drawing.

The bend is the slope of the slope. It tells how the slope changes while one walks. At nail A the slope is $0$, and the bend $2$ says that it is growing there, about $0.2$ for each metre. So one metre to the right it is about $0.2$, and the path rises. One metre to the left it is about $-0.2$: for a walker who comes from the left the path still falls. It falls, it is level, it rises. That is a hollow. At nail B it is the other way round. The path rises, is level and falls. That is a hill.

| Distance from the nail | −2 m | −1 m | 0 | 1 m | 2 m |
|---|---:|---:|---:|---:|---:|
| Slope at A | −0.4 | −0.2 | 0 | 0.2 | 0.4 |
| Slope at B | 0.4 | 0.2 | 0 | −0.2 | −0.4 |

![Figure 2. The spots A and B with short ramps. At A the ramps turn from falling to rising, at B from rising to falling. The heights are drawn twice as large as the distances.](figs/02-en.svg)

The table is about the copies. But the reason needs only the bend at the nail. The slope starts there from $0$. So the slope at $x$ is all that has been added on the way, and divided by the way $x$ it tells how much was added for each unit. Nearer and nearer to the nail this fraction settles at the bend. If the bend is $2$, then near enough to the nail the fraction is greater than $1$, so it is positive. A positive fraction has a top and a bottom with the same sign. So to the left of the nail the slope is below zero and to the right it is above zero, and Chapter 8 has shown that a path falls where its slope is negative and rises where it is positive. This works with each positive bend, even $0.001$, and in the same way with each negative one.

This is the **second derivative test**. A level spot with a positive bend is a hollow, one with a negative bend is a hill. In books they are called a local minimum and a local maximum.

People use it when something should be as large or as small as possible. Forty metres of fence must go around a rectangle. If one side has $x$ metres, the other has $20-x$, and the area is $x(20-x)$. The slope of this curve is $20-2x$, so it is level at $x=10$ and nowhere else. The bend is $-2$, so this is a hill. At the two ends, $x=0$ and $x=20$, no area is left at all. So the square is the largest of these fields.

::: {.verse}
**The Cheese Decides**

| The spot was level, so they said,
|     And level was the stone.
| They put the cheese beside the bread
|     And left it there alone.
|
| It did not ask how flat it lay,
|     It only felt the ground.
| On either side that fell away,
|     And then, the cheese was round.
:::

## Only the neighbours

The word "near" in the reason is important. The club had one part of the path complete, on a sheet of its own: $x^3-3x$. Here $x$ counts hundreds of metres along the path, and the height is in metres. Its slope is $3x^2-3$, and that is zero at $x=-1$ and at $x=1$. The bend is $6x$. So at $-1$ the bend is $-6$, and there is a hill, two metres high. At $1$ the bend is $6$, and there is a hollow, two metres deep.

Oliver put his finger on the hollow and called it the lowest place of the path. Then he walked with the finger to the left, down the other side of the hill. At $x=-2$ the finger was two metres deep again, and at $x=-3$ it was eighteen metres deep.

![Figure 3. The path has a hill at minus 1 and a hollow at 1. The hollow is lower than its neighbours, but the path at the far left is lower still.](figs/03-en.svg)

The hollow is lower than its neighbours, and the test does not promise more. If one wants the lowest place of a whole stretch, one has to compare all its hollows, and the two ends as well.

## When the bend says nothing

The other three scraps were worse. The slope was $0$, and the bend was $0$ too.

| Scrap | Slope | Bend | Third number | Fourth number | One metre to the left | One metre to the right |
|---|---:|---:|---:|---:|---:|---:|
| C | 0 | 0 | 6 | 0 | −1 cm | +1 cm |
| D | 0 | 0 | 0 | 24 | +1 mm | +1 mm |
| E | 0 | 0 | 0 | −24 | −1 mm | −1 mm |

The copies are $x^3$, $x^4$ and $-x^4$. C is a shelf. D is a hollow and E is a hill, both so flat that one would see nothing with bare eyes. The bend is zero at all three, so from a bend of zero one learns nothing at all.

![Figure 4. The three spots with bend zero, drawn from five metres on the left to five metres on the right. C goes on in its direction, D is a hollow, E is a hill. At the ends C is 1.25 metres from the level line, D and E 62.5 centimetres.](figs/04-en.svg)

What decides now? Alice read on until a number came that was not zero. The first such number gives the first piece of the copy, and near the nail this piece is the strongest. The pieces behind it have more factors $x$, and $x$ is small there.

How near is near? Take $x^2-10x^3$. One metre to the right of the nail the first piece is ten centimetres and the second one takes all ten away again. Ten centimetres from the nail the first piece is one millimetre, and the second one is only a tenth of that. Another ten times nearer it is a hundredth. With other numbers behind the first piece it goes in the same way, only sooner or later. The mathematical secret at the end shows why this is true for the path itself and not only for its copy.

Now only the first piece counts, and it is a power of $x$ times a number. An even power does not care about the side: $(-0.1)^4$ is the same as $0.1^4$. So with an even power the path goes up on both sides, or down on both sides, and the sign of the number says which. An odd power has the sign of $x$. It goes up on one side and down on the other, and this is a shelf.

> **The rule of the first number.** At a level spot, look for the first number after the slope that is not zero. If it is the second, the fourth, the sixth and so on, the spot is a hollow for a plus and a hill for a minus. If it is the third, the fifth and so on, the spot is neither.

And if all numbers are zero, as many as one likes to read? This question comes back in the last tale of this chapter.

## How closely two lines keep together

C looks flatter than A, and D flatter than C. There is a name for this. Two curves have **contact of order $n$** at a point if there the heights agree, and the slopes, and so on up to the derivative $n$, and the next one does not agree. A curve and its tangent always agree in height and slope. So $x^2$ has contact of order $1$ with its level tangent, $x^3$ of order $2$ and $x^4$ of order $3$.

A tangent can cross its curve. The shelf C is below its tangent on the left and above it on the right. The next piece decides here. If the order of contact is even, as with $x^3$, the next power is odd, and the curve goes across. If the order is odd, it stays on one side, at least near the point.

Rails show what the order is good for. Put a straight track and the arc of a circle with a radius of $500$ metres together, so that height and slope agree. This is contact of order $1$, and to the eye the joint is perfect. But the bend jumps there from $0$ to $\frac1{500}$. The push to the side is the speed times the speed times the bend. With $20$ metres in a second this is $\frac{400}{500}=0.8$, and on the same scale the weight is $9.8$. So in one instant everybody gets a shove of about a twelfth of their own weight. For this reason a piece of track is laid between the two, on which the bend grows evenly from $0$ to $\frac1{500}$. If it is $100$ metres long, nobody spills any soup.

![Figure 5. The bend along the rails. Above: straight track and circle put together. Below: with a piece of track whose bend grows evenly.](figs/05-en.svg)

For lunch the copyist recommended A. D is a hollow too, but one millimetre is not much of a wall. The club sent its thanks. The cheese had stayed exactly where it was put. The bread, about which nobody had asked, had been round as well.

## The road so far

![Figure 6. The way of this tale. If the slope is zero, one reads on until a number speaks, and then there are three ends.](figs/06-en.svg)

::: {.verse}
**The First That Speaks**

| Go down the list of noughts until
|     A number shows its face.
| A hollow there, or else a hill,
|     If even is its place.
|
| But if the place is odd, beware:
|     One side goes up, one down.
| You put the cheese down safely there
|     And find it in the town.
:::

Oliver was still thinking about the one millimetre of D. In his opinion one could simply leave it out, because it was so small. The copyist looked at the floor under her desk, where two waste-paper baskets stood. When is a thing so small that one may throw it away?

## The mathematical secret

> **Second derivative test.** Let $f$ be differentiable near $c$, $f'(c)=0$, and let $f''(c)$ exist. If $f''(c)>0$, then $f$ has a local minimum at $c$. If $f''(c)<0$, then $f$ has a local maximum at $c$. If $f''(c)=0$, the test says nothing.
>
> **First number that is not zero.** Let $f'(c)=\dots=f^{(n-1)}(c)=0$, $f^{(n)}(c)\ne0$, and let $f^{(n)}$ be continuous near $c$. If $n$ is even, $c$ is a local minimum for $f^{(n)}(c)>0$ and a local maximum for $f^{(n)}(c)<0$. If $n$ is odd, $c$ is neither.
>
> **Contact.** $f$ and $g$ have contact of order $n$ at $a$ if $f^{(k)}(a)=g^{(k)}(a)$ for $k=0,\dots,n$ and $f^{(n+1)}(a)\ne g^{(n+1)}(a)$. If $f^{(n+1)}$ is continuous near $a$ and $n\ge1$ is the order of contact with the tangent, then near $a$ the curve crosses the tangent for even $n$ and stays on one side for odd $n$.

The second statement follows from the formula of Lagrange in the second tale. All pieces between are zero, so

$$f(x)-f(c)=\frac{f^{(n)}(p)}{n!}(x-c)^n$$

with some $p$ between $c$ and $x$. Near $c$ the number $f^{(n)}(p)$ has the sign of $f^{(n)}(c)$, because the derivative is continuous. The rest is the sign of the power. A point where the curve changes from bending down to bending up, or the other way round, is a point of inflection. If $f''(a)=0$ and $f'''(a)\ne0$, then $a$ is one.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Level is not enough | The cheese that reached the valley first | Look at the bend at each level spot |
| The sign of the bend | Falls, level, rises: a hollow | Tell the largest from the smallest |
| Local | The hollow at $1$ and the deep left end | Do not promise the lowest place of all |
| The first number that is not zero | The shelf C, the hollow D, the hill E | Go on when the bend is silent |
| Order of contact | Rails without a shove | Say how closely two curves keep together |

## Think about it

1. The path $x^4-2x^2$ is level at $-1$, $0$ and $1$. Which of the three spots would you take for the cheese?
2. The cosine has the height $1$ at $0$, with the level tangent $y=1$. What is the order of contact? Does the curve cross the tangent there?
3. Somebody says: "The bend is zero, so the curve is straight there." Which scrap shows that this is wrong?

::: {.answers}
**Answers.** 1. $-1$ or $1$. The bend is $12x^2-4$. At $\pm1$ it is $8$, so there are hollows. At $0$ it is $-4$, so there is a hill. 2. The slope agrees, but the bend is $-1$ and not $0$. So the order is $1$, which is odd, and the curve stays below its tangent. 3. Each of C, D and E. The bend is zero at the nail alone, and the path leaves its tangent on both sides.
:::

## History notes

**An answer of 763 pages.** The philosopher Berkeley had written that the new calculus rested on false reasoning. Colin Maclaurin thought that so able a person had perhaps only read too short an explanation, and wrote a fuller one. His *Treatise of Fluxions* appeared in 1742 in two volumes with $763$ pages. It contains important work on maxima and minima, and also the special case of the Taylor series with the nail at $0$. This case has his name today, although he himself named Taylor.

*Source: J. J. O'Connor and E. F. Robertson, "Colin Maclaurin", MacTutor.*

**Two thousand pebbles.** Is there a body without holes or dents, of one material throughout, that has only one place on which it rests steadily, and only one on which it can be balanced like a pencil on its tip? The mathematician Vladimir Arnold thought it possible. On a holiday on a Greek island Gábor Domokos and his wife turned over $2000$ pebbles and found none. Later he and Péter Várkonyi proved that there is such a body, and built one, the Gömböc. A tortoise with a high shell comes near to it, and it gets back on its feet by itself.

*Source: "The story of the Gömböc", Plus Magazine.*
