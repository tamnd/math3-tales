---
title: Quarrelsome Kings
form: 2
quote: "I have nothing against my neighbour. I only want him two squares away."
by: "A wooden king, to the carpenter"
---

Under the stairs of the Contest Arcade there is a door so low that grown people knock on it with their foreheads. Professor Abel knocked in this way, and a voice inside said that it was open.

The arcade is a long wooden street with a glass roof, built on a pier and full of puzzles that anybody may try. Whatever breaks there is mended behind the low door by Nolbren the carpenter, a man of few promises. If you ask him whether a thing can be made, he does not say yes. He goes to his bench, and some days later he puts the thing on the table.

On this morning there was nothing but kings on the bench, and Alice and Oliver had to step over more of them on the floor. A person who loses at chess in the arcade may throw the king out of the window into the sea. It is said to do a great deal of good, and it keeps the carpenter busy. These kings are as long as your thumb and made of lime wood.

The work was not the trouble. The trouble was the nights. Nolbren stored his kings on old chessboards, one king to a square, and wooden kings cannot bear a neighbour. If two of them stand on squares that touch, even if they touch only at a corner, they quarrel until morning, and then both of them need new varnish.

::: {.verse}
**The Kings at Night**

| Two wooden kings stood side by side
| And quarrelled until three.
| "One half of all the world," one cried,
| "Is mine, and you touch me."
|
| The carpenter got out of bed
| And moved one king away.
| "One empty square between," he said,
| "And each may rule all day."
:::

"I have many kings and few boards," said Nolbren. "What is the largest number that can stand on one board without a quarrel?"

![Figure 1. A king in the middle of the board touches eight squares, and no other king may stand on them. A king in the corner touches only three.](figs/01-en.svg)

A chessboard has eight rows of eight squares, so $64$ in all. Before you read on, you can look for an answer yourself. Draw a board on paper, take coins for kings, and lay as many as you can. Then write down your best number.

## A board with no room

Oliver put his kings down as they came to hand. After the twelfth he looked for a place for one more, and there was none. He checked all the $52$ empty squares, and each of them touched a king. "I find no place for another one," he said, "so the answer is twelve."

Alice had filled a second board in the meantime. There was no place left on hers either, and it held only nine. This puzzled Oliver. He cleared his board and began again, more carefully, and now he had fourteen before there was no place left.

![Figure 2. Three boards on which no king can be added. Each empty square touches a king.](figs/02-en.svg)

So a full board, one on which no king can be added, tells us very little. "I find no place" is a sentence about one board, and the next board may be better. Nor does it help to try longer. After a hundred boards we know something about a hundred boards, and there are far more arrangements than anybody can lay. Perhaps the best one is still missing.

Professor Abel wrote two sentences on a piece of wood, and beside each of them what it takes to show it. The letter $M$ stands for the number that we are looking for.

| The sentence | What shows it |
|---|---|
| $M$ kings can stand on one board | One board with $M$ kings on it. Everybody can check it |
| More than $M$ kings can never stand on one board | A reason that holds for every board, also for those that nobody has laid |

Whoever says "the largest number is $M$" makes both claims at once. Oliver's last board shows the first sentence for $M=14$. For the second sentence they had nothing yet.

## The window frame

On the wall of the workshop hung a small window frame for a ship's cabin, with four panes. Each pane happened to be as large as a square of the chessboard. The professor took the frame from its nail and laid it on the board, so that it held four squares. How many kings can stand inside it?

Four squares make six pairs. Four pairs share a side, and two pairs share a corner. So any two squares in the frame touch, and as soon as one king is in, there is no room for a second one.

![Figure 3. Any two squares in the frame touch: four pairs at a side and two pairs at a corner. So the frame holds at most one king.](figs/03-en.svg)

Now lay the frame on the board again and again, with no gap and no overlap. It fits four times across and four times down, so $4\cdot4=16$ times. Every square of the board lies in exactly one of the $16$ frames, and no frame holds more than one king. So there are at most $16$ kings on the board.

