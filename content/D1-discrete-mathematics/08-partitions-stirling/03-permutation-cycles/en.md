---
title: Round Dances on the Pier
form: 2
quote: "I never dance. I lie in the middle, and then all of them dance round me."
by: "Euclid, a cat with experience of piers"
---

The dance of the ferry people has one rule. When the music starts, everybody takes one left hand with the right hand, any left hand that is still free, and holds it until the music stops. Nobody plans anything, and half a minute later there were rings on the pier. The baker held the postwoman, she held the gardener, and the gardener held the baker. The tailor and Alice held each other, and so did the clockmaker and Oliver. The piano teacher had found no free left hand but her own. She had taken that one, and she looked content with her partner.

Oliver would have liked to lead the dance. So in the next pause he asked the ring of the baker to keep hold of the hands a little longer, and walked along them to find out who was at the front. He began at the baker, passed the postwoman and the gardener, and came to a baker. He went on, and there was a postwoman again. After the seventh baker he had to sit down.

Do such hands always close into rings? And in how many ways can the dance fall out?

## Why nobody is left over

The dancers have numbers on their life jackets. The baker has $1$, the tailor $2$, the gardener $3$, the postwoman $4$, the clockmaker $5$ and the piano teacher $6$. Alice took $7$ and Oliver $8$. The dance is then a table.

| Dancer | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| holds the left hand of | 4 | 7 | 1 | 3 | 8 | 6 | 2 | 5 |

In the second row each number stands once, because each left hand is held once. It is a **permutation**, an order of the eight numbers.

![Figure 1. The dance as arrows. Each arrow goes from a dancer to the one whose left hand is held.](figs/01-en.svg)

Now walk from any dancer along the arrows. There are only eight people, so at some time you meet somebody for the second time. Who is the first to be met twice? Suppose it were somebody in the middle of your way. Then two arrows would end at this person: the one on which you came the first time, and the one on which you come now. But nobody has two left hands. So the first one whom you meet again is the one with whom you began, and the way is a ring. All people outside this ring hold each other in the same manner, and so the whole pier falls into rings.

All this rests on one thing: a left hand can be held by only one person. Suppose that everybody put a hand on somebody's shoulder instead. Two people can hold the same shoulder, and then a tail hangs on the ring.

![Figure 2. With left hands there are rings only. With shoulders, a walk can begin outside and never return to its start.](figs/02-en.svg)

In mathematics such a ring is called a **cycle** of the permutation. One writes down the dancers of a ring as one meets them, in brackets: our dance is $(1\;4\;3)(2\;7)(5\;8)(6)$. The last bracket closes the way back to its first number. So $(1\;4\;3)$, $(4\;3\;1)$ and $(3\;1\;4)$ are the same ring, and only the starting point is different. That is why Oliver found no front. But $(1\;3\;4)$ is another ring, because there the baker holds the gardener. The piano teacher is a ring of one. She is a **fixed point** of the permutation.

::: {.verse}
**Who Leads?**

| He followed hands to find the one
| Who walks in front and leads the rest.
| He soon was back where he'd begun,
| And not one dancer had confessed.
|
| He passed the baker once again,
| The postwoman, the gardener too.
| He asked for first, for last, and then
| The ring went round, as rings will do.
:::

## Fifteen, or more?

Alice still had $B_4=15$ from the last tale in her pocket. Four dancers, she thought, can be put into rings in as many ways as into boats. Then she counted hands. The first dancer can choose among $4$ left hands, the second among the $3$ that are left, the third among $2$, and the last takes the last one. That makes $4\cdot3\cdot2\cdot1=24$ dances. Where are the nine others?

| Sizes of the rings | Ways to group | Dances for each group | Dances |
|---|---:|---:|---:|
| 4 | 1 | 6 | 6 |
| 3 and 1 | 4 | 2 | 8 |
| 2 and 2 | 3 | 1 | 3 |
| 2, 1 and 1 | 6 | 1 | 6 |
| 1, 1, 1 and 1 | 1 | 1 | 1 |

The boats ask only who is there. A ring also asks who holds whom. Two dancers can do it in one way, for three there are two rings, and for four there are six: dancer $1$ holds one of three, this one holds one of the two that remain, and then there is no choice left. The same four people make six dances and one crossing.

![Figure 3. All six rings of four dancers.](figs/03-en.svg)

## A dancer comes late

