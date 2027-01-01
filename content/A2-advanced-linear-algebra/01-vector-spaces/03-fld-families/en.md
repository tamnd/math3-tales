---
title: An Endless Shelf and a Small Basket
form: 2
quote: "I am nearly there. I have been nearly there since breakfast."
by: "Oliver, somewhere along the shelf"
---

The basket for the customers of the store holds as much as one person can carry. The shelf with the recipes has no end. Between these two facts stands Forsolk, or rather he sits, and on the handle of the basket he has tied a label: *Any jars. Any amounts. Finitely many.*

Forsolk does not keep finished recipes. Who could guess what people will order? On the shelf stand jars, one behind the other as far as the lamp reaches and further, and on them one reads $1$, $x$, $x^2$, $x^3$ and so on. A customer brings an order, takes from some jars what is needed, and mixes it at home. An order is a recipe as in tale 1.2, a polynomial: numbers times powers of $x$, added up. The numbers come from a field that is agreed on, here the fractions, and an amount may be negative.

![Figure 1. The jars on the shelf, and the basket for the order 3 − x + 2x⁴. Of the first jar one takes 3, of the second −1 and of the fifth 2. All the others stay on the shelf.](figs/01-en.svg)

The order $3-x+2x^4$ needs three jars. An order with a thousand terms needs a thousand, and that is a heavy basket, but it is a basket. So these jars are enough: each recipe has a highest power, and beyond this power no jar is touched.

Then somebody came with an order for the shelf next door, and it looked like the simplest one of the day. Would the basket do for that one too?

## One of each

On the shelf next door lay lists. They were not the short slips with two numbers, but lists that go on without end, one number after the other. The jars in front of it held the simplest of them, those with a single 1:

$$\begin{gathered}e_1=(1,0,0,0,\dots)\\ e_2=(0,1,0,0,\dots)\\ e_3=(0,0,1,0,\dots)\end{gathered}$$

The order was the list $(1,1,1,1,\dots)$, nothing but ones. "One of each," said Oliver, took the basket and went off along the shelf. They heard him for a while, a step and a clink, a step and a clink. Then they did not hear him any more, and the professor sat down with his newspaper.

When Oliver came back, he had 23 jars and could not lift another one. Alice mixed them. The result was a list with 23 ones, and after them came zeros without end. He went again and came back with 43. The list had 43 ones, and after them came zeros without end.

![Figure 2. The order and three baskets. Each basket has a last jar, and behind it there are only zeros.](figs/02-en.svg)

::: {.verse}
**One of Each**

| He took the first, he took the next,
|     And one of each came in.
| At twenty-three his arm gave out,
|     And there the noughts begin.
|
| "A little further, and I'm there!"
|     He walked till half past ten.
| The ones had grown by twenty more.
|     The noughts began again.
:::

With 23 jars there were endlessly many wrong places, and with 43 there were just as many. A stronger arm would not help. A basket holds finitely many jars, so one of them stands furthest back on the shelf, and behind its place the mixture has only zeros. What one can fetch from this shelf with these jars are exactly the lists that end in zeros.

And those are old friends. Write down the amounts of a recipe one after the other, and there is such a list.

| Recipe | Amounts of $1,x,x^2,x^3,x^4,\dots$ |
|---|---|
| $3-x+2x^4$ | $(3,-1,0,0,2,0,0,\dots)$ |
| $1+x$ | $(1,1,0,0,0,0,0,\dots)$ |
| no recipe | $(1,1,1,1,1,1,1,\dots)$ |

Why not allow a basket with endlessly many jars? In other parts of mathematics one does add endlessly many things. But then one has to say when a sum comes closer and closer to something, and for that one must measure distances. The eight rules of tale 1.2 say nothing about distances. They let one add two things, then a third one, and in this way any finite number of things.

What a basket can do has a name. A **linear combination** of some vectors is a sum of finitely many of them, each times a number from the field. These numbers, the amounts on the label, are called **coefficients**. All that can be mixed from a family of jars is called its **span**. If that is everything on the shelf, one says that the family **spans** the space.

## Two bills for one thing

