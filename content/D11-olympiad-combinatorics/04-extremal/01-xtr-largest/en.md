---
title: Sweets round the Table
form: 2
quote: "It is no use sharing fairly if nobody is watching."
by: "Professor Abel, to the cat"
---

At the far end of the arcade, where the pier stops and the sea begins, there is a hall with a mast in it. The mast goes up through a hole in the glass roof and comes out among the gulls. There is no ship. The sailor who looks after the mast says that the ship was only there to hold it up, and that the floor does this just as well.

Beside the mast stands a round table with eight chairs. On its edge somebody has painted one sentence: *Each child shall have the mean of its two neighbours.* This means that you add what the child on your left has to what the child on your right has, and you take half of it. If your neighbours have $2$ and $4$ sweets, you must have $3$.

Six children from the beach were already sitting there. Alice and Oliver took the last two chairs. The sailor put a sack of sweets in the middle and a big knife beside it, since he had nothing against half a sweet. Tea would be served, he said, as soon as the sentence was true at all eight chairs at once.

![Figure 1. The table with the eight chairs. The sentence asks for the same thing at each chair.](figs/01-en.svg)

So how many sweets can each child have? And can one child have more than another? If you want to try it before you read on, put eight cups in a ring and share out dry beans. Check all eight cups at the end, also the one with which you began.

## Oliver builds a stair

Oliver began at his own chair and went round to the right. He gave out one sweet, then two, then three, and so on up to eight. It looked good. The child with $4$ sat between $3$ and $5$, and half of $8$ is $4$. The child with $7$ sat between $6$ and $8$, and that was right too. Then he came back to his own chair. He had $1$ sweet, and his neighbours had $8$ and $2$, so he should have had $5$.

A stair that is bent into a ring has one step from the top straight down to the bottom. So he built a hill, up on one side and down on the other. Then he made the top of the hill flat.

| Sweets, once round the table | Where it fails | What the sentence asks for there |
|---|---|---|
| 1, 2, 3, 4, 5, 6, 7, 8 | at the 1 and at the 8 | 5 and 4 |
| 1, 2, 3, 4, 5, 4, 3, 2 | at the 1 and at the 5 | 2 and 4 |
| 1, 2, 3, 4, 4, 4, 3, 2 | at the 1 and at the two outer 4s | 2, and 3½ twice |

