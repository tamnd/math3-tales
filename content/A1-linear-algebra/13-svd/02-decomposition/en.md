---
title: Three Machines for a Thousand
form: 2
quote: "Please send me one machine that can do everything. If that is too much, I will take three that can do almost nothing."
by: "The tailor, order number 417"
---

The thirteenth machine did not fit into the shed.

It stood in the wet grass with its brass plate turned to the wall, and behind it on the garden path stood the fourteenth, and a cart with the fifteenth was on its way. People had heard of Professor Abel's machines and had begun to order their own. The baker wanted one that made his buns longer. The tailor wanted one that leaned everything to the right. The list of orders had a thousand lines, with four numbers in each, and until now every new plate had meant a new machine out of new iron.

Alice climbed over the fourteenth to get to the door. On the bench lay the paper bag from yesterday's lunch, with four things on it: the cross that goes in, the cross that comes out, and two lengths. She thought about the shed, the garden and the cart. If these four things were all there is to know about a machine, then nobody needed a thousand machines. One needed something that could be set to any cross and to any two lengths.

## Two that turn and one that stretches

It took them the whole morning, and they used up most of the thirteenth. In the end three small machines stood on wheels in the middle of the shed. Each of them had only one simple job.

| Place | What it does | What you set on it | Letter |
|---|---|---|---|
| First | It turns everything and pulls nothing | One angle | $V^{\mathsf T}$ |
| Second | It stretches along the floor and upwards, and never slantwise | Two lengths | $\Sigma$ |
| Last | It turns everything and pulls nothing | One angle | $U$ |

A machine that turns leaves each length and each right angle as it was. The letter $\Sigma$ is a capital sigma, because the lengths on its two dials are the singular values.

![Figure 1. The three machines on wheels, set for the lunch machine $\begin{pmatrix}3&0\\4&5\end{pmatrix}$. What you put in on the left comes out on the right.](figs/01-en.svg)

Here is the plan. A turn to the left means against the hands of the clock, and a turn to the right means with them. The special cross of the lunch machine stands at a slant of $45$ degrees when it goes in. The stretching machine is too simple for that. It can only take hold of something that lies along the floor or stands upright. So the first machine must turn the cross back, by $45$ degrees to the right, until one arm lies flat and the other stands up. Now the second machine pulls the flat arm to $6.71$ and the upright arm to $2.24$. The last machine turns both arms to where they belong. The long arm lies flat and must point one step along and three steps up, to $(1,3)$. For this it needs a turn of $71.6$ degrees to the left.

![Figure 2. The special cross goes through the three machines. The first one lays it straight, the second one stretches it, and the last one brings it into its place.](figs/02-en.svg)

So the two arms of the cross arrive exactly where the lunch machine puts them. And all other arrows? Each of them is mixed from the two arms. A machine of this kind keeps the mixture: if an arrow has two parts of the first arm and one part of the second, then what comes out has two parts of the stretched first arm and one part of the stretched second arm. So it is enough to check the two arms.

## Oliver removes a machine

Oliver, who had carried most of the iron, looked at the first machine for some time. What goes in is a round disc. The first machine turns it. And what is a round disc after it has been turned? He rolled the thing out into the grass and sat down on it.

"I have saved us a third," he said.

Alice had to admit that it looked well. She sent a round biscuit through the two machines that were left and another through the old lunch machine, and she laid the results on top of each other. The two rims were the same all the way round.

But these biscuits had come from the baker. He was fond of Euclid, the professor's cat, and had drawn him on every one of them in black icing. From the old machine came a cat who was long and thin and leaned forward, as if he had seen a bird. From Oliver's two machines came a cat who lay on his back, and was a great deal wider than any cat has a right to be.

