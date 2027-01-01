---
title: The Gauge Next Door
form: 2
quote: "If the neighbour changes his furniture, kindly do not complain to me."
by: "Small plate under a gauge"
---

"Two," said the meter reader. "Minus one."

He had read two small gauges that hang to the right of gauge 19, and he was already writing. Alice looked at the machine. Overnight somebody had bolted two long rods over the handles, so that one can work both handles from the gallery. One pull on rod 1 moves the left handle two notches forward and the right handle one notch. One pull on rod 2 moves each handle one notch. Whoever it was had also tried the rods and gone home, and now the left handle stood at 3 and the right one at 1.

"Three and one," said Oliver. "Not two and minus one. He must have read the wrong gauges."

"Two pulls on the first rod," said the meter reader without turning round. "Then the second one, pushed back once."

They put the handles to rest and tried it. The handles went to 3 and 1. So the two gauges had seen what nobody had seen: which rod was pulled, and how often. How can a gauge look at two handles and count the pulls of one rod?

## Two rods instead of two handles

Call the pushes of the rods $b_1=(2,1)$ and $b_2=(1,1)$. Neither is a multiple of the other, so each push of the machine can be made from the two rods in exactly one way. Together they are a **basis**, and the amounts are the coordinates of the push with respect to this basis. For the push in the night the amounts are 2 and $-1$:

$$2\,(2,1)-1\,(1,1)=(4-1,\ 2-1)=(3,1)$$

![Figure 1. Two rods over two handles. The numbers say how many notches one pull moves each handle.](figs/01-en.svg)

![Figure 2. The handles stand at (3, 1). The way there is twice rod 1 and then rod 2 once backwards.](figs/02-en.svg)

Oliver could find the amounts too. He called them $a$ and $b$ and solved $2a+b=3$ and $a+b=1$. The second equation taken away from the first gave $a=2$, and then $b=-1$. "But I must begin again for each new push," he said. "And he only looks up."

It is time to look at what is written under the two gauges. The first one shows $x-y$. The second one shows $-x+2y$.

| Gauge | One pull on rod 1, $(2,1)$ | One pull on rod 2, $(1,1)$ | The handles at $(3,1)$ |
|---|---:|---:|---:|
| $x$ | 2 | 1 | 3 |
| $y$ | 1 | 1 | 1 |
| $x-y$ | **1** | **0** | 2 |
| $-x+2y$ | **0** | **1** | $-1$ |

Look at the bold numbers. The gauge $x-y$ shows 1 for its own rod and 0 for the other. And a gauge is fair to sums. For $a$ pulls on rod 1 and $b$ pulls on rod 2 it must show $a\cdot1+b\cdot0$, and this is $a$. It counts the pulls of rod 1 and is blind to rod 2. Its neighbour does the same the other way round.

Two such gauges are called the **dual basis** of $b_1,b_2$. One writes $\varphi_1$ and $\varphi_2$ for them, and all their good behaviour stands in one line:

$$\varphi_i(b_j)=\begin{cases}1&\text{if }i=j\\0&\text{if }i\neq j\end{cases}$$

The right side has a short name, $\delta_{ij}$, the Kronecker delta. So $\varphi_1(v)$ and $\varphi_2(v)$ are the coordinates of $v$. We have used coordinates since our first arrows, and all the time each of them was a gauge.

## How to build one

The gauge for rod 1 has the form $px+qy$. It must show 1 for $(2,1)$ and 0 for $(1,1)$. These are two conditions, $2p+q=1$ and $p+q=0$, and they give $p=1$, $q=-1$. For rod 2 the conditions are $2p+q=0$ and $p+q=1$, and they give $p=-1$, $q=2$. One has to solve this only once. After that the gauges answer for each push.

The pictures of the two gauges show the same thing without a calculation.

![Figure 3. Left: the lines of gauge 1 run along rod 2, and rod 1 ends on line 1. Right: the lines of gauge 2 run along rod 1, and rod 2 ends on line 1.](figs/03-en.svg)

Gauge 1 must not see rod 2, so its line 0 runs along rod 2. That gives the direction of all its lines. It must show 1 for rod 1, so line 1 goes through the tip of rod 1, and that gives the distance.

If the rods are the columns of a matrix and the gauges are the rows of another, all four conditions become one product:

$$\begin{pmatrix}1&-1\\-1&2\end{pmatrix}\begin{pmatrix}2&1\\1&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

![Figure 4. Each row is a gauge, each column is a rod, and each number on the right is one reading.](figs/04-en.svg)

You know such a pair of matrices: each is the inverse of the other. The inverse matrix is not only a tool for solving equations. Its rows are the gauges of the dual basis. And when there is no inverse, there are no such gauges. A second rod with the push $(4,2)$ would be only a stronger rod 1. Nobody could tell one pull on it from two pulls on rod 1.

## Rod 2 has been borrowed

After the tea break rod 2 was gone. The boilerman had taken it to stir his soup. In its place he had bolted a shorter rod from the store, which moves only the right handle, by one notch: $(0,1)$. Rod 1 was in its place, and gauge 1 had not been touched by anyone.

