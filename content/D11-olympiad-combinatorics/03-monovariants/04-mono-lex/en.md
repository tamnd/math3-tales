---
title: The Bag That Gets Fuller
form: 2
quote: "I have been nearly empty for eleven years."
by: "A bag, when somebody tried to lift it"
---

On the tag of the bag stood, in the handwriting of Corbren's aunt: *When this is empty, you may go home.* She had kept the marble hall before him, and she was known to be fond of company.

In the bag lay six wooden balls with numbers on them: two balls with a 3, one with a 2 and three with a 1. How to empty the bag was written on the back of the tag.

**Take one ball out. Then put in as many new balls as you like, a hundred, a million or none at all. But each new ball must have a smaller number than the ball that you took out.**

So for a 3 you may put in balls with a 2 and balls with a 1. For a 2 you may put in only balls with a 1. For a 1 nothing comes in, because there is no smaller number here. The ball that was taken out goes down to the cellar.

![Figure 1. The three kinds of moves. What goes out is on the left, and what may come in for it is on the right.](figs/01-en.svg)

Must the bag get empty at some time? Whoever plays may decide before each move which ball goes out and what comes in, and is allowed to be as unreasonable as he likes. Try it with slips of paper and a pot. Try to play in such a way that the pot never gets empty.

## Six balls, and then a hundred and fifty-eight

Alice took out the balls, and Corbren fetched the new ones from the cellar with a wheelbarrow that squeaked. Professor Abel sat on the bench, on which the bag stood too, and read.

| Move | Out | In | Balls in the bag |
|---|---|---|---:|
| start | | | 6 |
| 1 | a 3 | four 2s and two 1s | 11 |
| 2 | a 2 | nine 1s | 19 |
| 3 | a 1 | | 18 |
| 4 | a 3 | thirty 2s and twelve 1s | 59 |
| 5 | a 2 | a hundred 1s | 158 |

After each move the professor politely moved aside a little. After the fifth the bench was full, and he read on sitting on the floor.

![Figure 2. The bag after each move, and the place that is left on the bench.](figs/02-en.svg)

"It will never be empty," said Oliver. "We have taken out five balls, and now there are a hundred and fifty-two more than before."

The number of balls goes down only when a 1 is taken out, or when somebody puts nothing in. If one adds up the numbers on the balls instead, it is no better. At the start the sum is $3+3+2+1+1+1=11$, and after the first move it is already $18$.

## Oliver's price list

In the tale of the pegs a hole near the goal weighed more than a hole in the cellar, and this helped. So Oliver gave the balls different weights. A 1 weighs $1$, a 2 weighs $10$ and a 3 weighs $100$. Then he weighed the run again from the start.

| After move | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Weight of the bag | 213 | 155 | 154 | 153 | 365 | 455 |

For three moves all went well. Then a 3 went out, which is $100$ less, and thirty 2s and twelve 1s came in, which is $312$ more. The list broke.

"Then a 3 weighs a thousand," said Oliver.

Corbren looked at him kindly and took hold of the barrow. A 1 must weigh something, or nothing would fall when a 1 goes out. But then, whatever weight a 2 gets, enough 1s together weigh more than it, and Corbren brings that many. Say a 1 weighs $1$. If a 2 weighs $10$, eleven 1s are enough, and if it weighs a million, a million and one are enough. A weight must be fixed before the game, and Corbren chooses his load after it. So **no price list is safe from him**.

This does not come from bad weights. It comes from adding. In a sum many small things can together outweigh a large one, and here this must never happen.

## The first place decides

Alice stopped adding. She wrote the three counts beside each other, first the 3s, then the 2s, then the 1s, and the start was $(2,1,3)$. Then she compared such lists in the way in which a dictionary compares words.

In a dictionary *azure* stands before *bad*. The z in *azure* is the last letter of the alphabet, but nobody looks at it, because the first letters, a and b, have already decided. Only if the first letters are the same does one look at the second ones.

It is the same with lists of numbers. **Go through both lists from the left to the first place where they differ. The list with the smaller number at this place is the smaller list, whatever comes after it.** This is called the **lexicographic order**, and a lexicon is just a dictionary.

