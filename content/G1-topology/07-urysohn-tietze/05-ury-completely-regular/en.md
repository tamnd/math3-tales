---
title: Each House a List of Greys
form: 2
quote: "My colleague was sent to the far end of the road. We met on one and the same doorstep. The less said about it, the better."
by: "A postman, in his daily report"
---

"Return to sender" was not possible, for there was no sender on the envelope either. Edmund put the letter on Victor's table and wiped his forehead. A hundred and four stairs, and in thirty years as a postmaster he had not had such a thing. Three painted squares: black, middle grey, white. Not a word besides.

Professor Abel looked at the letter with great interest and said that in Topolia there were two paintings of Lake Road, both by Victor, and both in the post office. Perhaps one could begin there.

Can a house be found from nothing but the shades it has in some paintings?

## Two paintings of one road

Lake Road begins at the gatehouse, runs once round the lake and ends at a high wall. Behind the wall stands the gatehouse again, but nobody gets over the wall, and so the two ends of the road are as far from each other as two houses can be. We give each house a number $t$: the gatehouse has $0$, the middle of the road has $\frac12$, and the numbers go on up to the wall, which would be $1$. The place $1$ itself does not belong to the road.

A **painting** here is always a picture without an edge. It gives each place a **shade** from $0$ for black to $1$ for white, and places that are near on the road get shades that are near. In Victor's first painting the gatehouse is white. Then the road grows darker, is black in the middle and becomes white again. In the second painting it starts in a middle grey, rises to white, sinks to black and comes back to grey. The numbers in the table are rounded to two places.

| House | 0 | 1/8 | 1/4 | 3/8 | 1/2 | 5/8 | 3/4 | 7/8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Painting 1 | 1 | 0.85 | 0.5 | 0.15 | 0 | 0.15 | 0.5 | 0.85 |
| Painting 2 | 0.5 | 0.85 | 1 | 0.85 | 0.5 | 0.15 | 0 | 0.15 |

The first painting alone does not find a house. The houses $\frac18$ and $\frac78$ both have the shade $0.85$. But the second painting tells them apart, and in the same way it tells apart each pair that the first one leaves together. So each house has a list of two shades, and no two houses have the same list. We call this list the **address** of the house.

![Figure 1. Lake Road, pulled straight, in the two paintings. The ring at the right end is empty, because the wall does not belong to the road.](figs/01-en.svg)

Oliver was satisfied. Different houses, different lists, and with that the post was saved. The third square on the envelope was a mistake, or an ornament.

## Two postmen in one doorway

Edmund is a careful man, and he wanted a test. He wrote two letters. The first had the address $1$ and $0.5$, which is the gatehouse. The second had $0.999$ and $0.469$, which is a house close to the wall, at $t=0.99$. Two postmen went off at the same time, each with a letter in the one hand and a small copy of the paintings in the other. A quarter of an hour later both of them stood in the doorway of the gatehouse and lifted their caps to each other.

"Did they read badly?" Edmund asked.

"They read well," said the professor. "The list is bad."

No eye can tell the shade $1$ from the shade $0.999$, and on a small envelope $0.5$ and $0.469$ look alike too. The greys were nearly the same, but the houses were the whole length of the road apart.

It gets worse near the wall. Take the houses $0.9$, then $0.99$, then $0.999$. They move away from the gatehouse, along the road, as far as they can. Their lists come nearer and nearer to the list of the gatehouse.

| House | Painting 1 | Painting 2 |
|---:|---:|---:|
| 0 | 1 | 0.5 |
| 0.9 | 0.905 | 0.206 |
| 0.99 | 0.999 | 0.469 |
| 0.999 | 1.000 | 0.497 |

Put the first shade on one axis and the second on another, and each house becomes a point. The road lies there as a ring. The two paintings have bent it until its end nearly touches its beginning, and the wall is gone. All lists are different, and still the lists tell something false about what is near.

![Figure 2. Each house as a point with two shades. The end of the road comes up to the gatehouse. The empty ring marks the missing place.](figs/02-en.svg)

::: {.verse}
**Two Postmen**

| Two postmen stood at one front door,
| Each sure that he was right.
| They laid the lists down on the floor,
| Four greys in morning light.
|
| One road, one lake, one way to run,
| One long way round for all.
| The lists had made two houses one.
| Between them stood the wall.
:::

## The third painting

Professor Abel asked Victor for one more painting. It should be black at the gatehouse and white on the whole half of the road that lies towards the wall, and on the way from the one to the other it should have no edge. Victor needed five minutes. In numbers: the shade of the house $t$ is $2t$ up to the middle of the road, and $1$ from there on.

Now the gatehouse has $0$, and the houses $0.9$, $0.99$ and $0.999$ all have $1$. If somebody reads a third shade below $\frac12$, he can only be on the first quarter of the road, however badly he reads the other two. The new painting has cut the ring open.

![Figure 3. The third painting along the road. A shade below 1/2 is found only on the first quarter.](figs/03-en.svg)

