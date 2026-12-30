---
title: The Chairs That Form a Club
form: 2
quote: "We need one member who does nothing at all. I have already spoken to the cat."
by: "Oliver, founder of the club"
---

A club needs a rule, a name and somebody who counts the money. Oliver had the name, and there was no money. For the rule he went to Karrdom, who once was the doorkeeper of a club for doorkeepers and still knew it by heart.

*First: when two members are multiplied, a member comes out. Second: one member changes nobody. Third: for each member there is one who undoes him.*

Oliver put up his club at the round table with twenty chairs. The chairs are the numbers $0$ to $19$, and one multiplies and goes round, as at all tables of the tower. Euclid the cat lay on chair $1$ and slept. "Then we have the second rule," said Karrdom, for $1\cdot a=a$.

Oliver wanted five members, since the cake can be cut well into five, with one piece for the cat. How large may a club be? And has this to do with the salt that visits only half of the chairs?

## Who is let in

Chair $0$ asked first. It was turned away under the third rule, since from $0$ no way leads back. Chair $5$ was turned away too, for $5\cdot4=20$, and this is chair $0$. What has become $0$ is lost, because $0$ times any number stays $0$. Who can be undone at twenty is known from the coat stand: these are the units $1,3,7,9,11,13,17,19$.

All eight together are a club. If $a$ and $b$ can be undone, one undoes $a\cdot b$ by undoing first the one and then the other. So products stay inside. The number $1$ is there, and the inverse of a unit is a unit. A set with such a multiplication is called a **group**, if one thing more is true: brackets may be moved, $(ab)c=a(bc)$. With numbers it is always true.

![Figure 1. The table of twenty chairs. The eight units are let into the club, and the member on chair 1 changes nobody.](figs/01-en.svg)

But eight was too many for Oliver. He took $1$, $3$, $7$ and $9$ and calculated.

| times | 1 | 3 | 7 | 9 |
|---|---:|---:|---:|---:|
| 1 | 1 | 3 | 7 | 9 |
| 3 | 3 | 9 | 1 | 7 |
| 7 | 7 | 1 | 9 | 3 |
| 9 | 9 | 7 | 3 | 1 |

Nobody comes out who is not in. A club inside a club is called a **subgroup**. In each row of the table each member stands exactly once, because two equal products $ab=ac$ would become $b=c$ as soon as one undoes $a$.

## The fifth member

As the fifth member Oliver invited $11$.

![Figure 2. The table of the club of five. The marked products are guests who have not been invited.](figs/02-en.svg)

At $3\cdot11=33$ there stood $13$ at the door, at $7\cdot11$ it was $17$, and at $9\cdot11$ it was $19$. By the first rule they had to come in, and that made eight again. He sent $11$ away and tried $1,9,11,19$. That was a club, but of four. He tried $1$ and $9$, a club of two. He tried five, six and seven in all ways that came into his mind, and each of these clubs fell apart or grew.

Alice pushed the chairs of the club $1,3,7,9$ into a row. Then she multiplied the row by the uninvited $11$ and put what came out in a second row: $11,13,17,19$.

![Figure 3. The eight units of twenty in rows. Left: the club of four and one more row. Right: the club of two and three more rows.](figs/03-en.svg)

The rows have the same length, because one can undo $11$, so different members stay different. And the two rows have nobody in common. If $11\cdot a$ were a member $b$ of the club, then $11$ would be $b$ times the inverse of $a$, and this is in the club. But $11$ was a stranger.

If somebody $c$ were left over, he would begin a third row in the same way. This row has nobody in common with the second one either. If $c\cdot a$ were $11\cdot b$, then $c$ would be $11$ times $b$ and the inverse of $a$. So $c$ would stand in the second row already.

One goes on until everybody stands in a row. So the large club is cut into rows, each as long as the small club. The rows are called **cosets**. The number of members of a subgroup divides the number of members of the group. This is **Lagrange's theorem** on groups, by the same man who had the last word about Domgrun's plates. Eight has the divisors $1,2,4,8$, and $5$ is not one of them.

::: {.verse}
**The Fifth Member**

| They were a club of four, all told,
|     And let eleven through.
| He brought three others from the cold,
|     And what was one to do?
|
| For five, for six they set the chairs,
|     For seven, just in case.
| But eight are cut in equal shares,
|     And five can have no place.
:::

## Back to the salt

