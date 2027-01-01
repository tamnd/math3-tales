---
title: Gold, Silver, Gold, Silver
form: 2
quote: "I have been to the front four times today, and nobody was ever pleased to see me."
by: "A silver coin, out of breath"
---

The chocolate machine in the corner of the hall takes no money. It only wants to see some order.

Behind its glass six big tin coins lie in a wooden gutter, three painted gold (G) and three painted silver (S). An iron finger points at the fourth coin from the left. Below the gutter is a drawer with chocolate in it. The drawer opens when all gold coins lie side by side and all silver coins too, and not before. Whoever is hungry may pull the handle, and then a wooden hand in the machine does this:

**It takes the coin under the finger together with all coins of the same metal that join on to it without a gap. It lifts this whole block out, pushes the other coins together, and puts the block down at the left end.**

![Figure 1. One pull. The finger points at the fourth coin. The block of this coin, two gold ones, goes to the left end.](figs/01-en.svg)

Corbren had oiled the machine that morning, and then he had laid the coins in as he likes them best: gold, silver, gold, silver, gold, silver. Professor Abel had come without breakfast. He looked at the coins, and then he looked at the chocolate.

Take three coins of one kind and three of another, and a match for the finger. Lay them down in any order and pull. Does the drawer open from each start?

## Six, five, four, two

They pulled, and after each pull Oliver counted the blocks. A single coin between two coins of the other metal is a block too.

| Pull | Row | Blocks, one by one | Under the finger | Number of blocks |
|---:|---|---|---|---:|
| 0 | GSGSGS | G, S, G, S, G, S | the fourth block | 6 |
| 1 | SGSGGS | S, G, S, GG, S | the fourth block | 5 |
| 2 | GGSGSS | GG, S, G, SS | the third block | 4 |
| 3 | GGGSSS | GGG, SSS | the last block | 2 |

The drawer slid open, and the professor had his breakfast.

Oliver was sure that it had to be so. Two metals make at least two blocks, and when there are just two, the drawer is open. A whole number that falls and cannot go below $2$ must reach $2$ at some time.

That would be right if the number fell at each pull. In this run it did. Does it do so in each run? To find out, one has to look at what the wooden hand does, wherever it reaches in.

## First, in the middle, last

Two blocks that lie next to each other have different metals, for otherwise they would be one block. So along the row the metals take turns. If one takes a block out of the middle, then its two neighbours have the same metal. They are pushed together and become one block.

![Figure 2. The five things that can happen. The framed block is the one under the finger, and it goes to the left end. The numbers on the right count the blocks before and after.](figs/02-en.svg)

Look at the second line of the picture, SGSGGS with five blocks. The hand takes GG out, and S, G, S, S are left. The last two join, so there are only three blocks, two fewer. Then GG comes to the left end beside an S and is a block of its own, one more. That makes four. In the third line, GGSGSS, the single G goes out, and GG and SSS are left. Here G comes to the left end beside GG and melts into it, so there is none more, and two blocks remain.

| The block under the finger is | At its old place | At the left end | Number of blocks |
|---|---|---|---|
| the first | it goes out | it comes back | stays |
| in the middle | it goes out and its neighbours join: two fewer | one more, or none if it meets its own metal | falls by 1 or 2 |
| the last, and the number is odd | one fewer | none more, because it meets its own metal | falls by 1 |
| the last, and the number is even | one fewer | one more | stays |

In the last two lines the metals take turns again. If the number of blocks is odd, the first and the last block have the same metal, and if it is even, they have different ones.

So the number of blocks never rises. It is a **monovariant**, as on the day of the bells: it never goes back, but it is allowed to stand still. In two lines of the table it does so, and there Oliver's reason breaks. The total of the board with the flaps rose at each pull. This number falls at some pulls only, and a ball that rolls down the stairs can lie still on any stair.

So there is a new question: where can the number rest?

## The finger on the fourth coin

The table says where to look. The number rests only if the finger points at the first block, or at the last one while the number is even.

