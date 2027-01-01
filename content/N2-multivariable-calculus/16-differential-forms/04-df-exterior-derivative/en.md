---
title: The Same Machine Three Times
form: 2
quote: "I bought a second one, just in case. Since then I can no longer say which of them is the spare."
by: "The owner of two identical umbrellas"
---

The list said: *three mills, clean them*. In the cupboard stood one.

Alice looked behind the flour sacks and Oliver under the bench, but it remained one. It was an old hand mill of wood, with a funnel on top, a drawer below and a crank at the side, and somebody had scratched a small $d$ into the handle. Three labels were stuck on its belly, in three different hands: *Slopes. Turning. Sources.*

"One for the heights, one for the winds and one for the waters," said Sevlumma. "That is how I learned it, and that is how I have counted them for thirty years."

The machine with the $d$ was the one from Alice's label. It makes a thing that waits for one step more. But can one and the same crank really do what gradient, curl and divergence do in Chapters 4 and 15? And what comes out if one puts the flour in again?

![Figure 1. The mill with its three labels. Above goes in what waits for some steps, and below comes out what waits for one step more.](figs/01-en.svg)

## What the crank does

Take the wind over the vegetable bed from Tale 16.1, now written as a form: $y^2\,dx+3xy\,dy$. The letters in front depend on the place, and $dx$ and $dy$ wait for the step. The rule of the machine has one line: *of each number in front take the differential, and put it in front of what already stands there, with a wedge.*

In front of $dx$ stands $y^2$, and its differential is $2y\,dy$. In front of $dy$ stands $3xy$, and its differential is $3y\,dx+3x\,dy$. So

$$d(y^2\,dx+3xy\,dy)=2y\,dy\wedge dx+(3y\,dx+3x\,dy)\wedge dy.$$

The rest was done in Tale 16.3. The piece $dy\wedge dy$ is 0, and $dy\wedge dx$ is $-dx\wedge dy$. There remains $(3y-2y)\,dx\wedge dy=y\,dx\wedge dy$. And $y$ is the turning that Alice added up inside the bed in Tale 16.1.

Why is this the turning? The machine only asks how the numbers in front change. But the same answer comes from a short walk. At the place $(1,1)$ Alice laid down a small square with the side $0.1$, and she walked round it with this wind.

![Figure 2. Once round a small square. The four numbers are what the wind gives along each side.](figs/02-en.svg)

The sum is $0.1+0.3465-0.121-0.315=0.0105$. Divided by the area $0.01$ this is $1.05$, and this is exactly the mean of $y$ on the little square. With the side $0.01$ it is $1.005$. So the machine says at each place how much one gets for going round a tiny piece there, for each unit of area.

It is so for any wind $P\,dx+Q\,dy$ and a square with a tiny side $h$. Write $P_y$ for the slope of $P$ to the north and $Q_x$ for the slope of $Q$ to the east. The bottom is walked to the east and the top to the west, so of $P$ only the difference counts. At the top $P$ is greater by about $P_y\,h$, the side is $h$ long, and it counts with minus: together $-P_y\,h^2$. The right side is walked up and the left side down. On the right $Q$ is greater by about $Q_x\,h$: together $+Q_x\,h^2$. So the whole walk gives about $(Q_x-P_y)\,h^2$. The machine gives the same two slopes: $Q_x\,dx\wedge dy$ from the second piece and $P_y\,dy\wedge dx=-P_y\,dx\wedge dy$ from the first. The minus of the walk to the west is the minus of the wedge.

## One crank, three labels

Now everything went in that the labels promised, and things from the evening's table were chosen for it: a height, the wind $(z,x,y)$ through the net, and the stream $(x,y,z)$ through the box.

| Put in | Comes out | Label |
|---|---|---|
| $x^2y$ | $2xy\,dx+x^2\,dy$ | slopes |
| $z\,dx+x\,dy+y\,dz$ | $dz\wedge dx+dx\wedge dy+dy\wedge dz$ | turning |
| $x\,dy\wedge dz+y\,dz\wedge dx+z\,dx\wedge dy$ | $3\,dx\wedge dy\wedge dz$ | sources |

In the second line there stands a 1 in front of each of the three shadows, and that is the turning $(1,1,1)$ of the net. In the third line, the differential of $x$ is put in front of $dy\wedge dz$ and makes $dx\wedge dy\wedge dz$. The two other pieces make the same, because $dy$ has to pass two others to get to its place, and twice minus is plus. So $1+1+1=3$, and this is what was in the box at each place.

