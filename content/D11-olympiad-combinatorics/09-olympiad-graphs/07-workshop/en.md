---
title: The Soup That Had to Wait
form: 2
quote: "I have been nearly done since nine o'clock. So has the proof."
by: "The soup"
---

Magnus cooked that night, in one of the two pots that had been washed so well. The arcade was closed, the chairs stood on the tables, and the soup was pea soup. On the lid lay a slip of paper in the handwriting of Professor Abel: *One ladle for each thing that always works, and a reason why.*

"For each *what*?" asked Magnus, who had a bowl in each hand.

The professor sat on the ladle, to be safe. So string, coins and a pack of cards came on the table. What they did with them stands here. You can do it too, and your soup need not wait.

## The laboratory

### First experiment: the longest game

You need paper, a red pen, a blue pen and two people. Draw six dots, as the corners of a large hexagon. Red and Blue take turns, and Red begins. Each draws one line in his own colour between two dots that are not joined yet. Whoever has to close a triangle with three sides in his own colour and three dots at its corners loses. Nobody may pass.

Play three rounds like this. There are only 15 lines, and if they are all drawn, there is a triangle of one colour, as tale 9.6 has shown. So each game has a loser.

Now change sides and help each other. Both of you want the game to last as long as possible. How many lines can you draw before somebody must lose? Write down your longest game, and look at it before you start the next one. A hint for the fourth try: what if two dots do everything alike?

