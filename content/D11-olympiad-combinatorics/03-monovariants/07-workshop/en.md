---
title: The Box of Forgotten Things
form: 2
quote: "I have tried every lock in this house, and none of them remembers me."
by: "A key in the box of forgotten things"
---

Once a year Corbren turns out the box with the things that visitors have left behind. Nobody has ever come back for them, except one man, who wanted his umbrella and took a better one.

This time there fell out on the table: a key, half a pack of cards, one glove, a bundle of old tickets that are blank on the back, and eight coins, four from one country and four from another. Corbren put the glove on, to see what it was like. Alice took the cards. Professor Abel took the tickets, and for the coins Oliver had to go under the table.

"Is there something in this box that never stops?" asked Oliver from below.

They tried it until the lamp was empty. You need no more than they had, and the box has no secrets. Only the answers stand farther back, among the answers to the puzzles, so that you can guess first.

## The laboratory

### First experiment: five cards on their way home

You need five cards with the numbers $1$ to $5$, and a friend. Lay them in a row in the order 4, 1, 5, 2, 3. At each move you may take two cards that lie **side by side**, if the larger one is on the left, and let them change places. Nothing else is allowed. The game ends when there is no such pair.

![Figure 1. The start, and the two moves that are possible there. Below is the row at which the game ends.](figs/01-en.svg)

At the start one can change 4 and 1, or 5 and 2. Play alone first and count your moves. Then play against your friend, each with five cards of your own: one of you tries to get home with as few moves as possible, and the other one dawdles and wants as many as possible.

*Before you begin, guess how far apart you two will be.* Then lay 5, 4, 3, 2, 1 and guess how many moves this row takes.

If you want to know where the result comes from, write down all pairs of cards in which the larger one lies somewhere to the left of the smaller one, also those that lie far apart. Do it again after each move.

### Second experiment: five tickets in a ring

You need five slips of paper and a pencil with a rubber at its end. Write a whole number on each slip and lay the slips in a ring. Some of the numbers may be negative, but the sum of all five must be greater than $0$. At each move you choose a slip with a negative number $y$. **Its minus sign goes away, so that $y$ becomes $-y$. And to each of its two neighbours you add the old number $y$.** The game ends when no number is negative.

![Figure 2. One move. The −3 becomes 3, and each neighbour gets −3 added: 2 becomes −1, and 4 becomes 1.](figs/02-en.svg)

The professor wrote $2,-3,4,-1,1$ on his tickets and always turned the smallest number. The table lists the slips clockwise, and the first one lies at the top.

| Move | The ring | Turned next | Minus signs | Sum |
|---:|---|---:|---:|---:|
| 0 | 2, −3, 4, −1, 1 | −3 | 2 | 3 |
| 1 | −1, 3, 1, −1, 1 | the first −1 | 2 | 3 |
| 2 | 1, 2, 1, −1, 0 | −1 | 1 | 3 |
| 3 | 1, 2, 0, 1, −1 | −1 | 1 | 3 |
| 4 | 0, 2, 0, 0, 1 | | 0 | 3 |

Look at the moves 1 and 3. One minus sign went away, and a neighbour got a new one. So the number of minus signs does not fall at each move, and the sum does not change at all. Oliver saw a ring that took eighteen moves. So does it have to end each time?

*And can a clever player save moves?* The professor could have begun with the $-1$. Play this ring in another order, and then take $1,1,-5,3,1$ and try two orders. On a screen you can press the slips.

