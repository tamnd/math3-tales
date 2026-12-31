---
title: Sweets, and Matchsticks between Them
form: 2
quote: "Nobody had ever asked me where I wished to go. I said: to the middle one."
by: "The fourth sweet, about its talk with a very thorough boy"
---

Fendrisk had laid the seven sweets on the table in a row, because he lays everything in a row, and he asked Oliver to find out in how many ways three children can share them. The three children stood on the other side of the table. They were the ones who carry the flags up the stairs of the tower, and they were called the big one, the middle one and the small one. They did not think that a calculation was needed.

The sweets were all alike. They were wrapped in the same yellow paper, and nobody could tell one from another. This decides what is to be counted. If the big child gets three sweets and the other two children get two each, then it is all the same which three they are. A **sharing** says how many sweets each child gets, and nothing else. We write it as three numbers in the order big, middle, small, for example $(3,2,2)$. The sharing $(2,3,2)$ is a different one, for the children are not alike, as the middle child would tell you at once.

![Figure 1. The sharing (3, 2, 2). Only the numbers on the plates count.](figs/01-en.svg)

## Oliver asks the sweets

Oliver began with the first sweet. He bent down to it and asked politely to whom it wished to go. It had three possible answers: the big one, the middle one or the small one. The second sweet had three as well, and so on up to the seventh. The product rule of Chapter 1 gives

$$3\cdot3\cdot3\cdot3\cdot3\cdot3\cdot3=3^7=2187$$

lists of answers. If the seven sweets were all different, this would be the number of ways to share them. Here far too many are counted, because Oliver knows which sweet has said what, and the children only see how many they get.

But he had learnt something in Section 2.2. If one has counted too much, one divides by the number of orders. Seven sweets have $7!=5040$ orders, and so he divided:

$$\frac{2187}{5040}=0.43\ldots$$

There was less than half a way to share the sweets. Fendrisk looked at the number for a while. He believes in calculated results, so he told the children that it could not be done, and he pulled the bag to his side of the table.

The rule of Section 2.2 had a condition: each thing must have been counted equally often. So let us see how often the sharings were counted.

| Sharing | What the lists of answers have to choose | Lists of answers |
|---|---|---|
| $(7,0,0)$ | nothing, all seven sweets say "the big one" | 1 |
| $(6,1,0)$ | which sweet goes to the middle child | 7 |
| $(5,1,1)$ | one sweet for the middle child, then one for the small child | $7\cdot6=42$ |
| $(3,2,2)$ | three of seven for the big child, then two of the other four for the middle child | $\binom73\binom42=35\cdot6=210$ |

![Figure 2. Four sharings and the piles of answers that belong to them. The piles are not equal.](figs/02-en.svg)

One pile has a single list, and another has 210. There is no number by which one could divide all of them. The recipe "count with the order and divide" fails here at its second step, and no other divisor would save it.

## Oliver empties his pockets

He turned out his pockets to look for a better idea, and found a string, a button and two matchsticks. He laid the two matchsticks between the sweets in the row, and then he became quiet.

What lies before the first matchstick is for the big child. What lies between the two is for the middle child, and what lies behind the second one is for the small child.

![Figure 3. Three sharings as rows of seven sweets and two matchsticks. If the matchsticks lie side by side, the middle child gets nothing.](figs/03-en.svg)

Every sharing gives one such row, and every row gives one sharing: one only has to count the sweets before, between and behind the matchsticks. Such a relation, in which each thing on one side has exactly one partner on the other side, is called a **bijection**. It lets us count the rows instead of the sharings.

Two sweets and three children make a case that is small enough to be drawn completely. The rows have $2+2=4$ places, and the two matchsticks take two of them. That can be done in $\binom42=6$ ways.

![Figure 4. All sharings of two sweets among three children, each with its row.](figs/04-en.svg)

With seven sweets the rows have $7+2=9$ places. A row is known as soon as one knows on which two places the matchsticks lie, so there are

$$\binom92=\frac{9\cdot8}{2\cdot1}=36$$

