---
title: Eighteen Guests
form: 2
quote: "An admiral is somebody who can fill two rooms without taking a seat in either."
by: "Oliver, from behind the coats"
---

The order form of the carpenter had only one line, and the line said: "Number of chairs."

On the second Thursday the hostess had been looking at it since breakfast. She meant to give a large dinner. Three of a kind no longer frightened her, since any six guests bring three of a kind along with them. Four of a kind still did: four guests who all know each other, or four who are all strangers. She wanted as many chairs as possible, but not one chair more than she could fill without that danger. Her address book was thick enough for any plan. So she gave the question to Alice and Oliver. What is the smallest party in which four of a kind can no longer be avoided?

"Twice as many as for three," said Oliver. "That is twelve." It was a guess, and the carpenter does not take guesses back.

## A name for the number

Before we look for a number, we give it a name. Suppose that we fear $s$ guests who all know each other, or $t$ guests who are all strangers. The **Ramsey number** $R(s,t)$ is the smallest number of guests for which one of the two is sure to happen, whatever the plan is. A red group belongs to $s$ and a blue group to $t$. In the last tale we found $R(3,3)=6$, and today we want $R(4,4)$.

Such a number always has two halves, and they are proved in different ways. "Six are enough" speaks of all plans, so it needs a reason. "Five are not enough" needs only one good plan, like the ring and the star. And once a party is large enough, each larger party is too, because it contains the smaller one.

Some of these numbers are easy. For $R(2,4)$ we fear two guests who know each other, or four strangers. Take four guests. Either two of them know each other, or nobody knows anybody, and then all four are strangers. So four guests are enough. Three strangers show that three are not. In the same way $R(2,t)=t$. And if we exchange the two colours, nothing changes but the names, so $R(3,4)=R(4,3)$.

## Two rooms

In the last tale we looked at one guest. We do the same again, but this time we let him do the work. The admiral stands in the doorway between two rooms. He sends each guest whom he knows into the red room, and each stranger into the blue room.

![Figure 1. The admiral divides the party. He has sorted eight guests, 3 and 5, and neither room is full enough yet. The ninth guest fills one of them.](figs/01-en.svg)

Let us try it with a smaller fear first: three who know each other, or four strangers. That is $R(3,4)$.

In the red room, two guests who know each other are enough for trouble, because both know the admiral, and he makes three. So the red room needs only a red pair or four strangers, and four guests are enough for that, since $R(2,4)=4$. In the blue room, three strangers are enough, because the admiral is a stranger to all of them, and he makes four. So the blue room needs only three of a kind, and six guests are enough, since $R(3,3)=6$.

Now invite $4+6=10$ guests. The admiral sorts the other nine. With at most 3 guests in the red room and at most 5 in the blue one he would have sorted only 8. So the red room has at least 4 guests, or the blue room has at least 6. Either way the trouble is there, and $R(3,4)\le10$.

The same words work for all $s$ and $t$. The red room needs one friend less, and the blue room one stranger less:

$$R(s,t)\le R(s-1,t)+R(s,t-1)$$

This also shows that for each fear some party is large enough. Each number is at most the sum of two earlier ones, and the first ones are $R(2,t)=t$ and $R(s,2)=s$. So all of them exist.

## A table that fills itself

With this rule we can write a table in which each cell is the sum of the cell above it and the cell on its left.

| | 2 strangers | 3 strangers | 4 strangers | 5 strangers |
|---|---:|---:|---:|---:|
| **2 friends** | 2 | 3 | 4 | 5 |
| **3 friends** | 3 | 6 | 10 | 15 |
| **4 friends** | 4 | 10 | 20 | 35 |
| **5 friends** | 5 | 15 | 35 | 70 |

If you turn your head to one side, you see Pascal's triangle from Chapter 3. This is no accident, since Pascal's triangle grows by the same rule.

![Figure 2. Each cell is the sum of the cell above it and the cell on its left. The table says how many guests are surely enough.](figs/02-en.svg)

For four of a kind the table says 20. So twenty guests are enough, and the carpenter could not be asked for more than nineteen chairs. But "at most 20" is not "20". The admiral was generous, because he always reckoned with the worst case in both rooms at once. Can that happen?

## Nine guests and half a line

Look at the 10 in the table once more. Could nine guests already be enough for three friends or four strangers? Suppose that somebody has a plan for nine which avoids both. Each guest has 8 lines. With four red lines he would have four guests in his red room, and with six blue lines six in his blue room, and we know what follows then. So each guest has at most 3 red and at most 5 blue lines, and as there are 8 in all, he has exactly 3 and 5.

