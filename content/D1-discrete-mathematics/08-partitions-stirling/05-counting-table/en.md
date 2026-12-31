---
title: The Last Drawers
form: 2
quote: "For years I was called empty. I prefer to say that I was waiting for the right question."
by: "The drawer at the bottom on the left"
---

"There are thirteen and a half ways to put four buns into three bags," said Oliver, and the ferrywoman asked him to show her the half one.

The chest from the Office of Flags stood on the pier. It is the chest of Chapter 2, with four rows of three drawers, one drawer for each kind of counting question. Eight of them had rules in them. On the other four stood *Empty*, and inside lay only slips with questions that nobody had been able to answer. The first one asked: *four different buns, three bags that look alike, and a bag may stay empty*. Oliver had known at once what to do. With names on the bags there are $3^4=81$ ways, for each bun can go into three bags. Without names, he said, always six of these ways are the same, because three names can be given to three bags in six ways. And $81/6=13.5$.

He took four buns and three bags and looked for the half way until the buns were cold. What was wrong with the six?

## Three questions, twelve drawers

First we look at how the chest is built. We say "balls" for the things that are handed out and "boxes" for the places where they go. Then there are three questions. Have the balls names, or are they alike? Have the boxes names, or are they alike? And how many balls may lie in one box: any number, at most one, or at least one? That makes $2\cdot2\cdot3=12$ cases, and the whole is called the **twelvefold way**.

For four balls and three boxes the chest looked like this.

| Names on | Any number | At most one | At least one |
|---|---:|---:|---:|
| balls and boxes | 81 | 0 | 36 |
| boxes only | 15 | 0 | 3 |
| balls only | ? | 0 | ? |
| neither | ? | 0 | ? |

![Figure 1. The chest from the Office of Flags. Four drawers have only a question mark.](figs/01-en.svg)

The $36$ came from Chapter 5, by taking away the ways with an empty box and giving some back. The numbers $15$ and $3$ come from Chapter 2, where sweets lay in a row and matchsticks between them marked where the share of one child ended. In the middle column stand zeros, because four balls do not fit one by one into three boxes. And all four empty drawers belong to boxes without names.

## Where the half way comes from

Alice took one of the $81$ ways: all four buns in the bag with the name A, and the bags B and C are empty. Now she let the names go round. If B and C change their names, nothing happens at all, for an empty bag looks like an empty bag. This way has only three copies and not six.

If two bags are filled, the third is the empty one, and all six orders of the names give different ways. If three bags are filled, there are six as well. So one must not divide everything by the same number. First one sorts.

| Bags with buns | Ways without names | Copies of each | Ways with names |
|---:|---:|---:|---:|
| 1 | 1 | 3 | 3 |
| 2 | 7 | 6 | 42 |
| 3 | 6 | 6 | 36 |

The right column adds up to $81$, as it must. Where do the $1$, the $7$ and the $6$ come from? The ferrywoman saw it first, for four buns in bags that look alike are four passengers in boats that look alike. The bags with buns are the boats, and the empty bags stay at the pier. So the numbers are $S(4,1)$, $S(4,2)$ and $S(4,3)$ from 8.1, and the empty drawer gets $1+7+6=14$.

![Figure 2. Give the bags their names back: one full bag makes only three copies, two full bags make six. The digits are the numbers of the buns.](figs/02-en.svg)

The next drawer asks for the same buns, but no bag may stay empty. Then only the last line remains, and that is $S(4,3)=6$. Here Oliver's division was right all along: $36/6=6$. Dividing by six is allowed when all six orders of the names can be told apart. Here they can, because no bag is empty and all buns are different.

::: {.verse}
**Half a Way**

| He took them all, he shared by six
| And found a half way in the mix.
| "I'd like to see it," she said then.
| He looked for it, and looked again.
|
| One bag is full. The others lie
| As like as peas before the eye.
| They change their names and none can see:
| Not six ways come from this, but three.
:::

## When nothing has a name

Two drawers are left. Now the buns, too, look alike. All one can say is how many are in each bag, and in which order the bags stand does not matter. That is a heap of four crates with at most three rows, as in 8.4: $4$, $3+1$, $2+2$ and $2+1+1$. So the third drawer gets a $4$, and the last one, in which each bag must have a bun, gets a $1$, for only $2+1+1$ has three rows.

Would one get there by dividing the $15$ ways with names on the bags? No, for $15/6$ is no whole number either, and this time the empty bags are not the only reason. In $2+1+1$ no bag is empty, and still there are only three copies, because the two bags with one bun look the same.

