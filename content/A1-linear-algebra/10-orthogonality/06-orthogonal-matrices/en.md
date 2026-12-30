---
title: The Machine That Kept Every Distance
form: 2
quote: "I weigh exactly what I weighed this morning, and yet the tin pretends not to know me."
by: "The gingerbread man, after the first machine"
---

The tin cutter in Professor Abel's kitchen is older than the professor, and in all these years it has not once been wrong about a gingerbread man. After the baking one lays it over him. If it fits, he is a gingerbread man. If it does not fit, he is a biscuit.

This afternoon eleven men lay in good order on the baking sheet, and for the twelfth there was no room, because he lay crosswise. Somebody would have to turn him. But he was still soft, and whoever pushes soft dough with his fingers gets a biscuit. For such cases there was now a machine. William had built it from the brass that was left over from the shed.

It had an oak plate with squares on it, and in front two brass pointers like those of a clock, but each could be set to any place and to any length. The middle of the plate always stays where it is. The first pointer shows where the place $(1,0)$ goes, and the second one shows where $(0,1)$ goes. That is all one can set, and it is all one needs. The place $(3,4)$ lies three steps along the one and four along the other, and so it goes to three times the first pointer plus four times the second. Such a machine is a matrix, and the two pointers are its columns (Chapter 3).

"Set it as you like," said the professor. "But he must come out exactly as he went in, only turned."

The tin was to be the judge. It fits when every distance between two places of the man is the same as before. For which positions of the pointers does that happen?

![Figure 1. The plate, the two pointers and the gingerbread man. His navel, a raisin, lies on the middle of the plate.](figs/01-en.svg)

## Not one crumb was lost

Oliver knew a number that seemed made for this. The determinant says how many times larger an area becomes (Chapter 7). He wanted no change, so he wanted the determinant $1$, and he left the first pointer at $(1,0)$ and put the second at $(1,1)$:

$$S=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad\det S=1\cdot1-0\cdot1=1$$

The man came out in a slant, as if he were walking against the wind. He was as thick as before, so a pair of scales could judge his area. The professor weighed him, and not one crumb was lost. But the tin did not fit.

![Figure 2. The first machine. There is as much dough as before, but the man leans out of his tin.](figs/02-en.svg)

The determinant counts dough. It knows nothing of distances, and some of them had grown while others had shrunk. The two places $(1,1)$ and $(-1,1)$ had been equally far from the raisin before. Now the first was at the sum of the two pointers, $(2,1)$, and the second at their difference, $(0,1)$. The squares of these lengths are $5$ and $1$. The difference of $4$ comes from the product of the pointers, which is $1$ here. If we call them $\mathbf u$ and $\mathbf v$, the square of the sum is $\|\mathbf u\|^2+\|\mathbf v\|^2+2\langle\mathbf u,\mathbf v\rangle$, and for the difference the last part has a minus sign. Everything else is the same, so the two squares differ by four times the product. The two are equally long only when the pointers stand at a right angle, and these two did not.

## A right angle, and still too large

So the pointers went to $(1,1)$ and $(-1,1)$. Their product is $-1+1=0$. This time the man was turned by $45$ degrees, his arms and legs stood as they should, and he was enormous. The tin lay on his belly like a stamp on a letter. The scales noticed nothing, for he covered twice the area and was half as thick.

![Figure 3. The second machine. All distances have grown by the same factor, and he covers twice the area.](figs/03-en.svg)

The professor thought this machine a good one for days with many guests. It was the wrong one all the same. Each of its pointers is $\sqrt2\approx1.41$ long, and so every arrow became $1.41$ times as long. The place $(1,0)$ goes to the end of the first pointer. If its distance from the raisin is to stay $1$, the pointer must have the length $1$, and the same holds for the other one.

Two conditions, then: length $1$, and a right angle. Those are the perfect rulers from the duck pond. Alice set the pointers to $(\tfrac35,\tfrac45)$ and $(-\tfrac45,\tfrac35)$:

$$Q=\frac15\begin{pmatrix}3&-4\\4&3\end{pmatrix}$$

The man came out turned by about $53$ degrees. The tin went over him with a small click.

