---
title: Named with Closed Eyes
form: 2
quote: "I paid a penny to see something. Then a man with a cloth on his head saw it for me."
by: "The printer, in the visitors' book of the Thursday show"
---

On Thursdays, when no post comes, Edmund gives a show in the attic. Behind a curtain stands a machine that he has never seen. He sits in front of it with a stair carpet over his head, and on this Thursday he also sat with his back to the curtain, for the postman trusts nobody and had turned the chair round. Alice is allowed to stand behind the curtain. After each beat she calls out one number, and nothing else. In the end Edmund has to say which stairs the machine is made of.

"Four," called Alice, before the machine had moved. "Two. One. Zero."

"A stair with three steps and a single step," said Edmund to the stove.

The curtain was drawn aside, and he was right. How can four numbers show him what he cannot see?

![Figure 1. The Thursday show. Alice calls a number after each beat, and Edmund has only these four numbers.](figs/01-en.svg)

## What Alice counts

What had Alice called? There are no steps to be seen. Behind the curtain there is only a machine with four dials and the plate

$$N=\begin{pmatrix}0&-1&0&0\\-1&0&1&0\\0&-1&0&0\\-1&-2&1&0\end{pmatrix}.$$

At the start one can set the four dials freely, so she calls four. One beat turns the push $(a,b,c,d)$ into $(-b,\ c-a,\ -b,\ c-a-2b)$. These are four numbers, but they are no longer free. Write $p=-b$ and $q=c-a$. Then the first and the third dial both show $p$, the second shows $q$, and the fourth shows $q+2p$. Whoever reads the first two can work out the others. So she calls two. In this way she goes on, always with the numbers that have just come out:

| Beats | What the dials show | Free numbers | She calls |
|---|---|---|---:|
| 0 | $(a,\ b,\ c,\ d)$ | $a,b,c,d$ | 4 |
| 1 | $(p,\ q,\ p,\ q+2p)$ | $p,q$ | 2 |
| 2 | $(-q,\ 0,\ -q,\ -2q)$ | $q$ | 1 |
| 3 | $(0,\ 0,\ 0,\ 0)$ | none | 0 |

What she calls is the dimension of all that can still come out: the ranks of $I$, $N$, $N^2$, $N^3$. We write them $r_0,r_1,r_2,r_3$. In tale 6.3 these were the coins that are left on a set of stairs. There we had the stairs and counted. Edmund has only the count and needs the stairs.

## One number too early

Oliver found this easy. He had heard "four" and "two" and was on his chair already.

"Two and two!" he shouted. "Two are gone, so there are two stairs. Four steps on two stairs, that makes two on each!"

The first half of this is right, and we know why. Every stair, long or short, loses exactly one step at the first beat. If two are lost, there are two stairs. But how the four steps are shared out between the two of them, the first beat does not tell. A set of 2 and 2 has two left after one beat, and so has a set of 3 and 1. Only at the second beat do they part: from the first set nothing is left, from the second one step is left. So Edmund had waited.

![Figure 2. Two sets that agree after one beat. The third call separates them.](figs/02-en.svg)

## The falls name the stairs

Now to Edmund's method. He looks at the **falls**, that is, at how much is lost from one call to the next. In this show they are

$$4-2=2,\qquad2-1=1,\qquad1-0=1.$$

What does a single stair with $s$ steps add to a fall? It loses one step at each beat, as long as it has any. At the first beat each stair loses one. At the second beat only those lose something that have at least two steps, at the third only those with at least three. So the $k$-th fall is the number of stairs with at least $k$ steps.

Two stairs have at least one step. One stair has at least two steps, and one has at least three. After that there is no fall any more. So the stair that has at least two steps has exactly three, and the other one has exactly one. That is what Edmund told the stove.

If you want to know how many stairs have *exactly* $k$ steps, take those with at least $k$ and leave out those with at least $k+1$. Those are two neighbouring falls:

$$(r_{k-1}-r_k)-(r_k-r_{k+1})=r_{k-1}-2r_k+r_{k+1}.$$