And the letter? Black, middle grey, white is the list $0$, $0.5$, $1$. Black in the first painting is found only in the middle of the road, and the two other shades fit. Edmund looked out of the window, then at the staircase, and sat down. The house in the middle of Lake Road was the house in which they were sitting. He had carried the letter up to the very man it was meant for.

Inside was the key to a drawer. It had been lying on this table for days, and nobody had wanted it. So the professor had sent it by post. "It had the right address," he said.

## What the third painting can do

What is it that makes a painting helpful? It is black at one place $x$, and it is white on a whole set $F$ of places that must not be mixed up with $x$. The set $F$ has to be **closed**, which means that it contains each place to which it comes arbitrarily near. Otherwise $x$ itself could be such a place, and then the painting would have to leap there.

Let us ask for this in general. Take a world in which each single point is closed, and in which for each closed set $F$ and each point $x$ outside it there is a painting with the shade $0$ at $x$ and the shade $1$ on all of $F$. Such a world is called **completely regular**.

There are worlds with too few paintings. In the street of Ann, Ben and Cora each open set that has a house in it also has Ben in it, and so each painting has only one grey. All three houses get the same address. The postman might as well stay at home.

But each **normal** world, where two closed sets without a common point always lie in two open sets without a common point, has enough of them. A single point is a closed set, and Urysohn's lemma gives a painting between two closed sets. In the other direction, a painting gives open sets. All places darker than $\frac13$ make one open set round $x$, all places paler than $\frac23$ make another one round $F$, and no place is in both.

![Figure 4. From a painting to two open sets: darker than 1/3 and paler than 2/3.](figs/04-en.svg)

So there is a ladder. In a **Hausdorff** world any two points lie in two open sets without a common point. In a **regular** world this holds for a point and a closed set. In each row single points are closed, and each row gives all rows above it.

| World | What is kept apart | By what |
|---|---|---|
| Hausdorff | two points | two open sets |
| Regular | a point and a closed set | two open sets |
| Completely regular | a point and a closed set | a painting |
| Normal | two closed sets | two open sets, and so also a painting |

These steps used to be numbered. Regular was $T_3$, normal was $T_4$, and then something was found in between. It is really called $T_{3\frac12}$.

Are these really different steps? They are, but the examples are odd worlds. There is a regular one in which each painting has one single grey, and it is so hard to build that we leave it out. For a world that is completely regular and not normal, walk down to the sea.

## A beach with narrow rooms

Take the beach as a straight line and the land above it. For a house on the land the small rooms are the usual ones, small discs round it. But a house on the beach has only rooms of an odd kind: the house itself, together with the inside of a disc that touches the beach exactly there. So each beach house is the only one in its rooms. This world is not normal, but we don't prove that here. Still, each beach house has its painting.

Through each place on the land goes exactly one circle that touches the beach at the house. The shade of the place is the radius $r$ of this circle, but at most $1$. The house gets $0$, and all other places of the beach get $1$, since no such circle goes through them. For a house at $0$, a place $0.3$ to the side and $0.1$ above the beach has

$$r=\frac{0.3^2+0.1^2}{2\cdot0.1}=0.5.$$

![Figure 5. The rooms of one beach house are the outlines of its painting. All other houses on the beach are white.](figs/05-en.svg)

So the outlines of the painting are the rooms of the house. Why no edge is left stands at the end, after the signs.

## All paintings at once

How many paintings does a good address need? On Lake Road three were enough. In general we don't choose. We take all of them. The address of $x$ is then the list of its shades in every painting of this world. This list is infinite, for even the paintings with one grey everywhere are in it.

An address with one shade is a point on a line from $0$ to $1$. With two shades it is a point in a square, with three a point in a cube, and we go on saying **cube** if there are infinitely many shades. Two addresses count as near when they are near in finitely many shades that somebody has chosen, however he has chosen them.

In a completely regular world this address keeps everything. Different points $x$ and $y$ have different lists, because $\{y\}$ is a closed set and some painting is $0$ at $x$ and $1$ at $y$. And nearness is kept too. Let $U$ be an open set round $x$. Everything outside $U$ is closed, so some painting is $0$ at $x$ and $1$ outside $U$. Whoever reads less than $\frac12$ in this one painting is in $U$ for certain. That was the trick on Lake Road. There $U$ was the first half of the road, and a shade below $\frac12$ put the postman even into the first quarter.

![Figure 6. Lake Road in a cube with three shades. The third shade lifts the end of the road away from the gatehouse. The grey ring on the floor is the road with the first two shades only.](figs/06-en.svg)

So such a world lies in a cube as an exact copy of itself, and only the names of the points have changed. It also works backwards: each part of a cube is completely regular. For the shades in the lists are paintings already, and a few of them can be put together into the one that is needed.

Phones find their way through large buildings with this idea. A satellite is hard to hear indoors, but the phone hears many radio transmitters, each one strong or weak. The phone compares this list with the lists that somebody has written down before, place by place. If two far places have nearly the same list, it ends up in the doorway of the gatehouse. One more transmitter helps, if it is strong at the one place and weak at the other.

## The road so far

![Figure 7. The road from two paintings to a world in a cube.](figs/07-en.svg)