| Distance from the raisin to | before | first machine | second machine | third machine |
|---|---:|---:|---:|---:|
| (1, 0) | 1 | 1 | 1.41 | 1 |
| his nose, (0, 1) | 1 | 1.41 | 1.41 | 1 |
| his raised hand, (1, 1) | 1.41 | 2.24 | 2 | 1.41 |
| (−1, 1) | 1.41 | 1 | 2 | 1.41 |

![Figure 4. The third machine. The pointers are perfect rulers, and the tin fits.](figs/04-en.svg)

## Why the tin fits everywhere

Four places are not all places, and Oliver, who had once trusted three stones, asked about the others. The reason comes from the pond as well. The arrow $(x_1,x_2)$ goes to $x_1\mathbf q_1+x_2\mathbf q_2$. On perfect rulers the squares of the coordinates add up to the square of the length, so the new arrow has the squared length $x_1^2+x_2^2$. That is the squared length of the old one.

This holds for every arrow, and also for the arrow from the nose to the raised hand. That arrow is the difference of two places, and a matrix takes the difference of two places to the difference of their new places. So all distances stay. With them stay the angles, because three sides leave a triangle no choice of its angles. And if all distances and angles are kept, the tin ought to fit. At least nobody at the table doubted it yet.

The areas stay for the same reason. Three sides fix a triangle, and its area with it, and one can cut the whole man into small triangles.

A square matrix whose columns are perfect rulers is called an **orthogonal matrix**. The name is too modest. It speaks only of the right angles, and the length $1$ is meant as well. The whole condition stands in the table of products, and that table must be the identity matrix:

$$Q^{\mathsf T}Q=\begin{pmatrix}1&0\\0&1\end{pmatrix}=I$$

For the first machine the table of products has the rows $(1,1)$ and $(1,2)$, and for the second one the rows $(2,0)$ and $(0,2)$. One can read from them what the tin had found out.

## The way back

The man had been turned to the left, and the gap in the row needed him turned to the right. So he had to go back first. Back means a machine that undoes the other one, and we know from earlier chapters that finding an inverse matrix can cost a whole evening.

Here it costs nothing. Read the line above once more. Two matrices multiplied are two machines, one after the other, and $I$ is the machine that does nothing. So $Q^{\mathsf T}$ after $Q$ changes nothing. The machine for the way back is $Q^{\mathsf T}$, and one only has to exchange rows and columns. The pointers then stand at $(\tfrac35,-\tfrac45)$ and $(\tfrac45,\tfrac35)$. For the first machine this trick fails, because its way back has the pointers $(1,0)$ and $(-1,1)$, and that is not $S^{\mathsf T}$.

For a square matrix the other order works too, $QQ^{\mathsf T}=I$, because an inverse undoes its matrix whichever of the two goes first (Chapter 3). So the rows are perfect rulers as well.

With a matrix that is not square one must be careful. The professor lets his gingerbread cool on a slanted shelf, and a second machine lays it there. The machine takes two numbers, a place on the plate, and gives three, a place in the room. Its two pointers are $\tfrac13(2,-2,1)$ and $\tfrac13(1,2,2)$, and these are perfect rulers too. So the man keeps every distance on the shelf.

The way back takes three numbers and gives two: $Q^{\mathsf T}$ makes the products with the two pointers. It brings the man home to the plate. But send a fly from the middle of the room through $Q^{\mathsf T}$, and then through $Q$. It does not come back to where it was. It lands on the shelf, at its own shadow, because everything that $Q$ gives lies on the shelf. Here $QQ^{\mathsf T}$ is not $I$, and therefore only square matrices bear the name "orthogonal".

![Figure 5. A machine with two pointers in the room lays the man on a slanted shelf. He keeps his shape. The fly goes through both machines and ends on the shelf.](figs/05-en.svg)

## The other hand

How many orthogonal machines are there for the plate? The first pointer may point anywhere, as long as its length is $1$. Suppose it stands at $(\tfrac35,\tfrac45)$. The second pointer must be square to it and of length $1$, and for this there are exactly two places.

![Figure 6. When the first pointer is set, only two places are left for the second.](figs/06-en.svg)