Alice wanted to know whether this mattered. She asked how often one has to pull rod 1 now to bring the handles from rest to $(3,1)$.

"Twice," said Oliver. "At $(3,1)$ gauge 1 shows 2, and gauge 1 looks after rod 1."

He pulled rod 1 twice. The handles went to $(4,2)$, and with the new rod 2 only the right one can be changed. The left handle stayed at 4, one notch too far. The boilerman's rod had made an honest gauge wrong. With the new pair the true amounts are

$$(3,1)=\tfrac32\,(2,1)-\tfrac12\,(0,1)$$

How can gauge 1 be wrong, when only its neighbour was changed? Look at its two duties again. It must show 1 for rod 1, and it still does. But it must also show 0 for rod 2, and for the new rod $(0,1)$ it shows $-1$. The gauge for rod 1 belongs to the whole basis. Half of its work is to be blind to all the *other* rods. The right gauges for the new pair are $\frac12x$ and $y-\frac12x$.

| Gauge | rod 1, $(2,1)$ | old rod 2, $(1,1)$ | new rod 2, $(0,1)$ | at $(3,1)$ |
|---|---:|---:|---:|---:|
| old gauge 1, $x-y$ | 1 | 0 | $-1$ | 2 |
| new gauge 1, $\frac12x$ | 1 | $\frac12$ | 0 | $\frac32$ |
| new gauge 2, $y-\frac12x$ | 0 | $\frac12$ | 1 | $-\frac12$ |

![Figure 5. Rod 1 is the same in both pictures. Its gauge is not, because its lines must run along the other rod.](figs/05-en.svg)

That is why the small plate is there. One rod alone does not settle what its gauge is. One must know all the rods of the basis.

::: {.verse}
**The Neighbour**

| I count the pulls of my own rod,
| And for the other I am blind.
| If after tea my count seems odd,
| See what the boilerman left behind.
|
| My dial is clean, my hand is true,
| I stand exactly where I stood.
| The furniture next door is new,
| And that is why I am no good.
:::

## All gauges from two

The meter reader has forty gauges for these two handles. Are the two from next door enough to make the other thirty-eight? Take gauge 19 and the old rods. It shows 4 for $(2,1)$ and 3 for $(1,1)$. Then it must be four times the first and three times the second:

$$4(x-y)+3(-x+2y)=x+2y$$

It works, and it works for each gauge $\psi$. The mixture $\psi(b_1)\varphi_1+\psi(b_2)\varphi_2$ shows the same as $\psi$ for both rods, and all other pushes are made of the rods. So the dual basis makes the whole dual space. None of its members is superfluous: if some mixture $c\varphi_1+d\varphi_2$ is the nailed gauge, then it shows 0 for rod 1, but there it shows $c$, and for rod 2 it shows $d$. Both are 0. So the dual basis is really a basis of $V^{*}$.

With $n$ rods there are $n$ such gauges, and nobody has to solve equations to see it. Look at the amounts themselves. The push $(3,1)$ has the amounts 2 and $-1$, and the push $(3,2)$ has the amounts 1 and 1. Together they are the push $(6,3)$, made with $2+1=3$ pulls on rod 1 and $-1+1=0$ on rod 2. It must be so, because there is only one way to make a push from the rods: if one adds two pushes, the amounts of each rod add up. So "the amount of rod 1" is fair to sums, and to multiples in the same way, and it is a gauge. This holds for each rod of a basis, however many there are. So a space of finite dimension and its dual space have the same dimension.

Is it always so? Think of the endless shelf of Chapter 1, where the recipes $1,t,t^2,\dots$ are a basis for all polynomials. For each power there is a gauge that shows its coefficient, and these gauges are independent. But look at the gauge $\sigma$ (say "sigma") that shows the value at $t=1$. This value is the sum of *all* coefficients. A mixture may use only finitely many coefficient gauges. If the last one is that of $t^{100}$, the mixture shows 0 for $t^{101}$. But $\sigma$ shows 1 there. So $\sigma$ is no mixture of coefficient gauges. On an endless shelf the coordinates are still gauges, but they do not make all the gauges. The same reason works for each infinite basis: take the gauge that shows 1 for every member of it.

![Figure 6. A mixture looks at finitely many coefficients and misses each later power. The value at 1 looks at all of them.](figs/06-en.svg)

## Two dyes in one glass

A laboratory has the same question every day. In a glass there are two dyes, and nobody can pick them apart. One sends light through the glass and measures how much of it is kept. Suppose that in a thin solution each gram of the first dye keeps 2 units of the blue light and 1 of the red, and each gram of the second keeps 1 of each. Together the glass keeps 8 of the blue and 5 of the red. How much is there of each dye?

Our two gauges answer at once: $8-5=3$ grams of the first and $-8+2\cdot5=2$ grams of the second. Check it: $3\cdot2+2\cdot1=8$ and $3\cdot1+2\cdot1=5$. Real instruments work with such rows. But remember the soup. If one of the dyes is replaced, the row of the other dye may be wrong too, so one must look at *all* the rows again.

## The road so far

