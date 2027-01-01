---
title: A Plate with Two Blocks
form: 2
quote: "The cake is burnt, but I still have the recipe. My guests say that it is not the same."
by: "A host with eight hungry guests"
---

"Gone to a wedding," said the pattern maker, and pulled drawer fourteen open to show them. Somebody in the foundry had borrowed the brass plate as a cake tray. That was on Saturday. Today was Tuesday, and the machine that needed the plate stood still. In the drawer lay a paper napkin with a silver edge. On its front the label was still there, in her neat hand: $x-2,\ \ x^2-4x+4$. Oliver was for searching the foundry. Alice read the label a second time.

If a plate is lost and only its label is left, can one build the machine again?

## What a label gives away

Since 7.4 there is a label on each drawer. It is the list of the invariant factors of the machine, the recipes that are left when one tidies $xI-A$. Each of them divides the next. Here the second one is $x^2-4x+4=(x-2)^2$, so it is a multiple of $x-2$, as it should be. How much does such a label tell?

| On the label | What it says about the machine |
|---|---|
| Two entries | One knock is not enough, two knocks are |
| Degrees $1$ and $2$ | $1+2=3$ dials |
| Last entry $x^2-4x+4$ | This recipe empties each parcel |
| Product $(x-2)^3$ | The characteristic polynomial |

A good deal, said Oliver, but not the nine numbers on the plate. A hundred different plates could have this label, and how were they to guess the right one?

They do not have to guess it. They only need one plate with this label, if all plates with this label are the same machine. The first of these two things is quickly done.

![Figure 1. Drawer fourteen on Tuesday. The plate is gone, the label is still there.](figs/01-en.svg)

## Building from the label

In 7.2 there was a plate that one can write down without calculating: the companion matrix. Its recipe stands in the last column with the signs turned round, below the diagonal stand ones, and the rest is $0$. For $x-2$ this is a plate with the single number $2$. For $x^2-4x+4$ the last column is $-4$ and $4$. Alice put the two plates into one frame, each with its own dials, and filled the rest with $0$:

$$R=\begin{pmatrix}2&0&0\\0&0&-4\\0&1&4\end{pmatrix}$$

Dial 1 is a machine by itself. It doubles. Dials 2 and 3 are a second machine, and neither hears anything of the other. Oliver put the plate into the bench machine and pushed. It ran.

![Figure 2. From the label to the plate. Each entry of the label becomes one block, and its degree is the size of the block.](figs/02-en.svg)

A plate made of such blocks, one companion matrix for each entry of the list, is called the **rational canonical form**. We shall say rational form for short.

::: {.verse}
**The Cake Tray**

| They took the plate to serve a cake,
| It has not come back yet.
| But what is written on the drawer
| The drawer does not forget.
|
| One column for a room of one,
| Two columns for a pair,
| A one below to pass it on,
| And see, the plate is there.
:::

## The plate comes back

At noon a boy from the foundry brought the old plate. There was still some marzipan in one corner. The pattern maker wiped it off and laid the two plates side by side.

$$A=\begin{pmatrix}2&1&0\\0&2&0\\0&0&2\end{pmatrix}\qquad R=\begin{pmatrix}2&0&0\\0&0&-4\\0&1&4\end{pmatrix}$$

So it was wrong after all, said Oliver. Not one row is the same.

But the numbers on a plate depend on the dials. Alice looked for other dials on the old machine, on which it shows the numbers of $R$. For the block of size 2 she needed a knock that $x-2$ does not empty. The recipe $x-2$ makes $(b,0,0)$ out of $(a,b,c)$, so any arrow with $b\neq0$ will do. She took $v=(0,1,0)$. After one beat it is $(1,2,0)$, after two beats $(4,4,0)$, and that is a mixture of the first two:

$$(4,4,0)=-4\,(0,1,0)+4\,(1,2,0)$$

There they are, the $-4$ and the $4$. For the block of size 1 she needed a knock that $x-2$ does empty, and one that is not in the room of $v$. The arrow $w=(0,0,1)$ is such a knock: one beat makes $(0,0,2)$ out of it. So on the dials $w$, $v$, and $v$ after one beat, the old machine shows the plate $R$. The three arrows are independent, and this is the key between the two plates. The cake tray and the plate from the label are one machine.

![Figure 3. The two knocks. One comes back to its own line at once, the other needs two dials.](figs/03-en.svg)

Does the second knock have to be chosen with such care? Oliver tried $(0,1,1)$. The next beat gives $(1,2,2)$, so this knock also fills a plane. But $(1,2,2)-2\,(0,1,1)=(1,0,0)$, and that lies in the room of $v$ as well, since $(1,2,0)-2\,(0,1,0)=(1,0,0)$. The two planes cross in a line. One would count the line twice, and four dials for a machine with three dials are one too many. The second room must share only $\mathbf 0$ with the first one.

