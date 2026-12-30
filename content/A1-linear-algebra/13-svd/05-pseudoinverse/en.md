---
title: Three Owners for One Disc
form: 2
quote: "I remember everything about myself except how tall I was."
by: "The disc on Oliver's shelf"
---

Three people came for the same disc of clay, and all three could prove that it was theirs.

It was the first morning of Oliver's new office. After the fair he had carried his stall into the red shed and hung up a sign: EVERYTHING RETURNED AS IT WAS. In the corner stood an old press with a large wheel. It had been bought for drying flowers, and it was the only machine in the shed whose work nobody had ever complained about. During the night somebody had pressed a piece of clay in it. In the morning there was one flat disc, and Oliver had put it on the shelf.

The schoolmaster said that it was his ball. The carpenter said that it was his cylinder, as wide as the ball and twice as high. A small girl said that it was her spinning top, with a point at the bottom. Each of them had brought a plan, seen from above, and laid it on the disc. All three plans fitted.

## What the press forgets

A point of the clay has three numbers. Two of them say where it lies on the table, and the third is its height. The press keeps the first two and forgets the third. A real press would push the clay to the sides. This one only takes the height away, until none is left. Its plate is

$$P=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix}$$

and it makes $(x,y,z)$ into $(x,y)$. The upright direction is its null space, the room of the lost umbrella.

![Figure 1. A ball, a cylinder or a top: whichever of them goes under the press, the same disc comes out.](figs/01-en.svg)

Oliver promised to build a machine for the way back. But what should it do with the disc? If it makes a ball, it may be wrong, because it was a cylinder. If it makes a cylinder, it may be wrong, because it was a top. A machine gives one answer to one disc, and the disc is the same in all three cases. Better gears do not help. The height is no longer in the disc.

::: {.verse}
**The Disc Speaks**

| I was a ball, and round and stout
|     I rolled about the floor.
| The press went down, a disc came out,
|     And I am tall no more.
|
| You ask my height. I cannot tell,
|     And neither can the press.
| So write a nought, and write it well,
|     And do not try to guess.
:::

## A nought for what one does not know

Oliver wanted to give everybody something of middling height. The professor asked him where he had got it from, and Oliver had to admit that he had got it from nowhere.

An honest machine goes back only as far as it can see. Think of the three machines on wheels. The turns can always be turned back. In the middle machine, a direction that was pulled by $5$ is divided by $5$, and one that was pulled by $2$ is divided by $2$. Only a direction that was pulled by $0$ cannot be divided by $0$, since every number becomes $0$ when it is pulled like this, and all of them would be right. There the honest machine sends $0$. Nobody has calculated this $0$. It is chosen, and it means that from this direction nothing is brought back.

| The middle machine pulls by | On the way back it multiplies by | Why |
|---|---|---|
| 5 | 1/5 | undoes the pull |
| 2 | 1/2 | undoes the pull |
| 0 | 0 | nothing is known, so nothing is added |

The new middle machine is written $\Sigma^+$, with a small plus sign. If $\Sigma$ takes three numbers and gives two, $\Sigma^+$ takes two and gives three. Put the two turns back in their places, in the opposite order as always, and you have the **pseudoinverse**

$$A^+=V\,\Sigma^+\,U^{\mathsf T}$$

"Pseudo" is Greek and means that something is not quite what it is called. If no singular value is $0$ and the table is square, nothing is lost, and $A^+$ is the ordinary inverse.

![Figure 2. A middle machine that takes three numbers and gives two, and its honest way back.](figs/02-en.svg)

Now Oliver could pay his debt from the fair. The machine with the plate $\begin{pmatrix}3&0\\4&0\end{pmatrix}$ had sent out $(3,4)$. That is $5$ along the arm that comes out, divided by $5$ it is $1$, and this goes along the arm that went in: $(1,0)$. The guest behind the curtain had put in $(1,3)$. So the answer was not what he had put in. But it was the part of it that had gone through the machine, and more cannot be known. Oliver paid half a gingerbread heart.

![Figure 3. All arrows that end on the dashed line come out as (3, 4). The honest answer is the shortest of them.](figs/03-en.svg)