::: {.play #five-slips}
![Figure 3. The run of the professor, from the first ring to the last one. The framed slip is the next one to be turned.](figs/03-en.svg)

On paper: the ring $2,-3,4,-1,1$ can be played to the end in three different ways. You can turn the numbers in the order $-3,-1,-1,-1$ as in the table, or begin with the $-1$ on the fourth slip, or turn that one second. Play the two other ways and write down the number of moves and the last ring.
:::

Whoever likes to hunt can look for a number for the whole ring that falls at each move. A hint: take for each slip the difference of its two neighbours.

### Third experiment: a machine with eight coins

The coins were enough for a larger machine. Take four coins of one kind (G), four of another kind (S), and a match for the finger. Lay the coins in a row and the match under one of them. At each pull the whole block of equal coins that holds the coin at the match goes to the left end, and the match stays where it is. The machine is open when only two blocks are left.

Now the match can lie at any of the eight places. For some of these places the machine opens from each of the $70$ possible rows. For the others there is a row that stays shut for ever.

*Which places are the good ones?* Guess first. Then look for a row that stays shut for each of the bad places.

::: {.play #eight-coins}
![Figure 4. The machine with eight coins. The finger stands at the seventh place, and the row has five blocks. Does it open?](figs/04-en.svg)

On paper: for each place from 1 to 8 ask three questions. How many coins must the first block have, so that the finger points at it? How many must the last block have? And do four blocks of this size fit into eight coins?
:::

## Puzzles

1. Thirty guests sit at two long tables. Each of them has at most three enemies among the others, and if one is the enemy of another, then the other is also his. Can one seat them so that each has at most one enemy at his own table?
2. In the game with the five cards one may now change any two cards if the larger one lies farther to the left, also if others lie between them. Must it still end? What are the smallest and the largest number of moves from 5, 4, 3, 2, 1?
3. Three cups stand in a row, and there is one bean in the left cup. If you take a bean out of the left cup, you put three into the middle one. If you take a bean out of the middle cup, you put three into the right one. A bean from the right cup goes back into the bag. How many moves are there until all cups are empty?
4. Two cups stand side by side, with some beans in them. Which of these three games must end, whatever the player does? (a) Take one bean from the left and put three into the right cup, or take one bean from the right. (b) Take one bean from the left and put two into the right cup, or take one from the right and put one into the left cup. (c) Take two beans from one cup and put one into the other.
5. Corbren wants to boil an egg for seven minutes with five coins. In each minute he counts the coins that show heads, say $k$, and turns the coin at place $k$. Find all rows that take just seven minutes. (The clock shows $2P-k^2$, where $P$ is the sum of the places with heads.)
6. The machine now has five gold and five silver coins. Show that it opens from each row if the finger stands at the eighth place, and find a row that stays shut if it stands at the ninth.
7. Three numbers stand on a sheet of paper: $0$, $0$, $1$. At each move you choose two different ones, and write their mean twice, once in place of each of them. So there are always three numbers on the sheet. Show that the sum of the three squares falls at each move. It never goes below $0$. Does the game end?

::: {.answers}
**Answers.**

*The cards.* You two come home at the same time, each after five moves. At the start five pairs are in the wrong order: 4 and 1, 4 and 2, 4 and 3, 5 and 2, 5 and 3. If two neighbours change places, only this one pair changes its order, because each other card lies on the same side of both as before. So each move repairs just one pair, and the number of wrong pairs is a clock. In 5, 4, 3, 2, 1 all ten pairs are wrong, and that makes ten moves. There is a choice here at nearly each move, and it makes no difference.

*The tickets.* Each order ends after four moves with the ring $0,2,0,0,1$. From $1,1,-5,3,1$ it is always eighteen moves. That the order never makes a difference is not proved on this page: a computer tried it for all $27549$ rings with numbers from $-4$ to $4$ and a positive sum. The reason for all rings is a theorem of K. Eriksson of 1996, and you find it with its source below the answers.

That each run must end can be shown here. For each slip take the difference of its two neighbours, square it, and add up the five squares. In the run of the professor this number $f$ is $42,24,18,12,6$. Now take any ring. Let $y$ be the number that is turned, and let the other four be called as in Figure 5. Let $S$ be the sum of all five.

![Figure 5. The ring before and after a move. Only y and its two neighbours change.](figs/05-en.svg)

The square at $y$ stays the same, because its neighbours $x$ and $z$ change by the same amount. The other squares change like this. For the slip $x$, for example, the neighbours are $u$ and $y$, and $y$ becomes $-y$.

| Slip | Its square before | and after | Change |
|---|---|---|---|
| $x$ | $(y-u)^2$ | $(-y-u)^2$ | $4uy$ |
| $z$ | $(y-w)^2$ | $(-y-w)^2$ | $4wy$ |
| $u$ | $(x-w)^2$ | $(x+y-w)^2$ | $2y(x-w)+y^2$ |
| $w$ | $(z-u)^2$ | $(z+y-u)^2$ | $2y(z-u)+y^2$ |

Together this is $2y(u+w+x+z+y)=2yS$. In the first move of the professor $y=-3$ and $S=3$, so $f$ changes by $2\cdot(-3)\cdot3=-18$, from $42$ to $24$. In general $y$ is at most $-1$ and $S$ at least $1$, so $f$ falls by at least $2$ each time. It is a whole number and never below $0$. So each run ends.

Now look at the cards once more. Write down the differences from each card to the next: $4,1,5,2,3$ gives $-3,4,-3,1$. If 4 and 1 change places, the differences are $3,1,-3,1$. The $-3$ has lost its minus sign, and its neighbour $4$ got $-3$ added. It is the game with the tickets, in a row and not in a ring.

*The eight coins.* The machine in Figure 4 opens after three pulls: SSSGSGGG, GGGSSSGS, GGGGSSSS. But the seventh place is not good for each row. The good places are 4, 5 and 6.

| Finger at | 1 | 2 | 3 | 4, 5 or 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| Rows that open, of 70 | 2 | 6 | 20 | 70 | 64 | 8 |

For the places 1, 2 and 3 take as many gold coins as the finger says, then all four silver ones, then the rest of the gold, for example GGGSSSSG. Then the first block lies under the finger and nothing ever changes. For the places 7 and 8 take GGSSGGSS, where the last block goes to the front for ever. At the places 4, 5 and 6 the first block would need four coins, and these are all of its metal. If the last one goes to the front for ever, four blocks need at least $3$ coins each, which makes $12$, and there are only eight.

*The puzzles.*

1. Yes. Seat them anyhow. If somebody has two or three enemies at his own table, he goes to the other one. There he has at most one, because he has no more than three altogether. So the number of pairs of enemies who sit at the same table falls by at least $1$. It is a whole number, so at some time nobody has to get up any more, and then each has at most one enemy at his table.
2. It must end. Let the larger card $a$ change places with the smaller card $b$. This pair is repaired. A card between them that is larger than both or smaller than both makes one wrong pair before and one after. A card between them whose number lies between $b$ and $a$ makes two wrong pairs before and none after. So the number of wrong pairs falls by at least $1$. Hence there are at most ten moves, and ten is possible with neighbours only. The smallest number is two: change 5 and 1, then 4 and 2. One move is not enough, because four cards lie in the wrong place and a move touches only two.
3. $13$, in each order. Give a bean on the right the weight $1$, one in the middle $1+3\cdot1=4$, and one on the left $1+3\cdot4=13$. Each of the three moves makes the total weight smaller by just $1$. In "The Bag That Gets Fuller" this was impossible, because there the number of new balls had no bound.
4. (a) must end: compare (left, right) as in a dictionary, or give a bean on the left the weight $4$ and one on the right the weight $1$. (b) never ends as long as there is a bean: a bean is never lost, so there is always a move. (c) must end, because the total number of beans falls by $1$ each time.
5. There are three rows: TTTHT, HHTTH and HTHHT. From $2P-k^2=7$ it follows that $k$ is odd. For $k=1$ one needs $P=4$. For $k=3$ one needs $P=8$, which is $1+2+5$ or $1+3+4$. For $k=5$ the sum is $15$, and the clock shows $5$.
6. At the eighth place the first block cannot lie under the finger, because it would need eight coins. A last block under the finger has at least three coins. If the number of blocks rested for ever above two, there would be at least four blocks, each with three coins or more. Two of them are gold, and so there would be six gold coins. There are only five. At the ninth place the last block needs only two coins, and GGGSSSGGSS stays shut for ever.
7. If $a$ and $b$ are replaced by $m=\frac{a+b}2$, the sum of the squares changes from $a^2+b^2$ to $2m^2$. That is less by $\frac{(a-b)^2}2$. But the game does not end. At the start two numbers are equal and the third is different. So one must choose the third and one of the equal ones. Their mean is different from the number that is left, and again two are equal and the third is different. The numbers run $0,0,1$, then $0,\frac12,\frac12$, then $\frac14,\frac14,\frac12$, and so on for ever. The sum of the squares falls by smaller and smaller steps.

*Source for the tickets: Robert G. Donnelly, The numbers game, geometric representations of Coxeter groups, and Dynkin diagram classification results, 2006, arxiv.org/abs/math/0610702, Theorem 2.1. There the signs are the other way round. The question whether the game must end is Problem 3 of the International Mathematical Olympiad of 1986.*
:::

## The notebook of the chapter

When all things were back in the box, Alice laid her notes of the six tales side by side and made one page of them.

| Tale | What goes one way | How far at each move | Why it must stop | Take care |
|---|---|---|---|---|
| The flaps | The total of the board | up by at least 2 | It has a ceiling | The end need not be the largest total |
| The marbles | The pairs in the same bowl | down by at least 1 | Whole numbers, not below 0 | One marble at a time |
| The pegs | The weight of all pegs | never up | This shows no end, but that row 5 is too far | If the weight forbids nothing, one still has to show the jumps |
| The bag | The list of 3s, 2s and 1s | to an earlier place in the dictionary | The lists have a fixed length | There is no bound at the start |
| The coins of the egg | $2P-k^2$ | down by just 1 | It is 0 only at the end | Not each game has such a clock |
| The coins of the machine | The number of blocks | down, or not at all | Find where it can rest | It may rest for ever |

Three questions belong to each row. Does it go one way only at **each** kind of move, and can it stand still? Why can the game not go on for ever? And what does it say about the end?

::: {.verse}
**What Things Themselves Don't Know**

| A thing may hop, a thing may drop,
|     A thing may come and go.
| You want to know if it will stop,
|     And things themselves don't know.
|
| So find a number that must fall
|     At every move one makes,
| And ask: is there a floor at all?
|     What is the least step it takes?
|
| And if it rests upon a stair
|     With many stairs to go,
| Then ask if it can stay up there.
|     A count may tell you: no.
:::

## The next door

Corbren carried the box back to its shelf. The two bowls with the seven marbles still stood there from the other evening, and all was quiet in them. On that evening five hops had been needed.

Alice looked at them for a while. One can lay seven marbles into two bowls in only $2^7=128$ ways, and in each way some number of pushing pairs lies inside a bowl. Among $128$ numbers there is a smallest one. Suppose that Corbren had begun with that way. Which marble could have wanted to hop?

![Figure 6. On the left the way of the hall, hop by hop, down to 2. On the right each dot is one of the 128 ways. The four orange ones have the smallest number, 2.](figs/06-en.svg)

The professor had already put his coat on. He took it off again. They had waited each time until nothing could get smaller. Could one have taken the smallest at once?
