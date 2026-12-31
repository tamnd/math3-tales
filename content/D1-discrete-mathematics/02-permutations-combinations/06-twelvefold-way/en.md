---
title: Twelve Drawers
form: 2
quote: "I asked one short question and received four telegrams. I have put them in my hat, for the hats are now the only thing that is settled."
by: "The mayor, on the platform"
---

On the morning after the dinner the flags lay in the washing basket, because Fendrisk needed the cabinet for something greater. Each kind of question was to have a drawer of its own, twelve in all, and he had already cut the labels. Only he did not know what to write on them. Then a letter came from the mayor.

The mayor was going on a journey. "I have three hats and two hatboxes," he wrote. "In how many ways can I pack? Kindly answer in one word." Everybody in the tower did the sum, and Professor Abel, who had only come up to borrow the telescope, did it too. The mayor received four telegrams. Fendrisk telegraphed "EIGHT", Alice "four", Oliver "four" as well, and the professor "two".

![Figure 1. Four answers to one question. Each small picture is one way to pack.](figs/01-en.svg)

::: {.verse}
**Three Hats**

| Three hats for two boxes. The first man counts eight:
| He names every hat, and he names every crate.
| If one kind of name goes, then four ways will do,
| And if both of them go, there are no more than two.
:::

## Four people who are right

Nobody had made a mistake. Each of them had only decided, without saying so, when two ways of packing are the same.

For Fendrisk each hat is a hat of its own, and the boxes have names, "left" and "right". The first hat can go into two boxes, the second too, the third too, and that makes $2\cdot2\cdot2=8$.

For Alice a hat was a hat. If the hats are alike, one can only see how many lie in each box. The left one can hold 3, 2, 1 or 0 of them, and the right one holds the rest. That makes four ways.

Oliver had told the hats apart, but not the boxes, for who looks at a closed hatbox and calls it the left one? If one exchanges the names of the boxes, one of Fendrisk's eight ways becomes another one, because each hat then lies in the other box. So the eight lie in piles of two, and the division rule of Section 2.5 gives $\frac82=4$. Either all hats are together, or one of the three is alone.

The professor had told nothing apart. For him there is "three together" and there is "two and one", and that is all.

So there were two questions to be asked first: are the hats different or alike, and do the boxes have names or not?

## A third question

The mayor wrote again. His hats, he said, get crushed if two of them share a box. And he would look foolish on the platform with an empty box. Fendrisk saw at once that this was the third question: how many hats may be in a box? There are three answers that come up again and again. Any number is allowed, or at most one, or at least one.

Two answers, two answers and three answers give $2\cdot2\cdot3=12$ cases. It was exactly one for each drawer.

| Hats | Boxes | Any number | At most one | At least one |
|---|---|---|---|---|
| different | with names | 8 | 0 | 6 |
| alike | with names | 4 | 0 | 2 |
| different | without names | 4 | 0 | 3 |
| alike | without names | 2 | 0 | 1 |

These are the numbers for three hats in two boxes. The last column comes from the first: one takes away the ways in which a box stays empty. With names there are two of them, "all on the left" and "all on the right", so that $8-2=6$ and $4-2=2$. Without names there is only one, "all together", and that gives $4-1=3$ and $2-1=1$. In the middle there are only zeros, because three hats do not fit into two boxes if they are not to touch.

The middle column looks better with two hats and three boxes. If the hats are different and the boxes have names, there are 3 boxes for the first hat and 2 for the second, so 6 ways. If the hats are alike, one only chooses two of the three boxes, and there are $\binom32=3$ ways. If the boxes have no names, then there is one way in both cases: two boxes have a hat, and one has none.

![Figure 2. Two hats in three boxes, at most one in each. The four cases have 6, 3, 1 and 1 ways.](figs/02-en.svg)

## What is a hat, and what is a box?

Now Fendrisk took the questions of the last days, one after the other, and looked for the drawer. For this one has to know what plays the part of the hats and what plays the part of the boxes. Let there be $k$ things and $n$ boxes. On the first day Oliver had let each of the six kinds of flags be used again and again, and had asked for the signals with three flags.

