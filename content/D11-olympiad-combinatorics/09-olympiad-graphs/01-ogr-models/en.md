---
title: Four Knights in a Small Box
form: 2
quote: "Every square that I want has somebody on it. I find this rude."
by: "A white knight, upper left corner"
---

The box was no larger than a slice of bread, and the man who bent over it was one of the two strongest men of Red Roof Village. Magnus had come to the arcade for the season, to wrestle in the ring. Nobody wrestles in the morning. So he sat in the ring and tried to help four wooden knights.

The arcade stands on a pier at the last island of the Archipelago. It has twelve halls full of problems, and anybody may try them for nothing. Each try is pinned to the wall, also the bad ones. This box had a wall of its own. On its lid one could read: *Four knights live in a small box. The white ones want to move down, and the black ones want to move up.*

When Magnus took hold of one knight, he always had two of them in his hand. So he drew the nine squares with chalk on the floor of the ring, and fetched four large knights from the garden chess. These are the rules:

- Two white knights stand in the upper corners and two black ones in the lower corners.
- A knight jumps as in chess: two squares straight on and then one to the side. He flies over everything that stands between.
- He may land only on an empty square. Nobody is captured. The colours need not take turns, and any knight may jump next.
- At the end the white ones stand in the two lower corners and the black ones in the two upper corners. It does not matter which of two knights of one colour takes which corner.

How many jumps does one need at least?

![Figure 1. The start and the goal. The numbers are the names of the squares. The arrows show the two jumps from square 1.](figs/01-en.svg)

Here one can put the tale away for ten minutes and try it with two light coins and two dark ones. Count every jump.

## Eight jumps and a crowd

Two children had come to watch. Oliver, who bets on everything, looked at a single knight first, and he saw something true. From square 1 a knight comes to square 7, the corner below, in two jumps: 1, 6, 7. One jump does not do it. There are four knights, and four times two is eight. So he bet the washing-up on eight.

The white knight jumped from 1 to 6. The black one on 7 wanted to go up to 1, and the short way for him leads over 6 as well. But 6 was taken. So he stepped aside to 2, and the white knight went on to 7. That made three jumps, and one knight was at home.

Now the black one sat on 2. From there a knight can go to 7 or to 9 and nowhere else. On 7 stood the white knight, and he was not to move again, as he was at home. So the black one from 9 went on to 4, and the one from 2 came to 9. After five jumps he stood in a lower corner again. Oliver tried many things, but as long as the white knight kept his corner, the others never came right. In the end he had to leave it. When all four stood where they should, Alice, the other child, had counted 24 jumps.

On the wall hung the numbers of the others: 20, 18, 16, 22, 16, 18. Under one of the sixteens somebody had written: *14 must be possible. I was only tired.* A wall cannot answer him. A thousand tries that failed say nothing about the next one. To be sure of 16 one needs a reason that holds for every way to jump, also for the ways that nobody has thought of.

## Nine cards and eight strings

What does a knight on square 1 have to know? He can go to 6 and to 8. Where these squares lie makes no difference to him.

Alice put a card with its number on each square. Magnus had string in his pocket. Wherever a knight can jump from one square to another, they tied a string from card to card.

| Card | Strings go to | Card | Strings go to |
|:-:|:-:|:-:|:-:|
| 1 | 6 and 8 | 6 | 1 and 7 |
| 2 | 7 and 9 | 7 | 2 and 6 |
| 3 | 4 and 8 | 8 | 1 and 3 |
| 4 | 3 and 9 | 9 | 2 and 4 |

These are sixteen ends, so there are eight strings. Card 5 has none, because no jump leads into the middle. The cat of the arcade, a black one named Euclid, had already lain down on it, and nobody had to ask him to move.

On the floor the strings lay crosswise like a star. Then Alice and Magnus lifted the cards and pulled. The star came open, and they held one single loop: 1, 6, 7, 2, 9, 4, 3, 8 and back to 1.

![Figure 2. Left the floor with the strings, right the same eight strings pulled open. Each string joins the same two cards as before.](figs/02-en.svg)

