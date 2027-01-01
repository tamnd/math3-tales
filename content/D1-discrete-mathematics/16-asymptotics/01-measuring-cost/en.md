---
title: Steps, Not Minutes
form: 2
quote: "Your boat is on the last page you will look at. It always is, because then you stop looking."
by: "Rule on the wall of the harbour office"
---

The harbour pilot had no name. She had never missed it, for whenever somebody on the quay shouted "Pilot!", she was the only one who turned round. Every evening she took her small boat from landing stage to landing stage, all through the harbour, to see that everything was tied up, and she had to be back before dark. This evening she could not start. On the quay stood a man who had bought boat 58 that morning. He wanted to know whether it was in the harbour book, and he had time.

The harbour book lists 1000 boats. Each boat has a number painted on its bow, and the book has one number on each line. The boats stand in it in the order in which they first came in, so boat 37 comes before boat 80, and boat 80 before boat 14. Many numbers are missing, because boats sink, or become restaurants.

"How long will it take?" asked the man.

## Whose minutes?

The pilot reads four numbers in a second. Oliver, who follows the lines with his finger and says each number aloud, reads one. So the man could have two honest answers to one question.

| Reader | Looks for the whole book | Time |
|---|---:|---:|
| The pilot, four looks in a second | 1000 | 250 seconds, or 4 minutes 10 seconds |
| Oliver, one look in a second | 1000 | 1000 seconds, or 16 minutes 40 seconds |

The minutes depend on the reader, and also on her glasses and the lamp. The number in the middle belongs to the way of searching itself, and it is the same for both. So Alice wrote down looks instead of minutes. One look means: read one number and compare it with 58.

![Figure 1. Two readers go through the same book. One look and one second are drawn with the same length. The looks are equal, the seconds are not.](figs/01-en.svg)

A way of working that is written as a finite list of instructions, so that anybody could follow it, is called an **algorithm**. A **step** is one small act that takes a given worker about the same time whenever he does it, for example comparing two numbers. A computer has its steps as well: to add two numbers, to compare them, to read one place of its memory. If all steps are of one kind, as the looks are here, each worker can turn them into his own minutes with one multiplication.

## The unlucky man

How many looks does the plain way need, from the first line to the last? It depends on the luck of the man. If his boat is on line 1, one look is enough. If it is on line 1000, it takes 1000 looks. And if it is not in the book at all, it takes 1000 looks as well, because nobody can say "it is not here" before the last line has been read.

![Figure 2. The same book and three kinds of luck. The grey lines are the ones that have been read.](figs/02-en.svg)

Oliver proposed the average. Suppose that the boat is in the book and that each line is equally likely. The first line and the last take $1+1000$ looks together, the second and the last but one take $2+999$, and so each pair takes $1001$. That makes $500.5$ looks for one search on average.

But a man on a quay does not want to hear what happens to the average man. He wants a promise. So one counts the worst that can happen. The number of lines, here $n=1000$, is called the **size** of the input. The **running time** of an algorithm is the largest number of steps that it takes on any input of size $n$, and it is written $T(n)$. For reading line by line we have $T(n)=n$ looks. That is a promise for each boat, whether it is there or not.

Sometimes the size consists of two numbers. On her round, the pilot stops at each landing stage and looks along each way that begins there. In a harbour with $n$ stages and $m$ ways she makes $n$ stops, but $2m$ looks, because she sees each way twice, once from each end. If a stop costs her five steps and a look costs one, the round takes $5n+2m$ steps. This is never more than $5$ times $n+m$.

![Figure 3. A small harbour with 5 landing stages and 6 ways. An orange mark is one look along one way: 12 in all.](figs/03-en.svg)

## The book in the bottom drawer

In the bottom drawer Alice found a second book. It had the same 1000 boats, but somebody had once written them down in the order of their numbers, from the smallest to the largest. She opened it in the middle.

To let everybody see what she did, she copied fifteen boats on a strip of paper. The number in the middle was 42. Boat 58 has a larger number, and to the left of 42 there are only smaller ones. So the whole left part was done with, and 42 as well. Euclid the cat, who likes a place that nobody needs, sat down on it.

![Figure 4. The search for 58 on the sorted strip. The grey numbers are no longer needed, and Euclid sits on some of them.](figs/04-en.svg)

| Look | Numbers that are left | The middle | What it says |
|---|---|---:|---|
| 1 | 15, from 3 to 94 | 42 | too small, go right |
| 2 | 7, from 49 to 94 | 66 | too large, go left |
| 3 | 3, from 49 to 58 | 55 | too small, go right |
| 4 | 1, only 58 | 58 | found |

This is called **binary search**: look in the middle, throw one half away, and do the same with the rest. If the man had asked for boat 60, the four looks would have been the same, but the last one would say "too small". Then no number is left, and the answer is that boat 60 is not in the book.

Oliver was delighted, and he did the same with the first book, because it lay on top. On his strip the middle was 42, so he gave the left part to the cat. Then came 21, 55 and 30, and nothing was left. He went out and told the man, very politely, that there was no boat 58 in this harbour.

"I am standing on it," said the man.