## Six apples in two baskets

Look at the picture once more. Of all the arrows that could have been put in, the machine names the shortest. This is no accident, and one sees it best with apples.

There are six apples in two baskets. How many are in each? The machine that only adds has the plate 1 1, and its answer was $6$. For the way back there is a whole line of possibilities, and if you allow debts, even $(10,-4)$ is one of them.

| First basket | Second basket | Sum | Length of the arrow |
|---|---|---|---|
| 6 | 0 | 6 | 6 |
| 5 | 1 | 6 | 5.10 |
| 3 | 3 | 6 | 4.24 |
| 10 | −4 | 6 | 10.77 |

The pseudoinverse says $(3,3)$. Every other answer is $(3,3)$ and something else along the lost direction, where one basket gains what the other loses. The pair $(5,1)$, for example, is $(3,3)$ and $(2,-2)$. The two parts are at a right angle, and so by Pythagoras the whole is longer than $(3,3)$ alone. The shortest answer is the one to which nothing has been added in the direction that nobody could see.

![Figure 4. All pairs with the sum 6 lie on a line. The arrow to (3, 3) meets this line at a right angle.](figs/04-en.svg)

This does not mean that there are three apples in each basket. Perhaps there are six in the first one. The shortest answer is useful wherever one is free to choose, for instance when a jointed arm can reach a cup in many ways and should move as little as possible. If you know something more about the baskets, then say so before the sum begins.

## Two scales that quarrel

It can also be the other way round, and there is no answer at all. The greengrocer weighed one small pear and two large ones, and the scale said $3$ kilograms. Then he weighed two small ones and four large ones on another scale, exactly twice as much, and that scale said $1$. If $x$ is the weight of a small pear in kilograms and $y$ of a large one, then $x+2y=3$ and $2x+4y=1$, and no pears in the world weigh that.

The table is $\begin{pmatrix}1&2\\2&4\end{pmatrix}$, and all that can come out of it lies on the line through $(1,2)$. The scales said $(3,1)$, which is beside the line. So one goes to the nearest place on the line, as in chapter 10, and that is $(1,2)$.

| What one believes | Then the scales should have said | They said | The miss |
|---|---|---|---|
| only the first scale | (3, 6) | (3, 1) | 5 |
| only the second scale | (0.5, 1) | (3, 1) | 2.5 |
| both a little | (1, 2) | (3, 1) | 2.24 |

![Figure 5. What the scales said lies beside the line of possible answers. The shortest way to the line meets it at a right angle.](figs/05-en.svg)

The point $(1,2)$ says $x+2y=1$ and $2x+4y=2$. That is the same equation twice, so it again has a whole line of solutions, and among them the pseudoinverse takes the shortest, $x=0.2$ and $y=0.4$. It does both steps at once. The turn back $U^{\mathsf T}$ sorts what was read into two parts, the part along $(1,2)$ and the part beside it. The part beside it meets a $0$ and disappears, and this is the step to the nearest point.

One can check this by hand. The table $\begin{pmatrix}1&2\\2&4\end{pmatrix}$ is the column $(1,2)$ times the row $(1,2)$, so it has one player only. Both arms have the direction $(1,2)$, and its length is $\sqrt5$, so $\sigma=\sqrt5\cdot\sqrt5=5$ and $A=5\,\mathbf u\mathbf u^{\mathsf T}$. On the way back the $5$ becomes $1/5$, and $A^+=\frac15\,\mathbf u\mathbf u^{\mathsf T}$, which is $A$ divided by $25$. That gives $(1\cdot3+2\cdot1)/25=0.2$ and $(2\cdot3+4\cdot1)/25=0.4$. Such a short way exists only because there is one player and the arm that goes in is also the arm that comes out. For other tables you need $V\Sigma^+U^{\mathsf T}$.

![Figure 6. On the side of the pears there is a line of weights that all give (1, 2). The nearest of them to the origin is (0.2, 0.4).](figs/06-en.svg)

