---
title: Red over Blue Is Not Blue over Red
form: 2
quote: "The hay was very good. I only wonder what I had done."
by: "The mayor, in a letter of thanks to the harbour"
---

The harbour had put hay on the red carpet, and a bucket of water beside it, because the signal tower had said that a cow was coming. At ten o'clock the mayor stepped off the ferry. He looked at the hay and he looked at the bucket, and since he was a polite man he took a sip.

The signal had come from the round room at the top of the tower, where Fendrisk, the officer of the flags, keeps a mast, a book and a cabinet with twelve drawers. Fendrisk shouts, because for forty years he has talked to people who are two miles away. If somebody comes near him, he takes a step back. That morning Alice and Oliver were helping him. "RED, BLUE, YELLOW!" he had shouted, and Oliver had tied these three flags to the rope and pulled them up. But he had started from the wrong end of the rope, and so the yellow one flew at the top.

A signal is read from the top to the bottom, and in the tower the order is part of the message.

| At the top | In the middle | At the foot | What the harbour reads |
|---|---|---|---|
| red | blue | yellow | "The mayor is coming" |
| yellow | blue | red | "A cow is coming" |

![Figure 1. The same three flags on two masts. The left one is for the mayor, the right one for the cow.](figs/01-en.svg)

::: {.verse}
**Read It from the Top**

| Red at the top, and the carpet comes out.
| Red at the foot, and a cow is about.
| Each time the flags on the rope are the same.
| Nothing but order decides on the name.
:::

After that morning Fendrisk wanted a new signal book. It was to contain every signal that his flags can make, each one once, so that nobody would ever again have to guess. How many lines does such a book need? And how can one be sure that none has been left out?

## One drawer, three flags

Before one counts, one has to say what is counted. The first drawer of the cabinet holds six flags, one of each kind. Each has a number sewn on its middle: 1 is red, 2 is blue, 3 is yellow, 4 is white, 5 is black and 6 is striped. A signal is made of three of these flags, one under the other. Two signals are the same only if the same flag hangs at the top, the same one in the middle and the same one at the foot.

With red, blue and yellow alone one can already hang six signals, and none of them is a copy of another.

![Figure 2. All signals with the flags 1, 2 and 3. There are six orders.](figs/02-en.svg)

Oliver was quick with the whole drawer. He said that there are six flags for the top, six for the middle and six for the foot, and that this makes $6\cdot6\cdot6=216$. Then he wanted to hang the first line of his list, red over red over red, and he stood for a long time in front of the drawer with one red flag in his hand.

His number is a good count of something else, namely of the signals from a drawer in which each kind of flag lies three times. In this drawer each flag is there once. So one goes through the three places again. For the top there are six flags. When one of them hangs there, five are left, and each of these five can go in the middle. That gives $6\cdot5=30$ beginnings. After each beginning four flags are left for the foot. By the product rule of Chapter 1 one may multiply when each beginning goes on in the same number of ways, and so there are

$$6\cdot5\cdot4=120$$

signals. If red is at the top, the five flags that remain are other ones than if blue is at the top. But there are always five, and the product rule needs only this number.

![Figure 3. One way through the drawer. The flags that remain change with the choice, but there are always five, and then four.](figs/03-en.svg)

![Figure 4. All 120 signals, written as numbers. Each block has the same flag at the top, and in each block there are 20. The mayor, 123, and the cow, 321, are orange.](figs/04-en.svg)

An **arrangement** of $k$ things out of $n$ is a list of $k$ different things that are taken from $n$ given things, and two lists with a different order are two arrangements. A signal is an arrangement of 3 flags out of 6. Their number has a sign of its own, $6^{\underline3}$, which is read "six falling three". The small line under the 3 says that the factors go down by one at each step. Without the line it would be the power $6^3$, and that is Oliver's 216.

For $k$ places out of $n$ things there are $k$ factors:

$$n^{\underline k}=n\,(n-1)\,(n-2)\cdots(n-k+1)$$

The last factor looks strange, but it can be found by asking what is still in the drawer. When the last place is to be filled, $k-1$ things are already used, so $n-(k-1)$ are left, and this is $n-k+1$. With six flags and three places it is $6-3+1=4$.

## The bare mast and the seventh flag

Three flags are only the custom of this tower. The formula works for other lengths too.