Now all nine guests report their red lines: $9\cdot3=27$ line ends. But each line has two ends, so the number of ends must be even. In such a plan there would be thirteen and a half red lines. So there is no such plan, and $R(3,4)\le9$.

![Figure 3. On the left: each of nine guests would need three red lines, and 27 ends cannot be joined in pairs. On the right: a plan for eight guests. Neighbours and opposite guests know each other.](figs/03-en.svg)

Eight are not enough, as the right side of Figure 3 shows. In that plan friends sit 1 or 4 chairs apart. The friends of chair 0 sit on 1, 4 and 7, and these three are 2 or 3 chairs apart, so they are strangers to each other. That holds at each chair, so there are no three friends.

Strangers sit 2 or 3 chairs apart. Four strangers would leave four gaps round the table, each of at least 2 chairs, and together the gaps are 8. So each gap would be exactly 2, like the chairs 0, 2, 4 and 6. But 0 and 4 sit opposite, and they know each other. So there are no four strangers either, and $R(3,4)$ is 9.

The 10 has come down by one, and for four of a kind this helps twice:

$$R(4,4)\le R(3,4)+R(4,3)=9+9=18$$

## Seventeen chairs

Eighteen guests are enough. For all we know, seventeen could be enough too, or twelve, as Oliver had said. To answer this we need the other half: one plan.

Seventeen chairs stand around a table, with the numbers 0 to 16. Two guests know each other if they sit $1$, $2$, $4$ or $8$ chairs apart, counted the shorter way round. All other pairs are strangers.

![Figure 4. The plan for seventeen. On the left are the red lines of chair 0, and on the right all red lines. The pairs without a line are strangers.](figs/04-en.svg)

Must we test all groups of four? There are 2380 of them. But this table looks the same from each chair. If there were four friends somewhere, we could turn the table until one of them sat on chair 0. So it is enough to look at the friends of chair 0. They sit on $1$, $2$, $4$, $8$, $9$, $13$, $15$ and $16$. Do three of these eight know each other?

![Figure 5. The friends of chair 0, in the order of their chairs, and who of them know each other. Chairs 4 and 13, for example, are 8 apart the shorter way.](figs/05-en.svg)

In Figure 5 each of the eight has a line to both neighbours in the drawing, and one line across. A trio would need three lines that close up. Two lines along the ring lead to the next dot but one, and no line across is as short as that. No dot has two lines across. So there is no trio here, and no four friends anywhere at the table.

And four strangers? For them there is a trick: everybody moves. The guest on chair 1 goes to chair 3, the one on chair 2 to chair 6, and so on. Chair $x$ goes to chair $3x$, and after 16 we count on from 0, so chair 6 goes to 18, which is chair 1. One chair further before the move is three chairs further after it. So each distance becomes three times as large.

| Distance before | 1 | 2 | 4 | 8 | 3 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Three times as large | 3 | 6 | 12 | 24 | 9 | 15 | 18 | 21 |
| The shorter way round | 3 | 6 | 5 | 7 | 8 | 2 | 1 | 4 |

No distance becomes 0, so no two guests land on one chair. The four distances of friends turn into the four of strangers, and the other way round. After the move four strangers would sit like four friends, and there are no four friends at this table.

Both halves are complete, and the number is known:

$$R(4,4)=18$$

The admiral, who had stood in the doorway all this time, heard about it and was pleased:

::: {.verse}
**The Admiral in the Doorway**

| He stood where the one room looks into the other,
|     And sorted the guests with his hand.
| "The red, if we've met, and the blue, if we haven't.
|     A party's a thing to command."
|
| If three in the red room are known to each other,
|     He'll step in, and that will be four.
| If three in the blue room are strange to each other,
|     He's strange to them too, at the door.
|
| "And what if there aren't enough guests in the rooms, then?"
|     "Then ask a few more to the feast.
| As soon as I've eighteen, the doorway included,
|     You'll find four alike there, at least."
:::

The hostess wrote "17" on the line of the form, and then "with cushions".

## And five of a kind?

"Then for five," said Oliver, "it will be some number with a little more work." The professor, who was looking for his other glove, said that people had been doing that little work for a lifetime, and that nobody knew the number.

| Of one kind | Smallest number of guests |
|---|---|
| 3 | 6 |
| 4 | 18 |
| 5 | between 43 and 46 (survey of 2026) |
| 6 | between 102 and 160 (survey of 2026) |