Can the first block lie under the finger? Then it reaches from place 1 to place 4 and has at least four coins. But there are only three of each metal. So this never happens.

Can the last block lie there? Then it covers the places 4, 5 and 6, and so it holds all three coins of its metal. The three others lie in front of it, and these are just two blocks. The drawer is open already.

So as long as the drawer is shut, the finger points at a block in the middle, and the number falls with each pull. From $6$ down to $2$ this takes at most four pulls. In fact three are always enough, as one sees if one draws all twenty rows.

![Figure 3. All twenty rows, with the finger on the fourth coin. Each floor has the rows with the same number of blocks. Each blue arrow is one pull, and each leads down. The orange arrows are the pulls with the drawer open.](figs/03-en.svg)

On the lowest floor the number rests at last. There GGGSSS and SSSGGG change places with each pull, for ever, and the drawer stays open all the time.

## The finger slips

It was good chocolate. The professor pulled the handle for the second time with so much feeling that there was a click, and the iron finger pointed at the fifth coin.

"It has always wanted to see more of the world," said Corbren.

The professor laid a new row and pulled. This time the number stood still, twice.

| Pull | Row | Under the finger | Number of blocks |
|---:|---|---|---:|
| 0 | GSGGSS | SS, the last block | 4 |
| 1 | SSGSGG | GG, the last block | 4 |
| 2 | GGSSGS | G, the third block | 4 |
| 3 | GGGSSS | SSS, the last block | 2 |

Was it luck that the number moved on? Let us suppose that it rests for ever while the drawer is shut. The first block cannot lie under the finger, because it would need five coins. So at each pull the last block goes to the front, and the number is even, that is, $4$ or $6$. No blocks join. They only go round: the last comes to the front, then the last but one, and so on. If there are four blocks, each of them is the last one at some time within four pulls.

But what does the last block need, so that the finger on the fifth coin points at it? It must reach at least from place 5 to place 6. So it has at least two coins. Then each of the four blocks has at least two coins, and together that makes

$$4\cdot2=8>6.$$

There are not so many coins in the gutter. With six blocks it would be $6\cdot2=12$, which is worse. So the number cannot rest for ever. At the latest at the fourth pull a block with a single coin lies at the end, the finger points at the block before it, and the number falls. In fact it never rests for more than two pulls in a row, as one sees if one tries all twenty rows.

![Figure 4. To rest for ever with the finger on the fifth coin, four blocks would need two coins each. Two places stay empty.](figs/04-en.svg)

## The finger slips once more

The professor had now eaten three pieces, and his arm was warm. It clicked again. The finger pointed at the sixth and last coin.

The row was GGSGSS. He pulled, and pulled, and the blocks marched past, and the drawer did not move. After the fortieth pull the coins lay exactly as at the start.

![Figure 5. With the finger on the sixth coin the row GGSGSS comes back after four pulls. In each of the four rows there are four blocks.](figs/05-en.svg)

The last block always holds the sixth coin, even if it is only one coin long. So nothing stops the round. Four blocks with at least one coin each need only four coins, and there are six.

| Finger on coin | The last block needs at least | Four such blocks need | With the drawer shut, the number can rest |
|---:|---:|---:|---|
| 4 | 3 coins | 12 coins | never |
| 5 | 2 coins | 8 coins | for two pulls at most |
| 6 | 1 coin | 4 coins | for ever |

With the finger on the sixth coin each row with four or six blocks stays shut for ever. Five blocks become four, and then that is the end of it too. Only the six rows with two or three blocks open the drawer.

![Figure 6. The number of blocks in the three runs. The first falls at once, the second rests and falls, and the third rests for ever.](figs/06-en.svg)

::: {.verse}
**The Row That Came Back**

| The last block walked up to the front,
|     The rest moved down the rack.
| I pulled four times with all my might
|     And had the old row back.
|
| Four blocks before, four blocks again,
|     I counted them with care.
| A number that may stop to rest
|     Can rest for ever there.
:::

