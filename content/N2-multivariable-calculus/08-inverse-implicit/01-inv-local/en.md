---
title: Two Rocks, One Point
form: 2
quote: "I have never been lost. I have only been, now and then, in another place with the same description."
by: "A signpost that fell off the cart"
---

Sevlumma the mapmaker had lost her hat, and she knew exactly where it was. It lay on the rock with the numbers $0.75$ and $1$.

There are many rocks on the moor above the hut, and in the middle of them stands an iron pole. One summer Sevlumma walked from the pole to each rock and counted, in hundreds of paces, how far it lies to the east and how far to the north. She did not chalk these two counts on the rock, because then anybody could have found it. On a rock $x$ to the east and $y$ to the north she chalked the numbers $x^2-y^2$ and $2xy$, and felt that her work was safe.

Now there was mist on the moor, and the hat was needed. Alice went out to the east of the pole and Oliver to the west, and each of them bent down at rock after rock to read the chalk. After a quarter of an hour two voices shouted "Here!" at the same moment. Alice stood at a rock with $0.75$ and $1$, and the hat was on it. Oliver also stood at a rock with $0.75$ and $1$, and on it sat a snail. Who had made the mistake: Sevlumma, the mist, or the numbers?

## The same chalk twice

Professor Abel had stayed at the pole, so that there was a middle to come back to. Both walked to him and counted. Alice's rock lies $1$ to the east and $\frac12$ to the north. Oliver's lies just as far to the west and to the south, and for west and south one writes a minus sign. Then they did Sevlumma's sum for both rocks.

| Rock | East, north | $x^2-y^2$ | $2xy$ |
|---|---|---|---|
| Alice's | $(1,\frac12)$ | $1-\frac14=\frac34$ | $2\cdot1\cdot\frac12=1$ |
| Oliver's | $(-1,-\frac12)$ | $1-\frac14=\frac34$ | $2\cdot(-1)\cdot(-\frac12)=1$ |

Nobody had made a mistake. A square does not keep a minus sign, and in a product two of them cancel. So each place shares its numbers with the place opposite, on the other side of the pole and just as far from it. We call two such places twins.

![Figure 1. The moor from above. Each rock has its two numbers. Look for pairs: the pole is in the middle of each pair.](figs/01-en.svg)

Can a third rock have the same numbers? Square both numbers and add them. The middle terms give $-2x^2y^2+4x^2y^2$, and so

$$(x^2-y^2)^2+(2xy)^2=(x^2+y^2)^2.$$

For our rock the left side is $\frac9{16}+1=\frac{25}{16}$, so $x^2+y^2=\frac54$. We also know $x^2-y^2=\frac34$. Add the two lines and take half, subtract them and take half: $x^2=1$ and $y^2=\frac14$. Since $2xy$ is positive, $x$ and $y$ have the same sign, and only two rocks are left. This sum works for each pair of numbers. So every pair belongs to some place, and that place has one twin and no second one. Only the pole is its own twin.

::: {.verse}
**The Finder of the Snail**

| I read the chalk upon the stone,
| both numbers, left and right.
| There was no hat. There sat alone
| a snail, and looked polite.
|
| The sum was right in every part.
| But then I looked around:
| two rocks can lie a moor apart
| and share their chalk, I found.
:::

## As far as one sees in the mist

"Then the chalk is good for nothing," said Oliver, who had carried the snail back to its rock.

Alice went to her rock again and looked at the ground around it. In the mist she saw about ten paces in each direction, which is $0.1$ in Sevlumma's measure. At the edge of what she saw, the numbers were these:

| Place | First number | Second number |
|---|---|---|
| here, $(1,\ 0.5)$ | $0.75$ | $1$ |
| ten paces east, $(1.1,\ 0.5)$ | $0.96$ | $1.1$ |
| ten paces north, $(1,\ 0.6)$ | $0.64$ | $1.2$ |
| ten paces west, $(0.9,\ 0.5)$ | $0.56$ | $0.9$ |
| ten paces south, $(1,\ 0.4)$ | $0.84$ | $0.8$ |

No pair comes twice, and this is not luck. Draw a circle round Alice's rock that does not reach the pole. If two twins were inside, then the straight line between them would be inside too, and with it the pole, which is the middle of this line. But the pole is outside. So within this circle no two places share their numbers. From Alice's rock to the pole it is $\sqrt{5/4}\approx1.118$, or about $112$ paces, and so large the circle may be.

Therefore the chalk is good for something. Somebody shouts two numbers, a little different from $0.75$ and $1$, and we know that he is near Alice's rock. Then there is only one place where he can be. This way back from the numbers to the place, which holds only round one rock, is called a **local inverse**. Round Oliver's rock there is another local inverse. It answers the same numbers with the place opposite.

![Figure 2. On the left are places, on the right their two numbers as a point. The square V round Alice's rock and the square −V round Oliver's both go to the same bent patch W. From W one way back leads to V, and another one to −V.](figs/02-en.svg)

