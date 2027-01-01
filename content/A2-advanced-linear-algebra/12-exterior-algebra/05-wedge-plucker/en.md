---
title: A Label for a Plane
form: 2
quote: "Found: one label, in good order. The owner is asked to describe the parcel."
by: "A notice in the lift"
---

By ten o'clock the porter had looked behind every sheet on the shelf, and Euclid had looked with him, from above. Then he began with the boxes, in case it was hiding in one of them. The label said $1,0,0,0,0,1$. Six numbers belong to a sheet in a space with four edges, and they stand in the order of Tuesday: $12,13,14,23,24,34$.

"One can build it," said Alice. She had begun to like labels. On Tuesday they had made a label out of each sheet, so why not a sheet out of each label? If the old sheet was lost, one could cut a new one, and nobody would know. Oliver had his doubts, but only because he would have to do the cutting.

Professor Abel advised her to practise on a label whose sheet is known. What does a label still know about its sheet? And does every label have one?

![Figure 1. The lift, the label, and two who look for the sheet.](figs/01-en.svg)

## One plane, many sheets

Alice took the label $1,3,6$ from Tuesday. Its sheet had the edges $u=(1,2,0)$ and $v=(0,1,3)$. But these are not the only edges that one can find in this plane. She cut three more sheets out of the same plane and wrote a label for each.

| First edge | Second edge | Label |
|---|---|---|
| $u=(1,2,0)$ | $v=(0,1,3)$ | $1,3,6$ |
| $u+v=(1,3,3)$ | $v=(0,1,3)$ | $1,3,6$ |
| $2u=(2,4,0)$ | $v=(0,1,3)$ | $2,6,12$ |
| $u+v=(1,3,3)$ | $u-v=(1,1,-3)$ | $-2,-6,-12$ |

The second sheet has another shape and the same label. So a label does not know its edges. It knows the plane and the sense of turning, and it knows how large its sheet is in comparison with others in the same plane. That is all. The third and the fourth have another label, but only by a factor. We can find this factor as on Wednesday. In this plane $u$ and $v$ can play the parts of $e_1$ and $e_2$. Then $u+v$ has the numbers $1,1$, and $u-v$ has $1,-1$. It is as if a press with these two rows had made the new sheet out of the old one, and its determinant is $-2$.

$$(u+v)\wedge(u-v)=\det\begin{pmatrix}1&1\\1&-1\end{pmatrix}u\wedge v=-2\,u\wedge v$$

![Figure 2. Three of the four sheets, seen from straight above their plane. The one with $2u$ and $v$ is left out. Their labels are 1, 1 and −2 times the label 1, 3, 6.](figs/02-en.svg)

It also goes the other way. If two labels differ only by a factor that is not $0$, then their sheets lie in one plane. For on Thursday the label itself told us which rods lie in the plane: those $w$ whose product with it is $0$. A factor changes nothing in this question.

This is what a label is good for. If one person gives a plane by $u$ and $v$, and another by $u+v$ and $u-v$, nobody sees from the edges that they mean the same plane. The labels show it at once. So the name of a plane is a label in which only the ratios count. It is the same with a recipe: one egg to three spoons of sugar is one cake, and two eggs to six spoons is the same cake, larger. The numbers of such a label are called the **Plücker coordinates** of the plane. One writes $p_{12}$ for the number in the place $12$, and so on.

## The way back

Now Alice wanted to go from the label $1,3,6$ back to a sheet, without looking at $u$ and $v$. Since many edges will do, she took the tidiest ones. The first number is $1$, so she looked for edges that begin like $e_1$ and $e_2$:

$$(1,0,a)\quad\text{and}\quad(0,1,c).$$

By the rule in the cover their label is $1,\ c,\ -a$. It must be $1,3,6$, so $c=3$ and $a=-6$. The sheet of $(1,0,-6)$ and $(0,1,3)$ has the right label. It is long and thin and nobody would buy it, but it is a sheet.

This works for each label with three numbers that are not all $0$. If the first number is not $1$, divide by it and multiply one edge by it in the end. If it is $0$, begin with another place. In ordinary space each label belongs to a sheet. Alice wrote this on the wall, and below it she wrote: *Hence every label has a sheet.*

She had not seen the gap between the two lines, and it was as wide as one edge.

## The sixth number

In the space with four edges the tidy edges have two free places each:

$$(1,0,a,b)\quad\text{and}\quad(0,1,c,d).$$

Their label has the numbers $p_{12}=1$, $p_{13}=c$, $p_{14}=d$, $p_{23}=-a$, $p_{24}=-b$, and at the end $p_{34}=ad-bc$.

