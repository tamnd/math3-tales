---
title: The Queue for the Ferry
form: 2
quote: "I was here before him, and I was taller than him then, too."
by: "The fourth person in the queue, to the man with the camera"
---

On Tuesday morning ten people stood on the landing in a row, and not one of them would move.

The mechanic had come over with the ferry and had gone up to the lamp, so the ferry had to wait, and the ten had to wait too. Just then a man with a camera came down the path. The Head Office had sent him, because it wanted a new stamp to praise the race. The stamp was to show four people who make a **stair**: from left to right each is taller than the one before, or from left to right each is shorter.

"They need not stand side by side," said the man with the camera. "I paint out the others." But they had to keep their order, and nobody would change places, because on the ferry the first ones get the seats at the window.

Gurrisk did not like to ask twice. Was there a stair of four in the queue already? And if not, would he have to wait for a better queue?

Oliver measured everybody against a post, and no two were equally tall. That will be important. Alice gave the number 1 to the smallest person, 2 to the next, and 10 to the tallest. The first person in the queue stood on the left, and the numbers from left to right were

$$4,\;7,\;2,\;9,\;5,\;1,\;8,\;3,\;10,\;6.$$

![Figure 1. The queue. The numbers give the order of the heights, from 1 for the smallest to 10 for the tallest. Is there a stair of four?](figs/01-en.svg)

If you like, look for it before you read on.

There is one. The people with the numbers 4, 7, 9 and 10 stand in this order, and they rise. For a falling stair one finds 7, 5, 3, but that is only three.

![Figure 2. A rising stair of four and a falling stair of three. The people between them are not moved, only left out.](figs/02-en.svg)

## Oliver makes a mess

So today it was easy, and Gurrisk was pleased. But was it luck? Ten people can stand in a row in $10!=3\,628\,800$ ways (the sign and the rule are from Chapter 2), and in each row there are $210$ groups of four. Oliver was sure that a clever person could mix ten numbers so well that no stair of four was left. He wrote on the boards of the landing with chalk.

| Oliver's idea | His row | The stair that Alice found |
|---|---|---|
| Tall, small, tall, small | 10, 1, 9, 2, 8, 3, 7, 4, 6, 5 | 10, 9, 8, 7 falls |
| From the middle outwards | 5, 6, 4, 7, 3, 8, 2, 9, 1, 10 | 5, 6, 7, 8 rises |
| With his eyes shut | 4, 2, 8, 5, 7, 1, 9, 3, 10, 6 | 2, 5, 7, 9 rises |

He had tidied many things in his life. This was the first time that he wanted disorder, and he could not get it.

::: {.verse}
**The Tidy Mess**

| He mixed them up, he mixed them down,
|     He mixed them left and right,
| And Alice came and looked at it
|     And found a stair in sight.
|
| "Then I shall mix the mix," he said,
|     And chalked another line.
| The captain slipped upon the chalk
|     And sat down on the nine.
:::

## A card with two numbers

To look through all groups of four in all rows is no work for a morning. Alice did something else. She gave each person a card with two numbers. She called them *Up* and *Down*.

Up says how many people are in the longest rising stair that *ends* with this person, who is counted too. Down says the same for the falling stairs.

The first person, number 4, has nobody before him. He is a stair of one all by himself, so his card is $(1,1)$. Then comes 7, who is taller than 4. The stair 4, 7 rises and has two people, so her Up is 2, and her Down is 1. Then comes 2. Nobody before him is shorter, so his Up is 1. But 4 and 7 are taller, and with either of them he makes a falling stair of two, so his Down is 2.

The fourth person is 9. Must we look through all the stairs again? No. In a rising stair that ends with 9, somebody shorter comes just before her, and up to that person the stair has at most as many people as that person's Up says. So we look for the largest Up among the shorter people before her, and add 1. The people 4, 7 and 2 have the Ups 1, 2 and 1. The largest is 2, so the Up of 9 is 3, and the stair is 4, 7, 9. Nobody before her is taller, so her Down is 1.

| Height | 4 | 7 | 2 | 9 | 5 | 1 | 8 | 3 | 10 | 6 |
|---|---|---|---|---|---|---|---|---|---|---|
| Up | 1 | 2 | 1 | 3 | 2 | 1 | 3 | 2 | 4 | 3 |
| Down | 1 | 1 | 2 | 1 | 2 | 3 | 2 | 3 | 1 | 3 |

![Figure 3. The queue with its cards. The upper number is Up, the lower number is Down.](figs/03-en.svg)