Ships have the same trouble. A captain who knows her distance from two lighthouses draws two circles on the chart, and they cross at two points, one on each side of the line through the lighthouses. She takes the point near which she was a short time ago.

## Four slopes at one rock

With these numbers we could calculate the twins. With other numbers that may be too hard. What can one find out at the rock itself, without a walk over the whole moor?

Take small steps. At the place $(x,y)$ the first number $x^2-y^2$ has the slope $2x$ to the east and $-2y$ to the north. The second number $2xy$ has the slopes $2y$ and $2x$. At Alice's rock, where $x=1$ and $y=\frac12$, these are four numbers, and we write them in a table. Each row belongs to one of the chalked numbers, the left column to the east, the right one to the north:

$$A=\begin{pmatrix}2&-1\\1&2\end{pmatrix}.$$

This is the Jacobian matrix of Chapter 4, here, at this rock. Go a small step, $h$ to the east and $k$ to the north. Then the two numbers change by about $2h-k$ and $h+2k$. For ten paces to the east the table says $0.2$ and $0.1$, and the true changes are $0.21$ and $0.1$.

Is there a small step that changes neither number? Then $k=2h$ from the first row, and the second row becomes $5h=0$. So $h$ and $k$ are both $0$, and it was no step at all. One can even turn the table round. If the numbers are to change by $p$ and $q$, then one goes

$$h=\tfrac15(2p+q),\qquad k=\tfrac15(-p+2q).$$

The $5$ is the determinant $2\cdot2-(-1)\cdot1$, and one may divide by it because it is not $0$.

