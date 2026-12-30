---
title: The Clerk Who Multiplied by One
form: 2
quote: "People ask whether I check my results. I do, twice, and it makes no difference."
by: "The clerk at the second window, who multiplies by one"
---

The clerk at the second window had the best place in the whole factory, because it was his duty to multiply everything by one. He had done it without a mistake for thirty years. The clerk at the first window multiplied by three. He was thin, and he had no time for a newspaper.

The two of them had been put behind the counter on Monday, when the green machine went away to be repaired. The green machine takes an arrow, which is a pair of numbers, and gives back another one:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix},\qquad A\begin{pmatrix}x\\y\end{pmatrix}=\begin{pmatrix}2x+y\\x+2y\end{pmatrix}$$

It uses four numbers, and it mixes everything with everything. Each number that comes out depends on both numbers that went in. And now, said a notice on the counter, *orders will be carried out by the clerks as usual*.

![Figure 1. The counter. On the left an arrow is cut into two parts. Each clerk works on one part, both at the same time, and on the right the parts are tied together.](figs/01-en.svg)

Oliver thought that this was impudent. How can two clerks who do not speak to each other, and who know only "times three" and "times one", do the work of a machine that mixes everything?

## Taking an arrow apart

Two arrows have been good friends of the green machine for a long time. It sends $\mathbf v_1=(1,1)$ to $(3,3)$ and $\mathbf v_2=(1,-1)$ to $(1,-1)$. Neither of them is turned. Such arrows are called eigenvectors, and the factors, here $3$ and $1$, are their eigenvalues.

Most arrows are not like that. Oliver put $(3,1)$ on the counter, a perfectly ordinary arrow. At the first desk a girl with a small knife looked at it from two sides and cut it into two parts. One part ran along $\mathbf v_1$, the other along $\mathbf v_2$:

$$\begin{pmatrix}3\\1\end{pmatrix}=2\begin{pmatrix}1\\1\end{pmatrix}+1\begin{pmatrix}1\\-1\end{pmatrix}$$

How did she find the $2$ and the $1$? She wanted $a$ pieces of the first kind and $b$ of the second. The upper numbers say $a+b=3$ and the lower ones say $a-b=1$, so $a=2$ and $b=1$. The first clerk took the $2$, puffed, and wrote down $6$. The second clerk took the $1$, considered it from every side, and wrote down $1$. At the last desk the parts were tied together again:

$$6\begin{pmatrix}1\\1\end{pmatrix}+1\begin{pmatrix}1\\-1\end{pmatrix}=\begin{pmatrix}7\\5\end{pmatrix}$$

The green machine gives $2\cdot3+1=7$ and $3+2\cdot1=5$. It is the same arrow.

![Figure 2. The arrow (3, 1) is two steps along the first friend and one step along the second. The machine multiplies the first part by 3 and leaves the second.](figs/02-en.svg)

It has to be the same, because a matrix does to a sum what it does to the parts (see tale 3.1). So we may cut the arrow first and stretch afterwards, and on its own line each part meets only a number. The machine mixes the steps to the east with the steps to the north. Describe the arrow by steps along $\mathbf v_1$ and $\mathbf v_2$, and this machine mixes nothing.

::: {.verse}
**The Second Window**

| The first clerk puffs, the first clerk groans,
|     He triples all day long.
| The second clerk, in gentle tones,
|     Is humming him a song.
|
| He takes an arrow, gives a nod,
|     And lays it on the tray.
| "Once is itself. You find it odd?
|     I've done it all the day."
|
| "And are there no more clerks than two?"
|     We asked. He wiped his pen.
| "What else is there for one to do?
|     Good day. Do come again."
:::

## Three desks in a row

What the girl does at the first desk, and what is done at the last one, can be written as matrices too. Put the two friends into the columns of a matrix $P$. Then $P$ ties a parcel: it turns "two of the first, one of the second" into the arrow $(3,1)$. Its inverse $P^{-1}$ cuts a parcel open. For an arrow $(x,y)$ the girl finds $a=\tfrac12(x+y)$ and $b=\tfrac12(x-y)$, and these are the two rows of $P^{-1}$:

$$P^{-1}=\begin{pmatrix}\tfrac12&\tfrac12\\\tfrac12&-\tfrac12\end{pmatrix},\qquad P^{-1}\begin{pmatrix}3\\1\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}$$

Between them stand the clerks, and since they never speak to each other, their matrix $D$ has zeros everywhere except on the diagonal:

$$P=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad D=\begin{pmatrix}3&0\\0&1\end{pmatrix},\qquad A=PDP^{-1}$$

We read this from the right, because the arrow stands on the right in $A\mathbf x=PDP^{-1}\mathbf x$, and the matrix beside it is the first to touch it. First $P^{-1}$ opens the parcel, then $D$ stretches, and at last $P$ ties it up.

