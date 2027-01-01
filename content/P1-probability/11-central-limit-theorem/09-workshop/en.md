---
title: The Morning after the Fair
form: 2
quote: "There were about 26 480 of us. I am the about."
by: "The last bun of the fair"
---

Ten thousand guests had come to the Great Fair, and the market had no cloakroom. One of them had looked around, had seen a board with fine brass pins and had hung up his coat. After this everybody knew where the coats went. In the morning the coats were gone, and the pins of all twelve rows were bent to the same side.

The market master stood in front of the board and ate a honey bun. Of the 26 480 buns there were 1604 left, so the guests had eaten 24 876, which is 2.49 for each of them. This was inside the net from 2.11 to 2.69, and he would have liked to enjoy it. But a board with crooked pins, he said, makes a crooked heap, and nobody buys sand from a crooked heap. He wanted to saw it up for firewood. Alice asked for one hour. It became a whole morning, and three things were tried in it. You can do the last two at home.

## The laboratory

### First experiment: the board after the coats

A grain that meets a bent pin goes to the right only with the chance 1/10, and to the left with the chance 9/10. The rows are still independent, because no pin knows what the grain did before.

With twelve rows the heap looks sad. The chance that a grain never goes to the right is $0.9^{12}=0.28$, so more than a quarter of the sand lies in box 0. Further left there is no box at all, but the hill with the same mean and the same spread goes on there. Oliver agreed with the market master that crooked pins make a crooked heap. Alice had found a box of spare pins, bent by the same coats. What if one nails more rows below the old ones?

First we must say when a heap passes as a hill. We take each box in turn and calculate the chance that a grain lies in this box or further left. Then we take the area under the hill to the left of the number of the box plus $\frac12$, as in 11.7. If the two numbers differ by at most 0.02 for every box, the heap passes. That is an error of 20 grains in 1000. The 20 is our own choice, and somebody who sells sand to clockmakers may ask for less. And the board must have at least the twelve rows that it has now. With one row there are only two boxes, and two numbers can agree with the hill by accident: a single row of bent pins has an error of only 0.009, and nobody would call its two bars a hill.

*From how many rows on, if one starts with twelve, does the bent board pass?* Write down a number, or the word "never", before you go on.