sharings. Nobody has to divide unequal piles any more, for in the row the places are different from one another even though the sweets are not.

::: {.verse}
**Two Matchsticks**

| Seven sweets lie in a line.
| Lay two matches: that makes nine.
| What comes first is for the tall,
| What is last is for the small.
| What lies in between is due
| To the child between the two.
:::

Alice tested the number. She laid out all the sharings in the form of a triangle. If the big child gets seven, there is 1 sharing. With six, there are 2, because the one sweet that is left goes to the middle child or to the small one. With five, there are 3, and so on down to 8. The sum is $1+2+3+4+5+6+7+8=36$.

![Figure 5. All 36 sharings. In each row the big child gets the same number. Three digits stand for big, middle and small.](figs/05-en.svg)

The same reason works for $k$ sweets and $n$ children. One needs one matchstick fewer than there are children, so $n-1$. The row has $k+n-1$ places, and one chooses the places of the matchsticks or those of the sweets. As with the rowers and those who stay, both give the same number:

$$\binom{n+k-1}{n-1}=\binom{n+k-1}{k}$$

Buying buns is a question of the same sort. A bakery has four kinds, and somebody buys six buns. Six times the name of a kind is said. A kind may be named again, and the order does not matter. Such a choice is called a **combination with repetition** of $k$ things out of $n$: one takes $k$ times one of $n$ kinds, and only the number of each kind counts. Here $n=4$ and $k=6$. In a set each thing is there once. In the bag a kind may be there several times, and a collection of this sort is called a **multiset**.

With the sweets, the children play the part of the kinds. Seven times one says the name of a child, so $n=3$ and $k=7$. And whoever looks for all whole numbers $x,y,z$ from $0$ on with $x+y+z=7$ is sharing sweets, too.

## The children have wishes

By now the children had begun to make conditions, and each of them was reasonable.

The first condition: nobody shall go without. So one first gives one sweet to each child. Four are left, and they can be shared as one likes. That gives $\binom{4+2}2=\binom62=15$ sharings. One can see this in the row as well. Between seven sweets there are six gaps, and the two matchsticks must lie in two different gaps, for otherwise somebody would get nothing. That is again $\binom62$. In general there are $\binom{k-1}{n-1}$ ways to give each of $n$ children at least one of $k$ sweets.

The second condition came from the big child, who wanted at least three. The same trick helps. One gives this child three sweets first and shares the other four. Again there are 15.

The third condition was that the small child must get at most two, because of a loose tooth. One cannot give an upper limit away first. But one can count the bad sharings, in which the small child gets three or more. There are 15 of them, just as many as with the big child, and the good ones are the rest: $36-15=21$. If several children have an upper limit at the same time, some sharings are bad in two ways, and one has to take more care. That is the subject of Chapter 5.

| Condition | What one does | Sharings |
|---|---|---|
| none | choose 2 of 9 places | 36 |
| at least one for each | give 3 sweets first, share 4 | 15 |
| at least three for the big child | give 3 sweets first, share 4 | 15 |
| at most two for the small child | take away the 15 with three or more | 21 |

![Figure 6. The three conditions in the triangle of the 36 sharings. The orange dots are the sharings that are allowed.](figs/06-en.svg)

One warning belongs to the number 36. There are 36 sharings, but if each sweet were thrown blindly to one of the children, they would not all turn up equally often. All seven sweets go to the big child in 1 of the 2187 lists of answers, and the sharing $(3,2,2)$ comes in 210 of them. The unequal piles of Oliver tell how likely a sharing is when chance shares the sweets.

## The road so far

![Figure 7. From the questions to the sweets to a row with two matchsticks.](figs/07-en.svg)

There are 36 sharings, because each of them is a row of seven sweets and two matchsticks, and the matchsticks take two of nine places.

When Oliver looked up, the table was empty. In front of the big child lay three yellow papers, in front of the other two lay two each. Nobody had asked for the list of the other 35.