| Flags on the rope | Factors | Signals |
|---|---|---|
| 0 | none | 1 |
| 1 | $6$ | 6 |
| 2 | $6\cdot5$ | 30 |
| 3 | $6\cdot5\cdot4$ | 120 |
| 6 | $6\cdot5\cdot4\cdot3\cdot2\cdot1$ | 720 |
| 7 | $6\cdot5\cdot4\cdot3\cdot2\cdot1\cdot0$ | 0 |

There is exactly one way to hang nothing, and the harbour can see it: the bare mast means "I have nothing to say". This is why one agrees on $n^{\underline0}=1$. For a seventh place the drawer is empty, the factor is $0$, and there is no such signal.

If all six flags go up, nothing is chosen any more. Only the order is left. An arrangement of all $n$ things is called a **permutation** of them, and the number of permutations is

$$n!=n\,(n-1)\cdots2\cdot1$$

This is read "$n$ factorial". Six flags have $6!=720$ permutations.

Take any signal of three flags and hang the other three below it, in some order. That can be done in $3!=6$ ways, so each signal is the beginning of exactly six permutations, and $120\cdot6=720$. If one reads this backwards, it is a second formula for arrangements, for $k$ from $0$ to $n$:

$$n^{\underline k}=\frac{n!}{(n-k)!}$$

For $k=n$ the number below the line is $0!$. One puts $0!=1$, because there is one way to bring nothing into an order, and then the formula is right there too.

![Figure 5. The signal 1, 2, 3 is the beginning of six permutations of all six flags.](figs/05-en.svg)

Fendrisk would have liked to try all of them. If he hangs one signal each minute, without sleep and without dinner, it takes him this long to show all orders of a set of flags:

| Flags, all used | Permutations | Time |
|---|---|---|
| 3 | 6 | 6 minutes |
| 6 | 720 | 12 hours |
| 8 | 40,320 | 28 days |
| 10 | 3,628,800 | 2520 days, nearly 7 years |

Each new flag multiplies the time by the number of flags there are now.

## The next line of the book

The number does not tell what to write in the book. For that Fendrisk uses the order of a dictionary. The top flag is compared first, then the flag below it, and so on, and the smaller number comes first.

He practises with the small mast on the landing, which always carries four flags, namely 1, 2, 3 and 4. Its book has $4!=24$ lines. It starts with 1234, where the numbers only rise, and it ends with 4321, where they only fall. The last line that he had written was 2431. What comes next?

| Step | What one does | The line |
|---|---|---|
| 1 | Go from the end to the left while the numbers grow: 1, 3, 4. Then comes 2, which is smaller. Stop there. | **2** 4 3 1 |
| 2 | Among the numbers on the right of it, find the smallest one that is greater than 2. It is 3. | 2 4 **3** 1 |
| 3 | Let the two change places. | 3 4 2 1 |
| 4 | Turn round everything on the right of the place where you stopped. | 3 1 2 4 |

![Figure 6. From 2431 to the next line, 3124. The bars show how large the numbers are.](figs/06-en.svg)

Why is nothing left out between the two lines? The tail 431 falls all the way. This is the last of the orders of 4, 3 and 1, so no later line begins with 2. The top number has to become larger, and as little as possible, so 3 takes its place. What is left is 1, 2 and 4, and the first line with 3 at the top has them in rising order. After the exchange the tail is 4, 2, 1. It still falls, so it is enough to turn it round.

It always still falls. The 2 went to exactly the place that the 3 had left. The numbers before that place are larger than 3, so they are larger than 2. The numbers behind it are smaller than 2, because 3 was the smallest one in the tail that is greater than 2.

The stop may also lie further to the right. After 1243 one passes 3 and 4 and stops at 2. It changes places with 3, which gives 1342, and the tail 42 turned round gives 1324. The 1 before the stop remains, because there are still later lines that begin with 1. Only 4321 has no place to stop, and there the book ends. A book that starts with the first line, goes from each line to the very next one and stops at the last is complete.

![Figure 7. The book of the small mast with its 24 lines. The two lines of the example are marked.](figs/07-en.svg)

The big book has the same order, with six blocks of twenty lines. The mayor, 123, stands on line 1, and the cow, 321, on line 45. What comes after the cow? In 321 the recipe finds no place to stop, and yet the book goes on, because three flags are still in the drawer. So Fendrisk writes these three behind the signal in falling order, 321654. This is the last of the six permutations that begin with 321. Now one passes 4, 5 and 6 and stops at 1. The smallest larger number in the tail is 4, and the rule gives 324156. The next signal is 324.

