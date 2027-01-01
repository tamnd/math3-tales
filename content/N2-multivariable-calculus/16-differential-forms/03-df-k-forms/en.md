---
title: Swap the Two Steps
form: 2
quote: "Our area is open daily. In the other direction it is closed."
by: "Sign at the entrance to a car park"
---

*Cake for shovelling: minus 2.65 slices.* So it said on the receipt that Oliver got from Sevlumma, with a stamp.

In the afternoon Oliver had cleared a piece of the flat roof of the woodshed. One slice of cake for each square metre had been agreed. He had already eaten one slice, as an advance, and now he read that there were not 2.65 slices coming to him. He owed them. With the slice that was inside him already, he owed 3.65.

"The receipt is right," said Sevlumma, who had checked it again. "It is the order that Oliver has written down that is not."

How can an area be right and still have the wrong sign?

## Two steps and a piece of roof

Oliver had described his piece of roof as one does on a map. One starts at the chimney and gives two steps along the two edges. The rest is a parallelogram. One edge was the step $\mathbf u=(2,\,0.5)$, 2 metres to the east and half a metre to the north, and the other $\mathbf v=(0.7,\,1.5)$.

Alice calculated the area with paper and scissors. Round the piece of roof fits a rectangle of 2.7 by 2 metres, so $5.4$ square metres. From it one cuts off what does not belong to the piece: two triangles at the edge $\mathbf u$, which together are $2\cdot0.5=1$, two at the edge $\mathbf v$, which together are $0.7\cdot1.5=1.05$, and two small rectangles of $0.7\cdot0.5=0.35$ each. There remains $5.4-1-1.05-0.7=2.65$.

![Figure 1. The piece of roof in its rectangle. What is pale is cut off, and 2.65 square metres are left.](figs/01-en.svg)

The eater for two steps does it without scissors. Its name is $dx\wedge dy$, spoken "d x wedge d y". It takes two steps, and from each it reads the two numbers that $dx$ and $dy$ know from Tale 16.2. Then it multiplies crosswise and takes the difference:

$$(dx\wedge dy)(\mathbf u,\mathbf v)=2\cdot1.5-0.5\cdot0.7=3-0.35=2.65.$$

But Oliver had written $\mathbf v$ down first and $\mathbf u$ after it. Then the same calculation says $0.7\cdot0.5-1.5\cdot2=-2.65$. The eater has read which step comes first. If one has to turn counterclockwise to get from the first step to the second, it says plus, and if clockwise, minus. So the number without its sign is the area, and the sign tells the order.

![Figure 2. Twice the same piece of roof. On the left one turns from the first step to the second counterclockwise, on the right clockwise.](figs/02-en.svg)

::: {.verse}
**Paid Work**

| He shovelled snow till supper time
|     And came to fetch his cake.
| The second step was written first:
|     Now he has cake to bake.
|
| "Then shall I put the snow back up?"
|     Said he, and took the spade.
| The two steps only had to swap,
|     And promptly he was paid.
:::

## Why there has to be a sign

"Couldn't the eater just say the area without any sign?" asked Oliver, while he put the cake on his plate.

Alice tried out what such a thing would have to be able to do. First, it must be fair to each of the two steps, as the eaters for one step are. If one step is twice as long, the piece is twice as large, and if a step is put together from two steps, the two numbers are added. Second, the same step taken twice must give 0, because such a roof has no width, and no snow lies on it.

| First step | Second step | $dx\wedge dy$ says |
|---|---|---:|
| $\mathbf u$ | $\mathbf v$ | $2.65$ |
| $\mathbf v$ | $\mathbf u$ | $-2.65$ |
| $2\mathbf u$ | $\mathbf v$ | $5.3$ |
| $\mathbf u$ | $\mathbf u+\mathbf v$ | $0+2.65=2.65$ |
| $\mathbf u$ | $\mathbf u$ | $0$ |

From these two wishes the sign follows by itself. Take the step $\mathbf u+\mathbf v$ twice. The answer must be 0. But because the eater is fair, it can be opened up into four answers: $\mathbf u$ with $\mathbf u$, $\mathbf u$ with $\mathbf v$, $\mathbf v$ with $\mathbf u$, and $\mathbf v$ with $\mathbf v$. The first and the last are 0. So the two in the middle together are 0 as well, and one is the other with minus. It also goes the other way: if swapping changes the sign, then the same step twice has to be a number that is equal to its own opposite, and only 0 is that.

In Chapter 12 of volume A2 a storekeeper had to measure sheets of copper, and he came upon the same two wishes. What is new here is that at each place of the land another number may stand in front.

## Three shadows

In space there are more directions, and there a piece can lean. Sevlumma drew a small piece of a net, with the two steps $(1,2,0)$ and $(0,1,3)$: east, north, up. Three eaters can look at it. Each knows only two directions, and it measures the shadow that the piece throws on a wall or on the floor.