How many dances of four people have exactly two rings? In the table these are $8+3=11$. Alice looked for the rule behind it and let the last dancer come late, as she had done with the boats.

The new dancer can step into a ring that is already dancing. She goes between a dancer and the one whom this dancer holds. If dancer $1$ held dancer $2$, now $1$ holds her, and she holds $2$. Walking along the arrows, one meets her directly after dancer $1$, so we say that she comes in **after** dancer $1$. There is one such place after each dancer, so with three dancers there are three places. Or she dances by herself and is a new ring.

![Figure 4. Three dancers in the rings (1 2)(3). The new one, number 4, can come in after dancer 1, 2 or 3. An arrow then goes from this dancer to her.](figs/04-en.svg)

Three dancers have $3$ dances with two rings and $2$ dances with one ring. So for four dancers and two rings there are $3\cdot3+2=11$. The number of permutations of $n$ things with exactly $k$ cycles is written $c(n,k)$ and called a **Stirling number of the first kind**. If the last dancer leaves and the gap is closed, one sees which dance she came into and where she stood, so none is missing and none counted twice. That gives

$$c(n,k)=(n-1)\cdot c(n-1,k)+c(n-1,k-1).$$

Compare it with the ferry. There, the new one chose among $k$ boats. Here she chooses among $n-1$ places, because it matters who holds her hand.

| Dancers | 1 ring | 2 rings | 3 rings | 4 rings | 5 rings | All dances |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| 2 | 1 | 1 | 0 | 0 | 0 | 2 |
| 3 | 2 | 3 | 1 | 0 | 0 | 6 |
| 4 | 6 | 11 | 6 | 1 | 0 | 24 |
| 5 | 24 | 50 | 35 | 10 | 1 | 120 |

![Figure 5. Where the 50 comes from: four times the 11, plus the 6 to the left of it.](figs/05-en.svg)

Each row adds up to $n!=1\cdot2\cdots n$, for that is the number of all permutations.

## Ribbons for the rings

A whole row of the table can be packed into one short product. The dancers do it with ribbons. On feast days each ring gets one, there are $x$ colours to choose from, and two rings may have the same colour. In how many ways can four people dance? Let them come one after the other. The first starts a ring and has $x$ choices. The second has $x$ colours for a new ring, or the $1$ place after the first, together $x+1$. The third has $x+2$, the fourth $x+3$. On the other hand, a dance with $k$ rings has $x^k$ choices of ribbons. So

$$x(x+1)(x+2)(x+3)=6x+11x^2+6x^3+x^4.$$

The row of four dancers stands on the right. With two colours it is $2\cdot3\cdot4\cdot5=120$ on the left and $12+44+48+16=120$ on the right. By the fact about polynomials that we took on trust in 8.1, the equation holds for all numbers $x$, also for negative ones. For three dancers it is $x(x+1)(x+2)=2x+3x^2+x^3$. Put $-x$ in the place of $x$. The left side becomes $-x(x-1)(x-2)$, and the right side $-2x+3x^2-x^3$. Now change all signs:

$$x(x-1)(x-2)=2x-3x^2+x^3.$$

So the numbers of the first kind, with plus and minus in turn, write a falling factorial as a sum of powers. In 8.1 the numbers of the second kind did the opposite.

## When is everybody at home?

At each beat of the drum all dancers move on to the place of the one whose hand they hold. After how many beats does everybody stand at the old place for the first time?

| Beats | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Baker stands at place | 4 | 3 | **1** | 4 | 3 | **1** |
| Tailor stands at place | 7 | **2** | 7 | **2** | 7 | **2** |

A ring of three is home after $3,6,9,\dots$ beats, a ring of two after $2,4,6,\dots$ The first number that suits all rings is $6$. It is the least common multiple of $3$, $2$, $2$ and $1$, the smallest number that can be divided by all of them.

Card players use this. Eight cards lie in a row. Divide the row into a left and a right half, and make a new row: one card from the left half, one from the right, and so on. The left half begins. This is a dance of eight cards.

| Place before | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Place after | 1 | 3 | 5 | 7 | 2 | 4 | 6 | 8 |

Its rings are $(1)(2\;3\;5)(4\;7\;6)(8)$, so after three such shuffles all cards lie as before. For $52$ cards a computer can write the table. It has two rings of one, a ring of two and six rings of eight. So eight perfect shuffles leave the pack as if nobody had touched it.