She tried the sheet with the edges $(1,0,1,2)$ and $(0,1,3,1)$, whose label is $1,3,1,-1,-2,-5$. From the middle of the label one reads $c=3$, $d=1$, $a=1$, $b=2$. With that both edges are known, and the last number has not yet been asked. It is already fixed. It must be $ad-bc=1\cdot1-2\cdot3=-5$, and it is.

Then she took the label from the lift. The first number is $1$, and the next four are $0$. So $a,b,c,d$ are all $0$, the edges are $e_1$ and $e_2$, and the last number must be $0$. On the label it is $1$.

Alice calculated once more, from the other end this time. Then she went to the wall and crossed out the second line. There was no such sheet. The porter, who was halfway through the boxes, was told to stop looking. He answered that he would rather finish the shelf.

![Figure 3. Five numbers of the label give both edges. The sixth can only agree or disagree.](figs/03-en.svg)

::: {.verse}
**The Porter's Search**

| He looked on the shelf, he looked under the mat,
| He looked underneath (with permission) the cat,
| He opened nine boxes by quarter past one,
| And sheets with that label? He still had found none.
| He held up the label: "It's tidy and clean,
| The neatest description of nothing I've seen."
:::

## Three products

One does not want to build edges each time. Put the four numbers into the last one. With $a=-p_{23}$, $b=-p_{24}$, $c=p_{13}$ and $d=p_{14}$ the condition $p_{34}=ad-bc$ becomes $p_{34}=-p_{23}\,p_{14}+p_{24}\,p_{13}$. Bring everything to one side, and put back the first number $p_{12}$, which was $1$:

$$p_{12}\,p_{34}-p_{13}\,p_{24}+p_{14}\,p_{23}=0$$

This is the **Plücker relation**. Each product has two factors out of the label, so a common factor of the label comes out twice in front of everything, and the $0$ stays $0$. Therefore the test is good for each label with $p_{12}\neq0$. What if $p_{12}$ is $0$? Then the tidy edges begin in another place whose number is not $0$. If $p_{13}=1$, take $(1,a,0,b)$ and $(0,c,1,d)$. Their label has $p_{12}=c$, $p_{14}=d$, $p_{23}=a$, $p_{34}=-b$, and this time the last number to be settled is $p_{24}=ad-bc$. That is $p_{24}=p_{23}\,p_{14}+p_{34}\,p_{12}$, the same relation again. For example, the label $0,1,2,3,6,0$ gives $a=3$, $b=0$, $c=0$, $d=2$. The edges are $(1,3,0,0)$ and $(0,0,1,2)$, and $ad-bc=6$ agrees. The other places go in the same way.

So a label with six numbers, not all $0$, belongs to a sheet exactly if it passes this test.

It is easy to remember. Four edges can be divided into two pairs in three ways, and each way is one product. The middle one has the minus.

![Figure 4. Three ways to make two pairs out of four edges. They are the three products of the test.](figs/04-en.svg)

| Label | $p_{12}p_{34}$ | $-p_{13}p_{24}$ | $p_{14}p_{23}$ | Sum |
|---|---:|---:|---:|---:|
| $1,3,1,-1,-2,-5$ | $-5$ | $6$ | $-1$ | $0$ |
| $1,0,0,0,0,1$ | $1$ | $0$ | $0$ | $1$ |

Oliver found that he knew the second row. Yesterday there was a sum $\omega=e_{12}+e_{34}$ whose product with itself was not $0$, and its label is the one from the lift. This is no accident. Take any label with six numbers and wedge its sum $\omega$ with itself. Two kinds with a common edge give $0$. What remains is $12$ with $34$, $13$ with $24$ and $14$ with $23$, each in both orders. Sheets pass sheets for free, so each of the three comes twice. From $e_{13}\wedge e_{24}$ the threads give a minus, and from $e_{14}\wedge e_{23}$ a plus:

$$\omega\wedge\omega=2\,(p_{12}\,p_{34}-p_{13}\,p_{24}+p_{14}\,p_{23})\;e_{1234}$$

In the bracket stands the test. In space there is no test, because one needs four different edges to write it down. That was the gap in the wall.

## Why two sheets stay two

The label is the sum of two sheets, $e_{12}$ and $e_{34}$. In ordinary space a sum of two sheets is always one sheet again, or $0$. There, two planes through $0$ have a line in common. Cut both sheets anew, with the same labels, so that they share an edge $s$ on this line, like the two covers of a book. Then linearity does the rest:

$$s\wedge x+s\wedge y=s\wedge(x+y).$$

![Figure 5. Two sheets with a common edge s. Together they have the label of one sheet, the one on s and x + y.](figs/05-en.svg)

With four edges there is more room. The plane of $e_1,e_2$ and the plane of $e_3,e_4$ have only the point $0$ in common, as one sees from the coordinates: on the first plane the last two are $0$, and on the second the first two. So they have no edge that both could share, and the book has no spine. The sum stays two sheets, as the test has told us.