Look at what this reason does not ask. It does not ask where the kings stand. It holds for Oliver's boards, for yours, and for all boards that nobody will ever lay. Such a limit is called an **upper bound**.

![Figure 4. The board with 14 kings under the 16 frames. Two frames are empty. They cannot be filled, because each of their squares touches a king in another frame.](figs/04-en.svg)

There are other upper bounds too. All three sentences in this table are true.

| What one sees | The bound |
|---|---:|
| A square holds at most one king, and there are $64$ squares | $64$ |
| Of two neighbours in a row, at most one is a king. So a row holds at most $4$, and there are $8$ rows | $32$ |
| A frame holds at most one king, and there are $16$ frames | $16$ |

A bound is like a ceiling. Nobody gets above it, but it may hang much higher than anybody can reach. Nobody can lay $64$ kings. Can anybody lay $16$? The frames alone do not say so.

## The frames say where to build

Alice took the bound and read it backwards. If there is a board with $16$ kings at all, then none of the $16$ frames may be empty, because each has at most one. So there must be one king in every frame. That is no proof that such a board exists, but it is a good plan for a builder. She tried the simplest thing that fits the plan, and put the king in the upper left corner of each frame.

![Figure 5. Sixteen kings. They stand only in the rows 1, 3, 5, 7 and the columns 1, 3, 5, 7.](figs/05-en.svg)

All kings now stand in rows and columns with odd numbers. Take any two of them. If they stand in different rows, there is an empty row between them. If they stand in the same row, there is an empty column between them. So no two kings touch, and sixteen kings stand on the table.

The search is over. Nobody can lay more than $16$, and here are $16$. The two halves have met at one number, so $16$ is the largest number.

It is not the only such board. A program has counted them, and it found $281{,}571$ boards with $16$ kings. We take this number on trust. We do not need it, because one board is enough to show that $16$ kings can stand.

On a board with an odd number of rows some frames stick out over the edge. That does no harm, since a frame that sticks out holds at most one king as well. For a board with $7$ rows and $7$ columns we need four frames in each direction, so the bound is $16$ again, and the rows and columns $1$, $3$, $5$, $7$ reach it.

| Side of the board | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Largest number of kings | 1 | 1 | 4 | 4 | 9 | 9 | 16 | 16 |

## Four knights in one frame

The next box held knights. A knight jumps two squares in one direction and one square to the side, and two knights quarrel if one of them could jump to the other. Oliver laid the frame on the board at once, and it was no use at all. Inside it there is no room for such a jump, so four knights can live there in peace. The frame gives the bound $4\cdot16=64$, and we knew that before.

The frame worked for kings because any two of its squares quarrel. For knights we need another group with this property. The smallest one is a pair of squares that are one jump apart. A plank of two by four squares can be cut into four such pairs.

![Figure 6. Left: four knights stand in the frame, and none can jump to another. Right: a plank of eight squares. Two squares with the same letter are one jump apart.](figs/06-en.svg)

Each pair holds at most one knight, so a plank holds at most four. Eight planks cover the board, and the bound is $8\cdot4=32$. And $32$ can be reached. One step from a square to the square beside it always changes the colour. A jump is as good as three such steps, two in one direction and one to the side: from light to dark, to light, to dark. So each jump ends on the other colour. Put a knight on each of the $32$ dark squares, and their jumps lead only to light squares, where nobody stands.

![Figure 7. The board under eight planks, with a knight on each dark square. There are 32 knights, and no jump leads from one to another.](figs/07-en.svg)

That evening Nolbren put $16$ kings on each board and went to bed, and the nights under the stairs have been quiet since then. If a task asks for the largest number of things that do not disturb each other, you now know one good way to begin. Look for groups in which only one can stand, and then for an example with one in each group. There are other ways to find a bound, but a bound and an example are always needed.

## The road so far

![Figure 8. From a full board to the largest number.](figs/08-en.svg)

::: {.verse}
**Two Halves of an Answer**

