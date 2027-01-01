---
title: The Order in Ink
form: 2
quote: "All my life I have said probably. Not one person has ever stopped to ask me how probably."
by: "The sign at the gate"
---

The dairyman takes the orders for the week on Monday, and he takes them in ink. So on the day after the fog had gone he stood on the landing under the gong, held his pen ready, and wanted to know where the bowl of milk was to go on the next three evenings.

This time they were not in the dark. On Sunday there had been a print in the garden, and now Murloda had seen a new one through the telescope, at the tea house. "Then it is the garden again, three times," said Alice. "That was the best plan." But she said it more slowly towards the end of the sentence.

Out of the kitchen came the voice of Oliver, who still had his washing-up to do. He called through the noise of the water that this time he would run after the tiger, now more than ever.

The dairyman sat down on the top step. They spent the whole day up there, with a map, a pack of cards and a coin. This page tells you what they did, so that you can do it too.

## The laboratory

### First experiment: three bowls after a print

In tale 12.8 nobody knew a print, and three evenings in the garden were the best of all 125 plans. Now the last print is at the tea house. So tonight the tiger is in the garden, at the kite loft or at the ferry, with the chance $\frac13$ each. *At which three places should the bowl stand, so that the tiger comes upon it at least once with the largest chance?* The places are fixed today, and the same place may be named again. Write down your plan and your guess for its chance before you go on.

Begin on paper. Imagine 216 beans and lay 72 each on the garden, the kite loft and the ferry. On each evening the bowl takes the beans that lie at its place. Then the others walk through the night. From the garden one half stays, and one eighth goes to each other place. From every other place one third goes to the garden and one third to each of the two neighbours on the ring. With three bowls in the garden these are $72$, then $48$, then $32$ beans, together $152$ out of $216$, and $\frac{152}{216}=\frac{19}{27}\approx0.704$. There is a better plan. Which evening would you change?