So the rule has two steps, first the nearest, then the shortest. It is a fair rule if both scales are equally good. If you know that one of them has been used as a doorstop, do not believe it half.

::: {.verse}
**The Quarrel of the Scales**

| Two scales fell out about a pear,
|     And neither would give way.
| The truth, if it was anywhere,
|     Had not been weighed that day.
|
| So go as near as you can get,
|     And of the pairs in line
| Take out the shortest of the set:
|     That one will do just fine.
:::

## There and back

The schoolmaster asked what would happen if he pressed the returned disc a second time. A disc would come out, and the way back would give a disc again. Once the height is gone, nothing more is lost. There and back can change a thing the first time, but not the second time. In chapter 10 a machine of this kind was called a projection. $A^+A$ throws every arrow straight down on the row space, and $AA^+$ throws every reading straight on the column space.

![Figure 7. There and back once makes a disc of the ball. There and back again changes nothing.](figs/07-en.svg)

Could somebody else build another honest machine? No, if it obeys four laws. There, back and there again is the same as there: $AA^+A=A$. Back, there and back again is the same as back: $A^+AA^+=A^+$. And both round trips, $AA^+$ and $A^+A$, throw straight, at a right angle, and not at a slant. Why these four leave only one machine, you can read after the box below.

## A speck of dust

In the afternoon the press jammed. A speck of dust had got under the plate, and since then the height was no longer multiplied by $0$ but by $0.000001$. Oliver was delighted. Strictly speaking nothing was lost any more, and one could divide.

He measured how thick the next disc was, and his ruler slipped by $0.01$. On the way back the slip was divided by $0.000001$, and the ball for the schoolmaster, which should have been two wide and two high, was two wide and ten thousand high. The whole mountain came from one slip.

![Figure 8. The factor on the way back, for each pull. It grows without end near 0, and at 0 itself it is 0. The threshold is drawn far too large here, so that you can see it.](figs/08-en.svg)

So a pull of nearly $0$ does more harm than a pull of $0$. That is why one sets a **threshold** before one begins. Each pull that is not above it counts as $0$. How high should it be? One compares it with the slips. With a ruler that is right to one part in a thousand, it makes no sense to believe a pull that is a thousand times weaker than the strongest, because on the way back the slip would then be as large as the arrow itself. In the press the strongest pull is $1$, the threshold is $0.001$, and $0.000001$ lies far below it. One loses something true with this, namely the little that did come through. In return the mountain disappears.

## The road so far

![Figure 9. The way to an honest answer.](figs/09-en.svg)

Oliver took down his sign and wrote a new one, RETURNED AS FAR AS KNOWN. He gave the disc back as a disc, with a slip of paper on which stood "height unknown". Nobody could say whose it was, and so the schoolmaster and the carpenter left it to the girl, who was the only one with a use for it. She put a stick through the middle and had a top.

Alice was still thinking about the threshold. They had thrown away a pull because it was tiny. But a pull of $1$ beside a pull of $20$ is not a speck of dust, and one might be tempted all the same. If one may leave out small things, how much may one leave out?

## The mathematical secret

> Let $A=U\Sigma V^{\mathsf T}$ have $m$ rows, $n$ columns and rank $r$. The table $\Sigma^+$ has $n$ rows and $m$ columns. On its diagonal stand $1/\sigma_1,\dots,1/\sigma_r$, and everything else is $0$.
>
> **Pseudoinverse:** $A^+=V\Sigma^+U^{\mathsf T}=\dfrac{1}{\sigma_1}\mathbf v_1\mathbf u_1^{\mathsf T}+\dots+\dfrac{1}{\sigma_r}\mathbf v_r\mathbf u_r^{\mathsf T}$.
>
> **What it finds:** $\mathbf x^+=A^+\mathbf b$ makes $\lVert A\mathbf x-\mathbf b\rVert$ as small as possible. Of all $\mathbf x$ that do so, it is the only one with the least length $\lVert\mathbf x\rVert$.
>
> **The four laws:** $AA^+A=A$, $\;A^+AA^+=A^+$, $\;(AA^+)^{\mathsf T}=AA^+$, $\;(A^+A)^{\mathsf T}=A^+A$. Only one matrix obeys all of them.
>
> **With a threshold** $\tau>0$: each $\sigma_i\le\tau$ counts as $0$.

