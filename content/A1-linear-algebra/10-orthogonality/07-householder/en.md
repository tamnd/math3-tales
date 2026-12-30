---
title: The Mirror of Mr Householder
form: 2
quote: "To the garden. For the time being, through the attic."
by: "The signpost in the corridor"
---

Oliver had been standing before the tall mirror in the corridor for ten minutes, and he was losing an argument with it.

He maintained that a mirror exchanges left and right. When he raised his right hand, the boy in the glass raised his left, and that was the proof. The boy in the glass did not deny it.

"He does it on purpose," said Oliver.

But then, asked Alice, why does he not stand on his head? A mirror has no idea which way is up. If it exchanges left and right, it ought to exchange top and bottom as well.

So they made a trial, one direction after another. The window was at Oliver's side, and the ceiling was above him.

| Oliver points | The boy in the glass points |
|---|---|
| up at the ceiling | up at the ceiling |
| at the window beside him | at the window beside him |
| straight at the mirror | straight at Oliver |

Up stayed up, and the window stayed the window. Only one single direction was turned round, and that was the one that goes straight into the glass. Nobody had exchanged any hands. Oliver looks into the glass, and the boy looks out of it. To compare the two, we turn the boy round in our thoughts until he faces the same way as Oliver, and only by this turning does his hand become a left one.

