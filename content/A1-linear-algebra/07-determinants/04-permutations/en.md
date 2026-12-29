---
title: The Party Where the Numbers Changed Places
---

::: sofar
**The story so far.** The barn on the field holds twelve loads of hay. The children found that out by having it pulled straight with a rope. But Gregory and Queenie, who own it together, do not trust a number that comes from a rope. It must come out of the table as it stands, they say, without anybody tugging at it. On Thursday evening they are having supper about it, and there are four chairs.
:::

Queenie's kitchen smelled so good that nobody looked where they sat down. There were copper pans on the wall, there was a goose at the window, and on the table stood four plates of pumpkin soup. They were already holding their spoons when Queenie said, "Stop."

In front of each plate stood a little card with a number.

"One is Alice," said Queenie. "The small spoon. Two is Gregory, no onions. Three is me, next to the stove. Four is Oliver, with a double helping. At my table people sit where their card stands."

They looked down at the cards. Queenie herself sat at number one. Alice sat at two, Oliver at three and Gregory at four. Nobody sat right.

$$3\qquad 1\qquad 4\qquad 2$$

![Figure 1. Supper on Thursday. In front of each plate stands the number of the guest who ought to sit there.](figs/1-supper.svg)

## Fair is fair

"Then we'll change," said Gregory. "Two get up, and each sits down on the other one's chair. It's quickly done."

"And who says which two?" asked Queenie.

It turned out that this was important. If Gregory said it, then Queenie would have been ordered about in her own kitchen. If Queenie said it, it was the same as always. In the end they agreed as people do who have shared a barn for sixty years. First Gregory would call out an exchange, then Queenie, then Gregory again, then Queenie. And they would stop only when both had called equally often.

"Fair is fair," said Gregory.

"For once," said Queenie.

So they began. Gregory called one, and Queenie called one. It was not right yet. Gregory called one. "*Now* it's nearly right," said Oliver. Queenie had to call one too, and so it was wrong again. They tried being clever and they tried being quick. Once all four of them sat right, and Oliver already had his spoon in his mouth, but it had been Gregory's turn, and Queenie had one to come.

"Up!" said Queenie.

After the eleventh round the soup had a skin.

Can it be done at all, if one is only patient enough? Take four coins or four buttons and try it before you read on. Or take the game. It is called *Supper* first and *Fair is fair* after that.