They had thrown away the rows, the columns and the form of a jump. They had kept one thing: from which square one can jump to which. The puzzle asks for nothing else. Two cards that are joined by a string are called **neighbours** here, also if they lay far apart on the floor.

A drawing of this kind is called a **graph**. It has points, and some pairs of points are joined. Beside a wrestling ring one calls the points **posts** and the lines **ropes**, and this chapter does so too. So a card is a post here, and a string is a rope. The number of ropes at a post is its **degree**. Eight cards have the degree 2, and card 5 has the degree 0. Where one draws a post does not count, and two ropes may cross. So one may pull the drawing into any form that is good to look at.

::: {.verse}
**What the String Keeps**

| You threw away the squares, the rows,
|     The corners and the floor.
| You kept the string that says who goes
|     To whom, and nothing more.
|
| So pull me long or pull me wide,
|     Or wind me round a tree:
| The knot I have on either side
|     Is all there is to me.
:::

## Nobody overtakes

On the loop a jump is a step to one of the two neighbours. Only one knight moves at a time, and only to an empty card. To get past the next knight, he would have to land on that knight's card, and this is forbidden. So nobody overtakes, and the order of the four knights round the loop stays the same, however long they jump.

Call the knights A, B, C and D in the order of the loop. A is white and starts on 1. B is black, on 7. C is black, on 9. D is white, on 3. At the end the four stand in the four corners again, and in the same order. So the corner of A tells us all of them, and only four cases are possible:

| A (white) | B (black) | C (black) | D (white) | What is wrong |
|:-:|:-:|:-:|:-:|---|
| 1 | 7 | 9 | 3 | this is the start, all four are wrong |
| 7 | 9 | 3 | 1 | B is black and below, D is white and above |
| 9 | 3 | 1 | 7 | nothing |
| 3 | 1 | 7 | 9 | A is white and above, C is black and below |

![Figure 3. The four knights on the loop at the start. From each corner it is four strings to the opposite corner, in both directions.](figs/03-en.svg)

The second row is Oliver's plan: A is at home on 7, and so B and D are in the wrong corners. Only the third row is good. There each knight stands in the corner opposite to his own. On the loop this is four strings away, whichever way round he goes. So each knight needs at least 4 jumps, and together they need at least $4\cdot4=16$. We have used only the rules, and so this holds for every way to jump.

That is half of the answer: nobody can do better than 16. The other half must show 16 jumps that work. Let all four go round in the same direction. In one round A, B, C and D jump one after the other, each to the next card of the loop.

| | A | B | C | D | Jumps so far |
|---|:-:|:-:|:-:|:-:|:-:|
| Start | 1 | 7 | 9 | 3 | 0 |
| Round 1 | 6 | 2 | 4 | 8 | 4 |
| Round 2 | 7 | 9 | 3 | 1 | 8 |
| Round 3 | 2 | 4 | 8 | 6 | 12 |
| Round 4 | 9 | 3 | 1 | 7 | 16 |

Before each round there is an empty card between any two knights, so nobody has to wait.

![Figure 4. The four rounds on the floor and on the loop. After round 2 all stand in corners, but two of them in the wrong ones.](figs/04-en.svg)

Oliver wrote *16, and nobody was tired* on a note, pinned it over the others, and asked where the sink was.

## Who is a post, and who is a rope?

Magnus had a worry of his own. For a summer show he had promised nine wrestlers that each of them would fight against exactly three of the others. He had been making plans for a week.

Let the wrestlers be posts, and a fight a rope between two of them. If one adds the degrees of all posts, one counts each rope twice, once at each end. So this sum is twice the number of ropes, and it is even. Nine wrestlers with three fights each give 27. That is odd, so there is no such plan, and Magnus could stop looking for it.

With four fights each the sum is 36. An even sum does not yet show that a plan exists, but Figure 5 shows one.

People can also be the ropes. The arcade has five crews: for the lamps, the soup, the ropes, the tickets and the bell. Any two crews have exactly one person in common, and each person is in exactly two crews. How many people are they? Alice took the crews as posts. The one person whom two crews share is the rope between them. A person is in two crews only, so he is one rope only, and two different ropes are two different people. Each of the five posts has a rope to the four others. This makes $\frac{5\cdot4}2=10$ ropes, so there are ten people.

