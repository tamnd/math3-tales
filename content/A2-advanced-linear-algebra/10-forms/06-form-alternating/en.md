---
title: Against Oneself
form: 2
quote: "I played chess against myself all evening. I came second."
by: "Oliver"
---

On the meter hung a label with the word "Broken". Below it hung a second label, in the hand of the floor layer: "Not broken. Badly used."

Oliver wished to know who was right, and he stood on it. He pushed both soles one step forward, and the hand stayed at $0$. He pushed both to the right, both back, both askew: $0$. He tried long pushes and short ones. "Broken," said Oliver, and he underlined the word on the first label.

The plate of this meter is $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. For the arrows $\mathbf u=(u_1,u_2)$ on the left and $\mathbf v=(v_1,v_2)$ on the right it shows

$$B(\mathbf u,\mathbf v)=u_1v_2-u_2v_1.$$

Alice had read the second label more slowly. "Give me your left foot," she said. She put his left foot on $(3,1)$ and his right foot on $(1,2)$, so that he looked like somebody who climbs into a boat. The hand jumped to $3\cdot2-1\cdot1=5$. Then he had to cross his legs and change the arrows, and the hand jumped to $-5$. When he fell over, both soles slid the same way, and it lay at $0$ again.

## Five what?

Draw the two arrows from one point and complete them to a parallelogram. It lies in a box of $4$ by $3$. Around it there are two triangles with the area $\frac32$, two with the area $1$ and two squares with the area $1$, and $12-3-2-2=5$. So the meter shows an area. It has a sign, too: plus if one turns to the left on the short way from the first arrow to the second, and minus if one turns to the right.

![Figure 1. The parallelogram on (3, 1) and (1, 2) in its box. Turning left from u to v gives 5, and from v to u the same area counts −5.](figs/01-en.svg)

And if both arrows are the same? Then the parallelogram is squashed flat, and a flat thing has the area $0$. The meter was in order all the time. It compares two arrows, and Oliver had always given it one.

A bilinear form with $B(\mathbf v,\mathbf v)=0$ for each vector $\mathbf v$ is called **alternating**. In daily life lamps alternate. Here two arrows change places, and the sign alternates with them. This need not be demanded separately, it comes for free. Put the sum $\mathbf u+\mathbf v$ under both feet:

$$0=B(\mathbf u+\mathbf v,\mathbf u+\mathbf v)=B(\mathbf u,\mathbf v)+B(\mathbf v,\mathbf u).$$

The two other readings are $0$ and have dropped out. So $B(\mathbf v,\mathbf u)=-B(\mathbf u,\mathbf v)$, and the plate has zeros on its diagonal and opposite numbers on the two sides of it.

Does it also work backwards? If the sign always changes, then $B(\mathbf v,\mathbf v)=-B(\mathbf v,\mathbf v)$, so twice the reading is $0$. If $1+1$ is not $0$ in the field, as with fractions, then the reading itself is $0$. On the clock with two hours this does not follow: there $1+1=0$, and the meter $u_1v_1$ changes its sign, because $1$ and $-1$ are the same hour, and yet $(1,0)$ reads $1$ with itself. For this reason the definition speaks of $B(\mathbf v,\mathbf v)$ and not of the sign.

::: {.verse}
**The Meter for Two**

| I set both feet the self-same way.
| The needle had no word to say.
| I turned one foot, and there it went:
| Five tiles was what the needle meant.
|
| I changed my feet. It said the same,
| But with a minus to its name.
| One arrow twice will read as nought,
| So see that two of them are brought.
:::

## What minus areas are good for

A surveyor stood in a field with the corners $(1,1)$, $(4,2)$, $(5,5)$ and $(2,4)$ and wanted its area. He put each corner on the left sole and the next corner on the right one, once around against the clock.

| From | To | Reading |
|---|---|---:|
| (1, 1) | (4, 2) | -2 |
| (4, 2) | (5, 5) | 10 |
| (5, 5) | (2, 4) | 10 |
| (2, 4) | (1, 1) | -2 |

The sum is $16$, and half of it is the area, $8$. Had he gone round with the clock, each reading would have the other sign, and the sum would be $-16$. Why half, and why does it work? Each reading is a parallelogram, and half of it is the triangle between $(0,0)$ and one side of the field. Here the far sides give large triangles with plus. The near sides give small ones with minus, and these take away just what lies between $(0,0)$ and the field. In this way one calculates the area of each field with straight sides that do not cross, with any number of corners.

![Figure 2. The field and the triangles from (0, 0). The two large ones count plus. The two small ones, shaded, count minus and cut off what lies outside.](figs/02-en.svg)

## One arrow too many

