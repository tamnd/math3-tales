---
title: A Ring on the Ball
form: 2
quote: "I walk round in a circle. Two people with notebooks find this difficult."
by: "A fly, on a curtain ring"
---

It was the honey that held the ring on the globe.

The honey had been there since breakfast, when Oliver looked for the equator with a piece of bread in his hand. So the brass ring from the curtain stayed where it had fallen, askew on the small ball, and touched it all round. Soon a fly came for the honey and began to walk along the brass. Sevlumma made a game of it. Alice sits with her back to the table and must say where the fly is. Oliver may call out only one of its three numbers.

"East $1$," called Oliver. "Then north $2$ and up $1$," said Alice at once, to the wall. "Wrong," said Oliver. "North $1$ and up $2$. But a minute ago it would have been right."

How much does one number tell about a place on the ring, and is it all the same which of the three one calls?

## Two conditions for a fly

We measure from the middle of the globe and in thumbs: $x$ thumbs to the east, $y$ to the north, $z$ up. By Pythagoras $x^2+y^2+z^2$ is the square of the distance from the middle. The ball is about $2.45$ thumbs in radius, and the square of this is $6$. The ring lies in a plane that meets each of the three axes at $4$. On this plane the three numbers always have the sum $4$. So the fly obeys two conditions:

$$x^2+y^2+z^2=6,\qquad x+y+z=4.$$

![Figure 1. Left: the ball and the ring, with the fly at the place (1, 2, 1). Right: the same seen from above. The ring looks flattened there, and the height of each place is z = 4 − x − y.](figs/01-en.svg)

The place $(1,2,1)$ obeys both, because $1+4+1=6$ and $1+2+1=4$. The place $(1,1,2)$ obeys them too, and it has the same east. Oliver and Alice were both speaking of the ring.

"Three numbers, and each condition uses up one of them," said Oliver. "One is left. It makes no difference which one I call." That is a good count. We shall try it at one place, where the fly has just stopped to clean its legs: at $(1,2,1)$.

## One number leads

As with the ring of $1400$ metres in the last tale, we put a small frame round the place. The place $(1,1,2)$ lies outside it. Now Oliver calls numbers near those of the fly, and we look for the places of the ring that belong to them, inside the frame:

| Oliver calls | Places near the fly |
|---|---|
| east $0.9$ | $(0.9,\ 1.989,\ 1.111)$ |
| east $1.1$ | $(1.1,\ 1.991,\ 0.909)$ |
| north $1.9$ | $(0.746,\ 1.9,\ 1.354)$ and $(1.354,\ 1.9,\ 0.746)$ |
| north $2.1$ | none |

Alice finds such a row with school tools. For east $1.1$ the two other numbers must have the sum $2.9$, and their squares the sum $6-1.21=4.79$. Then their product is $\frac12(2.9^2-4.79)=1.81$, so they are the two solutions of $t^2-2.9\,t+1.81=0$. These are $1.991$ and $0.909$.

![Figure 2. The frame round the fly, seen from above. The line of east 1.1 meets the ring once in it. The line of north 1.9 meets it twice, and the line of north 2.1 not at all.](figs/02-en.svg)

Let us call the number that is called out the **guide**. It goes ahead, and the two others have to follow. (In the books the guide is called a free variable.) Near this fly the east is a good guide. The north is a bad one, for $2$ is its largest value on the whole ring.

Why does it not go beyond $2$? If two numbers have the sum $a$, their squares have at least the sum $\frac{a^2}2$, and least when the two are equal. At north $2.1$ the sum $1.9$ is left for east and up, so their squares need at least $1.805$. But only $6-4.41=1.59$ is left. And just below $2$ there are two places, and the north alone does not tell which one is meant.

So the count is right, one number is free, but not any number. Can one see beforehand which one, without calculating places?

## Two conditions for a small step

The fly takes a small step: $s$ to the east, $k$ to the north, $l$ up. It has to stay on the ring, so neither of the two sums may change. How fast they change is told by their slopes. The square $x^2$ has the slope $2x$, so at $(1,2,1)$ the first sum changes by about $2s+4k+2l$ and the second by $s+k+l$. In a table, one row for each condition and one column for each number:

$$\begin{pmatrix}2&4&2\\1&1&1\end{pmatrix}.$$

Let the east lead with $s=0.1$. Then the other two steps must obey

$$4k+2l=-0.2,\qquad k+l=-0.1.$$

Take the second one twice from the first, and $2k=0$ remains. So $k=0$ and $l=-0.1$. The guess is the place $(1.1,\ 2,\ 0.9)$, and in the table above stands the truth, $(1.1,\ 1.991,\ 0.909)$. It is wrong by less than a hundredth of a thumb in each number.

Now let the north lead with $k=0.1$. The first condition asks for $2s+2l=-0.4$, so $s+l=-0.2$. The second asks for $s+l=-0.1$. The same sum would have to be two different numbers. No step does this.

