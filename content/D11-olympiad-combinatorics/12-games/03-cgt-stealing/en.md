---
title: The Bitter Corner
form: 2
quote: "I have eaten eleven pieces and lost. I should like to lose again tomorrow."
by: "Visitors' book of the round room"
---

There is one difficulty with playing on a bar of chocolate. Everybody would like to win, and everybody would like to eat a lot, and these two wishes do not get on with each other. The champion knew this. They had tied a white napkin over the white suit and laid out a knife and a fork. Alice, Oliver and Professor Abel sat on the other side of the bar.

It had three rows and four columns. The piece in the lower left corner was filled with bitter almond, and nobody in the arcade had ever asked for a second one. We call a piece by its row and its column, and count rows from below and columns from the left. So the bitter piece is row 1, column 1.

| The question | The rule |
|---|---|
| What is a move? | You choose a piece that is still there. You eat it, and with it all the pieces that lie above it, to the right of it, or both. |
| May one pass? | No. |
| Who loses? | The person who eats the bitter piece. |
| Who begins? | The guest. |

![Figure 1. The bar, and one move as an example. The sign 2, 4 means row 2, column 4. Whoever chooses this piece eats two pieces.](figs/01-en.svg)

You can play this on squared paper. Draw three rows of four squares, put a cross into the corner, and instead of eating you shade the squares. Play twice before you read on. Is there a good first bite?

## Oliver eats six pieces

The game has no pebbles in a row, and after half a turn the bar doesn't look the same. But Oliver had something better than luck. He had played it at breakfast with a small square bar of three rows and three columns. There he had found a plan.

On the square bar you begin with row 2, column 2. Then only the bottom row and the left column are left. They look like two arms of the same length, and at the corner between them sits the bitter piece. If the other person now bites some pieces off one arm, you bite just as many off the other. In the end only the bitter piece is left, and you are not the one in front of it. As with the coins, each move has a partner, and here it lies on the other arm.

So Oliver chose row 2, column 2 again. This time he ate six pieces at once. But the bar is wider than it is high. Two arms were left, one with three good pieces and one with two. The champion took a fork and removed the last piece of the longer arm. Now the arms were equal, it was Oliver's turn, and from then on the champion did the copying.

![Figure 2. The same bite on two bars. On the square bar the arms are equal. On this bar they are not, and the next person makes them equal.](figs/02-en.svg)

Oliver ate the bitter piece as well. He had nine pieces in all, and had lost.

## The smallest bite

Now Alice thought about it. She could not see a plan that would suit this bar. So she asked a smaller question. Leave aside how one wins. Who is it that can win?

By the strip from the first evening (12.1) each position is good or bad. The game has no luck and no draw, and with each bite the bar gets smaller, so it must end. Either the first person can force a win, or the second can. Which of them?

Look at the smallest bite of all. It is the corner opposite the bitter piece, row 3, column 4, and it takes only this one piece. Alice imagined that she had bitten it off. Then there are two cases.

In the first case the small bite wins. The champion sits in front of a bad position, and there is nothing more to show.

In the second case the small bite loses. Then the champion has an answer that wins. We don't know which bite it is, so call it the winning answer. Here Alice put down her pencil. Every bite takes away all that lies above and to the right, and so every bite takes away the corner piece at the top right. After her small bite and the winning answer, the bar looks exactly as it would look if somebody had made that second bite at once.

