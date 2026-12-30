---
title: The Lunch That Came Out Long
form: 2
quote: "Orders for eggs and pears cannot be accepted. Please apply to a hen or a tree."
by: "Notice beside the back slot of the machines"
---

Alice had cut sixty-one circles out of cardboard, and now she needed something to spoil them with.

There was no better place for this than the red brick shed behind Professor Abel's garden. Twelve machines stood in it, each with a slot in the front, a slot in the back, and a brass plate with four numbers. They all did the same kind of work. An arrow went in at the front, and another arrow came out at the back. The professor had built them when he was young, and he still called them the children, although the largest weighed as much as a cow.

A few of the children were well behaved. If the numbers on the plate read the same along the rows as down the columns, the machine is called **symmetric**, and a symmetric machine has axes. These are directions at right angles to each other in which an arrow stays on its own line: the machine makes it longer or shorter, or sends it out backward, but never turns it aside. But most of the plates in the shed were not symmetric, and most of the machines turned nearly everything that went in. Did they have axes too?

## A circle goes in

Alice did not want to feed the machines one arrow after another. On each disc she had drawn a bundle of arrows from the middle to the edge, all of them one hand long, and one hand was her unit. So a disc is all the arrows of length $1$ at once. When it comes out of a machine, you see with one look what the machine does in every direction.

The brass plate can be read before you start. The first column says where the arrow $(1,0)$ goes, and the second column says where the arrow $(0,1)$ goes. All other arrows are mixed from these two, and what comes out is mixed in the same way, as in the shed of chapter 3: two steps right and one step up go in, so two of the first answer and one of the second come out.

![Figure 1. One disc and the four machines of the table, all at the same scale. The orange arrow is the first column of the plate, the blue arrow the second.](figs/01-en.svg)

| Plate of the machine | What happens to the disc |
|---|---|
| $\begin{pmatrix}3&0\\0&1\end{pmatrix}$ | It becomes three times as wide and stays as high as before |
| $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ | It becomes long and leans to the right |
| $\begin{pmatrix}2&0\\0&2\end{pmatrix}$ | It becomes a disc twice as wide and twice as high |
| $\begin{pmatrix}2&0\\0&0\end{pmatrix}$ | It becomes a line without any width |

By noon there were ellipses on the floor, on the window sill and inside one of Alice's boots. An **ellipse** is a circle that was pulled along one line and perhaps pushed along another line at a right angle to it. Some were fat and some were thin. But there was never an egg among them, with one end thicker than the other, and never a pear. All twelve machines, whatever was written on them, could make only this one kind of shape.

## Oliver works out the lunch

At noon Oliver came with a round flat loaf and two apples. The loaf was exactly one hand from its middle to its edge, and Oliver looked at it and found it small for two people. Then he looked at the machine beside him.

$$A=\begin{pmatrix}3&0\\4&5\end{pmatrix}$$

He could read a plate. The arrow $(1,0)$ goes to $(3,4)$, and that arrow is $\sqrt{3^2+4^2}=5$ long. The arrow $(0,1)$ goes to $(0,5)$, and that one is $5$ long as well. So this direction becomes five times as long, and that direction becomes five times as long, and therefore, thought Oliver, everything becomes five times as long. He scratched the two arrows into the crust, so that nobody could cheat, and put the lunch into the machine.

![Figure 2. The loaf before and after. Both marked arrows are 5 long, as Oliver said. The loaf is not round.](figs/02-en.svg)

The loaf that came out was so long that it swept the milk off the bench. It was wider than before too, but not five times, and it was not round any more. It lay on the bench like a boat. Oliver measured his two marks. Each of them was $5$ hands long, just as he had promised. Between them, where nobody had promised anything, the loaf reached $6.71$ hands from its middle. Straight across, it reached only $2.24$.

::: {.verse}
**The Round Loaf**

| I put in a loaf that was round as the moon,
|     And the marks that I measured said five.
| It came out as long as a wet afternoon,
|     And the milk did not get out alive.
|
| It was five by the one mark, and five by the other,
|     Exactly as I had foreseen.
| But nobody warned me, not even my mother,
|     Of all the directions between.
:::

Two arrows are enough to know the machine, but they do not show which arrow comes out longest and which comes out shortest. The two marks had gone in at a right angle, and they came out squeezed to $36.9$ degrees. A crooked pair like that is no help if you want to know how long and how wide a loaf is.