In the corner stood a larger meter, for arrows in space, with the plate

$$K=\begin{pmatrix}0&1&2\\-1&0&3\\-2&-3&0\end{pmatrix}.$$

Zeros on the diagonal, opposite numbers beside it: alternating. It adds three signed areas: $u_1v_2-u_2v_1$ once, $u_1v_3-u_3v_1$ twice and $u_2v_3-u_3v_2$ three times. Then Alice found the arrow $(3,-2,1)$. It reads $0$ with itself, that goes without saying. But it also reads $0$ against $(1,0,0)$, for $3\cdot0-2\cdot(-1)+1\cdot(-2)=0$, and against $(0,1,0)$, for $3\cdot1-2\cdot0+1\cdot(-3)=0$, and against $(0,0,1)$, for $3\cdot2-2\cdot3+1\cdot0=0$. So it reads $0$ against everything. In the words of the first tale, this meter is degenerate.

![Figure 3. What the meter for space sees. The picture is turned so that the light along (3, −2, 1) falls straight down on a plane. The meter reads the area of the shadow times √14. An arrow along the light has no shadow.](figs/03-en.svg)

This meter too measures an area, that of a shadow. Let light fall along $(3,-2,1)$ on a plane at right angles to it. The shadow of an arrow is the arrow plus some multiple of $(3,-2,1)$, and this multiple adds $0$ to each reading. So the meter cannot tell two arrows from their shadows. And in the plane of the shadows an alternating meter shows the signed area times a fixed number, as the meter of this tale does with the number $1$. Here the number is $\sqrt{14}$, the length of $(3,-2,1)$. We take this last point on trust.

"Then we take other numbers," said Oliver. He filled the three free places with $1$, $1$ and $1$, with $5$, $0$ and $2$, with $7$, $8$ and $9$. Each time Alice found an arrow that got lost. Is he unlucky?

## Shoes in a cupboard

He is not, and the reason lies in every cupboard. Take two arrows that do not read $0$ with each other, and divide one of them by this reading. Now they read $1$. Call them $\mathbf e$ and $\mathbf f$. They are a pair, like a left shoe and a right shoe. Each other arrow $\mathbf v$ can now be changed so that it has nothing to do with this pair:

$$\mathbf v'=\mathbf v-B(\mathbf v,\mathbf f)\,\mathbf e+B(\mathbf v,\mathbf e)\,\mathbf f.$$

Check it: $B(\mathbf e,\mathbf v')=B(\mathbf e,\mathbf v)+B(\mathbf v,\mathbf e)=0$, because $B(\mathbf e,\mathbf e)=0$ and $B(\mathbf e,\mathbf f)=1$. And $B(\mathbf f,\mathbf v')=B(\mathbf f,\mathbf v)+B(\mathbf v,\mathbf f)=0$, because $B(\mathbf f,\mathbf e)=-1$. For the meter $K$ the first pair is $(1,0,0)$ and $(0,1,0)$. The third rod reads $-2$ against the first and $-3$ against the second, so it becomes $(0,0,1)+3(1,0,0)-2(0,1,0)=(3,-2,1)$. There is our lost arrow! It is alone in the cupboard, and an arrow alone reads $0$ with everything that is left, namely with itself.

If more arrows are left, one looks for the next pair among them, and so on, until all that remain read $0$ with each other. With four rods it can look like this.

![Figure 4. A plate with four rows, before and after the sorting. The new rods are (1, 0, 0, 0) with (0, 1, 0, 0) and (2, −1, 1, 0) with (1/4, −1/2, 0, 1/4).](figs/04-en.svg)

So each alternating meter has a plate of small blocks $\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, and after them zeros. The rank counts the rods that found a partner, and pairs make an even number.

| Dimension | Possible ranks | At least lost |
|---|---|---|
| 1 | 0 | 1 direction |
| 2 | 0, 2 | nothing |
| 3 | 0, 2 | 1 direction |
| 4 | 0, 2, 4 | nothing |
| 5 | 0, 2, 4 | 1 direction |

In an odd number of dimensions one shoe is always left over. That is why Oliver loses an arrow with every plate of three rows, and why its determinant is always $0$.

## Nothing to count but pairs

The floor layer wanted to enter pluses and minuses in her book, as with the other floors. But who is the plus here? If the two shoes change places, the reading $1$ becomes $-1$, and if one of them is turned round, it is $1$ again. A sign that one can turn off with a flick of the wrist is no property of the meter. What stays is the number of pairs. Nor did we need a root or a comparison with zero anywhere, only the four operations. So this holds over each field: with the same rank, two alternating meters on spaces of the same dimension are the same meter in other rods.