| Heap | Ways with names on the bags | How many |
|---|---|---:|
| $4$ | the full bag is A, B or C | 3 |
| $3+1$ | A, B or C for the three, then one of two for the single one | 6 |
| $2+2$ | the empty bag is A, B or C | 3 |
| $2+1+1$ | the bag with two is A, B or C | 3 |

![Figure 3. The four heaps of buns, and the fifteen ways into which they unfold when the bags get names.](figs/03-en.svg)

These are $3+6+3+3=15$. The heaps have different numbers of copies, so no single division can lead from $15$ to $4$.

## The chest is full

Now each drawer can have a rule instead of a number. Careful, the letters change places: in 8.1 and 8.4 there were $n$ people or crates and $k$ boats or rows. On the chest, as in Chapter 2, there are $k$ balls and $n$ boxes, at least one of each. So here $S(k,n)$ counts the ways to divide $k$ people into $n$ boats, and $p_n(k)$ the heaps of $k$ crates in $n$ rows.

| Names on | Any number | At most one | At least one |
|---|---|---|---|
| balls and boxes | $n^k$ | $n(n-1)\cdots(n-k+1)$ | $n!\,S(k,n)$ |
| boxes only | $\binom{n+k-1}{k}$ | $\binom nk$ | $\binom{k-1}{n-1}$ |
| balls only | $S(k,1)+\dots+S(k,n)$ | 1 or 0 | $S(k,n)$ |
| neither | $p_1(k)+\dots+p_n(k)$ | 1 or 0 | $p_n(k)$ |

*First row.* Each ball has $n$ boxes to choose from. If a box takes only one ball, each ball has one box less than the ball before. If no box may stay empty, $n!\,S(k,n)$ now replaces the long sum of Chapter 5: first divide the balls into $n$ groups, then give the groups the names of the boxes.

*Second row.* Lay the $k$ balls in a row, and mark the ends of the boxes with $n-1$ matchsticks. Of these $n+k-1$ places one chooses the $k$ for the balls. If a box takes only one ball, one chooses the $k$ boxes that get one. If no box may stay empty, the $n-1$ matchsticks lie in different gaps, and between $k$ balls there are $k-1$ gaps.

*The two lower rows.* These are the boats and the heaps. "1 or 0" means $1$ if there are enough boxes, $k\le n$, and otherwise $0$: if each ball sits alone and the boxes look alike, there is nothing to choose.

![Figure 4. The chest, full, for four balls and three boxes.](figs/04-en.svg)

What happens if somebody brings more bags, and a bag may hold any number of buns? With names on the bags the number grows and grows. Without names it stops.

| Bags for four buns | 1 | 2 | 3 | 4 | 5 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| different buns, bags alike | 1 | 8 | 14 | 15 | 15 | 15 |
| buns alike, bags alike | 1 | 3 | 4 | 5 | 5 | 5 |

Four buns cannot fill more than four bags, and one empty bag more changes nothing. So from four bags on we have the Bell number $B_4=15$ of the song with four lines, and $5$ is the number of all partitions of $4$.

## Slips from the street

People do not ask about balls and boxes. They come to the pier with things. The art is to find the drawer, and the three questions find it.

*A bookseller puts six different books into three cartons that look alike, and a carton may stay empty.* The books have names, the cartons have none, any number. The rule is $S(6,1)+S(6,2)+S(6,3)=1+31+90=122$. If one had divided, one would have got $729/6=121.5$.

*They are six copies of the same book, and no carton may stay empty.* No names, at least one: $p_3(6)=3$, namely $4+1+1$, $3+2+1$ and $2+2+2$.

*Six copies go to three children, and a child may get none.* Children have names. That is the second row: $\binom82=28$.

*In how many ways can six lines rhyme with exactly three sounds?* The lines are different, the sounds are only groups, and none is empty: $S(6,3)=90$.

![Figure 5. Three questions lead to the drawer. The signs mean any number (≥ 0), at most one (≤ 1) and at least one (≥ 1). The way of the bookseller is drawn in orange.](figs/05-en.svg)

Not everything fits into the chest. If a carton holds at most two books, or if two of the six books are alike and the others are not, none of the twelve drawers will do. The round dances of 8.3 are not in the chest either: in a ring it matters who stands after whom, and in a box it does not. But sorting by copies, and a question to the last ball, still help there.

## The road so far

![Figure 6. The road of the chapter.](figs/06-en.svg)