![Figure 3. Each condition for the two following steps is a line, and a step that obeys both is a common point. With the east as guide the two lines meet once. With the north as guide they are parallel.](figs/03-en.svg)

Two lines meet in exactly one point if the determinant of their two columns is not $0$. So cover the column of the guide with a thumb and calculate with what is left:

| Guide | Columns that are left | Determinant | Near the fly |
|---|---|---|---|
| east | $(4,1)$ and $(2,1)$ | $2$ | north and up follow |
| north | $(2,1)$ and $(2,1)$ | $0$ | no promise |
| up | $(2,1)$ and $(4,1)$ | $-2$ | east and north follow |

The same theorem as in the last tale stands behind this, the **implicit function theorem**, now for several conditions at once. There one slope had to be different from $0$. Here it is the determinant of the columns which do not belong to the guide.

## Three readings tell the place

The table calculates as if everything were straight near the fly. Why may one trust it for a bent ring? Alice had turned round by now, and she wrote three readings next to each other for every place near the fly, not only for places on the ring:

$$(x,y,z)\ \mapsto\ (x,\ \ x^2+y^2+z^2,\ \ x+y+z).$$

In front stands the guide, untouched, and behind it the two sums. The fly has the readings $(1,6,4)$. This is a map from three numbers to three numbers, and we have asked in the third tale of this chapter when one can go back. Near a place one can, if the table of the slopes there has a determinant different from $0$. Here it is

$$\det\begin{pmatrix}1&0&0\\2&4&2\\1&1&1\end{pmatrix}=\det\begin{pmatrix}4&2\\1&1\end{pmatrix}=2.$$

The row $1,0,0$ leaves only the small block, the one that Alice had kept beside her thumb. So near the fly each list of readings near $(1,6,4)$ belongs to exactly one place. And if somebody calls "east $1.1$", he is in truth giving all three readings, $(1.1,\ 6,\ 4)$, for the last two are the same everywhere on the ring.

![Figure 4. The three readings of Alice. From a place to its readings and back again. On the ring the last two readings never change, so the first one is enough.](figs/04-en.svg)

## Once round the ring

Is there a guide at every place of the ring? The columns of north and up have the determinant $2y-2z$. So the east fails only where $y=z$, the north only where $x=z$, the up only where $x=y$. If two of them failed at the same place, all three numbers would be equal, each $\frac43$, and the sum of the squares would be $\frac{16}3$ and not $6$. Therefore at each place of the ring at least two of the three can lead.

![Figure 5. The ring seen from the front. At six places one of the three numbers cannot lead, and there it has its largest or its smallest value.](figs/05-en.svg)

On its way round, the fly needs more than one guide, as we needed four lists for the ring round the mountain.

## The piston that does not know

In machines too one part leads and the others follow. Oliver thought of the locomotive that stands at the last railway station, down in the valley. Its piston moves to and fro and turns a wheel by means of a rod. The pin on the wheel is at the place $(x,y)$, seen from the axle, with the distance of the pin from the axle as the unit. The rod has the length $3$, and its other end is pushed by the piston along the line $y=0$, at the place $w$. Three numbers, two conditions:

$$x^2+y^2=1,\qquad (w-x)^2+y^2=9.$$

One number is free. Should it be the $w$, so that the piston leads the wheel? The columns of $x$ and $y$ are then

$$\begin{pmatrix}2x&2y\\-2(w-x)&2y\end{pmatrix},\qquad\text{determinant }4yw.$$

It is $0$ exactly when $y=0$, for $w$ always lies between $2$ and $4$. Then the pin, the axle and the rod lie in one line. The piston is at the end of its way, and the wheel could go on upwards or downwards. Engineers call this a dead point.

![Figure 6. Above, the pin stands at the top, and the place of the piston decides the next small turn of the wheel. Below, at the dead point, the same step back of the piston fits two turns of the wheel.](figs/06-en.svg)

A locomotive that stops just there cannot start with this piston. This is why it has a second one on the other side, whose pin stands a quarter of a turn further. At a dead point of the first piston the second one leads.

## Counting is not enough

With $n$ numbers and $m$ conditions one expects $n-m$ free numbers. If all the conditions are straight, without squares and products, one can calculate the followers by the rules of Volume A1. But even there the count can deceive. The conditions $x+y+z=4$ and $2x+2y+2z=8$ are two on paper and say the same thing. They leave a whole plane, and two numbers are free.

With bent conditions the opposite can happen too. Shrink the ball until the square of its radius is $\frac{16}3$. Then it only just touches the plane, at the place $\left(\frac43,\frac43,\frac43\right)$. Three numbers less two conditions would be one free number. Here this count is wrong, and no number is left to choose.

![Figure 7. A ball and a plane, seen from the side. They meet in a ring, in one point, or not at all.](figs/07-en.svg)

The table notices this. In it stands at that place $\frac83$ three times in the first row and $1$ three times in the second, and whichever column you cover, the determinant is $0$. There nobody can be a guide.

## The road so far