![Figure 3. The three desks in the order of the formula. The arrow comes in from the right and leaves on the left.](figs/03-en.svg)

A matrix that can be written in this way is called **diagonalizable**, and to write it so is to **diagonalize** it. The idea is short: look at the machine from the directions of its own eigenvectors, and it does nothing but stretch.

Why is the formula right? Compare $AP$ with $PD$, column by column. The columns of $AP$ are what the machine makes of the columns of $P$ (see tale 3.2), so $(1,1)$ becomes $(3,3)$ and $(1,-1)$ stays. In $PD$ the columns of $P$ are multiplied by $3$ and by $1$, and this gives $(3,3)$ and $(1,-1)$ again. For eigenvectors the two always agree, so $AP=PD$. Multiply both sides by $P^{-1}$ on the right, and there is $A=PDP^{-1}$.

On Tuesday the clerks changed seats for the sake of the view, and nobody told the girl with the knife. The $2$ was now multiplied by $1$ and the $1$ by $3$, so $(3,1)$ came out as $(5,-1)$, and the customers complained. The clerks may sit as they like, but each column of $P$ must stand in the same place as its number in $D$. The length of a column is free, as long as the column is not zero. If we used $(5,5)$ in the place of $(1,1)$, the girl would count fewer pieces, and the result would not change.

## Ten machines for the price of one

On Wednesday a customer wanted his arrow sent through the machine ten times. The thin clerk went pale. But look at what happens when the three desks are set up again and again:

$$A^3=PD\,P^{-1}P\,D\,P^{-1}P\,D\,P^{-1}=PD^3P^{-1}$$

Between two rounds the parcel is tied up, carried to the first desk, and cut open at once. That is all for nothing, and we leave it out. Only the first cut and the last knot remain, and the clerks do all their work in between.

![Figure 4. Three rounds. Every tying that is followed at once by a cutting is crossed out.](figs/04-en.svg)

| Rounds | First clerk | Second clerk | The arrow, tied up |
|---:|---:|---:|---:|
| 0 | 2 | 1 | (3, 1) |
| 1 | 6 | 1 | (7, 5) |
| 2 | 18 | 1 | (19, 17) |
| 3 | 54 | 1 | (55, 53) |
| 10 | 118,098 | 1 | (118,099, 118,097) |

For ten rounds the first clerk needs only $2\cdot3^{10}=118{,}098$. In general $A^k=PD^kP^{-1}$, and to raise $D$ to a power you raise each number on its diagonal. The table also shows where the arrow is going. The second part stays as small as it was while the first one grows, so the direction of the arrow comes closer and closer to that of $\mathbf v_1$. The tip itself does not come nearer to the line. It is always one $\mathbf v_2$ beside it.

## When there are not enough friends

Oliver now wanted to replace every machine in the shed by clerks. It would be quieter. But the first desk can only cut an arrow into pieces if there are enough directions for all arrows. A machine with $n$ rows works on arrows with $n$ numbers, and so it needs $n$ independent eigenvectors, that is, $n$ of them of which none can be made from the others. If there are fewer, some arrows cannot be reached. Then $P$ is not a square matrix with an inverse, and there is no first desk.

| Machine | Its eigenvectors | Clerks possible? | Can it be undone? |
|---|---|---|---|
| Green machine | two lines, for 3 and 1 | yes | yes |
| Doubles every arrow | all arrows, for 2 | yes | yes |
| Shadow at noon $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | two lines, for 1 and 0 | yes | no |
| Sideways push $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | one line, for 1 | no | yes |
| Quarter turn $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | none with real numbers | no | yes |

If a machine has $n$ different eigenvalues, all is well, because eigenvectors with different eigenvalues are always independent. Two of them cannot share a line, since no line is stretched by two different numbers at once, and for more of them the same reason works step by step. But this is not necessary. The machine that doubles everything has only one eigenvalue, and yet it needs no cutting at all.

The last two columns are there because people mix them up. To be undone, a machine must not have the eigenvalue $0$. To be done by clerks, it must have enough eigenvectors. The shadow at noon has clerks and cannot be undone. The sideways push can be undone and has no clerks. So neither property decides the other.

## Two rooms and a door

On Thursday the stove in the front office went out, and the clerks found some work of their own. The front office had $26$ degrees and the back office, which is just as large, had $10$. The door between them stood open, and in each hour a fifth of the air changed sides:

$$M=\begin{pmatrix}0.8&0.2\\0.2&0.8\end{pmatrix}$$

The two temperatures pull at each other, and it seems hard to follow them. But the eigenvectors are the old friends. If both rooms are equally warm, as in $(1,1)$, nothing changes, so $\lambda=1$. If one number is as much above zero as the other is below, as in $(1,-1)$, both shrink to $0.8-0.2=0.6$ of what they were. So one clerk looks after the average, $18$ degrees, and leaves it alone. The other looks after the distance from the average, $8$ degrees, and multiplies it by $0.6$ every hour:

$$\begin{pmatrix}26\\10\end{pmatrix}=18\begin{pmatrix}1\\1\end{pmatrix}+8\begin{pmatrix}1\\-1\end{pmatrix},\qquad\text{after }k\text{ hours: }\ 18\pm8\cdot0.6^k$$

![Figure 5. The temperatures of the two rooms. The average stays, and the distance from it is multiplied by 0.6 each hour.](figs/05-en.svg)

After one hour the rooms have $22.8$ and $13.2$ degrees, and after five hours $18.6$ and $17.4$. This is what people diagonalize for. Two things that are tangled together become an average and a difference that do not know each other, and each of them is easy. Engineers do the same with the swaying parts of a bridge or the currents in a net of wires.

## The road so far

![Figure 6. How to put clerks in the place of a machine.](figs/06-en.svg)

On Friday the green machine came back, and the thin clerk was allowed to sit down. On the counter somebody had left a slip of paper:

::: {.verse}
**Rules of the Three Desks**

| The first desk cuts, the second grows,
| The third one ties with ribbon bows.
| And read it backwards, if you please:
| The right-hand letter holds the keys.
| A hundred rounds? The outer two
| Stay as they are. The clerks will do
| Their hundred sums, each on his own,
| And leave the neighbour's part alone.
| But with too few good friends in town
| The first desk pulls its shutter down.
:::

So the clerks can do the work of the green machine. Only the sideways push still troubled Alice. The push and the machine that doubles everything have one eigenvalue each. One of them has arrows in plenty, and the other has too few. If the number does not tell them apart, what does?

## The mathematical secret

> An $n\times n$ matrix $A$ is **diagonalizable** if $A=PDP^{-1}$ with a diagonal matrix $D$ and an invertible matrix $P$.
>
> **When:** exactly when $A$ has $n$ linearly independent eigenvectors. They are the columns of $P$, and their eigenvalues stand on the diagonal of $D$ in the same order.
>
> **Enough, but not necessary:** if $A$ has $n$ different eigenvalues, it is diagonalizable.
>
> **Powers:** $A^k=PD^kP^{-1}$. If $\mathbf x=c_1\mathbf v_1+\dots+c_n\mathbf v_n$, then $A^k\mathbf x=c_1\lambda_1^k\mathbf v_1+\dots+c_n\lambda_n^k\mathbf v_n$.

Read $PDP^{-1}$ from right to left: cut into parts, stretch each part, tie together. A diagonal matrix has zeros everywhere except on the diagonal, so each number in it works alone.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Parts along eigenvectors | The girl with the knife | Turn one hard machine into easy ones |
| $D$ | Two clerks who do not speak | One multiplication for each part |
| $A=PDP^{-1}$ | Three desks, read from the right | Write the whole work in one line |
| Order of the columns | The clerks change seats | Keep each number with its own arrow |
| $A^k=PD^kP^{-1}$ | A knot that is cut at once | Find a hundredth power without a hundred products |
| Not enough eigenvectors | No first desk for the sideways push | Know when the method fails |
| Average and difference | Two rooms and a door | Pull apart things that are tangled |

## Think about it

1. A machine doubles $(1,0)$ and makes $(1,1)$ five times as long. What does it do to $(3,1)$?
2. Why does the second clerk matter at all, if he only multiplies by $1$?
3. A matrix with two rows has the eigenvalues $0$ and $4$. Is it diagonalizable? Is it invertible?

::: {.answers}
**Answers.** 1. Cut it first: $(3,1)=2(1,0)+1(1,1)$. After the machine we have $4(1,0)+5(1,1)=(9,5)$. 2. His part of the arrow must not get lost. Without it, $(3,1)$ would come out as $(6,6)$ and not as $(7,5)$. 3. It is diagonalizable, because its two eigenvalues are different. It is not invertible, because $0$ is one of them.
:::

## History notes

**Before there were matrices.** In 1826 Augustin Louis Cauchy worked on expressions with squares, such as $2x^2+2xy+2y^2$, which is our green machine in disguise: the matrix with the numbers $2,1,1,2$. He looked for new directions in which the mixed term $xy$ would vanish, and so he found eigenvalues and could diagonalize what he called a "tableau", a table of numbers. He also proved that a real table with the same numbers on both sides of its diagonal can always be treated in this way. According to the historians of MacTutor, he did not see how general these ideas were. Arthur Cayley's memoir on the theory of matrices followed in 1858. So the clerks were at work for more than thirty years before anybody had properly described the machine.

*Source: MacTutor, "Matrices and determinants".*