## The road so far

The sign for this tale is a number that never rises but sometimes stands still. Then the floor alone does not help. Make a list of the moves at which it stands still, and follow them as if nothing else ever happened. Either the goal is reached there, or something runs out on the way, such as the coins, or one has found a round that never ends.

![Figure 7. The way with the finger on the fifth coin. With the finger on the sixth coin the last box fails.](figs/07-en.svg)

The last case is the one in which the falling number gives nothing. With the finger on the sixth coin it is still true that the number of blocks never rises. It is only of no use to a hungry man.

"How does one get at the chocolate now?" asked the professor.

Corbren turned the machine round. It had no back. There had never been one, he said, for how else should he fill the drawer?

So they sat on the floor behind the machine and ate. Flaps, marbles, pegs, a bag, an egg, and now the coins: each time it was Corbren who owned the things, and each time they had looked for something that goes one way only. What would they find among the things on your own kitchen table?

## The mathematical secret

> **The rule.** Three gold and three silver coins lie in a row. At each move the whole block of equal coins that holds the coin at place $k$ goes to the left end.
>
> **The one-way number.** Let $c$ be the number of blocks. It never rises. It stays the same only if the first block is moved, or the last block while $c$ is even.
>
> **The rest.** From some move on $c$ stays the same for ever. If this happens with $c>2$ and with the last block, then $c\ge4$, and the blocks come to the right end one after the other, each of them. There it covers the places $k$ to $6$, so it has at least $7-k$ coins.
>
> **The count.** For $k=4$ and $k=5$ the first block never holds the coin at place $k$, and $4(7-k)$ is $12$ or $8$, more than the $6$ coins. So $c$ becomes $2$ from each start. For $k=6$ the row GGSGSS goes round for ever with $c=4$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A number that never rises can rest | A ball on a stair | Do not take the first rest for the end |
| Ask where the block lies | First, in the middle, last | Check all moves with a short list |
| Look for the places of rest | The finger on the last block | Learn what the end can look like |
| Suppose that it rests for ever | Four blocks go round | Find out what each block would need |
| Count the coins | Eight places and six coins | Show that the rest must come to an end |
| A rest that never ends | The ring of four rows | See when the number does not help |

## Think about it

1. The finger points at the fifth coin and the row is SGGSGS. Pull until the drawer opens, and write down the number of blocks each time.
2. The finger points at the second coin. Find a row that never opens the drawer. What about the finger at the third coin?
3. Now there are four gold and four silver coins, and the finger points at the seventh. Can the drawer stay shut for ever?

::: {.answers}
**Answers.** 1. SGGSGS, GSGGSS, SSGSGG, GGSSGS, GGGSSS. The numbers are 5, 4, 4, 4, 2. 2. In GGSSSG the finger on the second coin points at the first block. It goes out and comes back, and nothing changes. This cannot happen at the third coin: there the first block would have three coins, which are all of its metal, and then there are only two blocks. The last block would even need four coins. So with the finger on the third coin the number also falls until the drawer opens. 3. Yes. Now the last block needs only two coins, and four such blocks need exactly eight. The row GGSSGGSS becomes SSGGSSGG, and then it is GGSSGGSS again.
:::

## History notes

**The Bank of Oslo.** The coins of this tale come from the International Mathematical Olympiad of 2022, which was held in Oslo in Norway. In the paper the Bank of Oslo makes coins of aluminium (A) and of bronze (B). Marianne has $n$ coins of each kind in a row, and she moves the longest block that holds the $k$-th coin from the left to the left end, again and again. The paper shows four rows for $n=4$ and $k=4$: AABBBABA, BBBAAABA, AAABBBBA, BBBBAAAA. The task was to find all pairs $n$ and $k$ for which, from each start, the first $n$ coins are at some moment all of one kind. Our gold and silver stand for A and B, and our machine has $n=3$.

*Source: International Mathematical Olympiad, paper of the first day, 11 July 2022, Problem 1, imo-official.org.*
