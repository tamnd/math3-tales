---
title: Seven Lines through Zero
form: 2
quote: "The number has been hanging there for years, and in all that time nobody has asked me what it is a number of."
by: "Forsolk, about his door"
---

Three lamps hung in the passage behind the store, and none of them had a switch of its own. The man who had put them up had only left three empty hooks. On each hook one could hang a cord, and each cord could be tied to as many lamps as one liked. Whoever pulled a cord changed all lamps on it: what was dark lit up, and what was lit went dark.

On the door to the passage stood a large 3. "For the lamps," said Oliver. Forsolk shook his head. If one wired a fourth lamp so that it always did the same as lamp 1, he said, there would be four lamps, and the number on the door would still be 3. On the other doors stood an 8 and the word "endless", and until today nobody had asked what was being counted.

Oliver took over the cords. He tied the first one to lamps 1 and 2, the second one to lamps 2 and 3, and the third one to lamps 1 and 3. In this way each lamp hung on two cords, he explained, which made it twice as safe. Then he wanted to light lamp 1 alone, to read his newspaper under it.

![Figure 1. Three lamps, three cords, and each cord changes two lamps. The cat has pulled the one on the left.](figs/01-en.svg)

He pulled for a quarter of an hour. Often two lamps were lit, sometimes none, and never lamp 1 alone. Was he pulling in the wrong sequence, or can it not be done with these cords?

## Two pulls are none

Alice wrote a lit lamp as 1 and a dark one as 0. So "only lamp 1" is $(1,0,0)$, and with three lamps there are $2\cdot2\cdot2=8$ settings. A cord is such a list too: Oliver's first one is $(1,1,0)$. To pull it means to add its list, place by place, on the clock with two hours. There $1+1=0$: a lit lamp that is changed goes dark.

So the settings are the vectors of $\mathbb F_2^3$, the lists of three numbers from the clock with two hours, and Oliver's question is one from tale 1.3. Which vectors can be mixed from the three cords? The amounts may only be 0 or 1, for two pulls at the same cord cancel each other. The sequence does not matter either, since sums do not depend on it. Therefore there are only 8 ways to pull, and one can try them all.

| Pull | Lamps that are lit |
|---|---|
| none, or all three | $(0,0,0)$ |
| first, or second and third | $(1,1,0)$ |
| second, or first and third | $(0,1,1)$ |
| third, or first and second | $(1,0,1)$ |

Four settings of eight, and each of them in two ways. The third cord is no help at all, because $(1,1,0)+(0,1,1)=(1,0,1)$: it only does what the two others do together. One could have known it without trying. Each cord changes two lamps, so the number of lit lamps is even before the pull and even after it. And 1 is odd.