::: {.verse}
**An Address**

| There is no number on my gate,
| The road has lost its name.
| But hang the paintings, hang them straight,
| And look in every frame.
|
| In this one I am black as coal,
| In that one I am white.
| The list of greys, if it is whole,
| Will bring you here tonight.
:::

Victor turned the key in the drawer. There lay Oliver's ruler, wiped clean. He took it out, looked at it, and used it to stir his tea. Then he pushed everything together on the big table: the clear sheets, the coats of the mountain picture, the six brushes, the envelope. Alice pulled a stool nearer. What does one find on a table after five tales, if one is allowed to touch everything?

## The mathematical secret

> **Completely regular spaces.** A space $X$ is completely regular if each set $\{x\}$ is closed and if for each closed set $F$ and each point $x\notin F$ there is a continuous function $f:X\to[0,1]$ with
>
> $$f(x)=0\qquad\text{and}\qquad f(y)=1\ \text{ for all }y\in F.$$
>
> Each normal space is completely regular, and each completely regular space is regular.
>
> **Embedding in a cube.** A space is completely regular exactly when it is homeomorphic to a subspace of a cube $[0,1]^J$.

How to read the signs. $x\notin F$ means that the point $x$ is not in the set $F$, and $y\in F$ means that $y$ is in it. $f:X\to[0,1]$ is a function that gives each point of $X$ a number from $0$ to $1$, a painting. $J$ is a set of names, one for each shade in the list, and $[0,1]^J$ is the set of all lists that have a number from $0$ to $1$ for each name in $J$. For the proof one takes all paintings of $X$ as $J$. "Homeomorphic" means that the points can be matched one to one so that open sets go to open sets in both directions. A subspace is a part of a space. Its open sets are the open sets of the whole space, cut down to this part.

*The beach.* A place lies $u$ to the side of the house and $v$ above the beach. The centre of its circle lies $r$ above the house, so $u^2+(v-r)^2=r^2$, and this gives $r=\frac{u^2+v^2}{2v}$. On the land nothing in this formula leaps. In a room of radius $\frac1{100}$ the house has only shades below $\frac1{100}$ around it, and so on for each smaller demand. And another beach house? All places in a very small room of its own lie so low, and so far to the side, that their circles are larger than $1$. So the shade is $1$ in this whole room. If one wants $1$ already outside a small room of radius $0.1$, one divides $r$ by $0.1$ first.

*Back from the cube.* Let $x$ be a list in a part of a cube, and let $F$ be a closed set of this part without $x$. Then there are finitely many names and a number $d>0$ so that each list in $F$ differs from $x$ by at least $d$ in one of these names. For a list $y$ take the largest of these finitely many differences, divide it by $d$, and take $1$ if the result is above $1$. This is a painting with $0$ at $x$ and $1$ on $F$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The address is a list of shades | Black, middle grey, white on an envelope | A point is found through functions |
| Different lists are not enough | Two postmen in one doorway | Nearness can get lost |
| $0$ at $x$ and $1$ on $F$ | The third painting cuts the ring open | One shade shows that we are in the right room |
| Completely regular lies between regular and normal | A ladder with the step $T_{3\frac12}$ | One knows what one may use |
| Each such world is a part of a cube | The road in the cube | Strange worlds can be studied in one place |

## Think about it

1. In the third painting, which houses are darker than $\frac13$ and which are paler than $\frac23$? Why is there no house that is both?
2. Oliver wants to save a painting. As a third one he takes the mixture of the first two, half and half. Would this have helped the two postmen?
3. A world has two points, and its only open sets are the empty set and the whole world. What do the addresses look like there? Which condition of the definition is broken?

::: {.answers}
**Answers.**

1. Darker than $\frac13$ means $2t<\frac13$, so $t<\frac16$. Paler than $\frac23$ means $t>\frac13$. No number is both below $\frac16$ and above $\frac13$.
2. No. The gatehouse gets $\frac12(1+0.5)=0.75$, and the house $0.99$ gets about $0.73$. A mixture is near wherever both paintings are near, so it can't tell more than they do.
3. If a painting gave the two points different shades, the places darker than some shade between them would be an open set with only one point in it. There is no such set. So both points have the same shade in each painting and the same address. The first condition is broken: a single point is not closed here, since the other point alone is not an open set.
:::

## History notes

**A proposal met with mistrust.** Andrei Tikhonov was still a student in Moscow when he found, by 1926, what nearness should mean for lists with infinitely many entries: near in finitely many of them, whichever one chooses. Pavel Aleksandrov, a great topologist, remembered later how little he had believed in this proposal, because rooms that ask for so little seemed far too large. Tikhonov was right. In a paper of 1930 he used the cubes and showed which worlds fit into them. They are the completely regular ones, and many books call them Tikhonov spaces.

*Source: J J O'Connor and E F Robertson, Andrei Nikolaevich Tikhonov, MacTutor History of Mathematics Archive, University of St Andrews. A. Tychonoff, Über die topologische Erweiterung von Räumen, Mathematische Annalen 102 (1930), 544-561.*