| Steps $k$ | Stairs with at least $k$ | Stairs with exactly $k$ |
|---:|---:|---:|
| 1 | $4-2=2$ | $2-1=1$ |
| 2 | $2-1=1$ | $1-1=0$ |
| 3 | $1-0=1$ | $1-0=1$ |
| 4 | $0-0=0$ | $0-0=0$ |

![Figure 3. The falls as rows of dots: 2, 1 and 1. A dashed line goes round each column. The first column has three dots and the second has one, and that is the set 3 and 1.](figs/03-en.svg)

::: {.verse}
**The Thursday Show**

| Put the carpet on my head,
| Turn my chair the other way.
| I can name the stairs instead
| By the numbers that you say.
|
| Four, then two: a loss of two,
| So I know two stairs are there.
| Two and two? That may be true.
| Three and one would lose that pair.
|
| Two, then one, and one, then none:
| Twice a single step must go.
| So the stairs are three and one.
| Thank you. That was all the show.
:::

## Why it cannot be another set

Professor Abel had a place in the first row, near the stove. He wanted to know only one thing. In the last tale Alice and Oliver had built with different vectors. Could somebody build a *different set* for the same machine, one day, with much skill?

Nobody can. What can come out of a machine after $k$ beats is a space, and its dimension is the same in every basis. So the calls belong to the machine. Suppose that two builders come with two sets for the machine behind the curtain. Both sets must lose their steps as the machine does, so both give the calls 4, 2, 1, 0. Now take the table above. It makes the number of stairs of each length out of the calls, and nowhere does it ask who built them. So it says "one of three steps and a single one" to both builders, and their sets are the same. This is the **uniqueness of the Jordan form**. The steps can be chosen in many ways. The stairs, except for the order in which one puts them side by side, cannot.

## When not everything falls

"That one was made for you," said the postman. "All of it fell. What about a real machine?"

The largest machine of the Dark Works stands at the bottom, has eight dials and is called Number Eight. One beat of it is one use of a plate of eight by eight, and nobody can draw it. Alice went down with the lift and called up through the shaft: eight, six, five, four, four.

After that nothing changed any more. The falls are $2,1,1,0$. So for the number $0$ there are two stairs, one with three steps and a single one. Four of the directions go to $0$ in the end. The other four are still there after each beat, so they can never fall down such a stair.

![Figure 4. The calls for Number Eight. The four directions at the bottom are never lost, and they do not change the falls. The part above them loses 2, 1 and 1.](figs/04-en.svg)

What do these four do? About that the calls say nothing, except that on these four directions $0$ is not an eigenvalue. But this helps us. Take a machine $T$ with several eigenvalues, and ask for the stairs of one of them, $\lambda$. Take away its stretching and call the ranks of the powers of $T-\lambda I$. In the Jordan form this takes $\lambda$ away from each number on the diagonal. On the stairs for $\lambda$ there is now a $0$, and they fall. On a stair for another number $\mu$ there is $\mu-\lambda$, and that is not $0$. (The Greek letter $\mu$ is called mu.) Such a block has only zeros below its diagonal and no zero on it, so its determinant, the product of the diagonal, is not $0$ (A1, Chapter 7), and it loses nothing. The stairs for $\mu$ are in each call with the same number, and in the falls they cancel. So one can go from eigenvalue to eigenvalue and count for each of them alone.

![Figure 5. The machine of tale 6.2 with its stair of two for the number 2 (blue) and its single step for the number 3 (orange). Take 2 away and beat: the blue part falls to 0, and the orange part stays.](figs/05-en.svg)

## Two plates, one machine?

At the end of the show the printer laid two plates on the stage and asked if they were the same goods:

$$A=\begin{pmatrix}1&1&0\\0&1&0\\0&0&1\end{pmatrix},\qquad B=\begin{pmatrix}1&0&1\\0&1&0\\0&0&1\end{pmatrix}$$

Two plates are called **similar** if they belong to one machine, written in two bases. With the tools of A1 one could often say no, for example if the determinants differ. To say yes one had to find the two bases. Now one counts. Both have only the eigenvalue $1$. $A-I$ takes $(x,y,z)$ to $(y,0,0)$, and $B-I$ takes it to $(z,0,0)$. In both one number is free, and at the next beat everything is $0$. The calls are $3,1,0$ for both, the falls $2,1$, the stairs 2 and 1. So both have the same Jordan form, and they are similar.