![Figure 3. Above: first the small bite, then the winning answer. Below: the same second bite, made at once. The same pieces are left. Alice doesn't know where the winning answer lies, and the place in the picture is one example.](figs/03-en.svg)

But Alice is the first to move. She could have made that bite herself, in her first move! Then the champion would sit in front of the same rest, and the rest is a bad position.

So there is a winning first bite in both cases. It is the small one, or it is the one that the champion would have used against it. Books call this **strategy stealing**. But nothing is missing afterwards, so let us say that she *borrows* the answer.

::: {.verse}
**The Borrowed Answer**

| I take the corner piece, just one.
| If that is right, my game is won.
| If it is wrong, you have a bite
| That answers mine and sets you right.
| Your bite takes all that mine would take:
| It is the first that I should make.
| Which bite it is I cannot say,
| But I can win it either way.
:::

Nowhere did she use the three rows and the four columns. The reason holds for a bar of any size, if only it has more than one piece.

"Splendid," said the champion. "And where do you bite?"

It became quiet round the table. Alice looked at her proof from all sides, and there was no bite in it. She knew for certain that one of the twelve pieces was the right one, and no more than that. It is as if somebody had proved to you that your key is in the house, and you are still standing in the hall without it.

## Which bite is it?

A proof that something exists and a recipe for finding it are two things, and Alice had only the first. For the recipe we know one way from before: begin at the end, and mark the positions.

For this bar it can be done. A bite cuts the chosen row and all rows above it at the same column. So no row is ever longer than the one below it, and three numbers describe what is left. The rows 4, 2, 2, for example, are four pieces below and two in each of the other rows. There are 34 such shapes with the bitter piece. Alice, Oliver and the professor began with the bitter piece alone, which is bad for the one who has to move, and worked upwards, as with the strip. It took until the evening. Seven of the 34 shapes are bad.

![Figure 4. The seven bad shapes of this bar. Here the numbers are not a place: they are the lengths of the rows, from below to above.](figs/04-en.svg)

From the whole bar one can reach only one of the seven, and it is the shape with the rows 4, 2, 2. So among all twelve there is a single winning bite. It is **row 2, column 3**, and it takes four pieces.

It isn't the middle, and it makes no equal arms. And yet the next day Alice had an answer to each bite of the champion.

![Figure 5. After Alice's first bite. On each piece stands her answer, if the champion chooses this piece: first the row, then the column.](figs/05-en.svg)

In the end only the bitter piece was left. The champion cut it into four parts with the knife and ate them one after the other, and said that it was quite interesting.

Now the two cases can be checked too. On this bar the smallest bite loses. Going through the shapes shows that only one answer beats it, and this is row 2, column 3, the very bite with which Alice began.

What about other bars? Here are some that somebody has gone through in the same way.

| Bar | The only winning first bite |
|---|---|
| 3 rows, 3 columns | row 2, column 2 |
| 3 rows, 4 columns | row 2, column 3 |
| 3 rows, 5 columns | row 3, column 4 |
| 3 rows, 6 columns | row 2, column 4 |
| 3 rows, 7 columns | row 3, column 5 |

For square bars there is a rule, as Oliver had found, and for bars with one or two rows as well. But for all rectangles together nobody knows one. On a large bar the first person can win, and it may be that nobody in the world can say how.

## When can one borrow?

How does one recognise a game of this kind? Look for a small first move that is contained in every other move, as the corner piece is in every bite. Then a good answer of the other person could have been your own beginning.

If this is missing, the reason breaks. Take the pile of pebbles from which one takes one, three or four, and let it have two pebbles. The smallest move is to take one. The other person answers by taking one, and wins. Could you have borrowed this answer? The two moves together take two pebbles, and two is not a move. So nothing can be borrowed, and indeed a pile of two is bad for the one who begins.

![Figure 6. Two pebbles. The small move and its answer together would take two at once, and this move doesn't exist.](figs/06-en.svg)

There is a second kind of game where one can borrow, and you know it. In noughts and crosses an extra cross never does harm to the one who draws crosses. Suppose the second person had a plan that always wins. Then the first person could put a cross anywhere, pretend to be the second, and use this plan. If the plan one day asks for the square with the extra cross, the cross is already there, and the first person puts a new one anywhere. Both would win, and that can't be. So the second person has no such plan. But this game may end in a draw, and so we may not conclude that the first person wins. In fact both can hold the draw. Somebody has gone through all 5,478 positions for that.

## The road so far

![Figure 7. From the two arms to the borrowed answer, and to the one bite.](figs/07-en.svg)

For the pebbles there was a strip, and for the coins there was a plan. For the chocolate there was at first only a proof that the first person can win. The bite itself came from going through all the shapes.

When the bar was gone, the champion folded the napkin and put three heaps of pebbles on the table, one with three, one with four and one with five. This time one may take as many as one likes, but only from one heap. With two equal heaps Oliver would know what to do, for each has a partner. But what is the partner of a heap if there are three?

## The mathematical secret

> **The bar of chocolate.** One chooses a piece and eats it with all pieces above it and to the right of it. Who eats the bitter piece in the lower left corner loses. On every bar with more than one piece, the person who begins can win.
>
> **Strategy stealing.** Make the smallest first move in your head. If it wins, all is well. If it loses, the other person has a winning answer. If this answer, made at once, leads to the same position, then it was a possible first move, and it wins. So in both cases there is a winning first move.
>
> **What the proof doesn't say.** It shows that a winning move exists. It doesn't say which one. For the bar with 3 rows and 4 columns, going through all shapes shows that only row 2, column 3 wins.

Think of this method if the game has one small first move that is contained in each of the others, or if an extra move can never hurt. In a game with draws, the second form of the reason shows only that the second person has no plan that always wins.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Equal arms | The square bar after the bite in row 2, column 2 | Copy on square bars |
| The smallest bite | The corner that every other bite takes too | The beginning of the proof |
| Borrowed answer | Two ways to the same rest | Show that the first person can win |
| It exists | The key is somewhere in the house | Know what a proof has not said |
| A recipe | The seven bad shapes | Find the bite by going through all cases |
| When it breaks | Two pebbles, and no move takes two | Test whether one can borrow |

## Think about it

1. A bar has one row and five columns, and the left piece is bitter. With which bite do you win?
2. A bar has two rows and five columns. Show that you win if, after each of your bites, the bottom row has exactly one piece more than the upper row. What is your first bite?
3. Why does Alice's reason say nothing about a bar with a single piece?

::: {.answers}
**Answers.** 1. Column 2. You eat all the good pieces, and only the bitter one is left. 2. Your first bite is row 2, column 5, so the rows have five and four pieces. If the other person shortens the upper row to some length, you shorten the bottom row to one piece more. If the other person shortens the bottom row, they can leave it at most as long as the upper row was, and the upper row is cut to the same length. Then the two rows are equal, and you take one piece from the upper row. If nothing but the bitter piece is left, it is the other person's turn. 3. The corner opposite the bitter piece is then the bitter piece itself. The smallest bite already loses the game, and there is no answer to borrow.
:::

## History notes

**The game that got a name from a journalist.** In 1952 Fred Schuh described a game with the divisors of a number. Later David Gale thought of the bar of chocolate, which is the same game for some of these numbers, and published it in 1974. The name Chomp comes from Martin Gardner, who wrote about it in Scientific American in January 1973. For bars with three rows and up to 130,000 columns the winning first bite has been found by computer, and each time there is only one. It isn't always so. A bar with 8 rows and 10 columns has more than one, and nobody knows a smaller bar of this kind.

*Source: Andries E. Brouwer, "The game of Chomp", Eindhoven University of Technology.*

**A game in the common room.** In September 1948 John Nash came to Princeton as a student. John Milnor, who studied there with him, remembered later how many games were played in the common room. One of them they called "Nash", in honour of the person who had thought it out. It was almost the same as the game Hex, in which two people each try to join their two sides of a board with a chain of pieces. Piet Hein had invented it in Denmark before. Nash showed that in Hex the first person can always win, and he did it with a borrowed answer: an extra piece never hurts its owner, and the game can't end in a draw. The proof doesn't say where to put the first piece.

*Source: J. J. O'Connor and E. F. Robertson, "John Forbes Nash", MacTutor History of Mathematics Archive; "Hex", notes of the course SP.268, Massachusetts Institute of Technology, 2011.*