| Eater | Reads from the steps | Calculates | Says |
|---|---|---|---:|
| $dy\wedge dz$ | north and up: $(2,0)$, $(1,3)$ | $2\cdot3-0\cdot1$ | $6$ |
| $dz\wedge dx$ | up and east: $(0,1)$, $(3,0)$ | $0\cdot0-1\cdot3$ | $-3$ |
| $dx\wedge dy$ | east and north: $(1,2)$, $(0,1)$ | $1\cdot1-2\cdot0$ | $1$ |

![Figure 3. The leaning piece of net and its shadows: 6 on the left wall, 1 on the floor, and on the right wall 3, with the minus of its order.](figs/03-en.svg)

The minus in the middle comes from the order again. In $dz\wedge dx$ the height is read first, and the other order, $dx\wedge dz$, would say $+3$. One writes it this way because east, north, up and then east again go round in a circle. In this order the three numbers $(6,-3,1)$ are the cross product of the two steps, and this is the arrow that stands at right angles to the piece.

Now let water flow through the net, $P$ metres in each second to the east, $Q$ to the north and $R$ upwards. In Chapter 15 one had to find out how much of it goes through a piece. Now this is an eater for two steps that weighs the three shadows:

$$P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy.$$

If the water flows with $(1,1,1)$, one metre in each second in each of the three directions, it says $6-3+1=4$. So in each second 4 cubic metres go through this piece. Professor Abel, who had been sweeping up crumbs until now, nodded at the line. He called such a thing a **form of degree 2**, or a **2-form**, and the little roof between the letters the **wedge product**.

## How many kinds there are

"And three steps?" asked Alice. Three steps from one corner span a box that leans, and $dx\wedge dy\wedge dz$ gives its volume, with a sign. It multiplies each number of the first step by the shadow that the other two steps throw when that direction is left out. Take as first step $(1,1,1)$, the way of the water in one second, and after it the two steps of the net. The shadows are already in the table:

$$1\cdot6+1\cdot(-3)+1\cdot1=4.$$

That is the 4 from before, and it has to be. The water that goes through the net in one second fills just this leaning box.

Now one can count the kinds. Each **building block** for $k$ steps, such as $dx\wedge dy$ for two, chooses $k$ different directions, and the order only makes a sign. A **form of degree $k$** is a sum of building blocks with a number in front of each, and the numbers may change from place to place, like $P$, $Q$ and $R$ in the stream.

![Figure 4. The kinds in two, three and four directions. Each box stands for a choice of directions, and the empty box chooses none.](figs/04-en.svg)

In space there are 1, 3, 3 and 1 kinds. Therefore one could think for a long time that turning is an arrow: it has three numbers, one for each pair of directions, and an arrow has three numbers too. In a land with four directions there are six pairs, and an arrow has four numbers. There the turning can no longer be drawn as an arrow, but as a form it can be written down without trouble.

For four steps in space there is no kind at all, because nobody can choose four different directions out of three. Every fair eater for four steps says 0 there. Each of the four steps can be put together from pieces to the east, to the north and up. If one opens all of them up, each answer stands for four pieces in only three directions. So one direction comes twice, and the answer is 0.

## Brackets, with the order kept

The sign $\wedge$ also multiplies whole lines. If $\alpha$ and $\beta$ are two eaters for one step, then $\alpha\wedge\beta$ takes two steps. It lets $\alpha$ read the first and $\beta$ the second, and subtracts the same with the steps swapped:

$$(\alpha\wedge\beta)(\mathbf u,\mathbf v)=\alpha(\mathbf u)\,\beta(\mathbf v)-\alpha(\mathbf v)\,\beta(\mathbf u).$$

With $dx$ and $dy$ this is the crosswise calculation on the roof. For longer lines one opens the brackets as in school and only has to remember two things: $dx\wedge dx=0$, and $dy\wedge dx=-dx\wedge dy$. For example

$$(y\,dx+x\,dy)\wedge(dx-dy)$$

has four products. Two of them have the same direction twice and are 0. There remain $-y\,dx\wedge dy$ and $x\,dy\wedge dx=-x\,dx\wedge dy$, so together $-(x+y)\,dx\wedge dy$. Alice tested it at the place $(2,1)$, where the lines are $dx+2\,dy$ and $dx-dy$, with the steps $(1,0)$ and $(0,1)$. The first line says 1 and 2, the second 1 and $-1$, and $1\cdot(-1)-2\cdot1=-3$. That is $-(2+1)$.

![Figure 5. The four products. On the diagonal is the same direction twice, and there it is 0. Below on the left the two letters are put in order, and that makes a minus.](figs/05-en.svg)

