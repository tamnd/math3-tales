---
title: Curved on Two Sides
form: 2
quote: "I do not bend. I lean towards the water, and the field follows."
by: "A willow at the edge of the stream"
---

The farmer's grandmother always mowed this field to the north. In the summer when her back hurt, the aunt mowed it, and she went to the east. Each of them wrote in the book of the farm what the evening wind had done. At both ends of a strip a mower has to stop and turn, and there she feels the wind that comes from the side, for it goes under the hat. Of any other wind she takes no note. So for each strip they both wrote down one number: the side wind at the far end minus the side wind at the near end, times the width of the strip. If it came from the right hand, it had a plus, and if it came from the left hand, a minus. Then they added up the strips. The grandmother wrote $-\frac1{12}$. The aunt wrote $\frac16$. They did not pass each other the salt for nine years.

This evening the farmer pushed the wheel round the same field, and the same wind blew. The wheel said $\frac1{12}$. So there are now three numbers in the book, and the farmer wants to know who was right.

## The field at the stream

Here one unit is a hundred metres. The stream bends, and at $x$ it runs at the height $x^2$. Above it stands a straight hedge, at the height $x$. They meet in two sharp corners, $(0,0)$ and $(1,1)$. The evening wind here is $(xy,\,x^2)$: to the east with the strength $xy$, to the north with the strength $x^2$.

![Figure 1. The field between the stream and the hedge, seen from above. The walk goes along the stream to the north-east and back along the hedge.](figs/01-en.svg)

For the cabbage bed, yesterday's walk was the sum over the inside of the scalar curl, the slope of the northward part to the east minus the slope of the eastward part to the north, $\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}$. For this field the scalar curl is $2x-x=x$. But the reason was that opposite sides make a pair, and here no side lies opposite to another.

Oliver had a plan. The law holds for rectangles, so one covers the field with square tiles and has the law for each tile. He was still laying them when it grew dark.

| Side of a tile | Tiles that fit in whole | Their area | Part of the field |
|---:|---:|---:|---:|
| 10 m | 5 | 500 m² | about 30 % |
| 5 m | 38 | 950 m² | about 57 % |
| 1 m | 1520 | 1520 m² | about 91 % |

![Figure 2. Tiles of five metres. 38 of them fit in whole, and all along the edge there are crumbs.](figs/02-en.svg)

The whole field has $1667$ square metres. With smaller and smaller tiles the crumbs become fewer, but they never go away, and the walk does not follow the tiles at all. It follows the stream.

## Two steps in one

Alice went to the stream and took one step along it. The ground there runs to the north-east. But the wheel does not ask how the edge slants. It counts the eastward wind for each bit that one comes to the east, and the northward wind for each bit that one comes to the north. This is what the signs say: $P\,dx$ and, apart from it, $Q\,dy$. So each slanting step is two steps, one to the east and one to the north, and each part of the wind counts only on its own step.

![Figure 3. A slanting step is one step east and one step north. The eastward wind counts on the first, the northward wind on the second.](figs/03-en.svg)

Now count the two parts of the round apart from each other. Along the stream we have $y=x^2$, and on a small step $dx$ to the east one comes up by $2x\,dx$. Along the hedge $y=x$, and there both steps are equal, but one walks backwards.

| | Along the stream, there | Along the hedge, back | Together |
|---|---:|---:|---:|
| Eastward wind $xy$, steps $dx$ | $\int_0^1x\cdot x^2\,dx=\frac14$ | $-\int_0^1x\cdot x\,dx=-\frac13$ | $-\frac1{12}$ |
| Northward wind $x^2$, steps $dy$ | $\int_0^1x^2\cdot2x\,dx=\frac12$ | $-\int_0^1x^2\,dx=-\frac13$ | $\frac16$ |
| Both | $\frac34$ | $-\frac23$ | $\frac1{12}$ |

There they stood in the last column: the grandmother, the aunt, and the wheel.

::: {.verse}
**Nine Years Without Salt**

| My grandmother mowed to the north all the day,
|     My aunt to the east until dark.
| And each had a sum that was right in its way,
|     And neither would hear a remark.
|
| Each counted the wind that blew over her row
|     And said that no other wind blew.
| It takes but one field for the clover to grow,
|     But the law needs the sums of the two.
:::

