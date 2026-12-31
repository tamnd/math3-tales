---
title: Turn the Heap on Its Side
form: 2
quote: "She calls me the longest row. He calls me the feet of five stacks. I have not moved."
by: "The bottom row of a heap of crates"
---

Goods that come to the pier have to be written down twice, once by somebody who stands and once by somebody who sits. That is an old rule against sleepiness. When the barge with the crates was empty, the ferrywoman stood on the pier and wrote: $5+3+3+1$. Oliver sat in the boat beside it and wrote: $4+3+3+1+1$. Both sums are $12$, and there had been twelve crates on the barge. But the two notes did not agree. So there must be two heaps, said the ferrywoman, and one of them had been hidden.

They looked for the second heap behind the shed, under the nets and at last under the cat, who had lain down on the first. Alice lent a hand until she noticed that Oliver, while he searched, kept his head on one side.

Can one heap have two right notes?

## Rows and stacks

All crates are alike. They are put in rows against the wall of the shed, the longest row at the bottom, and no row is longer than the one below it. Otherwise the crates would hang in the air. The ferrywoman had counted the lying rows from the bottom to the top: $5$, $3$, $3$ and $1$. Oliver had counted the standing stacks from the wall outwards: $4$, $3$, $3$, $1$ and $1$. Both had counted every crate once.

![Figure 1. One heap and two notes: four rows for the ferrywoman, five stacks for Oliver. The dashed line goes up slantwise from the corner at the wall.](figs/01-en.svg)

Whoever writes a number as a sum of positive whole numbers, without regard to their order, makes a **partition of the number**. The single numbers are its **parts**. In 8.1 we divided people into groups, and it mattered who was with whom. Here nobody has a name, and only the sizes remain. The crossings $12\mid34$, $13\mid24$ and $14\mid23$ all become $2+2$. We always write the largest part first, as the crates demand.

Now turn the heap on its side, so that each stack becomes a row. This is the turn we mean: flip the heap over the dashed line in Figure 1, as one flips a card. The stack at the wall becomes the bottom row, the second stack becomes the second row, and so on. A quarter turn of the paper would not do, for then the crates would hang from the wall or lean to the wrong side.

The flipped heap obeys the rule of the crates, because the stacks, too, get lower and lower from the wall outwards. The new partition is called the **conjugate** of the old one. If one flips once more, the old one is back. The two notes on the pier were conjugates, and nobody had made a mistake.

::: {.verse}
**The Missing Heap**

| The woman wrote down rows, and four
| Were all the rows she found.
| The boy wrote stacks, and he had more:
| Five, standing on the ground.
|
| They searched the nets, they searched the shed,
| They looked beneath the cat.
| One heap was all. He bent his head,
| And stacks were lying flat.
:::

## Why the rule of the boats fails

After the dance Oliver had asked in how many ways eight crates can be stacked. We begin with the number of rows. With the boats, the last passenger joined one of the $k$ groups or made a new one. Oliver wanted to do the same with the last crate: put it on one of the $k$ rows, or begin a new row.

He tried four crates in two rows. Three crates in two rows can lie in one way, $2+1$, and three crates in one row also in one way. So he expected $2\cdot1+1=3$ heaps. But there are only two, $3+1$ and $2+2$.

What went wrong? If the last crate goes to the longer row of $2+1$, we get $3+1$. If it makes a new row on top of $3$, we get $3+1$ as well. The clockmaker in his boat could be lifted out again, and one saw where he had been. A crate without a name cannot be found again.

So we do not ask the last crate. We ask the top row. Either it has one crate, or it has more.

**One crate.** Take it away. The heap now has one crate less and one row less, and it can be any such heap.

**More than one crate.** Then all rows have at least two, because the top row is the shortest. Take one crate from each row, the whole stack at the wall. There are $k$ crates less, and the number of rows is the same.

![Figure 2. The top row has one crate: take it away. It has more: take the whole stack at the wall away.](figs/02-en.svg)

Both ways can be gone back without a choice, by putting on one crate as a new row, or one crate for each row. If we write $p_k(n)$, read "p k of n", for the number of heaps of $n$ crates with exactly $k$ rows, we have

