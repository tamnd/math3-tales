---
title: A Room Described from Outside
form: 2
quote: "To let: a room. No door, no window, no height to speak of. Visits are not possible, but a list is."
by: "Notice board at the lift"
---

For weeks Oliver had been looking for a cheap room for his collection of bottles, and in the Dark Works he found one. The price was good. The professor went with him to see it. The back wall of the last cellar is bare rock. Low down in its left corner, just above the floor, there is a hole as wide as a pencil. That is the room. It is a shaft, and it runs through the rock in a straight line: for each metre to the right it goes one metre deeper into the rock and one metre up. From the corner it also goes on the opposite way, down under the floor. Nobody knows where it ends.

Oliver put a finger into it to feel whether it was dry. It was dry. Then he could not get the finger out again. While the professor looked for soap, Alice asked the meter reader who had ever seen this room from inside.

"Nobody," he said, and opened his book at the page with the zeros. "One goes round it and hangs up gauges. Those that show 0 in the whole room come on the list."

And that is enough? How can a list of zeros describe a room?

## The gauges that show 0

Measure from the corner. A place in the rock has three numbers: $x$ metres to the right, $y$ metres into the rock, $z$ metres up. All places together form the space $\mathbb{R}^3$. The shaft consists of all multiples of $(1,1,1)$, the negative ones too. So it is a subspace, a line through the origin.

![Figure 1. The shaft passes through the corner and runs along (1, 1, 1). Each step goes one metre right, one metre into the rock and one metre up.](figs/01-en.svg)

One can push a small ball on a thin wire through the shaft. The gauges on the wall follow the ball, and each of them shows a number for its place, for example $x-y$ or $x+y$.

| Gauge | Ball at $(1,1,1)$ | Ball at $(2,2,2)$ | On the list? |
|---|---:|---:|---|
| $x-y$ | 0 | 0 | yes |
| $y-z$ | 0 | 0 | yes |
| $3x-y-2z$ | 0 | 0 | yes |
| $x+y$ | 2 | 4 | no |

One place is enough to test a gauge. If it shows 0 at $(1,1,1)$, it also shows 0 at all multiples. A gauge $ax+by+cz$ shows $a+b+c$ there. So it comes on the list exactly when

$$a+b+c=0$$

![Figure 2. The ball is at (1, 1, 1). Three hands stay at 0 and one does not.](figs/02-en.svg)

The list has no end, for there are endlessly many such rows $(a\ \ b\ \ c)$. But it is not a disorder. If two gauges show 0 in the room, so does their sum, and so does each multiple. So the list is itself a space, a subspace of the dual space. It is called the **annihilator** of the room. The word comes from the Latin *nihil*, "nothing": for these gauges, each place in the room counts as nothing. For a subspace $W$ one writes $W^0$.

How large is this list? Two gauges are enough to make all of it. From $a+b+c=0$ follows $c=-a-b$, and then

$$ax+by+cz=a\,(x-y)+(a+b)\,(y-z)$$

For $3x-y-2z$ this gives $3(x-y)+2(y-z)$. And neither of the two can be spared. Suppose that $p\,(x-y)+q\,(y-z)$ shows 0 everywhere. At $(1,0,0)$ it shows $p$, and at $(0,0,1)$ it shows $-q$, so $p$ and $q$ are both 0. The two gauges are independent, and the list has dimension 2. The room has dimension 1.

## Small room, long list

"A bigger room must have a longer list," said Oliver. His finger was still in the hole, and he had soap up to the elbow. In all advertisements it is like that. The more rooms a flat has, the longer is its description.

They thought of other rooms in the same rock. The smallest one is the corner alone, $\{0\}$. Each gauge shows 0 there, so *all* gauges are on its list. The plane $x=y$ stands upright and cuts the rock in two. On its list are only $x-y$ and its multiples. And if the room is the whole rock, the list has only the nailed gauge on it.

| Room $W$ | Dimension of $W$ | Dimension of the list $W^0$ | Together |
|---|---:|---:|---:|
| the corner | 0 | 3 | 3 |
| the shaft | 1 | 2 | 3 |
| the plane $x=y$ | 2 | 1 | 3 |
| the whole rock | 3 | 0 | 3 |

It is just the other way round. A large room has many places, and a gauge has to keep silent at all of them. Only few can do that.

![Figure 3. The dimensions of the room and of its list. Together they are always 3.](figs/03-en.svg)