## The strips of the grandmother

Why does one half belong to one way of mowing? Follow the grandmother. She cuts the field into thin strips to the north. Each strip begins at the stream and ends at the hedge, and it is as wide as one small step $dx$. At its lower end the walk goes over it to the east, at its upper end to the west. So the two ends of a strip are what the two long sides of the cabbage bed were: a pair.

Take the strip at $x=\frac12$. It runs from $y=\frac14$ at the stream to $y=\frac12$ at the hedge. The eastward wind $xy$ is $\frac18$ at the lower end and $\frac14$ at the upper end. It has grown by $\frac18$, and the upper end is walked against it, so the strip gives $-\frac18\,dx$. The grandmother wrote the same number, far end minus near end, with a minus because this wind came from her left. That both ends slant does not matter, because this wind counts on steps to the east only, and on both ends this step is the same $dx$.

![Figure 4. The grandmother's strips to the north. At the strip at x = 1/2 the eastward wind grows from 1/8 to 1/4.](figs/04-en.svg)

Each strip of the grandmother says: take the growth of $P$ on the way north, with a minus. That is the integral of $\frac{\partial P}{\partial y}$ along the strip, by the fundamental theorem of calculus. All strips together make the double integral, as in Chapter 10:

$$\oint_{\partial D}P\,dx=-\iint_D\frac{\partial P}{\partial y}\,dA.$$

For our wind the slope is $x$ and a strip has the length $x-x^2$. So the sum is $-\int_0^1x(x-x^2)\,dx=-\bigl(\frac13-\frac14\bigr)=-\frac1{12}$. This was her number.

## The strips of the aunt

The aunt's strips run to the east. Each begins at the hedge and ends at the stream. At its right end the walk goes north over it, at its left end south, and both ends have the same small step $dy$.

Take the strip at $y=\frac14$. It runs from $x=\frac14$ at the hedge to $x=\frac12$ at the stream. There the northward wind $x^2$ is $\frac1{16}$ and $\frac14$. It grows by $\frac3{16}$, and this time the end with more wind is walked with it. For the aunt this wind came from the right. So the sign is plus:

$$\oint_{\partial D}Q\,dy=\iint_D\frac{\partial Q}{\partial x}\,dA.$$

![Figure 5. The aunt's strips to the east. At the strip at y = 1/4 the northward wind grows from 1/16 to 1/4.](figs/05-en.svg)

The slope of $Q=x^2$ to the east is $2x$, twice the slope that the grandmother had, and the field is the same. So the sum is $2\cdot\frac1{12}=\frac16$. This was the aunt's number. Add the two lines, and **Green's theorem** stands there again, now for a field with a bend in it. The sum of the scalar curl $x$ over the field is $\frac1{12}$, as the wheel had said.

Both women were right, each about one half of the wind. The grandmother could not have found the aunt's half with her own strips, for the aunt's wind does not count on steps to the east.

## Which fields are like this?

We have used two things. Each strip to the north is one piece, from a lower edge to an upper edge, and each strip to the east is one piece, from a left edge to a right edge. The edges may bend, but they must not jump, as the upper edge of a stair does. A field that can be mown in both ways without lifting the scythe is called an **elementary region**. Discs, triangles, rectangles and the field at the stream are of this kind.

![Figure 6. In the first three fields each strip is one piece in both directions. In the horseshoe the strips to the north are whole, but many strips to the east break in two.](figs/06-en.svg)

And what does one gain from it, if the wheel can do the round? In the evening the wheel was locked in the barn, and there was still the corner piece behind the barn, a triangle with the corners $(0,0)$, $(1,0)$ and $(0,1)$. The wind there is a difficult one: $(x+y^2,\ 3x+\sin y)$. On the edge one would need three integrals, and two of them have a sine in them. Inside, one asks only for the scalar curl. The part $x$ of the eastward wind does not change on the way north, and $\sin y$ does not change on the way east, so both fall out. What remains is $3-2y$. The mean of $y$ over this triangle is $\frac13$, a third of its height, and its area is $\frac12$. So the round is $\bigl(3-\frac23\bigr)\cdot\frac12=\frac76$.

## The road so far

![Figure 7. From crumbs to two kinds of strips.](figs/07-en.svg)

In the book of the farm the farmer drew a small plus sign between the grandmother and the aunt.

::: {.verse}
**The Slanting Step**

| A step that slants along the stream
| Is north and east, a two-horse team.
| One wind will pay the eastward stride,
| The other wind the northern side.
|
| So cut a strip, and where it ends
| You need not ask how much it bends.
| What grew between the far and near
| Is all the walk will notice here.
:::

The next field on the list has the shape of a horseshoe. The grandmother would have mown it without a word. Where its upper edge jumps down from an arm to the gap, the fence stands upright, and on an upright fence one makes no step to the east. So nothing is missing in her book. But the aunt's strips begin in one arm of the horseshoe, come to an end in the open air, and begin again in the other arm. Half of the law has no reason there. Who helps the aunt?

## The mathematical secret

> **Elementary region:** a region $D$ that can be written in two ways: as $a\le x\le b$, $\varphi_1(x)\le y\le\varphi_2(x)$, and as $c\le y\le d$, $\psi_1(y)\le x\le\psi_2(y)$. All four functions are continuous, and the edge is one closed curve made of finitely many smooth pieces.
>
> **Green's theorem for it:** if $P$ and $Q$ have continuous partial derivatives on an open set that contains $D$, and $\partial D$ is walked with $D$ on the left, then $\oint_{\partial D}P\,dx+Q\,dy=\iint_D\Bigl(\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)\,dA$.
>
> **The two halves:** strips to the north give $\oint P\,dx=-\iint\frac{\partial P}{\partial y}\,dA$. Strips to the east give $\oint Q\,dy=\iint\frac{\partial Q}{\partial x}\,dA$.

For a strip at $x$, the name of the stream is $\varphi_1(x)=x^2$ and the name of the hedge is $\varphi_2(x)=x$. For a strip at $y$ the hedge is $\psi_1(y)=y$ and the stream is $\psi_2(y)=\sqrt y$. The reason uses only where the edge is, and not how steep it is. So the law also holds for a disc, whose edge stands upright at the far left and the far right.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $P\,dx$ and $Q\,dy$ | One slanting step is two steps | Count the two parts of the wind apart |
| Strips to the north | The grandmother, from stream to hedge | The half with $-\frac{\partial P}{\partial y}$ |
| Strips to the east | The aunt, from hedge to stream | The half with $+\frac{\partial Q}{\partial x}$ |
| Elementary region | The scythe is never lifted | Know where this reason holds |
| Choose a side of the law | The wheel locked in the barn | Get rid of difficult terms |

## Think about it

1. In the wind $(y,0)$, what does the round along the stream and back along the hedge give? Which of the two women finds the whole answer alone?
2. Write the disc of radius $2$ round $(0,0)$ in the grandmother's way: for each $x$, from which $y$ to which $y$?
3. Alice walks straight north along a fence. Which part of the wind does the wheel count? What does this say about the field $0\le x\le1$, $0\le y\le x$, which has an upright fence at $x=1$?

::: {.answers}
**Answers.** 1. The slope of $P=y$ to the north is $1$ everywhere, so the round is minus the area, $-\frac16$. The grandmother finds it alone, because there is no northward wind. 2. For $-2\le x\le2$ from $y=-\sqrt{4-x^2}$ to $y=\sqrt{4-x^2}$. At $x=-2$ and $x=2$ the strip is one point. 3. Only the northward part, because $dx=0$. So in the grandmother's half the upright fence counts $0$, and her pairs of ends are complete without it.
:::

## History notes

**A proof that was promised.** In 1846 Augustin-Louis Cauchy printed the law of this tale in a short note, without a proof. He promised to give one in his own journal, but it seems that he never published it there. Five years later Bernhard Riemann proved it in his first great work, his dissertation. He took lines that run to one side, looked at the values at the places where each line crosses the edge, and then added over all lines. These are the strips of the aunt. So the law in the plane, as Katz tells its story, owes its first print to Cauchy and its first proof to Riemann.

*Source: V. J. Katz, "The History of Stokes' Theorem", Mathematics Magazine 52, 1979.*
