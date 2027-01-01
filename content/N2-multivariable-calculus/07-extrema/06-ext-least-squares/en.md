---
title: Nine Poles in the Snow
form: 2
quote: "I agree with each of them a little. That is why nobody invites me to dinner."
by: "A board that was asked to settle a quarrel"
---

Oliver brought a saw. He thought that this would shorten the tale.

Behind the Round Hut stood nine poles, three by three, each one metre from the next, and on them a roof for the goat was to lie. The keeper had driven them in during the winter, and not one of them had asked how deep its neighbours went. Now they stuck out of the snow as they pleased. If one cut them all to the same height, said Oliver, every board would lie on all nine. The keeper took the saw out of his hand. Each pole marks the place where something lies under the snow, and he would rather have a crooked roof than look for his potatoes until June.

So the poles stayed, and the board had to give way.

::: {.verse}
**The Board**

| Nine poles, and each one wants me near,
|     And none will give an inch.
| As soon as I please one, I hear
|     The others feel the pinch.
|
| So now I lie between them all,
|     A bit too high or low,
| And since the faults are rather small
|     They let the matter go.
:::

## Nine heights

The keeper measured in spans, from his thumb to his little finger. We take the middle pole as the origin and go $x$ metres to the east and $y$ metres to the north.

| Height in spans | $x=-1$, west | $x=0$ | $x=1$, east |
|---|---:|---:|---:|
| $y=1$, north | 1 | 4 | 7 |
| $y=0$ | 1 | 3 | 5 |
| $y=-1$, south | 1 | 2 | 3 |

Each line from west to east climbs evenly, and that looks hopeful. But the northern line climbs by $3$ for each metre, the middle one by $2$ and the southern one by $1$. A flat board has the same slope to the east everywhere. So no board touches all nine poles.

![Figure 1. Nine poles behind the hut. The map shows how far each of them sticks out.](figs/01-en.svg)

A flat board is given by three numbers: its height $p$ above the middle pole, its slope $q$ to the east, and its slope $r$ to the north. At the place $(x,y)$ it has the height $p+qx+ry$. The **miss** of a pole is the height of the pole minus the height of the board there. Books also call it the **residual**. If the miss is positive the pole sticks out, and if it is negative there is a gap under the board.

Oliver, without his saw, had another idea at once: the best board is the one that touches the most poles.

## Three poles and one number

Alice first tried it with three poles, of the heights $1$, $1$ and $7$, and with a board that stays level. Then only one number is free, the height $m$. If the board touches as many poles as possible, it lies at $1$, touches two of them, and misses the third by $6$.

What is a fair price for a miss? One cannot simply add the misses, because a gap would pay for a pole that sticks out. So one squares them. Then every miss costs something, and a large one costs a lot. This is a choice. Whoever adds the misses without their signs gets another best board, and here it would even be Oliver's. But the squares have slopes everywhere, and with slopes we can search.

$$E(m)=(1-m)^2+(1-m)^2+(7-m)^2$$

| Height $m$ of the board | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| $E(m)$ | 36 | 27 | 24 | 27 |

The slope is $-2(1-m)-2(1-m)-2(7-m)=6m-18$. It is $0$ at $m=3$, and $3$ is the mean of $1$, $1$ and $7$. The best level board touches no pole at all. It works like this for any number of poles: the slope is $0$ when the misses add up to $0$, and that happens at the mean.