There is a plan for 42 guests without five of a kind, and there is a proof that 46 guests are enough. These two we take on trust, and the history note says where the reasons are. Why not ask a computer about the plans in between? For 43 guests there are 903 lines, so there are $2^{903}$ plans, a number with 272 digits. After a billion years, with a billion plans in each second, a machine would have seen a number of plans with 26 digits. Good programs throw away many plans at one stroke, but for five of a kind this has not been enough so far.

## The road so far

![Figure 6. Two halves make a number.](figs/06-en.svg)

The seventeen chairs arrived with their cushions. But a letter from the family arrived too. They would all like to come next Thursday, and the hostess turned pale. A cousin is not a friend whom one has chosen, and he is not a stranger either. Her two colours had no line for him. Is there still a number that is large enough, when there are three colours? That is the next story.

## The mathematical secret

> **Definition.** The **Ramsey number** $R(s,t)$ is the smallest $n$ such that each colouring of the lines of $K_n$ with red and blue has $s$ points with all lines red or $t$ points with all lines blue.
>
> **Small cases.** $R(2,t)=t$ and $R(s,t)=R(t,s)$.
>
> **Theorem.** For $s,t\ge3$ all these numbers exist, and
> $$\begin{gathered}R(s,t)\le R(s-1,t)+R(s,t-1),\\ R(s,t)\le\binom{s+t-2}{s-1}.\end{gathered}$$
>
> **Proof.** Take as many points as the right side of the first line says, and let $v$ be one of them. The other points form a red and a blue set, by the colour of their line to $v$. If the red set had fewer than $R(s-1,t)$ points and the blue set fewer than $R(s,t-1)$, there would be too few points. So one set is large enough, and $v$ completes the group. The second line holds for $s=2$ and for $t=2$, where both sides are $t$ or $s$. Each other binomial number is the sum of two earlier ones, by the rule of Pascal's triangle, so the second line follows from the first.
>
> **Known values.** $R(3,3)=6$, $R(3,4)=9$, $R(4,4)=18$.

How to read the signs: $\binom{s+t-2}{s-1}$ is the number of ways to choose $s-1$ things out of $s+t-2$. For $s=t=4$ it is $\binom63=20$. To prove that $R(s,t)\le n$, we must speak of all colourings of $K_n$. To prove that $R(s,t)>n$, one colouring of $K_n$ without the two groups is enough.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ramsey number | The number on the order form | Ask how large is large enough |
| Two halves | A reason for all plans, one plan for the other side | Know when a number is proved |
| Split at one guest | The admiral in the doorway | Make a large question out of two smaller ones |
| Table of sums | Pascal's triangle on its side | Find a number that is surely enough |
| Counting line ends | Thirteen and a half red lines | Make a bound better by one |
| Plan in a circle | Seventeen chairs that all look the same | Show that a smaller party is not enough |

## Think about it

1. Fill in one more cell of the table: how many guests are surely enough for three friends or six strangers? The true number is 18. Does that contradict your cell?
2. It is known that $R(4,5)=25$. What does the rule of the two rooms say about $R(5,5)$?
3. Oliver paints the plan for eight guests again, and now only neighbours know each other. What goes wrong?

::: {.answers}
**Answers.** 1. The cell above is 6, the row with two friends, and the cell on the left is 15. The sum is 21. There is no contradiction, because the table says only "at most 21". 2. $R(5,5)\le25+25=50$. The bound 46 of the survey is better, and it needed much more work. 3. Without the opposite pairs, every second guest is a stranger to the others: chairs 0, 2, 4 and 6 are four strangers.
:::

## History notes

**If the visitors from space ask.** The Hungarian mathematician Paul Erdős liked to explain with a story how hard these numbers are. Visitors from another world threaten to destroy the earth in a year, unless we tell them the number for five of a kind. Then, he said, we should put all the best minds and all the fastest computers to work, and we could probably find it. But if they ask for six of a kind, we have no choice but to attack them first. In 2024 Vigleik Angeltveit and Brendan McKay brought the bound for five down to 46, with a large computer calculation that each of them programmed separately. In the survey of April 2026 the number for five is still open, between 43 and 46.

*Source: R. L. Graham and J. H. Spencer, "Ramsey Theory", Scientific American, July 1990; V. Angeltveit and B. D. McKay, "R(5,5) ≤ 46", arXiv:2409.15709, 2024; S. P. Radziszowski, "Small Ramsey Numbers", Electronic Journal of Combinatorics, DS1, revision 18, 24 April 2026.*
