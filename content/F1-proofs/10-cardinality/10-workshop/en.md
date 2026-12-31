---
title: The Workshop in the Dining Car
form: 2
quote: "Not on my tables, please. The soup follows the beat."
by: "The cook of the dining car, to a guest with two sticks"
---

The train had left the valley, and in the dining car there was nothing to do until lunch. On the table lay six cards face down, three clean slips of paper, a paper napkin with squares, and a bowl of dried peas that the cook did not need before noon. The drummer had time, Euclid had the seat at the window, and whoever comes past may sit down with them and try the things out.

## The laboratory

### 1. Six cards face down

The drummer has thought of six patterns. A pattern has no end, so each card shows only its first six beats, a strike or a rest for each of the beats 0 to 5. All the cards are covered. You may uncover single beats, one at a time. Then you make a pattern of your own that is on none of the cards.

::: {.play #missing-drum}
![](figs/01-en.svg)

**How few beats must you uncover to be sure that your pattern is on none of the cards?** Say a number aloud. Then uncover beats, set your own six beats in the lowest row, and turn up all cards.

On paper it goes like this. A friend writes six rows of six signs, each a 1 for a strike or a 0 for a rest, and covers each sign with a coin. You take away as few coins as you can, write down your own row, and then all the coins are taken away. Play three times, for once can be luck.
:::

This is what comes out. Read it after your guess. The first six cards of the drummer were these.

| Card | Beats 0 to 5 | Beat with the number of the card | The opposite |
|---|---|---:|---:|
| 0 | 1 0 1 1 0 1 | 1 | 0 |
| 1 | 1 1 0 0 1 0 | 1 | 0 |
| 2 | 0 1 1 0 1 1 | 1 | 0 |
| 3 | 0 0 1 0 0 1 | 0 | 1 |
| 4 | 1 0 0 1 1 1 | 1 | 0 |
| 5 | 0 1 0 1 0 0 | 0 | 1 |

Six beats are enough, one on each card and each at another place. The last column, read from above, is the new pattern 0 0 0 1 0 1, and it differs from each card at the beat that you have seen.

| Beats that you uncover | Are you sure? | Why |
|---|---|---|
| none | no | only 6 of the 64 possible rows are on the cards, so you will often be lucky, but luck is not a proof |
| five, wherever they are | no | at least one card is still covered completely, and it could be your pattern |
| six, all at beat 0 | not always | if there is a strike on one card and a rest on another, beat 0 of your pattern cannot differ from both |
| six, on each card one, all at different beats | yes | your pattern does the opposite at each of them |

So six cards need six looks. A book with a page for each number needs a look for each number, and this is the diagonal of Tale 10.5.

### 2. Knife, fork and spoon

You need a knife, a fork, a spoon, a plate and a few slips of paper. Put one slip under each of the three things. On each slip you write some of the words knife, fork, spoon, or all of them, or nothing at all. Then comes the rule for the plate: a thing goes on the plate if its name does *not* stand on its own slip.

Now look at the three slips. Is there one that lists just what lies on the plate? If not, change a slip: write on it what lies on the plate now. Then lay the plate again by the rule. After how many changes will plate and slip agree?

![Figure 1. The first step of the example. The name of the knife stands on its own slip, so the knife stays on the table. Fork and spoon go on the plate.](figs/02-en.svg)

| Step | Under the knife | Under the fork | Under the spoon | On the plate |
|---:|---|---|---|---|
| 1 | knife, fork | spoon | nothing | fork, spoon |
| 2 | knife, fork | spoon | fork, spoon | fork |
| 3 | knife, fork | fork | fork, spoon | nothing |
| 4 | nothing | fork | fork, spoon | knife |

They never agree. At each change the plate steps aside. Suppose the slip under the fork listed just what lies on the plate. If the fork is on the plate, its name stands on its slip, and then by the rule it must not be on the plate. If it is not on the plate, its name is missing on its slip, and then it must be there. There are $8\cdot8\cdot8=512$ ways to write three slips, and a program has tried them all, but the reason needs only one slip at a time. It also holds for a drawer with endlessly many things. You have laid the Club of the Sleepless from Tale 10.6 on a plate.

### 3. Peas on a napkin

Take a napkin or a sheet with squares, and think of it as endless to the right and downwards. The rows and the columns have the numbers 0, 1, 2, ... Now lay out dried peas, first pea 0, then pea 1, and so on, one on each square. In which order must you go, so that each square gets its pea at some time? One way is the way of the cat in Tale 10.3: pea 0 in the corner, then one slanting row after the other, always from the right above to the left below. Another way goes in squares: pea 0 in the corner, then down the next column as far as the peas reach, then along the next row from the left up to the corner, and so on. After each such turn the peas fill a larger square. A third way lays out all of row 0 first. Guess which pea will lie in row 3 and column 3. Then lay them out, and read on after that.

| Row | Column | Along the slants | In squares | First all of row 0 |
|---:|---:|---:|---:|---|
| 0 | 3 | 6 | 9 | 3 |
| 3 | 0 | 9 | 12 | never |
| 3 | 3 | 24 | 15 | never |
| 9 | 9 | 180 | 99 | never |

![Figure 2. Two walks over the napkin. On the left the peas go along the slants. On the right they go down a new column and then along a new row. Each dashed line is a jump to the start of the next piece.](figs/03-en.svg)

Both walks reach each square, and they give different numbers. So the number of a pea says something about the walk. That each square gets a number at all says something about the napkin: the pairs are countable. The third walk also uses peas without end and does not get beyond the first row. A plan that fails does not show that all plans fail.

## Puzzles

The first ones are for the time until the soup. For the last two the train may be late.

1. The hotel is full, in each of the rooms 0, 1, 2, ... lives a guest. Five new guests come. Give a rule for the move. Where does the guest from room 12 go?
2. In a dark drawer lie many red, many blue and many green napkins. How many must you take out to be sure of two of the same colour? How many to be sure of three of the same colour?
3. Which pea lies in row 2 and column 5, if you walk along the slants? In which row and which column lies pea 50?
4. Four cards show the beats 1 0 0 1, then 0 1 1 0, then 1 1 0 0, then 0 0 1 1. Take the other diagonal, from the top right to the bottom left. Which pattern comes out, and why is it on none of the cards?
5. Which of these collections of drum patterns are countable? The patterns with exactly one strike. The patterns with finitely many strikes. The patterns in which two strikes never follow each other directly.
6. Two drummers play at the same time, each a pattern of his own. Show that there are just as many such pairs of patterns as single patterns.
7. Somebody says: "I list the numbers between 0 and 1. First come all with one digit after the point, then all with two digits, then all with three, and so on. So each number comes at some time, and they are countable." Which number never comes?
8. Here are three rules. There are at least two guests. Nobody greets himself. Whoever is greeted greets back. Does it follow that somebody is greeted? Does it follow that nobody is greeted?

::: {.answers}
**Answers.**

1. The guest from room $n$ goes to room $n+5$. The guest from room 12 goes to room 17, and the rooms 0 to 4 are free.
2. Four, for with three each could have another colour. For three of the same colour one needs seven, for with six there could be two of each colour.
3. The slants before the one with $2+5=7$ hold $1+2+\dots+7=28$ peas, the peas 0 to 27. So this slant begins with pea 28 in row 0, and in row 2 lies pea 30. Since $1+2+\dots+9=45$, pea 45 begins the slant with the sum 9, and pea 50 lies in row 5 and column 4.
4. On the four cards the diagonal has beat 3 of the first, beat 2 of the second, beat 1 of the third and beat 0 of the fourth. These are 1, 1, 1 and 0. The opposites are 0, 0, 0 and 1. In the order of the beats 0 to 3 the pattern is 1 0 0 0. It differs from each card at one beat.
5. The first two are countable. A pattern with exactly one strike is known by the number of that beat. A pattern with finitely many strikes is known by the finite list of its strikes, and these lists are countable (Tale 10.4). The third is uncountable. Put a rest after each beat of any pattern: then two strikes never follow each other directly, and different patterns stay different. If the third collection were countable, all patterns would be countable.
6. Put the beats of the first drummer on the beats 0, 2, 4, ... and those of the second on 1, 3, 5, ... From two patterns comes one, and each single pattern can be taken apart into two again. That is a pairing.
7. For example $\frac13=0.333\dots$ The list contains only numbers whose digits come to an end. That they are countable is right, but there are others.
8. Neither follows. World A: two guests who do not greet each other. World B: two guests who greet each other. In both all three rules hold.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| When do two collections have the same size? | When their members can be paired, one to one | An attempt that leaves something over does not prove that the sizes differ |
| What is finite? | What can be paired with the numbers 1 to $n$ | Only for finite collections is a part, with something left out, always smaller than the whole |
| What is countable? | What fits on a list on which each member has a place | A walk can get lost in the first row |
| Is everything countable? | No. The diagonal makes a pattern that is missing on the list | Ask whether the new thing belongs on the list |
| Is there a largest size? | No. A collection has always more clubs than members | So there is no collection of all things |
| How does one compare without a pairing? | With two one-to-one maps, one in each direction | One direction alone is not enough |
| Is there a size between the rooms and the drums? | The usual rules cannot decide it | This holds if the rules do not contradict each other |
| How does a short proof speak of all lists? | With a letter for the list and a rule on one line | A yes belongs only to the sentence on the paper |

::: {.verse}
**The Guest Book**

| The guests moved on by just one door,
| And there was room for one guest more.
| The fractions formed a single queue,
| The hundred houses joined it too.
|
| But when the drummer, for a bet,
| Said every drum was in his set,
| One look per page, one beat reversed
| Brought out a drum he'd not rehearsed.
|
| So count by pairs, and count with care,
| And when you make what was not there,
| Then ask, before you shout hooray,
| Did it belong there anyway?
:::

## The next door

At noon the soup came, and the peas were in it. The drummer beat time with two spoons. Alice counted: he had struck five times. Then she stopped, with her own spoon in the air, for a question had come to her.

In this chapter they had counted guests, fractions and drums, and each time the numbers 0, 1, 2, ... had been there already, like the plates on the table. They had put them on doors and on pages. They had proved that these numbers go on without an end, and that they are the smallest endless size. But nobody had said what they *are*. Five guests one can see. Has anybody ever seen a five?

![Figure 3. An empty bowl, and beside it the numbers. Somebody must have begun with one of them.](figs/04-en.svg)

Professor Abel pushed the sugar bowl across to them. It was empty, for Oliver had been there before him. How many lumps are in it? None, said Oliver. Good, said the professor, then we have something to begin with. Outside, the hills became lower, and in the end there was only a wide, bare plain. The train slowed down. Can one build all numbers there from an empty bowl and the word "next"? And who made the first one?
