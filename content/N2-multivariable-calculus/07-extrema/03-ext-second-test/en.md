---
title: A Cap, a Bowl and a Saddle
form: 2
quote: "I have shaken hands with the summit. It wore a cap and did not take it off."
by: "A guest, on coming in out of the fog"
---

In fog a signpost is a stick that keeps its opinion to itself. One has to stand with one's nose against the board to read it, and by then one has usually walked into the post.

So the keeper of the Round Hut decided that the mountain should be read by hand. He set up four poles, one at each of the four places where the board lies level, and he carved four pieces of wood to go on top of them: a cap, a bowl and two saddles. Whoever came to a pole in the fog had only to reach up. A cap meant that every way leads down from here, a bowl that every way leads up, and a saddle that there are two ways of each kind.

Before he took the hammer, however, he wanted a reason. In the table of Alice each place had four neighbours, and since the evening with the soup he no longer trusted four directions. "I nail only once," he said.

![Figure 1. The four places with a level board and three of the shapes. Which one belongs on which pole?](figs/01-en.svg)

## How strongly the ground bends

Alice took out the table of the first tale again. This time she wrote down only how much the height changes, in metres, if one goes $100$ metres from the pole.

| Pole | East | West | North | South |
|---|---:|---:|---:|---:|
| $(1,1)$ | −3.1 | −2.9 | −3.1 | −2.9 |
| $(-1,-1)$ | 2.9 | 3.1 | 2.9 | 3.1 |
| $(1,-1)$ | −3.1 | −2.9 | 2.9 | 3.1 |
| $(-1,1)$ | 2.9 | 3.1 | −3.1 | −2.9 |

Look at the first pole and walk past it from west to east. On the $0.1$ kilometres before it the ground rises by $2.9$ metres, so its slope is about $29$ metres for each kilometre. On the $0.1$ kilometres after it the ground falls by $3.1$, and the slope is about $-31$. The first slope belongs to the middle of its piece, $0.05$ kilometres before the pole, and the second to a place $0.05$ kilometres behind it. So the slope changes by $-60$ on $0.1$ kilometres. For a whole kilometre that makes $-600$.

This number tells how fast the slope changes. It is the second derivative of Chapter 6, and here we call it the **bend**. A negative bend is a hill under the feet, a positive one is a dip. The slopes of the mountain were $300(1-x^2)$ to the east and $300(1-y^2)$ to the north, and from them one gets the bends at each point $(x,y)$ exactly: $-600x$ in the direction east, and $-600y$ in the direction north.

There is a third bend, the mixed one. It tells how fast the slope to the east changes while one walks to the north. On this mountain it is $0$ everywhere, because there is no $y$ in $300(1-x^2)$. We write $a$ for the bend to the east, $b$ for the mixed one and $c$ for the bend to the north.

| Pole | $a$ | $b$ | $c$ | $ac-b^2$ |
|---|---:|---:|---:|---:|
| $(1,1)$ | −600 | 0 | −600 | 360000 |
| $(-1,-1)$ | 600 | 0 | 600 | 360000 |
| $(1,-1)$ | −600 | 0 | 600 | −360000 |
| $(-1,1)$ | 600 | 0 | −600 | −360000 |

The last column is the number that sorted the soup bowls in the last tale. But $a$, $b$ and $c$ now mean something new. There they stood in the formula $ax^2+2bxy+cy^2$ of the bowl, and here they are bends. The bends of a bowl are twice as large: $x^2$ has the slope $2x$ and the bend $2$. All three are doubled, so $ac-b^2$ becomes $4$ times as large and keeps its sign.

On the mountain the bridge between the two is the bent board of Chapter 6. Near a level place, for a step of $u$ to the east and $v$ to the north, it has the height

$$\text{height of the place}+\tfrac12\bigl(au^2+2buv+cv^2\bigr).$$

Here the $\frac12$ takes the doubling back. So the bent board is a cap at $(1,1)$, a bowl at $(-1,-1)$ and a saddle at the other two. This time the answer holds for all directions.

![Figure 2. The ground up to half a kilometre from three of the poles, in space and as a round map. A minus stands where the ground is lower than at the pole, a plus where it is higher.](figs/02-en.svg)

## The square against the cube

"That is the board," said the keeper. "I have to nail on the ground." He was right. The bent board only follows the ground near the place, and there is a mistake between the two. Could the mistake push a cap up somewhere, so that it was no cap any more?