![Figure 5. Left: nine in a circle, and each fights the two on his left and the two on his right. Right: five crews as posts. Each of the ten ropes is a person.](figs/05-en.svg)

## When to take the string out

If a problem says again and again "from here one can go there" or "these two know each other", think of posts and ropes. Decide what a post is and when two posts are joined. Throw away only what the question does not ask for. If the lid had asked how many centimetres the knights fly, the loop could not have told it.

And sometimes the string does not help. A whole chessboard gives a net with 168 strings, and at some squares eight of them meet. One can tie them all, but this net does not fall open into a loop, and a question about it is as hard as before.

## The road so far

![Figure 6. From the box to the number 16.](figs/06-en.svg)

::: {.verse}
**Four on a Loop**

| No knight can overtake the next,
|     However high he leaps.
| The loop is calm, the knights are vexed,
|     The cat on Five just sleeps.
|
| Four steps for you, four steps for me,
|     For everyone the same.
| Sixteen it is, and it must be,
|     Whichever knight you blame.
:::

Towards evening the chalk was wiped off for the wrestlers. Only the middle square stayed, with the cat on it.

Then the results went up on a large board. Any two wrestlers had fought once, so there is a rope between any two names. But at one end of it is the winner, and at the other the loser. What can one read from ropes that have a direction? And who is the best, if everybody has lost at least once?

## The mathematical secret

> **Graph:** a set of points, called vertices, and a set of pairs of them, called edges. Two vertices of an edge are neighbours. The degree of a vertex is the number of its edges.
>
> **The same graph:** a drawing may be moved and bent. As long as each edge joins the same two vertices, it is the same graph.
>
> **Sum of the degrees:** in each graph it is twice the number of edges. So it is even.
>
> **The four knights:** the edges are the jumps. Without square 5 the graph is one closed loop of eight vertices, called a cycle. Nobody can overtake on it, each knight needs at least 4 jumps, and four rounds reach $4\cdot4=16$.

In the tale a vertex is a card or a post, and an edge is a string or a rope. "At least 16" has two halves: a reason why fewer are not enough, and sixteen jumps that one can show.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Posts and ropes | Cards with strings on the floor | Keep only who is joined to whom |
| Pull the drawing open | The star becomes a loop | See an order that was hidden |
| Nobody overtakes | Four knights on one loop | Show that there is no shorter way |
| Bound and example | Four steps each, four rounds | Prove "at least 16" completely |
| Two ends of each rope | Nine wrestlers and 27 ends | Show that a plan cannot exist |
| People as ropes | Five crews | Choose the posts so that one can count |

## Think about it

1. Put the white knights on 1 and 9 and the black ones on 7 and 3. They want to change places as before. Is Oliver's number right now?
2. Euclid gets up and lies down on square 6, and nobody may land on him. Can the four knights of the tale still change places?
3. Six people meet. Can it be that they have 0, 1, 2, 3, 4 and 5 friends in this group?

::: {.answers}
**Answers.** 1. Yes. On the loop the colours now alternate, and it is enough if each knight goes to the next corner, two strings away. Each needs at least 2 jumps, and two rounds do it, so the number is 8. 2. No. Without card 6 the loop is an open line: 7, 2, 9, 4, 3, 8, 1. The order on a line never changes, and there are only four corners for four knights. So each corner gets back the knight that it had. 3. No. The one with 5 friends knows all the others, also the one with 0 friends. So 0 and 5 do not both appear. Five different numbers are left for six people, and two of them have the same number.
:::

## History notes

**Buttons and string.** In 1917 the English puzzle maker Henry Dudeney drew eight toadstools with lines between them, and on four of them sat frogs. The white frogs and the black frogs were to change places. In the solution he said that this was an old puzzle with four knights by Guarini, from the year 1512. He wanted to show his own method with it. One thinks of the toadstools as buttons and of the lines as strings, and then one disentangles the strings. After that, he wrote, every little difficulty has disappeared. His smallest number is sixteen too, if each move is counted by itself.

*Source: H. E. Dudeney, "Amusements in Mathematics", 1917, puzzle 341, Project Gutenberg.*
