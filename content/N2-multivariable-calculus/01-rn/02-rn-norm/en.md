---
title: The Hut in Between
form: 2
quote: "SHORT CUT. Hot soup. Kindly do not bring string."
by: "Notice on an inn with runners"
---

There is an inn in these mountains that stands on runners like a sledge, and its name is The Short Cut. The landlord had the sign painted first and looked for the right place afterwards. For eleven years he has been pulling the inn over the slope, because he wants to put it where the way through his dining room is shorter than the way past it.

Sevlumma, the mapmaker of the mountains, had walked out to this inn many times, drawn it, and rubbed it out again. So she sent Alice and Oliver to ask the landlord where he meant to stay. He would stay, he said, as soon as the sign was true.

This autumn he was trying the road from the well to the customs hut. Is there a place beside this road for which the sign is true? And if there is none, how can one know it without pulling an inn to every place in the mountains?

## The length of a walk

First one must know how long the road itself is. On Sevlumma's map the well is at $(1,2)$ and the customs hut at $(4,6)$. The first number counts the squares to the east, the second those to the north, and a square is a hundred metres wide. There minus here gives the walk $(3,4)$: three east, four north.

Oliver said that this made seven. It does for somebody who goes east first and north afterwards. But a string from one end to the other cuts the corner. East and north stand at a right angle, and so Pythagoras knows the length: $\sqrt{3^2+4^2}=\sqrt{25}=5$.

On a slope there is a third number. The walk from the pine to the quarry is $(-1,-2,1)$. On the flat map it is $\sqrt{1+4}=\sqrt5$ long. Then it goes up by $1$, again at a right angle, and Pythagoras is used a second time: $\sqrt{5+1}=\sqrt6$. Each new number has brought one more square under the root.

![Figure 1. Pythagoras once for two numbers, and twice for three. With four numbers only the sum is left.](figs/01-en.svg)

| The walk | The squares | The length |
|---|---|---:|
| From the well to the customs hut, $(3,4)$ | $9+16=25$ | $5$ |
| From the pine to the quarry, $(-1,-2,1)$ | $1+4+1=6$ | about $2.449$ |
| The loads of four mules, from Monday to Tuesday, $(1,-2,0,2)$ | $1+4+0+4=9$ | $3$ |

In the last row nobody can draw a triangle. Four mules carried one sack more, two fewer, the same, and two more, and this change is a walk with four numbers. We simply go on in the same way, and *call* the result its length. For any list $\mathbf x$ this length is written $\lVert\mathbf x\rVert$ and is called the **norm** of $\mathbf x$. Here the word simply means a length.

Squares have no minus sign, so the way back is as long as the way there. A walk that is stretched by $2$ is twice as long. And only the walk $(0,0,\dots,0)$, on which one stays where one is, has the length $0$. So far the number has the manners of a length. But there is one more thing that one expects of a length, and the landlord had been fighting against it for eleven years.

## Three places for one inn

The guest who eats at the inn goes from the well to the inn and from the inn to the customs hut. Alice calculated both parts for three places.

| The inn at | To the inn | From the inn | Together |
|---|---|---|---:|
| $(4,2)$ | $(3,0)$, length $3$ | $(0,4)$, length $4$ | $7$ |
| $(2,5)$ | $(1,3)$, length $\sqrt{10}\approx3.162$ | $(2,1)$, length $\sqrt5\approx2.236$ | about $5.398$ |
| $(2.5,4)$ | $(1.5,2)$, length $2.5$ | $(1.5,2)$, length $2.5$ | $5$ |

![Figure 2. The straight road and the ways through the inn at three places. The third inn stands on the road.](figs/02-en.svg)

At the third place the inn stood exactly on the straight road. The way through the dining room was not shorter, but it was not longer either. The landlord was so moved that he served the soup without charge.

::: {.verse}
**The Short Cut**

| The Short Cut Inn has runners on,
|     It goes from hill to hill.
| Eleven years they've pulled it on,
|     And they are pulling still.
|
| They tried it near the eastern edge,
|     They tried it in the west.
| The string that ran from end to end
|     Was shorter than the best.
|
| One day they stood it on the road,
|     Exactly in between.
| No shorter! But, for once, no worse:
|     The proudest day they'd seen.
:::

