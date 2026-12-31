---
title: What the Hole Is
form: 2
quote: "Please do not cut the stamps. If you must cut the stamps, do not begin with the new one."
by: "Notice at the counter of the smallest post office of the Archipelago"
---

The question what a hole is, when there is no wall, was answered on Monday morning by a sneeze.

The new stamp had come from the printer. It was a large one, a square of three centimetres, with a pigeon that looked to the left. Gurrisk laid it on the counter and bent over it with a bun in his hand, to see whether the pigeon was anybody he knew. The paper was dusty, and he had just taken a bite.

::: {.verse}
**The Sneeze**

| Old Gurrisk took a bite of bun,
|     And then he had to sneeze.
| And out it went across the stamp
|     In ones and twos and threes.
|
| Ten crumbs came down, and each one lay
|     Wherever it might fall.
| They had not asked for leave to land,
|     And had no plan at all.
:::

Gurrisk does not waste crumbs. He has a small pair of tongs for them, which opens one centimetre and a half. If two crumbs lie no further apart than that, he can lift both at once, and he likes to begin with a pair. "Are there always two that are near enough?" he asked. "Or have I been lucky so far?"

![Figure 1. Ten crumbs on the stamp, and the tongs, which open 1.5 cm.](figs/01-en.svg)

## Three ways to cut a stamp

Alice said that this was a case for the pigeonhole principle. The crumbs were the things. But where were the holes? Before she had finished the question, Oliver had found the scissors.

He cut the stamp into ten pieces, two rows of five, with great care and with his tongue between his teeth. Then he looked, and in each piece lay one crumb. Ten crumbs in ten pieces: nobody has to share, and the principle is silent. He had cut too often.

He fetched a second stamp, put the crumbs back where they had been, and cut nine strips across, each a third of a centimetre high. Now two crumbs had to share, and there were even several pairs. One pair lay close together. But another lay near the two ends of its strip, more than two centimetres apart. A strip is three centimetres long, so two crumbs in one strip can be too far apart for the tongs, and after the next sneeze this may be so for all the pairs.

The third stamp he cut into nine squares with sides of one centimetre, and laid them out like the wall of the pigeon house. There are ten crumbs and nine squares, so two crumbs are in one square. And how far apart can they be? The longest way inside a square goes from corner to opposite corner. By the rule of Pythagoras, the square of this length is the sum of the squares of the two sides, so the length is

$$\sqrt{1^2+1^2}=\sqrt2,$$

which is a little less than $1.42$ centimetres. The tongs open $1.5$. So there are always two crumbs that they can lift together, however he sneezes.

![Figure 2. The same ten crumbs and three cuts. Crumbs that share a piece are orange. The line joins two crumbs that share a strip and are too far apart. The squares are as many as the strips, but short in each direction.](figs/02-en.svg)

| The cut | Do two crumbs have to share? | What do we know if they share? |
|---|---|---|
| Ten pieces | No | Nothing, for nobody has to |
| Nine strips | Yes | Up to 3 cm apart, too far |
| Nine squares | Yes | At most 1.42 cm apart |

So this is the work. The principle itself takes one line. What has to be *found* is the holes, and they must do two things at once. There must be fewer holes than things. And when two things share a hole, this must tell us what we want to know.

One crumb made trouble. It lay exactly on a line between two squares, and Oliver asked to which of them it belonged. To either of them, said Alice, but to one only. A square with its border has the same diagonal as one without, so the answer stays right.

![Figure 3. One square of the cut. Two crumbs in it are at most as far apart as two opposite corners.](figs/03-en.svg)

We have not shown that $1.42$ is the best number for ten crumbs. For the tongs it is good enough.

## Holes that are chains

The post office sells twenty sorts of stamps, for 1, 2, 3 and so on up to 20 pennies. A lady bought eleven stamps for her album, all of different sorts, and Gurrisk told her that among them there were surely two such that the dear one cost a whole number of times as much as the cheap one. He says this to all collectors who buy eleven, and so far it has been true. With 4 and 12, for example, three stamps of 4 make one of 12. We say that 4 **divides** 12.

