---
title: How Many Teams?
form: 2
quote: "We are seven acrobats in the pyramid, and eleven on the bill."
by: "The top man of the pyramid"
---

In the year of the acrobats the house paid some people twice. They had signed as a pyramid, and then as the lower half of the same pyramid, and the cashier did not see it until the coins were gone. Since that day she reads each list of teams with a ruler in her hand.

This time there are four who want to play: Alice, Oliver, Professor Abel and the cashier herself, because a fourth was missing. The house pays one coin for each team in her book. She reads out what may stand there:

- A team is made of one or more of the four people. Two teams may share members, and one person may play in as many teams as he likes.
- But no team in the book may lie inside another one. If Alice and Oliver are a team, then Alice alone is no team, and neither are Alice, Oliver and the professor together.

She writes only the first letters: A, O, P and C. There are $15$ possible teams, four with one person, six with two, four with three, and one with all.

![Figure 1. The fifteen teams. A line leads from a team to each team that has one person more. Whatever can be reached upwards along lines contains the lower team. The six pairs are blue.](figs/01-en.svg)

Four people who like coins want as many teams as possible. Write the fifteen teams on slips of paper, choose some, and take away whatever lies inside another. How many can stay?

## All pairs, and then

Teams of equal size never lie inside each other, unless they are the same. So all six pairs may stand in the book, and that makes six coins. The teams of three give only four, and so do the single people.

Can one do better with mixed sizes? Oliver began with the six pairs and wanted to put in the team AOP. Then AO, AP and OP had to go, for they lie inside it. One team came in and three went out, and four were left. He put in a second team of three, and the book had three teams. With a third one it stayed at three, and with all four it came back to four. So mixing always loses, said Oliver, and six is the largest number.

It is the largest number, as we shall see. But what has he looked at? He has tried books that come from the six pairs by putting in teams of three. Books with single people he has not tried, nor books that began in another way. With $15$ teams there are $2^{15}=32{,}768$ ways to choose some of them. Nobody wants to look at all these, and with five people there would be more than two thousand millions.

One could count, but count what? The teams have different sizes, and it is not clear what a team of three should weigh against a pair.

## They stand in a queue

The cashier found a scale in her daily work. She pays out to a queue. Go along a queue from its front: the first person, the first two, the first three. This group grows by one person at a time, and so it meets only teams that lie one inside the other. Just such teams may not be in the book together. And there are $24$ orders in which the four can stand.

Take any queue, and look at its front end. Let us say that a team **stands in front** if its members hold the first places, in any order among themselves. In the queue O, A, C, P the team O stands in front. So does AO, for these two hold the first two places. So do AOC and all four. The pair AC does not, for Oliver is there before Alice.

![Figure 2. The queue O, A, C, P. Four teams stand in front of it, and each lies inside the next longer one.](figs/02-en.svg)

Now look at these four teams. Each of them lies inside the next. It must be so in every queue: of two teams that stand in front, the one with fewer members holds the first places, and the other holds the same places and some more. So if two teams stand in front of the same queue, one lies inside the other.

The cashier put down the ruler. In her book no team lies inside another. So no queue has two teams of her book in front. Each team of the book has queues of its own, which no other team of the book can take.

## What a team costs

So there is a store of $24$ queues, and each team takes some out of it. How many does a team take?

![Figure 3. The queues in which the pair AO stands in front, then those for Alice alone, and those for the team AOP. There are four, six and six.](figs/03-en.svg)

For the pair AO there are two ways to hold the first two places, AO and OA. The other two people stand behind them, also in two ways. That makes $2\cdot2=4$ queues. Alice alone holds the first place in one way, and the three behind her can stand in $3\cdot2\cdot1=6$ ways. A team of three holds the first three places in six ways, and one person is left for the end. All four together hold every queue.

| Members of the team | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Orders in front | 1 | 2 | 6 | 24 |
| Orders behind | 6 | 2 | 1 | 1 |
| Queues that the team takes | 6 | 4 | 6 | 24 |

It was the professor who remarked that a team now has a price. The pair is the cheapest team, and it costs four queues. There are $24$ queues, and none is sold twice. So the book has at most $\frac{24}4=6$ teams, whatever their sizes may be. The bound has been found, and the six pairs reach it.

It says even more. With six teams everything is spent, so each of them must be of the cheapest sort. The six pairs are the only book with six teams.

::: {.verse}
**The Bill of the Acrobats**

| For seven men who stand in air
|     Upon each other's knees.
| For three, who were already there
|     And hold up all of these.
|
| For one on top, who is the last
|     And was in all before.
| Please count the coins, and count them fast,
|     Or we shall be one more.
:::

## The sheet once more

The cashier wanted to see it with strokes. She makes one row for each thing of the first sort and one column for each of the second. Here the rows are the teams of a book and the columns are the $24$ queues. A stroke says: this team stands in front of this queue.

![Figure 4. The sheet of the six pairs. Above each column stands its queue, read downwards, with the front at the top. Each row has four strokes, and each of the 24 columns has one. Nothing is left over.](figs/04-en.svg)

Across stand the prices. Downwards no column may have more than one stroke. This is the whole rule of the book, in the language of the sheet. Alice then drew a book with mixed sizes: herself alone, and the three pairs that can be made without her.

![Figure 5. The sheet of the mixed book A, OP, OC, PC. It uses 18 queues. Six columns are empty, the queues that begin with O, P or C and then have Alice, and still no further team fits.](figs/05-en.svg)

This book uses $6+4+4+4=18$ queues, and six are left over. They would pay for one more pair. But no team can be added. A team with Alice in it contains A, and each team without her lies inside a pair, or contains one. So the bound says only how many teams are possible at most. It does not say that every book can be filled up to it.