The rule holds for all plates whose characteristic polynomial splits over the field: two of them are similar if and only if they have the same characteristic polynomial and the same calls for each eigenvalue. What does *not* suffice is to compare the characteristic and the minimal polynomial. The sets 2 and 2, and 2 and 1 and 1, have four steps in all and a longest stair of two, so both have $t^4$ and $t^2$. But the calls are $4,2,0$ and $4,1,0$.

Edmund took the carpet off his head, and he bowed towards the stove.

## The road so far

![Figure 6. The road so far.](figs/06-en.svg)

The whole show hangs on one thing: Alice must know if a number on a dial is free or if it is $0$. With whole numbers she knows. But on Friday the scales came back from the repair shop, and for the first time Edmund's two weighings did not agree. The one said $0.0000$, and the other $0.0001$. What does such a small thing do to a stair?

## The mathematical secret

> **The calls.** Let $T$ be a linear map from $V$ to itself, where $V$ is a space of finite dimension $n$, and let $\lambda$ be a number of the field. Write $r_k=\operatorname{rank}(T-\lambda I)^k$, with $r_0=n$.
>
> **The falls.** If $T$ has a Jordan form, then $r_{k-1}-r_k$ is the number of its blocks for $\lambda$ with size at least $k$. The number of those with size exactly $k$ is $r_{k-1}-2r_k+r_{k+1}$.
>
> **Uniqueness.** So the Jordan form of $T$ is settled, except for the order of the blocks.
>
> **The test.** Let $A$ and $B$ be square plates of one size whose characteristic polynomials split over $F$. They are similar over $F$ if and only if their characteristic polynomials are equal and $\operatorname{rank}(A-\lambda I)^k=\operatorname{rank}(B-\lambda I)^k$ for each eigenvalue $\lambda$ and each $k\geq1$.

The rank is the dimension of what can come out. One need not go on for ever: as soon as two neighbouring calls are equal, all later ones are equal to them too. $A$ and $B$ are similar if there is an invertible plate $S$ with $B=S^{-1}AS$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The calls $r_0,r_1,r_2,\ldots$ | One number after each beat, called through a curtain | They describe the stairs without showing them |
| The $k$-th fall | A row of dots, one for each stair that is long enough | It turns ranks into lengths |
| Other numbers cancel | Four directions that are never lost | One can treat each eigenvalue alone |
| Similar plates | The same goods in two wrappings | The calls decide it, and one needs no basis |

## Think about it

1. A nilpotent machine with six dials has the calls $6,3,1,0$. Name its stairs.
2. A plate of size 7 has the calls $7,4,3,2,2$ for the number $1$ and the calls $7,6,5,5$ for the number $-3$. What is its Jordan form?
3. Somebody calls $5,3,0$ for a nilpotent machine with five dials. Why did he count wrong?

::: {.answers}
**Answers.**

1. The falls are $3,2,1$. There are three stairs, two of them have at least two steps, and one has at least three. So the set is 3 and 2 and 1.
2. For $1$ the falls are $3,1,1,0$, so the stairs are 3 and 1 and 1. For $-3$ they are $1,1,0$, so there is one stair with two steps. The form has the blocks $J_3(1)$, $J_1(1)$, $J_1(1)$ and $J_2(-3)$, and $3+1+1+2=7$.
3. The falls would be $2,3$. Then there would be two stairs in all, but three with at least two steps. Falls can never grow.
:::

## History notes

**The man who counted.** Eduard Weyr was born in Prague in 1852. In 1885 he published a short paper in the Comptes Rendus of Paris on how matrices fall into kinds, and a longer one followed in 1890. His canonical form is made from the falls, and Jordan's from the lengths of the stairs. So in the dots of Figure 3 Weyr reads the rows, and Jordan reads the columns. His form remained obscure beside Jordan's: a Handbook of Linear Algebra with 1,400 pages, printed in 2007, does not mention it. Weyr, for his part, never mentioned Jordan. Today his form is of use in questions about matrices that commute.

*Source: "Eduard Weyr", MacTutor, University of St Andrews.*