Is it always true? The things are the eleven stamps. When two of them share a hole, we want one to divide the other. So we need groups of numbers in which, for *any* two numbers, one divides the other. The numbers 3, 6 and 12 are such a group. It is easy to make more: start with an odd number and keep doubling it. From 3 we get 3, 6 and 12. The next would be 24, and there is no such stamp. In this chain each number divides all the later ones, because each step only makes it twice as large.

Each number from 1 to 20 stands in one of these chains. Halve it as long as it can be halved, and you arrive at the odd number with which its chain begins: 20, 10, 5. There are ten odd numbers below 20, so there are ten chains. Eleven stamps go into ten chains, two of them are in one chain, and the smaller divides the larger.

![Figure 4. The numbers from 1 to 20 in ten chains. Each chain begins with an odd number and goes on by doubling.](figs/04-en.svg)

These holes are not equally large. The chain of 1 has five numbers, and the chain of 13 has only itself. This does no harm, because the principle asks only how many holes there are. With ten stamps the promise fails. If the lady takes 11, 12, 13 and so on up to 20, then no stamp divides another, for already twice the smallest is 22.

## Holes for sums

Letters leave the island in bundles of nine. Gurrisk writes down how many came in each day, and he has a wish: a few days one after another, whose letters together make whole bundles with none left over. One day alone will do too, if it brings whole bundles. In nine days, he says, there is always such a **run** of days. Can this be more than a wish?

Look at a smaller post office first, with five days and bundles of five. The days bring 3, 4, 3, 1 and 2 letters. It seems natural to take the days for pigeons. But that two days brought 3 letters each tells us nothing about a run of days. So we take something else, the **running totals**: how many letters have come since the start? At the start it is 0, after one day 3, after two days 7. From 7 letters one can make a bundle of five, and 2 are left over. This 2 is the **remainder**.

| After day | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Letters so far | 0 | 3 | 7 | 10 | 11 | 13 |
| Remainder, with bundles of five | 0 | 3 | 2 | 0 | 1 | 3 |

There are six totals, but only five possible remainders, 0 to 4. So two totals have the same remainder. Here 3 and 13 both leave 3. What came between them is $13-3=10$, and the 3 that was left over has gone, because both had it. So the days 2 to 5 brought ten letters, which make two bundles. There is even a second pair: 0 and 10 both leave 0, so the days 1 to 3 also brought two whole bundles. The principle promises one pair, and there may be more.

![Figure 5. The totals on a road. Two totals with the same remainder, 3 and 13 or 0 and 10, have whole bundles between them.](figs/05-en.svg)

With nine days it is the same. There are ten totals, because the start counts too, and there are nine remainders, 0 to 8. Two totals share a remainder, and the days between them make whole bundles of nine. So Gurrisk's wish comes true in any nine days, and he may wish it again on the tenth.

So one has two things to choose, and not only the holes. The question spoke of days, but we put the totals into the holes.

## Ten parcels on the scale

One more surprise lay on the shelf. There were ten parcels, all of different weights, each in whole grams and none above 100. Can one put some of them on the left pan of the scale and some others on the right, so that it balances? Ten parcels do not look like many for a hundred possible weights.

Here the pigeons are the *groups* of parcels. A group is made by saying yes or no to each parcel, so by the product rule of Chapter 1 there are $2^{10}=1024$ groups, and $1023$ without the empty one. The holes are the weights of the groups. The heaviest group that is possible has $91+92+\dots+100=955$ grams, and the lightest has at least 1. So there are at most $955$ holes for $1023$ groups. Two different groups weigh the same.

They might have a parcel in common, and a parcel cannot lie on both pans. Suppose that the group 7, 20, 31 and the group 20, 38 have come out equal, with $58$ grams each. Take the 20 away from both, and what is left still balances: 7 and 31 against 38. In the same way one may take away all common parcels. Neither pan becomes empty, for if one pan had nothing on it, the other would have to weigh nothing too, and then the two groups would have been one and the same.

![Figure 6. Two groups with the same weight share a parcel. It is taken from both, and the scale still balances.](figs/06-en.svg)

It is certain, then, that the scale can be brought to rest. The proof does not say which parcels to take, and Oliver was still trying when the lamps were lit.

## The road so far

![Figure 7. The road of this tale. If the holes fail, one goes back and chooses others.](figs/07-en.svg)

Three stamps were in pieces, and Alice wrote on the paper bag of the bun what they had been good for.