![Figure 2. Oliver's cords reach four of the eight settings, those with an even number of lit lamps. The cat may pull as long as she likes.](figs/02-en.svg)

With usual numbers the same three lists would be a basis. There one gets $(1,0,0)$ as half of $(1,1,0)-(0,1,1)+(1,0,1)$, and the two other lamps in the same way, with the minus at another list. But on the clock with two hours there is no half, because $2=0$. The field decides again.

::: {.verse}
**Three Cords**

| He pulled the first: two lamps came on.
|     He pulled the next one too.
| One lamp came on, and one was gone,
|     And what was left was two.
|
| He pulled from left, he pulled from right,
|     By ones and twos and threes.
| A single lamp he could not light
|     With any cords like these.
:::

## Three, and why not two or four

Alice tied new cords: the first to lamp 1, the second to lamps 1 and 2, and the third to all of them. Now lamp 2 alone comes from the first and second cord, and lamp 3 alone from the second and third. So each lamp can be lit alone, and then everything else can be done too.

![Figure 3. Alice's cords (1, 0, 0), (1, 1, 0) and (1, 1, 1) reach all eight settings, each in one way only.](figs/03-en.svg)

She wondered whether two cords would have been enough, if one was clever about it. No: with two cords there are $2\cdot2=4$ ways to pull, and so at most 4 settings. And four cords? There are 16 ways to pull and only 8 settings, so some setting comes out in two ways, and the cords are not independent. The reason is a count of free choices. A setting is three of them, lit or dark for each of three lamps. If $k$ cords are a basis, each setting comes from exactly one way to pull, and a way to pull is $k$ free choices, pulled or not for each cord. So there are as many ways to pull as settings:

$$2^k=8,\qquad k=3.$$

Whoever ties cords in this passage may tie them as he pleases. If they are a basis, there are three of them. *This* is the number on the door: the number of members of a basis, the same for every basis. The fourth lamp that copies lamp 1 brings no free choice, so the number stays 3. It is called the **dimension** of the space, written $\dim V$.

Over the fractions one cannot count like this, because each shelf except $\{\mathbf 0\}$ has endlessly many things on it. There one swaps jars. Let a family of $n$ old jars reach everything, and let somebody have new jars that are independent. Mix the first new jar from the old ones. Some old jar occurs in it with an amount that is not 0. Divide by this amount, and this old jar can be mixed from the new one and the remaining old ones. So it may go, and the new one takes its place, and still everything can be reached.

![Figure 4. Each new jar sends away one old jar, and after each swap the row still reaches everything.](figs/04-en.svg)

Go on in this way. Mix the next new jar from the row as it stands now. At least one old jar must occur in it, because it cannot be mixed from the other new jars alone. So this old jar may go. For each new jar one old jar goes, and there are at most as many new jars as old ones. If both families are bases, the same holds the other way round, and the numbers are equal. The only tool was the division by a number that is not 0, and so this works over each field.

And behind the door with "endless"? There too, any two bases of a space have the same number of members, in the sense of Volume F1: one can pair their members off. We take it on trust here. But there are different sizes of "endless". The jars for the recipes can be numbered 1, 2, 3 and so on. The jars for the endless lists cannot, as tale 1.3 has shown for fractions as amounts. Forsolk sighed, and under the word on the door he wrote: *one shelf even more so*.

| Shelf | One basis | Dimension |
|---|---|---|
| Settings of the three lamps | $(1,0,0),(1,1,0),(1,1,1)$ | 3 |
| Settings of Number Eight | one dial on 1, the others on 0 | 8 |
| Recipes with powers up to $x^3$ | $1,x,x^2,x^3$ | 4 |
| All recipes | $1,x,x^2,\dots$ | endless, the jars can be numbered |
| All endless lists over the fractions | exists, not written down | endless, the jars cannot be numbered |

## A space that fits on a card

A space with 8 points is so small that one can draw all of it. What does a line through $\mathbf 0$ look like in it? The multiples of $v$ are $0v$ and $1v$, and that is all. So a line consists of $\mathbf 0$ and one other point, and there are 7 lines. A plane is made from two different points $u$ and $v$ besides $\mathbf 0$. It has the four points $\mathbf 0$, $u$, $v$ and $u+v$.

How many planes? For $u$ there are 7 choices and for $v$ then 6. But each plane has been counted several times, for among its three points there are $3\cdot2=6$ such choices. So there are $42:6=7$ planes. Seven lines and seven planes! For the picture leave out $\mathbf 0$, make a dot for each of the seven lines and a stroke for each of the seven planes.

![Figure 5. The seven settings other than 000. Three dots lie on one stroke if their sum is 000. The seventh stroke is the circle. Oliver's cords 110, 011 and 101 lie on the circle.](figs/05-en.svg)

Now one sees at once which three cords are a basis: three dots that do **not** lie on one stroke. For on this clock a cord is pulled or not. One cord alone does not give $\mathbf 0$, and two different cords do not cancel. So three different cords can only give $\mathbf 0$ if all three are pulled and their sum is 000, and then they lie on one stroke. There are 35 ways to choose three dots of seven, and 7 of them are strokes, so 28 choices of cords are good. Oliver had met one of the seven bad ones.

The picture is also a card game. Choose a sign for each dot, make a card from each stroke, and draw on it the signs of its three dots. Any two cards then have exactly one sign in common.

![Figure 6. The signs of the seven dots, and the seven strokes as cards. Take any two cards: one sign is on both, and only one.](figs/06-en.svg)

The reason is a matter of dimension. Two different planes in a space of dimension 3 meet in a space of dimension $2+2-3=1$, that is, in one line, and a line is one dot here. (The rule about the 2, the 2 and the 3 is from A1, and its proof there holds over each field.)

## The road so far

![Figure 7. The road of this tale. The number on the door does not depend on who has tied the cords.](figs/07-en.svg)

::: {.verse}
**The Number on the Door**

| Your jars are not the jars I chose,
|     They share no single name.
| But count them up in both the rows:
|     The number is the same.
|
| It is not written on a jar,
|     But on the door outside.
| It tells how many jars there are,
|     Whoever may decide.
:::

Oliver read his newspaper under lamp 1 after all, with Alice's cords. The cat pulled the third one, and he read on under lamps 2 and 3. One door further on, something was humming. Behind it stood machines on a shelf, but the plate on the door was empty. Forsolk did not know which number belonged there. He was not even sure that machines may be added at all.

## The mathematical secret

> Let $V$ be a vector space over a field $F$.
>
> **Exchange:** if the span of $v_1,\dots,v_n$ is $V$ and $w_1,\dots,w_m$ are linearly independent, then $m\le n$.
>
> **Theorem.** Any two bases of $V$ have the same number of members. For infinite bases this means that there is a one-to-one correspondence between them.
>
> **Dimension:** the number of members of a basis, written $\dim V$, or $\dim_F V$ if the field is to be named. If there is no finite basis, $V$ is called infinite-dimensional.
>
> **Finite fields:** if $F$ has $q$ members and $\dim V=n$, then $V$ has $q^n$ members. It has $\dfrac{q^n-1}{q-1}$ subspaces of dimension 1.
>
> **Example:** $\mathbb F_2^3$ has 8 members, 7 lines through $\mathbf 0$ and 7 planes through $\mathbf 0$.

How to read the signs: the small $F$ in $\dim_F V$ names the numbers that may be used as amounts, and it matters. $\mathbb F_2^3$ means lists of three numbers from the clock with two hours. The space $\{\mathbf 0\}$ has the empty family as its basis, and its dimension is 0.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Lamps and cords | Two pulls are none | To calculate in $\mathbb F_2^3$ with one's hands |
| Exchange | One jar in, one jar out | To compare two families over any field |
| Dimension | The number on the door | How many amounts describe a vector, whichever basis one takes |
| $q^n$ | 8 settings of three lamps | To count the points of a space over a finite field |
| Seven dots, seven strokes | Cards with one common sign | All of $\mathbb F_2^3$ at one glance |

## Think about it

1. Four lamps hang in a row, and each of four cords changes two lamps: 1 and 2, 2 and 3, 3 and 4, 4 and 1. How many settings can be reached?
2. How many lines and how many planes through $\mathbf 0$ are there in $\mathbb F_2^4$?
3. How many points has a plane in $\mathbb F_5^3$, and how many lines through $\mathbf 0$ lie in it?

::: {.answers}
**Answers.** 1. The sum of all four cords is $(0,0,0,0)$, so the fourth can be left out. The first three are independent, because the first is the only one with lamp 1, and after it the second is the only one with lamp 2. So there are $2^3=8$ settings, those with an even number of lit lamps. 2. There are $2^4-1=15$ lines. For the planes, count pairs again: $15\cdot14$ choices of $u$ and $v$, and 6 for each plane, so $210:6=35$. 3. A plane has $5^2=25$ points. Of the 24 besides $\mathbf 0$ each line contains 4, so there are 6 lines.
:::

## History notes

**Points of any nature.** The picture with the seven dots is called the Fano plane. Gino Fano worked in 1892 on geometries with only finitely many points. He began his paper with the words that he assumed "an arbitrary collection of entities of an arbitrary nature", which he would call points for brevity, although this had nothing to do with their nature. In such a geometry a point may be a dot, a cord or a sign on a card. Later Felix Klein offered him a position in Göttingen, and Fano declined it.

**Fifteen young ladies.** In 1850 the clergyman Thomas Kirkman set a problem in the "Lady's and Gentleman's Diary". Fifteen young ladies walk out three abreast on seven days, and no two are to walk side by side more than once. The space $\mathbb F_2^4$ of the second question helps: it has 15 points besides $\mathbf 0$, and each of its 35 planes is a row of three. One only has to divide the 35 rows among 7 days, five for each day, and this can be done.

*Source: J. J. O'Connor and E. F. Robertson, "Gino Fano" and "Thomas Penyngton Kirkman", MacTutor, University of St Andrews.*
