---
title: Two Corners Are Missing
form: 2
quote: "I have nothing against the sea. I only prefer to dance above it."
by: "The dance teacher, on one leg"
---

The dance teacher had been standing on one leg since breakfast. He had lifted his left foot for a tango, and while it was in the air he looked down. The right one stood on a beam. In the place where the left one wanted to go there was no floor. There was the sea, which rose and fell two metres below his shoe and did not keep time.

His hall is the eighth one of the Contest Arcade, and the Arcade stands on a pier, under a roof of glass. In the corner by the piano was a small floor for practice, six rows with six squares in each, black and white in turn. Last winter a storm broke it up, and two opposite corners went into the sea for good. Since then two iron posts stand in these corners and carry the roof. For the rest the teacher had ordered new boards of plain wood. Now they leaned against the wall, smelling of wax and honey, and nobody had told him how to lay them.

Alice and Oliver had come in to dance, or at least to watch. The teacher could not move, but he could point.

## Seventeen boards

Here is the whole task. The two corners with the posts are not for dancing and need no board. The $34$ other squares must be covered. Each board is as large as two squares that share a side. It may lie along a row or along a column. No board may lie on another one, stick out over the edge or be sawn through. And there are $17$ boards.

![Figure 1. The bare floor with its two posts. Two of the seventeen boards show how a board may lie.](figs/01-en.svg)

Can the floor be covered? Before you read on, try it. Draw six by six squares on paper, cross out two opposite corners, and take seventeen dominoes from a box, or seventeen strips of paper that are two squares long. Give it five minutes. It nearly works, and this is what makes it interesting.

Oliver began with a sum. Six times six is $36$, without the posts that leaves $34$, and seventeen boards of two squares cover $17\cdot2=34$. That was enough for him. He rolled up his sleeves and laid the boards in rows, from the top to the bottom. It went well for a whole quarter of an hour. Then sixteen boards lay on the floor, the last one was in his hand, and two squares were open.

