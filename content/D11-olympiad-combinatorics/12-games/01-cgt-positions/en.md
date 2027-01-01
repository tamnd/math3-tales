---
title: The Pile on the Table
form: 2
quote: "No dice, no cards and no wet umbrellas on the table."
by: "Notice on the door of the round room"
---

The pebbles in the round room are counted every evening, because visitors take them home for luck, and luck is the one thing that is not allowed in there. Dice have to stay outside in a box. The room stands at the sea end of the pier. It has windows on all sides and one round table in the middle, and in rough weather the table creaks like a ship.

Somebody in a white suit was waiting at the table. The suit got up when Alice, Oliver and Professor Abel came in, and it sat down again only when all three had a chair. This was the champion of the arcade, who had won in this room for so many years that nobody had asked how many.

On the table lay twelve pebbles in a pile, and beside it a card with the rules.

| The question | The rule |
|---|---|
| Who plays? | Two people, in turn. The guest begins. |
| What is a move? | You take one pebble, or three, or four, out of the pile. |
| May one pass? | No. |
| When does it end? | When the table is empty. |
| Who wins? | The person who took the last pebble. |

![Figure 1. Twelve pebbles, and the three moves that the card allows.](figs/01-en.svg)

Nothing is left to luck, nothing is hidden, and a game can't end in a draw, because somebody always takes the last pebble. Before you read on, put twelve beans on a table and play three games against somebody at home. Is it better to begin or to come second?

## The thicket

Oliver began, and he took as much as he could. He took four, and eight were left. The champion took one. Oliver took four again, and then three pebbles lay on the table. The champion thanked him, took all three and put them back in a neat pile.