Most tales of this chapter put balls into boxes. The passengers, the lines of the song, the crates and the buns were the balls. The boats, the rhymes, the rows and the bags were the boxes.

::: {.verse}
**Twelve Drawers**

| Do balls have names? Are they the same?
| And does each box possess a name?
| What may one box hold? All that come?
| One at the most? Or always some?
|
| Two answers, two, and three at last:
| Twelve drawers, and the sorting's fast.
| Four of them had stood bare till now.
| They're full, because we asked them how.
:::

The ferrywoman rowed the chest over herself. No drawer was empty any more, and that was all she had ever asked of anything that left her pier. Alice kept a copy of the rules, and Oliver kept four cold buns, three bags, eight cards and a handful of coins. What can one find out with these on a kitchen table?

## The mathematical secret

> **The twelvefold way.** $k$ balls go into $n$ boxes, $k,n\ge1$. The balls have names or are alike, the boxes have names or are alike, and each box holds any number of balls, at most one, or at least one. The number of ways is
>
> - balls and boxes with names: $n^k$, $\;n(n-1)\cdots(n-k+1)$, $\;n!\,S(k,n)$;
> - only boxes with names: $\binom{n+k-1}{k}$, $\;\binom nk$, $\;\binom{k-1}{n-1}$;
> - only balls with names: $S(k,1)+\dots+S(k,n)$, $\;1$ or $0$, $\;S(k,n)$;
> - neither with names: $p_1(k)+\dots+p_n(k)$, $\;1$ or $0$, $\;p_n(k)$.
>
> The entry "$1$ or $0$" is $1$ for $k\le n$ and $0$ for $k>n$.
>
> **Many boxes.** For $n\ge k$ the first entry of the third line is the Bell number $B_k$, and the first entry of the fourth line is the number of all partitions of $k$.
>
> **Dividing.** One may divide by $n!$ to take the names of the boxes away if all $n!$ orders of the names give different ways. With names on the balls this holds when no box is empty.

In each line the three entries stand for any number, at most one, at least one. $S(k,n)$ is the number of partitions of a set of $k$ elements into $n$ blocks, and $p_n(k)$ the number of partitions of the number $k$ into $n$ parts.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Three questions | The chest with twelve drawers | Find the rule before one calculates |
| Copies | Two empty bags change names, and nobody sees it | Know when one may divide |
| Balls with names, boxes without | Passengers in boats | Use $S(k,n)$ |
| Nothing has a name | Crates in rows | Use $p_n(k)$ |
| More boxes than balls | One empty bag more | Reach $B_k$ |
| $n!\,S(k,n)$ | First the groups, then the names | Count when no box may stay empty |

## Think about it

1. Five different books go into two cartons that look alike, and one may stay empty. Oliver divides $2^5=32$ by $2$ and gets $16$. Is that right, and why does it work here?
2. Seven coins that look alike are put into three pockets that look alike. A pocket may stay empty. In how many ways can one do it?
3. Seven sweets that look alike are given to three children, and each child gets at least one. Which drawer is it, and how many ways are there?

::: {.answers}
**Answers.** 1. Yes. $S(5,1)+S(5,2)=1+15=16$. With two cartons there can be at most one empty one, and it can be told apart from the full one. So each way has exactly two copies. With three cartons two can be empty, and then it goes wrong. 2. $p_1(7)+p_2(7)+p_3(7)=1+3+4=8$. 3. Only the children have names, and at least one: $\binom62=15$.
:::

## History notes

**Four rows and three columns.** In the 1960s Gian-Carlo Rota noticed that many counting problems in books and lectures belong to one table with four rows and three columns. Joel Spencer proposed the name "The Twelvefold Way". He was thinking of the Eightfold Way of Buddhism. Richard Stanley made the table known with his textbook. Since then others have added to it, because one can ask more than three questions. Robert Proctor made a table with thirty cases, in which, for example, the order inside a box may count as well.

*Source: Robert A. Proctor, "Let's Expand Rota's Twelvefold Way for Counting Partitions!", 2006, arXiv:math/0606404.*

**A professor of two subjects.** Gian-Carlo Rota was born in 1932 in Vigevano in Italy. His father was wanted by the death squads of Mussolini, and the family fled over the mountains to Switzerland and later to Ecuador. In the United States he became a professor at the Massachusetts Institute of Technology. There he taught mathematics and also philosophy, and he is the only one who has ever been called there "Professor of Applied Mathematics and Philosophy".

*Source: J. J. O'Connor and E. F. Robertson, "Gian-Carlo Rota", MacTutor History of Mathematics Archive.*
