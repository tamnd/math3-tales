---
title: From Inside and from Outside
form: 2
quote: "I can measure anything that keeps still and has corners."
by: "Mrs Rood, surveyor, with her back to the river"
---

The meadow was for sale by the square metre, and nobody could say how many square metres there were. Three of its sides gave no trouble. The road ran along the front, dead straight, for $100$ metres. At the gate a fence stood at a right angle to the road, $20$ metres long, and at the far end stood another, $120$ metres long. The fourth side was the Long River, and nobody had ever asked the river to run straight. How large is a meadow, if one of its sides is crooked?

Professor Abel wanted it for thinking out of doors, and he had brought his friends Alice and Oliver to help him measure. The price was $3$ crowns for $100$ square metres. The surveyor, Mrs Rood, was selling it for the Road Office. She unfolded a table and laid a sheet of paper on it with the words "Size" and "Price". Then she looked at the river for a while and put the cap back on her pen.

## What one can measure

A square metre is a tile with sides of one metre. A rectangle that is $100$ metres long and $20$ metres deep holds $2000$ such tiles. Whatever has only straight sides can be cut into triangles, and a triangle is half of a rectangle. But no triangle has a side that bends, and along the river a crumb is always left over.

Mrs Rood could at least measure the **depth**. This is the way from the road to the river, at a right angle to the road. She stretched a rope at every quarter of the road, and Oliver read off the metres.

| Metres from the gate | 0 | 25 | 50 | 75 | 100 |
|---|---:|---:|---:|---:|---:|
| Depth in metres | 20 | 26.25 | 45 | 76.25 | 120 |

![Figure 1. The meadow, with the road below and the river above. At the gate it is 20 metres deep and at the far end 120, and all the way it only gets deeper.](figs/01-en.svg)

## Boards and sheets

Alice was measuring for the buyer. She cut the meadow into four strips, each $25$ metres wide, and laid one board into each strip. A board is a rectangle, so she knew its size. It began at the road and reached as far as it could without hanging over the water. The professor was ready to pay for boards, because under each board there is certainly meadow.

Mrs Rood was measuring for the seller, and she took bed sheets. She used the same four strips. But each of her sheets reached to the farthest blade of grass in its strip, and so its corner hung in the river. Under the sheets lay the whole meadow, and some water too.

![Figure 2. The same four strips measured twice. A board is as deep as its strip is at the left post, a sheet as deep as it is at the right post.](figs/02-en.svg)

The board of the first strip is $20$ metres deep and its sheet $26.25$. In the last strip it is $76.25$ and $120$. All together the boards cover

$$25\cdot(20+26.25+45+76.25)=4187.5$$

square metres, and the sheets cover

$$25\cdot(26.25+45+76.25+120)=6687.5.$$

At $3$ crowns for a hundred, Alice offers about $126$ crowns and Mrs Rood asks for about $201$. Which of them is wrong?

Neither. They have only used three things that everybody expects of a size. A rectangle has its length times its width. A piece that lies inside another one is not larger than that one. And if you cut something into pieces, the sizes of the pieces add up to the size of the whole. The size of a flat piece of land is called its **area**, and we write $A$ for the area of this meadow. The boards lie inside it, and it lies inside the sheets. So

$$4187.5\le A\le6687.5,$$

and nobody has measured anything crooked. That a crooked meadow has such a number $A$ at all, both of them took on trust.

## The middle

Oliver settled the matter by taking the middle. Halfway between the two lies $5437.5$. It was fair to both sides, and he wrote it on the paper under "Size".

Then the boards and the sheets were cut for ten strips, each $10$ metres wide. The boards came to $4850$ and the sheets to $5850$. The middle of these is $5350$. The meadow had not moved, but the middle had, and with a hundred strips it moved again.

| Strips | Boards | Sheets | Middle | Sheets minus boards |
|---:|---:|---:|---:|---:|
| 4 | 4187.5 | 6687.5 | 5437.5 | 2500 |
| 10 | 4850 | 5850 | 5350 | 1000 |
| 100 | 5283.5 | 5383.5 | 5333.5 | 100 |
| 1000 | 5328.335 | 5338.335 | 5333.335 | 10 |

![Figure 3. For each number of strips, the area lies somewhere on the bar between the boards and the sheets. The middle, marked with a small cross, moves from row to row.](figs/03-en.svg)

So the middle is a guess, and between the boards and the sheets there are many others just as good. What one can trust in the table is the two ends of each bar.

::: {.verse}
**Oliver's Middle**

| The boards said "less," the sheets said "more,"
| And Oliver said "Fair!
| I'll pin the middle to the gate,
| And you will find it there."
|
| They cut the strips. The grass lay still,
| The river kept its bed,
| The boards crept up, the sheets came down,
| The middle moved instead.
:::

## The doubt can be made small

