---
title: The Fractions Stand in a Queue
form: 2
quote: "Between me and my neighbour there is always somebody else. It makes conversation difficult."
by: "One half, on life among the fractions"
---

The fractions came at three o'clock, all of them, and the yard was not large enough for their manners. (The negative ones walked backwards, as they always do, and were still in the lane.)

Oliver had offered to line them up. He knew how it is done at school: the smallest in front, the largest at the back, no pushing. The porter gave him a whistle. "First, please, the smallest," called Oliver, and $\frac12$ stepped forward with dignity, since it had been standing near the gate. At once $\frac13$ stood in front of it, for a third is smaller than a half. Then came $\frac14$ and $\frac15$, and then $\frac1{1000}$, which had been overlooked, and which was hardly in place when $\frac1{2000}$ tapped it on the shoulder.

There is no smallest fraction above zero. Whoever claims to be it, half of it is smaller. So nobody could stand in front.

Oliver blew his whistle and gave up the smallest. The queue should simply begin with $\frac12$, he ordered, and the next larger one should stand behind it. $\frac23$ came, but $\frac35$ is between the two. $\frac35$ came, but $\frac47$ is between $\frac12$ and $\frac35$. Between any two fractions there is a third, for example the one exactly in the middle: add the two and take half, and this is again a fraction. So nobody may stand next to $\frac12$ at all.

![Figure 1. Three pieces of the line, each drawn larger than the one before. Each fraction that wants to stand next to one half finds another one before it.](figs/01-en.svg)

::: {.verse}
**The Queue by Size**

| "I come after One Half," said Two Thirds with a bow.
| "Excuse me," said Three Fifths, "I am coming in now."
| "Excuse me," said Four Sevenths, and stood in between.
| Then came others so thin that they hardly were seen.
|
| And each of them came with a ticket to show
| That between it and Half there was one more to go.
| So One Half stood alone with a gap at its side.
| "Is there nobody next to me?" "No one!" they cried.
:::

By four o'clock the whistle was hoarse. So it is hopeless, said Oliver. In the queue of the whole numbers there is a gap after each number, and in the crowd of the fractions there is no gap anywhere. There must be far more of them than there are rooms.

## What a queue needs

Professor Abel had watched all this from the bench, with a newspaper over his knees. "Who said that it has to be by size?" he asked.

Nobody had said it. A guest who wants a room needs a number and nothing else. The number may be large, and the neighbour may be a stranger. So we need a queue with a first place, a second place and so on, in which each guest has a place that can be named. It is not necessary that the queue ever comes to an end.

A collection whose members can stand in such a queue is called **countable**. The word means: finite, or of the same size as the numbers 0, 1, 2, 3 and so on. Nobody can finish the counting. The word only says that each member has its turn.

## The walk of the cat

The question is now a different one. Is there *some* queue for the fractions, even a very odd one?

Each fraction has a top and a bottom, and these are two whole numbers. The yard was paved with square tiles. So Alice asked each fraction to stand on the tile in the column of its top number and in the row of its bottom number. Then $\frac35$ stood in column 3 and row 5, and each fraction had a tile of its own. For the first time that day it was quiet. Now she needed only a way over the tiles.

Oliver walked along row 1: $\frac11,\frac21,\frac31$ and so on. He walked with a long stride. But row 1 has no end, and poor $\frac12$ in row 2 would have waited for ever.

Euclid took another way. He was after a leaf, and it blew across the yard at a slant.

![Figure 2. The way of the cat. It takes one slanting row after the other, always from the right above to the left below. The small number is the place of the tile on the way.](figs/02-en.svg)

He stepped on $\frac11$. Then came the slanting row with $\frac21$ and $\frac12$, then the one with $\frac31$, $\frac22$ and $\frac13$, then one with four tiles, and so on. In a slanting row the top and the bottom always have the same sum. And here is the whole difference to Oliver's walk: a slanting row has an end. So each tile has only finitely many tiles before it, and the cat comes to it.

"But when?" asked Oliver. Take $\frac45$. Its sum is 9. The slanting rows before it have the sums 2 to 8, and they have 1, 2, 3, 4, 5, 6 and 7 tiles. That makes 28 tiles, with the places 0 to 27. Then the cat steps on

| Tile | $\frac81$ | $\frac72$ | $\frac63$ | $\frac54$ | $\frac45$ |
|---|---:|---:|---:|---:|---:|
| Place | 28 | 29 | 30 | 31 | 32 |

