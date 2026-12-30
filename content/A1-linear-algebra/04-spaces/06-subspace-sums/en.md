---
title: When Two Worlds Join
form: 2
quote: "We only went to the picnic and ate the eggs. At the border they tell me that I have emigrated."
by: "The envoy of East-and-West, after the first treaty"
---

The kingdom of East-and-West had no word for north, and it had never missed one.

It was one straight road. Its people were the arrows $(x,0)$, who could be added and stretched as much as they liked and never left the road. Across it lay the kingdom of North-and-South, with the arrows $(0,y)$, and there people thought that *left* was a kind of illness. The two kingdoms shared one village, the place $(0,0)$, where the roads crossed and both kings had a chair. One spring the kings decided to join their lands. In Professor Abel's atlas this fills several pages, because they needed two treaties.

## The first treaty

The first treaty was short. It said that whoever belonged to the one kingdom or to the other should now belong to the new one. In mathematics this is called the **union**, and it is written $U\cup W$, if $U$ and $W$ are the two kingdoms.

To celebrate, there was a picnic. An envoy from the east walked two steps east, an envoy from the north walked three steps north, and they put the two walks together, as is the custom among arrows.

$$(2,0)+(0,3)=(2,3)$$

They sat down at $(2,3)$ and unpacked the eggs. But $(2,3)$ was not on the one road and not on the other. It was abroad. All the guests of the picnic had left the country by adding, and at the border nobody would let them in again. The union is no subspace. It fails at the gate of the sums.

![Figure 1. Two roads and a picnic. The sum of an arrow of the one road and an arrow of the other lies on neither.](figs/01-en.svg)

It was not bad luck with the place. Take any two subspaces of which neither lies wholly inside the other. Then there is somebody $\mathbf u$ in $U$ who is not in $W$, and somebody $\mathbf w$ in $W$ who is not in $U$. Where does $\mathbf u+\mathbf w$ live? If it were in $U$, then $(\mathbf u+\mathbf w)-\mathbf u=\mathbf w$ would be in $U$ too, and it is not. For the same reason it is not in $W$. So the picnic is always abroad. A union of two subspaces is a subspace only if one of them had the other inside it from the beginning.

## The second treaty

The second treaty was written on the picnic cloth. It let in everybody who is a sum of one member of $U$ and one member of $W$. This set is called the **sum** of the two subspaces.

$$U+W=\{\mathbf u+\mathbf w:\ \mathbf u\in U,\ \mathbf w\in W\}$$

The colon is read "where". Now the gates are open. Two such sums can be added part by part, $(\mathbf u+\mathbf w)+(\mathbf u'+\mathbf w')=(\mathbf u+\mathbf u')+(\mathbf w+\mathbf w')$, and the first bracket is in $U$ and the second in $W$. Stretching works part by part as well, and the zero is $\mathbf 0+\mathbf 0$. The old kingdoms are inside, since $\mathbf u=\mathbf u+\mathbf 0$. And nobody has been let in without need, because a subspace that has both kingdoms in it must have all these sums in it. So $U+W$ is the smallest subspace with both in it. For the two roads it is the whole plane, with the meadows between them.

There is a third set, made of those who had belonged to both kingdoms already. This is the **intersection** $U\cap W$. It is always a subspace. The zero is in both. Two members of both have their sum in $U$ and also in $W$, and with multiples it is the same.

| | Who is in it | For the two roads | Subspace? |
|---|---|---|---|
| $U\cup W$ | who is in the one or in the other | the cross of the two roads | only if one lies inside the other |
| $U+W$ | who is a sum $\mathbf u+\mathbf w$ | the whole plane | always |
| $U\cap W$ | who is in both | the village $(0,0)$ | always |

![Figure 2. The union, the sum and the intersection of the two roads.](figs/02-en.svg)

The intersection need not be so small. Look at the corner of a room. The floor is the subspace of all $(x,y,0)$ and the back wall is the subspace of all $(x,0,z)$, if both go on for ever and nobody minds the furniture. They meet along the skirting board, which is the line of all $(x,0,0)$. Being on the floor is one equation, $z=0$. Being on the wall is another one, $y=0$. To be in the intersection means to satisfy both at once. So each system of equations with zeros on the right side is an intersection, with one subspace for each equation. The two cameras of the last tale were such a case too. What both of them lost was the intersection of their null spaces, and only the zero was in it. The sum of floor and wall, on the other hand, is all of space, since $(x,y,z)=(x,y,0)+(0,0,z)$.

