---
title: A Family of Arrows
form: 2
quote: "I have the right to live behind every door in this corridor, and nobody has ever sent me a letter."
by: "The zero vector, from the doormat"
---

On the day of the census Oliver was given a clipboard and told to count the inhabitants of Number Three. It seemed an easy job. The town council wanted to know everything about everybody that year, and that included the arrows that lived in Professor Abel's factory.

There the numbers had a long corridor, with a door for every number, a porter for every door, and a family behind it. A machine stood at the end of it. An arrow could live behind the door $\lambda$ if the machine made it $\lambda$ times as long and did not turn it off its line. Such an arrow is called an eigenvector, and $\lambda$ is its eigenvalue. The machine was the green one:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

Oliver knocked at Number Three and wrote down $(1,1)$, whom he knew already, since the machine sends it to $(3,3)$. Behind it came $(2,2)$. Then came $(-6,-6)$, who had been standing on its head, and a tiny one who said that it was $(\tfrac12,\tfrac12)$ and might it go back to bed. By supper there were three hundred and twelve names on his list, and a noise on the stairs as if the family had not begun.

![Figure 1. Three doors in the corridor. Behind 3 and behind 1 there is a crowd. Behind 2 there is only the doormat.](figs/01-en.svg)

::: {.verse}
**The Census at Number Three**

| I knocked at Number Three and cried,
|     "How many people stay?"
| "There's One-and-One," a voice replied,
|     "And Two-and-Two, they say,
|
| "And Half-and-Half, and Ten-and-Ten,
|     And Minus Six as well,
| And those between them, and again
|     Some more than I can tell."
|
| I wrote till I had used my ink,
|     My notebook and my cuff.
| "Count our directions, sir, I think,"
|     She said. "There's one. Enough."
:::

How do you count a family that never ends? And is the voice behind the door right, that one is enough?

## Who may live behind a door

The porter does not know anybody by sight. He has one rule. An arrow $\mathbf v$ may come in at the door $\lambda$ if $A\mathbf v=\lambda\mathbf v$, which is the same as $(A-\lambda I)\mathbf v=\mathbf 0$. Here $I$ is the matrix that changes nothing, so $A-\lambda I$ is $A$ with $\lambda$ subtracted from each number on the diagonal. To find out who lives behind a door, we need not knock at all. We solve one system of equations.

| Door $\lambda$ | The equations of $(A-\lambda I)\mathbf v=\mathbf 0$ | Who lives there |
|---:|---|---|
| 3 | $-x+y=0$ and $x-y=0$ | All arrows with $y=x$ |
| 1 | $x+y=0$ and $x+y=0$ | All arrows with $y=-x$ |
| 2 | $y=0$ and $x=0$ | Only the zero vector |

The third line shows what happens when the number was wrong. Behind Number Two there was nobody except the zero vector, which satisfies every porter in the corridor and so proves nothing. If only zero comes out, $\lambda$ is not an eigenvalue.

All solutions together are called the **eigenspace** of $\lambda$, written $E_\lambda$. The zero vector is counted in it, although it is not an eigenvector. It is like the doormat. Nobody calls the mat an inhabitant, but something would be missing without it, as we shall see at once.

## Why a family keeps together

Oliver had been afraid that the arrows lived in all sorts of odd corners. The algebra is tidier than that. Take two arrows $\mathbf u$ and $\mathbf v$ from the same family and add them:

$$A(\mathbf u+\mathbf v)=A\mathbf u+A\mathbf v=\lambda\mathbf u+\lambda\mathbf v=\lambda(\mathbf u+\mathbf v)$$

The first step is the recipe of a matrix. It takes so much of each column and adds, so for a sum it may take the two shares one after the other (see tale 3.1). The sum is in the same family. So is every multiple, and that includes the multiple with $0$, which is the zero vector on the mat. A set of arrows with this property is a **space**: a line through the origin, a plane through the origin, or something larger of the same kind. (If nobody lives there, it is only the mat.) It is never half a line, and never two lines without what lies between them.

This is what makes a census possible. Nobody can count the arrows, but we can count the independent directions that are needed to reach them all. This number is the **dimension** (see tale 5.4). Behind Number Three one direction is enough, because every arrow there is a multiple of $(1,1)$. The voice behind the door was right. Oliver crossed out three hundred and twelve names and wrote "1".

## A family as large as a plane

He was about to put "1" at every door in advance, which would have saved a good deal of walking. But next to the corridor was the kitchen, and there stood the dough machine. It pulled any piece of dough to twice its width in all directions along the floor, and to five times its height, so that small buns came out of it as towers:

$$B=\begin{pmatrix}2&0&0\\0&2&0\\0&0&5\end{pmatrix}$$

The first two numbers of an arrow run along the floor, and the third one goes up.

![Figure 2. A cube of dough before and after. On the floor every arrow becomes twice as long and none of them turns.](figs/02-en.svg)

Lay a stick of cinnamon on the bottom of the dough, pointing wherever you like. It becomes twice as long, and it still points there. So the family of the number $2$ contains *all* arrows of the floor. Solving says the same: $(B-2I)\mathbf v=\mathbf 0$ leaves the single equation $3z=0$, and $x$ and $y$ are free. The eigenspace is a plane, and its dimension is $2$. An arrow that stands upright becomes $5$ times as long. It lives behind the door $5$, on a line.

So the dimension can be read from the equations. Each equation that says something new fixes one unknown by means of the others. What is left free is the number of unknowns minus the number of such equations, here $3-1=2$.

Alice then stuck a straw into the dough at a slant. The straw was $(1,0,1)$, one step along the floor and one step up. It came out as $(2,0,5)$, much steeper than before. The lower part of it belonged to the family of $2$ and the upper part to the family of $5$, and the two were not treated alike.

![Figure 3. On the left, two arrows of one family are added, and the sum stays in the family. On the right, the arrows come from two families, and the sum turns.](figs/03-en.svg)

It was the same in the corridor. From Number Three take $(1,1)$ and from Number One take $(1,-1)$. Their sum $(2,0)$ goes to $(4,2)$ and has turned. **Within one family you may add as you like. But add one arrow from each of two families, neither of them zero, and the sum belongs to no family.**

| Machine | Door | Who lives there | Dimension |
|---|---:|---|---:|
| Green machine $A$ | 3 | The line of (1, 1) | 1 |
| | 1 | The line of (1, −1) | 1 |
| Dough machine $B$ | 2 | The whole floor | 2 |
| | 5 | The upright line | 1 |
| Everything 3 times as long | 3 | Every arrow there is | all |

## A plane that is not the floor

Large families are not always so easy to see. Here is a game with three purses. The purses hold $x$, $y$ and $z$ coins, and a purse with a debt counts as negative. In each round every purse keeps what it has and is given, as a present, as many coins as all three hold together:

$$C=\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix},\qquad C\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}x\\y\\z\end{pmatrix}+(x+y+z)\begin{pmatrix}1\\1\\1\end{pmatrix}$$

If the three amounts add up to $0$, the present is $0$ and nothing changes. So all arrows with $x+y+z=0$ live behind the door $1$. This is one equation for three unknowns, so two are free, and the family fills a plane. It lies aslant in space. You can reach all of it with $(1,-1,0)$ and $(1,0,-1)$. And if all three purses hold the same, each gets three times its own amount as a present, and has four times as much: the line of $(1,1,1)$ lives behind the door $4$.

![Figure 4. The machine of the three purses. The plane belongs to the eigenvalue 1, and the line that stands on it belongs to 4.](figs/04-en.svg)

## No arrow has two addresses

At the end of the day Oliver worried that he had counted somebody twice. He need not have worried. If $\mathbf v$ lived behind $2$ and behind $5$, the machine would have to make it $2\mathbf v$ and also $5\mathbf v$, and only the zero vector can manage that.

More is true. An arrow of one family can never be put together from arrows of the other families. We say that eigenvectors with different eigenvalues are **independent**. Suppose that three of them, from the doors $2$, $3$ and $5$, did add up to zero. (Perhaps you had to make them longer or shorter first. That does not matter, because a multiple of an arrow is in the same family.) So we have

$$\mathbf u+\mathbf v+\mathbf w=\mathbf 0$$

Send all of this through the machine. Each arrow is multiplied by the number on its own door:

$$2\mathbf u+3\mathbf v+5\mathbf w=\mathbf 0$$

From this subtract $5$ times the first line. Then $\mathbf w$ goes away:

$$(2-5)\mathbf u+(3-5)\mathbf v=-3\mathbf u-2\mathbf v=\mathbf 0$$

Do it again with the number $3$. The machine gives $-6\mathbf u-6\mathbf v=\mathbf 0$, and when we subtract $3$ times the line above, $3\mathbf u=\mathbf 0$ is left. But $\mathbf u$ is not zero, so this cannot happen. The numbers must be different, because then the factors that are left over, such as $2-5$, are never zero.

From this comes the last rule of the census. Every family brings its own new directions, and a space with $n$ dimensions has room for only $n$ independent ones, as Chapter 5 has shown. So the dimensions of all the eigenspaces together are at most $n$. The dough machine uses up its three with $2+1$. The green machine uses its two with $1+1$.

