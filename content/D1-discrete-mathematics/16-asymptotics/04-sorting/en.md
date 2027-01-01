---
title: Two Piles in Order
form: 2
quote: "I have a thousand piles, and each of them is in perfect order."
by: "Oliver, on the floor of the harbour office, at a quarter past two"
---

The box with the mooring slips had one weak side, and it was the bottom. On each slip stood the number of one boat, and there were a thousand of them. Now they lay all over the floor of the harbour office, face up, and the pilot wanted them back in the order of the numbers.

"Like cards in the hand," said Oliver. "You take one after the other and push it in where it belongs."

There is nothing wrong with that. The question of this chapter is what it costs. The pilot counted a look for each time that two slips are compared, because she can compare four pairs in a second, and so looks become seconds.

## One after the other

Oliver took the first eight slips and laid them in a row: 37, 80, 14, 58, 3, 94, 25, 42. The left part of the row is in order, and at the start this part is the 37 alone. The next slip is compared with its left neighbour. If the neighbour is larger, the two change places, and the slip meets its next neighbour. As soon as the neighbour is smaller, or there is none, the slip has found its place.

| Slip | It meets | Looks | Moves | The row in order |
|---|---|---:|---:|---|
| 80 | 37 | 1 | 0 | 37 80 |
| 14 | 80, 37 | 2 | 2 | 14 37 80 |
| 58 | 80, 37 | 2 | 1 | 14 37 58 80 |
| 3 | 80, 58, 37, 14 | 4 | 4 | 3 14 37 58 80 |
| 94 | 80 | 1 | 0 | 3 14 37 58 80 94 |
| 25 | 94, 80, 58, 37, 14 | 5 | 4 | 3 14 25 37 58 80 94 |
| 42 | 94, 80, 58, 37 | 4 | 3 | 3 14 25 37 42 58 80 94 |

Nineteen looks and fourteen moves. This way of working is called **insertion sort**. It is right because after each slip the left part is in order again, and it has one slip more. When the last slip is in, the left part is the whole row.

![Figure 1. The row before each new slip. The shaded part is in order, and the arrow shows where the next slip goes.](figs/01-en.svg)

## Fourteen quarrels

Alice drew the row as it had fallen, and below it the row in order, and she joined equal numbers by lines. Then she counted the places where two lines cross. There were fourteen, exactly as many as the moves.

![Figure 2. Each crossing is a pair that stood the wrong way round. There are fourteen.](figs/02-en.svg)

Two lines cross when the larger of two numbers stood on the left of the smaller one, for example 80 and 14. Such a pair is called an **inversion**. A move lets two neighbours change places who stood the wrong way round, and it does nothing to any other pair. So each move removes exactly one inversion. At the end there is none left, and therefore the number of moves is the number of inversions.

Each move needs a look before it. Besides these, each new slip needs at most one look more, the one at which it meets a smaller neighbour and stops. With eight slips that is at most seven, and here it was five.

Now for the thousand. How many pairs do they form? The first slip pairs with 999 others, and so on, and if we count each pair once there are $\frac{1000\cdot999}2=499\,500$. If the slips had fallen in exactly the wrong order, all of them would be inversions, and the pilot would compare for 34 hours and 41 minutes.

A row that has simply fallen is not so bad. But how bad is it? Take a row and read it backwards. A pair that stood wrong now stands right, and the other way round. So a row and its reverse share all the pairs between them, and on average each has half. With all orders equally likely, that is 249 750 inversions on average, more than 17 hours for the pilot. This is $\Theta(n^2)$, the boat with the square on its sail.

It was a quarter past one. Before dark, nobody can do 17 hours.

## Two piles

At the end of the wall stood two small piles that had not been in the box, with boats that are not in the books. The pilots of the east quay and of the west quay keep their slips in order, the smallest on top. In the east pile lay 12, 33, 61, 75 and in the west pile 7, 29, 48, 90. What does it cost to make one pile from two that are in order?

Alice looked at the two tops, 12 and 7. The smallest slip of all must be one of these two, because in each pile everything below the top is larger than the top. One look, and the 7 is found. She laid it down, and in the west pile the 29 was now on top. The same reason holds again for what is left.

