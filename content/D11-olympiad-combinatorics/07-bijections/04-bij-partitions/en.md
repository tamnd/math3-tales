---
title: Marbles in Heaps
form: 2
quote: "I have lain in a heap of four and in a heap of one. The view is the same, but the talk is not."
by: "A green marble"
---

Six marbles on a tray never stay where one puts them, at least not in a hall that stands on wooden legs in the sea. The mirror cleaner was about to have her tea, and so she had saucers at hand. She set them out, one for each heap, and now the marbles kept the peace.

One may put the six marbles into heaps as one likes. A single marble counts as a heap too. It does not matter which saucer stands where. All that counts is how large the heaps are, so $4+1+1$ and $1+4+1$ are the same way. In all there are 11 ways. But Alice and Oliver each had a rule.

| Whose rule | What is not allowed | An example that breaks it |
|---|---|---|
| Oliver's | a heap that three people can share with nothing left over | $3+3$ |
| Alice's | a size that comes three times or more | $2+2+2$ |

Oliver said that such a heap always brings three people who want to share it. Alice thought that two equal heaps are a pair, but three equal heaps look like a fault in the mirror.

![Figure 1. Two ways to lay six marbles on saucers. Each of them is allowed by one rule and not by the other.](figs/01-en.svg)

**How many ways does each rule allow? And if the two numbers are equal, is there a reason for it that would also hold for seven marbles, or for a hundred?**

Take six dried beans and some paper, and write down both lists. Then try to find for each way of Oliver's a partner in Alice's list.

## First with first, second with second

Oliver's list has seven ways, and Alice's list has seven ways too. Alice wrote them side by side, in each list the largest heaps first, and drew a line from the first to the first, from the second to the second, and so on to the end.