![Figure 2. Oliver's first try. Sixteen boards lie, and the two open squares touch only at a corner.](figs/02-en.svg)

They were near each other, the fifth square of the last row and the last square of the fifth row. But they met only at a corner, like two people who are about to be introduced. A board that could bend would have done it.

## The gap goes for a walk

Since the two gaps were so close, surely one could push them together. Oliver took the board above the gap on the right and slid it down by one square. The gap was shut. But behind the board, where its other end had been, a new one had opened, two squares further up. Then he took the board beside the gap in the last row and slid it to the right. That gap was shut too, and a new one had opened two squares further to the left.

![Figure 3. Three states of the same try. Each push shuts a gap and opens another one two squares further on.](figs/03-en.svg)

He did both once more. After four pushes the two gaps, which had nearly touched, sat in the two corners without posts, as far from each other as the floor allowed. Alice wrote this under the plan:

::: {.verse}
**The Gap**

| He pushed a board to shut the gap.
|     It shut, and then he found
| Another gap behind the board,
|     Two squares along the ground.
|
| He pushed again, it moved again,
|     Two squares each time, no more.
| He shut four gaps, and then he had
|     Two gaps, just as before.
:::

By now there was an audience. People in the Arcade are generous with advice. "Begin in the middle!" called a man with an ice cream. So Oliver took up all the boards and began in the middle. A lady was sure that one must go round the edge first. So he went round the edge. It is the custom here that a try that fails is not thrown away. It is drawn and pinned to the wall, with a note that says where it broke. In the end five plans hung there, three of Oliver's first try and one of each later one.

| Plan | Boards on the floor | First open square | Second open square |
|---|---:|---|---|
| First try, in rows | 16 | row 5, column 6 | row 6, column 5 |
| First try, after two pushes | 16 | row 3, column 6 | row 6, column 3 |
| First try, after four pushes | 16 | row 1, column 6 | row 6, column 1 |
| Second try, from the middle | 16 | row 1, column 2 | row 6, column 5 |
| Third try, round the edge | 16 | row 2, column 3 | row 5, column 6 |

Five plans, and sixteen boards on each. Does this show that it cannot be done? No. Five plans prove nothing, and a hundred prove nothing either, because there are very many ways to lay boards, and the good one may be the next. Whoever says "nobody can do this" needs a reason that speaks about all ways at once, also about those that nobody has tried.

## Where the gaps like to be

So Alice stopped looking at the boards. She took a clean plan and marked on it only the squares that had stayed open.

![Figure 4. All the open squares of the five plans on one. Two of them were open twice.](figs/04-en.svg)

The gaps had been everywhere, at the top, at the bottom and inside. But no two of the marks shared a side. They touched at corners or not at all, as if there were squares where a gap may stay and others where it may not.

It was the teacher who gave the next push, without meaning to. He had changed legs, and to keep his balance he counted under his breath. He counts everything. Somebody who walks from square to square across a floor says "one" on the first square, "two" on the next, then "one" again, and so on. He began at the post in the top corner. A post stands on a "one".

Does a square always get the same word, by whatever way one comes to it? It does. Add the number of its row and the number of its column. One step to a neighbour changes one of the two numbers by $1$, so the sum changes from even to odd or from odd to even. The corner has $1+1=2$, which is even. So each square with an even sum is always a "one", and each square with an odd sum is always a "two".

Now Alice added row and column for the gaps in the table. She got $11$ and $11$, then $9$ and $9$, then $7$ and $7$, then $3$ and $11$, then $5$ and $11$. All of them were odd. On none of the five plans was there a gap on a "one".

She painted all the "ones" black. What came out was a chessboard. The old floor had looked like this before the storm, and with the new boards nobody had thought of it any more.

![Figure 5. The floor with the "ones" painted black. Every gap of the five plans lies on a white square. Both posts stand on black.](figs/05-en.svg)

## One black and one white

From here on the reader may sit down. The teacher could not, for lack of a second foot.

A board covers two squares that share a side. One of them is black, and the other one is white. It does not matter where the board lies, and it does not matter whether it lies along or across. So seventeen boards cover $17$ black squares and $17$ white ones, always.

The whole floor has $18$ black and $18$ white squares. But the two posts stand in opposite corners, and both corners are black: their sums are $1+1=2$ and $6+6=12$. So there are only $16$ black squares to cover, and $18$ white ones. Seventeen boards need $17$ and $17$. It cannot be done.

This reason does not depend on any try. It is true for the plans on the wall, and also for every one that the man with the ice cream still had in mind.

And it tells more. Each board needs a black square for itself, and there are $16$. So nobody can lay more than $16$ boards, whatever he does, and then two white squares stay open. Oliver had laid sixteen boards at the first try. All morning he had been doing it as well as it can be done, and nobody had been able to tell him. This was also why the gap had walked in steps of two. When a board slides by one square, one end leaves a square and the other end takes one, and these two have the same colour.

## When the count is right

What if the posts stood elsewhere? If one of them stood on a black square and the other on a white one, there would be $17$ black and $17$ white squares. Now the count forbids nothing. But that does not cover the floor. Somebody has to show how the boards lie.

There is a way that always works. Walk through all $36$ squares and come home, without entering a square twice. The colours on this walk go black, white, black, white, to the end. Now put up the two posts, one on black and one on white. They cut the closed walk into two pieces. The piece that starts behind the black post begins with white, and because it ends before the white post, it ends with black. White at the start and black at the end means that its number of squares is even. So boards can be laid along it, one behind the other, until it is full. The same holds for the other piece. (If the posts are neighbours on the walk, one piece is empty, and there is nothing to do.)

![Figure 6. A closed walk through all squares, and two posts on a black and on a white square. The pieces have 16 and 18 squares, and the seventeen boards lie along the walk.](figs/06-en.svg)

On this floor, then, the colours tell everything about two posts. Same colour: impossible. Different colours: possible, and the walk shows how. But this was luck, because the floor has such a walk. Here is a little floor of six squares that has none.

![Figure 7. Three black and three white squares, and still three boards do not fit.](figs/07-en.svg)

It has three black and three white squares, so the count finds nothing wrong. But look at the square that sticks out at the top. It has only one neighbour, the second square of the long row. The first square of the long row also has only this one neighbour. Both want the same partner, and only one can have it. The floor cannot be covered, although the numbers are equal.

| Floor | Black | White | What the count says | Boards that fit at most |
|---|---:|---:|---|---:|
| Posts in opposite corners | 16 | 18 | impossible | 16 of 17 |
| One post on black, one on white | 17 | 17 | nothing | 17 of 17 |
| The little floor of six | 3 | 3 | nothing | 2 of 3 |

So a colouring is a guard who can only say no. When you meet a floor and pieces that are all alike, ask whether you can paint the floor so that each piece covers the same mixture of colours, wherever it lies. Here it was one and one. If the floor as a whole has another mixture, it cannot be covered. If it has the same one, you still have to find out how the boards lie.

## The road so far

![Figure 8. From seventeen boards to a reason, and to the limit of the reason.](figs/08-en.svg)

The teacher let the sixteen boards lie, put a potted palm on each of the two open squares, and declared that from now on the tango on this floor would go round the palms. Then he tried his left foot, carefully, and there was wood under it. At the piano somebody was singing:

::: {.verse}
**One and Two**

| Put down a board, now here, now there,
|     It hides one black, one white.
| So if the colours do not pair,
|     No patience puts it right.
|
| But if they pair, do not yet cheer.
|     Lay all the boards and see.
| The count can tell you "Not in here",
|     It cannot say "Feel free".
:::

There is also a large floor in the hall, for the waltz, and its boards are three squares long. A waltz counts to three. What can black and white say to a board that covers two squares of one colour and one of the other?

## The mathematical secret

> A floor made of squares is **covered** (one also says tiled) if each square lies under exactly one piece and no piece sticks out.
>
> **The chessboard test.** Call the square in row $r$ and column $c$ black if $r+c$ is even, and white if it is odd. Two squares that share a side have different colours. So a board of two squares always covers one black and one white square.
>
> Let a floor have $b$ black and $w$ white squares. Then at most $\min(b,w)$ boards fit on it. If $b\ne w$, it **cannot** be covered.
>
> If $b=w$, the test says nothing. For the full floor of six by six without one black and one white square there is always a covering. For other floors with $b=w$ there may be none.

The sign $\min(b,w)$ means the smaller one of the two numbers. The sign $b\ne w$ means that they are not equal. The mixture that a piece covers does not depend on its place. In the language of Chapter 2 it is an **invariant**, a thing that no move can change: with each board that one lays, the number of open black squares minus the number of open white squares stays the same. At the start it was $16-18=-2$, and on a covered floor it would be $0$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Area is not enough | Seventeen boards, $34$ squares, one board left over | It is the first thing to check, and not the last |
| Look at what stays open | Marks on a clean plan | Finding the colours instead of guessing them |
| Same mixture everywhere | A board covers a "one" and a "two" | A reason for all ways at once |
| A bound and an example | At most $16$, and here are $16$ | Knowing that a try is as good as possible |
| The count only says no | The little floor of six | Remembering that a covering must be shown |

## Think about it

1. A floor has five rows with five squares. One square gets a post, and twelve boards of two squares shall cover the other $24$. The post stands in the first row and the second column. Is it possible?
2. On the floor of six by six the two posts stand in the two corners of the first row. Does the count forbid a covering? Can you show one?
3. Somebody has taken away four squares of the floor of six by six, two black ones and two white ones, and now it cannot be covered. Which four can they have been?

::: {.answers}
**Answers.** 1. No. The corners have even sums, so there are $13$ black and $12$ white squares. The square in row $1$ and column $2$ has the sum $3$ and is white. That leaves $13$ black and $11$ white squares, and twelve boards need $12$ and $12$. 2. The sums are $2$ and $7$, so one post is on black and one on white, and nothing is forbidden. Lay two boards along the rest of the first row. Each of the five other rows has six squares and takes three boards. 3. For example the two neighbours of a black corner. They are white, and the corner square between them keeps no partner. Take two black squares anywhere else. The count is $16$ and $16$, and still the corner stays open.
:::

## History notes

**A test for clear thinking.** The puzzle with the two missing corners stands in a book by the philosopher Max Black, *Critical Thinking*, printed in 1946. There the floor is a chessboard of eight by eight squares and the boards are dominoes. Many years later Donald Knuth gave the same puzzle to a computer program that tries everything and knows nothing about colours. Its search left out most of the ways to lay the dominoes, and still it came $13{,}922$ times to a board on which $30$ of the $31$ lay. Only then could it say that there is no way to place all of them. Knuth also asked his readers whether anybody knew the puzzle from an older book than Black's.

*Source: Donald E. Knuth, "Dancing links", 2000, [arXiv cs/0011047](https://arxiv.org/abs/cs/0011047), the section on colouring and the list of references.*

**A tough nut.** In 1964 John McCarthy, one of the founders of research on artificial intelligence, wrote a memo about the same puzzle with the title "Tough nut for proof procedures". A person who has seen the colours once understands the reason in one sentence, and his question was how a machine could be brought to do the same. Since then the proof has been written down for many proof programs, line by line, so that a computer can check each step.

*Source: "A Natural Formalization of the Mutilated Checkerboard Problem in Naproche", 2021, [d-nb.info](https://d-nb.info/1366629000/34).*