On this mountain one can look at the mistake itself. At the distance $u$ to the east of the summit one has to put $1+u$ into $p(t)=3t-t^3$:

$$3(1+u)-(1+3u+3u^2+u^3)=2-3u^2-u^3.$$

With $v$ to the north it is the same. Now let $r$ be the distance from the pole, so that $r^2=u^2+v^2$. Then the height is

$$h(1+u,1+v)=1600-300r^2-100(u^3+v^3).$$

The first two parts are the cap. The last part is the mistake. It pushes the ground upward where $u^3+v^3$ is negative, for example to the south and to the west. How strong can it be? Neither $u$ nor $v$ is longer than $r$, so the size of $u^3+v^3$, whatever its sign, is at most $r\cdot u^2+r\cdot v^2=r^3$. The mistake lifts the ground by no more than $100r^3$.

| Distance $r$ in km | 0.1 | 0.5 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|---:|
| The cap goes down by $300r^2$ | 3 | 75 | 300 | 1200 | 2700 |
| The mistake lifts by at most $100r^3$ | 0.1 | 12.5 | 100 | 800 | 2700 |

Near the pole the cube has no chance. If one halves the distance, the square is divided by $4$ and the cube by $8$. The nearer one comes, the safer is the lead of the cap, and only at $3$ kilometres can the mistake catch up with it. There it really does: the place $(1,-2)$ at the edge of the map is $3$ kilometres south of the summit and has $1600$ metres too.

![Figure 3. The heights around the pole (1, 1). The orange curve is the cap alone. The ground can lie anywhere in the blue band, and the band stays below 0 as long as the distance is less than 3 kilometres.](figs/03-en.svg)

For other mountains the numbers are different, and the reason is the same. A cap goes down in every direction by at least $mr^2$, with a fixed number $m>0$. We found such an $m$ in the last tale, as the lowest point of a curve. Chapter 6 showed for functions with continuous second derivatives that the mistake becomes small even when it is compared with $r^2$. So near enough to the pole it is smaller than $\frac12mr^2$. There the cap takes away at least $mr^2$, the mistake gives back less than half of it, and the ground stays below the pole. For a bowl one turns the picture over.

For a saddle one needs only two directions. At $(1,-1)$ the board goes down to the east by $300u^2$ and up to the north by $300v^2$. In each of these directions the mistake loses against the square, just as before. So close to the pole there is lower ground and higher ground, and the place is neither a top nor a hollow.

::: {.verse}
**Four Poles in the Fog**

| Put out your hand when fog is near
|     And feel what wood is there.
| A cap: no step goes up from here,
|     So sit and breathe the air.
|
| A bowl: you need not fear to fall,
|     All ways go up from you.
| A saddle: that is best of all,
|     For it will let you through.
:::

## The meadow without bends

The keeper nailed. Then he remembered the meadow behind the hut. Its ground goes up and down by a few metres only, but guests get lost there on the way to the washhouse. If one measures $x$ and $y$ in hundreds of metres from the garden gate, its height in metres is

$$g(x,y)=x^3+y^3-3xy.$$

The slopes are $3x^2-3y$ to the east and $3y^2-3x$ to the north. Both are $0$ if $y=x^2$ and $x=y^2$. Then $x=x^4$, which leaves $x=0$ or $x=1$, and there are two level places, $(0,0)$ at the gate and $(1,1)$.

The bends are $a=6x$ and $c=6y$. Oliver went to the gate and reported that both were $0$. In his opinion such a place deserved a flat disc, and he began to saw one. But he had left out the mixed bend. In the slope $3x^2-3y$ there is a $y$, and with each step to the north it sinks: $b=-3$. So at the gate $ac-b^2=0-9=-9$, and that is a saddle.

![Figure 4. The meadow. On the black lines the height is 0. They cross at the gate, and around the other place the lines close to a ring.](figs/04-en.svg)

To see it one has to leave the directions of the axes. To the northeast, with $x=y=t$, the height is $2t^3-3t^2$, and for small $t$ this is negative on both sides. To the southeast, with $x=t$ and $y=-t$, it is $3t^2$ and positive on both sides. A ground can be bent although it is bent neither to the east nor to the north.

![Figure 5. Three walks through the gate of the meadow. Two of them show the saddle, and the walk to the east does not.](figs/05-en.svg)