Now for the table with ninety-seven chairs. There all numbers from $1$ to $96$ are units. The chairs of the salt are the powers of $3$. They form a club: a power times a power is a power, and $3^0$ is $1$. The third rule holds too. On Oliver's list the salt is at chair $1$ again on evening $48$. So the chair of evening $10$ is undone by the chair of evening $38$, since $3^{10}\cdot3^{38}=3^{48}$, and with the other evenings it is the same. The club has $48$ members, and $48$ divides $96$. The other row begins with chair $5$, which waits.

"But why not all ninety-six?" asked Oliver. He looked at his forty sheets, on which he had also tried other starts, and said: "Ten times ten is three."

He was right, for $100=97+3$. Each $3$ may be replaced by two tens, and so $3^{48}\equiv10^{96}\pmod{97}$. By Fermat's little theorem this is $1$. The salt must be home after $48$ evenings, because the $3$ of its step is a square.

Could it be home sooner, without anybody having seen it? Let $k$ be the first evening after evening $0$ on which it is home. Then it is home every $k$ evenings and on no others. It is home on evening $48$, so $k$ divides $48=2\cdot2\cdot2\cdot2\cdot3$. A smaller divisor lacks the $3$ or one of the twos. In the first case it divides $16$, in the second it divides $24$. So two evenings are enough. On evening $16$ the salt is at chair $61$, as Domgrun found with her weights. On evening $24$ it is $8$ evenings further, at $61\cdot62=3782=38\cdot97+96$, and this is chair $96$. It is not home on either of them, so $k$ is $48$.

Euler's theorem from the coat stand has here its second reason. The powers of a unit $a$ form a club with $k$ members, where $k$ is the first exponent with $a^k\equiv1$, the **order** of $a$. The number of members divides $\varphi(n)$, so $a^{\varphi(n)}$ is a power of $a^k$ and is $1$.

## Karrdom shuffles

Karrdom had brought cards to the club evening, $52$ of them. He has only one way to shuffle, and he does it without a fault: he cuts the pack into two halves of $26$ and lets the cards fall in turn, left, right, left, right, with the top card on top again.

Number the places $0$ to $51$ from the top. The card on place $k$ comes to place $2k$. When that is too large, take off $51$. So shuffling is multiplication by $2$ at $51$, and only the first card and the last one stay where they are.