![Figure 3. Three comparisons from our run. The coloured place is the first one where the lists differ, and it decides. What is pale does not count.](figs/03-en.svg)

So $(0,33,125)$ is smaller than $(2,1,3)$, although it is so much fatter. Now each kind of move can be checked.

| Out | Number of 3s | Number of 2s | Number of 1s | It is decided by |
|---|---|---|---|---|
| a 3 | 1 less | any change upwards | any change upwards | the 3s |
| a 2 | the same | 1 less | any change upwards | the 2s |
| a 1 | the same | the same | 1 less | the 1s |

In each line the first place that changes has gone down. So each move makes the list smaller, and it does not matter how many barrows come up from the cellar. The list is a monovariant that never stands still, made of three numbers in a fixed order:

$$(2,1,3)>(1,5,5)>(1,4,14)>(1,4,13)>(0,34,25)>(0,33,125)$$

::: {.verse}
**What the Aunt Wrote on the Tag**

| Take out a Three, and what comes in?
|     A thousand Twos or more.
| They roll and rumble through the hall
|     And stop the cellar door.
|
| Take out a Two, and Ones pour in
|     Like rice out of a sack.
| The bag may swell, the bench may break,
|     That Two is not put back.
:::

## Why this must come to an end

Alice was not finished. A whole number that falls has only so many steps down to $0$. Below the list $(1,0,0)$, however, there are endlessly many others: $(0,1,0)$, $(0,2,0)$, $(0,1000,7)$ and so on. Why should one not wander about among them for ever?

Look at the 3s alone. No move brings in a 3, so their number never goes up, and it can fall only a few times, in our bag twice at most. After its last fall nobody takes out a 3 any more. Perhaps one is still lying there, because the player does not want to touch it. It does not matter: a 3 that stays in the bag brings nothing in.

From then on no new 2s come in either, for 2s come only in exchange for a 3. So now the number of 2s can only fall. Perhaps it is enormous. But it is a whole number too, and at some time it falls for the last time.

From then on no new 1s come in, and each move takes one 1 away. So the moves come to an end. And why is the bag empty then? As long as a ball is in it, whatever its number, one can take that ball out. So **the game can stop only with an empty bag**, and the 3 that nobody wanted had to come out too.

![Figure 4. A whole run from two balls with a 3 to the empty bag, in 23 moves. After the last fall of the 3s no 2s arrive, and after the last fall of the 2s no 1s arrive.](figs/04-en.svg)

If there were four or ten kinds of balls, the same thought would go round four or ten times. So for lists of a **fixed length** with whole numbers that are not negative: such a list cannot fall for ever in the order of the dictionary.

## An end without a date

"So when is it empty?" asked Professor Abel from below.

Take the smallest case, a bag with one single 2. In the first move the 2 goes out, and some number of 1s comes in. After that each move takes one of them away.

| 1s that come in for the 2 | 0 | 5 | 100 | 1,000,000 |
|---|---:|---:|---:|---:|
| Moves until the bag is empty | 1 | 6 | 101 | 1,000,001 |

Each single run comes to an end. But there is no number of moves that is enough for all runs, because Corbren can always bring one more. "It will be over" is true at the start. "After a million moves it will be over" is not.

![Figure 5. One ball with a 2, and what may become of it. Each row is a run, and each row ends. There is no longest row.](figs/05-en.svg)

That is also the deeper reason why Oliver found no weights. Suppose that every bag had a whole number, never negative, that fell at each move. If this number were $500$ for the bag with one 2, there could be at most $500$ moves. But Corbren brings five hundred 1s, and the run has $501$ moves. The same happens with any other number in place of $500$. So there is **no single whole number** that falls at each move, and one really needs the list.

## A dictionary without a first page

The words "fixed length" are easily overlooked. In a real dictionary the words have different lengths. Alice imagined a country whose people can say only a and b, and she wrote down some words of their dictionary:

$$\text{b},\quad \text{ab},\quad \text{aab},\quad \text{aaab},\quad \text{aaaab},\ \ldots$$

![Figure 6. Each new word stands farther towards the front than the one before. One can always find another one, and none of them is the first.](figs/06-en.svg)