## The road so far

![Figure 8. From the hay on the carpet to a complete book.](figs/08-en.svg)

There are 120 signals because the first place has six choices, the second always has five and the third always has four. The book is complete because it runs from the first line to the last, and each line is followed by the very next one.

::: {.verse}
**The Next Line**

| From the end the numbers rise.
| Stop at one of smaller size.
| Search the tail: the smallest there
| That is larger makes a pair.
| Change the two. Then turn about
| All the tail, and write it out.
| Do they fall from start to end?
| Put away your pen, my friend.
:::

When the book was finished, Fendrisk found one more list on his desk, with four names for a rowing boat: the baker, the pilot, Edmund, Oliver. Below it somebody had written Oliver, Edmund, the pilot, the baker. He dipped his pen to give the second crew a line of its own. But is it a second crew?

## The mathematical secret

> **Arrangements.** An arrangement of $k$ things out of $n$ is a list of $k$ different things out of the $n$. The order counts. Their number is
>
> $$n^{\underline k}=n\,(n-1)\cdots(n-k+1),\qquad n^{\underline0}=1$$
>
> A permutation of $n$ things is an arrangement of all of them. There are $n!=n\,(n-1)\cdots2\cdot1$ permutations, and $0!=1$.
>
> If a thing may come again, there are $n^k$ lists of length $k$.

*How to read the signs.* $n^{\underline k}$ is a product of $k$ factors that starts with $n$ and goes down by one each time. It is called a falling factorial. For the flags, $n=6$ and $k=3$. If $k$ is greater than $n$, one of the factors is $0$, and the number is $0$. If $k$ is not greater than $n$, then $n^{\underline k}=\frac{n!}{(n-k)!}$.

*Why it is true.* However the first places were filled, the number of things that are left is always the same: one fewer at each step. So the product rule may multiply these numbers.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Arrangement | Three flags on a rope, read from the top | Signals, passwords without a repeated sign, the first three places in a race |
| Falling factorial | A drawer that has one flag fewer at each step | Counting without a list |
| Permutation | All flags go up, and only the order is left | Queues, seating plans, the order of cards |
| A thing may come again | A drawer with many flags of each kind | Number locks, where $n^k$ is right |
| The next line | The tail falls, so the number before it must grow | Writing down all orders and leaving none out |

## Think about it

1. Ten people run a race, and nobody arrives together with another. In how many ways can the first three places go?
2. In a second drawer lie many flags of each of the six kinds. How many signals of three flags have at least two flags of the same kind?
3. Which line comes after 1432 in the book of the small mast? And what is the last line of the big book, with three flags out of six?

::: {.answers}
**Answers.** 1. $10\cdot9\cdot8=720$, because there are ten people for the first place, nine for the second and eight for the third. 2. All signals together are $6^3=216$. Of these, 120 have three different flags. So $216-120=96$ have at least two flags of the same kind. 3. The tail 432 falls, and 1 stands before it. The smallest larger number is 2, the exchange gives 2431, and the tail turned round gives 2134. The last line of the big book is 654. With the flags of the drawer behind it, it reads 654321, and this falls all the way.
:::

## History notes

**A word that was in the book.** Before the battle of Trafalgar in 1805, Admiral Nelson wanted to tell his fleet: "England confides that every man will do his duty." His signal officer Pasco asked to put "expects" in place of "confides", because "expects" is in the vocabulary, and "confides" must be spelt. Nelson agreed. The signal needed twelve hoists of flags, eight for whole words and four for the letters of "duty". A code of this kind gives a number to each word, and a word that has no number costs one hoist for each letter.

*Source: "Admiral Lord Nelson and his Navy", page on the signal "England expects", aboutnelson.co.uk.*

**Twelve bells.** English bell ringers ring a row of bells in one order, then in another. A book of 1671, "Tintinnalogia", prints a table of how many orders there are: 6 for three bells, 24 for four, 5040 for seven, and 479,001,600 for twelve. The book also says how long twelve men would need for all of them, if they ring 720 orders in an hour, day and night: more than seventy-five years. These numbers are the factorials.

*Source: Tintinnalogia, or, the Art of Ringing, London 1671, Project Gutenberg, book 18567.*