Forsolk writes a bill for each basket, and it says how much of which jar. One day a helper had wanted to do people a favour. Beside the jars $1$ and $x$ he put a third one, already mixed: $1+x$. From then on there were quarrels at the door. Two customers had the same thing in the basket and different bills.

![Figure 3. The same mixture 1 + x with two bills. This happens because the third jar can be mixed from the two others.](figs/03-en.svg)

A family of vectors is **independent** if each thing that can be mixed from it has only one bill. One can test this on $\mathbf 0$ alone. If some thing has two different bills, take one away from the other. What is left is a bill with amounts that are not all 0, and its mixture is $\mathbf 0$. So a family is independent if and only if the empty basket is the only bill for $\mathbf 0$. For the helper's jars there is another one: one of $1$, one of $x$ and $-1$ of $1+x$. A family in which the same jar stands twice is not independent either: 1 of the one and $-1$ of the other give $\mathbf 0$.

A family that is independent and whose span is the whole space is called a **basis**. Then each thing on the shelf can be packed, and in one way only. In A1 a basis had two or three members. Now it may have endlessly many, but each single order uses only a few of them.

| Jars for the recipes | Can each order be packed? | One bill only? | Basis? |
|---|---|---|---|
| $1,\ x,\ x^2,\ x^3,\dots$ | yes | yes | yes |
| $1,\ x,\ 1+x$ | no, not $x^2$ | no | no |
| $1,\ x^2,\ x^4,\ x^6,\dots$ | no, not $x$ | yes | no |
| $1,\ x,\ x^2,\dots$ and also $1+x$ | yes | no | no |
| $1,\ 1+x,\ 1+x+x^2,\dots$ | yes | yes | yes |

The last line is a surprise. No jar there, except the first, is a pure power. But the third jar less the second one is $x^2$, and so each power comes out as one jar less the jar before it. And there is only one bill: the largest jar in the basket has a power that none of the others has, so nothing can cancel it.

![Figure 4. The jars 1, 1 + x, 1 + x + x² and so on, as rows of amounts. A row less the row above it leaves a single power.](figs/04-en.svg)

So a basis is a choice. The space stays the same, and the bills change: $x^2$ is one jar with the first row of the table, and two jars with the last one, 1 of $1+x+x^2$ and $-1$ of $1+x$.

## Can one more jar help?

Could the shelf of the recipes do with finitely many jars? Suppose that somebody chooses some, a hundred perhaps. Among all the powers in them there is a highest one, say $x^{70}$. Then $x^{71}$ cannot be mixed. So the word "endless" stands on this door by right.

And the other shelf, the one with all the endless lists? Oliver had a plan. If $(1,1,1,\dots)$ cannot be mixed, one puts it on the shelf as a jar of its own. Alice packed some baskets with it. Now the lists could end in fives or in halves, but behind some place they were all constant. The next customer ordered $(1,2,3,4,\dots)$, and there he stood.

![Figure 5. With a jar of ones, each mixture is constant from some place on. The list 1, 2, 3, 4, ... never is.](figs/05-en.svg)

One can put that list on the shelf too. Then one can ask for $(1,4,9,16,\dots)$. Is there an end to it, if we allow jars number 1, 2, 3 and so on, a whole endless row? With fractions as amounts we can say no, because then one can number all the baskets. First come the baskets that use only jar 1, with the amounts $-1$, 0 and 1. Then come those with the jars 1 and 2 and with amounts whose numerator and denominator are at most 2, which are 7 amounts and $7\cdot7=49$ baskets. Then the jars 1 to 3 with numbers up to 3, and so on. Each step has finitely many baskets, and each basket comes at some step. But the endless lists cannot be numbered, not even those with only 0 and 1 in them. Volume F1 shows this in the chapter on infinite sets: for each numbered row of lists one writes down a list that differs from the first one at the first place, from the second one at the second place, and so on, and it is missing in the row. So with fractions as amounts no row of jars serves this shelf. (With real numbers as amounts it is also true. But one cannot number the real numbers, so that needs another proof, and we leave it out.)

## The road so far