| Look | East top | West top | Laid down |
|---:|---:|---:|---:|
| 1 | 12 | 7 | 7 |
| 2 | 12 | 29 | 12 |
| 3 | 33 | 29 | 29 |
| 4 | 33 | 48 | 33 |
| 5 | 61 | 48 | 48 |
| 6 | 61 | 90 | 61 |
| 7 | 75 | 90 | 75 |

After the seventh look the east pile is empty, and the 90 goes on without a look. Each look lays down one slip, and the last slip has nobody to be compared with. So two piles with $p$ and $q$ slips cost at most $p+q-1$ looks. This is called **merging**.

![Figure 3. Merging after two looks: the 7 and the 12 are down, and now 33 meets 29.](figs/03-en.svg)

::: {.verse}
**At the Gate**

| Two queues are standing at the gate,
| In each the small before the tall.
| Compare two heads, and not all eight,
| To find the smallest of them all.
|
| He goes. The next one steps ahead,
| And two heads are compared once more.
| When one queue ends, the other's head
| Leads all his people through the door.
:::

"If only the thousand lay in two piles that are in order," said Alice. "Then we should need at most 999 looks."

## Oliver makes piles in order

So Oliver was asked for two piles in order, 500 slips in each. He thought about how to make a pile of 500 in order, and found that two piles of 250 in order would do. For those he wanted piles of 125. He went on like this, and he split and split, and at a quarter past two a thousand slips lay singly on the floor, the desk, the stove and the stairs. Euclid sat on a slip that nobody needed yet.

"Finished," said Oliver. "I have a thousand piles, and each of them is in perfect order."

![Figure 4. A thousand piles, and none of them is wrong.](figs/04-en.svg)

The pilot opened her mouth and closed it again, for he was right. A pile with a single slip is in order, since there is no second slip that could be in the wrong place. And from piles in order one can make larger piles in order, by merging. All that was left to do was to go back the way by which he had come: two piles of one to a pile of two, two of two to a pile of four.

With the first eight slips it looks like this.

| Round | Piles after it | Looks |
|---|---|---:|
| start | 37, 80, 14, 58, 3, 94, 25, 42 | 0 |
| 1 | 37 80, 14 58, 3 94, 25 42 | 4 |
| 2 | 14 37 58 80, 3 25 42 94 | 6 |
| 3 | 3 14 25 37 42 58 80 94 | 7 |

Together that is 17 looks, against 19 for insertion. For eight slips it was hardly worth the trouble.

![Figure 5. Splitting on the way down, merging on the way back.](figs/05-en.svg)

This way is called **merge sort**: split in the middle, put both halves in order in the same way, merge. Why is it right for each number of slips? A single slip is in order. And if the way is right for all smaller piles, then it is right for this one, because its two halves are smaller, and merging makes one pile in order from two. This is a proof by induction, from the small cases to the larger ones.

## The bill

What does a thousand cost? In each round the thousand slips are laid down once. Each look lays down one slip, and the last slip of each new pile goes down without a look. So a round costs fewer than 1000 looks, however many piles there are.

And how many rounds? As many as Oliver had to split. The largest pile had 1000, 500, 250, 125, 63, 32, 16, 8, 4, 2 and 1 slips, one after the other. (Of 125 slips one half has 63, since a slip does not get cut in two.) Those are ten splits, and ten rounds back. So all in all there are fewer than $10\cdot1000=10\,000$ looks, whatever way the slips fell. The pilot needs less than 42 minutes for them. Only looks are on this bill. Splitting and carrying take time too, and the splitting had cost Oliver an hour. But that work, too, is at most a fixed factor times the slips in each round.

![Figure 6. The looks for 1000 slips.](figs/06-en.svg)

How many rounds are there for $n$ slips? A pile of at most 8 splits into piles of at most 4, then 2, then 1: three rounds. In the same way $k$ rounds are enough as soon as $2^k$ is at least $n$. The smallest such $k$ is $\lceil\log_2n\rceil$, the logarithm rounded up. So merge sort needs at most $n\lceil\log_2n\rceil$ looks, and that is $O(n\log n)$. For a million slips that is 20 million looks, since $2^{20}$ is a little more than a million. Insertion needs about 250 billion on average. At four looks a second, day and night, that is 58 days against almost 2000 years.