## The cross that stays a cross

So Alice looked for a better pair. She drew a cross on a new disc, two arms at a right angle, and she turned it a little before each try.

| Cross turned by | First arm comes out | Second arm comes out | Angle between them |
|---:|---:|---:|---:|
| 0° | 5.00 | 5.00 | 36.9° |
| 15° | 5.92 | 3.87 | 40.9° |
| 30° | 6.51 | 2.77 | 56.3° |
| **45°** | **6.71** | **2.24** | **90.0°** |
| 60° | 6.51 | 2.77 | 123.7° |
| 75° | 5.92 | 3.87 | 139.1° |
| 90° | 5.00 | 5.00 | 143.1° |

![Figure 3. Three crosses from the table. Only the one in the middle goes in with a right angle and comes out with a right angle.](figs/03-en.svg)

At $45$ degrees the cross came out as a cross. This is no accident of the four numbers. Look at the first line of the table and at the last one. A cross that is turned by $90$ degrees is the same cross again, but one of its arms points the other way. So the angle that was too narrow, $36.9$ degrees, has been replaced by the angle on its other side, $180-36.9=143.1$ degrees, which is too wide. In between it changes without a jump. Whatever goes from too narrow to too wide without a jump must pass the right angle on its way. The four numbers only decide where this happens. For the machine $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ it happens at $67.5$ degrees.

And this cross is the pair that Alice wanted. Every other arrow on the disc is mixed from the two arms. The machine pulls the first arm to $6.71$ and the second arm to $2.24$, and the arms are still at a right angle. So the disc is pulled along one line and pulled along another line at a right angle to it. That is an ellipse, and it cannot be an egg.

![Figure 4. The special cross of the machine. The arms that come out are half the length and half the width of the ellipse.](figs/04-en.svg)

The two lengths are called the **singular values** of the machine. They are written $\sigma_1$ and $\sigma_2$, with the Greek letter sigma, and the larger one always comes first. They are lengths, so they are never negative. The arms that go in, $\mathbf v_1$ and $\mathbf v_2$, are the right singular vectors. The arms that come out, once they are cut back to length $1$, are the left singular vectors $\mathbf u_1$ and $\mathbf u_2$:

$$A\mathbf v_1=\sigma_1\mathbf u_1,\qquad A\mathbf v_2=\sigma_2\mathbf u_2$$

So a machine that is not symmetric does have axes. It has one cross for what goes in and another cross for what comes out. A symmetric machine can use the same two lines for both, although an arm may come out pointing backward.

## The other famous arrows

Oliver had one more hope. In chapter 8 they had met eigenvectors, the arrows that come out along the same line on which they went in. The number by which such an arrow is multiplied is its eigenvalue. Perhaps those were the axes of the loaf?

This machine has two such lines. The arrow $(0,1)$ becomes $5$ times as long, and the arrow $(1,-2)$ becomes $(3,-6)$, which is $3$ times as long. But the longest arrow of the loaf has $6.71$, and that is more than $5$. The two eigenvectors are not at a right angle either.

![Figure 5. The lines of the eigenvectors and the axes of the ellipse are different lines.](figs/05-en.svg)

The two kinds of arrows answer two questions.

| | Eigenvector | Singular vectors |
|---|---|---|
| Question | Which arrow keeps its line? | Which cross stays a cross? |
| Number | Eigenvalue, here 5 and 3 | Singular value, here 6.71 and 2.24 |
| Can the number be negative? | Yes, if the arrow turns round | No, it is a length |
| Does it always exist? | No. A quarter turn moves every line | Yes. A quarter turn has 1 and 1 |
| Good for | Doing the same step many times | Doing one step and seeing how much it pulls |

For a symmetric machine the two agree, except for the sign: an eigenvalue $-3$ gives the singular value $3$.

## Without turning anything

Turning a cross is pleasant for twelve machines and terrible for a thousand. Professor Abel, who had said nothing so far and eaten an apple, wrote one line on the back of an ellipse. It was the length of what comes out, squared, when $(x,y)$ goes in:

$$(3x)^2+(4x+5y)^2=25x^2+40xy+25y^2$$

