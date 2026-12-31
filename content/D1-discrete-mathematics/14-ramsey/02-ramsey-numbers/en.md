---
title: Eighteen Guests
form: 2
quote: "An admiral is somebody who can fill two rooms without taking a seat in either."
by: "Oliver, from behind the coats"
---

The order form of the carpenter had only one line, and the line said: "Number of chairs."

On the second Thursday the hostess had been looking at it since breakfast. She meant to give a large dinner. Three of a kind no longer frightened her, since any six guests bring three of a kind along with them. Four of a kind still did: four guests who all know each other, or four who are all strangers. She wanted as many chairs as possible, but not one chair more than she could fill without that danger. In her thick address book one could find guests for any plan. So the question was a question for Alice and Oliver. What is the smallest party in which four of a kind can no longer be avoided?

"Twice as many as for three," said Oliver. "That is twelve." It was a guess, and the carpenter does not take guesses back.

## A name for the number

Before we look for a number, we give it a name. Suppose that we fear $s$ guests who all know each other, or $t$ guests who are all strangers. The **Ramsey number** $R(s,t)$ is the smallest number of guests for which one of the two is sure to happen, whatever the plan is. A red group belongs to $s$ and a blue group to $t$. In the last tale we found $R(3,3)=6$, and today we want $R(4,4)$.

Such a number always has two halves, and they are proved in different ways. "Six are enough" speaks of all plans, so it needs a reason. "Five are not enough" needs only one good plan, like the ring and the star. And once a party is large enough, each larger party is too, because it contains the smaller one.

Some of these numbers are easy. For $R(2,4)$ we fear two guests who know each other, or four strangers. Take four guests. Either two of them know each other, or nobody knows anybody, and then all four are strangers. So four guests are enough. Three strangers show that three are not. In the same way $R(2,t)=t$. And if we exchange the two colours, nothing changes but the names, so $R(3,4)=R(4,3)$.

## Two rooms

In the last tale we looked at one guest. We do the same again, but this time we let him do the work. The admiral stands in the doorway between two rooms. He sends each guest whom he knows into the red room, and each stranger into the blue room.

![Figure 1. The admiral divides the party. He knows everybody in the red room and nobody in the blue one.](figs/01-en.svg)

Let us try it with a smaller fear first: three who know each other, or four strangers. That is $R(3,4)$.

In the red room, two guests who know each other are enough for trouble, because both know the admiral, and he makes three. So the red room needs only a red pair or four strangers, and four guests are enough for that, since $R(2,4)=4$. In the blue room, three strangers are enough, because the admiral is a stranger to all of them, and he makes four. So the blue room needs only three of a kind, and six guests are enough, since $R(3,3)=6$.

Now invite $4+6=10$ guests. The admiral sorts the other nine. If the red room had at most 3 guests and the blue room at most 5, there would be at most 8. So one of the rooms is full enough, and $R(3,4)\le10$.

The same words work for all $s$ and $t$. The red room needs one friend less, and the blue room one stranger less:

$$R(s,t)\le R(s-1,t)+R(s,t-1)$$

This also answers a doubt that we have not said aloud. Perhaps for some fear no party is large enough? But each number is at most the sum of two earlier ones, and the first ones are $R(2,t)=t$ and $R(s,2)=s$. So all of them exist.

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

Look at the 10 in the table once more. Could nine guests already be enough for three friends or four strangers? Suppose that somebody has a plan for nine which avoids both. Each guest has 8 lines. With four red lines, the red room would be full enough. With six blue lines, the blue room would be. So each guest has at most 3 red and at most 5 blue lines, and as there are 8 in all, he has exactly 3 and 5.

Now all nine guests report their red lines: $9\cdot3=27$ line ends. But each line has two ends, so the number of ends must be even. In such a plan there would be thirteen and a half red lines. So there is no such plan, and $R(3,4)\le9$.

![Figure 3. On the left: each of nine guests would need three red lines, and 27 ends cannot be joined in pairs. On the right: a plan for eight guests. Neighbours and opposite guests know each other.](figs/03-en.svg)

Eight are not enough, as the right side of Figure 3 shows. There are no three friends in that plan and no four strangers. So $R(3,4)$ is 9. And the 10 has come down by one, which helps us with four of a kind twice:

$$R(4,4)\le R(3,4)+R(4,3)=9+9=18$$

## Seventeen chairs

Eighteen guests are enough. For all we know, seventeen could be enough too, or twelve, as Oliver had said. To answer this we need the other half: one plan.

Seventeen chairs stand around a table, with the numbers 0 to 16. Two guests know each other if they sit $1$, $2$, $4$ or $8$ chairs apart, counted the shorter way round. All other pairs are strangers.

![Figure 4. The plan for seventeen. On the left are the red lines of chair 0, and on the right all red lines. The pairs without a line are strangers.](figs/04-en.svg)

Must we test all groups of four? There are 2380 of them. But this table looks the same from each chair. If there were four friends somewhere, we could turn the table until one of them sat on chair 0. So it is enough to look at the friends of chair 0. They sit on $1$, $2$, $4$, $8$, $9$, $13$, $15$ and $16$. Do three of these eight know each other?

![Figure 5. The friends of chair 0, and who of them know each other: a ring of eight and four cross lines.](figs/05-en.svg)

In Figure 5 each of the eight has one line to the left in the ring, one to the right, and one across. A trio would need two neighbours of the ring with a common friend. Two lines of the ring reach a guest two places further on, and no cross line is as short as that. No guest has two cross lines. So there is no trio here, and no four friends anywhere at the table.

And four strangers? For them there is a pretty trick. Send the guest on chair $x$ to chair $3x$, and when you pass 16, go round again. The distances 1, 2, 4 and 8 turn into 3, 6, 12 and 24, and round the table these are 3, 6, 5 and 7: the distances of the strangers. Those distances turn into 9, 18, 15 and 21, which are 8, 1, 2 and 4 round the table. So this move exchanges friends and strangers. Four strangers would become four friends, and there are none.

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
| "And what if no three of that sort can be found, then?"
|     "Then ask a few more to the feast.
| As soon as I've eighteen, the doorway included,
|     You'll find four alike there, at least."
:::

The hostess wrote "17" on the line of the form, and then "with cushions".

## And five of a kind?

"Then for five," said Oliver, "it will be some number with a little more work." The professor, who was looking for his other glove, said that people had been doing that little work since before he was born, and that nobody knew the number.

| Of one kind | Smallest number of guests |
|---|---|
| 3 | 6 |
| 4 | 18 |
| 5 | between 43 and 46 (survey of 2026) |
| 6 | at least 102 (survey of 2026) |

There is a plan for 42 guests without five of a kind, and there is a proof that 46 guests are enough. These two we take on trust, and the history note says where the reasons are. Why does nobody ask a computer about the plans in between? For 43 guests there are 903 lines, so there are $2^{903}$ plans, a number with 272 digits. A machine that looks at a billion plans in each second would have seen, after a billion years, a number of plans with 26 digits. Good programs throw away many plans at one stroke, and that has settled some smaller cases. For five of a kind it has not been enough so far.

## The road so far

![Figure 6. Two halves make a number.](figs/06-en.svg)

The seventeen chairs arrived with their cushions. But a letter from the family arrived too. They would all like to come next Thursday, and the hostess turned pale. A cousin is not a friend whom one has chosen, and he is not a stranger either. The two colours of her pencil had no line for him. Is there still a number that is large enough, when there are three colours? That is the next story.

## The mathematical secret

> **Definition.** The **Ramsey number** $R(s,t)$ is the smallest $n$ such that each colouring of the lines of $K_n$ with red and blue has $s$ points with all lines red or $t$ points with all lines blue.
>
> **Small cases.** $R(2,t)=t$ and $R(s,t)=R(t,s)$.
>
> **Theorem.** For $s,t\ge3$ all these numbers exist, and
> $$\begin{gathered}R(s,t)\le R(s-1,t)+R(s,t-1),\\ R(s,t)\le\binom{s+t-2}{s-1}.\end{gathered}$$
>
> **Proof.** Take as many points as the right side of the first line says, and let $v$ be one of them. The other points form a red and a blue set, by the colour of their line to $v$. If the red set had fewer than $R(s-1,t)$ points and the blue set fewer than $R(s,t-1)$, there would be too few points. So one set is large enough, and $v$ completes the group. The second line follows because both tables have the same edge and grow by the same rule.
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
