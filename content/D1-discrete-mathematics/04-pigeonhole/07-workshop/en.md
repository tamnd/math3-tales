---
title: The Kitchen Table Workshop
form: 2
quote: "A pigeon may think about her card as long as she likes. She may not eat it."
by: "House rule at Gurrisk's table"
---

The tenth hole had been cut before breakfast, and on Wednesday evening there was still sawdust in the butter. On Gurrisk's kitchen table lay ten playing cards, from the ace, which counts as 1, to the ten. Beside them stood a clock that had lost its hands, and a cup of dry beans. Whoever came through the door was asked to sit down, and Juno was already sitting.

## The laboratory

### 1. The game of the stair

Two players lay the ten cards in one row. In turn each puts a card at the right end of the row, and no card is moved again. Whoever completes a **stair of four** has lost. The stair may rise or fall, and its cards need not lie side by side, just as in the queue for the ferry.

::: {.play #stair-game}
![](figs/01-en.svg)

**Do not be the one who completes a stair of four.** Before you play, say two guesses aloud. Can you and Juno finish all ten cards so that nobody loses? And is it better to begin, or to let her begin?

On paper it goes like this. Take the ace to the ten of one suit, or ten slips with numbers, and somebody who plays for Juno. If you say that a stair is complete, you must show its four cards. It helps to write the numbers Up and Down of Tale 4.5 under each card.
:::

### 2. The lamp at the bedroom window

On Monday Juno wanted the light, and Gurrisk now wants the opposite. The lamp flashes once a minute, and flash 0 goes straight through his bedroom window and wakes him up. He needs nine minutes to fall asleep again. From one flash to the next the lamp turns by the same step, and you may choose this step.

::: {.play #sleepy-lamp}
![](figs/02-en.svg)

**Choose the step so that the flashes 1 to 9 all stay as far from the window as possible.** Say your guess aloud first: can you keep all nine at least 40 degrees away?

On paper you need a clock without hands. The window is at 12, and the 60 minute marks are 6 degrees apart. Choose a step of so many marks, walk nine steps around the clock, and put a bean on each place where you stop. How many marks is the nearest bean away from 12?
:::

### 3. A patience for ten cards

This one needs no second player. Shuffle the ten cards and turn them over one by one. Each card goes on the leftmost pile whose top card is higher than it. If there is no such pile, it begins a new pile on the right.

![Figure 3. The first five cards were 4, 7, 2, 9 and 5. The 2 lies on the 4 and is drawn a little lower. The 5 may not go on the 2, but it may go on the 7.](figs/03-en.svg)

You win if at the end there are at most three piles and none of them has more than three cards. Say your guess aloud: how often in ten games will you win? Then deal. Play all three before you read on, because the results come next.

### What comes out

You have made three guesses and tried them out. Now you can compare.

**The game of the stair.** Somebody always loses. When all ten cards lie in the row, there is a stair of four in it, and one of the two players has completed it. So the game ends with the tenth card at the latest, and with the fourth at the earliest.

But *who* loses? About this the principle of the chapter says nothing. A machine went through all the ways to play, and we take its word for it. The one who begins can always win, if the first card is 2, 5, 6 or 9 and no mistake comes later. After any other first card the second player can always win. These four numbers make the pairs 2 and 9, 5 and 6 with the sum 11, and there is a reason for it. Put 10 in the place of 1, 9 in the place of 2, and so on. Then each rising stair falls and each falling stair rises, and the game is the same.

*Source: M. H. Albert and others, "Monotonic Sequence Games" (arXiv:math/0602630, 2006). The game comes from a paper by F. Harary, B. Sagan and D. West of 1983. The four first cards were calculated for this book.*

**The lamp.** Forty degrees cannot be done, and 36 can.

| Step in degrees | The nearest flash | Its distance from the window |
|---:|---:|---:|
| 51 | 7 | 3 |
| 72 | 5 | 0 |
| 35 | 1 | 35 |
| 36 | 1 and 9 | **36** |
| 37 | 9 | 27 |
| 108 | 3 and 7 | **36** |

The ten flashes from 0 to 9 make ten gaps in the circle, so one gap has at most 36 degrees. Between the two flashes at its ends the lamp makes some number of steps, from 1 to 9. The same number of steps, made from flash 0, ends just as near to the window. This is Tale 4.4 again, this time as bad news for the sleeper.

Four steps reach the 36 degrees: 36, 108, 252 and 324, or 6, 18, 42 and 54 marks on the clock. Can there be a fifth, perhaps with a fraction of a degree? No. Suppose that all nine flashes stay at least 36 degrees away from the window. Now look at two other flashes, for example 3 and 7. From one to the other there are four steps, and from the window to flash 4 there are four steps too. So flashes 3 and 7 are as far apart as flash 4 is from the window, and that is at least 36 degrees. The same is true of any two of the ten.

Ten gaps of at least 36 degrees fill the circle only if each has exactly 36. So the ten flashes stand at the corners of a regular figure with ten corners, and each step goes on by the same number of corners. Two corners do not work: the lamp comes to the corners 2, 4, 6, 8 and 10, and corner 10 is the window again, with flash 5. With four, five, six or eight corners it also comes back too early. One, three, seven and nine corners are left, and these are the four steps.

**The patience.** Nobody ever wins, and it is not the fault of the shuffling. To see why, deal the queue for the ferry in the order 4, 7, 2, 9, 5, 1, 8, 3, 10, 6.

![Figure 4. The queue for the ferry, dealt out. A later card is drawn a little lower, so that one can see those under it. The number of the pile is the Up of Tale 4.5.](figs/04-en.svg)

First look at one pile. A card is laid only on a higher one, so in each pile the later card is lower. Four cards in one pile are a falling stair of four.

Then look at the fourth pile. When the 10 came, it could not go on the third pile. There the 8 lay on top, which is lower and had come earlier. When the 8 came, it could not go on the second pile, because there the 5 lay on top. When the 5 came, the 2 lay on top of the first pile. So 2, 5, 8 and 10 came in this order, and they are a rising stair of four. From each card in a fourth pile one can go back in this way.

Now count. Without a stair of four there are at most three piles with at most three cards. They have room for nine, and you have dealt ten.

So the patience is a second proof of what happened on the landing. It also tells us how long the longest rising stair is, because this is the number of piles. The way back gives a stair with one card from each pile. A longer stair would need two cards from one pile, and there the later card is lower. In the queue there are four piles, and its longest rising stair had four people. If you look back at the wall of Tale 4.5, you will find the first three piles there as its three columns.

*Source: D. Aldous and P. Diaconis, "Longest increasing subsequences: from patience sorting to the Baik-Deift-Johansson theorem", Bulletin of the American Mathematical Society 36 (1999), 413 to 432.*

## Puzzles

The first ones are for the time while the kettle boils. The last ones need a pencil.

1. A pack has 52 cards, 13 of each of the four suits. How many cards must you take without looking, to be sure of five of the same suit? How many to be sure of five hearts?
2. At the captain's party some of the guests know each other. If one guest knows another, then the other knows him too. Show that two guests know equally many people at the party.
3. Five ants sit on squared paper, each on another crossing of the lines, and from each ant to each other one runs a straight thread. Show that the middle of some thread lies on a crossing too. Find four ants for which this fails.
4. Take any seven whole numbers. Show that two of them have a sum or a difference that ends in 0. Find six numbers for which this fails.
5. Play the game of the stair with the cards 1 to 5. This time whoever completes a stair of *three* loses. You begin with the 3. How do you win, whatever the other player does?
6. Divide 1 by 7 with pencil and paper. Why do you know before you begin that the digits must repeat, and after at most how many digits?
7. A sheet of stamps has three rows and seven columns. On some stamps the pigeon looks to the left, on the others to the right. Show that one can choose two rows and two columns so that the four stamps at their crossings all look the same way. Show that six columns are too few.
8. In the 30 days of June Gurrisk ate at least one bun each day, and 45 buns in the whole month. Show that there was a run of days, one after another, in which he ate exactly 14 buns.

![Figure 5. The sheet of Puzzle 7, with one way to print it. Can you find the four stamps here?](figs/05-en.svg)

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| Must two things share a hole? | Yes, if there are more things than holes | Each thing must really be in a hole |
| How full is the fullest hole? | At least the average, and for whole things its ceiling | Nobody says which hole it is |
| What are the holes? | Whatever makes sharing mean what we want | They must be fewer than the things |
| How near does a lamp come back? | In at most $n$ jumps to within $\frac1{n+1}$ of a turn | Near each other is not yet near the start |
| Is there order in each row? | Among ten different numbers four rise or four fall | With nine numbers it can fail |
| And with endlessly many things? | Some hole gets endlessly many | There must be finitely many holes |

::: {.verse}
**The Tenth Card**

| I laid a card, she laid a card,
|     And each of us took care.
| We mixed them up, the high, the low,
|     And no one made a stair.
|
| Nine cards were down, and one was left,
|     And it was in her bill.
| She looked at it, she looked at me,
|     And sat completely still.
|
| It could be high, it could be low,
|     It could not help her now.
| She put it down and ate my bun
|     And made a little bow.
:::

## The next door

In all these proofs a pigeon sat in one hole and in no other. That is why the holes could simply be added up. The next morning Gurrisk sorted the post into two groups, *urgent* and *for the lighthouse*, and one letter remained in his hand. It was urgent, and it was for the lighthouse. If he puts it into both groups and adds, he counts it twice. How do we count when a thing belongs in two groups at once?

::: {.answers}
**Answers.**

1. For five of the same suit, 17. The suits are the holes, and $4\cdot4+1=17$. With 16 cards there can be four of each suit. For five hearts you need 44, because the first 39 cards may all be of the other three suits. The principle speaks only of *some* suit, and that need not be hearts.
2. Let there be $n$ guests, at least two. Each knows from 0 to $n-1$ others. These are $n$ numbers for $n$ guests, so the principle does not help yet. But 0 and $n-1$ cannot both occur. A guest with the number $n-1$ knows everybody else. Then everybody else knows this guest, and nobody has the number 0. So for $n$ guests there are at most $n-1$ numbers, and two guests have the same one.
3. Give each crossing two numbers, how far to the right and how far up it is. Each of the two is even or odd, which makes four holes for five ants. Two ants are in the same hole. Then both sums of their numbers are even, and half of an even number is whole, so the middle is a crossing. It fails for the four corners of one small square.
4. Only the last digit counts. We may also leave out a minus sign. For example, $-3$ and $8$ have the sum $5$ and the difference $11$, and $3$ and $8$ have the sum $11$ and the difference $5$. Apart from the sign it is the same pair of results. The holes are the digits 0, 5, 1 or 9, 2 or 8, 3 or 7, and 4 or 6. These are six holes for seven numbers. If two numbers in one hole have the same digit, their difference ends in 0, and otherwise their sum does. It fails for 0, 1, 2, 3, 4 and 5.
5. After 1 play 2, after 2 play 4, after 4 play 2, and after 5 play 4. Now two cards are left, and each of them completes a stair of three. For example, after 3, 1, 2 both the 4 and the 5 complete a rising stair, with 1 and 2. The other player has to take one of them.
6. At each step there is a remainder, and it is one of the numbers 1 to 6. (It is never 0, because 7 does not divide 10, 100, 1000 and so on.) Among seven remainders two are equal, and from equal remainders the division goes on in the same way. So the digits repeat after at most six. Here it is exactly six: $1/7=0.142857\,142857\ldots$
7. In a column of three stamps two look the same way. Note which two rows they are in, for which there are three choices, and which way they look, for which there are two. These are $3\cdot2=6$ holes for seven columns. Two columns share a hole, and there are the four stamps. With six columns, let each have two stamps that look one way and one that looks the other way, and use each of the six possible columns once.
8. Let $t_1,\dots,t_{30}$ be the running totals after each day. They are all different, since he eats each day, and none is above 45. Write down also $t_1+14,\dots,t_{30}+14$. These are different from each other too, and none is above 59. Together these are 60 numbers with at most 59 values, so two are equal, and they must come from the two different lists: $t_j=t_i+14$. In the days $i+1$ to $j$ he ate exactly 14 buns.
:::