![Figure 8. Cover the column of the guide and look at the rest. The same three columns, three different questions.](figs/08-en.svg)

::: {.verse}
**Who Leads?**

| Three numbers walked along a ring,
| two rules had tied them with a string.
| One went ahead to show the way,
| the other two had no more say.
|
| But where the north had reached its height
| it could not say: go left? go right?
| So east stepped forward, took the lead,
| and north came after. All agreed.
:::

They played until the honey was gone. Then the fly flew over to the map on the wall and went for a walk along the line of $1200$ metres, quickly and with nobody to guide it. At the pass it stopped. There the line crosses itself, and in front of the fly were three ways, and behind it a fourth. On the ring such a thing had never happened to it. What must a place have, so that only one line goes through it?

## The mathematical secret

> **Implicit function theorem:** let $F$ be a map of class $C^1$ from an open set of $\mathbb R^n$ to $\mathbb R^m$, with $m < n$. Write the $n$ numbers as $(u,w)$, with $n-m$ numbers in $u$ and $m$ numbers in $w$. Let $F(b,d)=c$, and let the Jacobian matrix at $(b,d)$ consist of the block $A$ (columns of $u$) and the block $B$ (columns of $w$). If $\det B\ne0$, then there are an open set $V$ round $b$, an open set $W$ round $(b,d)$ and a map $\varphi$ of class $C^1$ from $V$ to $\mathbb R^m$, such that the solutions of $F=c$ in $W$ are exactly the places $(u,\varphi(u))$ with $u$ in $V$.
>
> **Its slopes:** the Jacobian matrix of $\varphi$ at $b$ is $-B^{-1}A$.
>
> **Linear conditions:** if $F(u,w)=Au+Bw$ and $\det B\ne0$, then $w=B^{-1}(c-Au)$ everywhere.

The numbers in $u$ are the guides, they are called the free variables, and the numbers in $w$ follow. For the fly with the east as guide, $u=x$ and $w=(y,z)$, the block $A$ is the column $(2,1)$, and

$$-B^{-1}A=-\frac12\begin{pmatrix}1&-2\\-1&4\end{pmatrix}\begin{pmatrix}2\\1\end{pmatrix}=\begin{pmatrix}0\\-1\end{pmatrix}.$$

These are the steps $k=0$ and $l=-0.1$, for one whole thumb instead of a tenth. The proof is the one with Alice's readings: the map $(u,w)\mapsto(u,F(u,w))$ has an inverse near the place by the inverse function theorem, and one puts $c$ into its last places. The formula for the slopes comes from the chain rule, for $F(u,\varphi(u))=c$ does not change, so $A+B\,D\varphi=0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The guide | The fly on the ring | To describe a bent thing by one number |
| Cover a column, $\det B\ne0$ | The thumb on the table | To see who can lead here |
| $\det B=0$ | The dead point of the piston | To look for another guide |
| The guide in front of the conditions | Three readings tell the place | To get the theorem from the way back |
| $n-m$ free numbers | The ball that only just touches | To count, and then to check the table |

## Think about it

1. The place $(2,1,1)$ lies on the ring too. Which of the three numbers can lead there? Let the north go by $0.1$ and predict the two others.
2. Near the origin $xyz+\sin(x+y+z)=0$ is one condition for three numbers. Can $z$ follow the two others there? By how much does it change if $x$ grows by $0.1$?
3. Four numbers obey $x^2-y^2+uv=1$ and $2xy+u-v=0$. At $(x,y,u,v)=(1,0,0,0)$ the table has the rows $2,0,0,0$ and $0,2,1,-1$. Which pairs of numbers can follow the other pair?

::: {.answers}
**Answers.** 1. The table has the rows $4,2,2$ and $1,1,1$. If one covers the east, two equal columns remain, so the east cannot lead. North and up can. With the north by $0.1$ the east stays at about $2$ and the up falls to about $0.9$. 2. The slopes at the origin are $1$, $1$, $1$. The slope for $z$ is not $0$, so $z$ follows, and it falls by about $0.1$. 3. In the first row only the $x$ has a number, so $x$ must be one of the followers. The pairs $x$ and $y$, $x$ and $u$, $x$ and $v$ have the determinants $4$, $2$ and $-2$, and each can follow. All pairs without $x$ have the determinant $0$.
:::

## History notes

**Two wheels and one rod.** James Watt, the Scottish engineer of the steam engine, lived from 1736 to 1819, and a curve is named after him. Take two wheels of the same size and fix the two ends of a rod to their rims. Each end has two numbers, which makes four. There are three conditions, one for each rim and one for the length of the rod. One number is left, and as the wheels turn the middle of the rod draws Watt's curve. In the 1870s Sylvester, Kempe and Cayley studied such linkages. Kempe proved that every finite piece of an algebraic curve, a curve given by a polynomial equation, can be drawn by a linkage: rods and joints, with one number left free.

*Source: "Watt's Curve", Famous Curves Index, MacTutor.*