The word *ab* stands before *b*, since a comes before b. The word *aab* stands before *ab*: the first letters agree, and at the second place a comes before b. So it goes on for ever. Each word has one place more than the last one, and so the place that falls is a new one each time. For the bag this cannot happen, because it has three places and never gets a fourth.

## The road so far

The sign of such a problem is a move that makes one thing less and may make other things more, as many as it likes. Then ask which things count more and which count less, write them down in this order, and check for each kind of move that the first place that changes goes down.

![Figure 7. From the heap of balls to the list. The last box says what the list does not tell.](figs/07-en.svg)

Towards evening the barrow lost its wheel. Corbren put it in a corner, and from then on nothing new came in. There were still $33+125=158$ balls in the bag. After $158$ more moves, $163$ in all, the bag fell over, because nothing held it up any longer, and Professor Abel sat down on the bench again and turned a page.

He had known since noon that this would happen, and he had not been able to tell anybody when. Is there also a thing of which one can say, at the start and to the minute, when it will be over?

## The mathematical secret

> **Lexicographic order.** Let $a=(a_1,\ldots,a_k)$ and $b=(b_1,\ldots,b_k)$ be two different lists of the same length, and let $i$ be the first place with $a_i\neq b_i$. Then $a < b$ if $a_i<b_i$.
>
> **It must stop.** If all entries are whole numbers and none is negative, then no list of fixed length $k$ falls for ever in this order. The first entry never rises, so it falls only finitely often. After its last fall the same holds for the second entry, and so on to the last one. In the game of the bag a move is possible as long as a ball is there, so the last list is $(0,0,0)$.
>
> **The bag.** With $c_j$ balls of the number $j$, each move makes the list $(c_3,c_2,c_1)$ smaller. So each run ends.
>
> **No bound.** From the list $(0,1,0)$ there are runs with $m+1$ moves for each $m=0,1,2,\ldots$

The small numbers below the letters only say which place in the list is meant: $a_2$ is the second entry of $a$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The first place decides | *azure* stands before *bad* | Compare lists without adding |
| No fixed weights | Corbren with his barrow | Know when adding cannot help |
| One place after the other | The last 3, then the last 2, then the last 1 | See why a falling list must stop |
| An end without a date | A single 2 and a million 1s | Keep "it ends" and "it ends before" apart |
| Fixed length | b, ab, aab, aaab | See where the order of a dictionary promises nothing |

## Think about it

1. Put these lists in order, the smallest first: $(1,5,2)$, $(1,4,9)$, $(0,9,9)$, $(1,5,0)$.
2. Somebody changes the rule. For a 1 one may now put in a single new 1. Which line of the table of moves breaks, and can the game go on for ever?
3. Each visitor has silver coins and copper coins. At each move he either gives away one copper coin, or he gives away one silver coin and gets as many copper coins as he likes. Must he stop? Can one say at the start how many moves he has at most?

::: {.answers}
**Answers.** 1. $(0,9,9)$, $(1,4,9)$, $(1,5,0)$, $(1,5,2)$. The last two agree in the first two places, so the third one decides. 2. The last line. The list stays the same when a 1 goes out and a 1 comes in, and one can repeat this for ever. 3. He must stop, because the list (silver, copper) gets smaller at each move. If he has at least one silver coin, no number is large enough for all runs, since he may ask for more copper coins than that number. Without silver coins there are exactly as many moves as copper coins.
:::

## History notes

**Will it ever stop?** In June 1949 a conference on the new calculating machines was held in Cambridge, and Alan Turing spoke there about how to check a long list of instructions for a machine. He asked also for a reason why the machine comes to an end. For a mathematician, he said, it would be natural to name a quantity that gets smaller all the time, and he named ordinal numbers. Our lists of three numbers, in the order of the dictionary, are a small example of these. For those who found this too learned he had a plainer way with a whole number, since his machine could not hold a number larger than $2^{40}$.

*Source: C. B. Jones, "Turing and Software Verification", Newcastle University, technical report CS-TR-1441, 2014; A. Turing, "Checking a large routine", 1949, Turing Digital Archive, AMT/B/8.*