![Figure 6. Eight cards, shuffled three times in the perfect way. The orange card 2 goes round its ring and comes home.](figs/06-en.svg)

## The road so far

![Figure 7. From a free left hand to the pack of cards.](figs/07-en.svg)


::: {.verse}
**The Late Dancer**

| A dancer comes, the last tonight.
| Between each left hand and the right
| That holds it she may take her stand,
| One place for every captured hand.
|
| Or she can be a ring alone,
| One hand, the other, both her own.
| We add the two, and in the row
| Below it stands what we must know.
:::

Then the drum was silent, because a barge with crates came in, and the ferrywoman needed the pier. In her book she noted the dance as $3+2+2+1$. She did not write who had danced with whom. That made Oliver think of the crates, for they all look the same, and they too have to be put into rows. In how many ways can one stack eight crates, if only the lengths of the rows count?

## The mathematical secret

> **Cycles.** Each permutation of a finite set falls into cycles, and each element is in exactly one of them. The cycles are determined by the permutation. The order in which one writes them does not matter, and neither does the element at which one begins.
>
> **Stirling numbers of the first kind.** $c(n,k)$ is the number of permutations of $n$ elements with exactly $k$ cycles. $c(0,0)=1$, $c(n,0)=0$ for $n\ge1$, and for $n,k\ge1$
> $$c(n,k)=(n-1)\,c(n-1,k)+c(n-1,k-1).$$
>
> **Sums.** $c(n,1)+c(n,2)+\dots+c(n,n)=n!$, and
> $$x(x+1)\cdots(x+n-1)=c(n,1)\,x+c(n,2)\,x^2+\dots+c(n,n)\,x^n.$$
>
> **Return.** If one repeats a permutation, all elements are at home for the first time after as many steps as the least common multiple of the lengths of the cycles.

Read the rule aloud: the last element comes in after one of the $n-1$ others, or it is a cycle by itself. $c(0,0)=1$ stands for the pier without dancers. It is needed so that the first row comes out.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Cycle | Walk along the hands until you are back | See what a permutation does |
| Fixed point | The piano teacher holds her own hand | A ring of one is a ring too |
| $(1\;4\;3)=(4\;3\;1)$ | A ring has no front | Count each ring once |
| The rule for $c(n,k)$ | One place after each dancer, or a new ring | Make each row from the row above |
| Ribbons | $x$ colours for each ring | Go from products to powers |
| Least common multiple | The drum beats until all are home | Know when a shuffle is undone |

## Think about it

1. Six dancers hold hands like this: $1$ holds $3$, $2$ holds $5$, $3$ holds $6$, $4$ holds $4$, $5$ holds $2$, $6$ holds $1$. Write down the rings. After how many beats is everybody at home?
2. In how many ways can five people dance in one single ring? Find it without the table.
3. All arrows are turned round: whoever was held now holds the one who did it. What happens to the rings, and to the number of beats?

::: {.answers}
**Answers.** 1. $(1\;3\;6)(2\;5)(4)$, and everybody is at home after $6$ beats. 2. Dancer $1$ holds one of four, this one holds one of three, and so on: $4\cdot3\cdot2\cdot1=24$. That is $c(5,1)$. 3. The rings keep their people and run backwards, $(1\;4\;3)$ becomes $(1\;3\;4)$. The lengths stay the same, and so does the number of beats. A ring of two and a ring of one look as before.
:::

## History notes

**Letters round a circle.** In January 1815 the *Journal de l'École polytechnique* printed a long paper of Augustin-Louis Cauchy about permutations. In it he writes the old order above the new one, in two rows, as in the table of this tale. For the case in which each letter takes the place of the next, and the last the place of the first, he speaks of a circular substitution, and he draws the letters round a circle. "Substitution" was his word for what we call a permutation today.

*Source: "Cauchy on Permutations and the Origin of Group Theory", Ex Libris, nonagon.org.*

**Older than its name.** The numbers of the first kind bear the name of James Stirling, whose book appeared in 1730. They are older. In the British Museum, Donald Knuth found papers of the Englishman Thomas Harriot from about 1600 that were never printed. The numbers for up to seven things are in them. One does not need dances to meet them: they appear by themselves when products such as $x(x+1)(x+2)$ are multiplied out.

*Source: Donald E. Knuth, "Two notes on notation", American Mathematical Monthly 99, 1992, arXiv:math/9205211.*
