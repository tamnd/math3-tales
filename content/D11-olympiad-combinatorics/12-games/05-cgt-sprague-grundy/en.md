---
title: Two Games at Once
form: 2
quote: "Visitors are kindly asked not to stand still and think between the two tables."
by: "Sign on the floor of the round room"
---

One table stood at the east window, the other at the west window, and between them lay eleven steps. The champion went from one to the other with their hands behind their back, as if they were visiting two old aunts. The visitors ran after them with their chairs, for everybody wanted to see the next move from close up.

| The question | The rule |
|---|---|
| What is on the left table? | A pile of 5 pebbles. In one move you take one or two. |
| What is on the right table? | A pile of 7 pebbles. In one move you take one, two or three. |
| What do you do in your turn? | You go to one of the two tables and make one move there. |
| Who wins? | The person who makes the last move of all. |
| Who begins? | The guest. |

![Figure 1. The two tables, and what one may take at each of them.](figs/01-en.svg)

Two saucers and twelve beans are enough for this at home. In the first game walk to and fro and trust your luck. Before the second one, ask yourself whether you would rather have only one of the tables.

## Two good tables

Oliver said that he knew both tables already. For a pile one writes a strip of paper, begins at 0, and marks each number as good or bad for the one who has to move (12.1). On the left, 0 and 3 are bad. On the right, 0 and 4 are bad. So he could win at each table if it stood in a room of its own. On the left he would have to take two, so that three are left.

He took two on the left. Three pebbles lay there, and that was bad for the champion. At least it would have been if the champion had moved there. They went to the other table instead and took three from the seven. Now there were three on the left and four on the right. Both piles were bad, and it was Oliver's turn. He took two on the left, the champion took the last one there. He took one on the right, and the champion took the last three.

