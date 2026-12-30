---
title: The Road That Shakes
form: 2
---

The goat that carries the letters has never been late in forty years, and the old gentleman said that this was the whole trouble. If it had been late once, he would have gone himself. So he sat at the west point of the island, which has the form of a sickle, and the old lady sat at the east point, and between them went the goat.

Alice told them that the island is all in one piece. The old lady asked what she could do with that. A piece cannot be cut, very well, but could she put on her shoes and arrive? Oliver thought it was the same question. If nothing divides two places, what else should stop you from walking from the one to the other?

## A walk by the clock

On the sickle there is no need to argue, because there is the goat. It leaves the west door when the clock shows $0$ and stands at the east door when the clock shows $1$. For each moment in between one can say where it is.

| Clock | Where the goat is |
|---|---|
| $0$ | at the west door |
| $\frac14$ | in the market, eating a hat |
| $\frac12$ | at the post office |
| $\frac34$ | in the market again, for the feather |
| $1$ | at the east door |

![Figure 1. The way of the goat. It stops, goes back and crosses its own way, but it never leaves the island and it never jumps. Blue is the way to the post office, orange is the way after it.](figs/01-en.svg)

Such a timetable is a **path**: a continuous map that gives each moment of the clock from $0$ to $1$ a place in the space. Continuous means that a small enough piece of time round a moment keeps the goat in any room you like round its place at that moment. So a path is not the line on the map. It is the walk, with all its stops and detours, and two walks along the same line may be two paths. A space is **path-connected** if for any two of its places there is a path from the one to the other.

The two old people have the goat, and the goat can be sent to any other door of the island too. The island is path-connected, and the lady can put on her shoes.

::: {.verse}
**The Goat with the Letters**

| The goat sets out when clocks show nought
|     And is at home by one.
| He stops for cabbages he's bought,
|     He dozes in the sun.
|
| He may turn back, he may go round,
|     Or cross his way, or stop,
| As long as he stays on the ground:
|     This goat may never hop.
:::

## Whoever can be visited cannot be cut off

What Alice knew was that the island is **connected**: it cannot be divided in two open parts. We test it with flags. Each place has a red or a blue flag, and round each place there is a little room in which all flags have its colour. In a connected space this allows only one colour.

If there is a goat, this is easy to see. Give each moment of the clock the flag of the place where the goat is at that moment. The rule is kept for the moments too, since for a little while the goat stays in the little room of its place, where the flags agree. But the time from $0$ to $1$ is a line without gaps, and that is connected. So the flag at the clock's $1$ is the flag at its $0$, and the two doors have the same colour. Each path-connected space is connected.

![Figure 2. Each moment of the clock gets the flag of the place where the goat is. The clock allows only one colour.](figs/02-en.svg)

This is how one shows in practice that something is in one piece. A disc, a ball, the whole plane: from each place a straight walk leads to each other one. That is all the proof one needs.

A path can look odd when the space is odd. Take the hall $H$ and the cupboard $C$ from the map room, where the open sets are $\varnothing$, $\{H\}$ and $\{H,C\}$. At the moment $0$ we are in the cupboard, and at every later moment in the hall. That looks like a jump. But try it. The only room round $C$ is everything, so nothing can go wrong at $0$. And the moments at which we are in $\{H\}$ are all moments but $0$, an open part of the clock. So this is a path, and the little country is path-connected.

![Figure 3. From the cupboard into the hall. At the moment 0 we are in the cupboard, and at each later moment in the hall. By the list of open sets this is continuous.](figs/03-en.svg)

## The road that shakes

Now to Oliver's question, whether it goes the other way round too. The King had an engineer who was afraid that travellers might be bored. He was to build a road to the harbour wall, and he put a hill in it and a valley. Nearer to the wall he put the hills closer together, so that the traveller should not lose interest just before the end. The rule he followed was this: at the distance $x$ from the wall the road has the height

$$y=\sin\frac1x,\qquad 0<x\le1.$$