![Figure 3. The same biscuit from the lunch machine and from Oliver's two machines. The rims are the same. The cat on the right lies on his back, with his head to the left.](figs/03-en.svg)

::: {.verse}
**What the Circle Said**

| You may turn me to left, you may turn me to right,
|     You may turn me from breakfast till tea,
| And whoever comes in will declare at first sight
|     That nobody's been turning me.
|
| But draw on my middle a nose and an ear
|     And a tail with a curl at the end,
| Then turn me the least little bit, and it's clear
|     Which way I was standing, my friend.
:::

A turned circle looks the same as a whole, but each of its points is in another place. The first machine decides which arrow is pulled most. In the lunch machine this is the arrow at $45$ degrees. Without the first turn it is the arrow that lies flat, so Oliver's cat is pulled from side to side. The first machine can stay in the grass only if nobody asks for more than the rim. Oliver got up and rolled it back.

## The order in which they stand

To see the whole work, follow an arrow through all three. Here are the two that Oliver had scratched into the loaf, and the slanted arrow $(1,1)$.

| Goes in | After the first turn | After the stretch | After the last turn |
|---|---|---|---|
| (1, 0) | (0.71, −0.71) | (4.74, −1.58) | (3, 4) |
| (0, 1) | (0.71, 0.71) | (4.74, 1.58) | (0, 5) |
| (1, 1) | (1.41, 0) | (9.49, 0) | (3, 9) |

The last column is right, for the plate says that $(1,0)$ goes to $(3,4)$ and $(0,1)$ goes to $(0,5)$. The third row shows why the first turn pays. The slanted arrow becomes flat, and the stretching machine has only one number to multiply.

![Figure 4. The arrow (1, 0) on its way through the three machines.](figs/04-en.svg)

On paper the three machines stand the other way round:

$$A=U\,\Sigma\,V^{\mathsf T}$$

The arrow $\mathbf x$ is written at the right end, as in $A\mathbf x$, so the machine beside it works first. One reads the formula from right to left. If you change the order, you get another machine, as you do with a sock and a shoe.

![Figure 5. The four numbers of the lunch machine, taken apart. The arrow goes in at the right end.](figs/05-en.svg)

The numbers in Figure 5 are not new either. The columns of $U$ are the arms that come out, $\mathbf u_1$ and $\mathbf u_2$, cut to length $1$. The rows of $V^{\mathsf T}$ are the arms that go in, $\mathbf v_1$ and $\mathbf v_2$. A matrix with $\mathbf v_1$ and $\mathbf v_2$ as its columns is called $V$, and it turns the flat and the upright arrow into the slanted cross. We need the way back, from slanted to straight. For a turn the way back is the same table with rows and columns exchanged, as chapter 10 showed, and this is what the small $\mathsf T$ says.

The dials for any machine are found in three steps. The symmetric table $A^{\mathsf T}A$ of the last tale gives the arms $\mathbf v_1$ and $\mathbf v_2$ and the squares of the two lengths. Take the roots. Then send the arms through the machine and divide by the lengths, $\mathbf u_1=A\mathbf v_1/\sigma_1$, and the same for $\mathbf u_2$. This last step needs a length that is not $0$. If $\sigma_2=0$, nothing comes out of the second arm, and you take for $\mathbf u_2$ any arrow of length $1$ at a right angle to $\mathbf u_1$. It gets multiplied by $0$ anyhow.

## Orders from everywhere

Now the orders could come. The tailor got the machine that leans to the right. It stands in the second row of the table, and by the look of its plate it neither turns nor stretches:

| Plate | First turn, to the right | Stretch | Last turn, to the left |
|---|---:|---:|---:|
| $\begin{pmatrix}3&0\\4&5\end{pmatrix}$ | 45° | 6.71 and 2.24 | 71.6° |
| $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ | 67.5° | 2.41 and 0.41 | 22.5° |
| $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | 0° | 1 and 1 | 90° |
| $\begin{pmatrix}2&0\\0&0\end{pmatrix}$ | 0° | 2 and 0 | 0° |

For the machine $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, which is a quarter turn, Oliver found $20$ degrees to the right and then $110$ degrees to the left. That is correct as well. If the two stretches are equal, every cross stays a cross, and you may choose. The two lengths have no such freedom. They are always the same, whoever does the work.

A customer from the post office wanted $\begin{pmatrix}0&1\\1&0\end{pmatrix}$, which lays every letter on its face. No turn does this. So the turning machines got a lever on the side that turns things over, as a mirror does. It pulls nothing either, so from now on the word turn includes the mirror. The determinant of chapter 7 is negative if a machine turns figures over, and then the lever is needed once.

## The sculptor's plate

The last customer was a sculptor. Her machine had two numbers for what goes in and three for what comes out:

$$B=\begin{pmatrix}1&1\\0&1\\1&0\end{pmatrix}$$

A flat drawing goes in, and it comes out standing at a slant in the room, like a plate that leans in a rack. The three machines manage this too. The first turns the drawing by $45$ degrees on the table. The second stretches it by $\sqrt3\approx1.73$ and $1$, and it needs a third row, because three numbers must come out:

$$\Sigma=\begin{pmatrix}\sqrt3&0\\0&1\\0&0\end{pmatrix}$$

The third row makes a third number, a height, and with a row of zeros this height is always $0$. The last machine takes the plate, still flat on the table, and turns it in the room.

Take the arrow $(1,1)$ once more. After the first turn it is $(1.41,0)$, after the stretch it is $(2.45,0,0)$, and the last turn puts it at $(2,1,1)$. That is what the plate of $B$ says, and the length is right: $\sqrt{4+1+1}\approx2.45$.

![Figure 6. The sculptor's machine. The disc is turned and stretched on the table, and then the last machine turns it in the room.](figs/06-en.svg)

The height is $0$ for every arrow, so the row of zeros in $\Sigma$ and the third column of $U$ do no work. You may cross them out, and you have the **reduced** decomposition. With the third column you have the **full** one, and then $U$ is a real turn of the whole room.

![Figure 7. Full and reduced decomposition of the sculptor's machine. A pale field is a number 0. The grey parts are only ever multiplied by 0.](figs/07-en.svg)

## What the professor knew already

"But we have taken machines apart before," said Oliver. That was in chapter 8, with eigenvectors, and he was right. There a machine is written as $A=PDP^{-1}$, and the arrows in $P$ serve for the way in and for the way out. This is excellent if a machine has to work a hundred times, because the way out and the next way in cancel each other. But the arrows in $P$ can be crooked, and some machines, such as $\begin{pmatrix}1&2\\0&1\end{pmatrix}$, do not have enough of them. The three machines need two crosses, and for that price they have right angles and never refuse a plate.

One warning is for people who let a computer do it. Take the plate $\begin{pmatrix}1&1\\0&0.00001\end{pmatrix}$ and a calculator that keeps eight digits after the point. In $A^{\mathsf T}A$ stands the number $1+0.0000000001$, and the calculator writes $1$. Then the second singular value comes out as $0$, although it is about $0.000007$. The number itself would have fitted into the calculator, but its square is too small. Good programs therefore find the two crosses without computing $A^{\mathsf T}A$ first. For paper and pencil it is the right way.

## The road so far

![Figure 8. How to set the three machines for any plate.](figs/08-en.svg)

In the evening the cart took the old children to a farmer who needed something heavy to hold down his haystack. Only the lunch machine was allowed to stay. The professor patted it, and nobody looked at him just then. Alice painted three lines of rules on the wall, and then five more, because the wall was so empty now:

::: {.verse}
**Rules of the House**

| One to turn it, one to stretch,
| One to turn it on its way:
| That is all you need to fetch
| For a thousand jobs a day.
|
| Never let the last begin,
| Never leave the first outside,
| Or the cat that you put in
| Comes out on his back, and wide.
:::

The shed had never been so tidy. Three machines stood there, each with a job that a child can understand, and together they are any machine at all. Oliver still walked round them, for he had a feeling that they were hiding something. If a machine lies open in its parts, what else can one read from them?

## The mathematical secret

> **Singular value decomposition (SVD):** each real matrix $A$ with $m$ rows and $n$ columns can be written as
>
> $$A=U\Sigma V^{\mathsf T}$$
>
> **$U$ and $V$** are orthogonal, with $m$ and with $n$ columns: their columns have length $1$ and are at right angles to each other, so $U^{\mathsf T}U=I$ and $V^{\mathsf T}V=I$.
>
> **$\Sigma$** has $m$ rows and $n$ columns. On its diagonal stand $\sigma_1\ge\sigma_2\ge\dots\ge0$, and all other entries are $0$.
>
> **How to find it:** the columns of $V$ are eigenvectors of $A^{\mathsf T}A$, the $\sigma_i$ are the roots of its eigenvalues, and $\mathbf u_i=A\mathbf v_i/\sigma_i$ if $\sigma_i>0$. Fill up the rest of $U$ with arrows of length $1$ at right angles.
>
> **What is unique:** the singular values are. The columns of $U$ and $V$ are not. You may, for example, put a minus sign before $\mathbf u_i$ and $\mathbf v_i$ together, because the two signs cancel in the product.

The letter $I$ is the machine that changes nothing, and $U^{\mathsf T}U=I$ says that $U^{\mathsf T}$ undoes what $U$ has done. The word orthogonal means turns together with mirrors.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| $A=U\Sigma V^{\mathsf T}$ | Three small machines on wheels | Build and understand any machine from simple parts |
| First turn $V^{\mathsf T}$ | A slanted cross is laid straight | Decide which arrow is pulled most |
| Stretch $\Sigma$ | A machine that only pulls along the floor and upwards | Carry the singular values |
| Last turn $U$ | The stretched cross is brought into its place | Put the result where it belongs |
| From right to left | First the sock and then the shoe | Read the formula in the right order |
| Reduced form | A height that is always 0 is crossed out | Save space |

## Think about it

1. The first machine is set to $0$ degrees, the stretches are $3$ and $2$, and the last machine turns by $90$ degrees to the left. Which plate has this machine? Where do $(1,0)$ and $(0,1)$ go?
2. Oliver leaves out the last machine instead of the first. What is wrong with the biscuit now, the shape of the rim, its direction or the cat?
3. Somebody finds $\sigma_1=4$ and $\sigma_2=4$ for a machine with four numbers. What does the machine do to a drawing of a cat?

::: {.answers}
**Answers.** 1. The arrow $(1,0)$ becomes $(3,0)$ and then $(0,3)$. The arrow $(0,1)$ becomes $(0,2)$ and then $(-2,0)$. These are the columns, so the plate is $\begin{pmatrix}0&-2\\3&0\end{pmatrix}$. 2. The rim has the right shape and size, but it lies in the wrong direction. The cat is stretched in the right way, and only the whole biscuit has to be turned. 3. It makes the drawing four times as wide and four times as high, and it may turn it or lay it on its face. The cat keeps its shape, because it is pulled equally in all directions.
:::

## History notes

**A lesson for students.** Eugenio Beltrami published the first of these decompositions in 1873, in a journal for the students of the Italian universities. He wanted to encourage them to become familiar with bilinear forms. These are formulas such as $3xu+4yu+5yv$, and the numbers in them make up a table, here $\begin{pmatrix}3&0\\4&5\end{pmatrix}$. He treated only square tables whose inverse exists and whose singular values are all different. In the next year Camille Jordan published his own work, which did not depend on Beltrami's and was more complete. So the three machines were discovered twice within two years.

*Source: G. W. Stewart, "On the Early History of the Singular Value Decomposition", SIAM Review 35, 1993, pages 551 to 566.*

**The matrix on the bridge of the Enterprise.** In 1976 Cleve Moler and the film group of the laboratory in Los Alamos made a computer film of six minutes. Its title was "Matrices and Their Singular Values", and until then it had been shown only a few dozen times. In 1979 it came to the cinema with the first Star Trek film, where it runs on a display of the science officer on the bridge of the Enterprise. Very few of the people in the cinema can have known that they were looking at a matrix.

*Source: C. Moler, "1976 Matrix Singular Value Decomposition Film", Cleve's Corner, MathWorks, 10 December 2012.*