![Figure 2. Oliver's game, read from left to right: 12, 8, 7, 3, 0.](figs/02-en.svg)

There were about thirty people round the table, and all of them knew better. Take one! Take three! Never begin! A man with a fishing rod said that in all his years he had not seen a guest win from twelve, and that this settled the matter. It doesn't. A list of lost games tells us how those games went. It says nothing about the games that nobody has played.

So Oliver wanted to know before his next move how each move would end, and he began to write down everything that could happen. From twelve one can leave eleven, nine or eight. From each of these there are again three ways to go on. After two moves his sheet had nine ends, and at none of them was the game over. From twelve pebbles there are 169 different games. (Somebody has gone through all of them.)

![Figure 3. Oliver's sheet after two moves. The pile of 8 stands on it three times.](figs/03-en.svg)

It was Alice who saw that the sheet was longer than it had to be. The pile of eight stood on it in three places: after taking four, after taking one and then three, and after taking three and then one. But the eight pebbles that lie there are the same each time. They don't know how they came to be eight, and whoever has to move now can do with them exactly what one could do with any other eight.

What matters for the rest of a game, then, is only what lies on the table now and whose turn it is. This is called a **position**. In the game with the pile, a position is nothing but a number of pebbles in front of the person who has to move. From twelve pebbles down there are only thirteen of them, from 12 to 0. That leaves thirteen questions in place of 169 games.

## Beginning at the end

Which of the thirteen questions is the easiest? It is the one that nobody had asked. What about 0?

If the table is empty and it is your turn, then the other person has just taken the last pebble. You have lost. Let us call 0 a **bad position**, and let us always say for whom: bad for the person who has to move.

With one pebble you take it, and the other person sits in front of 0. So 1 is a **good position**, good again for the person who has to move. With two pebbles you can only take one, since three and four are too many. Then the other person has one pebble, and that is good for them. So 2 is bad. With three you take all three. With four you take all four.

::: {.verse}
**The Strip**

| Begin where the table is empty and bare:
| Whoever must move has already lost there.
| Then one pebble, two pebbles, three in a row,
| And each asks the smaller ones what they all know.
| No pile ever asks one that lies further on,
| So walk from the end till the questions are gone.
:::

Alice wrote this on a strip of paper, pile after pile, and for each pile she looked back at the piles that one can leave.

![Figure 4. How a mark is made. From 2 there is only the way to 1, which is good for the other person. From 5 one of the ways leads to the bad pile 2.](figs/04-en.svg)

For this she needed two sentences. A position is bad if every move from it leads to a good one, or if there is no move at all. A position is good if at least one move leads to a bad one. One bad pile within reach is enough, for you choose the move yourself.

| Pile | What one can leave | Mark | The move that wins |
|---|---|---|---|
| 5 | 4, 2, 1 | good | take 3, leave 2 |
| 6 | 5, 3, 2 | good | take 4, leave 2 |
| 7 | 6, 4, 3 | bad | none |
| 8 | 7, 5, 4 | good | take 1, leave 7 |
| 9 | 8, 6, 5 | bad | none |
| 10 | 9, 7, 6 | good | take 1, leave 9, or take 3, leave 7 |
| 11 | 10, 8, 7 | good | take 4, leave 7 |
| 12 | 11, 9, 8 | good | take 3, leave 9 |

Either a bad pile is within reach or it isn't, so each pile gets one of the two marks. And now one can see what had gone wrong for Oliver. Twelve was good for him. Of the three moves only one keeps it so, and that is to take three. He took four, left eight, and eight was good for the champion.

## Congratulations on nine

Alice sat down and took three pebbles. The champion looked at the nine that were left, got up, and shook her hand.

"Congratulations," they said. "That was a good game."

The people round the table protested. There were still nine pebbles there! So the champion sat down again and played on, as politely as before. They took one, and Alice took one. They took three, and Alice took the last four.

![Figure 5. Alice's whole plan after the first move. Whatever the champion takes, she has an answer, and she always leaves a bad pile. From the 2 on the left each of the two can only take one more.](figs/05-en.svg)

The champion had made no mistake in this game. From nine there is no move that helps. But against somebody who doesn't know the strip, one may still hope, and for years that had been enough.

It doesn't follow that Alice plays better than the champion. What was good was the position. To **solve** a game means to know for each position whether it is good, and if so, which move wins. One can do this without having played it once.

## A wheel for large piles

"And with a hundred?" asked Oliver.

One can write a longer strip. But look at the bad piles first: 0, 2, 7, 9, and then 14. The next ones would be 16, 21 and 23. It looks as if the strip began again every seven piles.

![Figure 6. The strip up to 14. The bad piles are dark.](figs/06-en.svg)

A pattern in the first fifteen piles doesn't promise anything about the hundredth. We need a reason that is good for every pile. To find one, divide the pile by 7 and look only at the remainder. There are seven remainders, and they can sit in a circle like the hours of a small clock.

The claim is that a pile is bad exactly when its remainder is 0 or 2. Three things have to be checked.

From a claimed bad pile no move may lead to another one. From the remainder 0, taking 1, 3 or 4 leads to the remainders 6, 4 and 3. From the remainder 2 it leads to 1, 6 and 5. Neither 0 nor 2 is among them.

From every other pile one move must lead to 0 or 2. The table shows it, and there are always enough pebbles for the move.

| Remainder by 7 | You take | New remainder |
|---|---|---|
| 1 | 1 | 0 |
| 3 | 1 | 2 |
| 4 | 4 | 0 |
| 5 | 3 | 2 |
| 6 | 4 | 2 |

And the empty table, where the game ends, has the remainder 0, and it is bad as it should be. Now the whole plan is one sentence. Leave a pile with the remainder 0 or 2. The other person must spoil it, and you can mend it again. The pile gets smaller each time, so it can't go on for ever, and since you are the one who always leaves 0 or 2, you are the one who leaves the empty table.

![Figure 7. The seven remainders in a circle. From each light place one move leads to a dark one.](figs/07-en.svg)

A hundred is fourteen times seven and two more. So a hundred is bad for the one who begins. "In that case," said Oliver to the champion, "after you."

## When does this work?

Did this depend on pebbles? Alice used four things. First, two people move in turn, and no luck comes in. Second, nothing is hidden. Third, there is no draw. Fourth, the game must come to an end. Whenever all four are true, each position is good or bad.

For suppose there were one without a mark. If all the positions that can follow it had marks, it would get its own by the two sentences. So at least one that follows has no mark either, and after that one comes another, and so on, without an end. But the game must end.

These four things are the sign by which you recognise the method. Mark the last positions first, and work back.

With the dice from the box it gives nothing. If a throw decides how many pebbles you take, then even the best place at the table can lose. And there are games for which the method is right and helps nobody. Chess may end in a draw, so one needs a third mark. It is for a position in which you can't force a win, but can keep the other person from winning: no move leads to a bad position, and at least one leads to another position with the third mark. With three marks it can be done in principle. But there are so many positions that nobody has ever written the strip for chess, and nobody knows what mark stands at its beginning.

## The road so far

![Figure 8. From the thicket to the wheel.](figs/08-en.svg)

Forward, the game was a thicket with 169 ways. From the end it was a strip with thirteen marks, and each mark needed only a look back at the smaller piles. So with twelve pebbles everything is decided before the first move, if both know the strip.

In the evening the pebbles were counted. There were twelve, and the champion put them away in a tin. In their place they set down a heavy bag. It was full of coins, all of the same size. A coin may be laid anywhere on the table, they said, a little to the left or a hair to the right. How do you write a strip for a game with more positions than anybody can count?

## The mathematical secret

> **Position.** What lies on the table, together with the question whose turn it is. How the game came there does not matter.
>
> **Good and bad.** For a game that ends with the last move, and in which the last move wins: a position is *bad* for the person who has to move if every move leads to a good position, or if there is no move. It is *good* if at least one move leads to a bad position. Books call a bad position a P-position, because the previous player wins, and a good one an N-position, because the next player wins.
>
> **Each position has one mark.** If two people move in turn, without luck, without secrets and without a draw, and if the game must end, then each position is either good or bad.
>
> **How one proves a list of bad positions.** Check three things. From a position on the list no move leads to another one on the list. From every position that is not on the list, at least one move leads to the list. Each position in which there is no move left is on the list.

The sign for this method is a game without luck that must end. Start with the last positions, mark each position only after all those that can follow it, and look for a pattern in the bad ones. Then prove the pattern with the three checks.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Position | Eight pebbles that don't know how they came to be eight | Thirteen questions in place of 169 games |
| Bad position | Every way leads to something good for the other person | What you want to leave |
| Good position | At least one way to a bad one | What you want to have in front of you |
| Work from the end | A strip that begins with the empty table | Mark each position once |
| Remainder by seven | A wheel with two dark places | Large piles without a long strip |
| Each position has a mark | A strip without an empty place | Know that somebody can force a win |

## Think about it

1. In another game one may take one, two or three pebbles, and the last pebble wins again. Which piles are bad, and what do you take from seven?
2. What are the bad piles if one may take one, three or five pebbles? Is there then anything to think about during the game?
3. Take one, three or four pebbles as in the tale, but now the person who takes the last pebble loses. Mark the piles from 0 to 10. Which are bad for the person who has to move?

::: {.answers}
**Answers.** 1. The multiples of 4: 0, 4, 8 and so on. If the other person takes one, two or three from such a pile, you take three, two or one, and together that is four. From seven you take three and leave four. 2. The even piles. Each move takes an odd number, so it always turns an even pile into an odd one and an odd one into an even one. From an odd pile you win with every move, from an even pile with none. So there is nothing to think about. 3. The empty table is now good, because the other person has just taken the last pebble and has lost. One pebble is bad, since you must take it. Two are good: leave one. Three: you can leave 2 or 0, and both are good for the other person, so three is bad. Four, five, six and seven are good: leave 1, 1, 3 and 3. Eight is bad, because you can leave only 7, 5 or 4. Nine is good, and ten is bad, because you can leave only 9, 7 or 6. The bad piles are 1, 3, 8 and 10.
:::

## History notes

**A paper about chess.** In 1913 Ernst Zermelo wrote about the use of set theory for the game of chess. He asked whether one can say, without regard to the players, what a position in a game is worth. What he proved there is often called the first theorem in the theory of games. In 1927 Dénes König showed a gap in the proof, and in an appendix to König's paper Zermelo gave a new one. He is often said to have worked backwards from the end of the game, but his paper of 1913 doesn't do that. He himself remarked that with an exact answer chess would lose its character as a game. Nobody has the answer: it isn't known whether White or Black has a perfect plan.

*Source: Ulrich Schwalbe and Paul Walker, "Zermelo and the Early History of Game Theory", Games and Economic Behavior, 2001; "Mathematics and Chess", chapter 4, project at the MacTutor History of Mathematics Archive, University of St Andrews.*

**Stones and prime numbers.** On 2 December 2006 the students in the Putnam competition got a game with a pile of stones. In each move one may take a number of stones that is one less than a prime number, for example 1, 2, 4 or 6, and the last stone wins. Nobody asked them for the list of the bad piles. They had to prove that it has no end. In the published solution one supposes that the list does end, builds a very large pile from its largest number, and finds that this pile would have to be on the list as well.

*Source: Kiran Kedlaya and Lenny Ng, "Solutions to the 67th William Lowell Putnam Mathematical Competition", 2006.*
