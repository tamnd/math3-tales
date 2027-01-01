---
title: The Missing Edges
form: 2
quote: "Contents: everything except a rabbit, a piano and my other glove."
by: "A label in the porter's own hand"
---

On Saturday the shortest label in the room was a single $3$. It hung on a sheet that lay flat on the floor, on the edges $e_1$ and $e_2$. What this sheet did not have was edge $3$, and so the porter had written that. In his opinion it was the shortest description of a sheet that there has ever been.

The sheet $13$ got a $2$ in the same way, and the sheet $23$ got a $1$. Then came the parcel without edges, which is no more than a corner. It lacked all three edges, so the porter had to write all three, and for this he needed the last large label after all.

Then it was the turn of the leaning sheet from Tuesday, with the label $1,3,6$. It is a mixture of all three kinds, so a mixture is missing from it: once edge $3$, three times edge $2$ and six times edge $1$. Oliver set up a rod for it with the ends at $(0,0,0)$ and $(6,3,1)$. He had expected it to stand on the sheet like a mast. It leaned to one side, and Euclid, who had tried to sit in its shadow, got up and left.

Which rod belongs to a leaning sheet, and what does it tell about the sheet?

![Figure 1. Three sheets and what each of them lacks. The parcel without edges, a corner and nothing else, lacks all three.](figs/01-en.svg)

## A sign for what is missing

A label of missing edges has to answer a question of Thursday, too: in which order? The sheet and its missing edge together make the full box $e_{123}$, and we ask that they make it with a plus. The sheet $12$ with edge $3$ behind it is $123$, and everything is in order. In the row $2,3,1$ two threads cross, and the sign is plus again. But in the row $1,3,2$ there is one crossing, and the product is $-e_{123}$. So the sheet $13$ needs edge $2$ with a minus.

| Sheet | Row with the missing edge | Crossings | Missing part |
|---|---|---:|---:|
| $e_{12}$ | $1,2,3$ | 0 | $e_3$ |
| $e_{13}$ | $1,3,2$ | 1 | $-e_2$ |
| $e_{23}$ | $2,3,1$ | 2 | $e_1$ |

The missing part of a parcel $\alpha$ is written $\star\alpha$ and called its **Hodge star**. For a mixture one takes the missing parts one by one. So the leaning sheet has

$$\star(1\,e_{12}+3\,e_{13}+6\,e_{23})=1\,e_3-3\,e_2+6\,e_1=(6,-3,1).$$

Oliver had forgotten the minus. He moved the end of the rod from $(6,3,1)$ to $(6,-3,1)$, and now it stood upright on the sheet.

"Upright" is a word for a ruler, and all week we had done without one. Our three edges could look as they liked. For the star this is not enough. What the sheet $12$ lacks is the third edge, and if somebody chooses a third edge that leans, the sheet lacks a leaning rod. So from here on $e_1,e_2,e_3$ have the length $1$ and stand at right angles to each other. Then two arrows make a right angle if their inner product is $0$, and the rod passes the test with both edges of the sheet:

$$6\cdot1-3\cdot2+1\cdot0=0,\qquad 6\cdot0-3\cdot1+1\cdot3=0.$$

There is a reason for this. On Thursday an edge $w=(x,y,z)$ and this sheet had the product $(6x-3y+z)\,e_{123}$. The number in front is the inner product of $w$ and the rod. The edges of the sheet lie in its own plane, where the product is $0$, and so the rod is at a right angle to them. We know this rod from the first volume, where it was called the **cross product** $u\times v$.

