---
title: The Cube and Its Sides
form: 2
quote: "I signed it, he signed it, and then we both crossed it out. It was the best afternoon this office has had."
by: "A clerk in the department of returns"
---

For one lump of sugar six receipts were needed.

It was the last lump in the hut, it stood on Sevlumma's list, and what is on the list must be signed for, each side by itself. Oliver only wanted tea. He put the lump on a saucer, took six slips of paper and sighed.

Alice looked at the lump from all sides, because there are not many things on which one can see a proof so well. The sentence on the label says: what the machine makes of a form, added up over the inside, is the form itself, added up over the edge. So far they had seen it in four examples and believed it. How does one show it for *every* form? And is a cube enough, when almost nothing on a mountain is a cube?

## First on a flat square

One starts with the square, in which $x$ and $y$ run from 0 to 1. A form that waits for one step has two pieces there, one with $dy$ and one with $dx$. Alice took them one at a time. First $\omega=x^2y\,dy$, for which the machine gives $d\omega=2xy\,dx\wedge dy$.

She laid a row across the square at the height $y$ and added up along the row, from $x=0$ to $x=1$. What is added is a slope, namely that of $x^2y$ in the direction of $x$. By the theorem of volume N1 only the end minus the start is left of it, $1\cdot y-0\cdot y=y$. Everything in the middle of the row is gone. For the rows at $y=\frac14,\frac12,\frac34$ these are the numbers $\frac14,\frac12,\frac34$, and all rows together give $\int_0^1y\,dy=\frac12$.

Now the edge. The right ends of the rows lie on the right side, which is walked upwards. There $x=1$, and $x^2y\,dy$ gives $\int_0^1y\,dy=\frac12$. On the left side $x=0$, and it gives 0. At the bottom and at the top one walks in the direction of $x$, and there $dy$ has nothing to eat. So the edge gives $\frac12$ too.

![Figure 1. Each row leaves only its two ends. All right ends together are the right side, all left ends the left side.](figs/01-en.svg)

The piece with $dx$ works with columns instead of rows, and the bottom and the top are left. The machine gives a minus there, because $dy\wedge dx=-dx\wedge dy$. It belongs there, because the top is walked backwards.

| Form | The machine makes | Inside | Sides that count | Edge |
|---|---|---:|---|---:|
| $x^2y\,dy$ | $2xy\,dx\wedge dy$ | $\frac12$ | right and left | $\frac12-0$ |
| $xy^2\,dx$ | $-2xy\,dx\wedge dy$ | $-\frac12$ | bottom and top | $0-\frac12$ |

Every form on the square is a sum of two such pieces, and both sides of the sentence can be added piece by piece. So the square is done.

## Then the lump

A cube has three pairs of sides, and a form that waits for two steps has three pieces, one for each pair. Alice took $x^2y\,dy\wedge dz$. The machine puts $dx$ in front: $2xy\,dx\wedge dy\wedge dz$. Instead of a row she now thought of a thin stick of sugar through the lump, in the direction of $x$. Of each stick only the front end minus the back end is left, and that is $y$ again. Adding up the sticks gives the side $x=1$ with plus and the side $x=0$ with minus, $\frac12-0$. On the other four sides either $y$ or $z$ stands still, and $dy\wedge dz$ gives 0.

"So it is always one pair of sides at a time," said Alice, "and the other four just watch."

Professor Abel nodded into his cup. "With $f$ instead of $x^2y$ not a word of it changes," he said.

The signs need some care. The skin of the lump is counted outwards. On the side $x=1$ the two other directions are $y$ and $z$ in this order, and their right-hand arrow points towards larger $x$, so outwards: plus. On the side $y=1$ the other two are $x$ and $z$. Their arrow points towards smaller $y$, so inwards, and the side gets a minus. At $z=1$ it is plus again. On the opposite side it is always the other sign.

| Side | $x=0$ | $x=1$ | $y=0$ | $y=1$ | $z=0$ | $z=1$ |
|---|---:|---:|---:|---:|---:|---:|
| Sign | $-$ | $+$ | $+$ | $-$ | $-$ | $+$ |

![Figure 2. The lump pulled apart into its six sides, each with the sign of the table.](figs/02-en.svg)

If one counts the directions $i=1,2,3$ and writes $\alpha$ for 0 or 1, this is the sign $(-1)^{i+\alpha}$. The machine has the same signs in it: to bring the new $d$ to its place $i$ in the row, it has to pass $i-1$ others. In four directions it goes on like this. Only the lump for it is hard to find.