Three places are not all places. Perhaps the right one is behind the next hill. To be sure for all of them at once, we need a reason.

## Two shadows on the road

Take the inn at $(2,5)$, and think of the two parts of the way as two poles that lie on the snow. In the evening the sun stands low, and its light runs along the snow. Let it come from the side, square to the straight road. The poles lie in its way, and so each of them throws a shadow on the road. The first shadow begins at the well. It ends where the second begins, and the second ends at the customs hut. So the two shadows together are as long as the road. They are $3$ and $2$, and the road is $5$.

![Figure 3. The map, turned so that the road lies level. The light runs along the snow, square to the road. The first pole is about 3.162 long and its shadow is 3. The second is about 2.236 long and its shadow is 2. At the inn the poles make a corner of 135°, and a guest who comes along the first pole has to turn by 45°.](figs/03-en.svg)

In this light a shadow is never longer than its pole. The pole, its shadow and the piece between them make a triangle with a right angle, and Pythagoras says: pole squared is shadow squared plus piece squared. For the first pole this is $10=9+1$, and for the second $5=4+1$. The piece can be $0$, but its square cannot be less than $0$.

So the two poles together are at least as long as the two shadows, and the two shadows cover the road. The way through the inn is never shorter, wherever the inn may stand. If it stands behind the well, say at $(0.4,1.2)$, the first shadow runs backwards and is counted as $-1$. The second one is $6$, and $-1+6$ is $5$ again, but the guest walks $1+6=7$.

When is the way not longer either? Each pole must lie in its own shadow, and no shadow may run backwards. Then the inn stands on the road, between the two ends. This was the proudest day of the poem, and a better one is not possible.

## The shadow without the light

Nobody can shine a light on the loads of four mules. But the length of a shadow can be calculated. Multiply east by east and north by north, and add. This number is the **dot product**, and it is written with a dot. (In this library it was met before in volume A1, *The Land of Arrows*, Chapter 1.) Then divide by the length of the road:

$$\frac{(1,3)\cdot(3,4)}{5}=\frac{3+12}{5}=3,\qquad\frac{(2,1)\cdot(3,4)}{5}=\frac{6+4}{5}=2$$

Why does this give the shadow? Square the numbers of a sum $\mathbf x+\mathbf y$. If $x$ and $y$ are the two numbers that stand in one place, then $x^2+2xy+y^2$ comes out there. Add up all places:

$$\lVert\mathbf x+\mathbf y\rVert^2=\lVert\mathbf x\rVert^2+2\,\mathbf x\cdot\mathbf y+\lVert\mathbf y\rVert^2.$$

At a right angle Pythagoras wants the middle part to be gone. Therefore **two walks stand at a right angle exactly when their dot product is $0$.** Now test the first shadow. It is $3$ of the $5$ squares of the road, so it is the walk $\frac35(3,4)=(1.8,2.4)$. From its end to the tip of the pole it is $(1,3)-(1.8,2.4)=(-0.8,0.6)$, and the dot product of this piece with the road is $-2.4+2.4=0$. The piece stands square to the road, as the light does.

![Figure 4. The first pole is its shadow plus a piece that stands square to the road. The pole is drawn here from $(0,0)$, as a walk may be.](figs/04-en.svg)

The same sum works for any two lists $\mathbf x$ and $\mathbf y$, if $\mathbf y$ is not $\mathbf 0$. The shadow of $\mathbf x$ is the walk $t\,\mathbf y$ with $t=\mathbf x\cdot\mathbf y/\lVert\mathbf y\rVert^2$. For the first pole the dot product was $15$, the road squared is $25$, and $15/25=\frac35$. The piece that is left is $\mathbf r=\mathbf x-t\,\mathbf y$. Its dot product with $\mathbf y$ is $\mathbf x\cdot\mathbf y-t\,\lVert\mathbf y\rVert^2=0$, and so it is $0$ with the shadow $t\,\mathbf y$ too. Now put the shadow and the piece into the formula above. The middle part is gone, and what remains is pole squared, shadow squared and piece squared:

$$\lVert\mathbf x\rVert^2=\lVert t\,\mathbf y\rVert^2+\lVert\mathbf r\rVert^2.$$