![Figure 4. A good and a bad second knock. The room of w leaves the plane of v at once. The room of the knock (0, 1, 1) shares the line of (1, 0, 0) with it.](figs/04-en.svg)

## Why it works each time

That was one machine. For the others there is the slate from 7.3. The columns of $xI-A$ give all orders that deliver nothing. Tidying changes the orders and the knocks, but no order is lost. When everything is tidy, each column speaks of a single knock. For the cake tray one reads:

| On the diagonal | Read as an order | What is left of the knock |
|---|---|---|
| $1$ | One times the first knock is nothing | No dial |
| $x-2$ | $x-2$ empties the second knock | A room with one dial |
| $(x-2)^2$ | $(x-2)^2$ empties the third knock, and nothing shorter does | A room with two dials |

Can an arrow lie in the room of knock 2 and in the room of knock 3? Then a recipe $p$ for knock 2 and a recipe $q$ for knock 3 deliver the same. So the order $p$ for knock 2 and $-q$ for knock 3 delivers nothing. But all such orders are put together from the tidy columns. So $p$ is a multiple of $x-2$, and $p$ by itself already delivers nothing. The arrow is $\mathbf 0$.

So the rooms share only $\mathbf 0$, and in each room the beats of its knock are the dials. On these dials the block is the companion matrix. So each machine has a rational form, over each field.

And it has only one. Tidy $xI-C$ for the block $C$ of size 2. Add $x$ times row 2 to row 1, and let the $-1$ clear the rest:

$$\begin{pmatrix}x&4\\-1&x-4\end{pmatrix}\to\begin{pmatrix}0&x^2-4x+4\\-1&x-4\end{pmatrix}\to\begin{pmatrix}0&x^2-4x+4\\-1&0\end{pmatrix}$$

What is left is $1$ and the recipe of the block. It is the same with larger blocks, so a plate of blocks has the list from which it was built. Another list is another label, and by 7.4 that is another machine.

Now the question on the back of Alice's slip has its answer. If two plates have the same list, one builds the same $R$ for both. The first plate is one machine with $R$, the second one too, and so the two are one machine.

## Number Eight gets a drawer

Number Eight is the large machine at the bottom of the Dark Works. It has eight dials, and one beat makes of $(a_1,\dots,a_8)$ the arrow

$$(a_2,\ a_3,\ 0,\ \ 0,\ \ -a_6,\ a_5,\ \ -a_8,\ a_7-a_8).$$

Its two recipes are known from Chapter 5:

$$m=x^3(x^2+1)(x^2+x+1),\qquad \chi=x\cdot m$$

The last entry of the list is $m$, with degree $7$. All entries multiplied give $\chi$, with degree $8$. So $x$ is left for the entries before it, and the label is $x,\ m$. Multiplied out, $m=x^7+x^6+2x^5+x^4+x^3$. The rational form has a block of size 1 with the number $0$, and a block of size 7 with the last column $0,0,0,-1,-1,-2,-1$.

![Figure 5. The rational form of Number Eight: a block of size 1 and a block of size 7. Empty places are 0.](figs/05-en.svg)

Alice went down and knocked on dials 3, 5 and 7 together. Here are the knock and the first three beats:

| Beats | Dials 1 to 3 | Dial 4 | Dials 5, 6 | Dials 7, 8 |
|---|---|---|---|---|
| 0 | $0,0,1$ | $0$ | $1,0$ | $1,0$ |
| 1 | $0,1,0$ | $0$ | $0,1$ | $0,1$ |
| 2 | $1,0,0$ | $0$ | $-1,0$ | $-1,-1$ |
| 3 | $0,0,0$ | $0$ | $0,-1$ | $1,0$ |

Up to the sixth beat the arrows are independent, and they span seven dimensions. The seventh beat is a mixture of the earlier ones. Dial 4 shows $0$ all the time. Oliver suggested knocking on all eight dials at once. This does not help. The recipe $m$ empties each parcel, so for each knock the seventh beat at the latest is a mixture of the earlier ones, and its room has at most seven dimensions. A knock never reaches more dimensions than $m$ has degree.

![Figure 6. How many dimensions the knock on dials 3, 5 and 7 has reached after each beat. With seven it is over.](figs/06-en.svg)

This settles what we took on trust in 7.2 and 7.3. One knock wakes the whole machine exactly when the degree of $m$ is the number of dials. If it is smaller, no knock reaches all dials. If it is equal, nothing is left for the entries before $m$, and the list has one entry. Then the form is a single companion matrix, and a knock on its first dial runs through all the others. Number Eight needs a second knock, and the one on dial 4 will do.