$$p_k(n)=p_{k-1}(n-1)+p_k(n-k).$$

For eight crates in three rows that is $p_2(7)+p_3(5)=3+2=5$. Here are all five.

| Heap | Top row | Turned on its side |
|---|---:|---|
| $6+1+1$ | 1 | $3+1+1+1+1+1$ |
| $5+2+1$ | 1 | $3+2+1+1+1$ |
| $4+3+1$ | 1 | $3+2+2+1$ |
| $4+2+2$ | 2 | $3+3+1+1$ |
| $3+3+2$ | 2 | $3+3+2$ |

To begin the table we need one agreement, as with the boats: no crate in no row counts as one heap. Then each number comes from two numbers further up. An empty place in the table means $0$, for three crates cannot lie in five rows. So $p_5(8)=p_4(7)+p_5(3)=3+0=3$. The last column gives the answer to Oliver's question: eight crates can be stacked in $22$ ways.

| Crates | 1 row | 2 | 3 | 4 | 5 | 6 | 7 | 8 | All |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | | | | | | | | 1 |
| 2 | 1 | 1 | | | | | | | 2 |
| 3 | 1 | 1 | 1 | | | | | | 3 |
| 4 | 1 | 2 | 1 | 1 | | | | | 5 |
| 5 | 1 | 2 | 2 | 1 | 1 | | | | 7 |
| 6 | 1 | 3 | 3 | 2 | 1 | 1 | | | 11 |
| 7 | 1 | 3 | 4 | 3 | 2 | 1 | 1 | | 15 |
| 8 | 1 | 4 | 5 | 5 | 3 | 2 | 1 | 1 | 22 |

![Figure 3. All 22 heaps of eight crates, sorted by the number of rows.](figs/03-en.svg)

## Two questions, one number

Go back to the table with the five heaps and look at its right column. If a heap has three rows, its stack at the wall has three crates. After the flip this stack is the bottom row. So the five turned heaps are exactly the heaps of eight crates whose longest row is $3$. None is missing, because such a heap has three rows when it is flipped back. In general:

There are as many partitions of $n$ with $k$ parts as partitions of $n$ with the largest part $k$.

Nobody had to count for this, because the flip pairs the heaps off, one with one.

![Figure 4. The five heaps with three rows above, and below each its partner with the longest row 3. Each heap is flipped over the dashed line.](figs/04-en.svg)

This is of use at the ticket window. The freight for the eight crates is $8$, and there are coins of $1$, $2$ and $3$. In how many ways can one pay, if the order of the coins does not matter? One wants the partitions of $8$ with no part larger than $3$. Turned on their side, these are the heaps with at most three rows, and the table has them: $1+4+5=10$.

One can check it with the coins of $3$. With none of them, $8$ is paid in ones and twos, with $0$ to $4$ twos: $5$ ways. With one of them, $5$ is left, with $0$ to $2$ twos: $3$ ways. With two of them, $2$ is left: $2$ ways. That makes $5+3+2=10$.

## Heaps with a mirror

One of the five heaps, $3+3+2$, stays the same when it is turned. The dashed line is a mirror for it: both sides look alike. Which others of the $22$ do that? One could turn all of them, but for twenty crates there would already be $627$. It is easier to take such a heap apart.

The bottom row and the stack at the wall together form a hook. They are equally long, and the crate in the corner belongs to both, so the hook has an odd number of crates. Take it away. What is left is again a heap that stays the same when it is turned, and it has a smaller hook. So the hooks are odd and all different.

Conversely, every odd number can be bent in the middle into a hook. A smaller hook has shorter arms, at least one crate shorter, so it fits into the corner of the larger one. For eight one needs different odd numbers with the sum $8$. These are $7+1$ and $5+3$ and no others. So exactly two heaps have a mirror, $4+2+1+1$ and $3+3+2$.

![Figure 5. The two heaps of eight crates that stay the same when they are turned, and their hooks.](figs/05-en.svg)

## The road so far

![Figure 6. From two notes to the hooks.](figs/06-en.svg)

A question about the number of rows is also a question about the longest row, and one may answer the easier of the two.