::: {.play #three-bowls}
![Figure 1. The paw marks the last print, and the numbers mark the bowls of the three evenings, here all three in the garden. The coloured parts of the bar are the chances that the tiger comes upon a bowl for the first time on the first, on the second and on the third evening.](figs/01-en.svg)

*On paper:* put the numbers 1, 2 and 3 on other places of the map, and count your 216 beans again.
:::

On a screen you can choose the three places and see the chance at once. A second button lets 1,000 paper tigers walk by the rule and counts how many of them come upon a bowl. Such a count is an estimate. It is often 15 away from the true number, and only about once in 25 times more than 30. Each time the page is opened, its random numbers come in the same order. So with the same plan your first count is the one that all other readers get, too.

If you would rather see a tiger walk with your own eyes, take a button, a coin and a die. On the ring the die decides: with 1 or 2 the tiger goes to the garden, with 3 or 4 to one neighbour, with 5 or 6 to the other one. In the garden the coin decides: with heads the tiger stays. With tails throw the coin twice more, because the two throws have four results, one for each place on the ring. Let twenty tigers walk for three nights each and count how many of them come upon your bowls.

### Second experiment: the forgetful pack of cards

You need a pack of 52 cards and two beans of different colours. Shuffle the cards well and lay all of them face up in one long row. (The row may go on in the next line, like the lines of a book.)

A bean walks along this row by itself. It looks at the card on which it lies and goes forward by as many cards as the card says. An ace counts 1, and jack, queen and king count 5 each. The bean stops when there are not enough cards left for its next step.

Lay one bean on the first card and the other one on the sixth. Let each of them walk until it stops. Then shuffle and begin again. *In how many out of 100 rows do both beans stop on the same card?* Guess first, and then try ten rows.

![Figure 2. One row of 52 cards, to be read like a book. One bean lies on card 1 and the other one on card 6. Walk with both of them.](figs/02-en.svg)

If you have no cards at hand, take the row in the picture and two pencils. When you have finished with the cards 1 and 6, begin on the card 2, on the card 3, and so on up to 10.

You know these two beans already. In tale 12.7 two paper tigers were allowed to go on together as soon as they had met. The beans do this by themselves. The next step depends only on the card on which a bean lies, and not on the way that it came. So if both beans once touch the same card, they touch the same cards from there on.

Now change one thing. Let jack, queen and king count 10. Will the beans stop on the same card more often, or less often? Say why before you try.

### Third experiment: a coin and your patience

You need a coin, a bean and a street of lamps, drawn on a strip of paper. The bean is the moth of tale 12.5. It begins at our lamp, and for each throw it flies to the next lamp, to the right with heads and to the left with tails. Count the throws until it is at home again. This is one try.

It is certain that the bean comes home, but it is not certain that you have so much time. So you decide beforehand how patient you are. If the bean is not at home after 64 throws, you stop and write down 64.

Make twenty tries and take the mean of the twenty numbers.

![Figure 3. Twenty tries that a computer made with random numbers. Each strip is as long as the try. At the red one the patience ended after 64 throws.](figs/03-en.svg)

In the picture fourteen of the twenty tries took no more than four throws. But one lasted until the end of the patience, and the mean is $9.5$. Now to the question. *If you are four times as patient and stop only after 256 throws, what happens to the mean, over very many tries?* Does it stay nearly the same, does it get twice as large, or four times as large?

## Puzzles

1. Which of these four sentences are true? (a) The tiger has no memory, so its nights are independent. (b) After a long fog the five chances hardly change any more, so the tiger hardly moves any more. (c) In one single endless walk the share of the garden goes to $\frac25$ with chance 1, wherever the walk began. (d) The tin tiger on the clock has weights that stay, so its start is forgotten.
2. At breakfast Murloda drinks tea or cocoa. After a morning with tea there is tea again with the chance $\frac23$, and otherwise cocoa. After a morning with cocoa there is always tea. Today there was cocoa. How likely is cocoa in two days, and in three? How many mornings does it take on average from one cocoa to the next?
3. The carter now drives rounds of 3 streets and rounds of 5 streets, in any order. After how many streets can he never be back at the station? What is the period?
4. You throw a fair coin until heads is followed directly by tails. In tale 12.4 the wait for two heads in a row took 6 throws on average. Does the wait for heads and then tails take just as long?
5. A lazy clerk copies the book of prints. For each morning he writes only "tea house" or "elsewhere". Is his copy still a Markov chain? Compare two mornings on which the last word is "elsewhere". Before the first one the clerk wrote "tea house". Before the second one he wrote "tea house, elsewhere".
6. A knight stands alone in a corner of a chessboard. On each move he takes one of his possible jumps, each with the same chance. How many moves does it take on average until he is back in this corner? (He can get to every field. The six villages at the end of tale 12.8 help.) How long does a king need, and how long a rook?
7. A street has 11 lamps with the numbers 0 to 10, and at each end there is a wall. From lamp 0 the moth always flies to lamp 1, from lamp 10 always to lamp 9, and from each lamp between them to either side with $\frac12$. How many flights does it take on average from lamp 0 back to lamp 0? What happens if the street gets longer and longer?
8. (Hard.) The dairyman climbs the tower every morning, sees the print, and may choose the place for the next evening anew. This morning the print was at the tea house. How large is now the best chance to meet the tiger in three evenings? Begin with a single evening, and then go on to two. What is all this climbing worth?

::: {.answers}
**Answers to the experiments.**

*The three bowls.* There are four best plans, and all four have the chance $\frac{20}{27}\approx0.741$: kite loft, garden, garden; ferry, garden, garden; garden, tea house, garden; garden, orchard, garden. For the first one the bowl takes $72$, $60$ and $28$ of the 216 beans, for the third one $72$, $48$ and $40$. Tonight the garden is no better than the kite loft or the ferry. If the bowl stands at the kite loft tonight, it takes just as many beans, and it leaves the heap in the garden alone, of which one half will still be there tomorrow. After a garden print, or without any print, three times the garden is the only best plan, with $\frac79$ and $\frac{11}{15}$.

*The cards.* A computer laid 10,000 rows. In 8,749 of them both beans stopped on the same card, so it is about 87 out of 100. This is an estimate, but with so many rows it is hardly ever more than one in a hundred away.

A rough sum shows where such a number comes from. The 52 cards count 280 together, so a step is about 5.4 cards long, and a bean touches about one card out of 5.4. Each time the other bean lands, it misses the touched cards with a chance of about $1-\frac1{5.4}$. A bean makes about nine steps, and $\left(1-\frac1{5.4}\right)^9\approx0.16$. So they should meet in about 84 out of 100 rows.

If jack, queen and king count 10, the steps are longer, and both beans touch fewer cards. Then the computer found only 6,896 out of 10,000. In the row of the picture the two beans meet on card 24 and stop on card 50. The beans that begin on the cards 2 to 10 do the same. Not every row does you this favour: for the computer all ten starts ended on the same card in 5,862 of its 10,000 rows.

![Figure 4. The two walks through the row. From card 24 on they are one walk.](figs/04-en.svg)

*The patience.* The mean gets about twice as large. Try it first with the patience 4. The first two throws are always made. In half of the tries the bean is at home after them, so the third and the fourth throw are made with the chance $\frac12$ each. The mean is $1+1+\frac12+\frac12=3$. In the same way one adds up, for each later throw, the chance that the bean is still out. We left that to a machine and rounded the means:

| Stop after | 4 | 16 | 64 | 256 | 1,024 throws |
|---|:---:|:---:|:---:|:---:|:---:|
| mean number of throws | 3 | 6.3 | 12.7 | 25.5 | 51.1 |

Why twice? After 16 throws about $0.20$ of the tries are still out, after 64 about $0.10$, and after 256 about $0.05$. With four times as much patience only half as many tries last until the end, but each of them counts four times as many throws. And $\frac12\cdot4=2$. These tries make up about half of the mean, and the other half grows in the same way. So the mean never comes to rest, and this is how one feels an infinite mean with a coin.
:::

::: {.answers}
**Answers to the puzzles.**

1. Only (c) is true. (a) What comes tonight depends on where the tiger was last night, so the nights are not independent. (b) Even then it leaves the garden with the chance $\frac12$ each night, and a place on the ring for sure. (d) The tin tiger has the period 2. Its weights stay, but one can tell from an even or an odd number of mornings at which doors it may be, and this is never forgotten.
2. Tomorrow there is tea for sure, so in two days there is cocoa with $\frac13$ and tea with $\frac23$. In three days there is cocoa with $\frac23\cdot\frac13=\frac29$. Now look for the weights that stay. For this, as much must go from tea to cocoa as from cocoa to tea. One third of the tea mornings goes to cocoa, and all cocoa mornings go to tea. So tea has the weight $\frac34$ and cocoa $\frac14$, and from cocoa to cocoa it takes 4 mornings on average.
3. After 1, 2, 4 and 7 streets. The numbers $8=3+5$, $9=3+3+3$ and $10=5+5$ are possible, and with one more round of 3 one gets to each later number. The period is 1, although he cannot be back after 1 street.
4. No, it takes only 4 throws. Until the first heads there are 2 throws on average. From then on one waits for the first tails, and this takes 2 more. Another heads in between does no harm, while on the way to two heads each tails sends you back to the start.
5. No. After "tea house, elsewhere" the tiger is in the garden, at the kite loft or at the ferry, with $\frac13$ each, and the tea house comes next with $\frac13\cdot\frac18+\frac13\cdot\frac13+\frac13\cdot\frac13=\frac{19}{72}\approx0.26$. Now let it walk one night more, and imagine 72 such walks. Then 28 of them are in the garden, 3 at the kite loft, 19 in the orchard, 3 at the ferry and 19 at the tea house. If the clerk writes "elsewhere" again, the last 19 fall away, and 53 are left. Of these an eighth of the 28 and a third of the 3 and the 3 go to the tea house next, and from the orchard nobody can. That is $\frac{28}8+\frac33+\frac33=5.5$, and the chance is $\frac{5.5}{53}=\frac{11}{106}\approx0.10$. So the word "elsewhere" is not enough, and the word before it matters as well.
6. As with the villages, the weight of a field is the number of its moves divided by the sum over all fields. For the knight one sorts the 64 fields by the number of their moves:

    | Fields | corners | next to a corner on the edge | the rest of the edge, and the four fields diagonal to a corner | the rest of the second ring | the 16 in the middle |
    |---|:---:|:---:|:---:|:---:|:---:|
    | how many | 4 | 8 | 20 | 16 | 16 |
    | moves from each | 2 | 3 | 4 | 6 | 8 |

    The sum is $4\cdot2+8\cdot3+20\cdot4+16\cdot6+16\cdot8=336$, and the corner has 2 moves. So he is back after $\frac{336}2=168$ moves on average. The king has 3 moves from each of the 4 corners, 5 from each of the 24 other fields on the edge, and 8 from each of the 36 fields inside. This makes $12+120+288=420$, and it takes $\frac{420}3=140$ moves. The rook has 14 moves from every field, so all 64 fields have the same weight, and it takes 64 moves.
7. Count the ways again: each end has 1 way and each of the nine other lamps has 2, together 20. The weight of lamp 0 is $\frac1{20}$, so it takes 20 flights on average. With the numbers 0 to $N$ it is $2N$ flights. This grows without end when the street grows, and it fits tale 12.5: on the endless street the return is certain, and its mean time is infinite.
8. The table gives the best chance, if so many evenings are left and the last print is known.

    | Evenings left | after a garden print | after a print on the ring |
    |:---:|:---:|:---:|
    | 1 | 1/2 | 1/3 |
    | 2 | 2/3 | 11/18 |
    | 3 | 29/36 | 41/54 ≈ 0.759 |

    The first line is the rule of the tiger. For the second line, take a print on the ring. The bowl goes to a neighbour and meets the tiger with $\frac13$. If it misses, the tiger is in the garden or at the other neighbour, with $\frac13$ each, and the next print says which. Then the first line helps: $\frac13+\frac13\cdot\frac12+\frac13\cdot\frac13=\frac{11}{18}$. With the bowl in the garden it would be only $\frac13+\frac23\cdot\frac13=\frac59$. After a garden print the bowl stays in the garden: $\frac12+\frac12\cdot\frac13=\frac23$.

    The third line comes from the second one in the same way. After our print at the tea house the bowl goes to a neighbour first: $\frac13+\frac13\cdot\frac23+\frac13\cdot\frac{11}{18}=\frac{41}{54}$. The best plan without climbing has $\frac{20}{27}=\frac{40}{54}$. So all the climbing is worth $\frac1{54}$.
:::

## The notebook of the chapter

When it got dark, Alice copied the whole chapter on one page of the book of prints. Murloda had given her the page, on the condition that no tiger would be drawn on it.

| Tale | The question | What one writes down | Take care |
|---|---|---|---|
| 12.1 The book | What does the last print say? | A table with a row for each place | If one knows the present, the past adds nothing. The nights are still not independent |
| 12.2 The benches | Where is it in $n$ nights? | The table times itself, $P^n$ | One adds over the place in between, and does not square each cell |
| 12.3 The clock | Can it get everywhere, and when? | Classes, and the period | The period is the largest common divisor of all ways back, and not the shortest one |
| 12.4 The teacher | How long does one wait? | One step, and then the mean of the times after it | With several solutions the smallest one without negative numbers is right |
| 12.5 The moth | Does it come back? | The mean number of returns | A certain return can have an infinite mean time |
| 12.6 The beans | What does a night not change? | Five weights, $\pi P=\pi$ | With several closed classes there are many such rows of weights |
| 12.7 The fog | Is the start forgotten? | Two walks that go on together | It must be able to get everywhere, and it must have no rhythm |
| 12.8 The milk | What does one long walk show? | The share of each place goes to its weight | The best plan depends on what one knows |

Under the table she wrote one sentence for all eight tales: look at where it stands, take one step, and then ask the same question again.

::: {.verse}
**What a Print Can Say**

| Look where it stands and nowhere else.
|     The road behind is gone.
| One table tells you, row by row,
|     Which ways it may go on.
|
| Two walks that meet go on as one,
|     And who came first, who knows?
| Five weights will hold, while on the grass
|     The tiger comes and goes.
|
| So set the bowl where it comes most.
|     Still full at morning light?
| Remember that a chance is not
|     A promise for tonight.
:::

The dairyman wrote "kite loft, garden, garden" and blew on the ink. Oliver came out of the kitchen with wet sleeves. He had wanted to run, and this time running was better, by $\frac1{27}$. He asked if that counted for the washing-up. Murloda looked at the 27 cups that were still in the sink and let him off one.

## The next door

A little before nine they heard somebody on the stairs, who stopped to breathe at every tenth step. It was Bodmur, the keeper of the hotel. One of his guests stayed for a month and wanted to know whether in these thirty nights the tiger would be in the garden three times in a row. By now the whole breakfast room had bets on it.

Alice began to think about a larger table, with a row for "in the garden for the second night". Bodmur shook his head. What he wanted was to see it. He took a paper tiger from the shelf, stood it on the map at the tea house, and asked for the coin and the die.

![Figure 5. The paper tiger on the map, with a coin and a die.](figs/05-en.svg)

After an hour the paper tiger had lived through two months, and Bodmur's thumb hurt. In the first month it had been in the garden three times in a row, and in the second month it had not. So what should he tell his guest?

One would need a great many months, and a thumb that does not get tired. They know the rule of the walk. Can one let it walk a thousand times on paper? And how far may one trust what comes out?