and there it is, at place 32. One can do this for any tile in the yard. The sum $1+2+\dots+d$ is $d(d+1)/2$, as the two equal staircases of Chapter 7 have shown, so one need not even add. For $d=7$ it is $7\cdot8/2=28$.

The way back works too. Which tile has the place 100? Thirteen full slanting rows have $13\cdot14/2=91$ tiles, and fourteen have 105, so place 100 is in the row after the thirteenth. That row begins with $\frac{14}1$ at place 91, and nine steps later comes $\frac5{10}$.

## Everybody only once

$\frac5{10}$ took off its hat, and it was $\frac12$. It already had place 2.

Many tiles hold somebody who has been met before, in another coat: $\frac22$ is $\frac11$, and $\frac63$ is $\frac21$. This is no trouble at all. When the cat meets somebody whom it has met before, it walks on without giving a number, and all those who come later move up. What is left is a queue in which each positive fraction stands exactly once:

| Room | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Guest | $\frac11$ | $\frac21$ | $\frac12$ | $\frac31$ | $\frac13$ | $\frac41$ | $\frac32$ | $\frac23$ | $\frac14$ | $\frac51$ | $\frac15$ |

![Figure 3. The yard with its repeats. On a grey tile stands somebody who has been met before. The dashed line goes through all the tiles of one half.](figs/03-en.svg)

So there are as many positive fractions as there are rooms. Oliver looked at the table for a long time. They stand so close together on the line that he had thought them too many. But standing close does not make them more.

![Figure 4. The first places of the queue, drawn on the line. The queue jumps to and fro. The orange number is the place in the queue.](figs/04-en.svg)

We have learned something useful about lists by the way. To show that a collection is countable, you need no perfect pairing. It is enough to have a list in which each member appears *at least* once. You strike out the repeats, and the list closes up. It is also enough to give each member a number of its own, even if many numbers are never used. You call the numbers in order, and those who are there step into the queue. For this reason each part of a countable collection is countable as well.

And the negative fractions, and zero? The porter knew this from his round between the cellar and the upper floor. Zero goes first, and then each fraction is followed by its twin with the minus sign: $0,\ 1,\ -1,\ 2,\ -2,\ \frac12,\ -\frac12$ and so on. So all the fractions together are countable. He asked the other guests to double their room numbers once more, and put the fractions into the odd rooms.

## The family tree

$\frac11$, who had turned out to be the first of all the positive ones, asked if one could do without the hats and coats. If you want to know which room $\frac45$ gets from the cat, you must look for repeats on all the tiles before it. Is there a list in which nobody appears twice, so that nothing must be struck out?

There is one, and it is a family tree. $\frac11$ stands on top. Each fraction $\frac ab$ has two children. For the left one you add the top to the bottom, and for the right one you add the bottom to the top:

$$\frac ab\ \text{ has the children }\ \frac a{a+b}\ \text{ and }\ \frac{a+b}b.$$

![Figure 5. Four generations of the family, and one child of the fifth. Read each generation from the left to the right, and one after the other. The orange way goes from five sevenths up to the top.](figs/05-en.svg)

Why does each positive fraction appear, and only once? Ask each one for its parent. Take $\frac57$. Its top is smaller than its bottom, so it is a left child, and one gets the parent if one subtracts again: $7-5=2$, and the parent is $\frac52$. That one is larger than 1, so it is a right child of $\frac{5-2}2=\frac32$. This is a right child of $\frac12$, and this is a left child of $\frac11$.

At each step there is only one possible parent, and the numbers become smaller, so the way up must end. It ends when top and bottom are equal. And if the fraction was in lowest terms at the start, it stays so on the way, because a common divisor of $5$ and $2$ would also divide their sum $7$. So the end is $\frac11$ and not $\frac33$. Each fraction in lowest terms has exactly one line of ancestors, and so it has exactly one place in the tree. In Chapter 8 one looks for the longest common rod of two stones by the same subtraction.

What is such a queue good for? Suppose that a lock opens for one fraction, and you do not know which. You cannot try the fractions by size, for you would not know where to begin. But you can try them in the order of the cat, or down the tree, and on some day the lock will open. A program that has to search through all the fractions does just this.

## The road so far

![Figure 6. What rests on what. The slanting walk gives a place to each pair of numbers, and the fractions are pairs.](figs/06-en.svg)

