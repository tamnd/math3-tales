---
title: Hard to Find, Quick to Check
form: 2
quote: "How did I find it? I had time."
by: "The man on the quay, with a list in his hand"
---

There was daylight for twenty ways on the water, and not for twenty-one. On the last evening of autumn the pilot looks at the lamp on each of the twenty islands of the outer waters. She starts from No. 1, where the harbour lies, and there she has to end. Twenty islands and home again with only twenty ways: that can be done only if she comes to no island twice.

In Chapter 10 there was already a question of this kind, and nobody had a rule for it. Now the boat was to leave at four, and it was noon.

![Figure 1. The twenty islands and the thirty ways between them. The harbour lies on No. 1. From each island there are three ways.](figs/01-en.svg)

"With so many ways one cannot go wrong," said Oliver, and he took a piece of chalk.

## Oliver's chalk

He began 1, 2, 8, 7, 16, 20, 15, 14, 5, 4, 12, 13, 19, 18, 17, 9, 10, 3. Then he stopped. From island 3 there are ways to 2, 4 and 10, and he had been on all three. The islands 6 and 11 were still waiting, one at the top of the chart and one at the bottom.

![Figure 2. Oliver's first try. After 18 islands there is no way on.](figs/02-en.svg)

He wiped the board and tried again: 1, 2, 3, 4, 5, 14, 13, 12, 11, 10, 9, 8, 7, 6, 15, 20, 19, 18, 17, 16. That was all twenty! But from 16 there is no way to 1. "She could spend the night there," said Oliver, "and it would be a nice round trip for the most part." By three o'clock he had wiped the board so often that the chart under the chalk was getting pale.

## The man who had time

Then somebody knocked. It was the man who had once wanted to know whether boat 58 was in the harbour book. He had heard about the lamps, and he held out a list.

1, 2, 8, 9, 10, 3, 4, 12, 11, 18, 17, 16, 7, 6, 15, 20, 19, 13, 14, 5.

Alice asked him how he had found it.

"I had time," said the man.

You need not know more about it, and you need not trust him either. Put your finger on Figure 1 and follow the list. There are two things to check. Is each of the numbers from 1 to 20 there? And is there a way for each step, also for the last one, from 5 back to 1?

| List | Islands that are missing | Steps without a way | Round trip? |
|---|---|---|---|
| Oliver's first | 6 and 11 | from 3 to 1 | no |
| Oliver's second | none | from 16 to 1 | no |
| The man's | none | none | yes |

That is twenty ticks and twenty looks at the chart. Even Oliver, with one look in a second, is finished in less than a minute. For a hundred islands it would be a hundred ticks and a hundred looks. Checking is a matter of steps that grow like $n$.

![Figure 3. The man's list on the chart. It passes each island once and closes.](figs/03-en.svg)

::: {.verse}
**The List**

| How long he looked he does not say.
| We do not ask him for his art.
| A finger follows, way by way,
| And comes back home to where we start.
|
| But what if no one brings a list?
| Then who of us can tell from here
| If none exists, or one was missed
| That somebody will find next year?
:::

## What finding costs

And how long does it take to *find* such a list, if one has to be sure not to miss it? One could write down all orders of the other nineteen islands. That is $19!$, about $1{.}2\cdot10^{17}$. A machine that checks a billion lists in a second would have to work for almost four years.

It is better to follow the ways, as Oliver did. From the harbour there are 3 ways. From each later island there are at most 2, since by the third one has just come. After 19 steps that makes at most $3\cdot2^{18}=786\,432$ walks. For the machine this is nothing, and so for twenty islands the matter is settled: a program finds that there are 30 different round trips.

But what about other charts with three ways from each island, which may also cross, and with more islands? Each further island doubles the number.

| Islands | Walks, at most | Time with a billion walks in a second |
|---:|---:|---|
| 20 | $3\cdot2^{18}=786\,432$ | less than a thousandth of a second |
| 50 | $3\cdot2^{48}\approx8{.}4\cdot10^{14}$ | almost ten days |
| 100 | $3\cdot2^{98}\approx9{.}5\cdot10^{29}$ | 30 million million years |

![Figure 4. Charts with 4 to 10 islands and three ways from each. Blue: the steps for checking a list. Orange: the walks that one has to follow, at most.](figs/04-en.svg)

This is the Doubler from the regatta in 16.3. There are cleverer methods, and on many charts they are quick. But one has to think of the worst chart, and there none of them can promise to escape the Doubler: with each further island the steps may still be multiplied by a fixed number that is larger than 1.

We shall call a method **fast** if it needs at most $n^2$ steps, or $n^3$, or some other fixed power of $n$, on each chart with $n$ islands. For a hundred islands $n^3$ is a million steps, and the machine is finished before one has blinked. A fast method for the round trip has not been found by anybody.

"So it cannot be done," said Oliver.

This is where one has to be careful. We know only that nobody has found such a method. If one says that it cannot be done, one speaks of all methods, also of those that nobody has thought of yet. Can one ever know such a thing?

## The floor under all methods

Yes, sometimes one can, and here we come back to the slips that fell on the floor in 16.4. We asked whether 1000 slips can be sorted with fewer looks than merge sort needs. Let us begin with three slips $a$, $b$, $c$.

They can have fallen in $3!=6$ orders. A look compares two slips, and the answer is one of two: the left one is smaller, or it is not. After two looks there are at most $2\cdot2=4$ different lists of answers. But there are 6 orders, so two of them must get the same answers. Then the method, whatever it is, does the same with both, and one of them comes out wrong. Two looks are not enough. Nobody asked how the method works.

![Figure 5. The questions for three slips. Six orders need six ends, and with two looks there are at most four.](figs/05-en.svg)

In the same way, $h$ looks give at most $2^h$ lists of answers, and $n$ slips have $n!$ orders. So a method that only compares needs, for some order of the slips, at least so many looks that $2^h\ge n!$.

| Slips | Orders | No method below | Merge sort at most |
|---:|---:|---:|---:|
| 3 | 6 | 3 | 3 |
| 4 | 24 | 5 | 5 |
| 5 | 120 | 7 | 8 |
| 8 | 40 320 | 16 | 17 |
| 1000 | 1000! | 8530 | 8977 |

(A machine has multiplied out $1000!$. It lies between $2^{8529}$ and $2^{8530}$.) So the best method that anybody will ever find saves at most 447 of the 8977 looks. That is a floor under all methods, also those of the next thousand years. It holds as long as they only compare. If one has a numbered hook for each boat, as in 16.2, one hangs up each slip without comparing at all.

## Nobody knows

For the round trip there is no such proof. Nobody has a fast method, and nobody can show that there is none.

Professor Abel had come to see the boat off. "Suppose a chart has no round trip," he said. "What would you show me, so that I believe you?"

Alice thought about it. If there is one, she shows the list. If there is none, she could show an island with only one way. But a chart can fail without such an island. For some charts there is a good reason, and for the others she would have to try everything while he stands beside her. Nobody knows whether each no has a reason that is quick to check.

Questions like this one are found everywhere. Can this map be painted with three colours, as in Chapter 13? If somebody says yes, he shows the painting, and one looks at each border once. The questions whose yes can be checked fast in this way are called **NP**. Those that can be answered by a fast method are called **P**.

Some of these questions can be led back to others. Oliver, for example, asks for less: a walk that comes to each island once and may begin and end anywhere, like his second try. Draw one more island, No. 21, with a way to each of the twenty, and ask for a round trip through all 21. If there is one, take No. 21 out, and what is left is a walk for Oliver. And if there is a walk for Oliver, No. 21 joins its two ends. So a fast method for round trips would also be a fast method for Oliver's walks.

The next thing we take on trust, because the proof fills some chapters of a later book. *Every* question in NP can be led back to the round trip, also the one of the three colours. If somebody finds a fast method for the round trip, there is one for all of them. And if a single one of them has no fast method, then the round trip has none either.

"So everything depends on one question," said Alice. "If a yes is quick to check, is there always a fast way to the answer?"

In short: is P the same as NP? This has been open for more than fifty years. Most people who work on it believe that the answer is no, but nobody has a proof.

## Before dark

At four the pilot put the list on the seat, laid a stone on it and rowed off. From the quay they saw how one lamp after the other was looked at. At No. 14 it was getting dim, at No. 5 the first star stood over the roofs, and when the boat knocked against the steps of No. 1, one could just still tell a black cat from a grey one.

![Figure 6. The boat is back.](figs/06-en.svg)

## The road so far

![Figure 7. From the chalk to the open question.](figs/07-en.svg)

::: {.verse}
**Back before Dark**

| For slips in order we can show
| A floor, and no one gets below.
| For round trips nobody has found
| A quick way, or such solid ground.
|
| The lamp is lit. The boat is back
| Before the harbour roofs are black.
| This chart is done. And is there one
| Fast way for all? So far, there's none.
:::

The boat is back, and the chapter is finished, and with it the book. But one evening is left over. There are things to try with string and paper, there are puzzles, and the last page looks back at all sixteen chapters.

## The mathematical secret

> **A floor for sorting.** Each method that sorts $n$ different things by comparing two at a time needs, for some order of the things, at least
> $$\lceil\log_2n!\rceil$$
> comparisons. That is $\Omega(n\log n)$, so merge sort is the best possible up to a factor.
>
> **Quick to find and quick to check**, for questions with the answer yes or no about something of size $n$:
>
> - A question is in **P** if some method finds the answer in $O(n^k)$ steps, with a fixed number $k$.
> - A question is in **NP** if for each yes there is a **certificate**, something that one can show and that is checked in $O(n^k)$ steps.
>
> Each question in P is in NP. **Whether P and NP are the same, nobody knows.**
>
> A question in NP is **NP-complete** if each question in NP can be led back to it: a fast method turns each case of the other question into a case of this one with the same answer. So a fast method for this one would give a fast method for all. "Has this graph a Hamiltonian cycle?" and "Can this graph be coloured with three colours?" are NP-complete.

How to read the signs: $\Omega$ is the floor of 16.2, and $\lceil\,\rceil$ means rounded up. A Hamiltonian cycle is the round trip of the tale: it visits each point of the graph once and comes back. The letters NP do not stand for "not P". They come from an older description, by a machine that may guess.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Certificate | The man's list | To check a yes without trusting anybody |
| P | A method that is home before dark | Questions with a fast way to the answer |
| NP | A finger on the chart | Questions whose yes is quick to check |
| Floor for all methods | Six orders, four lists of answers | To prove that something cannot be done faster |
| NP-complete | Many questions on one rope | One fast method would be enough for all |

## Think about it

1. Somebody brings the list 1, 6, 7, 16, 20, 19, 13, 12, 11, 18, 17, 9, 8, 2, 3, 4, 5, 14, 15, 6. Is it a round trip?
2. Twenty-five islands lie in five rows of five, and there are ways only between neighbours in a row or in a column. Show in a quick way that there is no round trip.
3. Why are four looks not enough to sort four slips, whatever method one uses?

::: {.answers}
**Answers.** 1. No. There is a way for each step, also from 6 to 1, but 6 stands in the list twice and 10 is missing. 2. Colour the islands red and white like a chessboard, with red corners. That makes 13 red and 12 white ones, and each way joins red to white. On a round trip red and white take turns, so there would have to be equally many of both. This reason for a no is quick to check. But it helps only on charts where two colours are enough and do not come out equally often. 3. Four looks give at most $2^4=16$ lists of answers, and there are 24 orders. So two orders get the same answers, and one of them comes out wrong.
:::

## History notes

**One question out of many.** In 1971 Stephen Cook showed that there are questions in NP to which all the others can be led back. A year later Richard Karp showed the same for 20 more, the round trip and the painting of graphs among them. Leonid Levin had similar results at about the same time, without knowing of theirs. Karp wrote later that most of the proofs were easy to find, but that he failed with the round trip in graphs without directions. Eugene Lawler and Robert Tarjan found that proof, each on his own.

*Source: S. Cook, The P versus NP Problem, Clay Mathematics Institute; R. M. Karp, introduction to the reprint of Reducibility Among Combinatorial Problems, in 50 Years of Integer Programming, Springer, 2010.*

**A hundred beds.** The Clay Mathematics Institute explains its prize problem in this way. Four hundred students want to live in a house with a hundred places, and the dean has a list of pairs who must not both get in. If somebody proposes a hundred names, the check is easy. But there are more ways to choose a hundred out of four hundred than there are atoms in the known universe, and nobody has proved that there is no better way than a hopeless search.

*Source: Clay Mathematics Institute, page on P vs NP.*