![Figure 4. The way of the card on place 1 through Karrdom's shuffles. After eight shuffles it is back, and so is each other card.](figs/04-en.svg)

The card on place $1$ goes to $2,4,8,16,32$, then to $64-51=13$, to $26$, and to $52-51=1$. After eight shuffles each card has been multiplied by $2^8=256=5\cdot51+1$, and the pack lies as it lay before. There are $32$ units at $51$, and $8$ divides $32$. Karrdom had shuffled eight times, as always, to be thorough. Now he learned why the professor always got the same good cards.

## Two clubs of four

Oliver looked at his notes of the evening. He had found two clubs of four at the table with twenty chairs, $1,9,11,19$ and $1,3,7,9$. "It does not matter which one I take," he said. "They are the same club under other names." Is that so?

![Figure 5. Two clubs of four at twenty chairs. The product 1 is orange. On the left everybody undoes himself. On the right only 1 and 9 do.](figs/05-en.svg)

| Members | Who undoes himself | Longest round |
|---|---|---|
| 1, 9, 11, 19 | all four | 2 |
| 1, 3, 7, 9 | 1 and 9 | 4: 1, 3, 9, 7 |

In the first club $9\cdot9=81$, $11\cdot11=121$ and $19\cdot19=361$ are all on chair $1$. Nobody gets further than two steps. In the second the $3$ goes round all the members: $1,3,9,27\equiv7$, and home. Renaming cannot change how long somebody is on the way. So these are two different clubs, and the number of members does not tell everything about a club.

Sometimes renaming does turn one club into another. At the table with twelve chairs the units are $1,5,7,11$. In the club $1,9,11,19$ let $9$ have the new name $5$, let $11$ be called $7$, and $19$ be called $11$. At twenty chairs $9\cdot11=99$ is $19$, and at twelve $5\cdot7=35$ is $11$. All other products agree as well. Two such clubs are called **isomorphic**.

## The road so far

![Figure 6. From Oliver's club to two clubs of four.](figs/06-en.svg)

At midnight they left the hall, in pairs, each with the one who undoes him, $3$ with $7$ and $13$ with $17$. The numbers $1$, $9$, $11$ and $19$ went alone. In the end Oliver had a club of eight. The cake was cut into eight pieces, and the member on chair $1$ had to be woken for his.

::: {.verse}
**The Member on Chair One**

| Whoever multiplies a guest
|     Will change him, that is that.
| But one there is who lies at rest
|     And changes none: the cat.
|
| And who would know the way back home
|     If nobody were there?
| However far the others roam,
|     They end beside that chair.
:::

Domgrun said that all this was very well on chairs. In her kitchen there are cups, strings and a clock without hands, and nobody there has learned any theorem. Will they do as the chairs do?

## The mathematical secret

> **Group.** A set with a product $ab$ of any two of its elements is a group if $(ab)c=a(bc)$, if there is an element $e$ with $ea=ae=a$ for all $a$, and if each $a$ has an inverse $a^{-1}$ with $aa^{-1}=a^{-1}a=e$. It is abelian if always $ab=ba$. The word comes from the mathematician Niels Abel, and not from the professor in this book.
>
> **The units.** The units modulo $n$ form an abelian group $(\mathbb Z/n\mathbb Z)^\times$ with $\varphi(n)$ elements.
>
> **Lagrange's theorem.** Let $H$ be a subgroup of a finite group $G$. The cosets $gH$ have the same size and split $G$ without overlap. So the size of $H$ divides the size of $G$.
>
> **Order.** The order of $a$ is the smallest $k\ge1$ with $a^k=e$. It divides the size of $G$. For the units this gives Euler's theorem $a^{\varphi(n)}\equiv1\pmod n$.
>
> **Two dials.** If $\gcd(m,n)=1$, the group $(\mathbb Z/mn\mathbb Z)^\times$ is isomorphic to the group of pairs $(\mathbb Z/m\mathbb Z)^\times\times(\mathbb Z/n\mathbb Z)^\times$.
>
> **The product of all.** In a finite abelian group the product of all elements is the product of those with $g^2=e$. At a prime $p$ these are $1$ and $-1$, and this is Wilson's theorem.

How to read the signs: $\mathbb Z/n\mathbb Z$ stands for the classes modulo $n$, and the small cross above says "the units of it". $gH$ is the row that begins with $g$, all products $gh$ with $h$ in $H$. The cross between two groups means pairs, one from each, multiplied place by place.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Group | The three rules of the club | Say once what is true for all tables |
| Subgroup | The club of four at twenty | Find small worlds in a large one |
| Coset | The second row of chairs | See why sizes divide |
| Order of $a$ | Karrdom's eight shuffles | Know when all is as before |
| Isomorphic | The clubs at twenty and at twelve | Learn from one club about another |

## Think about it

1. Which clubs are there among the units at nine chairs? What sizes can you exclude before you calculate?
2. With eight cards, after how many of Karrdom's shuffles is the pack as before?
3. The units at five chairs are $1,2,3,4$. Is this club isomorphic to $1,9,11,19$ or to $1,3,7,9$ at twenty chairs?

::: {.answers}
**Answers.** 1. The units are $1,2,4,5,7,8$, six of them. Only the sizes $1,2,3,6$ are possible. The clubs are $\{1\}$, $\{1,8\}$, $\{1,4,7\}$ and all six. 2. Now it is multiplication by $2$ at $7$. The powers are $2,4,8\equiv1$, so three shuffles are enough. 3. To $1,3,7,9$. The powers of $2$ are $1,2,4,3$, so one member goes round all four, as $3$ does there. In $1,9,11,19$ no member does that.
:::

## History notes

**Eighteen hours of rows.** In change ringing, each bell of a tower sounds once in each row, and the next row is a new order of the bells. With eight bells there are $8!=40{,}320$ orders. On 27 July 1963 ringers at the Loughborough Bell Foundry began to ring them all, at eight minutes to seven in the morning. They were done at ten to one that night, after $17$ hours and $58$ minutes. Ringers learn a sequence by its blocks, which are all made alike. In an example with four bells that the authors show, the blocks are the cosets of a small club. Such sequences were rung in the early 17th century, long before there was the word "group".

*Source: Burkard Polster and Marty Ross, "Ringing the changes", Plus Magazine.*

**Euler had the rows.** In 1761 Euler studied the remainders that the powers of a number leave. He gave an example of a club split into rows, as Alice split her chairs, and he proved a special case of the theorem about sizes. He had no name for the thing. Évariste Galois wrote *groupe* in 1830, in a paper that was printed only in 1846. Arthur Cayley defined a group as such in 1854, and with it he printed a table of products like Oliver's.

*Sources: J. J. O'Connor and E. F. Robertson, "The development of group theory", MacTutor History of Mathematics Archive; Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (G)".*