One of them we know. Alice tried the other, $(\tfrac45,-\tfrac35)$. All distances were right, and yet the tin did not fit, however she turned it. The man had always raised his left hand, and now he was raising his right.

She thought for a moment, turned the tin over, and it fitted.

![Figure 7. The fourth machine flips the man over along the dashed line. Now he raises the other hand.](figs/07-en.svg)

This machine does not turn, it **flips**. In the next tale the same thing is called a reflection. The line in the direction $(2,1)$ stays as it is: twice the first pointer and once the second make $(\tfrac{10}5,\tfrac55)$, which is $(2,1)$ again. Everything else goes to the other side of it, as in a mirror. The determinant notices it at once. An orthogonal matrix keeps all areas, so its determinant can only be $1$ or $-1$, and the sign says on which side the man is lying.

| | a turn | a flip |
|---|---|---|
| Second pointer | a quarter turn to the left of the first | a quarter turn to the right of the first |
| Determinant | 1 | −1 |
| The tin | fits | fits when it is turned over |
| What stays in its place | only the middle, unless nothing is turned at all | a whole line, the mirror |
| Done twice | twice the angle | as if nothing had happened |

There is no third kind on the plate, because there is no third place for the second pointer. And turns alone never make a flip: for machines one after the other the determinants are multiplied (Chapter 7), and $1\cdot1$ is always $1$. To flip him, one must lift him off the table.

In space, too, turns make only turns. Turn an apple about its middle, this way and that way, as often as you like. In the end there is a straight line through the middle on which every point lies where it lay at first. You could push a knitting needle through it and get the same result with a single turn about the needle. Puzzle 4 shows why the line is always there.

::: {.verse}
**The Judgement of the Tin**

| Go turn him left, go turn him right:
| The tin will fit him, snug and tight.
| And if you flip him on his face,
| Then flip the tin, it finds its place.
| But push him flat or pull him wide,
| And part of him will hang outside.
| So ask the tin and not your eyes:
| It knows the shape, it knows the size.
:::

## One crumb, a thousand times

What is such a machine good for, if one does not bake? For everything that is turned again and again: a picture on a screen, the arm of a robot, a long calculation. Suppose that a crumb lies a thousandth of a unit above its right place. The machine treats this small arrow like any other arrow. An orthogonal machine leaves it its length, after one run and after a thousand, and the other two do not.

| Runs | a crumb in the first machine | in the second | in the third |
|---:|---:|---:|---:|
| 0 | 0.001 | 0.001 | 0.001 |
| 20 | 0.020 | 1.024 | 0.001 |
| 1000 | 1.000 | larger than the kitchen | 0.001 |

![Figure 8. One small error, and what becomes of it in twenty runs. The second machine leaves the picture after nine. Only in the third does the error stay as small as it was.](figs/08-en.svg)

No machine of brass is exact, and a computer rounds its numbers. So a new small error can be added at every run. But the old ones are not made larger, and for this reason many long calculations on computers are built from orthogonal matrices. The next tale shows one of them.

## The road so far

![Figure 9. From a crooked man to a machine that one can run backwards.](figs/09-en.svg)

So this is what a machine does whose columns are perfect rulers. It moves things, and it does not change them. The twelfth man was turned the right way round and lay in the row with the others until four o'clock. The leaning one tasted the same.

On the way out Alice and Oliver passed the signpost in the corridor. It says "To the garden", and since William hung it, it has pointed up askew, as if the garden were in the attic. A machine that turns it level must exist, but to set its pointers one would have to know the angle. In the corridor there is no protractor, only a tall mirror. Can a mirror bring a signpost level?

## The mathematical secret

> An **orthogonal matrix** is a square matrix $Q$ whose columns are orthonormal. In short: $Q^{\mathsf T}Q=I$. Then
>
> $$\langle Q\mathbf x,Q\mathbf y\rangle=\langle\mathbf x,\mathbf y\rangle,\qquad\|Q\mathbf x\|=\|\mathbf x\|,\qquad Q^{-1}=Q^{\mathsf T}$$
>
> for all $\mathbf x,\mathbf y$. The product of two orthogonal matrices is orthogonal, and $\det Q=\pm1$.
>
> **In the plane** there are exactly two kinds:
>
> $$\begin{pmatrix}c&-s\\s&c\end{pmatrix}\ \text{(turn)},\qquad\begin{pmatrix}c&s\\s&-c\end{pmatrix}\ \text{(flip)},\qquad c^2+s^2=1$$
>
> **If $Q$ has more rows than columns** and $Q^{\mathsf T}Q=I$, then it keeps lengths too, but $QQ^{\mathsf T}\ne I$. This product is the projection on the column space.