::: {.verse}
**A Stick of Sugar**

| Cut thin and long from front to back
|     A stick, and count its slope:
| The middle goes, two ends remain,
|     As with a pulled-in rope.
|
| And all the front ends, side by side,
|     Make up one face, no more,
| And all the back ends make the back,
|     And crumbs are on the floor.
:::

## When the land is bent

Now a piece of hillside that is no square at all. The map $c(s,t)=(s,\,t,\,st)$ puts a flat square into space so that one corner is lifted by 1. Such a map from a square or a cube is called a **singular cube**, because the picture of it need not look like a cube. The form is $z\,dx$.

Nothing new has to be proved. In Tale 16.5 one learned to carry a form onto the paper, and there it is $st\,ds$. The machine works on the paper as it works outside, and makes $s\,dt\wedge ds=-s\,ds\wedge dt$ of it. Inside, this gives $-\frac12$. On the edge only the top side $t=1$ counts, which is walked backwards, and it gives $-\int_0^1s\,ds=-\frac12$. So for a bent piece the sentence is carried in, is proved on flat paper, and is true outside.

![Figure 3. The bent piece with its four edges. Only the edge at the back counts for z dx, and it is walked from right to left.](figs/03-en.svg)

The map may even squeeze something flat. Take the tray of the last tale with $0\le r\le1$ and $0\le\theta\le2\pi$. Outside it gives a round disc, but the tray has four sides. Where are the other three? The sides $\theta=0$ and $\theta=2\pi$ land on the same spoke, once walked outwards and once inwards, and they cancel. The side $r=0$ is squeezed into the middle point, and no step is left there. The side $r=1$ is the circle.

![Figure 4. The four sides of the tray and where they go: one becomes the circle, two cancel on a spoke, one becomes a point.](figs/04-en.svg)

There is one condition, and it is easy to overlook: the form must be there on the *whole* piece. In Tale 16.2 the form $-y\,dx+x\,dy$ gave $2\pi$ for a walk round the unit circle. Divide it by $x^2+y^2$. On the circle nothing changes, but at each place away from the middle the machine now gives 0, as the whirl round the pole in Chapter 13 had turning 0. Would the inside then give 0 and the edge $2\pi$? No, because in the middle one would divide by 0, and there the form is missing. For this disc the sentence does not say anything.

Large things are laid together from several pieces. Where two pieces touch, the common side is walked once in each direction and falls out, as with the beds of Chapter 13. That one can cut each smooth piece of land into such cubes is something we take on trust. The reason is found in volume G4 about manifolds.

## Twelve rods, twenty-four receipts

In the meantime Oliver had got tired of signing. Every side had to be walked round on its slip, along its four rods and counterclockwise seen from outside, and each rod had to be entered with its direction. With six slips that makes 24 entries.

"But the lump has only twelve rods," he said. "I am writing each one twice."

Alice put the slips side by side. Each rod was on two of them, and the two arrows pointed against each other. That is no accident of this lump. At the rod where $x=1$ and $y=1$ one arrives by the side $x=1$ or by the side $y=1$. By the side $x=1$, which has plus, $y$ is the first direction left over, and its end 1 has plus again: together plus. By the side $y=1$, which has minus, $x$ is the first, and its end 1 has plus: together minus. If one fixes $x$ first, $y$ moves up one place, and that turns the sign. If one fixes $y$ first, $x$ stays where it is.

![Figure 5. The six slips unfolded. Each number from 1 to 12 stands on two of them, and there the arrows run against each other.](figs/05-en.svg)

| Thing | Sides | Their edges, each side by itself | Different ones | What is left |
|---|---:|---:|---:|---:|
| square | 4 | 8 corners | 4 | 0 |
| cube | 6 | 24 rods | 12 | 0 |

So $\partial\partial$ of a cube is empty. In Tale 16.1 this was seen with corners, and here with rods. With it one can explain why grinding twice gives nothing. On each cube, however small, $dd\omega$ over the inside is $d\omega$ over the skin, and this is $\omega$ over the edge of the skin, so over nothing. What gives 0 on each small cube is 0 everywhere, as long as it is continuous.

Oliver crossed out the 24 entries in pairs and handed in an empty sheet. Sevlumma checked it, found it correct and stamped it. Then she asked to see the lump. It had been in his tea since the second slip.

## The road so far

![Figure 6. From one row in the square to the sentence for bent things.](figs/06-en.svg)

She wrote "used for a proof" on the list, and that was not even a lie. On the empty sheet Alice wrote:

::: {.verse}
**In Triplicate**