The last column shows how much is still in doubt. Figure 2 shows why it shrinks. The sheet of the first strip is exactly as deep as the board of the second. The sheet of the second is as deep as the board of the third, and so on. So in the subtraction, sheets minus boards, everything goes away except the last sheet and the first board. These differ by $120-20=100$ metres, and both have the width of one strip.

![Figure 4. Each sheet is as deep as the next board. Only the last sheet and the first board have no partner.](figs/04-en.svg)

With $n$ strips of equal width, a strip is $\frac{100}n$ metres wide. So the doubt is $100\cdot\frac{100}n=\frac{10{,}000}n$ square metres. With more than $10{,}000$ strips it is less than one square metre, and it gets below whatever you name.

From this follows something that Oliver liked better than his middle. Suppose that two different numbers could both be the area. They would be some distance apart, half a square metre, say. But with $20{,}001$ strips the doubt is less than half a square metre, and then the two do not both fit between the boards and the sheets. One of them is thrown out. This happens to each pair, however close they are. **At most one number lies between all the boards and all the sheets.**

## Which number it is

Is there one at all, and which? Alice took away the easy part first. A straight strip $20$ metres deep runs along the whole road. It has $2000$ square metres. What is left is a crooked corner that is $0$ metres deep at the gate and $100$ at the far end. It lies in a square of $100$ by $100$ metres, and its depth $x$ metres from the gate is $\frac{x^2}{100}$. This fits at all the ropes. At $50$ metres, for example, it is $25$, and with the strip $45$. Mrs Rood takes it that the river keeps to this rule between the ropes too.

![Figure 5. The meadow is a straight strip and a crooked corner. The corner lies in a square with sides of 100 metres. Which part of the square does it fill?](figs/05-en.svg)

Cut the square into four strips again. At the five posts the corner is $0$, $6.25$, $25$, $56.25$ and $100$ metres deep. Now cut each strip of the square into $16$ equal slices, one above the other. A slice is $100:16=6.25$ metres deep. So at the posts the corner is $0,1,4,9$ and $16$ slices deep, and these are the square numbers. The boards have $0+1+4+9=14$ slices together, the sheets $1+4+9+16=30$, and the whole square has $4\cdot16=64$. There is a trick for adding square numbers, and it uses cubes.

Take a cube of small blocks, two blocks long each way. What must one add so that it becomes three long each way? A skin on three of its sides. Three plates of $2\cdot2$ blocks fit into this skin, and a few blocks are still missing at the edges. Three plates of $3\cdot3$ are too much, because at the edges they overlap. So the skin has more than $3\cdot4$ blocks and fewer than $3\cdot9$. In fact it has $27-8=19$.

![Figure 6. A cube grows from two blocks to three. The skin has 19 blocks. That is more than three plates of 4 (left) and less than three plates of 9 (right).](figs/06-en.svg)

Now put the third strip beside this skin. Its board has $4=2\cdot2$ slices and its sheet $9=3\cdot3$. So three times the board is less than the skin, and three times the sheet is more. Each strip has its own skin in this way: the first strip has the first block, and the fourth strip has the skin from three to four.

| Strip | Three times the board | Skin of the cube | Three times the sheet |
|---:|---:|---:|---:|
| 1 | 0 | 1 | 3 |
| 2 | 3 | 7 | 12 |
| 3 | 12 | 19 | 27 |
| 4 | 27 | 37 | 48 |
| together | 42 | 64 | 90 |

The skins, one on top of the other, make the whole cube, and it has $4\cdot4\cdot4=64$ blocks. That is just the number of slices in the square. So the boards fill less than a third of the square and the sheets more than a third. With $n$ strips, cut each strip into $n^2$ slices. Then the corner is again $0,1,4,9$ slices deep at the posts, and so on up to $n^2$. The square has $n\cdot n^2$ slices and the cube has $n^3$ blocks, which is the same number. So the third lies between the boards and the sheets for each $n$, and there is room for only one number there. The corner fills exactly one third of the square.

$$A=2000+\frac{10{,}000}3=5333\tfrac13.$$

Mrs Rood took the cap off her pen. At $3$ crowns for a hundred square metres, the meadow costs $160$ crowns.

## Where else this works

If the river comes near and goes away again, a board must stop at the shallowest place of its strip, and a sheet must reach the deepest one, and these may lie anywhere in the strip. The strips need not be equally wide either.

![Figure 7. A river that goes away and comes back, and strips of different widths. The board stops at the shallowest place of its strip and the sheet reaches the deepest.](figs/07-en.svg)

And it need not be a meadow. A train gets faster and faster, and somebody writes down its speed every ten seconds. In each ten seconds it goes at least as far as with the speed at the beginning, and at most as far as with the speed at the end. Now the road is the time, the depth is the speed, and the area is the way that the train has gone.

## The road so far

![Figure 8. Two measures that are both right, and what they do together.](figs/08-en.svg)

::: {.verse}
**What We Know**