![Figure 2. Oliver's board is blue, the best one is orange. On the right you see what each height costs.](figs/02-en.svg)

## A board is a place

Now back to the nine poles. Oliver's first board lay on the three northern poles and on the three western ones. Since one pole stands in both lines, that makes five. It has the height $4+3x$. In the southeast it lies at $7$, and the pole there has only $3$. The misses that are not $0$ are $-1$, $-2$, $-2$ and $-4$, and so the sum of the squares is

$$E=1+4+4+16=25.$$

His second board, $3+2x+y$, touches five poles as well, those in the middle line of both directions. At the four corners it misses by $1$ span, and so $E=4$. So to count the poles that it touches does not tell a good board from a bad one. And if one lifts this second board by a tenth of a span, it touches not one pole, and still it costs only $4.09$.

![Figure 3. Two boards, both touch five poles. Each square is as large as the squared miss at its pole.](figs/03-en.svg)

But how does one find the best of all boards, when there are endlessly many? Alice remembered the map. A place on a map is two numbers, and each place has a height. A board is three numbers $(p,q,r)$, and each board has its $E$. So the boards are the places of a new country, and $E$ is the height there. One looks for the lowest place, and there every slope is $0$.

There are three slopes, because one can move a board in three ways. Professor Abel lay down in the snow under the board and did it on command. If he lifts the board by a small $d$, each miss becomes smaller by $d$. Then he makes the slope $q$ larger by $d$. The east side of the board goes up by $d$, the west side goes down by $d$, and the line in the middle stays. So at each pole the miss becomes smaller by $dx$. With the slope $r$ it is the same from south to north, and the miss becomes smaller by $dy$.

And the squares? If a miss $m$ becomes $m-d$, its square becomes $m^2-2md+d^2$. For a small $d$ the last part hardly counts, and the square changes by $-2md$. So $-2m$ is the slope for lifting. For the other two it is $-2mx$ and $-2my$. Added over all nine poles, the three slopes are

$$\begin{gathered}-2\cdot(\text{sum of the misses}),\\ -2\cdot(\text{sum of } x \text{ times the miss}),\\ -2\cdot(\text{sum of } y \text{ times the miss}).\end{gathered}$$

Lowest place, in words: the misses add up to $0$, those in the east weigh as much as those in the west, and those in the north as much as those in the south. For Oliver's first board the sum of the misses was $-9$, so the first slope was $18$, and the professor was told to come down.

## Three equations

If the misses add up to $0$, poles and board have the same sum. The heights of the poles add up to $27$. The board $p+qx+ry$ adds up to $9p$, because the parts with $x$ and with $y$ cancel between west and east and between south and north. So the first equation is $9p=27$.

For the second one multiplies by $x$ before adding. That counts the east with $1$, the middle with $0$ and the west with $-1$, so it is the east minus the west. The poles give $(7+5+3)-(1+1+1)=12$. The three places of the board in the east add up to $3p+3q$, those in the west to $3p-3q$, and the difference is $6q$. For the third, the north minus the south gives $12-6=6$, and the board gives $6r$ in the same way.

$$9p=27,\qquad 6q=12,\qquad 6r=6.$$

So $p=3$, $q=2$, $r=1$: Oliver's second board, which he had found by luck, fulfils all three. These equations are called the **normal equations**. Each has only one unknown here because the poles stand so evenly around the middle. Usually all unknowns stand in all equations, and one solves them as in Volume A1.

The method does not care whether the numbers come from poles. One of the keeper's potatoes had sprouted on the window sill, and Alice had measured the sprout on three days: $2$, $3$ and $7$ centimetres. No straight line goes through these three points. If she counts the days from the middle one, $x=-1,0,1$, and looks for the best line $p+qx$, the same sums give $3p=12$ and $2q=7-2$. So $p=4$ and $q=2.5$: the sprout grows by about $2.5$ centimetres a day, and for the next day, $x=2$, she can expect about $9$. This is how people draw a line through measurements of all kinds.

![Figure 4. The best board. Two corners stick out by one span and two stay below it by one span. At the black points it touches.](figs/04-en.svg)

## Is it really the lowest place?

That all slopes are $0$ means little, as we know since the sign in the hollow. The bends could decide, but here one can see the whole country at once. Take the best board and change its three numbers by $a$, $b$, $c$. Then at each pole the miss becomes smaller by $a+bx+cy$. If one squares and adds, there are three parts. The first is the old sum, $4$. The second is $-2$ times the sum of (miss times change), and it is $0$, because the normal equations say just that for each of $a$, $b$ and $c$. The third is the sum of the squared changes, and a sum of squares is never negative. With our poles it is

$$E(3+a,2+b,1+c)=4+9a^2+6b^2+6c^2.$$

So every other board costs more, near or far. The question that the goat left us is answered: there is a best board, and only one. We did not need a fence, because this ground is a bowl as far as it goes.

The first two parts come out like this for any poles. So a board with three slopes $0$ is always a best one. But is it always the only one? The third part is $0$ only if the change is $0$ at each pole. If all poles stand in one line, there is such a change: one turns the board around this line, and no pole notices. Then the bowl becomes a gutter. Every board on the lowest line of the gutter is a best one, and the normal equations have endlessly many solutions.

![Figure 5. The land of the boards with p = 3. On the left nine poles, on the right only the three in the middle line from west to east. The best boards there are the blue line.](figs/05-en.svg)

For three poles that do not stand in a line there is a board that touches all of them, and then the smallest $E$ is $0$. That is why three-legged stools do not rock. And one should know a weakness of the squares: a single pole that was measured wrongly by much pulls the whole board towards it, because its square is so large.

## The road so far

![Figure 6. From a board to the best board.](figs/06-en.svg)

Two poles were too long for the board. So the keeper bored two holes in it for them, nailed it down and called the goat. It looked at the roof for a while. Then it climbed on top, went to the northeast corner, which is the highest, and laid its chin on the pole that stuck out there. Alice was still thinking about the equations. They had been kind, each with one letter only. On other ground the slopes contain sines, or sixth powers, or nobody knows a formula at all. What does one do if one wants to get down and cannot solve a single equation?

## The mathematical secret

> **The sum of squares:** $E(\mathbf u)=\|A\mathbf u-\mathbf h\|^2$. Here $\mathbf u$ holds the unknown numbers of the board, $\mathbf h$ the measured heights, and each pole has one row of $A$.
>
> **Gradient and bends:** $\nabla E(\mathbf u)=2A^{\mathsf T}(A\mathbf u-\mathbf h)$, and the Hessian matrix is $2A^{\mathsf T}A$ everywhere.
>
> **Least squares solution:** $\mathbf u$ gives the smallest value of $E$ if and only if $A^{\mathsf T}A\,\mathbf u=A^{\mathsf T}\mathbf h$. These are the normal equations.
>
> **Only one:** if the columns of $A$ are linearly independent, $A^{\mathsf T}A$ is positive definite and there is exactly one solution.

For our poles $\mathbf u=(p,q,r)$, and the row of the pole at $(x,y)$ is $(1,x,y)$. So $A\mathbf u$ lists the nine heights of the board. From the northwest to the southeast, and with the three sums of the tale, this is

$$A=\begin{pmatrix}1&-1&1\\1&0&1\\1&1&1\\1&-1&0\\1&0&0\\1&1&0\\1&-1&-1\\1&0&-1\\1&1&-1\end{pmatrix},\quad \mathbf h=\begin{pmatrix}1\\4\\7\\1\\3\\5\\1\\2\\3\end{pmatrix}$$

and

$$A^{\mathsf T}A=\begin{pmatrix}9&0&0\\0&6&0\\0&0&6\end{pmatrix},\quad A^{\mathsf T}\mathbf h=\begin{pmatrix}27\\12\\6\end{pmatrix}.$$

The equations say that each column of $A$, multiplied place by place with the misses, adds up to $0$. So the list of the misses is at a right angle to each column, and "normal" is an old word for "at a right angle". $A^{\mathsf T}$ is $A$ with rows and columns exchanged, and $\|\;\|^2$ is the sum of the squares of all entries. The reason for the box is the sum of three parts from the tale: if $\mathbf u$ solves the equations, then $E(\mathbf u+\mathbf k)=E(\mathbf u)+\|A\mathbf k\|^2$. The columns are independent when $A\mathbf k=\mathbf 0$ happens only for $\mathbf k=\mathbf 0$, so when every change is noticed by some pole.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Miss | Pole minus board | Say how wrong a board is at one place |
| Sum of squares | Squares on the map | One number for the whole board |
| Normal equations | East weighs as much as west | Find the best board |
| Mean | A level board on 1, 1, 7 | The smallest example |
| Gutter | Poles in one line | See when there are many best boards |

## Think about it

1. Four poles stand at the corners $(-1,-1)$, $(1,-1)$, $(-1,1)$ and $(1,1)$ with the heights $1,1,1,5$. Which board is the best, and what does it cost?
2. Why do three poles not in a line always give $E=0$ for the best board?
3. Oliver misread the pole in the northeast and wrote $16$ in place of $7$. How does the best board change?

::: {.answers}
**Answers.** 1. $4p=8$, $4q=6-2$ and $4r=6-2$, so the board is $2+x+y$. The misses are $1,-1,-1,1$, and $E=4$. 2. Three points that are not in a line lie in exactly one plane, and here it is never upright, because no pole stands above another. So all misses can be $0$, and less than $0$ is not possible. 3. The sums become $36$, $21$ and $15$. So $p=4$, $q=\frac72$ and $r=\frac52$. One wrong number has moved all three.
:::

## History notes

**Twenty-seven equations for a spot on the moon.** The moon wobbles a little. Tobias Mayer wanted to know how much, and from April 1748 to March 1749 he measured the crater Manilius again and again. In his paper of 1750 he had twenty-seven equations and only three unknowns. He did not throw twenty-four of them away. He put them into three groups of nine, added up each group, and solved the three equations that came out. That was not yet our rule, because every miss counted the same way in its group, and no square occurred. But it was the same need: many poles and only one board.

*Source: HistData, "Mayer's Data on the Libration of the Moon", after S. M. Stigler, The History of Statistics, 1986, and MacTutor, "Tobias Mayer".*
