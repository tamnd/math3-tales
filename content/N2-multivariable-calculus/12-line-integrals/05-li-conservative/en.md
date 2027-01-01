---
title: A Wind without a Hill
form: 2
quote: "I was ordered for Tuesday. Nobody could tell me how high to come."
by: "A hill that was never delivered"
---

Professor Abel had ordered a hill.

Since the affair with the two porters he thought that everybody should own one. Whoever has the heights is rid of the integrals, he said, and the reader of the vanes had whole pages of winds without heights. So Alice and Oliver got two spades and the field behind the kitchen. One pace on the field stood for a hundred metres on the slope, and in the middle a peg stood for the pole.

They worked by a simple rule. At the peg the height is 0. Whoever wants to know the height at some other place goes there from the peg, adds up the wind on the way, and heaps up the earth as many hands high as the ledger says. They worked at the same place, each with a way of his own, so as to check each other.

By noon Alice had heaped up the same earth three times, and three times Oliver had carried it off.

Can one build a hill for every wind?

## One place with two heights

The morning had begun well. On the first page stood the wind $(y,x)$, and the place was $(2,1)$, two paces east and one north.

Oliver went straight there, $\mathbf r(t)=(2t,t)$ with $t$ from 0 to 1. His velocity is $(2,1)$, the wind is $(t,2t)$, the product is $2t+2t=4t$, and the sum is 2. Alice went round the corner. On the way east the wind was across and gave 0. On the way north $x=2$, the push to the north was 2 all the time, and one pace brought 2. Both said: two hands high.

On the second page stood the round wind $(-y,x)$. Oliver went straight again. The wind on his line is $(-t,2t)$, and the product is $-2t+2t=0$. The wind came from the side all the way, so he wanted the ground flat. For Alice the way east gave 0 and the way north gave 2, just as before. She wanted two hands of earth.

| Wind | Oliver, straight | Alice, east then north | The heap at $(2,1)$ |
|---|---:|---:|---|
| $(y,x)$ | 2 | 2 | two hands |
| $(-y,x)$ | 0 | 2 | heaped up and carried off |