Why is the sum always the same? Take rods, that is, a basis that starts with the room. For the shaft this is $(1,1,1)$, and we add $(0,1,1)$ and $(0,0,1)$. The dual basis is $x$, $y-x$ and $z-y$. Each gauge is a mixture of these three, and the amounts are its readings on the three rods. If a gauge is on the list, it shows 0 on the first rod. So the first amount is 0, and only the other two gauges are used. In general the room has $k$ of the $n$ rods, and the list has the $n-k$ gauges of the others:

$$\dim W+\dim W^0=\dim V$$

::: {.verse}
**To Let**

| A cupboard wants a hundred lines
| To say what it is not.
| A palace has a single line
| And calls it quite a lot.
:::

## Back from the list to the room

A description is good if one can find the room again from it. So let us forget the shaft and keep only the list. At which places do all its gauges show 0? The gauge $x-y$ shows 0 on the upright plane $x=y$, and $y-z$ shows 0 on the slanting plane $y=z$. Both planes meet in one line, and there $x=y=z$. That is the shaft again.

![Figure 4. Two gauges of the list, two planes. Only the shaft lies in both.](figs/04-en.svg)

A place beside the shaft is caught by some gauge of the list. Take $(1,1,2)$. The gauge $x-y$ notices nothing there, but $y-z$ shows $-1$. It works for each room $W$ and for each place $v$ outside. For then one can choose a basis which starts with rods in the room and has $v$ as its next rod. The gauge that belongs to $v$ shows 0 on all other rods, so also in the whole room, and 1 at $v$.

Now go the other way. Somebody brings a few gauges, together with all their mixtures. Is this always the complete list of some room? In finite dimension it is. Let the brought gauges be made from $\psi_1,\dots,\psi_r$, independent of each other. Add more gauges until there is a basis $\psi_1,\dots,\psi_n$ of $V^{*}$. In the last tale we saw that each inspector has a push in his pocket. So there are rods $b_1,\dots,b_n$ on which these gauges show one and nought: $\psi_i$ shows 1 on $b_i$ and 0 on the others. Take as the room all mixtures of $b_{r+1},\dots,b_n$. A gauge that shows 0 on these rods has the amounts 0 for $\psi_{r+1},\dots,\psi_n$, so it is a mixture of $\psi_1,\dots,\psi_r$. That is just what was brought. So in finite dimension rooms and lists match one to one.

The larger the room, the smaller is its list. The two planes show what this does. The places that lie in both planes form the shaft, and its list is *larger* than both lists: it has $x-y$ from one, $y-z$ from the other, and all their sums.

Now take the places of both planes and all sums of such places. They fill the whole rock. A gauge that shows 0 at all of them must stand on both lists at once, and only the nailed gauge does.

## Which gauge can read a shadow?

In Chapter 2 we looked along a line, so that all places on one parallel line fell on one point. Such a line of places is a coset $v+W$, and we called it a shadow. The places $(1,0,0)$ and $(3,2,2)$ have the same shadow along the shaft, because their difference is $(2,2,2)$.

Now give this shadow to two people. One of them measures at $(1,0,0)$, the other one at $(3,2,2)$. With $x+y$ they find 1 and 5 and begin to quarrel. With $x-y$ they both find 1. The gauges that can be read from the shadow alone are exactly those which show 0 in the shaft, for only they do not notice when somebody goes along it. So the gauges of the quotient space are nothing else than the list:

$$(V/W)^{*}\cong W^0$$

![Figure 5. Two places on one line parallel to the shaft. The gauge x − y shows 1 at both, the gauge x + y shows 1 and 5.](figs/05-en.svg)

## Not the same as perpendicular

Alice knew something similar from ordinary space. All arrows perpendicular to $(1,1,1)$ form a plane, and its points also have $a+b+c=0$. Isn't $W^0$ just this plane?

The numbers are the same. But the plane is made of arrows, and the list is made of gauges. On a clock with two hours this makes a difference. There $1+1=0$, and in the space of the pairs the room $\{(0,0),(1,1)\}$ has $1\cdot1+1\cdot1=0$: the arrow $(1,1)$ is perpendicular to itself. The room and its perpendicular arrows are the same line, and they don't fill the space together. The list has no trouble with this. It consists of the nailed gauge and $x+y$, so its dimension is 1, and $1+1=2$ is true again. An annihilator needs no angles, and it works over every field.

On the endless shelf one half of the match fails. Each room still comes back from its list, but the mixtures of the coefficient gauges are not the list of any room. Only the polynomial 0 gets 0 from all of them, and on *its* list stands every gauge, also $\sigma$.