It is worth making one or two of these cards yourself. Then look at all ten. Do you notice anything about them?

## No two cards are the same

All ten cards are different. That is not a property of this queue. It must be so in each queue where the heights are different, and the reason is short.

Take any two people in the queue. One of them comes later. The later one is taller than the earlier one, or shorter, because no two are equally tall.

Suppose that the later one is taller. Take the longest rising stair that ends with the earlier one. The later one can stand at its end, and it becomes longer by one. So the later one has a larger Up. Suppose that the later one is shorter. Then the same is true of the falling stairs, and the later one has a larger Down.

So the two cards differ in at least one number. Look at 7 and 5, for example. Both have an Up of 2. But 5 comes later and is shorter, and so the Down goes from 1 to 2.

![Figure 4. Two people, one before the other. If the later one is taller, Up grows. If the later one is shorter, Down grows.](figs/04-en.svg)

## The wall again

Now suppose that somewhere there is a queue of ten without a stair of four. Then no Up in it is more than 3, and no Down is more than 3. Each card has one of three numbers above and one of three numbers below, and this gives $3\cdot3=9$ cards.

Nine. Gurrisk looked up the hill, to where the wall stood with its three rows of three.

There are ten people and only nine cards. So by the principle of Thursday two people have the same card. But no two cards are the same! There can be no such queue. In each row of ten people with different heights there is a rising stair of four or a falling stair of four.

![Figure 5. The wall of the nine cards with the queue of this morning. Nine people fill all nine holes, and the tallest needs a card with a 4.](figs/05-en.svg)

In the queue of this morning the nine cards with numbers up to 3 are really all used, and number 10 stands outside with $(4,1)$. He is not the last in the queue. Number 6 comes after him and has the card $(3,3)$. The cards even know who belongs to the stair. Number 10 has an Up of 4, so there is a shorter person before him with an Up of 3. That is 9. (It could also be 8.) Before 9 there is a shorter person with an Up of 2, and that is 7. Before 7 there is 4, with an Up of 1. Read backwards, this is the stair 4, 7, 9, 10.

## Nine can do it

Oliver was not beaten yet. He wiped the boards and tried it with nine numbers instead of ten. This time he thought before he wrote:

$$3,\;2,\;1,\quad6,\;5,\;4,\quad9,\;8,\;7.$$

There are three groups. Inside a group it only falls, so a rising stair can take one person from each group, and that makes three at most. From one group to the next it only rises, so a falling stair must stay in one group, and that makes three again. No stair of four! For nine people a stair of three is still certain, but a stair of four cannot be promised. Ten is the smallest number that is enough for it.

He was so proud that he called the captain, who came ashore and stood at the end of the chalk row to see it better. That made ten. Nobody could say how tall a chalk 7 is, but it did not matter. If the captain is taller than the 7 beside him, then 3, 6, 7 and the captain rise. If he is shorter, then 9, 8, 7 and the captain fall.

![Figure 6. Nine people without a stair of four. Whoever comes as the tenth, taller or shorter than the last one, completes a stair.](figs/06-en.svg)

## Longer queues

The number 3 was only the size of the wall. Take a queue in which at most 2 people rise and at most 3 fall. Then the upper number of a card is 1 or 2, and the lower one is 1, 2 or 3. This gives $2\cdot3=6$ cards, and so there are at most six people. Among seven people, three rise or four fall.

It is the same with other numbers. Let a queue have no rising stair of more than $r$ people and no falling stair of more than $s$. Then there are $r\cdot s$ possible cards, and so there are at most $rs$ people. With one person more, $rs+1$, there is a rising stair of $r+1$ or a falling stair of $s+1$.

If both stairs are to have the same length, the wall is a square.

| People in the queue | Because | A stair of at least |
|---|---|---|
| 5 | $2\cdot2+1$ | 3 |
| 10 | $3\cdot3+1$ | 4 |
| 17 | $4\cdot4+1$ | 5 |
| 26 | $5\cdot5+1$ | 6 |
| 101 | $10\cdot10+1$ | 11 |

One might expect that a hundred people make a very long stair, but the promise grows slowly. For $n$ people it is $\lceil\sqrt n\,\rceil$, with the ceiling of Saturday: the smallest whole number that is not below the square root of $n$. For $n=10$ the square root is about $3.16$, and its ceiling is 4. Many queues have a longer stair. But for each number of people there is also a queue in which no stair is longer than promised. For a hundred people one takes ten falling groups of ten, as Oliver took three groups of three.