![Figure 1. An arrow that points upwards stays as it is. An arrow that points straight at the glass is turned round, and so is Oliver's arm.](figs/01-en.svg)

Behind the two hung the signpost "To the garden", and it still pointed up askew, as if the garden were in the attic. For this they had come. A mirror was all that the corridor had to offer, and now they knew at least what it does. An upright one leaves up as up, so it is of no use for a crooked sign. But this mirror hung on two pins between its posts, and one could tilt it as far as one liked. Can a tilted mirror bring a signpost level?

## Once to the glass, once more behind it

The direction that goes straight out of the glass is called the **normal** of the mirror, and we write it as an arrow $\mathbf v$. For any arrow $\mathbf x$ we can do what we did with the tower. We split it into a part along $\mathbf v$, which is its shadow on $\mathbf v$, and a rest that is square to $\mathbf v$. The rest lies in the mirror and stays. The shadow is turned round.

To turn it round, one takes it off twice. After the first time the arrow ends on the glass, and after the second time it ends just as far behind it:

$$H\mathbf x=\mathbf x-2\,\frac{\langle\mathbf v,\mathbf x\rangle}{\langle\mathbf v,\mathbf v\rangle}\,\mathbf v$$

Put a mirror along the old road to the tower. The road has the direction $(2,1)$, so $\mathbf v=(-1,2)$ is a normal. The tower stood at $\mathbf x=(4,3)$. The products are $\langle\mathbf v,\mathbf x\rangle=2$ and $\langle\mathbf v,\mathbf v\rangle=5$. Taking off $\tfrac25\mathbf v$ once leads to $(4.4,\ 2.2)$, and there lies the white pebble. Taking it off a second time leads to $(4.8,\ 1.4)$, and there stands the tower in the mirror.

![Figure 2. The way of the tower through the mirror. The pebble lies exactly halfway.](figs/02-en.svg)

How long the normal is does not matter, for if $\mathbf v$ is doubled, then the fraction is halved. It must only not be the arrow $\mathbf 0$, which has no direction.

A mirror keeps every length. The two parts stand at a right angle, so the square of the length is the sum of their two squares, and a square does not care whether its arrow points forwards or backwards. The machine $H$ is therefore an orthogonal matrix, and in the plane it is the flip from the kitchen. In books a flip is called a **reflection**. The mirror has one more good quality. Whoever looks at the reflection of a reflection sees the thing itself, so $HH=I$. This machine is its own way back.

## Which mirror brings it level?

Seen from its nail, the signpost was the arrow $(3,4)$. It is $5$ long. Level, and pointing to the garden, it would be $(5,0)$. A mirror could never make $(6,0)$ of it, because it keeps the length. But will it make $(5,0)$?

The mirror stood on rollers. They pushed it with one side against the wall, so that one of its pins came to stand right at the nail, and Oliver tilted the glass a little more and a little less. Each time the signpost in the glass pointed somewhere else, and its end was always on the same circle. Once it pointed at a jar of plums on the shelf.

![Figure 3. Three tilts of the mirror and three images of the signpost. All of them lie on the circle of radius 5.](figs/03-en.svg)

Alice left the mirror alone and looked at the wall. A mirror moves an arrow only along its normal. The way from the old place to the new one must therefore be the normal itself, and she could simply write it down:

$$\mathbf v=\mathbf x-\mathbf y=(3,4)-(5,0)=(-2,4)$$

She tried it out. The products are $\langle\mathbf v,\mathbf x\rangle=-6+16=10$ and $\langle\mathbf v,\mathbf v\rangle=4+16=20$. Twice $\tfrac{10}{20}$ is $1$, so exactly one whole $\mathbf v$ is taken off, and $(3,4)-(-2,4)=(5,0)$. The mirror itself is square to $\mathbf v$. It runs along the direction $(2,1)$, and so it is tilted far down, almost like a table.

![Figure 4. The difference of the two arrows is the normal. The mirror passes through the middle between them.](figs/04-en.svg)

It was no accident that one whole $\mathbf v$ came out. The two arrows are equally long, and so the way to the middle between their ends is at a right angle to their difference. This way is half of $\mathbf x+\mathbf y$, and the product says:

$$\langle\mathbf x+\mathbf y,\ \mathbf x-\mathbf y\rangle=\|\mathbf x\|^2-\|\mathbf y\|^2=0$$

Four pieces belong to this product, and two of them, $-\langle\mathbf x,\mathbf y\rangle$ and $\langle\mathbf y,\mathbf x\rangle$, have cancelled. So the mirror can go from the nail through this middle. With two arrows of different length the $0$ is missing, and no mirror helps. If $\mathbf x$ and $\mathbf y$ have the same length and are not the same arrow, there is exactly one mirror through the nail that exchanges them. No angle is needed for it, only a subtraction.

They tilted the mirror until it had this direction. In the glass the signpost now pointed level to the garden door, although its words were in mirror writing, as one must expect of a flip. Alice drew the direction of the image on the wall with chalk. This was necessary, for whoever turns the sign turns the image too. Then they rolled the mirror aside, and Oliver turned the real signpost on its nail until it lay on the chalk line. The professor came by and asked who had measured the angle. Nobody had.

## The other mirror

There is a second level arrow of length $5$, the one that points the other way, to the broom cupboard: $(-5,0)$. Its mirror has the normal $(3,4)-(-5,0)=(8,4)$. The two normals have the product $-16+16=0$, so the two mirrors stand square to each other.

![Figure 5. Two mirrors for one signpost. One sends it to the garden, the other to the broom cupboard.](figs/05-en.svg)

In exact arithmetic one is as good as the other. A computer, however, keeps only so many digits, and then there is a great difference. Suppose that the signpost is already nearly level, $\mathbf x=(5,\ 0.2)$, and we calculate with two decimals only. The exact length is $5.004$, and we write $5.00$.

| | the near mirror | the far mirror |
|---|---|---|
| We want | (5.00, 0) | (−5.00, 0) |
| First number of the normal | 5 − 5.00 = 0.00 | 5 + 5.00 = 10.00 |
| It should have been | −0.004 | 10.004 |
| Normal | (0, 0.2) | (10, 0.2) |
| What comes out | (5, −0.20) | (−5.00, 0.00) |

The near mirror has to work with the small difference of two numbers that are nearly equal, and rounding has eaten up all of it. Its image is as crooked as before, only downwards. In the far mirror two numbers are added, and a rounding of $0.004$ does no harm to a $10$. So the rule is: send the arrow to the side where it is not. The minus sign that this brings is no error. One knows about it, and one can take it off at the end.

![Figure 6. The arrow that is nearly level, with the heights drawn ten times too large. The near mirror lies level and sends the arrow down. The far mirror stands upright and hits.](figs/06-en.svg)

::: {.verse}
**Instructions for Tilting a Mirror**

| Don't ask the angle, let it be,
| But mark two places you can see:
| The end you have, the end you need.
| Subtract, and let the answer lead.
| Then set the glass square to that line,
| And level lies the crooked sign.
| But if the two are close, decide
| To send it to the other side.
:::

## A staircase of zeros

For one signpost this would be a lot of trouble. But the columns of a matrix are signposts as well, and "level" then means that all numbers below the first one are $0$. Take

$$A=\begin{pmatrix}1&-4&-3\\2&2&-1\\2&3&1\end{pmatrix}$$

The first column $(1,2,2)$ is $3$ long. The far mirror sends it to $(-3,0,0)$, and its normal is $(1,2,2)-(-3,0,0)=(4,2,2)$. All three columns go through this mirror. The second column $(-4,2,3)$, for example, has the product $-16+4+6=-6$ with the normal, and the normal has the product $24$ with itself. Twice $\tfrac{-6}{24}$ is $-\tfrac12$, so half a normal is added, and $(-2,3,4)$ comes out. Now the lower part of the second column is $(3,4)$, and that is our old signpost. The far mirror for it had the normal $(8,4)$. The first row is finished, and nobody may touch it again. So we put a $0$ in front: a mirror with the normal $(0,8,4)$ changes only the second and the third place. It sends this part to $(-5,0)$.

$$A\ \xrightarrow{\ H_1\ }\ \begin{pmatrix}-3&-2&1\\0&3&1\\0&4&3\end{pmatrix}\ \xrightarrow{\ H_2\ }\ \begin{pmatrix}-3&-2&1\\0&-5&-3\\0&0&1\end{pmatrix}=R$$

Does the second mirror not spoil what the first one has done? It cannot. The first row is safe because of the $0$ in the normal. And the first column $(-3,0,0)$ has the product $0$ with this normal. It lies in the glass, and what lies in the glass stays.

![Figure 7. Two mirrors, and the zeros go down like a staircase. The gold cells are still on the way, and the blue ones are finished.](figs/07-en.svg)

At the end there is a triangle, as with the receipts in William's box, and it is the same thing. We have $H_2H_1A=R$. Each mirror is its own way back, so $A=H_1H_2R$, and $Q=H_1H_2$ is orthogonal, because two machines that keep all lengths keep them together as well. That is $A=QR$ once more. William takes off shadows until the bars are straight, and the receipts are left over. The mirrors make zeros until the receipts are left, and the bars come out by the way. If the columns are independent, the two results can differ only in signs, because the far mirrors like to put a minus on the diagonal.

## The bar that was nearly flat

A promise from the workshop is still open. If one of the slanted bars lies nearly in the plane of the others, the process of William leaves a tiny rest, and most of this rest is rounding error. Alice let the professor's computer straighten the bars $(1,\tfrac12,\tfrac13,\dots)$, $(\tfrac12,\tfrac13,\tfrac14,\dots)$, $(\tfrac13,\tfrac14,\tfrac15,\dots)$ and so on, which lean on each other more and more. With four bars each has four numbers, and with eight bars each has eight.

The computer did it in three ways. First it worked as William does and measured every shadow on the bar as it came. Then it measured each shadow on what was still left of the bar, after the earlier shadows were off. On paper this gives the same, as we saw in the workshop. The third time it used mirrors. After each run Alice looked for the two new bars whose angle was farthest from $90°$.

| Number of bars | Worst angle, measured on the bar as it came | Worst angle, measured on what is left | Worst angle, mirrors |
|---:|---:|---:|---:|
| 4 | 90° | 90° | 90° |
| 6 | 90° | 90° | 90° |
| 8 | less than 1° | 90° | 90° |
| 12 | less than 1° | less than 80° | 90° |

![Figure 8. The two worst of eight new bars. On the left each shadow was measured on the bar as it came, on the right mirrors did the work.](figs/08-en.svg)

With eight bars two of William's "straight" ones lay almost on top of each other. Every shadow carries a small rounding error, and when nearly the whole bar is taken off, hardly anything but these errors is left. Whoever measures on what is left also measures the errors made so far, and takes a part of them off again. That helps for a long time, but with twelve bars it no longer helps enough.

The mirrors did not notice any difficulty. The reason is that a mirror is a mirror whatever its normal is. Even if a rounding error turns the normal a little, the machine is still orthogonal, and orthogonal machines do not make old errors larger, as the crumb in the kitchen has shown. For a few bars that lean only a little, William's way is good and easier to understand. But the usual computer programs for $A=QR$ work with mirrors.

They do not even write the matrix $H$ down. For a column of a thousand numbers it would have a million entries. The formula needs only products of lists and one subtraction, and that is a few thousand small steps.

## The road so far

![Figure 9. From an argument with a mirror to a triangle of zeros.](figs/09-en.svg)

The signpost points to the garden now, and Oliver has made peace with the boy in the glass. He maintains that he was right about the hands and only wrong about the reason.

From the small theatre to this corridor the same thing helped again and again. Two directions at a right angle do not disturb each other, and so one may ask about the first and leave the second in peace. At the end of the corridor there is a door that nobody had ever found open. Today it was, and on it hung a card in the professor's handwriting: "Laboratory. Everything may be touched." What does one see if one tilts the mirror with one's own hand?

## The mathematical secret

> For $\mathbf v\ne\mathbf 0$, the **Householder reflection** with the normal $\mathbf v$ is
>
> $$H=I-2\,\frac{\mathbf v\mathbf v^{\mathsf T}}{\mathbf v^{\mathsf T}\mathbf v},\qquad H\mathbf x=\mathbf x-2\,\frac{\langle\mathbf v,\mathbf x\rangle}{\langle\mathbf v,\mathbf v\rangle}\,\mathbf v$$
>
> It satisfies $H^{\mathsf T}=H$ and $HH=I$, so $H$ is orthogonal. It sends $\mathbf v$ to $-\mathbf v$, and every arrow square to $\mathbf v$ stays.
>
> **Target:** if $\|\mathbf x\|=\|\mathbf y\|$ and $\mathbf x\ne\mathbf y$, then $\mathbf v=\mathbf x-\mathbf y$ gives $H\mathbf x=\mathbf y$.
>
> **QR with mirrors:** for a square matrix $A$ with $n$ columns, at most $n-1$ reflections give a triangle, $H_{n-1}\cdots H_1A=R$. Then $A=QR$ with $Q=H_1\cdots H_{n-1}$.

In $\mathbf v\mathbf v^{\mathsf T}$ a column stands before a row. This product is a whole matrix, with the entry $v_iv_j$ in row $i$ and column $j$. In $\mathbf v^{\mathsf T}\mathbf v$ the row stands first, and this is the number $\langle\mathbf v,\mathbf v\rangle$. So the first formula says: leave everything as it is, and take off the shadow on $\mathbf v$ twice.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Normal | The arm that points straight at the glass | Describe a mirror by one arrow |
| Take off twice | Tower, pebble, tower in the mirror | Calculate the image |
| $HH=I$ | The reflection of a reflection | Go back with the same mirror |
| $\mathbf v=\mathbf x-\mathbf y$ | The mirror through the middle | Send an arrow where one wants it |
| The far mirror | The signpost to the broom cupboard | Lose nothing by rounding |
| Mirrors for $A=QR$ | A staircase of zeros | Get columns that stay square |

## Think about it

1. Which mirror exchanges $(0,1)$ and $(1,0)$? Find a normal and the direction of the mirror.
2. A signpost points to $(-3,4)$. Which of the two level targets is the safe one for a computer, and what is the normal?
3. In space a mirror has the normal $(1,1,1)$. Where does $(1,2,3)$ go?

::: {.answers}
**Answers.** 1. The difference is $(0,1)-(1,0)=(-1,1)$, and the mirror stands along $(1,1)$. 2. The arrow points to the left, so the far target is $(5,0)$. The normal is $(-3,4)-(5,0)=(-8,4)$. 3. The products are $6$ and $3$, and twice $\tfrac63$ is $4$. So $(1,2,3)-4\,(1,1,1)=(-3,-2,-1)$. Both arrows have the squared length $14$.
:::

## History notes

**A philosopher among the matrices.** Alston Householder studied philosophy first. He became a doctor of mathematics in Chicago in 1937 and worked for eight years on the mathematics of living things. In 1946 he went to the laboratory at Oak Ridge in Tennessee, where he turned to calculating with the new computers. His paper on the mirrors appeared in 1958. It fills four pages, from page 339 to page 342, and it uses the same trick as Alice: one difference of two arrows, and a whole column becomes level.

*Sources: J. J. O'Connor and E. F. Robertson, "Alston Scott Householder", MacTutor, University of St Andrews; A. S. Householder, "Unitary Triangularization of a Nonsymmetric Matrix", Journal of the ACM 5 (1958), 339 to 342.*

**Order in the chaos.** In the 1950s there was a great number of methods for large systems of equations, and nobody had compared them properly. James Wilkinson, who was a master of this subject himself, wrote that the order in this chaos is mainly due to Householder. He had shown that many methods with quite different faces were at bottom the same one. In April 1961 he invited people from all over the world to Tennessee to talk about such questions. They still meet, and the meetings now bear his name. Two roads to $A=QR$, one with shadows and one with mirrors, are a good example for them.

*Source: J. J. O'Connor and E. F. Robertson, "Alston Scott Householder", MacTutor, University of St Andrews.*