In the pottery of chapter 12 they had learned to see a bowl in such a line: over each arrow $(x,y)$ stands its number, as high as the wall of the bowl is there. A symmetric matrix belongs to each bowl. The numbers in front of the squares stand on its diagonal. The table meets $x$ and $y$ twice, once as $x$ times $y$ and once as $y$ times $x$, so each of the other two corners gets half of the $40$:

$$A^{\mathsf T}A=\begin{pmatrix}25&20\\20&25\end{pmatrix}$$

Here $A^{\mathsf T}$ is $A$ with its rows and columns exchanged, and each number in the new table is the dot product of two columns of $A$: multiply place by place and add. The first column with itself gives $3\cdot3+4\cdot4=25$. The two columns together give $3\cdot0+4\cdot5=20$. First with second is the same as second with first, so the new table is symmetric, whatever the machine is.

![Figure 6. The way on paper. The table of squared lengths is symmetric, and its axes are the special cross.](figs/06-en.svg)

A symmetric table has axes at right angles, as chapter 12 showed. Here they are $(1,1)$ and $(-1,1)$, the same $45$ degrees as before. You can check it: the table sends $(1,1)$ to $(45,45)$ and $(-1,1)$ to $(-5,5)$, so the eigenvalues are $45$ and $5$.

What do these two numbers have to do with the loaf? Cut the first axis to length $1$, which gives about $(0.707,0.707)$, and put it into the line of the professor. The result is $12.5+20+12.5=45$. So the eigenvalue is the squared length of the arm that comes out. The second axis gives $12.5-20+12.5=5$. Only the roots are missing:

$$\sigma_1=\sqrt{45}\approx6.71,\qquad\sigma_2=\sqrt5\approx2.24$$

And why does this cross come out square? Two arrows stand at a right angle exactly when their dot product is $0$. That was the test of chapter 10. The machine sends $(1,1)$ to $(3,9)$ and $(-1,1)$ to $(-3,1)$, and $3\cdot(-3)+9\cdot1=0$. The table knows this beforehand, because it stores dot products: for two arrows that come out, take the first arrow that went in, $(1,1)$, and what the table makes of the second, $(-5,5)$. Their dot product is $-5+5$, the same $0$.

That works for each machine. The table only multiplies its second axis by a number, so what it makes of the second axis still lies on the second axis, at a right angle to the first. The dot product is $0$, and the two arms come out square.

## The bread that nobody could butter

The last machine by the door had the plate $\begin{pmatrix}2&0\\0&0\end{pmatrix}$. Oliver gave it the heel of the loaf that was left, cut round. What came out was $4$ hands long and had no width at all. You could see it from the front, but not from the end, and butter was out of the question.

Its singular values are $2$ and $0$. The value $0$ means that one arm of the cross is squashed to nothing, and then the ellipse is a flat line. In a larger machine with nine numbers a ball goes in, and an **ellipsoid** comes out, a ball that was pulled along three lines at right angles. It has three singular values, and each $0$ among them takes away one dimension.

![Figure 7. If a singular value is 0, the disc becomes a line. A ball has three singular values, because it has three directions.](figs/07-en.svg)

All this is useful outside the shed. A map of the world is flat and the Earth is not, so every map pulls the countries out of shape. Near one point the map works like one of these machines: a tiny circle on the ground becomes a tiny ellipse on the paper. Its two singular values say how much the map lies there, and its axes say in which directions.

## The road so far

![Figure 8. Two ways to the singular values: with a cross in the shed, and with one line on paper.](figs/08-en.svg)

They ate the loaf in slices. It was the first time that they had needed a ladder for lunch. On the paper bag Alice wrote down what the afternoon had taught her:

::: {.verse}
**What the Machine Can Do**

| Put in a circle, large or small,
| And out will come no egg at all,
| But something long and something thin,
| With axes, like the cross put in.
|
| One cross there is, a lucky pair,
| That goes in square and comes out square.
| How long its arms are, coming through,
| Is sigma one and sigma two.
|
| And if the second should be nought,
| Your bread is flatter than you thought.
:::

Then she put four things side by side: the cross that goes in, the cross that comes out, and the two lengths. Nothing else about the machine seemed to be left. If somebody knew only these four things, could they build the machine again?

## The mathematical secret