::: {.verse}
**Ask the Top Row**

| The top row has one crate, no more?
| Then lift it off and put it by.
| You have one row less than before,
| A smaller heap is left to try.
|
| Two crates or more? Then from each row
| Take one. The rows are all still there.
| Both kinds are numbers that we know
| From lines above. We add the pair.
:::

When the crates had been carried away, something was left on the barge that no note had mentioned: an old chest with twelve drawers. On its side stood "Office of Flags". Eight drawers were full of papers. On the other four stood the word *Empty*, and when Alice pulled at them, she found only slips with questions. What rules belong in them, and why did nobody ever find them?

## The mathematical secret

> **Partition of a number.** A partition of $n$ writes $n$ as a sum of positive whole numbers. The order does not count. The summands are called parts. $p_k(n)$ is the number of partitions of $n$ with exactly $k$ parts.
>
> **Rule.** $p_0(0)=1$, $p_0(n)=0$ for $n\ge1$, $p_k(n)=0$ for $n<k$, and for $n\ge k\ge1$
> $$p_k(n)=p_{k-1}(n-1)+p_k(n-k).$$
>
> **Turning.** To turn a heap means to flip it over the slanting line through its corner. The conjugate of a partition has as its $j$th part the number of parts that are at least $j$. Two turns give back the partition. So there are as many partitions of $n$ with exactly $k$ parts as with the largest part $k$, and as many with at most $k$ parts as with no part above $k$.
>
> **Mirror.** There are as many partitions of $n$ that are their own conjugates as partitions of $n$ into different odd parts.

In the heap $5+3+3+1$, four rows have at least $1$ crate, three have at least $2$, three at least $3$, one at least $4$ and one at least $5$. That is $4+3+3+1+1$, the note of Oliver.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Partition of a number | Crates in rows, the longest at the bottom | Count when only sizes matter |
| The rule for $p_k(n)$ | Take the single crate, or the stack at the wall | Make the table |
| Why not the rule of the boats | A crate without a name cannot be found again | Notice what is counted twice |
| Conjugate | Oliver's head on one side | Trade "how many" for "how large" |
| Coins | At most three rows for coins up to $3$ | Read ways to pay from the table |
| Hooks | A bent odd number | Find the heaps with a mirror |

## Think about it

1. Turn the heap $4+2+1$ on its side. What is its new note?
2. In how many ways can nine crates lie in three rows? Use the rule and the table.
3. Which heaps of nine crates stay the same when they are turned? Begin with the different odd numbers.

::: {.answers}
**Answers.** 1. Three rows have at least one crate, two at least two, one at least three and one at least four: $3+2+1+1$. 2. $p_3(9)=p_2(8)+p_3(6)=4+3=7$. 3. The sums of different odd numbers are $9$ and $5+3+1$. The first is one hook, $5+1+1+1+1$. The second is three hooks inside each other, $3+3+3$, a square.
:::

## History notes

**A lucky hit.** In January 1847 John Couch Adams set a problem about such sums in a question paper in Cambridge. Norman Macleod Ferrers solved it with rows of dots that he read once along the rows and once down the columns. He did not publish the idea. James Joseph Sylvester did it for him in 1853, with the name of the inventor, and so the dot pictures are called Ferrers diagrams. In 1883 Ferrers called it "the lucky hit which I made more than thirty years ago".

*Source: J. J. O'Connor and E. F. Robertson, "Norman Macleod Ferrers", MacTutor History of Mathematics Archive.*

**Two hundred rows by hand.** Percy MacMahon, who had been a major in the artillery, worked out by hand in how many ways each number up to $200$ can be partitioned. His table was printed in 1918, and with it G. H. Hardy and Srinivasa Ramanujan could test their new formula. In 1919 Ramanujan asked him whether the number for $1000$ is even or odd. MacMahon replied that he had found in about five minutes that it is odd. Hardy compared him with Ramanujan and wrote that in calculating MacMahon was "in general, slightly the quicker and more accurate of the two".

*Source: Paul Garcia, "The life and work of Major Percy Alexander MacMahon", PhD thesis, The Open University, 2006, arXiv:1607.01321.*