## The road so far

![Figure 7. The road of this tale. A question about four people became a question about two cards.](figs/07-en.svg)

The man with the camera took his picture of 4, 7, 9 and 10, and they could stay where they were. Gurrisk collected the cards, and on the back of the last one he found a verse.

::: {.verse}
**Two Numbers on a Card**

| If you are taller than the one
|     Who stood before you there,
| Then you can stand upon his steps
|     And make a longer stair.
|
| If you are shorter, you go down
|     One step below his own.
| So one of your two numbers grows:
|     Your card is yours alone.
|
| Nine cards have numbers up to three,
|     But ten are standing here.
| So one of them must hold a four,
|     And there the stair is clear.
:::

The ferry left with ten people, and Gurrisk waved until it was small. Then he stood for a while and looked at the empty landing. Four out of ten, eleven out of a hundred and one: with more people there was more order. What if somebody came after the last one, and after that one somebody again, and the queue had no end?

## The mathematical secret

> **Stairs in a row of numbers.** A subsequence of $a_1,\dots,a_N$ is made by leaving out some of the numbers and keeping the order of the others. It is increasing if each number in it is larger than the one before, and decreasing if each is smaller.
>
> **The theorem of Erdős and Szekeres.** Let $r,s\ge1$ be whole numbers. In each sequence of $rs+1$ different real numbers there is an increasing subsequence of length $r+1$ or a decreasing subsequence of length $s+1$.
>
> **The cards.** Let $u_i$ and $d_i$ be the lengths of the longest increasing and the longest decreasing subsequence that end with $a_i$. If $i<j$, then $u_i<u_j$ or $d_i<d_j$. So all pairs $(u_i,d_i)$ are different.
>
> **It cannot be better.** For $rs$ numbers the theorem is false.

How to read the signs: $a_i$ is the number at place $i$, and $N$ is how many numbers there are. The pair $(u_i,d_i)$ is the card with Up and Down. The length of a subsequence is how many numbers it has. For $r=s=3$ this is the queue of ten people.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Stair | Four people, the others painted out | To see order in a row |
| Card with Up and Down | The longest stairs that end with me | To turn a person into a pair of numbers |
| Different cards | The later one is taller or shorter | To know that nobody shares |
| Wall of cards | Three rows of three | To count the possible cards |
| Oliver's nine | 3 2 1, 6 5 4, 9 8 7 | To show that nine are too few |
| Square root of $n$ | A square wall | To say how long the stair must be |

## Think about it

1. Make the cards for the row 3, 1, 4, 5, 9, 2, 6. How long is the longest rising stair, and which people can be in it?
2. How many people with different heights must stand in a queue, so that surely four of them rise or five of them fall? Give a queue with one person less in which neither happens.
3. The argument needed different heights. What goes wrong if two people are equally tall? Give a queue of ten that has not even a stair of two.

::: {.answers}
**Answers.** 1. The cards are $(1,1)$, $(1,2)$, $(2,1)$, $(3,1)$, $(4,1)$, $(2,2)$ and $(4,2)$. The longest rising stair has four people, for example 3, 4, 5, 9 or 1, 4, 5, 6. Everybody except 2 can be in such a stair. 2. Thirteen, because $r=3$ and $s=4$ give $3\cdot4+1$. With twelve it can be avoided by three falling groups of four: 4, 3, 2, 1, then 8, 7, 6, 5, then 12, 11, 10, 9. 3. If the later one is as tall as the earlier one, neither stair gets longer, and two people can have the same card. Ten people of one height all have the card $(1,1)$, and there is no stair of two.
:::

## History notes

**Five points and a wedding.** A group of young friends in Hungary met to solve problems, and one day Esther Klein brought this one. Take five points in the plane, no three of them on a line. Then there are always four that are the corners of a quadrilateral without a dent. George Szekeres and Paul Erdős asked how many points one needs for more corners, and in their paper of 1935 they also proved the theorem of this tale. Esther Klein and George Szekeres married in 1937, and so Erdős called it the Happy Ending problem. The proof with the two numbers was published by Abraham Seidenberg in 1959.

*Source: P. Erdős and G. Szekeres, "A combinatorial problem in geometry", Compositio Mathematica 2 (1935), 463 to 470; MacTutor History of Mathematics, "George Szekeres"; S. Ault and B. Shemmer, "Erdős-Szekeres Tableaux" (arXiv:1407.0579), for the proof of Seidenberg.*