| Six sides were walked, and every rod
|     Was entered there and back.
| The clerk has crossed them, two by two,
|     And nothing's left to pack.
|
| You bend the cube, you squeeze it flat,
|     You lay it piece to piece:
| The inner edges pay their debts,
|     And so their quarrels cease.
|
| But look before you count the land
|     If all of it is there.
| A single hole, as thin as thread,
|     And no account is square.
:::

Now the sentence on the label was proved, and only one question was left in the hut, and it came from the mill. What comes out of it gives 0 when it is put in again. That much is certain. But Alice had a form on her paper that gives 0, and nobody had told her where it came from. Must it have come out of the mill?

## The mathematical secret

> **Singular cube:** a smooth map $c:[0,1]^k\to U\subseteq\mathbb R^n$. A $k$-form is added up over it by $\displaystyle\int_c\omega=\int_{[0,1]^k}c^*\omega$.
>
> **Side:** $c_{(i,\alpha)}$ is $c$ with the number $\alpha$, 0 or 1, in place $i$.
>
> **Edge:** $\displaystyle\partial c=\sum_{i=1}^k\ \sum_{\alpha=0,1}(-1)^{i+\alpha}\,c_{(i,\alpha)}$, and $\partial(\partial c)=0$.
>
> **Stokes' theorem for cubes:** if $\omega$ is a $(k-1)$-form on $U$ with continuous slopes and $c$ a singular $k$-cube in $U$, then
> $$\int_cd\omega=\int_{\partial c}\omega.$$

Here $U$ is an open set, and smooth means that the map has all slopes, also at the edge of the cube. The edge is a sum in the sense of a list: each side stands in it with its sign, and the numbers of the sides are added with these signs. Such a list of cubes with whole numbers in front is called a **chain**. For $k=1$ the side with $\alpha=1$ is the end of a path and the side with $\alpha=0$ its start, and the theorem is the climb of Chapter 12. For $k=2$ in the plane it is Green's theorem, for $k=2$ in space Stokes' theorem, and for $k=3$ in space Gauss's theorem.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| One pair of sides at a time | A stick of sugar with two ends | Prove the sentence for a flat cube |
| Sign of a side | $(-1)^{i+\alpha}$ on six slips | Count the skin outwards |
| Singular cube | A square bent into the hillside | Carry the proof to bent things |
| Chain | Pieces whose common sides fall out | Lay large things together |
| $\partial\partial c=0$ | Twelve rods with two arrows each | Explain $dd\omega=0$ |
| The whole piece | The pole in the middle of the disc | Look for holes first |

## Think about it

1. Check the sentence on the flat square for $\omega=x\,dy$. Which side counts?
2. Take the lump and $\omega=z\,dx\wedge dy$. What is there inside, which side counts, and with which sign?
3. The map $c(s,t)=(s,\,t,\,s^2)$ bends the square up like a gutter. Add up $y\,dz$ over its edge.
4. The side $y=1$ and the side $z=1$ share a rod. Which sign does it get on each way?

::: {.answers}
**Answers.** 1. Inside $dx\wedge dy$ gives the area 1. The right side gives $\int_0^1 1\,dy=1$, all others 0. 2. The machine gives $dz\wedge dx\wedge dy=dx\wedge dy\wedge dz$, because $dz$ passes two others, so the inside gives 1. The side $z=1$ counts, with plus, and gives 1. 3. On the paper the form is $t\cdot2s\,ds$. Only the side $t=1$ counts, walked backwards, and gives $-1$. Inside, $2s\,dt\wedge ds=-2s\,ds\wedge dt$ also gives $-1$. 4. By the side $y=1$, which has minus, $z$ is the second direction left over, and its end 1 has $(-1)^{2+1}=-1$: together plus. By the side $z=1$, which has plus, $y$ is the second, and its end 1 has minus: together minus.
:::

## History notes

**A function that eats curves.** In 1889 Vito Volterra wrote several notes for the Accademia dei Lincei in Rome about "functions of lines": a whole curve goes in, and a number comes out. Among them he looked at those for which two closed surfaces that touch along a piece may be joined, and the two numbers are added. From this rule alone he came to what we call forms, to the machine $d$ and to the sentence on the label. In 1931 he refused to swear the oath to the Fascist government that was demanded of all who worked for the state, and lost his post. He died in Rome in 1940.

*Source: H. Samelson, "Differential Forms, the Early Days; or the Stories of Deahna's Theorem and of Volterra's Theorem", The American Mathematical Monthly 108 (2001), pp. 522 to 530.*