![Figure 3. The machine in space. Above are the forms, below is what they are called when one draws arrows.](figs/03-en.svg)

::: {.verse}
**Kitchen Inventory**

| Three mills were written on the list,
|     We looked from shelf to floor.
| One mill was there, with one old crank,
|     And there were not two more.
|
| Put in a height, you get the slope,
|     Put in a wind, the turn.
| Put in a stream, go round once more:
|     Its sources you will learn.
:::

So gradient, curl and divergence all come from one rule, used on a form that waits for 0, 1 or 2 steps. In a land with four directions the rule works as well, and there one would need a fourth label.

## The flour goes in again

"And if one puts in the flour once more?" asked Oliver, and he tipped the drawer with the slopes back into the funnel.

He turned the crank. The drawer was empty. He turned it again, and Alice put her hand in, all the way to the back. There was nothing.

They wrote it out. From the height $x^2y$ had come $2xy\,dx+x^2dy$. Put in again, this gives $2x\,dy\wedge dx$ from the first piece and $2x\,dx\wedge dy$ from the second. The pieces that have the same direction twice are 0. And $2x$ once with minus and once with plus also makes 0.

![Figure 4. The height goes twice through the mill. On both ways 2x comes out, but the order of the steps is different.](figs/04-en.svg)

With any height $f$ it goes the same way. The first piece is $f_x\,dx$. The machine takes the slope of this slope to the north, $f_{xy}$, and puts it in front of $dy\wedge dx$. The second piece is $f_y\,dy$. Here the slope of the slope to the east, $f_{yx}$, comes in front of $dx\wedge dy$. By Schwarz's theorem in Chapter 6 these two numbers are equal, $f_{xy}=f_{yx}$, if the second slopes are continuous. But the order of the two steps turns the sign. So the pair cancels. For forms with more letters one does the same with each pair of directions, and therefore

$$d(d\omega)=0$$

for every form $\omega$ whose second slopes are continuous. This sounds like the sentence from Tale 16.1, that the edge of an edge is empty. How the two belong together, Tale 16.6 will show. Chapter 15 met the same thing as two separate facts: the curl of a gradient is 0, and the divergence of a curl is 0.

| Start with | Once through | Twice through |
|---|---|---:|
| a height $f$ | its slopes | no turning, $0$ |
| a wind | its turning | no sources, $0$ |

## Two words for the drawer

If the drawer stays empty, so if $d\omega=0$, then $\omega$ is called **closed**. If $\omega$ itself has come out of the mill, so if $\omega=d\eta$ for some form $\eta$, then it is called **exact**. Professor Abel said the two words while he dried the drawer, and he added that in everyday life they mean something else. This closed has nothing to do with the closed sets of Chapter 2, and an exact form is not more precise than another.

By the calculation just done, each exact form $d\eta$ is closed, as long as the second slopes of $\eta$ are continuous. This makes a quick test. The form $y^2dx+x\,dy$ with which the cat paid its bill gives $(1-2y)\,dx\wedge dy$. That is not 0, so it did not come from any height. In Tale 16.2 two roads were needed to see this, and now one turn of the crank is enough.

![Figure 5. Every form from the mill is closed. Whether there is something in the ring round it is still open.](figs/05-en.svg)

And what does the machine do with a product $\alpha\wedge\beta$? As in the product rule of volume N1, it works once on the first factor and once on the second. But if $\alpha$ waits for one step, the second piece gets a minus:

$$d(\alpha\wedge\beta)=d\alpha\wedge\beta-\alpha\wedge d\beta.$$

The reason is the place of the new step. The machine puts it in at the front. To get to the second factor it must pass the step for which $\alpha$ waits, and that is one change of places. If $\alpha$ waits for $k$ steps, there are $k$ changes of sign. Before a height there is nothing to pass, and the plus stays.

Alice tried it with $\alpha=x\,dy$ and $\beta=z\,dx$. The product is $xz\,dy\wedge dx=-xz\,dx\wedge dy$, and the machine makes $-x\,dx\wedge dy\wedge dz$ of it. On the other side $d\alpha\wedge\beta$ is $dx\wedge dy\wedge z\,dx=0$, and $\alpha\wedge d\beta$ is $x\,dy\wedge dz\wedge dx=x\,dx\wedge dy\wedge dz$. With the minus in front of it the two sides agree.

## The road so far

![Figure 6. From three labels to one machine.](figs/06-en.svg)

On the list Sevlumma changed the 3 into a 1. Oliver pulled two of the labels off and then did not know which, and so he stuck them on again. Alice wrote on the paper bag:

::: {.verse}
**Ground Twice**

| A miller put the flour back
|     And ground it one time more.
| Out came a nothing, clean and white.
|     He swept it from the floor.
|
| First east, then north, or round about,
|     The slopes of slopes agree.
| The steps do not: they turn the sign,
|     And nothing's left to see.
|
| The edge of beds, the edge of nets
|     Has got no edge at all,
| And when the mill has ground things twice,
|     No flour is left to fall.
:::

Then the mill stood clean in the cupboard. But everything that had gone through it that night had been written in straight directions: east, north, up. The net bulges, the glacier is round, and the mountain outside keeps to no direction at all. How does one add up a form on a thing that is bent?

## The mathematical secret

> **Exterior derivative:** for $\omega=\sum_I a_I\,dx_I$ is $d\omega=\sum_I da_I\wedge dx_I$. From a $k$-form comes a $(k+1)$-form. For a function $f$ it is the differential $df$.
>
> **In space:** $df$ has the numbers of $\nabla f$. $d(P\,dx+Q\,dy+R\,dz)$ has the numbers of $\nabla\times(P,Q,R)$. $d(P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy)=(P_x+Q_y+R_z)\,dx\wedge dy\wedge dz$.
>
> **In the plane:** $d(P\,dx+Q\,dy)=(Q_x-P_y)\,dx\wedge dy$.
>
> **Twice is nothing:** if the second slopes are continuous, then $d(d\omega)=0$.
>
> **Product:** for a $k$-form $\alpha$ is $d(\alpha\wedge\beta)=d\alpha\wedge\beta+(-1)^k\,\alpha\wedge d\beta$.
>
> **Closed:** $d\omega=0$. **Exact:** $\omega=d\eta$ for some $\eta$. If the second slopes of $\eta$ are continuous, the exact form $d\eta$ is closed.

Here $P_x$ is a short way to write the slope $\dfrac{\partial P}{\partial x}$, and the sum over $I$ goes over the lists of directions from Tale 16.3. The functions $a_I$ need continuous slopes, so that the machine can work at all. In the line for space the numbers of a 1-form are read in the order $dx,dy,dz$, and those of a 2-form in the order $dy\wedge dz$, $dz\wedge dx$, $dx\wedge dy$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The machine $d$ | One mill with three labels | Get slopes, turning and sources from one rule |
| The new step | Once round a small square | Understand what comes out |
| $d(d\omega)=0$ | The flour is put in again | Know that a gradient does not turn |
| Closed | The drawer stays empty | Test whether a height is possible |
| Exact | It has come out of the mill | Get the sum along a road as last height minus first height |
| Product rule | The new step has to pass | Take derivatives of products of forms |

## Think about it

1. Put $xy\,dz+z\,dx$ into the machine. Write the answer with $dy\wedge dz$ and $dz\wedge dx$.
2. Is $yz\,dx+xz\,dy+xy\,dz$ closed? Is it exact?
3. In Tale 16.2 the form $y^2dx+x\,dy$ gave $\frac{13}{15}$ on the bent path $(t,t^2)$ and $\frac56$ on the straight one. Add up $d(y^2dx+x\,dy)$ on the piece of land between the two paths. What do you notice?

::: {.answers}
**Answers.** 1. From $xy\,dz$ comes $y\,dx\wedge dz+x\,dy\wedge dz$, and from $z\,dx$ comes $dz\wedge dx$. Together $x\,dy\wedge dz+(1-y)\,dz\wedge dx$. 2. It is exact, because it comes from $xyz$. So it is also closed, without any further calculation. 3. Between the paths $y$ runs from $x^2$ to $x$, and $1-2y$ gives $\int_0^1(x-x^2-x^2+x^4)\,dx=\frac12-\frac23+\frac15=\frac1{30}$. And $\frac{13}{15}-\frac56=\frac1{30}$ as well. If one goes out on the bent path and back on the straight one, one goes round this piece of land counterclockwise, and that is Green's theorem from Chapter 13.
:::

## History notes

**Lunch in Hamburg.** In the summer of 1934 Shiing-Shen Chern came to Hamburg to study. He attended the seminar of Erich Kähler on exterior differential systems, for which Kähler had just published a booklet about the theory of Élie Cartan. Chern later wrote that it was from Kähler that he learned the exterior differential calculus. He wrote down one more thing: "We had frequent lunches together at the restaurant Curio Haus near the Seminar." What was on the plates is not recorded.

*Source: J. J. O'Connor and E. F. Robertson, "Erich Kähler", MacTutor History of Mathematics.*