A flag goes to a place, thought Oliver, so the flags are the things and the places are the boxes. That gives $3^6=729$. But then all six flags must go up the mast, and some of them share a place, while a signal has only three flags. The right way is the other one. Each of the three places on the mast gets exactly one flag, and a flag may be used at several places. So the places are the things, and the flags are the boxes, and there are $6^3=216$ signals.

![Figure 3. On the left each place chooses a flag, and this is a signal. On the right each flag chooses a place, and this is something else.](figs/03-en.svg)

There is a test for it: **each thing goes into exactly one box**, while a box can stay empty or hold several things. For the crew the four seats in the boat are the things. Each seat gets exactly one person, and a person gets at most one seat. The seats are alike, because in a crew nobody asks who sits where. With this test Oliver filled one drawer after the other.

| The question | Things | Boxes | In each box | Number |
|---|---|---|---|---|
| Signals, a flag may be used again (2.1) | 3 places, different | 6 kinds of flags | any number | $n^k=6^3=216$ |
| Signals, each flag once (2.1) | 3 places, different | 6 flags | at most one | $n(n-1)(n-2)=120$ |
| Crews (2.2) | 4 seats, alike | 10 people | at most one | $\binom nk=\binom{10}4=210$ |
| Seven sweets (2.3) | 7 sweets, alike | 3 children | any number | $\binom{n+k-1}k=\binom97=36$ |
| Seven sweets, nobody without (2.3) | 7 sweets, alike | 3 children | at least one | $\binom{k-1}{n-1}=\binom62=15$ |

In all five the boxes have names, for people and flags can be told apart. Two more drawers were soon filled. If the boxes have no names and hold at most one thing each, then $k$ boxes are full and the others empty, and all these ways look the same. So the answer is 1, or 0 if there are more things than boxes. It makes no difference here whether the things are alike.

That makes seven drawers. The word BANANA and the ring of lamps found no drawer, because they ask for something more than these three answers. Fendrisk put them on top of the cabinet.

## Five slips of paper

Five drawers were left. For small numbers one can fill them by drawing everything, as we did with the three hats. But this chapter has no formula for them, so Fendrisk put a slip of paper into each.

One thing can be seen already. If the hats are different and no box is empty, there are 6 ways with names and 3 without. The division rule is at work here: the names "left" and "right" can be put on two full boxes in $2!=2$ ways, and these two ways are different, because different hats lie in the boxes. In the same way $n$ boxes give piles of $n!$. Whoever fills one of these two drawers has therefore filled the other as well. Chapter 5 will fill the one with names, and Chapter 8 will take the names away.

It would be nice if a division always took the names away. Let us try two different hats in three boxes, with any number in a box. With names there are $3\cdot3=9$ ways. The three names can be given in $3!=6$ ways, and $\frac96$ is no number of ways at all.

![Figure 4. Two different hats in three boxes with names. The ways that differ only in the names lie in one pile.](figs/04-en.svg)

The piles are not equal. If the two hats are apart, the three boxes are all different, one with the first hat, one with the second, one empty, and there are 6 ways. If the hats are together, two boxes are empty and look the same, and there are only 3. So there are two piles, and without names there are 2 ways. Like hats make trouble in the same way. If two like hats lie apart in three boxes, one only sees which box is empty, and that gives 3 ways with names, not 6.

The other three drawers belong to Chapter 8 as well. So all four that are still open for boxes without names wait there, two for any number and two for at least one. There is a link between them too. If any number is allowed, then one box is used, or two, or up to $n$, and the used ones have at least one thing each. So one only has to add. For the three different hats in two boxes this is $1+3=4$, which was Oliver's answer.

![Figure 5. The cabinet with its twelve labels. Seven drawers have a rule, and in five there is a slip with the chapter that will fill it.](figs/05-en.svg)

## The road so far

![Figure 6. From one question with four answers to the full cabinet.](figs/06-en.svg)