![Figure 3. Floor and wall meet along the skirting board. Together they give the whole room.](figs/03-en.svg)

## The postman

A country needs addresses. The new postman wrote down for each inhabitant how one gets to him, first a member of $U$, then a member of $W$. For $(4,3)$ he wrote $(4,0)+(0,3)$, and there was no other way to write it. He was content. Then he was sent to deliver letters in the room.

The gentleman at $(1,2,3)$ had two addresses. One can go over the floor to $(1,2,0)$ and add $(0,0,3)$ from the wall. One can also go over the floor to $(0,2,0)$ only, and add $(1,0,3)$ from the wall. The step $(1,0,0)$ runs along the skirting board, so it belongs to the floor and to the wall, and it can be written on either half of the envelope.

![Figure 4. Two addresses for one place. The dashed step (1, 0, 0) along the skirting board is counted with the floor in the first way and with the wall in the second.](figs/04-en.svg)

::: {.verse}
**The Postman's Song**

| A gentleman lives at the one, two, three
|     In a room with a wall and a floor.
| I went on the carpet one right and two out
|     And climbed up three to his door.
|
| My brother went two on the carpet alone
|     And the rest of the way by the wall.
| We both had the proper address in our bag,
|     And we met on the mat in the hall.
:::

The whole trouble comes from what is shared. If a vector $\mathbf c$ is common to both subspaces, one can always move it from one half to the other, $\mathbf u+\mathbf w=(\mathbf u+\mathbf c)+(\mathbf w-\mathbf c)$. And there is no other trouble. Suppose that somebody has two addresses, $\mathbf u+\mathbf w=\mathbf u'+\mathbf w'$. Then $\mathbf u-\mathbf u'=\mathbf w'-\mathbf w$. The left side is in $U$ and the right side is in $W$, so this one vector is in both. If the two share only $\mathbf 0$, then $\mathbf u=\mathbf u'$ and $\mathbf w=\mathbf w'$, and the two addresses were one.

A sum in which each member has only one address is called a **direct sum**, and one writes $U\oplus W$, with a ring round the plus. (In the first tale the ringed plus was a strange way to add two glasses. Here it stands between two subspaces and has nothing to do with glasses.) For two subspaces it means that they share only the zero.

It does not mean that they meet at a right angle. Let one street go along $(1,0)$ and another one lean along $(1,1)$. To get to $(x,y)$, only the leaning street goes up, so one needs $y$ times $(1,1)$, and then $x-y$ times $(1,0)$. That is one address, for instance $(3,1)=2\,(1,0)+1\,(1,1)$.

![Figure 5. Streets that lean. Each place still has exactly one address.](figs/05-en.svg)

With three streets one must take more care. The streets along $(1,0)$, $(0,1)$ and $(1,1)$ share only the zero, whichever two of them one takes. But $(1,1)$ is a walk on the third street, and it is also $(1,0)+(0,1)$, a walk on the two others. It has two addresses. For three subspaces it is not enough to compare them in pairs. Each of them may share only $\mathbf 0$ with the *sum of the others*.

## Two loudspeakers

A pair of loudspeakers is a plane too. At each moment the left one gets a number $l$ and the right one a number $r$. There is a kingdom in this plane where both get the same, $(s,s)$, and another where they get opposite numbers, $(d,-d)$. They share only $(0,0)$. A pair in both would be $(s,s)$ and also $(d,-d)$, so $d$ and $-d$ would be the same number, and that is only so for $0$. And together they give all pairs, with

$$s=\frac{l+r}{2},\qquad d=\frac{l-r}{2}.$$

So $(5,1)=(3,3)+(2,-2)$, and in no other way. The first part is what an old radio with one loudspeaker needs. The second part says how left and right differ. If one is sure of the splitting, one can send the two parts, work on each alone, and put them together at the end without losing anything.