At six o'clock the last fraction had its key, if one may speak of a last one. $\frac12$ had one neighbour on the left and one on the right, with nobody in between, and declared that it had never slept so well.

::: {.verse}
**The Cat's Way**

| If you go down the first row and wait for its end,
| You will never come round to the others, my friend.
| So go at a slant, for a slant has a stop,
| And turn to the next one, and start at the top.
|
| One tile, and then two tiles, then three and then four,
| And each guest has so many before him, no more.
| You can tell him the number, be it large, be it small.
| The order is odd, but it comes to them all.
:::

The porter was closing the book when the wind brought the sound of many wheels. The other hotels in the valley had shut for the winter, all on the same day, and each of them had been full, and each of them had a corridor like his. One endless crowd he could manage now. But what does one do with a hundred of them?

## The mathematical secret

> **Countable.** A collection is **countable** if it is finite or has the same size as $\mathbb N=\{0,1,2,3,\dots\}$.
>
> **Two easier tests.** A collection is countable if there is a list $g(0),g(1),g(2),\dots$ in which each member appears at least once. It is also countable if each member can get a natural number of its own, even if some numbers are not used. So each part of a countable collection is countable.
>
> **Pairs.** The pairs $(m,n)$ of natural numbers are countable. On the slanting walk the pair $(m,n)$ has the place
> $$\pi(m,n)=\frac{(m+n)(m+n+1)}2+n.$$
>
> **Fractions.** The collection $\mathbb Q$ of all fractions, positive, negative and zero, is countable.

The letter $\pi$ is only the name of the rule here and has nothing to do with the circle. The columns and rows of the pairs begin with 0, and those of the yard begin with 1, so the fraction $\frac{m+1}{n+1}$ stands on the tile of the pair $(m,n)$. For $\frac45$ the pair is $(3,4)$, and $\pi(3,4)=\frac{7\cdot8}2+4=32$.

The rule $\pi$ is a bijection. For the slanting row $d=m+n$ has the places from $d(d+1)/2$ to $d(d+1)/2+d$, and the next row begins just after them. So the rows fill the numbers without a gap and without an overlap, and the place tells first the row and then the step in it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Countable | A queue in which each one has a number | To know that a collection fits into the hotel |
| Slanting walk | The cat after the leaf | To list things that need two numbers |
| Strike out repeats | $\frac5{10}$ takes off its hat | An untidy list is good enough |
| Close is not many | One half, which has no neighbour | To keep order and size apart |
| Family tree | $\frac57,\frac52,\frac32,\frac12,\frac11$ | A list in which each positive fraction appears once |

## Think about it

1. At which place does the cat step on $\frac36$? Does this fraction get a number there?
2. Which tile has the place 20?
3. Find all ancestors of $\frac47$ in the family tree.
4. Oliver lists the pairs in the order $(0,0),(0,1),(0,2),\dots$ and wants to go on with $(1,0)$ after them. Why does he never come to $(1,0)$?
5. Is the collection of all fractions between 0 and 1 countable?

::: {.answers}
**Answers.** 1. The sum is 9, so 28 tiles come before the row, and $\frac36$ is the sixth in it: place 33. It gets no number, for it is $\frac12$. 2. The rows with 1 to 5 tiles have 15 tiles together, the next one has 6. So place 20 is the last in the row with the sum 7, and this is $\frac16$. 3. $\frac43,\frac13,\frac12,\frac11$. 4. The first row has no end. Each of its pairs has a place, but no place is left after all of them. 5. Yes. It is a part of all the fractions, and each part of a countable collection is countable.
:::

## History notes

**A list and a doubt.** Georg Cantor proved in 1873 that the fractions are countable. Before the end of the same year he found that the numbers of the whole line are not, and he published this in 1874. Tale 10.5 tells about the second result, with a reason that he found later.

*Source: MacTutor History of Mathematics, "Georg Cantor".*

**A tree for clockmakers.** The French clockmaker Achille Brocot described a related tree of fractions in 1860. He used it to choose the numbers of teeth for gear wheels. The mathematician Moritz Stern had written about a similar table in 1858. The tree of this tale comes from a short article of the year 2000 by Neil Calkin and Herbert Wilf with the title "Recounting the Rationals".

*Source: MacTutor History of Mathematics, "Moritz Abraham Stern". N. Calkin, H. Wilf, American Mathematical Monthly 107, 2000.*