How many planes through $0$ are there in this space? Nearly all of them have tidy edges $(1,0,a,b)$ and $(0,1,c,d)$, so four numbers describe a plane. The count agrees with the label. It has six numbers, one is lost because only ratios count, and one because of the test. This leaves four.

## The road so far

![Figure 6. From a lonely label to a test for planes.](figs/06-en.svg)

At five o'clock the lift came down again and brought two sheets, one on $e_1,e_2$ and one on $e_3,e_4$. A note said that the sender had written one label for both, to save paper. The porter read it twice. Then he took a pair of scissors and cut the label in two.

::: {.verse}
**How to Read a Label**

| The first is a one, so begin with a one,
| And read off the four in the middle.
| The edges are found and the work is all done,
| And yet there is left half a riddle.
|
| The sixth has no word of its own to declare,
| For the others have settled the number.
| If it says what they say, then the sheet will be there.
| If not, then your label is lumber.
:::

On Saturday there were no large labels left, because six numbers need a lot of paper. The small ones had room for one word. So the porter began to note on each parcel only the edges that it did *not* have. Does one know a sheet if one knows what is missing?

## The mathematical secret

> **Subspaces and labels:** let $U$ have the basis $u_1,\ldots,u_k$. Another basis of $U$, made with the table of numbers $C$, has the wedge $\det C\;u_1\wedge\cdots\wedge u_k$, and $\det C\neq0$. If two such wedges differ only by a factor that is not $0$, they come from the same subspace.
>
> **Plücker coordinates:** the $k$ by $k$ determinants of a basis of $U$. They are not all $0$, and $U$ fixes them up to a common factor. So all labels of one subspace lie on one line through $0$ in $\Lambda^kV$.
>
> **Plücker relation:** a label $\omega=\sum_{i<j}p_{ij}\,e_i\wedge e_j$ is a single sheet $u\wedge v$ exactly if $p_{ab}\,p_{cd}-p_{ac}\,p_{bd}+p_{ad}\,p_{bc}=0$ for all $a<b<c<d$.
>
> **Short form:** if $1+1\neq0$, this says $\omega\wedge\omega=0$.

This holds over every field. For $n$ edges there is one relation for each choice of four. For $k>2$ there are relations of a similar kind with more products, which we take on trust here.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Label up to a factor | A recipe for one cake or for two | Give a plane a name |
| $\det C$ in front | Other edges, cut out of the same plane | Compare two sheets in one plane |
| Tidy edges | $(1,0,a,b)$ and $(0,1,c,d)$ | Read a sheet back from its label |
| Plücker relation | Four dots in two pairs, three ways | See if a label has a sheet |
| Common edge | Two covers of a book | Make one sheet out of two |

## Think about it

1. A plane in the space with four edges is spanned by $(1,1,0,0)$ and $(0,0,1,1)$. What is its label, and does it pass the test?
2. Which of these is a single sheet: $e_{12}+e_{13}+e_{14}$, or $e_{13}+e_{24}$? Find its two edges.
3. On the label $2,6,2,-2,-4,\ ?$ the last number has been eaten by a mouse. What was it, if the label belonged to a sheet?

::: {.answers}
**Answers.** 1. The label is $0,1,1,1,1,0$, and the test gives $0-1+1=0$. 2. The first. All three have the edge $e_1$ in common, so it is $e_1\wedge(e_2+e_3+e_4)$. For the second the test gives $0-1+0=-1$. 3. The test says $2\,p_{34}-6\cdot(-4)+2\cdot(-2)=0$, so $2\,p_{34}=-20$ and the number was $-10$. It is twice the label of our sheet, and thus the same plane.
:::

## History notes

**A space made of lines.** Julius Plücker became professor of physics in Bonn in 1847, and for years he studied magnets and glowing gases in glass tubes. From 1865 he worked on mathematics again. His last book, of 1868, is called "New geometry of space, based on the consideration of the straight line as a space element". In it the straight lines take the place of the points. Four numbers fix a line in space, and four numbers fixed our planes in the space with four edges. This is no accident, for both obey the same relation. So the lines of ordinary space form a space of four dimensions. Spaces with many dimensions were known before, but as a theory of coordinates. Ludwig Schläfli had written a whole treatise about them between 1850 and 1852.

*Source: J. J. O'Connor and E. F. Robertson, "Julius Plücker" and "Ludwig Schläfli", MacTutor.*

**The second volume.** Plücker died in May 1868, when only the first part of the book was out. His assistant was Felix Klein, a student who had planned to become a physicist. Plücker had talked with him about what he wanted to write in the second part. Klein carried out the plan, and in 1869 the second volume appeared. So one of the great names of geometry began with the unfinished book of somebody else.

*Source: J. J. O'Connor and E. F. Robertson, "Felix Klein" and "Julius Plücker", MacTutor.*