![Figure 5. Oliver's strip in the order of arrival. The cat got the left part, and 58 was in it.](figs/05-en.svg)

::: {.verse}
**The Cat on the Book**

| The cat sits down on half the book.
| There is no need for you to look
| At any page beneath the cat.
| A sorted book makes sure of that.
|
| But if the numbers stand pell-mell,
| What lies beneath him, who can tell?
| The boat you want may well be there,
| And he's asleep, and doesn't care.
:::

## What the cat promises

Why may we believe the sorted book? Look at one sentence: *If the boat is in the book, it is in the part without the cat.* Before the first look it is true, because the cat is still under the stove and the part without him is the whole book. Each look keeps it true. If the middle number is too small, then every number on its left is smaller still, and the cat may have them all. If it is too large, the same is true of the numbers on its right. And when nothing is left, the sentence says that the boat is not in the book.

A sentence that is true before the first round, and that each round keeps true, is called a **loop invariant**. It is the usual way to be sure of a method that repeats itself. In the order of arrival the first look already broke it. To the left of 42 there was a larger number, namely 58 itself.

## Ten looks

Now the promise. How many looks can the sorted book need at most? Take the middle number away from 15 numbers, and 7 are left on each side. In a row of 16 numbers two stand in the middle, and Alice always takes the right one of the two. Then 8 are left on the left side and 7 on the right. The larger part is never more than half of what we had.

![Figure 6. Take away the middle, and no part is longer than half: 15 gives 7 and 7, and 16 gives 8 and 7.](figs/06-en.svg)

So after one look at most 500 of the 1000 boats are left, then 250, then 125. Half of 125 is no whole number, so at most 62, and then 31, 15, 7, 3, 1 and 0. These are ten looks. A boat with a smaller number than all others really needs the ten: it goes to the left each time, and the left part is never the shorter one.

![Figure 7. The largest number of boats that can be left after each look. After ten looks there is none.](figs/07-en.svg)

The question "how often can I halve $n$ until nothing is left?" has a short answer. The logarithm $\log_2n$ says to which power one must raise 2 to get $n$. As $2^9=512$ and $2^{10}=1024$, the number $\log_21000$ lies between 9 and 10. Rounded down, it is 9, and so 9 halvings bring 1000 boats down to a single one. In the row above these are the steps from 1000 to 1. But the single boat has to be looked at as well, and that is one look more:

$$T(n)=\lfloor\log_2n\rfloor+1$$

The two brackets with feet mean "round down to a whole number". For a book with a million boats the formula gives 20.

| Boats in the book | Line by line, at most | With the middle, at most |
|---:|---:|---:|
| 15 | 15 | 4 |
| 1000 | 1000 | 10 |
| 1 000 000 | 1 000 000 | 20 |

With a million boats, the quick pilot reads line by line for up to 250 000 seconds, which is about 69 hours. Oliver, with his finger and the sorted book, is done after 20 seconds.

## The road so far

![Figure 8. From minutes to ten looks.](figs/08-en.svg)

The man got his answer, and the pilot got into her boat, though it was late and she had to leave out the last three stages. Alice put both books back. She wondered who had written the second one, and how many evenings that had cost.

::: {.verse}
**Ten Looks**

| A thousand boats, and one to find.
| Count looks, and leave the clock behind.
| Read line by line: the worst you do
| Is read the thousand entries through.
|
| But sorted numbers, cut in two,
| Leave only half of them to you.
| Five hundred, then two-fifty, then
| You never have to look past ten.
:::

On the way home Oliver had an idea. If the pilot found a reader who was three times as fast as she is, would she still need a better way of searching?

## The mathematical secret

> An **algorithm** is a finite list of instructions that leads from an input, for example a list and a number, to an answer. Its **running time** $T(n)$ is the largest number of steps that it takes on an input of size $n$.
>
> **Reading line by line** takes at most $n$ looks in a list of $n$ numbers. If the number is in the list, and each place is equally likely, the average is $\dfrac{n+1}2$.
>
> **Binary search** needs a sorted list. It takes at most $\lfloor\log_2n\rfloor+1$ looks for $n\ge1$.
>
> **Why it is right:** the sentence "if the number is in the list, it is in the part that is left" is true at the start, and each look keeps it true. Such a sentence is a **loop invariant**.

How to read the signs: $T(n)$ is read "T of n". It is a number that depends on $n$, and it is no product. $\log_2n$ is the number $k$ with $2^k=n$. The brackets $\lfloor\ \rfloor$ round down, so $\lfloor9.97\rfloor=9$. In the average, $n+1$ is what the first and the last line take together.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Step | One look at one number | To measure a method and not its worker |
| Running time | The unlucky man | A promise that holds for each input |
| Binary search | The strip that is halved | To find one name among very many |
| Loop invariant | What the cat promises | To be sure of a method that repeats itself |
| Logarithm | Ten halvings from 1000 | To count the rounds |

## Think about it

1. A sorted book has 2000 boats. How many looks does binary search need at most?
2. The pilot looks for boat 14 on the sorted strip with 15 numbers in Figure 4. Which numbers does she look at?
3. A book has the boats in the order of their numbers, but two neighbouring numbers have changed places. Can binary search go wrong?

::: {.answers}
**Answers.** 1. Eleven. Twice as many boats cost one more look, since the first look halves the book. 2. First 42, then 21, then 8, then 14. 3. Yes. If 42 and 49 change places on the strip, the first look at the middle finds 49. Whoever searches for 42 goes left, and 42 is on the right.
:::

## History notes

**An error of nine years.** In 2006 Joshua Bloch of Google wrote about an error in the binary search that he himself had written for the Java library. It had been there for about nine years. The program found the middle by adding the two ends and halving the sum. In a list of a billion entries or more, this sum can become larger than the largest number for which the program had room. Then it turned into a negative number, and the search broke off. The cure is to add half of the difference to the first end. Bloch also quotes Jon Bentley: the first binary search was published in 1946, and the first one that works for each size appeared in 1962.

*Source: J. Bloch, "Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken", Google Research Blog, 2 June 2006.*