The sine is a wheel. A wheel of radius $1$ turns, and a point on its rim starts at the height of the axle. When the point has travelled the length $u$ along the circle, its height above the axle is $\sin u$. It goes up to $1$, down to $-1$, and after a whole turn, which is $2\pi\approx6.28$, it begins again. Here $u$ is $\frac1x$. When $x$ becomes small, $\frac1x$ becomes large without end, and the wheel turns and turns.

| | 1st | 2nd | 3rd |
|---|---|---|---|
| top of a hill, height $1$, at $x=$ | $0.637$ | $0.127$ | $0.071$ |
| bottom of a valley, height $-1$, at $x=$ | $0.212$ | $0.091$ | $0.058$ |

Up to the distance $0.01$ there are $16$ hills, up to $0.001$ there are $159$, and infinitely many are still to come. The wall itself stands at $x=0$ and reaches from the height $-1$ to the height $1$. Road and wall together are our space.

![Figure 4. The road that shakes and the harbour wall. In the narrow strip next to the wall no pen can draw it any more.](figs/04-en.svg)

Is it in one piece? The road alone is, since one can walk along it, hills and all. Now take a place on the wall, at the height $\frac12$ for example, and any small room round it. The road passes the height $\frac12$ again and again, as near to the wall as you like, so it comes into the room. In the map room we saw that a place gets the flag of a connected set if each of its rooms contains somebody of the set. So each place of the wall has the flag of the road. Road and wall are connected.

![Figure 5. A place on the wall and a small room round it, enlarged. The road runs through the room infinitely often.](figs/05-en.svg)

## Nobody arrives

The King wanted to walk from the road to the wall himself. Suppose that he can. Then he can also walk back, from the wall to a place on the road, and it is easier to think about that. Look at the clock at the last moment when he is still on the wall, and call it $s$. There is a last one, because a walk that is on the wall at moments as near to $s$ as you like is on it at $s$. At $s$ he is at some height $h$. After $s$ he is on the road, at first very near to the wall.

A path has no jumps. So there is a little time after $s$ in which his height stays less than $1$ away from $h$. But what does he do in this little time? His distance from the wall was $0$ at $s$, and at the end of it it is some number $d$, perhaps tiny, but more than $0$. The distance changes continuously, so like the water in the kettle it takes all values between $0$ and $d$. Among these are tops of hills and bottoms of valleys, infinitely many of them. So in this little time he was at the height $1$ and also at the height $-1$. These two are $2$ apart, and no height $h$ is less than $1$ away from both. There is no such walk.

![Figure 6. The height of the King just after the moment s. A path would have to stay in the grey band for a while. The road goes out of each such band at once.](figs/06-en.svg)

So the converse is false. **Path-connected gives connected, but connected does not give path-connected.** The road and the wall cannot be divided, and nobody gets from the one to the other. The bends are not to blame alone. If the engineer had let the hills become lower towards the wall, with the height $x\cdot\sin\frac1x$, there would still be infinitely many, but near the wall they would all be flat, and one could walk up to the wall at the height $0$.

## Two kinds of pieces

If one asks for walks and not for cuts, one gets other pieces. All places that one can reach from $x$ by a path make up the **path component** of $x$. If you can go from $x$ to $y$ and from $y$ to $z$, you do one walk after the other, each at double speed, and are at $z$ by the clock's $1$. So the path components do not overlap, and they too divide the space.

One more example is the fence with the missing pale from the islands, with a board nailed along the ground. The pales stand on the board, and at the end where the pale is missing only its upper nail $q$ is left. It is in one piece for the same reason as the wall, since the heads of the pales come into each room round $q$. But nobody walks to $q$. A walk that begins at $q$ stays for a while in a small room round it, and in this room are only $q$ and pieces of pales with air between them. The connected set that the walk covers there must be $q$ alone. So at no moment does the walk get away from $q$.

![Figure 7. The fence with a board. The nail q belongs to the same piece as the pales, and no path leads to it.](figs/07-en.svg)

