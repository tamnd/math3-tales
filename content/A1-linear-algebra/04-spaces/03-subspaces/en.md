---
title: A Kingdom inside a Kingdom
form: 2
quote: "The whole nation came to hear my speech. He left before the end."
by: "The king on page forty"
---

On page forty of Professor Abel's atlas there is a kingdom with one inhabitant, who is the king, the cook and the queue at the border.

Oliver liked this page best. The little kingdom lay wholly inside a large one. It had its own flag and its own stamps, and the coat of arms was a round nought on an empty field. He had reached page forty while looking for something else. The three of them were trying to settle the matter of the baker's lamps, the red one and the green one, whose two knobs were joined by a stick.

The pair of lamps lives in the world $\mathbb R^2$, if we take away the ends of the knobs. A place $(x,y)$ in it means that the red lamp has strength $x$ and the green one strength $y$. The stick allows only places with $x=y$. Those places are a line. Does this line deserve a page of its own in the atlas?

![Figure 1. A kingdom inside a kingdom. Everybody who lives in U lives in V too.](figs/01-en.svg)

## What crosses the border

A part $U$ of a world $V$ is called a **subspace** of $V$ if it is a world by itself, *with the same adding and the same multiplying* as in $V$. The last words matter. The magnifying glasses of the first tale were the positive numbers, and the positive numbers are a part of all numbers. But there $2$ and $3$ made $6$, and here they make $5$. The drawer of glasses is a world, and it is not a subspace of $\mathbb R$.

Must one check ten laws for each part of each world? Oliver did the arithmetic and put on his coat. But the professor asked him to look at what the laws say. Law 2 says that $\mathbf u+\mathbf v=\mathbf v+\mathbf u$ for *all* members of $V$. The members of $U$ are among them, and nobody turns into somebody else when a border is drawn round him. So law 2 needs no second check. The same is true of each law that only compares two results. What a border can do is to shut somebody out who is needed.

| Law | What it says | In a part $U$ |
|---:|---|---|
| 1 | The sum is there | must be checked |
| 2, 3, 7, 8, 9, 10 | Two ways give the same result | is inherited |
| 4 | The zero is there | must be checked |
| 5 | The opposite is there | follows from law 6 |
| 6 | The multiples are there | must be checked |

Law 5 comes free of charge, because the opposite of $\mathbf v$ is $(-1)\mathbf v$, as we proved in the first tale, and this is a multiple. So the border needs three gates and no more. *Is the zero at home? Is each sum at home? Is each multiple at home?*

![Figure 2. The three gates. A part that passes all of them is a subspace.](figs/02-en.svg)

The baker's lamps go first. The zero $(0,0)$ has two equal numbers. The sum of $(r,r)$ and $(s,s)$ is $(r+s,r+s)$, and $a$ times $(r,r)$ is $(ar,ar)$. The two numbers are equal each time. The line is a subspace, and the stick may have its page.

## Oliver has the stamp

It was agreed that Oliver should be the clerk at the gates, since he had found the stamp. The first applicant was a pair of streets, the $x$ axis and the $y$ axis together. The zero was at home, at the crossing. The multiples were at home, because an arrow along a street stays in the street when it is stretched. For the sums Oliver tried examples. $(2,0)+(1,0)=(3,0)$ was good. He tried fifty pairs, all from the same street, and they were all good. He stamped the form. Then Alice said, "Now take one from each street."

$$(1,0)+(0,1)=(1,1)$$

At $(1,1)$ there is no street, only a meadow.

::: {.verse}
**The Clerk**

| The clerk said yes to one and two,
|     And yes to three and four.
| He stamped for half the afternoon,
|     And still there came some more.
|
| Then up came two from different streets
|     And stood there side by side.
| Their sum was standing in the grass.
|     The clerk sat down and cried.
:::

He had learned a rule. One bad example is enough to refuse an applicant. Good examples never admit one, not even a million of them, because the next pair may be the bad one. To admit a part, one needs an argument with letters, as with $(r,r)$ and $(s,s)$, for a letter stands for all numbers at the same time.

After this Oliver was a stern clerk. This is his list for the rest of the day.