## What a plate knows

Such families decide how things spin. Every solid body has a matrix that says how its weight is spread round its middle. If the axle lies along an eigenvector of this matrix, the body turns quietly. If not, it wobbles and tugs at the axle. That is why a mechanic puts small weights on the wheel of a car. They make the axle an eigenvector.

![Figure 5. The quiet axes of a round plate and of a brick with three different edges.](figs/05-en.svg)

A round plate turns quietly about the line through its middle that stands upright on it. It also turns quietly about every line through the middle that lies in the plate itself, like a coin that somebody has flicked, and these lines fill a plane. A brick with three different edges has only three quiet axes, one along each edge, and a ball has them everywhere. Count the dimensions, and you have $1+2$ for the plate, $1+1+1$ for the brick, and $3$ for the ball.

## The road so far

![Figure 6. From a number to the size of its family.](figs/06-en.svg)

Oliver handed in his clipboard. The council had never had a census that was so short. On the back he had written:

::: {.verse}
**Report on the Corridor**

| Don't count the arrows, count the ways
| In which a family spreads its rays.
| It may be just a line, a floor,
| Or all of space behind one door.
| Take two relations, if you will:
| Their sum is in the family still.
| But add across from door to door:
| The sum has no address any more.
| Then count all ways, and count again:
| They never come to more than $n$.
:::

One line of the report kept Alice awake. Number Three had one direction and Number One had one, and together they made two. But the plane has only two directions. So every arrow in it, polite or not, must be made of one arrow from Three and one arrow from One. If that is so, what is there left for the machine to do?

## The mathematical secret

> Let $\lambda$ be an eigenvalue of an $n\times n$ matrix $A$. Its **eigenspace** $E_\lambda$ is the set of all $\mathbf v$ with $A\mathbf v=\lambda\mathbf v$. It is a subspace, which means that sums and multiples stay inside. It contains $\mathbf 0$, and all its other vectors are the eigenvectors for $\lambda$.
>
> **Dimension:** $\dim E_\lambda=n-\operatorname{rank}(A-\lambda I)$, and this is at least $1$. The rank is the number of equations that say something new.
>
> **Independence:** eigenvectors with different eigenvalues are linearly independent.
>
> **Count:** the dimensions of all eigenspaces of $A$ together are at most $n$.

Many books write $E_\lambda=N(A-\lambda I)$. The letter $N$ stands for the null space of a machine: all arrows that it sends to zero.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Eigenspace | Everybody behind one door | Have all eigenvectors of one number at once |
| Only zero comes out | The doormat behind Number Two | Notice that $\lambda$ was wrong |
| Sums stay in the family | Cinnamon sticks on the floor | Know that the family is a line, a plane or more |
| Dimension | The number 1 in the place of 312 names | Count a family without end |
| A sum across two families | The slanted straw | Remember that such a sum turns |
| Independence | One arrow after another is sent away | See that all the families together have at most $n$ dimensions |

## Think about it

1. In the dough machine, add a floor arrow and an upright arrow. When is the sum an eigenvector?
2. The shadow at noon presses everything in space flat onto the floor. Which doors does it have, and how large are the families?
3. A machine with three rows has the eigenvalues $1$, $2$ and $7$. How large is each eigenspace?

::: {.answers}
**Answers.** 1. Only when exactly one of the two parts is zero. If both parts are there, one grows $2$ times and the other $5$ times, and the sum becomes steeper. 2. Behind $1$ lives the floor, because arrows on the floor are their own shadows. Its dimension is $2$. Behind $0$ lives the upright line with dimension $1$, because an upright arrow has a shadow of one point. 3. Each has dimension $1$. Every eigenspace has at least dimension $1$, and together they cannot have more than $3$.
:::

## History notes

**The doctor who counted axes.** Johann Segner studied medicine and became a doctor in the town of Debrecen. He did not like it, and after eighteen months he went back to the university. In 1735 he became the first professor of mathematics at Göttingen, and twenty years later he moved to Halle. There, in 1755, he published a small book about spinning tops. It shows that every solid body has at least three axes about which it can turn quietly, however crooked the body may be. In our language, the matrix that describes how a body turns always has enough eigenvectors for all three dimensions. Potatoes have their three quiet axes too. Why no body can have fewer is a question for Chapter 12, where the symmetric matrices live.

*Source: MacTutor, "Johann Andreas von Segner"; G. Mingari Scarpello and D. Ritelli, "Motions about a fixed point by hypergeometric functions", arXiv 1705.01160.*