So for lists too the shadow is not longer than the pole. The shadow has the length $\lvert\mathbf x\cdot\mathbf y\rvert/\lVert\mathbf y\rVert$. (The bars take away the minus sign, which appears when the shadow runs backwards.) Multiply by $\lVert\mathbf y\rVert$, and you have

$$\lvert\mathbf x\cdot\mathbf y\rvert\le\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert.$$

It is the **Cauchy-Schwarz inequality**. We have used sums only and no picture, so it holds for four mules and for a thousand. Both sides are equal only when the piece is $\mathbf 0$, and then one list is a multiple of the other.

With it the landlord's sorrow spreads to all lists: no list knows a short cut. In the formula with the middle part, $2\,\mathbf x\cdot\mathbf y$ is at most $2\lVert\mathbf x\rVert\lVert\mathbf y\rVert$. So the left side is at most $(\lVert\mathbf x\rVert+\lVert\mathbf y\rVert)^2$, and $\lVert\mathbf x+\mathbf y\rVert\le\lVert\mathbf x\rVert+\lVert\mathbf y\rVert$. This is the **triangle inequality**, and now the norm has earned the name of a length.

## What the dot product also knows

A pole of length $1$ that is turned away from the road has a shorter and shorter shadow. The length of this shadow, with its sign, is the cosine of the angle.

![Figure 5. One pole of length 1 at four angles, and its shadow on the road.](figs/05-en.svg)

For longer poles one divides by both lengths. The two parts of the way through the inn, $(1,3)$ and $(2,1)$, have the dot product $5$, and the lengths multiply to $\sqrt{10}\cdot\sqrt5=\sqrt{50}\approx7.071$. The cosine is $5/7.071\approx0.707$, and the angle is 45°. But in Figure 3 the corner at the inn is blunt! It has 135°. The angle of two walks is measured when both arrows begin at the same place. At the inn the first pole ends where the second begins, and there the 45° are the turn that the guest has to make.

By Cauchy-Schwarz the quotient lies between $-1$ and $1$ for any two lists that are not $\mathbf 0$. So changes of loads have an angle too. "One sack more for everybody", $(1,1,1,1)$, and "two mules give a sack each to the other two", $(1,1,-1,-1)$, have the dot product $1+1-1-1=0$. They stand at a right angle.

The inequality is also a promise. Suppose you hear only that the change of the four loads has the length $3$. How much can the total have changed? The total is the dot product with $(1,1,1,1)$, and this list has the length $\sqrt4=2$. So the answer is at most $2\cdot3=6$ sacks, and $6$ is reached when each mule gets $1.5$ sacks more.

![Figure 6. Three changes of length 3, and what they do to the total.](figs/06-en.svg)

The **distance** of two places is the length of the walk between them. Three rules hold for it in every $\mathbb R^n$, the collection of all lists with $n$ numbers.

| Rule of distance | At the inn |
|---|---|
| It is never below $0$, and it is $0$ only from a place to itself | Who stays at the table saves his shoes |
| There and back are equal | The guest walks home on the same string |
| By way of a third place it is never shorter | The sign is not true |

One more thing will be useful later. The square of each single number stands in the sum under the root. So no number of a walk is larger than its length, and two places that are near each other are near in each of their numbers.

## The road so far

![Figure 7. From the squares to the promise. The shadow is the step that does not need a drawing.](figs/07-en.svg)

The landlord took the sign down, and under the name he painted a second line: *Not longer, on good days.* On the back of the old bill Professor Abel wrote:

::: {.verse}
**The Shadow and the Pole**

| When light falls square, no pole can throw
|     A shadow past its size.
| So put your inn in front, behind,
|     Or where the eagle flies:
|
| The shadows of the two ways there
|     Will cover all the road,
| And no one walks a shorter sum,
|     With or without a load.
|
| A list of four, a list of ten,
|     No string will ever reach.
| But add the squares and take the root:
|     One rule will do for each.
:::

So now Sevlumma could write a $5$ beside the road. Outside the customs hut stood the mule that had brought the landlord's onions from the well that morning. It had walked between walls, now east and now north, and it had counted seven. Who says that it is five?

## The mathematical secret