| Applicant in the plane | Zero | Sums | Multiples |
|---|:---:|:---:|:---:|
| The two streets | yes | no: $(1,0)+(0,1)$ | yes |
| The quarter with $x\geq0$, $y\geq0$ | yes | yes | no: $(-1)\cdot(1,1)$ |
| The disc of radius $2$ with its edge | yes | no: $(2,0)+(2,0)$ | no: $5\cdot(1,0)$ |
| The line $x+y=1$ | no | no: $(1,0)+(0,1)$ | no: $0\cdot(1,0)$ |
| Nobody at all | no | yes | yes |

![Figure 3. The first four applicants, with one reason for each refusal. The black arrows are at home, and what is orange is not.](figs/03-en.svg)

The table shows that no gate can be left out. The streets are stopped by the second gate alone, and the quarter by the third gate alone. The last applicant is an empty piece of land. At the second and the third gate nobody can be found who breaks the rule, for there is nobody. Only the first gate notices that the kingdom has no king. If somebody lives in $U$, the first gate is the easy one, because $0\mathbf v=\mathbf 0$ is one of the multiples.

## Two clubs and a cake

In the world $\mathcal P_2$ of polynomials, Alice and Oliver each opened a club. Think of the coefficient of $1$ as a number of cakes. In Alice's club nobody has a cake, so the members are $bx+cx^2$. In Oliver's club each member has exactly one, and they are $1+bx+cx^2$.

Alice's club passes the gates, for no cake and no cake make no cake. Oliver's club held its first meeting on the same day. The members $1+x$ and $1+2x$ were introduced and added, and the result was $2+3x$. That is somebody with two cakes, and the club admits only people with one. It is the same with any two members, for one cake and one cake make two. In this club no sum is ever at home.

![Figure 4. In the club without cakes each sum is a member. In the club with one cake each sum has two.](figs/04-en.svg)

The same thing happens with equations, and this is why the clubs are worth remembering. Look at the points of space with $x+y+z=0$. Add two of them, and the left side becomes $0+0=0$. Multiply one by $a$, and it becomes $a\cdot0=0$. So this plane is a subspace. The points with $x+y+z=1$ make a plane too, parallel to the first. But the left side of a sum is $1+1=2$, and the sum lies on another floor.

![Figure 5. The points with x + y + z = 0, 1 and 2 are three parallel floors, seen here from the side and a little from above. Two arrows to the floor 1 add up to an arrow to the floor 2.](figs/05-en.svg)

If there are several equations and all the right sides are $0$, the argument works for each of them. So the solutions of a system with zeros on the right are always a subspace. If one right side is not $0$, they never are, because $\mathbf 0$ does not solve that equation.

## All the kingdoms of the plane

How many subspaces does the plane have? Oliver expected a fat chapter. Begin with a subspace $U$ of $\mathbb R^2$. The zero lives there. Perhaps nobody else does, and then we have page forty: $\mathbf 0+\mathbf 0=\mathbf 0$ and $a\mathbf 0=\mathbf 0$, and all three gates are passed in one morning.

::: {.verse}
**Page Forty**

| There is a land with just one man.
|     He's king and cook and queue.
| He counts the nation when he can
|     And never gets to two.
|
| He doubles all the folk he's got,
|     He turns them upside down,
| And when he's added up the lot
|     There's still one king, one crown.
:::

If somebody else lives in $U$, say $\mathbf v$, then all multiples of $\mathbf v$ live there, and they fill the whole line through $\mathbf 0$ and $\mathbf v$. If there is one more, $\mathbf w$, off this line, then the sums $a\mathbf v+b\mathbf w$ live there as well. Go along the first arrow as far as you like, then along the second, and you can stand at any place in the plane. (The next tale works out how far one has to go along each.) So $U$ is all of it. A subspace of the plane is the point $\mathbf 0$, a line through $\mathbf 0$, or the plane. No curve is among them, and no half line.

![Figure 6. The three kinds of subspace in the plane: the point zero, a line through zero, and the whole plane.](figs/06-en.svg)

In other worlds the kingdoms are harder to see, but the gates are the same three.