| "No room for more!" the player cried.
| But other boards he had not tried.
| The frame has words for every one:
| "Sixteen at most, and then I'm done."
| The bench has sixteen kings in sight,
| And not a scratch on them all night.
| The frames alone have built no board.
| One board alone could be outscored.
| But put the two of them together,
| And sixteen stands in any weather.
:::

Sixteen kings can be seen at one look. But Nolbren also has to build things that are far too long for that, for example a list with a thousand lines, in which not one line may be wrong. How do you build something that nobody can see as a whole?

## The mathematical secret

> **The largest number.** To show that $M$ is the largest number, show two things. The **bound**: every arrangement has at most $M$. The **example**: some arrangement has exactly $M$.
>
> **The bound from groups.** If the places can be covered by $M$ groups, and each group can hold at most one piece, then there are at most $M$ pieces. If there are exactly $M$ pieces, each group holds exactly one.
>
> **Kings.** On a square board of side $n$ the largest number of kings that do not touch is $k^2$, where $k=\lceil n/2\rceil$. For $n=8$ it is $16$.
>
> **Knights.** On a board of eight by eight squares, the largest number of knights that cannot jump to each other is $32$.

How to read the signs: $\lceil n/2\rceil$ is half of $n$, rounded up to a whole number. So $\lceil 8/2\rceil=4$ and $\lceil 7/2\rceil=4$. The number $k^2$ is $k\cdot k$. For the bound we lay $k$ rows of $k$ frames on the board, and for the example we use the odd rows and the odd columns, of which there are $k$ each.

The bound is a small use of the pigeonhole principle: if more than $M$ pieces stood in $M$ groups, two of them would be in the same group.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A full board | Oliver's twelve kings | Only says that this board can take no more |
| Upper bound | The ceiling of the workshop | Says that nobody can do better |
| Groups with room for one | The window frame with four panes | Find a bound |
| Example | Sixteen kings on the table | Shows that the bound is reached |
| Reading the bound backwards | One king in each frame | Find out where the example must be |
| Another piece | Four knights in one frame | Remember that the group must fit the piece |

## Think about it

1. Somebody has laid $10$ kings on a board with $6$ rows and $6$ columns, and he says that no two of them touch. You have not seen the board. What can you tell him?
2. What is the largest number of kings on a board with $5$ rows and $9$ columns?
3. Oliver has found a board with $14$ kings on which there is no place left. Which of the two halves does it show, and for which number?

::: {.answers}
**Answers.** 1. That he has made a mistake. Nine frames cover the board, so two of his ten kings are in the same frame, and they touch. 2. $15$. Three frames down and five frames across cover the board, so there are at most $3\cdot5=15$. The rows $1,3,5$ and the columns $1,3,5,7,9$ reach it. 3. It shows the example half for the number $14$: so many can stand on a board. It shows no bound, because other boards may hold more, and there is one with $16$.
:::

## History notes

**Counting quiet boards.** How many boards with the largest number of kings are there? For the sides $2$, $4$, $6$ and $8$ the On-Line Encyclopedia of Integer Sequences gives $4$, $79$, $3{,}600$ and $281{,}571$. For side $10$ there are already $32{,}572{,}756$. Boards that differ only by a turn or a reflection are counted as different. In 1995 Michael Larsen wrote a paper with the title "The Problem of Kings", in which he shows how fast these numbers grow for large boards.

*Source: The On-Line Encyclopedia of Integer Sequences, [A018807](https://oeis.org/A018807).*

**Peaceful rooks.** In 2014 the International Mathematical Olympiad also asked about quiet pieces. A rook attacks along its row and its column. On a board with $n$ rows and $n$ columns stand $n$ rooks, one in each row and one in each column. Wanted is the largest number $k$ such that one always finds an empty square block with $k$ rows and $k$ columns, no matter how the rooks stand. Again two halves are necessary: a reason for every arrangement, and one clever arrangement in which no larger block is empty.

*Source: International Mathematical Olympiad 2014, [Problem 2](https://www.imo-official.org/assets/documents/problems/2014/2014_eng.pdf).*