But insertion can win too. If the slips lie in order already, it needs one look for each new slip, 999 altogether, and it moves nothing. A row with few inversions is cheap. When a new boat comes into the harbour and one slip has to be put among the thousand, nobody makes a thousand piles.

## Ten strokes

They began at half past two. The desk was for the first rounds, the floor for the later ones, and at a quarter to four the slips lay in the box, and under the box lay a board.

Alice went to the bottom drawer once more and took out the second book, the one in the order of the numbers. On the inside of the cover there were ten strokes with a pencil. So somebody had once sat here and made a stroke after each round.

## The road so far

![Figure 7. From the broken box to one pile.](figs/07-en.svg)

::: {.verse}
**Ten Strokes**

| At first eight piles of one were there,
| Then four of two, then two of four.
| Each round makes one pile of each pair,
| So after three we merge no more.
|
| Lay out the double, and one round
| Is all that you will have to add.
| A thousand slips lay on the ground,
| And ten were all the rounds they had.
:::

Can it be done with fewer looks still? That question must wait until the last tale of this chapter. Oliver had another one. Splitting had been so useful that he now wanted to split everything, the painting of the boats and the peeling of potatoes. Does halving always save work?

## The mathematical secret

> **Sorting** puts $n$ things in order. We count comparisons, the looks of the story.
>
> **Insertion sort** puts one thing after the other into its place. The number of moves is the number of **inversions**, the pairs that stand the wrong way round. There are at most $\dfrac{n(n-1)}2$ of them, and on average half as many if all orders are equally likely. The time is $\Theta(n^2)$ in the worst case and on average.
>
> **Merging:** two lists in order with $p$ and $q$ things become one with at most $p+q-1$ comparisons.
>
> **Merge sort** splits in the middle, sorts both halves in the same way and merges. It needs at most
> $$n\lceil\log_2n\rceil$$
> comparisons, so its time is $O(n\log n)$.

How to read the signs: $\lceil x\rceil$ is $x$ rounded up to a whole number, so $\lceil\log_2 1000\rceil=10$. The bound is a lid and not the exact number. A program that adds up the largest number of looks for each merge gets 8977 for a thousand slips.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Insertion sort | A card pushed into the hand | For short lists and lists that are nearly in order |
| Inversion | Two lines that cross | To count how wrong an order is |
| Merging | Two heads at the gate | One list from two, without looking under the tops |
| Merge sort | A thousand piles of one slip | To sort long lists |
| Rounds | Ten strokes with a pencil | Double the list, and there is one round more |

## Think about it

1. How many inversions does the row 3, 1, 2, 5, 4 have? How many looks does insertion sort need for it?
2. Merge 1, 4, 9 with 2, 3, 10, 12. How many looks do you need, and which slips go down without a look?
3. Two piles in order have 500 slips each. How few looks can be enough to merge them?

::: {.answers}
**Answers.** 1. Three: 3 before 1, 3 before 2, and 5 before 4. The slips 1, 2, 5, 4 need 1, 2, 1 and 2 looks, together 6. 2. Five looks: 1, 2, 3, 4 and 9 go down. Then the first pile is empty, and 10 and 12 follow without a look. 3. 500. If each slip of one pile is smaller than all slips of the other, the first pile is empty after 500 looks. With fewer looks fewer than 500 slips are down, so neither pile is empty.
:::

## History notes

**A sort with a wink.** Many computer lists are nearly in order before anybody sorts them. In the source code of the language Python there is a text by Tim Peters about a way to use this. It goes over the list once, looks for pieces that are in order already, makes pieces that are too short longer by insertion, and merges the pieces. For a list of $N$ things that is in order from the start, $N-1$ comparisons are enough. He calls it an adaptive, stable, natural mergesort (adaptive: it uses the order that is there; stable: equal things keep their order), and gives it a modest name: "timsort (hey, I earned it \<wink\>)".

*Source: T. Peters, listsort.txt, in the folder Objects of the source code of CPython.*