> **Norm** (Euclidean norm, length) of a list $\mathbf x$ in $\mathbb R^n$: $\lVert\mathbf x\rVert=\sqrt{\mathbf x\cdot\mathbf x}=\sqrt{x_1^2+\dots+x_n^2}$. It is $0$ only for $\mathbf x=\mathbf 0$, and $\lVert c\,\mathbf x\rVert=\lvert c\rvert\,\lVert\mathbf x\rVert$ for each number $c$.
>
> **Cauchy-Schwarz inequality:** $\lvert\mathbf x\cdot\mathbf y\rvert\le\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert$. Equality holds exactly when one of the lists is a multiple of the other.
>
> **Angle:** for $\mathbf x,\mathbf y\ne\mathbf 0$ the angle $\alpha$ from 0° to 180° has $\cos\alpha=\dfrac{\mathbf x\cdot\mathbf y}{\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert}$. It is a right angle exactly when $\mathbf x\cdot\mathbf y=0$.
>
> **Triangle inequality:** $\lVert\mathbf x+\mathbf y\rVert\le\lVert\mathbf x\rVert+\lVert\mathbf y\rVert$.
>
> **Distance** of the points $\mathbf p$ and $\mathbf q$: $d(\mathbf p,\mathbf q)=\lVert\mathbf q-\mathbf p\rVert$. Always $d(\mathbf p,\mathbf q)\ge0$, with $0$ only for $\mathbf p=\mathbf q$, and $d(\mathbf p,\mathbf q)=d(\mathbf q,\mathbf p)$, and $d(\mathbf p,\mathbf q)\le d(\mathbf p,\mathbf r)+d(\mathbf r,\mathbf q)$ for each third point $\mathbf r$.

The single bars in $\lvert c\rvert$ take the minus sign away from a number, and the double bars measure a list. With one number only, both are the same. The letter $\alpha$, a Greek a, is called alpha. Two places are written $\mathbf p$ and $\mathbf q$, and the $\mathbf r$ of the last rule is the inn.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Norm | One more square for each new number | Measure a walk, also one that nobody can draw |
| Dot product $0$ | The light falls square to the road | Test for a right angle by a sum |
| Shadow | $3$ and $2$ on a road of $5$ | See why a detour is not shorter |
| Cauchy-Schwarz inequality | No shadow is longer than its pole | Promise how large a dot product can be |
| Angle | Four poles and four shadows | Compare the directions of two lists |
| Distance | The inn on runners | Say how far it is between two places |

## Think about it

1. How long is the walk $(1,2,2,4)$? Is the walk $(-2,3,6)$ longer?
2. Compare both sides of the Cauchy-Schwarz inequality for $(1,2)$ and $(4,8)$, and then for $(1,2)$ and $(4,-2)$. What do the two results say about the walks?
3. The landlord hears of a road that is $5$ long and of a place from which it is $2$ to one end and $2$ to the other. Should he go there?

::: {.answers}
**Answers.** 1. $1+4+4+16=25$, so its length is $5$. The other is longer: $4+9+36=49$, and its length is $7$. 2. First $4+16=20$, and $\sqrt5\cdot\sqrt{80}=\sqrt{400}=20$ too. Both sides are equal, because the second walk is $4$ times the first. Then $4-4=0$, and the right side is $\sqrt5\cdot\sqrt{20}=10$. The walks stand at a right angle. 3. He should stay at home. By the triangle inequality the two parts are together at least $5$, and $2+2$ is $4$. There is no such place.
:::

## History notes

**Twenty-five years before Schwarz.** The inequality of this tale has the names of two men, and a third one is often left out. Augustin-Louis Cauchy proved it in 1821 for lists of numbers, as we have used it. Viktor Bunyakovsky was born in 1804 in Bar, now in Ukraine. He became a doctor in Paris in 1825, after working under Cauchy, and went back to Russia. In 1859 he printed the inequality for integrals, that is, for areas under curves. Hermann Amandus Schwarz printed it for integrals in 1884, and did not mention Bunyakovsky. In some countries the inequality has the names of all three.

*Source: J. J. O'Connor and E. F. Robertson, "Viktor Yakovlevich Bunyakovsky", MacTutor History of Mathematics; "Cauchy Schwarz inequality" and "Bunyakovskii inequality", Encyclopedia of Mathematics.*