## A letter with one wrong digit

Many messages that are sent as rows of digits 0 and 1 are guarded by a list of zeros. The simplest rule says: of three digits $x,y,z$ the last one is chosen so that $x+y+z=0$ on the clock with two hours. The allowed rows are $000,011,101,110$. One may choose $x$ and $y$, and then $z$ is fixed, so they form a room of dimension 2. Its list has dimension $3-2=1$, and its only gauge that is not nailed is $x+y+z$.

The machine sends 101, and on the way the middle digit is spoiled. 111 arrives. The gauge shows $1+1+1=1$, and the letter is asked for again. The receiver doesn't look through a list of all allowed rows. With long messages there are more of those than one can write down, but a few gauges check them all. If two digits are spoiled, this one gauge says nothing. Then one needs a longer list, that is, a smaller room.

## The road so far

![Figure 6. From a finger in a hole to a match between rooms and lists.](figs/06-en.svg)

Oliver got his finger back and took the room. He keeps a knitting needle in it.

::: {.verse}
**Rent**

| I've never seen it from within,
| I only know what isn't there.
| But I could find it in the dark:
| It's where no gauge has turned a hair.
:::

On the way out Alice saw a gauge that hangs neither at the shaft nor at the handles. It hangs at the far end of a machine, where things come out. "Those are read at the entrance as well," said the meter reader. How can one read a gauge at a place where it doesn't hang?

## The mathematical secret

> **Annihilator.** Let $W$ be a subspace of a vector space $V$ over $F$. The annihilator of $W$ is $W^0=\{\varphi\in V^{*}:\varphi(w)=0\text{ for all }w\in W\}$. It is a subspace of $V^{*}$.
>
> **Dimension.** For each $V$ one has $(V/W)^{*}\cong W^0$. If $V$ has finite dimension, then $\dim W+\dim W^0=\dim V$.
>
> **Back again.** For each subspace $W$, the vectors on which all functionals of $W^0$ are 0 are exactly the vectors of $W$. If $V$ has finite dimension, then $W\mapsto W^0$ matches the subspaces of $V$ one to one with the subspaces of $V^{*}$.
>
> **Two rooms.** For all subspaces, $(W_1+W_2)^0=W_1^0\cap W_2^0$. In finite dimension also $(W_1\cap W_2)^0=W_1^0+W_2^0$.

Read $W^0$ as "the annihilator of $W$". The 0 is no exponent. $W_1+W_2$ is the space of all sums of a vector of $W_1$ and one of $W_2$, and $\cap$ means "in both".

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Annihilator $W^0$ | All gauges that show 0 in the shaft | To describe a subspace by equations |
| Dimensions add up | Small room, long list | To know how many equations are needed |
| Common zeros | Two planes meet in the shaft | To get the room back from the list |
| Gauges on the quotient | Two people read one shadow | To know what may be read from a coset |
| Not perpendicular | Arrows in the rock, gauges on the wall | To work without angles, over every field |
| Check digits | 111 is caught | To find errors in messages |

## Think about it

1. The room is the plane $x-2y+z=0$. What is on its list? What is the dimension of the list?
2. In a space of dimension 4 the room is made from $(1,0,1,0)$ and $(0,1,0,1)$. How large is its list? Give a basis.
3. One room lies inside another. What does this mean for their lists?

::: {.answers}
**Answers.** 1. The gauge $x-2y+z$ and its multiples, so the dimension is 1. More is not possible, because the room has dimension 2 and $3-2=1$. 2. A gauge $ax+by+cz+dt$ must have $a+c=0$ and $b+d=0$. The list has dimension $4-2=2$, with the basis $x-z$ and $y-t$. 3. The list of the larger room lies inside the list of the smaller one. What shows 0 in the whole large room shows 0 in the small one too.
:::

## History notes

**A room that nobody has entered.** In the year 2017 a group from Japan, France and Egypt reported a large empty space inside the pyramid of Khufu. Nobody has been in it. It lies above the Grand Gallery and is at least 30 metres long. The group had set up instruments that count muons, particles which rain down from the upper air all the time. Stone holds some of them back, so more of them arrive where stone is missing. Films in the Queen's chamber, a second kind of counter beside them and a third kind outside the pyramid all pointed to the same place. What the space was built for, the authors do not know.

*Source: K. Morishima and others, "Discovery of a big void in Khufu's Pyramid by observation of cosmic-ray muons", Nature, 2017, arXiv 1711.01576.*