![Figure 2. Oliver's game. The numbers show the pebbles on the left and on the right table. Dark boxes mean that both tables together are bad for the person who has to move now.](figs/02-en.svg)

"Bad" means: bad for the person who has to move *here*. With two tables nobody has to move here. One can go away.

What do the marks tell us about two tables together, then? If both piles are bad, the two together are bad as well. Whatever somebody does at one table, the other person answers at the same table, and has the last move at both. If one is good and the other bad, the two together are good, for you move at the good table and leave two bad ones. But if both are good? Alice looked for the smallest examples.

| Left | Right | Each of them | Both together |
|---|---|---|---|
| 1 | 1 | good and good | bad: one takes one pebble, the other takes the last |
| 2 | 1 | good and good | good: one takes 1 on the left and leaves 1 and 1 |

Good and good can be either. The two marks are too coarse. Good piles must come in several kinds, and when two of the same kind stand side by side, they cancel each other.

## What does it look like?

With which kind of pile does one know this already? With the heaps from which one may take any number (12.4). There the kinds are the numbers themselves: two heaps cancel if they are equal, and not otherwise. So Alice tried to say for each pile on the tables which of those heaps it looks like.

What does such a heap do? From a heap of two you can make one or zero, and from a heap of five each of the numbers 4, 3, 2, 1, 0. You can reach every smaller number, and you can't stay at your own.

Take the left table, where one takes one or two. The empty table looks like an empty heap, so it gets the number 0. From one pebble you can reach only 0, so it looks like a heap of one: number 1. From two pebbles you can reach 0 and 1. That gives number 2. And from three? You can reach the piles of two and of one. They have the numbers 2 and 1, but the number 0 is missing. Which heap has no move to 0? Only the empty one. So the pile of three looks like an empty heap, and Alice gave it the number 0. This fits with its mark, for it is bad, like the empty table.

Now the rule could be said in one sentence. Look at the numbers of all positions that one move can reach. The **number of the position** is the smallest one that is missing there.

![Figure 3. How a number comes about. From the pile of 2 one reaches the numbers 1 and 0, and 2 is the smallest that is missing. From the pile of 3 one reaches 2 and 1, and 0 is missing.](figs/03-en.svg)

::: {.verse}
**What the Piles Said**

| I asked the piles one move from me:
| What numbers may you be?
| The first said nought, the next said three,
| The last said one. So two is free,
| The smallest, and it goes to me.
:::

It went on quickly. From four pebbles one reaches the piles of 3 and 2 with the numbers 0 and 2, so the pile of 4 has number 1. From five one reaches the piles of 4 and 3 with 1 and 0, so the pile of 5 has number 2. For the right table one may take three as well. Write down the numbers from 0 to 7 yourself before you look at the picture.

![Figure 4. The numbers of both tables. Above stands the number of pebbles, below it in the box the number of the position. The bad piles are dark.](figs/04-en.svg)

On the left the numbers go 0, 1, 2 round and round, on the right 0, 1, 2, 3. The five pebbles have the number 2, the seven have the number 3.

## Why just the smallest one?

The smallest missing number has two properties, and we need nothing more.

First, nobody can stay. The number itself is missing among those that one can reach, so each move changes it. Second, one can go down as one likes. Every smaller number is *not* missing, so there is a move to it.

From this it follows at once what 0 means. From a position with the number 0 no move leads to another 0. From a position with any other number some move leads to 0, for 0 is smaller and so it isn't missing. And where no move is left, no number can be reached, 0 is missing, and the number is 0. These are the two sentences by which we marked good and bad. **Number 0 means bad**, every other number means good.

And now the two tables. Suppose both have the same number, and the champion has to move. They go to one table, and nobody can stay, so the number there becomes another one. There are two cases.

It has become smaller. Then you can go down to the same number at the other table, because there it isn't missing. The numbers are equal again.

It has become larger. That can happen: from the left pile of 3 with number 0 one gets to the pile of 2 with number 2. Then you stay at the same table. The old number is smaller than the new one, so there is a move back to it. The pebbles don't come back, but the number does.

![Figure 5. Equal numbers, and the two cases. On the left the champion goes down, and Alice goes down at the other table. On the right the champion goes up, and Alice brings the number back.](figs/05-en.svg)

So after each of your moves the numbers are equal again, there are fewer pebbles each time, and in the end you have the last move. Two games with equal numbers are bad together. And if the numbers are different? Then you go down from the larger one to the smaller one, and from there on you are the one who answers. Two games with different numbers are good together.

## Five answers to the champion

Two on the left, three on the right. Alice had to go down from three to two, and so she took one pebble from the seven. Then 5 and 6 lay on the tables, both with number 2. From here the champion has five moves.

| The champion leaves | The numbers | Alice leaves | The numbers |
|---|---|---|---|
| 4 and 6 | 1 and 2 | 4 and 5 | 1 and 1 |
| 3 and 6 | 0 and 2 | 3 and 4 | 0 and 0 |
| 5 and 5 | 2 and 1 | 4 and 5 | 1 and 1 |
| 5 and 4 | 2 and 0 | 3 and 4 | 0 and 0 |
| 5 and 3 | 2 and 3 | 5 and 2 | 2 and 2 |

The champion chose the last line, for it is the only one in which the number goes up. Alice stayed at the same table and took one more. Half of the visitors had already started to run, with their chairs over their heads, and met the other half in the middle.

For her first move there was no second choice. On the left table no pile has the number 3, so one couldn't bring the left number up to the right one. In the whole table of 48 positions there are only twelve that one would like to leave to somebody.

![Figure 6. All positions with at most 5 pebbles on the left and at most 7 on the right. In each box stand the two numbers. Where they are equal, the box is dark. The ring shows the beginning, the arrow shows Alice's first move.](figs/06-en.svg)

And a third table, or a tenth? Then the numbers behave like the heaps of three, four and five. Each number is laid in groups of 4, 2 and 1, and everything must have a partner (12.4). If somebody goes down, this is a move with a heap, and you answer as there. If somebody goes up, you bring the number back. And the move that mends always goes down, so nothing stands in its way. This also explains the heaps of 1, 1 and 3 from which one may take at most two pebbles. Their numbers are 1, 1 and 0, and 1 and 1 cancel.

Several games together are again a game, and it must have a number too. Take one pebble on the left, number 1, and two on the right, number 2. One move leads to 0 and 2, to 1 and 1 or to 1 and 0. Where one table is empty, only the other one counts, so the first has the number 2 and the last has the number 1. In the middle the numbers are equal, and that is 0. Among 2, 0 and 1 the smallest missing number is 3. So both together have the number 3, and that is $1\oplus 2$, the sum without carrying (12.4).

It is no accident. Put a heap of 3 beside these two tables. The groups are 1, then 2, then 2 and 1, and each has a partner, so all three together are bad. But a heap cancels only what has the same number. In the same way the numbers 2 and 3 of our two tables give $2\oplus 3=1$.

## When the last move loses

The sign for all this is a game that falls into parts, and no part has an effect on another. But one should read the last line of the rules carefully.

Suppose the person who makes the last move of all *loses*. One pebble on each table: you take one, the other person has to take the last and loses. The numbers are equal, and still this position is good now.

Could there be another rule for the numbers? Not one for all games. In the next tale (12.6) one takes from a row of skittles a single one, or two that stand side by side. A row of 4 and a row of 8 both have the number 1 there. But if the last move loses, the row of 4 is bad: whatever you take, the other person can leave you a single skittle. The row of 8 is good, for you can leave two rows of three. (For this we let a computer go through all cases.) The same number, and two different results.

The numbers don't help either if the two people have different moves, as in chess, where one moves the white pieces and the other the black ones. The numbers ask only what *one* can reach. There it depends on who it is.

## The road so far

![Figure 7. From two marks to numbers, and from the numbers to the heaps.](figs/07-en.svg)

In the end seventeen chairs stood at the west window and none at the east window. There the professor was still sitting on the windowsill. He had not run once, because in his opinion one could work out from the east window what would happen in the west.

The champion carried the two small tables out and came back with a basket. In it were eleven skittles and a ball. They set some of them up in a row on the floor. One may knock down a single skittle, or two that stand side by side. But if the ball goes through the middle of a row, there are two rows afterwards. Is that still one game?

## The mathematical secret

> **The number of a position.** In a game for two people with the same moves, in which the last move wins, each position gets the smallest of the numbers $0,1,2,\dots$ that no move from it can reach. It is called the **Grundy number**. For the smallest missing number one writes $\operatorname{mex}$, so $\operatorname{mex}\{0,1,3\}=2$.
>
> **Number 0.** A position is bad for the person who has to move exactly when its number is 0.
>
> **Several games at once.** In each turn one chooses one of the games and moves there. If two games have the numbers $a$ and $b$, both together have the number $a\oplus b$. So two games are bad together exactly when $a=b$. This is the **theorem of Sprague and Grundy**.
>
> **The two tables.** From the left pile one takes 1 or 2, and its number is the remainder by 3. From the right pile one takes 1, 2 or 3, and its number is the remainder by 4. For 5 and 7 the numbers are 2 and 3, and the only winning move makes 7 into 6.

How to read the signs: in the curly brackets stand the numbers that one can reach. If nothing stands there, the number is 0. The sign $\oplus$ is the sum without carrying from 12.4: lay both numbers in groups of $1,2,4,\dots$ and keep what has no partner.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Two marks are too few | 1 and 1 is bad, 2 and 1 is good | See why each table needs a number |
| The smallest missing number | The piles say their numbers, and one is missing | Give a number to each position |
| Number 0 | Three pebbles that look like an empty table | Recognise the bad positions |
| Equal numbers cancel | Down: answer at the other table. Up: bring it back | Win at two tables |
| A heap as a measure | The heap that cancels both tables | Find the number of games together |
| When it breaks | The last move loses | Read the last line of the rules |

## Think about it

1. Which is the smallest missing number among 0, 2, 3? And among 1, 2?
2. On the left lie 10 pebbles and on the right 11, with the same rules as in the tale. What is your first move?
3. At a third table stands a pile of 5 pebbles, and there one takes one or two, as on the left. Now it is your turn with 5, 7 and 5. One winning move needs no calculation. Which one?

::: {.answers}
**Answers.** 1. It is 1, and in the second case it is 0. 2. The remainder of 10 by 3 is 1, the remainder of 11 by 4 is 3. So you go down from 3 to 1 on the right and take two pebbles. Nine are left there, with the remainder 1. 3. The two piles of 5 have the same number and cancel. So only the right table counts, and you make its number 0: take three, and four pebbles are left. (To take one pebble from a pile of 5 wins too, but there you have to lay out the groups of 1, 3 and 2.)
:::

## History notes

**Two people found it, in two languages.** In 1935 Roland Sprague in Berlin published a paper in German in a Japanese journal. He gave each position of a game a "rank", and it was the smallest number that is missing among the ranks of the next positions. Several games at once, he showed, can be played like the heaps of Nim. Four years later P. M. Grundy wrote three pages with the title "Mathematics and Games" in the journal Eureka. Today the number of a position bears the names of both.

*Source: R. Sprague, "Über mathematische Kampfspiele", Tohoku Mathematical Journal 41, 1935; Eric W. Weisstein, "Nim-Value", MathWorld.*

**The world champion who liked pebbles.** Emanuel Lasker was world champion in chess from 1894 to 1921, and he was a mathematician as well. In 1931 he wrote a book about the board games of the peoples. From this book Sprague took the words for winning and losing positions. He also treated a game of Lasker's. It is played with heaps like Nim, and in each turn you either take pebbles from a heap or divide a heap into two. With the ranks Sprague could say for each heap what it is worth.

*Source: R. Sprague, as above; J. J. O'Connor and E. F. Robertson, "Emanuel Lasker", MacTutor History of Mathematics Archive.*