![Figure 3. A square of ten paces by ten paces at Alice's rock, and what becomes of it. The thin slanted square is what the table of slopes says. The blue patch is the truth. The patch has about five times the area of the square.](figs/03-en.svg)

If the numbers on the moor were $2x-y$ and $x+2y$ everywhere, then the table would be the same at each rock, and this way back would hold on the whole moor. With bent rules it is only a rule for small steps, and it belongs to one place.

The determinant can also forbid something. Suppose that there is a way back near a rock, and that this way back has slopes too, in a table $B$. Go from the place to the numbers and back again. After this nothing has changed. By the chain rule of Chapter 5 the two tables are multiplied when one thing is done after the other, so $BA=I$, and for the determinants $\det B\cdot\det A=1$. Then $\det A$ cannot be $0$. Where the determinant is $0$, there is no way back with slopes.

And where it is not $0$, is there always one? Yes, if the slopes change continuously from place to place. This is the hard half, and here we take it on trust. The third tale of this chapter shows the reason.

## Nothing wrong anywhere

At any place of the moor the table has the rows $(2x,-2y)$ and $(2y,2x)$, and the determinant is $4(x^2+y^2)$. It is $0$ only at the pole. So at each rock all is well, and one would like to conclude that no numbers come twice. But we have met the snail.

Walk round the pole on a circle of radius $1$, against the clock, and read the numbers on the way:

| Part of the round | Place | The two numbers |
|---|---|---|
| start | $(1,0)$ | $(1,0)$ |
| one eighth | $(0.71,0.71)$ | $(0,1)$ |
| one quarter | $(0,1)$ | $(-1,0)$ |
| three eighths | $(-0.71,0.71)$ | $(0,-1)$ |
| one half | $(-1,0)$ | $(1,0)$ |

![Figure 4. Left: half a round on the moor, in five places. Right: the numbers of these places. They have already gone round once.](figs/04-en.svg)

Half a round of the walker is a whole round of the numbers. They run on at each place, they never stop, and still they come back to where they were. No look at a single rock can discover this, because at no single rock is anything wrong.

On a road that goes only forwards and backwards this cannot happen. If the slope of a function of one number is continuous and never $0$, then it cannot change its sign, because on the way it would have to pass $0$. So the function only climbs or only falls, and no value comes twice. On a moor one can walk round the pole.

## A fold, and a level moment

At the pole the determinant is $0$, and each circle round it, however small, contains twins. This can happen along a whole line too. Fold a sheet of paper so that the left half lies on the right half. In numbers, let the place $(x,y)$ go to $(x^2,y)$. Then $(0.1,y)$ and $(-0.1,y)$ both land on $(0.01,y)$. The determinant is $2x$. At each place to the right or to the left of the fold there is a local inverse. On the fold itself, where $x=0$, twins are as near as one likes.

![Figure 5. Left: the sheet before. Right: after the fold. The two orange lines lie on each other, and so do the two blue ones. Only the line of the fold is alone.](figs/05-en.svg)

But determinant $0$ does not always mean twins. Let $(x,y)$ go to $(x^3,y)$. Two different numbers never have the same cube, so there is a way back, the cube root. The determinant is $3x^2$, and for $x=0$ it is $0$. What is wrong there?

| From the cube | back to $x$ | How many times as far |
|---|---|---|
| $0.001$ | $0.1$ | $100$ |
| $0.000001$ | $0.01$ | $10\,000$ |

The smaller the step, the steeper the way back, without an end. At $0$ it has no slope, just as the chain rule said.

![Figure 6. Left: the cube is level for a moment at 0. Right: the way back stands upright at 0.](figs/06-en.svg)

## The road so far

![Figure 7. What the four slopes at one place say, and what they do not say.](figs/07-en.svg)

::: {.verse}
**Four Slopes**

| Four slopes are written at your feet.
| They know this rock, this bit of ground.
| They cannot say if you will meet
| the same two numbers, half way round.
|
| They make a five: then numbers near
| lead back to one near place in all.
| They make a nought: then twins are here,
| or the way back climbs like a wall.
:::

In the hut Sevlumma hung the hat on a nail. Then she spread a map of the whole country on the floor and crawled over it in her socks, because she wanted to write "snail" beside Oliver's rock. On this map the hut is a small black square. Alice stood in the hut and looked down at the map, on which was the hut, in which she stood. If the map lies on the land that it shows, does some point of the paper lie exactly on its own place? And if somebody throws the map down crooked, is there still such a point?

## The mathematical secret

> **Local inverse:** let $\mathbf f$ be a map from an open set of $\mathbb R^n$ to $\mathbb R^n$ with continuous partial derivatives, and $\mathbf a$ a point of this set. $\mathbf f$ is a **local diffeomorphism** at $\mathbf a$ if there are open sets $V$ with $\mathbf a\in V$ and $W$ with $\mathbf f(\mathbf a)\in W$, such that $\mathbf f$ maps $V$ one to one onto $W$ and the way back $\mathbf g\colon W\to V$ has continuous partial derivatives too.
>
> **Necessary condition:** then $\det D\mathbf f(\mathbf a)\ne0$, and $D\mathbf g(\mathbf f(\mathbf a))=D\mathbf f(\mathbf a)^{-1}$.
>
> **Only near:** for $n\ge2$ a determinant that is not $0$ at any point does not make $\mathbf f$ one to one on the whole set.
>
> **The linear case:** $\mathbf x\mapsto A\mathbf x$ has a way back on all of $\mathbb R^n$ exactly when $\det A\ne0$.

An open set is one in which each point has a small disc or ball round it that still belongs to the set. $D\mathbf f(\mathbf a)$ is the table of slopes at the point $\mathbf a$. On the moor $\mathbf f(x,y)=(x^2-y^2,\ 2xy)$, the point $\mathbf a$ is Alice's rock, and $V$ and $W$ are the patches of Figure 2. "One to one" means that no two points of $V$ have the same values, and "onto $W$" that each point of $W$ is used.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Twins | A hat and a snail, with the pole between them | To see that values can forget the place |
| Local inverse | The circle round one rock that does not reach the pole | To go back from values to a place, if one knows roughly where one is |
| Determinant not $0$ | A small square that stays a patch with an area | To test one place |
| Not $0$ anywhere | Half a round that is a whole round | Not to conclude from near to far |
| Determinant $0$ | The fold, and the root that stands upright | To know that no way back has slopes here |

## Think about it

1. Sevlumma chalks $x+y$ and $xy$ on other rocks. Which rock has the same numbers as $(1,2)$? At which places is the determinant $0$?
2. At one place the table of slopes has the rows $(1,2)$ and $(3,4)$, and there is a local inverse with slopes. What is its table?
3. On each rock of the moor Sevlumma wants to add one letter, so that no two rocks have the same chalk. She takes E for all rocks with $x>0$ and W for all with $x<0$. Which rocks still make trouble?

::: {.answers}
**Answers.** 1. The rock $(2,1)$, because $x$ and $y$ may change their places. The rows are $(1,1)$ and $(y,x)$, so the determinant is $x-y$, and it is $0$ on the line $y=x$. Near a point of this line twins $(x,y)$ and $(y,x)$ are as near as one likes. 2. The inverse matrix, with the rows $(-2,1)$ and $(\frac32,-\frac12)$. 3. The rocks with $x=0$, exactly to the north or south of the pole. The twins $(0,1)$ and $(0,-1)$ get no letter. She may write N and S on them.
:::

## History notes

**The determinant has the wrong name.** The determinant of the table of slopes is called the Jacobian, after Carl Gustav Jacob Jacobi. He was not the first. It appears already in 1815 in a paper by Cauchy. But in 1841 Jacobi wrote a long work about it in Latin, *De determinantibus functionalibus*. There he proved, among many other things, what the determinant says if it is $0$ everywhere: the functions depend on each other, and if they do not, it cannot be $0$ everywhere. So one may have found a thing second and still give it its name, if one stays with it longer. On our moor the two chalked numbers do not depend on each other, and the determinant is $0$ at a single point, the pole.

*Source: J. J. O'Connor and E. F. Robertson, "Carl Gustav Jacob Jacobi", MacTutor.*