![Figure 6. The road of this tale. The two questions of a basis have different answers for different jars.](figs/06-en.svg)

::: {.verse}
**The Rule of the Basket**

| A basis has two jobs to do.
|     It reaches all in store,
| And when a thing is mixed by you,
|     There is one bill, no more.
|
| And though the jars may never end,
|     Each order needs a few.
| Count them and pay and go, my friend:
|     The shelf will wait for you.
:::

Oliver put 43 jars back in their places, which took until supper. Forsolk took out a white card for the shelf of the endless lists. On such a card he writes the names of the jars. This time he held the pen in the air. A row of jars that one can number was not enough. Does this shelf have a basis at all?

## The mathematical secret

> Let $V$ be a vector space over a field $F$, and let $(v_i)$ be a family of vectors in $V$, finite or infinite.
>
> **Linear combination:** a sum $a_1v_{i_1}+a_2v_{i_2}+\dots+a_nv_{i_n}$ of finitely many members with $a_1,\dots,a_n$ in $F$.
>
> **Span:** the set of all linear combinations of the family. It is a subspace of $V$.
>
> **Linearly independent:** if $a_1v_{i_1}+\dots+a_nv_{i_n}=\mathbf 0$ for different members of the family, then $a_1=\dots=a_n=0$.
>
> **Basis:** a linearly independent family whose span is $V$. A family is a basis if and only if each $v$ in $V$ is a linear combination of it in exactly one way.
>
> **Example:** the powers $1,x,x^2,\dots$ are a basis of $F[x]$, the space of the polynomials, and no finite family is one.
>
> **Example:** the span of $e_1,e_2,e_3,\dots$ in the space of all endless lists is the set of the lists that have only zeros from some place on.

How to read the signs: $v_{i_1}$ is the first member that one takes out of the family, whatever its number $i_1$ is on the shelf. The empty family counts as independent, and its span is $\{\mathbf 0\}$. "Exactly one way" means that the members which are used, with amounts that are not 0, are the same each time, and so are the amounts.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Linear combination | A basket with finitely many jars | To say what "mixed from" means |
| Span | Everything that can be carried home | Which orders are possible |
| Independent | One bill for one thing | To compare two results by their amounts |
| Basis | Both together | To turn a vector into numbers |
| Lists that end in zeros | Oliver with 23 ones | The difference between "all" and "finitely many of them" |

## Think about it

1. Pack $7+6x+4x^2$ with the jars $1$, $1+x$ and $1+x+x^2$.
2. Are the three jars $1-x$, $x-x^2$ and $1-x^2$ independent?
3. A shelf holds all endless lists that are constant from some place on. Find a basis for it.

::: {.answers}
**Answers.** 1. Only the third jar has $x^2$, so take 4 of it. That gives $4+4x+4x^2$, and $3+2x$ is missing. Take 2 of the second jar, which gives $2+2x$, and 1 of the first. The bill is 1, 2, 4. 2. No. The first and the second jar together are the third: $(1-x)+(x-x^2)=1-x^2$. 3. The jars $e_1,e_2,e_3,\dots$ and the list $(1,1,1,\dots)$. If a list is constantly $c$ from some place on, take $c$ of the list of ones. What is still missing is a list that ends in zeros, and for that finitely many jars $e_i$ are enough. There is one bill only: the number $c$ can be read off from the far end of the list, and then the rest is fixed.
:::

## History notes

**Calculating with the unknown.** Al-Samawal grew up in Baghdad in the twelfth century, and he began with mathematics at about thirteen. In his book al-Bahir he worked with $x$, $x^2$, $x^3$ and further powers, and also with the powers of one divided by $x$. He added, subtracted, multiplied and divided such expressions. He wrote that one can work on unknowns with all the tools of arithmetic, in the same way as the arithmetician works on known numbers. He also calculated with 0 and with negative numbers. If one takes a positive amount away from an empty power, he said, the same amount is left, negative.

*Source: J. J. O'Connor and E. F. Robertson, "Ibn Yahya al-Maghribi Al-Samawal", MacTutor, University of St Andrews.*