And rods at right angles for the meter, with which all symmetric floors were cleared? They do not exist here, unless the meter always shows $0$. For each rod reads $0$ with itself, and if they also read $0$ with each other, the plate is empty.

![Figure 5. Three pairs of rods for the meter of the plane. The shapes differ, the area is 1 each time, and the plate is the same.](figs/05-en.svg)

In the plane there are many such pairs of rods. For two of them the matrix $P$ that leads from one to the other has the determinant $1$, because it must not change areas. Physicists meet this meter when something swings without friction. They draw a point with the position to the right and the momentum, which is mass times speed, upwards. As time goes on, a small patch of such points changes its shape, but its area stays.

## The road so far

![Figure 6. From a dial that never moves to pairs of rods.](figs/06-en.svg)

Oliver took down both labels and wrote a new one: "Needs two arrows." Then he played chess against Alice and came second again.

Under the meter lay a delivery note for the next floor. The order had four numbers, and two of them were $i$ and $-i$, the numbers whose square is $-1$. Turn an arrow by $i$ twice, and it points backwards. The floor layer looked into her book with its two columns, plus and minus. In which of them does one enter an $i$?

## The mathematical secret

> **Alternating form:** a bilinear form $B$ on $V$ with $B(\mathbf v,\mathbf v)=0$ for each $\mathbf v$ in $V$. Then $B(\mathbf v,\mathbf u)=-B(\mathbf u,\mathbf v)$. If $1+1\neq0$ in the field, the converse holds too.
>
> **Symplectic basis:** let $V$ have finite dimension over any field. For each alternating form $B$ there is a basis $\mathbf e_1,\dots,\mathbf e_m,\mathbf f_1,\dots,\mathbf f_m,\mathbf z_1,\dots,\mathbf z_r$ with $B(\mathbf e_k,\mathbf f_k)=1=-B(\mathbf f_k,\mathbf e_k)$, and with $B=0$ for all other pairs of basis vectors.
>
> **Even rank:** the rank of an alternating form is $2m$. Two alternating forms on $V$ are equivalent if and only if they have the same rank.

The vectors $\mathbf z_1,\dots,\mathbf z_r$ are the shoes without a partner. They span the space of all vectors that read $0$ against everything. If $r=0$, the form is called symplectic, and this is possible only in even dimension.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Alternating | Both feet the same way: $0$ | Compare two arrows, never one |
| The sign | Turn left or turn right | Tell the two sides of an area apart |
| Signed area | $u_1v_2-u_2v_1$ | Fields with any number of corners |
| Pairs | Shoes in a cupboard | See why the rank is even |
| Odd dimension | One shoe is left over | Know that a direction gets lost |

## Think about it

1. What do $(2,5)$ and $(4,1)$ read on the meter of the plane? Which triangle has half of this area?
2. The meter $u_1v_3-u_3v_1+2u_2v_3-2u_3v_2$ takes arrows from space. Find one pair of rods and the arrow that gets lost.
3. Someone says he has an alternating form of rank $3$ on a space of dimension $4$. What do you tell him?

::: {.answers}
**Answers.** 1. $2\cdot1-5\cdot4=-18$. The triangle with the corners $(0,0)$, $(2,5)$, $(4,1)$ has the area $9$. 2. $(1,0,0)$ and $(0,0,1)$ read $1$. The second rod $(0,1,0)$ reads $0$ against the first and $2$ against the third, so it becomes $(0,1,0)-2(1,0,0)=(-2,1,0)$. It reads $0$ against everything. 3. That he should look again. The rods with a partner make pairs, so the rank is $0$, $2$ or $4$.
:::

## History notes

**A name that got in the way.** For the changes of rods that keep such a meter, Hermann Weyl had long used the name "complex group". It came from complexes of lines, and with complex numbers it had nothing to do. In his book *The Classical Groups* of 1939 he wrote that the name had become "more and more embarrassing", because everybody thought of complex numbers. So he put a Greek word in place of the Latin one and got "symplectic". An older name was "Abelian linear group", in honour of Abel, who had studied it first.

*Source: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*

**A famous lodger.** When Gauss came to Helmstedt in 1798, he heard the lectures of Johann Friedrich Pfaff and even lived in his house. Pfaff's most important work appeared in 1815, when he was nearly fifty. It was about differential equations, and the forms in it bear his name. Gauss praised it in a review, but its weight was not recognised until Jacobi wrote about it in 1827. A number of our plates is also named after Pfaff, the Pfaffian. In the plate with four rows from Figure 4 it is $1\cdot1-1\cdot1+2\cdot2=4$, and its square $16$ is the determinant.

*Source: J. J. O'Connor and E. F. Robertson, "Johann Friedrich Pfaff", MacTutor.*