| The boards lie on the grass, and so
| There is at least that much below.
| The sheets hide all the grass, and then
| There is no more. We cut again.
|
| With thinner strips the doubt gets small,
| For one thin strip can hold it all.
| Two numbers cannot both stay in.
| The room between them is too thin.
|
| However fine the strips may run,
| There is no room for more than one.
| We never sawed along the bend.
| The cubes have told us in the end.
:::

The professor had already got out his purse when a man from the Road Office came by, picked up the posts and put them back in other places, because he found them tidier there. Now some strips were wide and some were narrow, and Alice's boards were laid along one row of posts and Mrs Rood's sheets along another. Can it now happen that the boards come out larger than the sheets?

## The mathematical secret

> **Area under a curve.** Let $f$ be a function on $[a,b]$ with $f(x)\ge0$, and let $A$ be the area between its graph and the $x$-axis. Cut $[a,b]$ into pieces. On each piece take a rectangle that lies below the graph and one that covers it. If area has the three properties below, then
>
> $$\text{sum of the inner rectangles}\le A\le\text{sum of the outer rectangles}.$$
>
> **Three properties of area.** A rectangle of width $w$ and height $h$ has the area $wh$. A region that lies inside another one has no larger area. If a region is cut into pieces, the areas of the pieces add up.
>
> **The example.** For $f(x)=x^2$ on $[0,1]$ and $n$ equal pieces, the inner sum $L_n$ and the outer sum $U_n$ are
>
> $$\begin{gathered}L_n=\frac{0^2+1^2+\cdots+(n-1)^2}{n^3},\qquad U_n=\frac{1^2+2^2+\cdots+n^2}{n^3},\\ U_n-L_n=\frac1n.\end{gathered}$$
>
> For each $n$, $L_n\le\frac13\le U_n$, and $\frac13$ is the only number with this property. So the area is $\frac13$.

How to read the signs: $[a,b]$ is the piece of the line from $a$ to $b$, with both ends. A function $f$ gives a number $f(x)$ for each place $x$. Its graph is the line of all points that are $f(x)$ high above the place $x$. In the tale the axis is the road and the graph is the bank of the river. In $\cdots$ the sum goes on in the same way. $L_n$ and $U_n$ come from "lower" and "upper", and the small $n$ is the number of pieces.

Why only one number? If $|A-\frac13|$ were positive, there would be an $n$ with $\frac1n<|A-\frac13|$. But $A$ and $\frac13$ both lie between $L_n$ and $U_n$, so their distance is at most $\frac1n$. The crooked corner of the meadow is this example, drawn $100$ times as wide and $100$ times as high.

There is still a gap in the argument. We have shown: *if* the meadow has an area with these three properties, then it is $5333\frac13$. That each crooked thing has an area was taken for granted. Mathematics goes the other way round. It *defines* the area under the graph as the one number between all inner and all outer sums, whenever there is only one. And if $f(x)<0$ somewhere, the rectangles below the axis are counted with a minus sign.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Inner rectangles | Boards that stay out of the water | A number that is certainly not too large |
| Outer rectangles | Sheets that hide all the grass | A number that is certainly not too small |
| The doubt | The last sheet and the first board | See how good a measure is |
| One number in between | Two guesses, and no room for both | Say what the area of a crooked thing is |
| Area under a speed | A train on the road of time | Get the way from the speed |

## Think about it

1. Alice adds one more post, in the middle of the third of her four strips. Can her boards now cover less than before?
2. The middle for $1000$ strips is $5333.335$. How far from the true area is it? And could one have known the true area from the table alone?
3. The river has a cousin whose depth is $20$ metres at the gate and falls to $5$ metres at the far end, always getting smaller. Which sheet and which board are left over now, when you subtract?

::: {.answers}
**Answers.** 1. No. In the left half of the strip the board stays as it is, and in the right half the depth is nowhere less than before, so the board there may be longer. 2. It is too large by $\frac1{600}$ of a square metre. From the table alone one only knows that the area is at least $5328.335$ and at most $5338.335$. That it is $5333\frac13$ needs a reason that holds for each number of strips, and this was the trick with the cubes. 3. Now a sheet is as deep as its strip at the left post, and a board as at the right post. The first sheet and the last board have no partner. The doubt is $15$ metres times the width of one strip.
:::

## History notes

**Triangles in a curve.** Around 225 BC Archimedes measured a piece that a straight line cuts off from a parabola. The crooked corner of our meadow is bounded by such a curve. He put a triangle into the piece, then smaller triangles into the gaps that were left, and so on without an end. He showed that the piece has $\frac43$ of the area of the triangle with the same base and the same highest point. The Greek method of filling a shape from inside is called the method of exhaustion, because the straight pieces use up more and more of the area. It was given its scientific form by Eudoxus around 370 BC.

*Source: J. J. O'Connor and E. F. Robertson, "The rise of calculus", MacTutor History of Mathematics Archive.*