Oliver wanted to note as a rule that anything multiplied by itself is 0. For 1-forms this is true. With four directions Alice found a 2-form that does not obey. Take $\alpha=dx_1\wedge dx_2+dx_3\wedge dx_4$, where the small numbers name the four directions. Each piece multiplied by itself has a direction twice and is 0. But the first piece times the second remains, and also the second times the first. To bring $dx_3\wedge dx_4$ past $dx_1\wedge dx_2$ takes four swaps, and four times minus is plus. So both products are the same, they do not cancel, and $\alpha\wedge\alpha=2\,dx_1\wedge dx_2\wedge dx_3\wedge dx_4$.

## The road so far

![Figure 6. From a piece of roof to forms for any number of steps.](figs/06-en.svg)

Sevlumma crossed out the minus, and under it there was room on the receipt:

::: {.verse}
**Two Steps**

| Two steps from one point span a piece,
|     Their order makes the sign.
| But if the two are both the same,
|     The piece is just a line.
|
| In space a leaning piece will throw
|     Its shadows, three in all.
| One lies upon the kitchen floor,
|     And one on either wall.
|
| You open brackets as in school,
|     But keep this in your head:
| Whoever swaps two single steps
|     Turns black ink into red.
:::

Now they had things that wait for one step, and things that wait for two. But on the label, which still lay on the table with its few words, there was the small $d$ between them. Out of a thing for one step it makes a thing for two. Where does it get the second step from?

## The mathematical secret

> **Building blocks in the plane:** $(dx\wedge dy)(\mathbf u,\mathbf v)=u_1v_2-u_2v_1$.
>
> **In $n$ directions:** for a list $I=(i_1,\dots,i_k)$ with $i_1<\dots<i_k$ is $dx_I=dx_{i_1}\wedge\dots\wedge dx_{i_k}$. Of $k$ steps it reads the rows $i_1,\dots,i_k$ and takes the determinant.
>
> **$k$-form:** $\omega=\sum_I a_I\,dx_I$, where the $a_I$ are functions. There are $\binom nk$ kinds. A **0-form** is a function.
>
> **Rules:** $\omega$ is linear in each step. If two steps are swapped, the sign changes. If two steps are equal, it says 0.
>
> **Wedge product:** open the brackets, with $dx_i\wedge dx_i=0$ and $dx_j\wedge dx_i=-dx_i\wedge dx_j$. For a $k$-form $\alpha$ and an $l$-form $\beta$ is $\beta\wedge\alpha=(-1)^{kl}\,\alpha\wedge\beta$.
>
> **In space:** $(P\,dy\wedge dz+Q\,dz\wedge dx+R\,dx\wedge dy)(\mathbf u,\mathbf v)=(P,Q,R)\cdot(\mathbf u\times\mathbf v)$.

The sign $\sum_I$ means: add up over all lists $I$ of $k$ directions that grow from left to right. The number $\binom nk$, read "n choose k", counts these lists. The sign $(-1)^{kl}$ comes from counting swaps: each of the $l$ pieces of $\beta$ must move past $k$ pieces of $\alpha$, and this makes $k\cdot l$ swaps of neighbours. For $k=l=2$ there are four swaps, as with Alice's $\alpha$. The determinant is the signed area or the signed volume from volume A1.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $dx\wedge dy$ | The piece of roof with a sign | Measure a piece between two steps |
| Same step twice | A roof without width | Find the zeros when opening brackets |
| Three shadows | The leaning piece of net | Say how much goes through it |
| $k$-form | Building blocks with numbers in front | Add up on roads, surfaces and in space |
| Kinds | $1,3,3,1$ | Know when a form can be drawn as an arrow |
| Wedge product | Brackets with the order kept | Build larger forms from small ones |

## Think about it

1. The steps are $(1,2,3)$ and $(0,1,-1)$. What does $dx\wedge dz$ say? Which direction does it not look at?
2. Open the brackets: $(dx+2\,dy)\wedge(3\,dx-dy)$.
3. How many kinds of 3-forms are there in five directions, and why are there just as many kinds of 2-forms?

::: {.answers}
**Answers.** 1. It reads $(1,3)$ and $(0,-1)$ and says $1\cdot(-1)-3\cdot0=-1$. It does not look at the second direction, north. 2. There remain $-dx\wedge dy$ and $6\,dy\wedge dx=-6\,dx\wedge dy$, together $-7\,dx\wedge dy$. 3. There are $\binom53=10$. Whoever chooses three out of five directions leaves two lying there, so each choice of three belongs to one choice of two.
:::

## History notes

**The second step.** Hermann Grassmann was a school teacher, and in 1844 he published a book on the "theory of extension", in German *Ausdehnungslehre*. In it he let elements run through changes: "If two different rules of change are applied", the elements form "a system of the second step", and with a third rule one comes to the third step. Möbius did not understand the significance of this, and declined to write a review. The book was largely ignored, and a new version in 1862 fared no better. Later its methods came to life again, among others with Élie Cartan.

*Source: J. J. O'Connor and E. F. Robertson, "Hermann Günter Grassmann", MacTutor History of Mathematics.*
