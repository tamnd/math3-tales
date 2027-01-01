---
title: Three Things on a Bench
form: 2
quote: "I have seven places to begin, and one of them is good. Most evenings cannot offer that."
by: "The cardboard wheel on the bench"
---

Nobody came back for the three things on the bench. The mirror cleaner carried the whole bench to one side, mopped the floor where it had stood, and carried it back again, and the strip of paper, the cardboard wheel and the handful of beans had not moved at all. The couples in front of the mirror were still busy with their first row.

Professor Abel said that a pairing which one has only read about is like a hat in a mirror: it looks well, but one cannot put it on. So Oliver took the strip, because scissors went with it. Alice took the wheel, and the professor sat down in front of the beans. This page tells you what they did, and you can do all of it on a kitchen table.

## The laboratory

### First experiment: the strip that was turned round

You need some strips of paper, each as long as a sheet, a pair of scissors, a pen, and somebody in another room. Fold a strip in half, fold it in half again, and then a third time. Press it flat and open it. Now it has eight squares and seven folds.

1. At each fold decide: cut, or do not cut. Write the seven answers down from left to right. This is your message.
2. Cut the strip at the right folds, and lay the pieces on the table in their order.
3. Send only the message into the other room. There somebody folds a new strip and cuts it as the message says. Lay the two strips one below the other.

They agree, however often you try it. The cuts of the second strip are at the folds where the message says "cut", and those are the cuts of the first strip. This is the way there and the way back from tale 7.1, this time with paper. The seven answers can be given in $2^7=128$ ways, so there are 128 different strips.

Then Oliver carried his strip across the hall on a tray, in order to show it to the mirror cleaner, and he walked round her bucket and put the tray down the other way round. Now the last piece lay on the left.

![Figure 1. A strip with its message, and the same strip after half a turn. The message now reads from the other end.](figs/01-en.svg)

So a strip and its turned strip are partners. Suppose that somebody who finds them on a tray cannot know which end was the left one, and therefore counts the two as one. **How many different strips of eight squares are there then?** Write down a guess before you read on.

Oliver said 64, because that is half of 128. Alice folded a strip only twice, so that it had four squares and three folds, and she laid all eight of these short strips on the table.

![Figure 2. All eight strips of four squares. Two pairs change into each other by half a turn. The other four stay as they are.](figs/02-en.svg)

Half of eight is four, but there are six on the table: two pairs, and four strips which are their own partners. Halving is right only if nobody is left alone. That was the same in the dance of tale 7.3, where the cards without a partner decided everything.

Now go back to eight squares. A strip stays as it is if its message reads the same from both ends. Which of the seven answers may you still choose freely, and how many strips are alone? You will find the numbers at the end of the puzzles.

### Second experiment: one climb is enough

You need a saucer, seven coins, two buttons and a sheet of paper. Put the saucer in the middle of the sheet and lay the seven coins round it in a ring. They lie flat, so nothing rolls away. Write the numbers 1 to 7 beside them, clockwise. A coin with heads up is an arrow up, and a coin with tails up is an arrow down. Beside the ring draw a ladder with the heights from $-4$ to $5$. The wet floor is at height $0$.

The first button shows the coin at which the little man starts. The second button is the little man himself. He starts on the floor, goes once round the ring, clockwise, and climbs one rung up or down for each coin. The start is **good** if he is above the floor after each of the seven arrows.

With four heads and three tails exactly one of the seven starts is good, as we saw in tale 7.2. If you try one start after the other, you may need seven climbs. But one is enough. Let the man climb once from place 1, and write down his height after each coin. *From this one climb, name the good start, and say why it must be this one.* Only then let him climb a second time, to check it.

Here are five wheels. The last two have other numbers of arrows up and down. There, first write down how many good starts you expect.

| Wheel | The arrows at places 1 to 7 | Up | Down |
|---:|:---:|---:|---:|
| 1 | $\downarrow\ \uparrow\ \uparrow\ \downarrow\ \downarrow\ \uparrow\ \uparrow$ | 4 | 3 |
| 2 | $\uparrow\ \downarrow\ \uparrow\ \uparrow\ \uparrow\ \downarrow\ \downarrow$ | 4 | 3 |
| 3 | $\uparrow\ \uparrow\ \downarrow\ \uparrow\ \downarrow\ \downarrow\ \uparrow$ | 4 | 3 |
| 4 | $\uparrow\ \uparrow\ \downarrow\ \uparrow\ \uparrow\ \downarrow\ \uparrow$ | 5 | 2 |
| 5 | $\uparrow\ \downarrow\ \uparrow\ \downarrow\ \downarrow\ \uparrow\ \downarrow$ | 3 | 4 |