## Why it is called rational

Oliver had been waiting for the fractions. "Rational" here means that one gets along with four tools: plus, minus, times and divided by. A root is never needed. For the stairs of Chapter 6 one had to know the numbers for which $m$ becomes $0$, and over the real numbers $x^2+1$ has none. The rational form does not ask for them. It is made from the numbers on the plate with the four tools. If these are fractions, nothing beyond fractions is ever needed.

There is a price for that. From a block of size 7 one does not see at a glance what the machine does. And as in 7.3, the tidying is for exact numbers.

## The road so far

![Figure 7. From an empty drawer to one plate for each machine.](figs/07-en.svg)

::: {.verse}
**Four Tools**

| Plus and minus, times, divide,
| Four tools are in her case.
| With these the label turns to plate
| And goes back in its place.
|
| "And roots?" asked Oliver. "No roots.
| I never needed one.
| I set the blocks, I count the dials,
| And then the plate is done."
:::

Number Eight now has a drawer of its own. In Chapter 6, however, we found stairs in it, one with three steps and one with a single step. The single step may be the block of size 1. But where in a block of size 7, in which one sees nothing but ones and a last column, are the three steps?

## The mathematical secret

> Let $A$ be an $n\times n$ matrix over a field $F$ with the invariant factors $d_1,\dots,d_s$, each a divisor of the next.
>
> 1. **Rational canonical form.** $A$ is similar over $F$ to the block matrix $R$ with the companion matrices $C(d_1),\dots,C(d_s)$ on the diagonal, and to no other matrix of this shape.
> 2. **Test.** Two $n\times n$ matrices over $F$ are similar exactly when they have the same invariant factors.
> 3. **One knock.** For each vector $v$, the space spanned by $v,Av,A^2v,\dots$ has at most as many dimensions as $m_A$ has degree, and for some $v$ exactly so many. It is all of $F^n$ for some $v$ exactly when $m_A=\chi_A$, that is, when $s=1$.
>
> **Reason for 1.** Tidying $xI-A$ replaces the unit vectors by other generators $w_1,\dots,w_n$ and leaves one relation $p_i(A)\,w_i=\mathbf 0$ for each. If $p_i=1$, then $w_i=\mathbf 0$. If $p_i=d_j$, then the first vectors of $w_i,Aw_i,A^2w_i,\dots$, as many as the degree of $d_j$, are independent, and in this basis the block is $C(d_j)$.

How to read the signs: "a matrix of this shape" means blocks of companion matrices whose recipes divide one another in order. $C(p)$ has ones below the diagonal and the negative coefficients of $p$ in the last column, from the constant one downwards. The sign $p_i(A)\,w_i$ means the recipe $p_i$ applied to the knock $w_i$, with a beat for each $x$. In the tale $s=2$, $d_1=x-2$ and $d_2=x^2-4x+4$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Rational form | One block for each entry of the label | Build a plate without the old one |
| Equal lists | The cake tray and its twin | Say that two plates are one machine |
| A second knock | Two planes cross in a line | Choose it so that only $\mathbf 0$ is shared |
| Degree of $m$ | Seven of eight dials | Know how far one knock reaches |
| Rational | Four tools, no root | Stay with the numbers one has |

## Think about it

1. A machine has $3,3,5$ on the diagonal and zeros elsewhere. In 7.3 we would find the list $1,\ x-3,\ (x-3)(x-5)$. Write its rational form.
2. A label says $x^2-1$. How many dials does the machine have, and what is on the plate? What does one beat do to $(a,b)$?
3. Can one knock on a machine with five dials reach all of them, if $m$ has degree $4$?

::: {.answers}
**Answers.** 1. $(x-3)(x-5)=x^2-8x+15$. So there is a block with the number $3$ and a block with the rows $0,-15$ and $1,8$. 2. Two dials. The last column is $1,0$, so the rows are $0,1$ and $1,0$. One beat makes $(b,a)$ out of $(a,b)$, it exchanges the two numbers. 3. No. The fourth beat is already a mixture of the earlier ones, so it reaches four dimensions at most.
:::

## History notes

**Forms without a matrix.** In 1878 Georg Frobenius wrote a paper on linear substitutions and bilinear forms. In it he proved results on what we now call canonical matrices, one chosen matrix for each class of matrices that belong together. He also defined the rank there. The word matrix does not occur in the paper. Frobenius seems not to have known Arthur Cayley's memoir on matrices from 1858. He learnt of it only in 1896, and from then on he used the word. For special cases he named two others who had been there before him, Weierstrass in 1868 and Kronecker in 1874.

*Source: MacTutor History of Mathematics, "Matrices and determinants".*