![Figure 7. From two rods to a basis of the dual space.](figs/07-en.svg)

The boilerman brought the old rod back in the evening. It smelled of onions, but its push was $(1,1)$ again, and gauge 1 was right again without having moved.

::: {.verse}
**Inventory**

| One for my own rod, and nought for the rest:
| That is the whole of the art.
| Hang enough neighbours like this, and you test
| Any old soup part by part.
:::

One thing remained open. The gauge $x-y$ and the push $(3,1)$ make the number 2 together. Alice had said that the gauge reads the push. But couldn't one say with the same right that the push reads the gauge?

## The mathematical secret

> **Dual basis.** Let $b_1,\dots,b_n$ be a basis of the vector space $V$ over $F$. For each $i$ there is exactly one linear functional $\varphi_i$ on $V$ with $\varphi_i(b_j)=\delta_{ij}$, that is, 1 for $j=i$ and 0 for $j\neq i$. The list $\varphi_1,\dots,\varphi_n$ is a basis of $V^{*}$, the dual basis of $b_1,\dots,b_n$.
>
> **Two formulas.** For each $v$ in $V$ and each $\psi$ in $V^{*}$
> $$v=\sum_{i=1}^{n}\varphi_i(v)\,b_i,\qquad \psi=\sum_{i=1}^{n}\psi(b_i)\,\varphi_i$$
>
> **Dimension.** If $V$ has finite dimension, then $\dim V^{*}=\dim V$.
>
> **Matrix.** If $V=F^n$ and the $b_j$ are the columns of $B$, then the $\varphi_i$ are the rows of $B^{-1}$.
>
> **Infinite dimension.** For an infinite basis the functionals $\varphi_i$ still exist and are linearly independent, but they do not span $V^{*}$.

Read $\sum_{i=1}^{n}$ as "the sum of these terms for $i$ from 1 to $n$". The first formula makes a vector from the rods, and its amounts are readings. The second makes a gauge from the dual basis, and its amounts are readings too.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Dual basis | One for the own rod, 0 for the neighbour | To read off coordinates |
| Lines | Gauge 1 has its lines along rod 2 | To draw a dual basis |
| Inverse matrix | Gauges are rows, rods are columns | To calculate all gauges at once |
| Belongs to the whole basis | The rod in the soup | Not to trust old gauges after a change |
| Same dimension | Forty gauges from two | To count gauges without looking |
| Endless shelf | A gauge that looks at all powers | To know where the counting stops |

## Think about it

1. The rods are $(1,2)$ and $(1,3)$. Find the two gauges of the dual basis. How often must one pull each rod to bring the handles to $(4,9)$?
2. One gauge of a dual basis was lost. Can one build it again from the rods alone? And from the other gauges alone?
3. A gauge $f$ on the plates with two rows and two columns shows the same for $XY$ as for $YX$, for all plates $X$ and $Y$. Let $E_{ij}$ be the plate with 1 in row $i$ and column $j$ and 0 elsewhere. What does $f$ show for $E_{12}$, and how do its readings for $E_{11}$ and $E_{22}$ compare?

::: {.answers}
**Answers.** 1. The gauges are $3x-y$ and $-2x+y$. They show 1 and 0 for the first rod, 0 and 1 for the second. For $(4,9)$ they show 3 and 1, and indeed $3(1,2)+(1,3)=(4,9)$. 2. From the rods, yes: its values on all of them are prescribed. From the other gauges alone, no. In our example the second gauge $-x+2y$ serves the rods $(2,1),(1,1)$ and also the rods $(2,1),(3,2)$. But the first gauge is $x-y$ for the one pair and $2x-3y$ for the other. 3. $E_{11}E_{12}=E_{12}$ and $E_{12}E_{11}=0$, so $f$ shows 0 for $E_{12}$. $E_{12}E_{21}=E_{11}$ and $E_{21}E_{12}=E_{22}$, so both readings are equal. In the same way $f$ shows 0 for $E_{21}$. So $f$ is a multiple of the trace.
:::

## History notes

**The reciprocal arrows of Gibbs.** In 1881 Josiah Willard Gibbs had a small book on vectors printed in New Haven, for his students. In it he takes three arrows in space and makes three others from them, which he calls the reciprocals. "The coefficients by which any vector is expressed in terms of three other vectors are the direct products of that vector with the reciprocals of the three", he writes. This is our dual basis for space, with arrows in the place of gauges. He also notes when nobody has to calculate: a system of three perpendicular arrows of length 1 is its own reciprocal system, and no other system is.

*Source: J. W. Gibbs, Elements of Vector Analysis, New Haven 1881, no. 38, scan of the Internet Archive.*

**The banker with the delta.** The sign $\delta_{ij}$ bears the name of Leopold Kronecker. His biography at MacTutor tells that as a young man he went home from Berlin to manage the bank business of his mother's brother, and later a family estate. He worked on mathematics in his free hours, for his own enjoyment. In 1855 he came back to Berlin. He had enough money of his own and did not want a post at the university.

*Source: MacTutor History of Mathematics Archive, "Leopold Kronecker".*