![Figure 2. The leaning sheet with Oliver's first rod and with the right one. The difference is one minus.](figs/02-en.svg)

## How large is the sheet?

If the length $1$ is a metre, one may also ask how large the leaning sheet is in square metres. Alice took the base and the height. The edge $u=(1,2,0)$ has the square length $1+4=5$, the edge $v=(0,1,3)$ has $1+9=10$, and the inner product is $u\cdot v=2$. Part of $v$ runs along $u$, and by Pythagoras only the rest is height. Its square is $10-\frac{2^2}{5}$. Base times height, squared, is

$$5\cdot\Bigl(10-\frac{2^2}{5}\Bigr)=5\cdot10-2^2=46.$$

![Figure 3. The sheet, flat on the table. The height is what remains of v when the part along u is taken away.](figs/03-en.svg)

The area is $\sqrt{46}$, a little less than $6.8$. The number $46$ is itself a determinant, of a table that knows only lengths and angles. It is called the **Gram determinant**:

$$\det\begin{pmatrix}u\cdot u&u\cdot v\\v\cdot u&v\cdot v\end{pmatrix}=\det\begin{pmatrix}5&2\\2&10\end{pmatrix}=46.$$

Meanwhile Oliver had not calculated at all. He had squared the label. The three shadows of the sheet have the areas $1$, $3$ and $6$, and $1+9+36=46$. "Pythagoras," he said, "with carpets." Alice wanted a reason, and there is one for every sheet.

Write out $(u\cdot u)(v\cdot v)-(u\cdot v)^2$ in coordinates. Each inner product is a sum over the places $1,2,3$, so in each term of the result two places meet. If they are the same place $i$, the terms are $u_i^2v_i^2-u_i^2v_i^2=0$. Two different places $i,j$ give

$$u_i^2v_j^2+u_j^2v_i^2-2\,u_iv_i\,u_jv_j=(u_iv_j-u_jv_i)^2,$$

and in the bracket stands the rule from the cover of the porter's book. So the square of an area is the sum of the squares of its shadows. The calculation is the same for more than three places. For a single edge the rule is the old Pythagoras, and for boxes it holds with the larger determinants, which we take on trust here.

The rod $(6,-3,1)$ has the same three numbers, only in another order and with another sign. Its length is $\sqrt{46}$, too. So the rod tells two things: how the sheet leans, and how large it is.

![Figure 4. The squares of the three shadows, 1, 9 and 36. Together they are the 46 of the sheet.](figs/04-en.svg)

::: {.verse}
**Three Shadows**

| The shadow below has the area one,
| The shadow on one wall has three,
| The third, on the other, has six. When that's done,
| Then square them and add, and you'll see:
|
| It's one and it's nine and it's thirty-six more,
| And forty and six is the sum.
| Now square the sheet's area, measured before:
| To forty and six you will come.
:::

## Which side is up

If one names the edges of the sheet in the other order, the label becomes $-1,-3,-6$, and the rod points down. The area is the same. Which of the two sides is "up"? The sheet does not know. We have decided it when we said that $e_{123}$ shall have the plus, and not $e_{213}$.

Such a decision is called an **orientation**. There are two. Each full box is a number times $e_{123}$, and apart from $0$ this number lies above $0$ or below it. Whoever chooses the other half as the plus turns every rod round. So the star needs two things that the wedge did not need: a ruler with right angles, and a full box that counts as plus.

## Where no rod will do

By noon Alice had a rule for the wall: *each sheet has one rod at a right angle.* Then the box with the four edges came back from Number Eight, with a request for a new label. What is missing from the sheet $12$, if the full box is $1234$?

The porter wrote $34$, and that is a sheet.

![Figure 5. Four edges as four dots. What is missing from a pair is the other pair.](figs/05-en.svg)

There are two edges too many for one rod, and both are at right angles to $e_1$ and $e_2$. So a sheet in four dimensions has a whole plane of directions at right angles to it, and no rod among them is better than the others. Alice's rule is a rule for space only. From $n$ edges a sheet lacks $n-2$, and this is one edge only if $n=3$.

| Edges in the full box | Missing from $e_{12}$ |
|---:|---|
| 2 | nothing, the number $1$ |
| 3 | the rod $e_3$ |
| 4 | the sheet $e_{34}$ |
| 5 | the box $e_{345}$ |

The signs are as before. In the row $1,3,2,4$ there is one crossing, so $\star e_{13}=-e_{24}$. And yesterday's label without a sheet, $e_{12}+e_{34}$, lacks $e_{34}+e_{12}$, which is the same label again.

If one writes down what is missing from the missing part, one should have the parcel again. Nearly so. The two parts stand once in one order and once in the other, and with $k$ and $n-k$ edges this makes $k(n-k)$ crossings. In space the number is $0$ or $2$, and everything returns as it was. In four dimensions a single edge has $1\cdot3=3$ crossings and comes back with a minus.

## The road so far

![Figure 6. From a label with a 3 to the star.](figs/06-en.svg)

The porter found the new way of writing so good that he used it for his lunch. On the tin he wrote *No cheese, no ham, no egg*, and Oliver, who was hungry, had to think for a long time before he knew that there was nothing to hope for.

::: {.verse}
**What Is Not in It**

| The label says: there is no three.
| Then one and two are here with me.
| But if the full box numbers four,
| Then one and two need one edge more.
|
| A label of the missing part
| Must name the full box from the start.
| Then one short word on what is not
| Will tell you all that you have got.
:::

Nobody counts on a Sunday. But on Sunday there are bread rolls, and they come in a paper bag. In a bag there is no first and no second roll, and two of the same kind are welcome. What remains of a week full of plus and minus if the order does not count at all?

## The mathematical secret

> **Inner product of parcels:** in a real space with an inner product, $\langle u_1\wedge\cdots\wedge u_k,\;v_1\wedge\cdots\wedge v_k\rangle$ is the determinant of the numbers $\langle u_i,v_j\rangle$. For an orthonormal basis the parcels $e_S$ have length $1$ and are at right angles to each other.
>
> **Volume:** the square of the $k$-dimensional volume of the box on $v_1,\ldots,v_k$ is the Gram determinant $\det\,(\langle v_i,v_j\rangle)$. It is also the sum of the squares of all $k$ by $k$ determinants of the coordinates.
>
> **Orientation:** the choice of one half of the line $\Lambda^nV$ without $0$. Then $\mathrm{vol}=e_1\wedge\cdots\wedge e_n$ is the same for each orthonormal basis of this half.
>
> **Hodge star:** the linear map $\star$ from $\Lambda^kV$ to $\Lambda^{n-k}V$ with $\alpha\wedge\star\beta=\langle\alpha,\beta\rangle\,\mathrm{vol}$. For $\beta=e_S$ this is the rule of the missing edges: of all the kinds in $\alpha$ only $S$ makes the full box with them. The star keeps lengths, and $\star\star\alpha=(-1)^{k(n-k)}\alpha$.
>
> **Cross product:** in dimension $3$ one has $\star(u\wedge v)=u\times v$. Its length is the area of the sheet.

All this needs real numbers and an inner product. The star also needs the orientation, and with the other one it changes its sign.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $\star\alpha$ | A label with the edges that are missing | Write a large parcel as a small one |
| Gram determinant | A table of lengths and angles | Get an area without coordinates |
| Squares of the shadows | $1+9+36=46$ | Get an area from the label |
| Orientation | Which full box counts as plus | Decide what is up |
| Cross product | A rod that stands on the sheet | Know slope and area, in space only |

## Think about it

1. Find the area of the sheet on $(1,1,1)$ and $(1,0,-1)$ in two ways, with the Gram determinant and with the label.
2. In four dimensions, what are $\star e_1$ and $\star e_{24}$?
3. Alice says: if a sheet is doubled in both edges, its rod becomes twice as long. Is she right?

::: {.answers}
**Answers.** 1. The square lengths are $3$ and $2$, and the inner product is $1+0-1=0$, so the Gram determinant is $6$. The label is $-1,-2,-1$, and $1+4+1=6$. The area is $\sqrt6$. 2. $\star e_1=e_{234}$. In the row $2,4,1,3$ three threads cross, so $\star e_{24}=-e_{13}$. 3. No, four times. The rod is as long as the area is large, and the area takes a factor $2$ from each edge.
:::

## History notes

**Armed neutrality.** In 1930 William Hodge published a paper on integrals on surfaces and their higher relatives. Solomon Lefschetz, whose methods he had used, insisted in public that it was wrong, and demanded in a letter that Hodge should withdraw it. In May 1931 the two met in Max Newman's rooms in Cambridge. After a long discussion the state was "armed neutrality", and Hodge had an invitation to Princeton. There he needed a whole month to convince Lefschetz. Then Lefschetz admitted his error in public and praised the work. The star of our tale bears Hodge's name.

*Source: J. J. O'Connor and E. F. Robertson, "William Vallance Douglas Hodge", MacTutor.*

**At the bellows.** Élie Cartan was the son of a blacksmith from the village of Dolomieu in the French Alps. He used the algebra of Grassmann for expressions that one can integrate, the differential forms, and in 1899 he gave the first formal definition of them. They are alternating rules, one at each point of a space. When he was a professor he built a house in his village. He did research there in the holidays, and sometimes he went to the family smithy and helped his father and his brother to blow the bellows.

*Source: J. J. O'Connor and E. F. Robertson, "Élie Joseph Cartan", MacTutor.*