> Let $A$ be a matrix with $m$ rows and $n$ columns. The matrix $A^{\mathsf T}A$ is symmetric, and none of its eigenvalues is negative.
>
> **Singular values:** the roots of the $n$ eigenvalues of $A^{\mathsf T}A$, largest first. If $n$ is larger than $m$, the last $n-m$ of them are certainly $0$, and we leave them out. So $p$ numbers stay, where $p$ is the smaller of $m$ and $n$: $\sigma_1\ge\sigma_2\ge\dots\ge\sigma_p\ge0$.
>
> **Why the square lengths:** $\lVert A\mathbf x\rVert^2=(A\mathbf x)^{\mathsf T}(A\mathbf x)=\mathbf x^{\mathsf T}(A^{\mathsf T}A)\mathbf x$.
>
> **Largest and smallest pull:** among all $\mathbf x$ with $\lVert\mathbf x\rVert=1$, the largest $\lVert A\mathbf x\rVert$ is $\sigma_1$. If $m\ge n$, the smallest is $\sigma_n$.
>
> **The special cross:** if $\mathbf v_1,\dots,\mathbf v_n$ are eigenvectors of $A^{\mathsf T}A$ of length $1$ at right angles to each other, in the same order as the singular values, then the arrows $A\mathbf v_1,\dots,A\mathbf v_n$ are at right angles too, and $\lVert A\mathbf v_i\rVert=\sigma_i$ for $i\le p$.

The sign $\lVert\mathbf x\rVert$ means the length of the arrow $\mathbf x$. If there are more columns than rows, some directions must vanish, because the machine has not enough room for them behind the slot. Then the smallest pull is $0$, although no singular value has to be.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Disc | All arrows of length 1 in one piece of cardboard | See the whole machine with one look |
| Ellipse | The loaf that came out long | The only shape that a machine makes from a circle |
| Special cross | Too narrow, right, too wide | Find the axes of any machine |
| Singular values | Half the length and half the width of the loaf | Say how much a machine pulls |
| $A^{\mathsf T}A$ | One line on the back of an ellipse | Compute without turning |
| Singular value 0 | Bread that nobody can butter | See that a direction gets lost |

## Think about it

1. The machine $\begin{pmatrix}0&2\\1&0\end{pmatrix}$ exchanges the two directions and makes one of them longer. What does it do to the disc, and what are its singular values?
2. All the arrows that come out of a certain machine have length $3$ if arrows of length $1$ go in. What do you know about its singular values? Which cross stays a cross?
3. The machine $\begin{pmatrix}1&1\\1&1\end{pmatrix}$ turns the disc into a line. How long is the line, and in which direction does it lie?

::: {.answers}
**Answers.** 1. The arrow $(1,0)$ goes to $(0,1)$ and the arrow $(0,1)$ goes to $(2,0)$. The disc becomes an ellipse that is twice as wide as it is high, and the singular values are $2$ and $1$. 2. Both are $3$. The disc becomes a larger disc, and every cross stays a cross. A circle has no longest direction. 3. Both columns are $(1,1)$, so everything comes out along this diagonal. The matrix $A^{\mathsf T}A$ is $\begin{pmatrix}2&2\\2&2\end{pmatrix}$ with the eigenvalues $4$ and $0$, so the singular values are $2$ and $0$. The line reaches $2$ to each side, and it is $4$ long.
:::

## History notes

**The ellipse on every map.** In 1859 and 1881 Nicolas Auguste Tissot published an analysis of how maps distort the Earth. He used the picture of this tale: an infinitely small circle on the Earth becomes an ellipse on the map. At almost every point two directions cross at a right angle on the Earth and also on the map, and other crossings usually come out at another angle. If the map keeps all angles at that point, the ellipse is a circle. The ellipse is called Tissot's indicatrix. It is Alice's cardboard disc, with a map in the place of the machine.

*Source: J. P. Snyder, "Map Projections: A Working Manual", U.S. Geological Survey Professional Paper 1395, 1987, pages 20 and 21.*

**A name that came late.** The numbers are older than their name. Eugenio Beltrami wrote about them in 1873, Camille Jordan in 1874 and James Joseph Sylvester in 1889, who spoke of "canonical multipliers". The words "singular value" have been used in this field since 1908, at first not quite in the sense of today. The modern sense is in a paper by F. Smithies of 1938.

*Source: J. Aldrich in "Earliest Known Uses of Some of the Words of Mathematics", letter S, MacTutor.*