$Q^{-1}$ is the machine for the way back, and $\pm1$ means "$1$ or $-1$". The pair $(c,s)$ is the first pointer. The first formula says that the products stay the same, and lengths and angles are made from products.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Orthogonal matrix | The tin clicks over the man | Move things without changing them |
| $Q^{\mathsf T}Q=I$ | Two pointers, square and of length $1$ | Test a machine without trying all places |
| $Q^{-1}=Q^{\mathsf T}$ | The man goes back to his old place | Undo it for nothing |
| $\det Q=1$ | He raises the same hand | Know a turn |
| $\det Q=-1$ | The tin must be turned over | Know a flip |
| $\lVert Q\mathbf e\rVert=\lVert\mathbf e\rVert$ | A crumb that stays a crumb | Calculate for a long time in safety |

## Think about it

1. Which of these machines is orthogonal? The first has the pointers $(\tfrac5{13},\tfrac{12}{13})$ and $(-\tfrac{12}{13},\tfrac5{13})$, the second $(2,0)$ and $(0,\tfrac12)$, the third $(0,1)$ and $(1,0)$.
2. The first machine of question 1 has sent a crumb to $(13,26)$. Where did the crumb lie before?
3. The man is flipped, and then flipped again along some other line. Must one turn the tin over?
4. The apple: let $Q$ be a $3\times3$ orthogonal matrix with $\det Q=1$. Multiply $Q^{\mathsf T}(Q-I)$ out and compare it with $Q-I$. What must $\det(Q-I)$ be, and why does some arrow stay where it is?

::: {.answers}
**Answers.** 1. The first and the third. The second has a right angle and the determinant $1$, but its pointers have the lengths $2$ and $\tfrac12$. The third is a flip. 2. The way back is $Q^{\mathsf T}$, so one takes the products with the two pointers: $5+24=29$ and $-12+10=-2$. The crumb lay at $(29,-2)$, and $29^2+2^2=13^2+26^2=845$. 3. No. The determinant is $(-1)\cdot(-1)=1$, so the result is a turn. 4. $Q^{\mathsf T}(Q-I)=I-Q^{\mathsf T}$, and this is $-(Q-I)$ with rows and columns exchanged. Now take determinants. Exchanging rows and columns does not change them (Chapter 7). On the left stands $1\cdot\det(Q-I)$. On the right each of the three columns has changed its sign, which gives $-\det(Q-I)$. A number that is its own opposite is $0$. So $Q-I$ sends some arrow other than $\mathbf 0$ to $\mathbf 0$, and $Q$ leaves this arrow where it is. In the plane there are only two columns, the signs cancel, and nothing follows.
:::

## History notes

**The line in the ball.** The apple with the needle is a theorem of Leonhard Euler. He wrote it down in 1775, and it was printed the next year in the papers of the Academy in Petersburg. In whatever way a sphere is turned about its centre, he says there, one can always find a diameter whose direction in the new position is the same as in the old one. In our words: every $3\times3$ orthogonal matrix with determinant $1$ is a turn about an axis. The number of small turns that led there does not matter.

*Source: L. Euler, "Formulae generales pro translatione quacunque corporum rigidorum" (E478), Novi Commentarii academiae scientiarum Petropolitanae 20 (1776), 189 to 207.*

**A name before its definition.** Charles Hermite used the words "orthogonal matrix" in 1854. A formal definition came only in 1878, from Georg Frobenius. So the word was in print for twenty-four years before a paper said in so many words what it means. Today the definition is one short line, $Q^{\mathsf T}Q=I$, and it can be tested with a pencil.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", letter O, MacTutor, University of St Andrews.*