![Figure 2. Oliver's stair, his hill and his flat hill. The chairs at which the sentence fails have a thick ring.](figs/02-en.svg)

Each repair left trouble at the $1$ and put new trouble somewhere else. Oliver could have gone on until supper, and three failures do not show that a fourth try must fail. But Alice had been looking at the places where it went wrong, and they had something in common. There was always trouble at a biggest heap, and there was always trouble at a smallest heap. In the middle of the slope everybody was happy.

## Whom to ask first

So Alice did not begin at chair one. She asked all eight children who had the most.

This is a question that always has an answer here. Go once round the table and remember the biggest heap so far, and after eight chairs you have it. Perhaps two children have the same number and nobody has more. Then take either of them.

Suppose that the child with the most has $12$ sweets. The sentence on the table says that its two neighbours have $24$ together. And now look at what these two neighbours can have.

| Left | Right | Together | Is it possible? |
|---:|---:|---:|---|
| 10 | 14 | 24 | No, 14 is more than the most |
| 11 | 13 | 24 | No, 13 is more than the most |
| 12 | 12 | 24 | Yes |
| 13 | 11 | 24 | No, 13 is more than the most |

If one neighbour had even a quarter of a sweet less than $12$, the other one would need a quarter more than $12$, and nobody has that. So both neighbours have exactly $12$.

![Figure 3. The child with the most and its two neighbours. Together the two need 24, and no heap goes above the line at 12.](figs/03-en.svg)

But then each of these neighbours is a child with the most as well. So we can ask it the same question, and its neighbours have $12$ too. From chair to chair the $12$ goes round the whole table until it meets itself on the other side. All eight children have the same number.

![Figure 4. From one child with the most, the same number spreads to both sides. After four steps it has reached all eight chairs.](figs/04-en.svg)

The number $12$ was not important. Whatever the biggest heap is, its neighbours must have just as much. And the other half of the answer is quickly checked: if all have the same, then each child has the mean of its neighbours. Three sweets each will do, which makes $24$ for the table, or five each, or half a sweet each. Oliver had been looking for a clever arrangement, and there is none.

::: {.verse}
**The Heap That None Could Beat**

| I asked a middle heap to say
|     What either side had got.
| "One side has more. The other way
|     Has less. And that's the lot."
|
| I asked the heap that none could beat
|     What either side could hold.
| "If one had less, the other seat
|     Would beat me," I was told.
|
| "So both have just as much as I.
|     Now ask the next in turn."
| And round I went, and by and by
|     There was no more to learn.
:::

While the kettle was being fetched, Oliver wrote the trick on the empty sack, in three lines. First choose something that you can compare, for example the number of sweets. Then say why there is a largest one or a smallest one. Then look at that one, and see what the rule forces there. The professor added the name that this has in books, the **extremal principle**. "Extremal" means: at the far end, where nothing goes beyond.

## When nobody has the most

The second line on the sack is the one that people forget. Is there always a largest one? For eight heaps yes. But outside the hall, along the whole front of the sea, runs a bench, and the sailor maintains that it has no end on either side. Put a child on it at each place, and let each child have one sweet more than the child on its left. Somewhere the heaps are $1$, $2$, $3$, $4$, and the child with $3$ is happy, for it sits between $2$ and $4$. All are happy, as far as one can see. To the left of the $1$ sits a child with $0$, and then come children who owe sweets, first one, then two. A debt is a number below $0$: the child who owes two sweets has the number $-2$.

![Figure 5. A piece of the endless bench. Each child has the mean of its neighbours, and no two have the same.](figs/05-en.svg)

The sentence is true at each place, and yet no two children have the same. What has become of the proof? It began with the child who has the most. On the bench each child has a neighbour who has more, so nobody has the most, and the proof fails at the first step.

Alice then made a list of the places where you may ask for a largest or a smallest one.

| Numbers | Is there a largest? | Is there a smallest? |
|---|---|---|
| Finitely many, such as eight heaps | Yes | Yes |
| All whole numbers from 0 up | No | Yes, it is 0 |
| 1, ½, ¼, ⅛ and so on without end | Yes, it is 1 | No, each has a half |
| All whole numbers, also those below 0 | No | No |

The second row is the most useful one. Take any collection of whole numbers from $0$ up, also an endless one, as long as it is not empty. It has a smallest member. To see this, pick one of them, say $1000$. Only the numbers from $0$ to $999$ can be smaller, and these are finitely many. So start at $0$ and go up, and stop at the first number that belongs to the collection.

## The floor that has no wall

We can use this at once. Think of a floor of square tiles that goes on for ever on all sides. On each tile lies a whole number of sweets, $0$ or more, and no debts are allowed. Each tile has the mean of its four neighbours, those with a common side. May the numbers differ?

Here we cannot ask for the largest, for perhaps there is none. But there is a smallest, as we have just seen. Say it is $7$. The four neighbours have $28$ together, and none of them has less than $7$. If one had more, another would have less. So all four have $7$, and then their neighbours have $7$, and by steps from tile to tile we come to each tile of the floor. All tiles carry the same number.

![Figure 6. The smallest number on the endless floor. First the four neighbours must have it, and then the neighbours of these.](figs/06-en.svg)

If debts are allowed, the tiles can carry different numbers. Number the columns of the floor as the bench was numbered, and give each tile the number of its column. Then the tiles on the left and on the right add up to twice the number in the middle, and the tiles above and below are equal to it. The sentence is true at each tile, and the tiles are not all equal.

## The road so far

![Figure 7. The three steps of the extremal principle, and what they gave at the table.](figs/07-en.svg)

You recognise such a puzzle by two signs. There is a rule that compares each thing with its neighbours. And there is a reason for a largest or a smallest one. In the middle of a row such a rule says little, because one neighbour may have less if the other has more. At the largest heap no neighbour can have more, and so none can have less.

Then the tea came, and it was shared out quite equally, by a method that the sailor did not explain. Alice leaned back and looked up into the glass roof. From the mast ropes ran to all sides, and she followed one with her eyes as far as the next post, and from there another one. If at least three ropes end at each post, can one always find a round trip that comes home without using a post twice?

## The mathematical secret

> **The extremal principle.** (1) Choose a quantity that can be compared. (2) Say why a largest or a smallest one exists. (3) Look at this extreme one, and use that nothing goes beyond it.
>
> **Why it exists.** A finite collection of numbers that is not empty has a largest and a smallest member. A collection of whole numbers from $0$ up that is not empty has a smallest member, even if it is endless.
>
> **At the table.** Let $M$ be the largest number, and let $a$ and $b$ be its neighbours. Then
>
> $$\frac{a+b}2=M,\qquad a\le M,\qquad b\le M,$$
>
> so $a=b=M$. Step by step all numbers are equal to $M$.

How to read the signs: $a\le M$ says that $a$ is at most $M$. If $a$ were smaller than $M$, then $b=2M-a$ would be larger than $M$, and this is not allowed. For the smallest number $m$ we turn the signs round. Then the neighbours are at least $m$, and so they are equal to $m$.

## Alice's notebook

| What I know | What I ask | Take care |
|---|---|---|
| Finitely many things | The largest or the smallest, as I like | Two can share the first place. Take either |
| Whole numbers from 0 up, also endlessly many | Only the smallest | There need not be a largest |
| An endless row with debts, or with ever smaller parts | First whether there is an extreme one at all | If there is none, the proof fails at the first step |
| A rule about neighbours | What it says at the extreme place | Go on from neighbour to neighbour, and check that you come everywhere |

## Think about it

1. Eight children sit in a row and not in a ring. The sentence holds for the six in the middle, and the two at the ends have no rule. Must all have the same? Where can the child with the most sit?
2. In a bag there are some whole numbers, at least one and only finitely many, and all are larger than $0$. Somebody says that each number in the bag is the sum of two numbers from the bag, and the two may be equal. Can that be true? And what if numbers below $0$ may be in the bag?
3. Ten lighthouses are joined by paths, and you can walk from each to each. Each lighthouse has the mean of the lamps of all its neighbours. Must all have the same number of lamps? Where do you need the word "ten", and where the sentence about walking?

::: {.answers}
**Answers.** 1. No. Heaps of $1$, $2$, $3$ and so on up to $8$ are allowed now. But a child with the most always sits at an end as well. For if it sits in the middle, its neighbours have the same, and so on until you reach an end. 2. It cannot be true. Look at the smallest number in the bag. The two numbers that add up to it are at least as large as it is. So their sum is at least twice the smallest number, and this is too much. With numbers below $0$ it is possible: take $-2$, $-1$, $1$ and $2$. Then $-2=(-1)+(-1)$, $-1=(-2)+1$, $1=2+(-1)$ and $2=1+1$. 3. Yes. Because there are ten, a largest number exists. Its neighbours cannot have more, so they have the same. Because you can walk from each to each, this reaches all ten. If the lighthouses fell into two groups without a path between them, each group could have a number of its own.
:::

## History notes

**A stair that must end.** In Book VII of his *Elements*, Euclid shows that each composite number is measured by some prime number, which means that a prime divides it. He takes a divisor. If it is not prime, he takes a divisor of this divisor, and so on. If no prime ever came, he says, there would be an endless sequence of numbers, each less than the one before, "which is impossible in numbers". David Joyce writes in his edition that Euclid uses a principle here without stating it: a decreasing sequence of numbers is finite. This is the reason why Alice may always ask for the smallest whole number.

*Source: Euclid, Elements, Book VII, Proposition 31, with the guide of David E. Joyce, Clark University, opened on 1 January 2027.*