With more people the store becomes larger, and the cheapest team is one that holds half of them, or as near to one half as possible.

| People | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Queues | 2 | 6 | 24 | 120 | 720 |
| Price of the cheapest team | 1 | 2 | 4 | 12 | 36 |
| Teams in the book, at most | 2 | 3 | 6 | 10 | 20 |

## Where the queues are of no use

The sign of this kind of puzzle is the sentence "none contains another". One looks for a common store from which each thing takes its part, and no part is given out twice. Then one asks for the cheapest thing.

Change the sentence, and the store is useless. Let the rule be that any two teams in the book must share at least one member. Now A, AO, AOP and AOPC may stand in the book together, and all four of them stand in front of the same queue. A queue can be sold four times, so $24$ queues say nothing.

Another sheet helps here, and it is a short one. Put each team beside the team of all who are not in it: A beside OPC, AO beside PC.

![Figure 6. Each team beside its rest. The dark one of each couple has Alice in it. Two teams of one couple share nobody.](figs/06-en.svg)

If one adds the empty team, which stands beside AOPC, there are $16$ teams in eight couples. The two teams of a couple have no common member, so at most one of them is in the book. So there are at most eight teams. And eight are possible: all teams with Alice in them. Alice found this rule much better than the first one.

## The road so far

![Figure 7. From a pyramid that was paid twice to a store of 24 queues.](figs/07-en.svg)

The cashier paid six coins for six pairs, three of them to teams in which she plays herself. She added the six coins twice, once across and once downwards. On the cover of the book she pasted a slip.

::: {.verse}
**On the Cover of the Book**

| Let all the queues be in a store,
|     And every team take some.
| A pair takes four, the rest take more,
|     However they may come.
|
| No queue is ever given twice,
|     And so you quickly see:
| The store, divided by the price,
|     Is all that there can be.
:::

Her office has become a little full. There are ropes on the desk, a plate with seven numbers on its rim, and a coat stand that holds the door. She says that one should not only look at such things. Which of her sheets can one make with one's own hands, from what lies in a kitchen?

## The mathematical secret

> **Families in which no set contains another.** Let a family of $m$ sets be chosen from $n$ things, and let no set of the family lie inside another one. If the sets have $k_1,\dots,k_m$ members, then
>
> $$\sum_{i=1}^m k_i!\,(n-k_i)!\le n!.$$
>
> Dividing by $n!$ gives $\sum_{i=1}^m \frac1{\binom n{k_i}}\le1$. The number $\binom nk$ is largest for $k=\lfloor\frac n2\rfloor$. So
>
> $$m\le\binom n{\lfloor n/2\rfloor},$$
>
> and all sets with $\lfloor\frac n2\rfloor$ members reach this bound.

Here $n!$ is the number of queues of $n$ people, and $k!\,(n-k)!$ is the price of a set with $k$ members. The sign $\binom nk=\frac{n!}{k!\,(n-k)!}$ is the number of sets with $k$ members, and $\lfloor\frac n2\rfloor$ is one half of $n$, rounded down. From $k$ to $k+1$ members the number $\binom nk$ is multiplied by $\frac{n-k}{k+1}$. This is at least $1$ as long as $k+1\le n-k$, so the numbers grow up to the middle and fall after it. A family in which no set contains another is called an **antichain**, and the bound is Sperner's theorem.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A common store | 24 queues | Compare things of different sizes |
| Standing in front | O, then AO, then AOC | Tie each team to some queues |
| No queue goes to two teams | Two teams in front are nested | Know that no column has two strokes |
| The cheapest price | A pair takes only four queues | Get at most $\frac{24}4$ teams |
| Everything is spent | Six pairs, and no empty column | Know that there is only one best book |
| A team and its rest | Eight couples | Help when the queues say nothing |

## Think about it

1. Five people make teams. What is the price of a team with one, two, three, four or five members, out of $120$ queues? How many teams can the book have, and which books reach this number?
2. The book has the two teams A and OPC. How many queues do they take? Can another team be added?
3. Ten people make teams, but a team may have at most three members, and again none may lie inside another. How many teams can there be?

::: {.answers}
**Answers.** 1. The prices are $24$, $12$, $12$, $24$ and $120$. So there are at most $\frac{120}{12}=10$ teams. All pairs reach this number, and all teams of three do as well. A mixture does not. With ten teams each queue is taken. If a pair is missing, look at the queues that begin with these two and then a third person. Only the team of these three can take them, so it is in the book, whoever the third is. Then each pair inside such a team is missing too, and for these pairs the same is true. In this way one missing pair makes all pairs missing. 2. They take $6+6=12$ queues, and twelve are left. But no team can be added: with Alice in it, it would contain A, and without her it would lie inside OPC. So a book can be full and still be far from the largest one. 3. The prices are $1\cdot9!$, $2\cdot8!$ and $6\cdot7!$, that is $362{,}880$, $80{,}640$ and $30{,}240$. The team of three is the cheapest of the allowed ones. So there are at most $\frac{10!}{30{,}240}=120$ teams, and these are all the teams of three.
:::

## History notes

**A short paper by a student.** Emanuel Sperner was born in 1905 in Waltdorf in Silesia, and he had learnt six languages when he left school. In February 1927, while he was a student in Hamburg, he sent a paper to the Mathematische Zeitschrift. Its title means "A theorem on subsets of a finite set", and it was printed early in 1928. It contains the answer to the question of the cashier for any number of people. He became a doctor on 15 November 1928, and later he worked above all on the foundations of geometry.

*Source: J. J. O'Connor and E. F. Robertson, [Emanuel Sperner](https://mathshistory.st-andrews.ac.uk/Biographies/Sperner/), MacTutor History of Mathematics.*