| World | A subspace | Why it passes the gates |
|---|---|---|
| $\mathbb R^3$ | a line or a plane through $\mathbf 0$ | its equations have $0$ on the right, and $0+0=0$ |
| All songs $\mathcal F(\mathbb R)$ | the songs that repeat after each minute | a sum of two such songs repeats too |
| Tables $\mathbb R^{4\times4}$ | the tables in which all rows, columns and both diagonals have the same sum | the sums of the lines are added too |
| $\mathcal P_2$ | the polynomials without cake | no cake and no cake make no cake |

This is what one gains by finding such a kingdom. It is a world, so whatever is proved about worlds holds in it. And while one adds and multiplies, one need not look at the border any more, since nothing that one does leads out.

## The road so far

![Figure 7. The way from ten laws to three gates, and to the full list for the plane.](figs/07-en.svg)

The baker got a certificate for his lamps, with a stamp. Oliver, who still had ink, was now thinking about the opposite question. Until now the borders had been drawn first, and the clerk had looked at who was inside. Suppose that there is no border yet, and only one arrow, $(2,1)$, comes to the door with a suitcase. If it is let in, who has to be let in with it?

## The mathematical secret

> **Definition.** A subset $U$ of a vector space $V$ is a **subspace** if it is a vector space with the same sum and the same multiples as $V$.
>
> **Theorem.** A subset $U$ of a real vector space $V$ is a subspace exactly if
>
> 1. $\mathbf 0\in U$,
> 2. $\mathbf u+\mathbf v\in U$ for all $\mathbf u,\mathbf v\in U$,
> 3. $a\mathbf u\in U$ for all $a\in\mathbb R$ and $\mathbf u\in U$.
>
> **Theorem.** The solutions $\mathbf x\in\mathbb R^n$ of a system $A\mathbf x=\mathbf b$ are a subspace of $\mathbb R^n$ exactly if $\mathbf b=\mathbf 0$.

How to read it: a **subset** is a part, which may also be nobody or everybody. "Exactly if" says two things, that the three conditions are enough and that none may be missing. If conditions 2 and 3 hold, $U$ is **closed** under sums and multiples, as we said in the first tale. $A\mathbf x=\mathbf b$ is the short way to write a system of equations, with the right sides collected in $\mathbf b$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Subspace | A kingdom inside a kingdom | Work in a small world with the old rules |
| Three gates | The stamp after zero, sum and multiple | Three checks and not ten |
| Inherited laws | Nobody changes when a border is drawn | Know why three are enough |
| One bad example | $(1,1)$ stands in the meadow | Refuse a set with one line of work |
| Zero on the right | The club without cakes | See at once whether solutions are a subspace |
| $\{\mathbf 0\}$ | The king on page forty | The smallest subspace of each world |

## Think about it

1. Is the parabola of all points $(x,x^2)$ a subspace of the plane?
2. Which of these parts of $\mathbb R^3$ are subspaces: the points with $x=2y$, the points with $x\cdot y=0$, the points with $x=2y$ and $z=0$?
3. In a $4\times4$ table all rows, all columns and both diagonals have the sum $34$. Someone adds two such tables. Is the result a table of the same kind? Why are the tables with sum $34$ not a subspace, although the tables with "the same sum in all lines" are one?

::: {.answers}
**Answers.** 1. No. $(1,1)$ is on it, and $2\cdot(1,1)=(2,2)$ is not, because $2^2=4$. 2. The first and the third, since they are the solutions of equations with $0$ on the right: $x-2y=0$, and $z=0$. The second is refused: $(1,0,0)+(0,1,0)=(1,1,0)$. 3. Each line of the result has the sum $34+34=68$. So the sums within the table are again equal to each other, but they are not $34$. The number $34$ plays the part of the one cake.
:::

## History notes

**The square in the engraving.** In the corner of his engraving *Melencolia I*, Albrecht Dürer placed a table of four rows and four columns with the numbers from $1$ to $16$. Each row, each column and both diagonals have the sum $34$, and the two numbers in the middle of the bottom row, $15$ and $14$, give the year, 1514. Dürer surely did not think of kingdoms. But if one drops the rule that the numbers must be $1$ to $16$, the tables with equal lines are a subspace, and his square lives in it.

*Source: "Albrecht Dürer", MacTutor History of Mathematics Archive, and "Dürer's Magic Square", Wolfram MathWorld.*