At $(1,1)$ the bends are $a=6$, $b=-3$, $c=6$, and $ac-b^2=36-9=27$ is positive. So $a$ decides, and it is a bowl. The height there is $1+1-3=-1$: a hollow, one metre deep, in which the mule has always found his puddle.

The mixed bend can also spoil a place that looks safe. The second soup bowl, $x^2+3xy+y^2$, has the bends $2$ and $2$ to the east and to the north, and both are positive. Its mixed bend is $3$, and $ac-b^2=4-9=-5$. (In the last tale the numbers of this bowl were $1$, $\frac32$, $1$, and we got $-\frac54$, which is a quarter of it.)

## The road so far

![Figure 6. From three bends to one number, and from its sign to the shape.](figs/06-en.svg)

In the afternoon the fog came back, and the work was put to the test. Professor Abel had lost his hat on the way up. At the summit he stretched out his hand and found a cap on a pole, exactly his size, and he came home with it on his head, touched by so much kindness. The next guest reached up in the fog and found the end of a pole with nothing on it. He did not know whether to go up, down or through, and he stood there until supper.

The test, too, has a pole with nothing on it. For $ac-b^2>0$ there is a cap or a bowl, for $ac-b^2<0$ a saddle. What kind of place is it if $ac-b^2$ is $0$?

## The mathematical secret

> **Second derivative test:** let all second partial derivatives of $f$ be continuous near $\mathbf a$, and let $\nabla f(\mathbf a)=\mathbf 0$. Let $H$ be the matrix of the second partial derivatives at $\mathbf a$.
>
> If $H$ is positive definite, $f$ has a strict local minimum at $\mathbf a$. If $H$ is negative definite, it has a strict local maximum. If $H$ is indefinite, it has neither.
>
> **With two unknowns:** let $a$ and $c$ be the bends in the directions $x$ and $y$, $b$ the mixed one, and $D=ac-b^2$. If $D>0$ and $a>0$, there is a minimum. If $D>0$ and $a<0$, there is a maximum. If $D<0$, there is neither.
>
> **No answer:** if $D=0$, the test says nothing.

The bold $\mathbf a$ is the point, and the plain $a$ is a number in the matrix. $H$ is called the Hessian matrix. In two unknowns its rows are $a,b$ and $b,c$, and $D$ is its determinant. "Strict" means that all other places nearby are truly higher, or truly lower. The test never says how large "near" is, and it speaks only about places where the slopes are $0$. At the hut, for example, the slopes are $300$, and no bend can make a top of it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The three bends | Slopes before and after the pole | Describe how the ground curves |
| The bent board | Cap, bowl, saddle | Replace the ground near a level place |
| Square against cube | The blue band | Know why the small mistake may be forgotten |
| $D=ac-b^2$ | The wood on the pole | Decide with one sign |
| The mixed bend | The gate of the meadow | See a saddle that east and north do not show |
| $D=0$ | A pole without wood | Know when to look further |

## Think about it

1. At a level place the bends are $a=-2$, $c=-4$, and the mixed bend is $b=1$. What kind of place is it?
2. Can $a$ and $c$ have different signs if $D>0$?
3. Find the level places of $f(x,y)=x^2-2x+y^3-3y$ and say what each one is.

::: {.answers}
**Answers.** 1. $D=8-1=7$ is positive and $a$ is negative, so it is a top. 2. No. If the signs are different, $ac$ is negative, and $ac-b^2$ is smaller still. 3. The slopes are $2x-2$ and $3y^2-3$, so $x=1$ and $y=1$ or $y=-1$. The bends are $a=2$, $b=0$, $c=6y$. At $(1,1)$ we get $D=12$ and a hollow with $f=-3$. At $(1,-1)$ we get $D=-12$ and a saddle.
:::

## History notes

**One at a time can be faulty.** In 1759 Joseph-Louis Lagrange, then 23 years old, printed a paper on largest and smallest values in the first volume of a new journal in Turin. He warned against looking at the unknowns only one at a time. This way, he wrote, can often be very faulty. For two unknowns he gave the condition: it is not enough that the numbers in front of both squares have the same sign, because their product must also be larger than the square of the mixed number. For three unknowns he gave a rule too.

*Source: J. L. Lagrange, "Recherches sur la méthode de maximis et minimis", Miscellanea Taurinensia 1, 1759, translated by Ian Bruce, 17centurymaths.com.*