![Figure 6. A pair of numbers for two loudspeakers, split into a part that is the same and a part that is opposite.](figs/06-en.svg)

| Two subspaces | What they share | Their sum | Addresses |
|---|---|---|---|
| the two roads | $(0,0)$ | the plane | one |
| floor and wall | the line of all $(x,0,0)$ | the whole space | infinitely many |
| the street and the leaning street | $(0,0)$ | the plane | one |
| same and opposite | $(0,0)$ | all pairs $(l,r)$ | one |

## The road so far

![Figure 7. From two roads to one address.](figs/07-en.svg)

The kings signed the second treaty, and the country has lasted. When the postman is asked today what a good treaty is, he says that everybody who can be reached must belong, and that a letter should go to him in one way only.

At the last house of his round there is a box with four switches in the hall. Each switch is on or off, and there is nothing between. He thought of adding two settings of the box, as he adds two walks. But how should one stretch a setting by one half, or by $\sqrt2$? Must the numbers for stretching be the real numbers at all?

## The mathematical secret

> **Definition.** Let $U$ and $W$ be subspaces of a vector space $V$. Their **sum** is $U+W=\{\mathbf u+\mathbf w:\ \mathbf u\in U,\ \mathbf w\in W\}$, and their **intersection** $U\cap W$ is the set of all vectors that lie in both. The sum is **direct**, written $U\oplus W$, if each of its vectors can be written as $\mathbf u+\mathbf w$ in one way only.
>
> **Theorem.** $U\cap W$ and $U+W$ are subspaces of $V$. Each subspace that has $U$ and $W$ in it has $U+W$ in it. The union $U\cup W$ is a subspace exactly when one of the two lies inside the other.
>
> **Theorem.** The sum $U+W$ is direct exactly when $U\cap W=\{\mathbf 0\}$.

How to read the signs: $\cup$ is a bowl that takes in both, and $\cap$ keeps only what is common. $U\oplus W$ is the same set as $U+W$, and the ring is a promise about the addresses.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Union | A picnic abroad, at $(2,3)$ | See that joining two sets is not enough |
| Sum | The second treaty, with the meadows | Find the smallest subspace with both in it |
| Intersection | The skirting board | Satisfy several equations at once |
| Direct sum | One letter, one way | Split a vector and be sure of the parts |
| Three streets | $(1,1)$ by itself, or as $(1,0)+(0,1)$ | Compare each part with the sum of the others |
| Same and opposite | Two loudspeakers | Treat what is common and what differs apart |

## Think about it

1. In space, let $U$ be all vectors with $x+y+z=0$ and $W$ all vectors with $x=y$. What is $U\cap W$?
2. The diagonal of a $2\times2$ matrix runs from the upper left corner to the lower right one. The symmetric matrices have the same number in the two other corners. The skew ones have opposite numbers there, and zeros on the diagonal. Split $\begin{pmatrix}1&4\\2&3\end{pmatrix}$ into a symmetric and a skew part. Is there a second way?
3. Is $U+U$ twice as big as $U$?

::: {.answers}
**Answers.** 1. $x=y$ and $z=-2x$, so it is the line of all $t(1,1,-2)$. In space, two planes through zero always share at least a line. 2. $\begin{pmatrix}1&3\\3&3\end{pmatrix}+\begin{pmatrix}0&1\\-1&0\end{pmatrix}$. It is the splitting of the loudspeakers, with $4$ and $2$ for left and right. There is no second way, because a matrix that is symmetric and skew is zero. 3. No, $U+U=U$. The sum of two members of $U$ is in $U$ already.
:::

## History notes

**Half the sum and half the difference.** In December 1931 Alan Blumlein applied for a British patent on sending, recording and playing sound with a sense of direction, and it was published in June 1933. One of the circuits in it takes the currents of two microphones. In the one branch it gives half the sum of the two inputs, and in the other branch half the difference. These are the $s$ and the $d$ of Figure 6. The patent also describes how two such channels can be cut in one groove of a record. The needle then moves up and down for the one and from side to side for the other, and these two directions are again two lines that share only the zero.

*Source: British patent 394,325, "Improvements in and relating to sound-transmission, sound-recording and sound-reproducing systems", applied for on 14 December 1931, on Google Patents.*