On a screen the machine below has the same five wheels. It counts the climbs.

::: {.play #good-start}
![Figure 3. Wheel 1, and the climb of the little man if he starts at place 1. The thick line is the wet floor.](figs/03-en.svg)

On paper: lay a wheel from the table with seven coins. Climb once from place 1 and write down the seven heights. Name the good start, move the first button there, and climb again. If two of you play, one lays the coins and the other has only two climbs.
:::

### Third experiment: beans on a tea towel

You need twelve dried beans and a tea towel. On the towel a bean stays where one puts it. Lay the beans in rows that all begin at the left edge, the longest row on top. No two rows may be equally long.

Eight beans can be laid in six such ways. Alice took those with an even number of rows, $7+1$, $6+2$ and $5+3$. Oliver took those with an odd number, $8$, $5+2+1$ and $4+3+1$. Three and three. Is that luck, or is there a move which turns each way of Alice's into one of Oliver's, and back again?

Professor Abel looked only at the two ends of the picture, at the bottom and at the top.

- **The bottom row** is the shortest one.
- **The stair** begins with the top row. It goes on downwards as long as each row is exactly one bean shorter than the row above it. If the second row is already shorter by two beans or more, the stair has only one row.

And he had one move with two halves.

| Compare | The move |
|---|---|
| The bottom row has at most as many beans as the stair has rows | **Up:** take the bottom row away, and lay its beans at the ends of the top rows, one bean to each row, beginning at the top |
| The bottom row has more beans than the stair has rows | **Down:** take the last bean of each row of the stair, and lay these beans as a new bottom row |

![Figure 4. Nine beans. On the left the stair has two rows and the bottom row has four beans, so the stair comes down. On the right the bottom row has two beans and the stair has three rows, so the bottom row goes up.](figs/04-en.svg)

Lay $8$ and make the move. You get $7+1$. Make the move again, and you have $8$. In the same way $6+2$ and $5+2+1$ belong together, and so do $5+3$ and $4+3+1$. The number of rows changes by one each time, so Alice's ways become Oliver's.

Why does the move always come home? Suppose that a bottom row of $b$ beans went up. Now the top $b$ rows are the whole stair, because the next row did not grow and is at least two beans shorter. The new bottom row is longer than the old one, so it has more than $b$ beans. The rule therefore says "down", and it takes the same $b$ beans back.

![Figure 5. Fourteen beans. The bottom row of two goes up, and now the two top rows are the whole stair: the next row did not grow, so the stair stops there. The move down takes the same two beans.](figs/05-en.svg)

Suppose now that a stair of $s$ rows came down. The new bottom row has $s$ beans, and the top $s$ rows still go down bean by bean. So the rule says "up", and each bean goes back to its row.

Now take one bean away and lay all the ways for seven.

![Figure 6. The five ways for seven beans. The lines join partners. One way has no partner.](figs/06-en.svg)

The way $4+3$ has a stair of two rows and a bottom row of three beans. The rule says "down", and the result is $3+2+2$ with two equal rows, which is not allowed. So $4+3$ stays alone, and Alice has one way more than Oliver. Try $5+4+3$ with your twelve beans too. There the rule says "up", and the third bean finds no row to lie on.

![Figure 7. The two ways in which the move can fail. From 4 + 3 we get two equal rows. From 5 + 4 + 3 three beans should go up, but only two rows are left.](figs/07-en.svg)

When does the move fail? Look at how far the stair goes.

- **The stair stops before the bottom row.** Then the move always works. If the bottom row goes up, there are enough rows above it. If the stair comes down, the bottom row is not touched, so it stays longer than the new row. And the row just below the stair was at least two beans shorter, so it stays shorter.
- **The stair runs through all rows, and the bottom row has as many beans as there are rows.** The rule says "up". Without the bottom row there is one row too few, as in $5+4+3$.
- **The stair runs through all rows, and the bottom row has one bean more than there are rows.** The rule says "down". The bottom row loses a bean and is then as long as the new row, as in $4+3$.
- **The stair runs through all rows, and the bottom row has any other number of beans.** Then the move works. With fewer beans there are enough rows for them. With at least two beans more, the bottom row is still longer than the new row after it has lost one.

So only the second and the third case fail, and each of them is easy to list.

| Rows | As many beans at the bottom as rows | All beans | One bean more at the bottom | All beans |
|---:|---|---:|---|---:|
| 1 | $1$ | 1 | $2$ | 2 |
| 2 | $3+2$ | 5 | $4+3$ | 7 |
| 3 | $5+4+3$ | 12 | $6+5+4$ | 15 |
| 4 | $7+6+5+4$ | 22 | $8+7+6+5$ | 26 |

Read the numbers of beans in their order: 1, 2, 5, 7, 12, 15, 22, 26. From the left way in a line to the right way each row gets one bean more, and from there to the next line a longer row comes on top. So the numbers always grow, and no number of beans has two ways without a partner. In books they are called **generalized pentagonal numbers**. (The usual pentagonal numbers are only those on the left, 1, 5, 12, 22.) For each other number of beans, for example 8, 9, 10 or 11, the two lists are equally long. For a number of the table, if one continues it, they differ by exactly one, and nobody has to write the lists to know it.

## Puzzles

1. A strip has ten squares and nine folds. In how many ways can it be cut into exactly four pieces?
2. Which strip belongs to the message cut, not, not, cut, cut, not, not? What is the message after half a turn?
3. Another strip is folded to five squares, so it has four folds. How many of its 16 strips stay the same after half a turn? How many different ones are there if a strip and its turned strip count as one?
4. Six arrows up and five arrows down can be written in 462 orders. In how many of them is the little man above the floor after each arrow?
5. Five people want to dance, and a team may have at most three. There is a card for each possible team, also for the team with nobody in it. A card with an even number of people puts a coin into the bucket, and a card with an odd number takes one out. Does the bucket win or lose, and how many coins? Find it with Alice's rule from tale 7.3, without adding all cards.
6. Twelve beans lie on twelve saucers, each one alone. As long as three heaps are equal, push three equal heaps together. Where does it end? How do you come back?
7. Four playing cards, the 1, 2, 3 and 4, lie face down. A move turns one card over. After four moves the 1 and the 2 lie face up and the 3 and the 4 face down. Let us say that an order of moves which does this is of kind A. If in addition the 3 and the 4 are never touched, it is also of kind B. How many orders are of kind A, and how many of them are of kind B? Show that each order of kind B belongs to equally many orders of kind A.
8. From the cards 1 to 6 you take three. That can be done in 20 ways. In how many of them can the sum be shared by three with nothing left over? (Let the 1 become a 2, the 2 a 3 and the 3 a 1, and leave 4, 5 and 6 alone. What does this do to the sum?)
9. Find the partners of $9+2+1$ and $6+4+2$ under the move with the beans.
10. Somebody brings a hundred beans. Are there as many ways with an even number of rows as with an odd number?

::: {.answers}
**Answers.**

1. Four pieces need three cuts, so choose three of the nine folds: $9\cdot8\cdot7\div6=84$.
2. The strip $1+3+1+3$. After half a turn it is $3+1+3+1$, and the message reads not, not, cut, cut, not, not, cut. It is the old message from the other end.
3. Fold 1 must agree with fold 4, and fold 2 with fold 3. So two answers are free, and $2^2=4$ strips stay the same. The other 12 make six pairs. There are $6+4=10$ different strips.
4. The wheel has 11 places and exactly one good start, and its 11 rows are all different. So there are $462\div11=42$.
5. Alice joins each team without her, or leaves it. Only the teams of three without Alice find no partner, because she would be the fourth. There are four of them, for one of the four others stays away. Three is odd, so the bucket loses 4 coins. The long way gives the same: $1-5+10-10=-4$.
6. Twelve heaps of 1 become four heaps of 3, and three of these become a heap of 9. The end is $9+3$. On the way back the 9 is shared out into three heaps of 3, and then all four heaps of 3 into ones.
7. Card 1 and card 2 are turned an odd number of times, card 3 and card 4 an even number of times. If only the 1 and the 2 are touched, one of them is turned once and the other three times, in 4 orders each, so there are 8 orders of kind B. In any order of kind A, write 1 for each 3 and 2 for each 4. This gives an order of kind B. Now the way back: in the order 1, 2, 2, 2 the single 1 must stay, and of the three 2s either none or two become 4s. So $1+3=4$ orders of kind A lead to it, and one of the four is 1, 2, 2, 2 itself. The other seven orders of kind B are like this one. So there are $4\cdot8=32$ orders of kind A.
8. If one or two of the cards 1, 2, 3 are in the hand, each step raises the remainder of the sum by 1 or by 2, and after three steps the old hand is back. So these 18 hands form six rounds of three, and in each round exactly one hand fits. The hands $1,2,3$ and $4,5,6$ do not change, and their sums 6 and 15 fit. That makes $6+2=8$.
9. In $9+2+1$ the bottom row has one bean and the stair has one row, so it goes up: $10+2$. In $6+4+2$ the bottom row has two beans and the stair has one row, so the stair comes down: $5+4+2+1$.
10. No. The way $16+15+14+13+12+11+10+9$ has 100 beans, eight rows, and a bottom row with one bean more than there are rows. It stays alone. Eight is even, so there is exactly one more way with an even number of rows.

*The strips of eight squares.* Fold 1 must agree with fold 7, fold 2 with fold 6, and fold 3 with fold 5. Fold 4 is in the middle and agrees with itself. So four answers are free, and $2^4=16$ strips are alone. The other 112 make 56 pairs, and $56+16=72$.

*The five wheels.* Wheel 1 has its good start at place 6, wheel 2 at place 3, wheel 3 at place 7. It is always the place after the last lowest moment of the climb from place 1. If the lowest height is the floor itself and he never comes back to it, place 1 is the good start. Wheel 4 has three good starts, at places 1, 4 and 7. Let the man go round and round. Each round ends three rungs higher, so every height has a last moment, and a start is good if it is such a last moment. In each round there are three new ones. Wheel 5 has none, because each round ends below the height at which it began.
:::

## The notebook of the chapter

When the tray, the saucer and the towel had been put away, Alice wrote the chapter on one page. The bench was a little too low for it, and so she wrote it kneeling.

| Tale | What we wished to count | Its partners | The way back | What it gives |
|---|---|---|---|---|
| 7.1 | Planks cut into whole metres | Rows of "cut" and "not cut" | Cut a new plank as the row says | Two lists are equally long |
| 7.2 | Rows that stay above the floor | All the rows that one wheel gives | Begin after the last lowest moment | A number of rows, by one division |
| 7.3 | A sum with plus and minus | The team with Alice, and without her | The same step again | Only those without a partner count |
| 7.4 | Heaps under Oliver's rule | Heaps under Alice's rule | Share out in three what was pushed together | Equally long, without the number itself |
| 7.5 | Rows with a couple side by side | Rows with no couple side by side | The left one of the couple goes to the front | "More than", because some are not reached |
| Workshop | Beans in an even number of rows | Beans in an odd number of rows | The same move again | Equally many, or a difference of one |

Under the table she left some room for the warning of Oliver's box. If different things go to the same place, nobody can tell from there where to go back. When always the same number of things meet, one can still divide, as on the wheel. When it is now more and now fewer, one learns only "at most".

::: {.verse}
**Three Ways to Pair**

| If each thing finds a place to go
|     And finds its way back too,
| Then count whichever side you like:
|     One number does for two.
|
| When plus and minus dance in pairs,
|     Each pair adds up to nought,
| So those who have to dance alone
|     Will give the sum you sought.
|
| If every child has got its chair
|     And one more chair stands free,
| Then chairs are more than children are.
|     How many? Don't ask me.
:::

## The next door

The mirror cleaner had reached the last wall, and there she mopped round a door that none of them had noticed, because it looked like one more mirror. Behind it somebody was counting aloud to four, again and again, and many shoes stepped in time.

It was the Dance Floor, and the dance teacher had a worry made of wood. The floor had once been six by six squares, black and white in turn, and two opposite corners had gone into the sea. So 34 squares were to be covered. Against the wall leaned 17 boards, the tiles for this floor, and each of them covered exactly two squares that lie side by side.

![Figure 8. The floor without two of its corners, and one of the 17 boards.](figs/08-en.svg)

Oliver worked it out at once: two times seventeen is thirty-four. He already had the first board under his arm. Alice was still standing in the doorway with the wheel in her hand, and she looked at the two places where one could see the water. In the mirror each one had a partner. What if a tile forces a black square to have a white one as its partner?