If somebody asks in how many ways a thing can be done, one asks three questions back. Are the things different? Do the boxes have names? How many may be in one box? Only then does one count.

The mayor meanwhile had to catch his train. He could not wait for the third round of telegrams, and he put on all three hats, one on top of the other, and took both boxes along empty. "NOT PROVIDED FOR!" shouted Fendrisk, who saw it through the telescope.

In the evening he looked at his labels once more. The crews, the sweets, and the sweets with nobody left out are three different questions, and the same sign stands on all three drawers, the one with the two numbers in round brackets. $\binom62$ is 15, $\binom97$ is 36, $\binom{10}4$ is 210. Up to now each of them had been calculated alone. Is there a place where all these numbers live together, and are they neighbours there?

## The mathematical secret

> **Twelve cases.** Put $k$ things into $n$ boxes, each thing into exactly one box. The things are different or alike, the boxes have names or have none, and each box holds any number of things, at most one, or at least one. This gives $2\cdot2\cdot3=12$ cases. For $k\ge1$ and $n\ge1$ we can fill seven of them.
>
> Different things, boxes with names: $n^k$ ways for any number, and $n(n-1)\cdots(n-k+1)$ ways for at most one.
>
> Like things, boxes with names: $\binom{n+k-1}k$ ways for any number, $\binom nk$ for at most one, and $\binom{k-1}{n-1}$ for at least one.
>
> Boxes without names, at most one thing in each: 1 way if $k\le n$, and 0 ways if $k>n$. This holds for different things and for like things.

*How to read the signs.* $k$ counts the things, $n$ the boxes. For the hats, $k=3$ and $n=2$. The product $n(n-1)\cdots(n-k+1)$ has $k$ factors, and it is 0 if $k>n$.

*Why it is true.* The first formula is the product rule, one choice of a box for each thing. The other four with names were shown in Sections 2.1, 2.2 and 2.3. The last two were shown above. The remaining five cases are open in this chapter: one of them waits for Chapter 5 and four for Chapter 8.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| When are two ways the same? | Four telegrams, all correct | To ask before one counts |
| Three questions | Hats, hatboxes, and how many in a box | To find the right one of twelve cases |
| Thing or box | Each place on the mast gets one flag | To decide between $6^3$ and $3^6$ |
| To take away the names | Two empty boxes look the same | Dividing by $n!$ works only if all piles are equal |
| An open drawer | Five slips of paper | To mark what is still to be found |

## Think about it

1. A postman has eight equal leaflets for three houses, and a house may get none. What are the things, what are the boxes, which case is it, and how many ways are there?
2. Six children choose one of three kinds of ice cream each. In how many ways can they choose? In how many ways can the list of the seller look, if he only notes how many of each kind he has sold?
3. In how many ways can three different hats be put into three boxes without names, if any number may be in a box?

::: {.answers}
**Answers.** 1. The leaflets are the things, and they are alike. The houses are the boxes with names, and any number is allowed. So there are $\binom{3+8-1}8=\binom{10}8=45$ ways. 2. The children are the things, for each gets exactly one kind, and the kinds are the boxes. The children are different, so there are $3^6=729$ choices. For the seller the children are alike, and his list has $\binom{3+6-1}6=\binom86=28$ forms. 3. All together: 1 way. Two together and one alone: 3 ways, by the hat that is alone. All apart: 1 way. That makes 5.
:::

## History notes

**The twelvefold way.** In the 1960s the mathematician Gian-Carlo Rota put the counting problems of this kind, with their answers, into one table with four rows and three columns. Joel Spencer proposed a name for it, "The Twelvefold Way", after the Eightfold Way of Buddhism. Rota's student Richard Stanley made the table well known. Later others found that more drawers were needed. Kenneth Bogart added two rows, and two columns came from Chapel Hill, so that in 2007 Robert Proctor could show a table with six rows and five columns. That makes thirty cases.

*Source: Robert A. Proctor, Let's Expand Rota's Twelvefold Way for Counting Partitions!, 2007, arXiv math/0606404.*