Here $\mathbf b$ is what was read, $A\mathbf x$ is what should have been read if $\mathbf x$ were true, and the double lines measure the miss between them. The sign $\tau$ is the Greek letter tau. The third and the fourth law say that a round trip stays the same if you exchange rows and columns, and for a projection this is the same as throwing at a right angle.

Why is there only one such matrix? Try it with the two scales. The reading $(3,1)$ goes back and there again. By the first and the third law it must land on its straight shadow, $(1,2)$. By the second law, the way back from $(3,1)$ is then the same as the way back from $(1,2)$. So we need only the answer for $(1,2)$. The weights $(1,0)$ give $(1,2)$, and so do $(0.2,0.4)$ and all other pairs on the line of Figure 6. Now send these pairs there and back. By the fourth law each falls straight on the line through the origin and $(1,2)$ on the side of the pears, and there they all meet in $(0.2,0.4)$. So the four laws leave no choice. For other tables the reason is the same.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Lost direction | Ball, cylinder and top give one disc | Know when there is no true way back |
| Pseudoinverse | Divide what was pulled, send 0 for the rest | Go back as far as one can see |
| Shortest answer | The right angle at (3, 3) | Choose among many answers |
| Nearest answer | From (3, 1) straight to the line | Answer when the readings quarrel |
| There and back | The disc that stays a disc | Recognize a projection |
| Threshold | The curve cut off before it climbs | Keep a small slip from becoming a mountain |

## Think about it

1. A machine has the plate $\begin{pmatrix}2&0\\0&0\end{pmatrix}$. Somebody shows you $(6,4)$ and says that it has come out of it. What does the pseudoinverse answer, and which part of $(6,4)$ can the machine not have made?
2. One small pear and two large ones weigh $10$ together. The plate is 1 2, and its pseudoinverse is the column with $1/5$ and $2/5$. Which weights does it name? Name another pair that is also right, and compare the lengths.
3. A middle machine pulls by $8$, by $2$ and by $0.0005$. Your ruler is right to one part in a thousand. Which numbers stand on the way back?

::: {.answers}
**Answers.** 1. It answers $(3,0)$, and $(3,0)$ gives $(6,0)$. The part $(0,4)$ cannot have come out, because nothing arrives in that direction. 2. $x=2$ and $y=4$, and $2+2\cdot4=10$. The pair $(10,0)$ is right too, but its length is $10$, and the length of $(2,4)$ is $\sqrt{20}\approx4.47$. 3. A thousandth of $8$ is $0.008$, and $0.0005$ is less. So the numbers are $1/8$, $1/2$ and $0$.
:::

## History notes

**Four laws and an impossible staircase.** Roger Penrose published the four equations in 1955, while he was at Cambridge, and showed that each matrix has exactly one partner that fulfils them all. A year before, at the congress of mathematicians in Amsterdam, he had seen an exhibition of the prints of M. C. Escher. With his father Lionel he then wrote about impossible objects, among them a staircase that always leads upwards, and Escher made a print of it. In 2020 Penrose received the Nobel Prize in Physics for his work on black holes. From a black hole there is no way back either.

*Source: J. J. O'Connor and E. F. Robertson, "Roger Penrose", MacTutor, University of St Andrews. Escher in The Palace, "Ascending and Descending", 2018.*

**Two names and a slip.** The machine of this tale is often called the Moore-Penrose pseudoinverse. In his history of the singular values, G. W. Stewart puts two years beside the name, 1920 for E. H. Moore and 1955 for Penrose, and explains in three lines how to calculate it: divide where the singular value is not $0$, and leave $0$ where it is. Then the printed formula puts $U$ in front and $V^{\mathsf T}$ behind, as on the way in. On the way back they must change places. So it is worth a check each time: the last machine is undone first.

*Source: G. W. Stewart, "On the Early History of the Singular Value Decomposition", SIAM Review 35, 1993, page 563.*