Fendrisk was still looking at the row that Oliver had drawn in the book. For him it showed no sweets at all but a rope with seven yellow flags and two black ones, and so he had 36 new signals. He opened the drawer to see what else was in there more than once. How many signals does a rope have if it carries not two kinds of flags but many, and several of each kind?

## The mathematical secret

> **Combinations with repetition.** One takes $k$ times one of $n$ kinds. A kind may come again, and the order does not count. The number of possible results is
>
> $$\binom{n+k-1}{k}=\binom{n+k-1}{n-1}$$
>
> It is also the number of ways to share $k$ like things among $n$ different people, and the number of solutions of $x_1+x_2+\cdots+x_n=k$ in whole numbers from $0$ on.
>
> If each of the $n$ people must get at least one thing, there are $\binom{k-1}{n-1}$ ways, for $k\ge n$.

*How to read the signs.* For the sweets, $k=7$ is the number of like things and $n=3$ is the number of children. $x_1$ is what the first child gets, $x_2$ what the second one gets, and so on. The upper number $n+k-1$ is the number of places in the row: $k$ for sweets and $n-1$ for matchsticks.

*Why it is true.* Each sharing belongs to exactly one row, and each row to exactly one sharing. A row is a choice of places. This way of counting is known by the name "stars and bars". One may not take $n^k$ and divide by $k!$, because the sharings are not all counted equally often in $n^k$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Bijection | Each sharing has its row, and each row its sharing | Counting one thing by counting another |
| Stars and bars | Seven sweets and two matchsticks on nine places | Sharing like things, buying several of each kind |
| Unequal piles | One list for (7, 0, 0), but 210 for (3, 2, 2) | To notice when dividing is not allowed |
| At least | Give it first, then share the rest | Lower limits |
| At most | All sharings without the bad ones | One upper limit |

## Think about it

1. Eleven sweets of the same kind are shared among three children, and each of them is to get at least two. In how many ways can this be done?
2. A bakery has four kinds of buns, and you buy six. How many different bags can you bring home?
3. Three dice that look alike are thrown at the same time, and one looks only at which numbers have come. How many results are there? Oliver says $\frac{216}6=36$, because there are $6^3=216$ throws. Where is his mistake?

::: {.answers}
**Answers.** 1. One gives two sweets to each child first, and that is six. Five are left, and they are shared freely: $\binom{5+2}2=\binom72=21$. 2. Six sweets for four children would be the same question. Three matchsticks and six buns make nine places, so there are $\binom93=\frac{9\cdot8\cdot7}{6}=84$ bags. 3. The results are combinations with repetition of 3 things out of 6, and there are $\binom{6+3-1}3=\binom83=56$. Oliver divides by $3!=6$ as if each result had been counted six times among the 216 throws. This is so for 1, 2, 3, but 1, 1, 2 is counted only three times, and 1, 1, 1 only once.
:::

## History notes

**A proof as a joke.** In 1900 Max Planck used the number of ways to share like portions of energy, and in 1914 the physicists Paul Ehrenfest and Heike Kamerlingh Onnes gave a very short proof for it. They wrote the portions and the walls between them as signs in a row and counted the rows. The philosopher Simon Saunders reports that Ehrenfest wrote to his colleague Lorentz that he would laugh at the proof "as at a joke", and that it had been "a lot of fun for us, and everyone who saw it". The proof is the one with the sweets and the matchsticks.

*Source: Simon Saunders, The concept "indistinguishable", 2020, arXiv 2007.14214.*

**Particles that are like sweets.** In 1924 Satyendranath Bose, a teacher of physics in Dhaka, sent a paper of four pages to Albert Einstein. "Respected Sir," he wrote, "I have ventured to send you the accompanying article for your perusal and opinion." Einstein translated it into German himself and had it printed. Bose had counted particles of light in a new way. Each particle is in one of several states, as each sweet is with one of the children. It only matters how many particles are in each state, and not which ones. Particles for which this count is right are called bosons today, after him.

*Source: MacTutor History of Mathematics Archive, University of St Andrews, biography of Satyendranath Bose.*