::: {.play #party}
![](figs/play-still.svg)

**Four guests, four chairs.** Choose two guests, and they change places. A thread runs from each guest to the right chair. In *Supper* you only have to seat them all. In *Fair is fair* Gregory and Queenie call in turn, and both must have called equally often. In *Odd or even* you guess before the threads appear. On paper you need four buttons with numbers and a sheet with four squares.
:::

## The threads

Alice had given up calling out advice. She had found Queenie's basket of wool, and she drew a thread from each person to the right chair, right across the table, between the plates.

"You're only making it worse," said Oliver, who had a red thread across his nose.

"I'm counting where they cross," said Alice. "At the beginning it was three times. Now go on, please. One exchange."

Two crossings.

"One more."

Three. Then two, then five, then four. She wrote it all down on the edge of the newspaper, and then she looked at it for so long that Queenie took the pot off the stove.

"It's odd, even, odd, even," she said. "*Always.* If two neighbours change places, then just the one crossing between those two is new, or it's gone. All the others stay. And if two people change who sit far apart, that's the same as a whole row of neighbours changing, one after the other, and it always comes to an odd number of them."

"So?" said Gregory.

"So each exchange turns odd into even and even into odd. We began with three. After one from you and one from Queenie it's odd again. And after the next two as well. It'll be odd after a hundred rounds. But when everybody is sitting right, there's no crossing at all." She put the pencil down. "Nought is even. You can go on till breakfast. It *cannot* work."

It was very quiet. The goose at the window put its head on one side.

"She's right," said Queenie at last. "And whose idea was it?"

"Yours," said Gregory. "And mine."

![Figure 2. Three exchanges are enough to seat all four. Below stands the number of crossings.](figs/2-threads.svg)

## Two stools

"Three exchanges are enough," said Oliver. "I can see them. Two for Gregory and one for Queenie. There's only one missing for Queenie. If only there were something that she could exchange and it wouldn't make any difference!"

He looked round. Beside the stove stood two milking stools. They had come from the same tree, the same carpenter and the same day, and not even Queenie knew which was which.

"There," said Oliver.

He put them at the end of the table. Gregory called, Queenie called, Gregory called, and everybody sat where they belonged. Then Queenie got up, stood very straight, and said, "The left stool and the right stool."

Oliver changed them over. The kitchen looked exactly as it had before.

"Two each," said Queenie, and at last they ate.

"That was a trick," said Gregory with his mouth full.

"It was a law," said Alice slowly. "It was the *second* law. If two of them are the same, you can't tell odd from even any longer. Each way to sit is odd and even at the same time. That's why there's no land if two sides are the same!"

## Six ways through the barn

When the plates were empty, they put the barn on the table. Nine cards lay on the cloth in three rows, just as they had been measured, and nobody was allowed to move them.

"Each edge goes a bit to the east, a bit to the north and a bit up," said Alice. "By the first law we may take it apart. Then the barn is made of a lot of little boxes. We take one bit from each edge."

"Three times three times three," said Oliver. "Twenty-seven boxes!"

"But if two of the bits both go to the east, the box is flat. So each edge has to choose a different direction. It's a seating plan. Three edges, three directions, and no two on the same chair."

There are six ways to do that. For each one they multiplied the three numbers, and Alice looked for the crossings. If there was an even number, Gregory got a slip of paper with the product. If it was odd, Queenie got it.

Gregory had 24 and 2 and 4. Queenie had 4 and 8 and 6.

"Thirty," said Gregory.

"Eighteen," said Queenie. "And mine have to come off, I suppose. It's always mine." She did the sum on her fingers, once forwards and once backwards. Then she did something that nobody had expected. She laughed.

"Twelve," she said. "And nobody's pulled at anything!"

![Figure 3. The six ways through the barn. In each one there is one number from each row and one from each column. A dotted line joins two that stand the wrong way round.](figs/3-six.svg)

## The mathematical secret

A way to seat $n$ guests on $n$ chairs is called a **permutation**. Two guests who sit the wrong way round are an **inversion**, and that is one crossing of threads. If the number of inversions is even, the permutation has the sign $+1$. If it is odd, it has the sign $-1$. Each exchange of two guests turns the sign round, and so nobody can ever get from an odd seating to an even one with an even number of exchanges.

With this one can write down the determinant without any rope. For three rows it has six products:

$$\begin{vmatrix}a&b&c\\ d&e&f\\ g&h&i\end{vmatrix}=aei+bfg+cdh-ceg-bdi-afh$$

And for each size:

$$\det A=\sum_{\sigma}\operatorname{sgn}(\sigma)\,a_{1\sigma(1)}\,a_{2\sigma(2)}\cdots a_{n\sigma(n)}$$

The big $\Sigma$ says: go through all the seatings $\sigma$, multiply the numbers that they pick, and add everything up with the right sign. If you turn the table on its side, so that its rows become columns, the threads run from below to above, but they cross just as often. So the determinant stays the same.

For three rows there is an old picture to help you remember it. Follow the three slanted lines down to the right, then the three down to the left. **It works for three rows only.** With four rows there are $4!=24$ products, and the slanted lines would give you only eight of them.

| Rows | Ways to sit |
|---|---|
| 3 | 6 |
| 4 | 24 |
| 5 | 120 |
| 10 | 3,628,800 |
| 20 | 2,432,902,008,176,640,000 |

The last line is the machine from yesterday, with its 77 years. The formula shows what a determinant *is*. The rope is for calculating.

## Try it at home: the card that you cannot see

Lay five cards in a row, from 1 to 5. Turn your back. A friend exchanges two of the cards, any two, says "hop", and does it again as often as they like. You count the hops. Then your friend turns two cards face down, and you may look.

![Figure 4. After four hops the cards lie like this. Which one is the 2?](figs/4-cards.svg)

Two numbers are missing, 2 and 3, and there are only two ways to put them in. One has an even number of inversions and the other one has an odd number. Four hops are even. If the 2 lay on the left, the row would be 4, 5, 2, 1, 3 with seven inversions. That is odd, so it is the other way round. The 3 is on the left and the 2 is on the right.

Do it slowly the first time. After ten rounds you will be quick enough for a birthday.

## Puzzles

1. Is the row 4 3 2 1 odd or even? How many exchanges do you need at least to put it in order?
2. Six products belong to this table. How many of them are not nought, and what is the determinant? $\begin{pmatrix}1&0&2\\0&3&1\\2&1&0\end{pmatrix}$
3. Everybody moves up by one chair, and the one at the end walks round to the other end. With four guests that is 2 3 4 1. With five it is 2 3 4 5 1. Is moving up odd or even?

::: answers
**1.** Each pair stands the wrong way round, and that makes six inversions. So it is even. Two exchanges are enough, 4 with 1 and 3 with 2. **2.** Only two are not nought: $1\cdot1\cdot1$ with a minus and $2\cdot3\cdot2$ with a minus. The determinant is $-1-12=-13$. **3.** The 1 at the end has everybody in front of it. With four guests that is three inversions, odd. With five it is four, even. It depends on the number of guests, and hosts ought to know that.
:::

## Where the story is not quite true

A real host would have carried the cards round the table, and not the guests. That does not help, by the way. An exchange of two cards also turns odd into even. And threads that run across a real table between real plates do not cross neatly one at a time. If three meet in one point, you have to push one of them aside a little before you count. The soup was still good, even with the skin.

## On the landing

Oliver owed a month of washing-up. This evening he had paid for one day of it, and his fingers were still wrinkled.

"Gregory took Queenie's plate to the sink," said Alice. "Did you see it?"

"That was an exchange too," said Oliver. "Now it's her turn."

::: verse
| One exchange, and odd is even,
| one more change, and odd is here.
| But with stools that look the same
| all the differences disappear.
:::

Before they left, Gwen had come in with a page of the deed. *One barn, twelve loads.* Gregory had signed it, and Queenie had signed it, beside each other, without a word about who came first.

"So that's done," said Oliver.

"Not quite," said Alice. "Gwen says a number doesn't count before it has a stamp. And there's only one stamp." She turned round. High up, above the last roofs, stood the castle. One window was lit, and then another one beside it, and then the first one went dark, as if somebody were walking through all the rooms with a candle and looking for something.

## Two cards from the professor's drawer

*Everything on a card is true. Everything else is a tale.*

::: card
**Somebody was wrong · A thousand dollars for an odd exchange**

In 1880 America was mad about a flat box with fifteen numbered blocks and one gap. One had to push them into order. The inventor was Noyes Chapman, the postmaster of Canastota. Later the puzzle maker Sam Loyd said that it had been his idea, and that was not so. He wrote of a prize of 1,000 dollars for anybody who starts with only the 14 and the 15 the wrong way round and puts them right. Nobody, he wrote, had ever claimed it. The money was safe. Johnson had shown as early as 1879 that an odd exchange is impossible, and Story had shown that each even one can be done.

*Source: Edward Winter, "Samuel Loyd", chesshistory.com, with a letter of Jerry Slocum; Aaron Archer, "A Modern Treatment of the 15 Puzzle", 1999; MathWorld, "15 Puzzle".*
:::

::: card
**It really happened · All the seatings of eight bells**

In many English church towers people do not ring tunes. They ring permutations. Each bell strikes once, then all of them strike again in a new order, and a bell may move by one place only, because it is heavy and swings as it likes. If one rings each order just once, that is called an extent. One order takes about two seconds. So six bells with their 720 orders need less than half an hour. Eight bells have 40,320 orders. With one ringer for each bell that has been done once, in Loughborough in July 1963, and it took 17 hours and 58 minutes. Twelve bells would need about thirty years.

*Source: Burkard Polster and Marty Ross, "Ringing the changes", Plus Magazine; Loughborough Bellfoundry Trust, "James Barham: 300 years".*
:::

::: links
**Next tale:** 7.5, *The Castle in Small Pieces*, where behind each door there are more doors.

**Look back:** 3.2, *Two Machines That Would Not Change Places*. There it mattered which machine came first. Here it only matters how often somebody has changed.

**A postcard from the station S21** (The Masked Ball): *"Dear Alice, we have ten guests and ten masks, and tonight we want to try all the ways. Please tell them at home that it may get late. Edmund & Sons, Mask Branch."*

**A postcard from the station A3** (The Dance of Symmetries): *"Dear Oliver, half of our dances are even, and they keep among themselves. The odd ones cannot do that. Two odd dances are an even one. Edmund & Sons, Dance Branch."*

**In the Math3 Handbook:** A1, section 7.4, definition `def:permutation-sign`, lemma `lem:sign-exchange`, theorem `thm:det-formula` and proposition `prop:det-transpose`. The slanted lines in a table of four are the pitfall `pit:sarrus`.
:::