| Space | Components | Path components |
|---|---|---|
| the sickle | $1$ | $1$ |
| the five islands before the bridges | $5$ | $5$ |
| road that shakes and wall | $1$ | $2$: the road, the wall |
| fence with a board and the nail $q$ | $1$ | $2$: all but $q$, and $q$ |

There can be more path components than components, but not fewer. And a path component does not have to be closed: the road comes as near to the wall as you like, and the wall does not belong to it.

What is it for? In order to show that something is in one piece, look for paths. That is the easy way. But for a robot that has to go from one position to another, it is not enough to know that the permitted positions are in one piece. It needs the path itself, so its program looks for path components.

## The road so far

![Figure 8. From the goat to the road that shakes.](figs/08-en.svg)

::: {.verse}
**The Road to the Wall**

| The wall is near, the wall is near,
|     A foot, an inch, a hair,
| And still as many hills from here
|     As when you weren't yet there.
|
| The King walked up, the King walked down,
|     He walked till he was lame.
| "My road," he said, and took his crown,
|     "Comes near. That's not the same."
:::

On the sickle the old lady put on her shoes, met the goat half way, and gave it the day off. The engineer was sent to mend the harbour fence, and he put the missing pale back in its place. Now it looks like a comb with its teeth upwards, and one can walk from each place of it to each other. High up on that pale somebody was already living, and very small she was, and she was writing invitations for tea to all who live near her. Who lives near you, if you are a flea on a comb?

## The mathematical secret

> **Path.** A path from $x$ to $y$ in $X$ is a continuous map $\gamma:[0,1]\to X$ with $\gamma(0)=x$ and $\gamma(1)=y$. The space $X$ is path-connected if there is such a path for all $x,y\in X$.
>
> **Theorem.** Each path-connected space is connected. The converse is false. The set
> $$\left\{\left(x,\sin\tfrac1x\right):0<x\le1\right\}\cup\left(\{0\}\times[-1,1]\right)$$
> is connected and not path-connected.
>
> **Path components** are the classes of the relation "there is a path from $x$ to $y$". They are a partition of $X$. Each lies in one component, and they do not have to be closed.

The letter $\gamma$ is read "gamma", and $\gamma(t)$ is the place at the time $t$. The set in the middle is the road with its wall. In English it is called the topologist's sine curve.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Path | The timetable of the goat | Say exactly what a walk without a jump is |
| Path-connected | Each door can be visited from each other | The easiest way to show "in one piece" |
| Path-connected gives connected | The clock gets the flags of the places | Go from walks to cuts |
| The converse fails | Hills without end before the wall | Do not conclude from "no cut" that there is a way |
| Path components | Road here, wall there | Count what can be reached |

## Think about it

1. Alice removes one point from the plane. Is the rest path-connected? And if she removes a whole straight line?
2. The first top of a hill is at $x=\frac2\pi$. Which number is $\frac1x$ there, and what does the wheel show?
3. A path-connected space is mapped continuously onto another space. Is the other one path-connected too?

::: {.answers}
**Answers.** 1. Yes. If the point lies on the straight way, walk round it. Without a whole line the plane is not path-connected and not even connected: the two sides are two open parts. 2. $\frac1x=\frac\pi2\approx1.57$, a quarter of a turn. The point on the rim is at the top, at the height $1$. 3. Yes. Take two places of the other space, choose for each a place that goes to it, and take a path between these. The map carries the path along, and it stays continuous.
:::

## History notes

**A curve without any walk.** On our road one can at least walk about between the hills. In Warsaw somebody went further. Bronisław Knaster served as a stretcher-bearer in the war of 1920, came home with malaria, and in 1921 published a paper on connected sets together with Kazimierz Kuratowski. The two asked whether there is a connected thing of which not even the smallest part contains a proper piece of a path. Knaster built one, for his doctoral thesis of 1922, by hard and purely geometric methods. It is in one piece, and in it nobody can walk from any place to any other. So the distance between "cannot be cut" and "can be walked" is as large as it can be.

*Source: J. J. O'Connor and E. F. Robertson, "Bronisław Knaster", MacTutor History of Mathematics Archive.*