::: {.verse}
**What Is a Hole?**

| A hole may be a square of stamp,
|     A chain that starts with three,
| Or what is left when bundles go,
|     Or what a weight can be.
|
| Too many holes, and every crumb
|     Can have one of its own.
| Too long a hole, and two can sit
|     Inside and feel alone.
|
| So cut them few, and cut them so
|     That when two things have met,
| The meeting is the very thing
|     That you set out to get.
:::

A stamp has corners, and a row of numbers has a first one, so the scissors know where to begin. Outside, the lighthouse flashed for the first time that evening. A minute later it flashed again, but in another direction. Its light goes round in a circle. Can a circle be cut into holes too?

## The mathematical secret

> **How to use the principle.** Choose the things and the holes so that there are more things than holes, and so that what you want to show is true for any two things in the same hole.
>
> **Points in a square.** Among 10 points in a square of side 3 there are two at a distance of at most $\sqrt2$.
>
> **A divisor.** Among $n+1$ different numbers from $1,2,\dots,2n$ there are two such that one divides the other. The holes are the $n$ chains $m,2m,4m,\dots$ with $m$ odd.
>
> **A run with a divisible sum.** Let $a_1,\dots,a_n$ be whole numbers. Then some run of neighbours $a_{i+1}+\dots+a_j$ is divisible by $n$. The things are the $n+1$ totals $s_0=0$ and $s_k=a_1+\dots+a_k$, and the holes are the $n$ remainders.
>
> **Two equal sums.** Among 10 different whole numbers from 1 to 100 there are two groups with no number in common and with equal sums, and neither group is empty.

How to read the signs: a run can also be a single number. $s_k$ is the total of the first $k$ numbers, and $s_j-s_i$ is the sum of the run from place $i+1$ to place $j$. With the letters 3, 4, 3, 1, 2, for example, $s_1=3$, $s_5=13$ and $s_5-s_1=4+3+1+2=10$. That $a$ divides $b$ means that $b$ is a whole number of times $a$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Choosing the holes | Three stamps and a pair of scissors | It is the real work in most problems |
| Few and short in each direction | Nine squares, not nine strips | Two must share, and sharing says enough |
| A thing on the line | The crumb between two squares | It goes into one of them, either will do |
| Chains by doubling | 3, 6, 12 | To find a number that divides another |
| Running totals | The road of the letters | To find a run with a divisible sum |
| Groups as pigeons | Yes or no to each parcel | A few things make very many groups |

## Think about it

1. Five crumbs lie on a square biscuit with sides of one centimetre. Show that two of them are at most $0.71$ centimetres apart.
2. Find eight days without a run of days that makes whole bundles of nine. Why does this not contradict what Gurrisk says?
3. Eleven different numbers from 1 to 20 always contain one that divides another. Find ten numbers from 1 to 20, other than 11 to 20, in which no number divides another.

::: {.answers}
**Answers.** 1. Cut the biscuit into four squares with sides of half a centimetre. Five crumbs are in four squares, so two share one. The diagonal of such a square is half of $\sqrt2$, which is a little less than $0.71$. 2. Eight days with one letter each. A run has at most eight letters, so it never makes a bundle of nine. Gurrisk speaks of nine days: there are nine totals for eight days, and nine remainders are enough for all of them. 3. For example 6, 7, 8, 9, 10, 11, 13, 15, 17, 19. Twice 6 is 12, 7 and 14, 8 and 16, 9 and 18, 10 and 20: none of these doubles is in the list, and three times 6 is 18, which is not there either. There is one number from each of the ten chains.
:::

## History notes

**An answer after the soup.** In the summer of 1959 Paul Erdős had lunch with a boy named Pósa, who was not yet twelve, and gave him a question. Take $n+1$ different whole numbers from 1 to $2n$. Why are there two with no common divisor except 1? Erdős had once needed about ten minutes for it. Pósa finished his soup and said: two of them are neighbours. The holes in this answer are the pairs 1 and 2, 3 and 4, and so on, as with the rings in Tale 4.1. Erdős adds that $n$ numbers are not enough, because one can take the even ones.

*Source: Paul Erdős, "Child prodigies" (1971), typescript in the collection of his papers at the Rényi Institute, Budapest.*