::: {.play #bent-pins}
![Figure 1. The board with twelve rows of bent pins. The bars show the chances of the boxes, and the dashed line is the hill with the same mean and the same spread.](figs/01-en.svg)

On paper you need two numbers, which we have calculated for you: with 12 rows the largest error is $0.045$, and with 48 rows it is $0.026$. So four times as many rows make it a little more than half as large. From here on you may calculate as in 11.8, where the gap goes down like $\frac1{\sqrt n}$. For which $n$ does $0.026\cdot\sqrt{\frac{48}n}$ become $0.02$? On a screen you can also try straight pins, and pins with the chances 1/4 and 1/25. The answers stand at the end of the puzzles.
:::

### Second experiment: thirty strips on a washing line

You need ten dice, a roll of paper for a till, scissors and a washing line with thirty pegs. One die is enough if you are patient.

1. Throw ten dice and add them up. Cut a strip of paper that is as many centimetres long as the sum.
2. Do this thirty times.
3. Hang the strips side by side on the line in the order of their lengths, the shortest on the left.

The shortest strip that can come is 10 centimetres long, and the longest is 60. Guess before you cut: how long will the longest of your thirty strips be? And what line will the lower ends draw?

With a single die for each strip it is easy to say. All six lengths are equally likely, and on average there are five strips of each, so the ends make a stair with six equal steps. With ten dice the mean is 35, and the spread is $\sqrt{10\cdot\frac{35}{12}}=5.40$, since a single die has the variance $\frac{35}{12}$. Here is what one expects, and what a machine with a fixed start has thrown for this page (if it starts there again, it throws the same numbers):

| Length of the strip | Expected among 30 | This morning |
|---|---:|---:|
| 29 cm or less | 4.7 | 5 |
| 30 to 40 cm | 20.6 | 23 |
| 41 cm or more | 4.7 | 2 |
| the shortest | 24.1 cm | 23 cm |
| the longest | 45.9 cm | 45 cm |

![Figure 2. Left: strips of one die, five of each length, as one expects on average. Right: the thirty strips of ten dice from this morning. The orange curve shows the lengths that one expects from the hill with the mean 35 and the spread 5.40. The two pictures have different scales.](figs/02-en.svg)

The market master had guessed 58 for the longest. A strip of 60 centimetres needs ten sixes, and that has the chance 1 in 60 466 176. If you hang up thirty strips every morning, you wait about 5500 years for it on average.

Now look at the line of the ends. In the middle it is nearly flat, because many strips have nearly the same length. At both sides it bends away, for there the strips are rare and differ more. Take the tenth strip. Ten of the thirty strips are not longer than this one, and that is a third. Under the hill a third of the area lies to the left of $-0.43$, so one expects the tenth strip to be about $35-0.43\cdot5.40=32.7$ centimetres long. This morning it was 32. On the ramp of 11.2 one started with the length and read off the part, for instance a third. On the washing line one starts with the part and reads off the length. It is the same curve with its two directions exchanged.

### Third experiment: twenty nets for a truth that you know

You need 25 coins, a cup and squared paper. In 11.7 the net for the buns was thrown for a number that nobody knew. In the kitchen we can do better, because here we know the truth: a coin shows heads with the chance 1/2.

1. Draw a long line for the numbers of heads from 0 to 25, one square for each. Mark the truth, $12.5$, by a line from top to bottom, and cover it with a strip of paper.
2. Shake the 25 coins, tip them out and count the heads. The spread of this number is $\sqrt{25}/2=2.5$. So draw a net from $1.96\cdot2.5=4.9$ squares to the left of your number to $4.9$ squares to the right of it.
3. Draw the next net under it, until there are twenty.

How many of the twenty nets will miss the truth? Write down your guess. Then look at your twenty nets, with the truth still covered, and try to say which ones are wrong.

This cannot be seen, and that is the point of the paper strip. Only when you take it away do the nets that miss become visible. In our morning it was a single one, the fourth. It had 18 heads and reached from 13.1 to 22.9. Nobody had shaken the cup badly.

![Figure 3. Twenty nets of 25 coins each, thrown by a machine with a fixed start. The dot is the number of heads. The line at 12.5 is the truth, and one net misses it.](figs/03-en.svg)

A net catches the truth if there are 8 to 17 heads. If one adds up the exact chances, this happens with the chance 0.957. So one net in 23 misses, and on 41 of 100 mornings all twenty are good. With real guests nobody comes to lift the strip of paper. One knows how often the method is right, and one does not know whether it was right today.

## Puzzles

1. Which of these numbers have nearly the law of the hill? (a) The sum of 100 dice. (b) The largest of 100 dice. (c) How many of 100 dice show a six. (d) The number on one die, multiplied by 100.
2. The market master has 389 pennies in his till. He throws 100 dice and pays one penny for each point. How often is there not enough money? (A single die has the mean 3.5 and the variance $\frac{35}{12}$. The area under the hill to the right of 2.31 is 0.0104.)
3. How large a part of the guests brings a dog? The market master knows for sure that it is at most one in ten. He wants an error of at most 3 points in 100, at the level 95%. In 11.7 the newspaper had to ask 1068 people for this. How many must he ask?
4. A clerk adds up 1200 prices and rounds each one to whole pennies before he adds. Each rounding error is equally likely to lie anywhere between $-\frac12$ and $\frac12$ of a penny, so it has the mean 0 and the variance $\frac1{12}$. How wrong can his total be at most? And how wrong is it usually?
5. A machine can give random numbers between 0 and 1, each place equally likely. Somebody needs numbers with the law of the hill. He adds twelve of the random numbers and subtracts 6. What mean and what spread does the result have? Which numbers can this machine never give, although the hill can?
6. Alice and Oliver throw 100 coins each. How large is the spread of the difference between Alice's heads and Oliver's? And how likely is it, about, that both have the same number of heads?
7. The ferry to the market has 300 seats and sells 320 tickets, because each traveller comes only with the chance 9/10, independently of the others. How often are there too few seats? On the day of the dance all tickets are sold to couples. Two come together or not at all. What changes?
8. A jar of honey costs 100 pennies. Each day a coin is thrown, and the price is multiplied by 1.1 or divided by 1.1. Does the price after 100 days have the law of the hill? If not, what does?

![Figure 4. Puzzle 7. Each square is a ticket, and a white square is a traveller who stayed at home. On the left everybody decides alone. On the right the tickets belong to couples. On both days 286 people came.](figs/04-en.svg)

::: {.answers}
**Answers.**

1. (a) and (c). The number of sixes is a sum too: each die adds 1 or 0. Its mean is $16.7$ and its variance $100\cdot\frac16\cdot\frac56=13.9$, so the spread is $3.73$. The rule of 11.3 asks for a variance of at least 10, and here it is larger. (b) is not a sum, and it is nearly always 6. (d) comes from a single throw and has only six possible values.
2. The mean is 350 and the spread $\sqrt{100\cdot\frac{35}{12}}=17.08$. With the half step, $(389.5-350)/17.08=2.31$. So the money runs out in about 1% of all cases. The exact chance is 0.0103.
3. The spread of a yes-or-no answer is $\sqrt{p(1-p)}$. For $p$ up to $0.1$ it is at most $\sqrt{0.1\cdot0.9}=0.3$, and not $\frac12$. From $1.96\cdot0.3/\sqrt n\le0.03$ follows $n\ge384.2$, so 385 guests are enough.
4. At most by 600 pennies, if all errors are as large as possible and go the same way. The variance of the sum is $1200\cdot\frac1{12}=100$, so its spread is 10 pennies. In about 95% of all cases the total is wrong by less than 20 pennies.
5. The mean is $12\cdot\frac12-6=0$, the variance is $12\cdot\frac1{12}=1$ with the $\frac1{12}$ of puzzle 4, and so the spread is 1. The sum of twelve such numbers lies between 0 and 12, so the machine never gives a number below $-6$ or above 6. The hill does it about twice in 1000 million. So one must not use this machine for rare events.
6. For independent numbers the variances are added, also for a difference. So the variance is $25+25=50$ and the spread $7.07$. The difference 0 is the bar in the middle, and it is about $0.399/7.07=0.056$ high. This is one case in 18. The exact value is 0.0563.
7. The mean is 288 and the spread $\sqrt{320\cdot0.9\cdot0.1}=5.37$. With the half step, $(300.5-288)/5.37=2.33$, and the hill gives $0.010$. The exact chance is $0.007$. Here the tail is not quite right, as 11.8 warned. With 160 couples the mean number of travellers is again 288, but now there are only 160 independent terms, and each brings 2 or 0. The spread is $2\sqrt{160\cdot0.9\cdot0.1}=7.59$. The seats are too few if 151 or more couples come, and the exact chance of this is $0.036$. That is five times as often, for the same number of tickets.
8. No. If the coin has shown $H$ heads and $T$ tails, the price is $100\cdot1.1^{H-T}$. The sum is in the exponent, and there we find the hill, with the mean 0 and the spread $\sqrt{100}=10$. One spread up the price is $100\cdot1.1^{10}=259$ pennies, and one spread down it is $39$. So it is 159 up and only 61 down, and the price has a long tail on the right. Its logarithm has the hill.

*The bent pins.* The heap passes from 79 rows on. The calculation on paper gives $48\cdot\left(\frac{0.026}{0.02}\right)^2=81$, which is a good guess. Straight pins pass with the 12 rows that we ask for at least. With the chance 1/4 one needs 16 rows, and with the chance 1/25 one needs 246.
:::

## The notebook of the chapter

The market master kept the board. He ordered 67 further rows of pins and wrote on his slate: *Bent on purpose.* While he hammered, Alice copied the chapter on one page.

| Tale | The question | What one writes down | Take care |
|---|---|---|---|
| The sand | What do many small numbers make together? | $Z_n=\dfrac{S_n-n\mu}{\sigma\sqrt n}$ has nearly the normal law | The terms must be independent |
| The ramp | When are two laws near each other? | The chances of "at most $x$" come near, wherever the limit has no jump | Near laws do not mean near numbers |
| The coins | How likely is the exact middle? | About $0.399$ divided by the spread | The most probable number can be rare |
| The hangers | Can one compare something simpler? | If the functions $\mathbb E[e^{tX}]$ come near, the laws come near | Some laws have no such function |
| The box | Why this curve and no other? | Only the mean and the variance survive the shrinking | Lopsided laws need more terms |
| The cart | Must the terms be alike? | No, if no single term and no rare large jump decides | The lantern has no mean and no hill |
| The order | How much is enough? | Mean $\pm1.96\cdot$ standard error | 95% belongs to the method |
| The sign | How good is the hill? | The gap is at most $0.4748$ times the shape number, divided by $\sqrt n$ | A small gap says little about rare events |

::: {.verse}
**After the Fair**

| The tents are down, the guests are gone,
|     The coats have left the pins.
| The sand still falls to left and right
|     And so the hill begins.
|
| It takes more rows with pins so bent
|     Before the heap is round.
| No grain remembers how it went,
|     And still a hill is found.
:::

## The next door

At noon only the seller of signs was left. He was still on his cart. Each evening he writes in a little book whether the day was good or bad, and he let Alice read the last twenty days. She counted twelve good ones and eight bad ones. For the hill this would have been enough, because a sum does not care in which order its terms come. One may shuffle the turns of a wheel like cards, and nobody will notice.

Alice shuffled the days of the seller on a piece of paper, and she noticed it at once. In the book the good days stood together and the bad days stood together. After a good day he is cheerful, he said, and people buy from a cheerful man. After a bad day he would not buy from himself.

![Figure 5. Twenty days of the seller of signs. Above as they stand in the book, below the same days after shuffling. A full circle is a good day.](figs/05-en.svg)

So far each throw forgot the one before. What if the next step depends on the last one?