![Figure 2. Alice's lines. The two lists stand in order, and each way is joined to the one beside it.](figs/02-en.svg)

Seven lines, no way without a partner, no partner taken twice. Nobody could find a fault in it. Then the mirror cleaner emptied her pocket and put a seventh marble on the tray.

Now the drawing was of no use at all. Alice had to write both lists again, with 9 ways in each of them, and draw nine new lines. And for eight marbles she would have to begin once more. She asked her own drawing why $5+1$ belongs to $6$, and it had only one answer: because both stand at the top. Such lines can be drawn between any two lists of the same length. So they do not tell why the lists have the same length. They only use it.

She needed a rule that looks at one way alone, without any list, and finds its partner from the heaps themselves.

## A saucer for the tea

Oliver had just laid $2+2+2$, and so three saucers were in use. The mirror cleaner asked whether she could have one for her cup. He pushed the three heaps together on one saucer, gave her the other two, and looked at what was left. It was a heap of 6. His own rule did not allow it, and Alice's rule did.

So he tried this with his other ways: **push three equal heaps together**. (For short, a heap of 3 is called a 3, and a heap of 1 is called a 1.) The way $2+1+1+1+1$ has four heaps of one. Three of them became a heap of 3, and the result was $3+2+1$, which is in Alice's list. The way with six heaps of one became $3+1+1+1$. That was a disappointment, for this way is in neither list. It has a heap of 3 and three equal heaps as well.

But there are three equal heaps in it, so one can push again. Then it is $3+3$, and that is in Alice's list.

![Figure 3. The machine at work on three of Oliver's ways. The ring marks the three equal heaps that are pushed together next.](figs/03-en.svg)

So this is the machine: as long as three heaps are equal, push three equal heaps together into one. It must stop some time, because each push makes the number of heaps smaller by two. And when it stops, no size comes three times, so it always stops in Alice's list. The other four ways of Oliver's have no three equal heaps at all. They are in both lists, and the machine leaves them alone.

::: {.verse}
**The Machine**

| Three heaps alike? Then make them one,
|     And look for three once more.
| Each push will leave two fewer heaps
|     Than there had been before.
|
| And if you want to travel back,
|     Then share in three each heap
| That three can share with nothing left.
|     The rest are yours to keep.
:::

## The machine runs backwards

The second verse has already told the way back. Take a way of Alice's. As long as there is a heap that three people can share, **share it out into three equal heaps**. From $3+3$ one comes to $3+1+1+1$ and then to six heaps of one. This stops too: each sharing makes two heaps more, and six marbles cannot lie in more than six heaps. When no heap can be shared by three any more, one is in Oliver's list.

| Oliver's way | Pushing | Alice's way | Sharing out again |
|---|---|---|---|
| $5+1$ | nothing to do | $5+1$ | nothing to do |
| $4+2$ | nothing to do | $4+2$ | nothing to do |
| $4+1+1$ | nothing to do | $4+1+1$ | nothing to do |
| $2+2+2$ | three 2s make a 6 | $6$ | the 6 gives three 2s |
| $2+2+1+1$ | nothing to do | $2+2+1+1$ | nothing to do |
| $2+1+1+1+1$ | three 1s make a 3 | $3+2+1$ | the 3 gives three 1s |
| $1+1+1+1+1+1$ | two times three 1s make a 3 | $3+3$ | each 3 gives three 1s |

![Figure 4. All seven pairs. To the right one pushes three equal heaps together, to the left one shares a heap out in three. Four ways are their own partners.](figs/04-en.svg)

Each of the seven came home. That is the proof for six marbles, and this time the lines come from the heaps. For seven marbles nobody has to write a list first.

## Who may push first?

With more marbles there is a doubt. Lay $2+2+2+1+1+1$. Now there are three 2s and also three 1s. Alice reached for the twos and Oliver for the ones. If the end depends on who is quicker, then a way would have two partners, and the whole pairing would be worth nothing.

![Figure 5. Nine marbles. Whether the twos or the ones are pushed first, both roads end at 6 + 3.](figs/05-en.svg)

Here both came to the same end. To see that it is always so, look at what can become of a heap. A heap of 1 can go into a heap of 3, this one into a heap of 9, and then 27. A heap of 2 can go into 6, then 18. These sizes form a **family**, and the smallest of them cannot be shared by three.

| Smallest heap of the family | The others |
|---:|---|
| 1 | 3, 9, 27 and so on, each three times as large as the one before |
| 2 | 6, 18, 54 and so on |
| 4 | 12, 36, 108 and so on |
| 5 | 15, 45, 135 and so on |

Three equal heaps are of the same family, and the new heap is of this family again. So the families never mix, and each family keeps its number of marbles from the beginning to the end.

Suppose that the family of 1 has 14 marbles. At the end it may have no size three times. How many 1s are there then? All other heaps of the family, the 3s, 9s and 27s, hold a number of marbles that three can share, and there are at most two 1s. So the 1s must be what is left over when 14 is shared by three, and that is 2.

![Figure 6. Fourteen marbles in the family of 1. Two 1s must stay, because there are at most two. Of the four threes one must stay, and the other three make a 9.](figs/06-en.svg)

The other 12 marbles make four threes. A heap of 9 uses up three of these threes, and there are at most two 3s. So the number of 3s is what is left over when 4 is shared by three, and that is 1. What remains is one heap of 9. So the end is $9+3+1+1$, and there is no other. Any number of marbles can be treated in the same way, step by step, and in the family of 2 one counts in twos instead of ones. **At each step there is nothing to choose.** So the end does not depend on who pushes first.

This also shows that both round trips come home, for any number of marbles. Begin with a way of Oliver's, push, and share out again. Each family has its old marbles, and they lie in the smallest heaps of the family, as they did at the beginning. Begin with a way of Alice's, share out, and push. Each family has its old marbles, and there is only one end without three equal heaps. So it is the way from which one began. The two lists are equally long, always.

| Marbles | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| Ways in Oliver's list | 5 | 7 | 9 | 13 | 16 | 22 |
| Ways in Alice's list | 5 | 7 | 9 | 13 | 16 | 22 |

These numbers come from lists that were written out in full. The machine does not tell us the 22. It only tells us that the 22 must stand there twice.

## What a machine must have

You may look for such a machine if two lists with quite different rules turn out equally long again and again. Tale 7.5 of volume D1, "Only Odd Coins, or No Coin Twice", had such a case: as many ways with odd coins only as with coins that are all different. There one pushes two equal coins together instead of three.

But "again and again" is only a hint. Suppose that Oliver had been lazy and had said: no heap of 3, and no heap of 6. Up to eight marbles this is the same as his real rule, and the lists agree eight times in a row. With nine marbles the heap of 9 gets through. Then he has 17 ways, and Alice has 16.

And not each machine has a way back. Let us push **two** equal heaps together, as long as there are two, and begin with Oliver's seven ways.

![Figure 7. The machine that pushes two equal heaps together. Six of the seven ways end at 4 + 2, and from there nobody can tell where they came from.](figs/07-en.svg)

It runs just as well and always stops. But 1, 2 and 4 are now one family, and Oliver's list does not only have the smallest heaps of it. So the way back is lost. All one can still say is that there are **at most** as many ends as beginnings: here 2 ends from 7 ways.

## The road so far

![Figure 8. The round trip of the tale, with the three facts that it stands on.](figs/08-en.svg)

::: {.verse}
**Who Goes First?**

| The twos may go before the ones,
|     The ones before the twos.
| They never mix, and so the end
|     Is nobody's to choose.
|
| But push by twos, and six old ways
|     Will end as four and two.
| Then ask that way from where it came:
|     It has not got a clue.
:::

The mirror cleaner drank her tea and took her saucers back. Two couples stood in a row before the largest mirror and looked at themselves. Then they changed places and looked again, and they meant to go on until they had tried every order. Is there more often a couple side by side, or more often none? This time there is a step in one direction only, and no machine that brings everybody back. Is half a pairing worth anything?

## The mathematical secret

> **Partition.** A **partition** of a whole number $n$ is a way to write $n$ as a sum of positive whole numbers, called **parts**. The order of the parts does not count.
>
> **Glaisher's theorem.** Let $k\ge2$. The partitions of $n$ in which no part can be divided by $k$ are as many as the partitions of $n$ in which no part comes $k$ times or more.

How to read it: a partition is a way to put $n$ marbles into heaps, and the parts are the sizes of the heaps. In our tale $n=6$ and $k=3$. For other $k$ the machine pushes $k$ equal heaps together, and the family of a size $p$ is $p$, $pk$, $pk^2$ and so on, where $p$ cannot be divided by $k$. If a family has $m$ times $p$ marbles, one writes $m$ with the digits of base $k$:

$$m=d_0+d_1k+d_2k^2+\cdots,\quad 0\le d_j<k$$

Here $d_j$ is the number of heaps of the size $pk^j$ at the end. For $14$ and $k=3$ this is $14=2+1\cdot3+1\cdot9$. Each number has only one such form, and that is the reason why nobody can choose the end.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Lines in the order of the list | The seventh marble | See that such lines use the equal length and do not explain it |
| The machine | Three saucers become one | Find a partner from the heaps alone |
| The way back | A 6 is shared out into three 2s | Show that two lists are equally long |
| Families | 1, 3, 9 and 2, 6, 18 | Show that the order of the pushing does not matter |
| No way back | Six ways end at $4+2$ | Know that only "at most" is left |

## Think about it

1. Where does the machine bring $4+4+4+1+1+1+1$?
2. Alice has $9+6+1$. Which way of Oliver's is the partner?
3. Somebody allows no heap that two people can share, and somebody else allows no two equal heaps. Write both lists for six marbles. How many are there?

::: {.answers}
**Answers.** 1. Three 4s make a 12, and three of the four 1s make a 3. The end is $12+3+1$. 2. The 9 gives three 3s, and these give nine 1s. The 6 gives three 2s. Together with the single 1 this is $2+2+2$ and ten heaps of 1. 3. Four in each list. The first has $5+1$, $3+3$, $3+1+1+1$ and six heaps of 1. The second has $6$, $5+1$, $4+2$ and $3+2+1$. In this order the partners are $5+1$ and $5+1$, $3+3$ and $6$, $3+1+1+1$ and $3+2+1$, six 1s and $4+2$.
:::

## History notes

**A collector.** James Whitbread Lee Glaisher, after whom the theorem is named, wrote over 400 articles on mathematics, astronomy and their history. He also collected old pottery, first from Delft and then from England. Forsyth, who wrote about his life, tells how it filled his rooms, even the bedroom, then some more rooms at the top of his staircase, and then a sort of warehouse that he had hired.

*Source: J. J. O'Connor and E. F. Robertson, "James Whitbread Lee Glaisher", MacTutor, University of St Andrews.*

**Two ways to pair the same lists.** For odd parts and different parts there are two well-known pairings. One is by Glaisher, and it is our machine for $k=2$. The other one is by James Joseph Sylvester, and it works with a drawing of the heaps. The two do not make the same pairs. Sylvester remarked that a pairing is "rather a creation of the mind than a property inherent in the things associated".

*Source: I. Pak, "Partition Bijections, a Survey", in the notes at the end, where Sylvester is quoted.*