![Figure 1. The two ways to the place (2, 1), with the winds drawn at a third of their length. Every wind begins at its dot, and on Alice's second leg it is drawn beside the way. On the left both ways want the same height. On the right they do not.](figs/01-en.svg)

They went through both ledgers line by line, and both were right. So the fault lay with the hill. A place can have only one height, and this wind asks for two. There is no hill for the round wind.

On the first page two ways agree, and that alone proves little, since there are many more ways. But this hill we can write down: $xy$. Its slope to the east is $y$, its slope to the north is $x$, and that is the wind. Now by 12.4 all ways agree.

::: {.verse}
**Two Spades**

| She heaped it up with all her might,
|     He carried it away.
| For both had added, both were right,
|     And neither would give way.
|
| You cannot build, with all your skill,
|     One place both low and high.
| The wind that wants it has no hill,
|     However hard you try.
:::

## Three ways to say the same

A wind $F$ that has a hill $f$, with $\nabla f=F$, is called a **conservative field**. The name says that it conserves something: whoever comes back to his place has neither gained nor lost. One can recognise such a wind in three ways, and each one leads to the others. We ask for two things, a wind without jumps, and land in one piece, so that one can walk from any place to any other.

*If there is a hill, only the two ends count.* This was 12.4.

*If only the two ends count, every round trip gives 0.* A round trip has the same ends as the walk of somebody who stays at home, and he gets 0. It also works backwards. Go out on one way and home on another. If the round gives 0, then the first way brings just as much as the second, because on the way home the sign changes.

*If only the two ends count, there is a hill.* One builds it by the rule of the spades: the height is the sum along any way from the peg, and now no two people can disagree. Is the slope of this hill really the wind? Make a short step $s$ to the east from the place $(x,y)$. Both heights are sums, and they differ only by this step, so the height grows by about $P\cdot s$, where $P$ is the push to the east. Divided by $s$ that gives $P$, and for a smaller and smaller step it becomes exact, because the wind has no jumps. The same step to the north gives $Q$.

![Figure 2. Out on one way and home on the other. In the round wind this round gives 2 and not 0, so the two ways differ by 2.](figs/02-en.svg)

To show that there is no hill, one bad round is enough. To show that there is one, nobody can try all rounds. So we need something better than walking.

## The test with two slopes

Alice took the smallest round that one can think of, a square with the side 0.1 and its corner at $(2,1)$. She went round it against the clock in both winds.

| Side of the square | In the wind $(-y,x)$ | In the wind $(y,x)$ |
|---|---:|---:|
| east, $y=1$ | $-0.10$ | $+0.10$ |
| north, $x=2.1$ | $+0.21$ | $+0.21$ |
| west, $y=1.1$ | $+0.11$ | $-0.11$ |
| south, $x=2$ | $-0.20$ | $-0.20$ |
| together | $+0.02$ | $0$ |

Opposite sides are walked in opposite directions. The push $Q$ to the north is added on the right, where Alice goes north, and taken away on the left, where she goes south. So these two sides bring only the change of $Q$, in both winds $0.21-0.20=0.01$. With the push $P$ to the east it is the other way round: it is added below, at $y=1$, and taken away above, at $y=1.1$. If $P$ grows to the north, that brings a minus. So a small round shows how much $Q$ grows to the east, minus how much $P$ grows to the north. In the wind $(y,x)$ both grow equally, and the difference is 0. In the round wind $P=-y$ falls, and taking away something negative gives a plus.

![Figure 3. The small square at (2, 1) in both winds. The bold number at a side is what the wind gives there, and the blue one is its push to the east, P, or to the north, Q.](figs/03-en.svg)

There is an even shorter way to see it. If there is a hill $f$, then $P$ is its slope to the east and $Q$ its slope to the north. So $\frac{\partial P}{\partial y}$ is the slope of $f$ first to the east and then to the north, and $\frac{\partial Q}{\partial x}$ is the same in the other order. Schwarz's theorem from Chapter 6 says that the order does not matter if these second slopes have no jumps. So every hill passes the **test**:

$$\frac{\partial P}{\partial y}=\frac{\partial Q}{\partial x}.$$

| Wind $(P,Q)$ | $\partial P/\partial y$ | $\partial Q/\partial x$ | Hill? |
|---|---:|---:|---|
| $(-y,x)$ | $-1$ | $1$ | none |
| $(y^2,x)$ | $2y$ | $1$ | none |
| $(y,x)$ | $1$ | $1$ | $xy$ |
| $(2xy,x^2+3y^2)$ | $2x$ | $2x$ | $x^2y+y^3$ |

For the wind $(y^2,x)$ of Professor Abel's door two short sums are enough to see that it has no hill. At the places with $y=\frac12$ its two slopes happen to be equal, but the test must hold at every place.

## The lamp in the middle

The test throws out the bad winds. May one also trust it when it says yes? Here the shape of the land matters. Say there is a place from which one sees every other place of the land on a straight line that stays in the land. Put a lamp there, and it lights all the land. Such land is called **star-shaped**.

Then one can build by rays. From the lamp a straight ray leads to every place, and its height is the sum along this ray. Does this hill have the right slopes? Two neighbouring rays and the short step between their ends make a thin triangle. It is filled with tiny rounds, and by the test these bring as good as nothing. So the two rays differ only by the wind on the short step, and that is the right slope. The box at the end does this exactly, by a calculation. So on star-shaped land we have: **a wind with continuous slopes has a hill exactly if it passes the test.**

![Figure 4. Three pieces of land. In the first two the lamp reaches every place. In the ring there is a shadow behind the hole, wherever the lamp stands.](figs/04-en.svg)

The whole plane is star-shaped, and so is a rectangle or a round field. In a room with the shape of an L the lamp hangs in the corner. But on a field with a pond in the middle there is no place for the lamp. Our proof says nothing there.

## The wind at one's back

The reader had one more page, without formulas. Beyond the mountain with the hut a closed path runs along a ridge, straight from stone to stone, past eight stones. That is the rim. Cranes breed inside, so nobody has measured the wind there. At the stones, counterclockwise from the first, the wind blows to the east, northeast, north, northwest, west, southwest, south and southeast.

![Figure 5. The rim with its eight stones, the unit is a kilometre. The way round is orange. The blue wind at the stones shows only its direction.](figs/05-en.svg)

How should one add without numbers, Oliver asked. Alice walked round on the map with one finger. From each stone to the next, the wind of the first stone and the wind of the second both blow forward, as Figure 5 shows. If the wind between them turns evenly from one to the other, it blows forward there too. So each piece of the round brings a plus. Nobody knows how large, but eight plus numbers do not make 0, so the wind on the land with this path in it has no hill.

A wheel rubs on its axle, and this friction soon stops it if nothing pushes. To go on turning, it must get something on every round. Can its own weight give that? Weight has a hill too, only with the other sign: our wind blows up its hill, and weight pulls down. So on every round weight gives on the way down just what it takes on the way up, and together that is 0. Only a push without a hill can keep a wheel turning against its friction.

## The road so far

![Figure 6. From two heaps to one test.](figs/06-en.svg)

On Tuesday the hill $xy$ was finished after all. To the northeast and the southwest it rose, and to the northwest and the southeast they had to dig, for there $xy$ is less than 0. The earth from the two pits was just enough for the two heaps. Professor Abel had hoped for a view. He stood in one of the pits and looked at the kitchen wall.

::: {.verse}
**The Rim**

| With wind behind you, go around
|     Until you come once more
| To where you started, and the ground
|     Lies as it lay before.
|
| A hill for such a wind would need
|     To climb and only climb,
| And where you started, it would lead
|     To two heights at one time.
:::

One thing would not leave Alice alone. The lamp fails if the land has a hole. Does that only spoil our proof, or does it spoil the hill? And how large must such a hole be? On the slope there is a place that nobody can stand on, and it is as thin as a pole.

## The mathematical secret

> **Theorem.** Let $U\subset\mathbb R^n$ be open and path-connected and $F$ a continuous vector field on $U$. These three statements are equivalent. (1) $F$ is conservative, that is, $F=\nabla f$ for some $f$ on $U$. (2) $\int F\cdot d\mathbf r$ depends only on the two ends of the path in $U$. (3) $\oint F\cdot d\mathbf r=0$ for every closed path in $U$. Paths are piecewise smooth.
>
> **Test.** Let $F=(F_1,\dots,F_n)$ have continuous partial derivatives. If $F$ is conservative, then $\frac{\partial F_i}{\partial x_j}=\frac{\partial F_j}{\partial x_i}$ for all $i,j$. Such a field is called closed.
>
> **Theorem (Poincaré lemma for fields).** If $U$ is star-shaped and $F$ is closed, then $F$ is conservative.
>
> **Reason.** Let the lamp be at $0$ and $f(x)=\int_0^1F(tx)\cdot x\,dt$. Differentiate under the integral. The slope of $F(tx)\cdot x$ in the direction $i$ is $F_i(tx)+t\sum_j\frac{\partial F_j}{\partial x_i}(tx)\,x_j$. By the test this is $F_i(tx)+t\sum_j\frac{\partial F_i}{\partial x_j}(tx)\,x_j=\frac{d}{dt}\left(t\,F_i(tx)\right)$. Its integral from 0 to 1 is $F_i(x)$.

Path-connected means that the land is in one piece: any two places are joined by a path in $U$. Here $x=(x_1,\dots,x_n)$ is the place, and $tx$ runs along the ray from the lamp to $x$. That one may differentiate under the integral sign is taken on trust here. The reason lies in Chapter 2: from 0 to 1 a continuous function is uniformly continuous. A closed field has nothing to do with a closed path or a closed set, the three only share the word.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Conservative field | The hill behind the kitchen | Know which winds have a hill |
| Hill, two ends, round trips | Out on one way, home on the other | Use the statement that is easiest to check |
| One bad round | One heap of two heights | Show that there is no hill |
| $\partial P/\partial y=\partial Q/\partial x$ | The small square at $(2,1)$ | Find bad winds without walking |
| Star-shaped | The lamp that lights all the land | Know when the test is enough |
| Wind at one's back | Eight stones | See the plus without numbers |

## Think about it

1. Does the wind $(e^y,\ xe^y+1)$ have a hill on the whole plane? If it does, find it.
2. Does the wind $(x^2y,\ xy^2)$ have a hill?
3. In space a wind $(P,Q,R)$ must pass three tests, one for each pair of directions. Do them for $(yz,\ xz+2y,\ xy)$ and look for the hill.

::: {.answers}
**Answers.** 1. Both slopes of the test are $e^y$, and the plane is star-shaped, so there is a hill. East along the axis $y=0$ the wind gives $x$. Then north it gives $xe^y-x+y$. Together $f=xe^y+y$. 2. No. The slopes are $x^2$ and $y^2$, and they are not equal at $(1,0)$, for example. 3. $\partial P/\partial y=z=\partial Q/\partial x$, $\partial P/\partial z=y=\partial R/\partial x$ and $\partial Q/\partial z=x=\partial R/\partial y$. All three hold, space is star-shaped, and $f=xyz+y^2$ is a hill.
:::

## History notes

**No post for wonderful wheels.** For centuries people built wheels with weights that were to turn for ever. The weights were to fall on one side on a long arm and to rise on the other side on a short one. But weight has a hill, and every full turn brings 0. In 1775 the Academy of Sciences in Paris declared that it would no longer receive plans for perpetual motion. It put them in one class with the duplication of the cube, the trisection of an angle and the quadrature of the circle. Long before, Simon Stevin and Leibniz seem to have taken the impossibility of such a machine for something that needs no proof. Our round trip with the sum 0 gives the reason, and nobody has to follow the weights one by one.

*Source: "Perpetual Motion", Encyclopaedia Britannica, 11th edition, 1911.*