![Figure 1. A game after eight lines. It is Red's turn, and nobody has lost yet.](figs/01-en.svg)

With full boards one can do something else. On the next picture all 15 strings hang. *How many triangles have one colour?* Guess first. Then count without looking for triangles: red times blue at each nail, add up, take half, and take this from 20. If you read this on a screen, change the strings and try for a board with exactly two. Then try for nineteen.

::: {.play #fifteen-strings}
![Figure 2. Fifteen strings on six nails. Red is a full line, blue a dashed one.](figs/02-en.svg)

On paper: write at each nail how many red strings it has, and multiply by the number of blue ones. Draw the board again with one string in the other colour. Only two nails have changed, so the new sum is quickly found. Which numbers can come out at all? The answers stand at the end of this page.
:::

### Second experiment: even company

You need paper, a pencil and as many coins as guests. Draw some dots for the guests and a line between each two who know each other. There are two tables. At the table everybody talks in pairs, so each guest should know an *even* number of people at his own table. Zero is even too: then he eats in peace.

A coin on each dot says who sits where. Heads is the first table, tails the second. Turn coins until it is right for everybody. With five guests one finds it after a while. Does it always work, whoever knows whom? Before you read on, try to draw a net in which it does not.

![Figure 3. Five guests. Left all sit at one table, and the numbers say how many people each one knows there. Right two tables where everybody knows an even number.](figs/03-en.svg)

It always works, and there is a recipe. It is strange, because it makes the guests forget each other for a while.

1. Does everybody know an even number of people? Then all sit at one table, and it is done.
2. If not, choose somebody who knows an odd number, and send him out of the door. Then look at each two of those whom he knows, and turn their line over: if there is one, rub it out, and if there is none, draw one.
3. Now there is one guest less. Do the same with the smaller net, until step 1 is reached.
4. Then all come back, the last one first. Each gets his old lines again, and those whom he knows get theirs back. He knows an odd number of people, so at one table there is an even number of them. There he sits down.

For the net of Figure 3 it looks like this:

| Goes out | He knows | This is turned over | When he comes back, he sits |
|:-:|---|---|---|
| B | A, C, D | A and C: new, A and D: new, C and D: gone | with C and D, as he knows two there |
| C | A | nothing | not with A |
| A | D | nothing | not with D |
| D | E | nothing | not with E |

Only E is left, and he sits at the first table. Read the last column from below: D goes to the second table, A to the first, C to the second and B to the second.

Why does it stay right for the others when B comes back? First look at C and D. While B was outside, they sat at the second table and had no line to each other. Each of them knew 0 people there. Now their line comes back, and B himself comes too. These are two more for each of them, and 2 is even again.

![Figure 4. Left B is still outside, and everybody knows 0 people at his own table. Right B is back. The thick orange lines are new, and C and D now know 2 people there.](figs/04-en.svg)

With more people it goes the same way. Say B knows four people at the table where he sits down. Each of these four has a line turned over to each of the three others, and B is one more. These are $3+1=4$ changes, and each makes his number larger or smaller by one. After an even number of such changes an even number is even again. It works for each even number in the place of 4.

At the other table B knows an odd number of people, say three. Each of these three has a line turned over to the two others. These are 2 changes, and B does not sit there. So their numbers stay even too. And for somebody whom B does not know, nothing changes at all.

### Third experiment: a trick with fifty-two cards

You need a whole pack, a friend as helper, and somebody who wonders. He draws five cards. The helper hides one and lays the other four in a row, face up. You come in and name the hidden one.

The helper does two things. The ace is always the lowest card here, and the king the highest.

- **Two of one suit.** There are four suits and five cards, so two have the same suit. Think of its thirteen cards on a round clock: ace, 2, 3, up to 10, jack, queen, king, and then the ace again. Walk only forward, as the hand of a clock does. From one of the two cards to the other it is then at most 6 steps. The one where the steps begin is laid down first. The one where they end is hidden.
- **The steps.** The other three cards say how many steps it is. Call them low, middle and high. Of two cards with equal numbers the order of the suits decides: clubs, diamonds, hearts, spades. There are six orders, one for each number.

So the first card says the suit and the start, and the three others say how far to go.

| Steps | Order of the three cards |
|:-:|---|
| 1 | low, middle, high |
| 2 | low, high, middle |
| 3 | middle, low, high |
| 4 | middle, high, low |
| 5 | high, low, middle |
| 6 | high, middle, low |

Somebody draws ♣4, ♣J, ♦7, ♠Q and ♥2. Clubs are there twice. From the 4 to the jack it would be 7 steps, but from the jack over king and ace to the 4 it is only 6. So the jack lies first and the 4 is hidden. For 6 steps the order is high, middle, low: ♠Q, ♦7, ♥2.

![Figure 5. The thirteen clubs on a clock. From the jack it is six steps to the hidden 4, and the three other cards say six.](figs/05-en.svg)

Practise the six orders for ten minutes. It is easier if you begin with open cards, and the helper says the steps aloud. In tale 9.5 the choice of the hidden card was a message. Here it is one again. The order of three cards can only say a number up to 6. That is enough for a clock with 13 cards, because the helper may choose which of the two he hides.

## Puzzles

1. Seven guests come in, and some of them shake hands, each two at most once. Six of them say how many hands they shook: 1, 2, 3, 4, 5 and 6. How many did the seventh shake?
2. Look again at the board of results in tale 9.2. Magnus had three wins, the baker, the gardener and the tailor had two each, and the sailor one. In how many groups of three did each one win once? (In all other groups one of the three has beaten both others.)
3. On eleven islands there are ferries, each between two islands and in both directions. From each island one can go directly to at least five others. Show that one can get from any island to any other with at most one change. Is it still true with four instead of five?
4. Draw six dots and all 15 lines between them without drawing a line twice. How often must you lift the pen at least?
5. Shuffle a pack of 52 cards and deal it into 13 heaps of four, all face up. Can you always take one card from each heap so that you hold an ace, a 2, a 3 and so on up to a king? Try it, and then find the reason in tale 9.5.
6. You come in and see this row: ♥9, ♠2, ♦K, ♣5. Which card is hidden?
7. Nine nails are joined by all their 36 strings, red and blue. Somebody takes three strings away. Show that there is still a triangle of one colour. What if he takes away four?

::: {.answers}
**Answers.**

1. Three. The one with 6 shook everybody's hand, so the one with 1 has only this one. The one with 5 shook all hands but that of the one with 1. So the one with 2 has no more either. The one with 4 shook hands with 6, 5, 3 and the seventh guest. Then the one with 3 is full too. The seventh shook hands with 6, 5 and 4.
2. In four. There are 10 groups of three. In a group without a circle one person has beaten both others. Somebody with 3 wins is such a person in 3 groups, somebody with 2 wins in one, and somebody with 1 win in none. This makes $3+1+1+1+0=6$, and $10-6=4$.
3. Take two islands without a direct ferry. Each has at least five others, and there are only nine other islands. As $5+5=10$, there is an island that both have, and there one changes. With four it can go wrong: five islands with all their ferries on one side, six with all theirs on the other, and nothing in between.
4. Twice, because it takes three strokes. At each dot there are 5 lines, an odd number. In one stroke lines come in pairs at each dot, except where the stroke begins and ends. So at least one stroke begins or ends at each of the six dots, and that takes three strokes at least. Three are enough: 1, 2, 3, 1, 4, 2, 5, 1, 6, 2, then 3, 4, 5, 3, 6, 4, and then 5, 6. Between three strokes one lifts the pen two times.
5. Yes, always. Posts on the left are the heaps, posts on the right the thirteen values. There is a rope for each card, so four ropes at each post, and some of them can run side by side. Any group of heaps, say five, has 20 cards, and each value takes at most four of them. So there are at least five values. This is the count of tale 9.5, and so each heap gets a value of its own.
6. The first card is the ♥9. The three others are low, high, middle, and that says 2 steps. So it is the jack of hearts.
7. For each missing string take one of its two nails off the wall. At least six nails are left, with all strings between them, and there is a triangle as in tale 9.6. With four missing strings this does not work, and it can go wrong. Hang the loop of five nails in red and the star in blue. Then put up four more nails, as doubles of the nails 1 to 4. A double does what its nail does: nail 1 has red strings to 2 and 5 and blue ones to 3 and 4, and so has its double. Only the string between a nail and its own double is missing. That is nine nails and 32 strings without a triangle of one colour.

*The longest game.* It has 14 lines. Take the loop of five dots in red and the star in blue, and let the sixth dot be a double of dot 1: red to 2 and 5, blue to 3 and 4. That is seven red and seven blue lines. Only the line from 1 to 6 is missing, and Red has to draw it. More is not possible, as 15 lines always contain a triangle.

*The fifteen strings.* At the nails 1 to 6 there are 3, 2, 2, 4, 2 and 1 red strings. This gives $6+6+6+4+6+4=32$ mixed corners, so 16 mixed triangles and 4 of one colour: 1, 2, 4 and 3, 4, 5 in red, 2, 3, 6 and 2, 5, 6 in blue. A computer has gone through all 32,768 boards. What can come out is each number from 2 to 13, and also 16 and 20. Nineteen cannot, as then only two corners would be mixed on the whole board, and each nail has 0, 4 or 6.
:::

## The notebook of the chapter

Towards eleven Alice wrote the chapter on the back of the professor's slip, and Oliver read the headings aloud to the soup.

| Tale | The question | What one writes down | What becomes of it | Take care |
|---|---|---|---|---|
| The knights | How do they change places? | Squares as posts, jumps as strings | One loop, and the order on it stays | A large board gives no simple net |
| The cup | Who has an answer for everybody? | An arrow for each fight | One with the most wins | There can be several |
| The tenth rope | How many ropes without a triangle? | The ropes at both ends of one rope | At most 9 for six posts | With 9 or fewer the count says nothing |
| The numbers | Does each post get good ones? | A number for each step of a walk | Two that follow each other | A post with one rope, and loose pieces |
| The hidden card | Is there a plan? | Hands left, pairs right | Equal ropes give each hand a partner | The rule must still be found |
| The two colours | How many triangles at least? | Red times blue at each nail | 20 minus 18 is 2 | Only for two colours |

Above it she put one line for all six: who or what are the posts, and when are two of them joined?

::: {.verse}
**The Story on the Hook**

| Take off the story like a hat
|     And hang it by the door.
| Some posts, some ropes, and that is that:
|     One often needs no more.
|
| Then count the ends, or take a walk,
|     Or pair them two by two.
| The soup won't mind how long we talk,
|     But hungry people do.
:::

Six things had been shown, and so there were six ladles. The soup had gone cold over the last one and had to be warmed up again. Euclid had been eating fish for an hour, without giving a reason.

## The next door

There was a knock, and Hadrisk came in with a plate of his own. He is the keeper of the wall in the old shooting gallery, where nobody shoots any more. While his soup was getting cool, he looked at the cork board with its six nails and its many strings.

Alice took down the blue strings of Figure 2, so that only the seven red ones were left. Then she pulled out nail 6 and put it into the middle. It was still the same net, she said, as the nails may stand anywhere. Hadrisk shook his head. On his wall, he said, no nail moves by a hair. He took one single string, laid it round all six nails and pulled it tight. Five nails held it. Nail 6 stood inside, and the string did not touch it at all.

![Figure 6. Left the seven red strings of Figure 2, with nail 6 moved into the middle: only the strings count. Right the same six places with one string pulled tight around them.](figs/06-en.svg)

The posts could stand anywhere, and only the ropes counted. What changes when the place of each nail counts too?
