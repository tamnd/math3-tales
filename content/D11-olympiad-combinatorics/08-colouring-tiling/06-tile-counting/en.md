---
title: The Long Corridor
form: 2
quote: "Every morning the same floor? Then I might as well stay in bed."
by: "The dance teacher, in the corridor"
---

Professor Abel wanted to hang up his coat, and there was no floor.

He had got as far as the end of the dance hall. Behind it a corridor leads to the cloakroom, and at its other end he could see the hooks, and the lady with the numbered tickets, who waved to him. Between him and her lay a long hole with the sea in it. On the edge of the hole knelt the dance teacher, with a pile of boards beside him. He had taken up the whole floor at breakfast time, because he wanted to lay it differently. He was going to do this every morning from now on.

It was the first of May. In the cold months a carpet lies in the corridor, because of the wet shoes. It is rolled up for five months, and until the evening of the last day of September people see the bare boards.

## A new pattern every morning

The corridor has three rows with eight squares each. That makes $24$ squares. A board covers two squares with a common side, so twelve boards are needed. Each of them may lie along the corridor or across it. In our pictures a board along the corridor lies from left to right, and a board across stands upright. We call a full covering of the corridor a **pattern**. Two patterns are different as soon as one board lies in another place. A pattern and its mirror image count as two, because a guest who walks over them sees a difference.

No pattern may be used twice. Will there be enough of them until the carpet comes back?

![Figure 1. Above: the corridor without boards. Below: a corridor of length two, with all its patterns.](figs/01-en.svg)

Nobody begins with length eight. For a corridor of three rows and two columns one can lay everything on a table. Either the three boards all lie along, or one of them lies along and the two others stand across beside it. The one that lies along is then in the upper row or in the lower row. That is three patterns.

Now it is your turn with length four, three rows of four squares, with six dominoes or six strips of paper. Lay all patterns that you can find, draw each one, and count the drawings. Do not look at the next picture before you have at least eight.

## Three times three

Oliver did not want to lay boards, he wanted to calculate. He drew a line across the middle. To the left of it there is a corridor of length two with three patterns, and to the right there is another one. Each left half goes with each right half, and so there are $3\cdot3=9$ patterns. He drew all nine, and they were all right.

In the meantime Alice had laid boards, and she had eleven.

They put the drawings side by side. Nine times there was a twin. Two of Alice's patterns were left over, and in both of them boards lay across Oliver's line, with one half to the left and the other half to the right.

![Figure 2. All eleven patterns of length four. In the two with the thick frame, boards lie over the middle line.](figs/02-en.svg)

Oliver's nine patterns are right, but they are only those in which no board lies over the line. He had left out the others, and nobody had forbidden them.

Are there perhaps more than two of this kind? To the left of the line there are $6$ squares. The boards that lie wholly on the left cover an even number of them. So an even number of boards goes over the line, and since there are three rows, that is none or two. For two boards there are three choices of rows, and Figure 3 shows them.

![Figure 3. Two boards over the middle line. In rows 1 and 2 or in rows 2 and 3 it works, in rows 1 and 3 it does not.](figs/03-en.svg)

In rows $1$ and $2$, or in rows $2$ and $3$, the rest can be filled in exactly one way on each side.

In rows $1$ and $3$ it goes wrong. Look at the square between the two boards, just to the left of the line. Only its left neighbour is free to share a board with it. When this board lies there, one single square stays open above it and one below it, and no board fits on a single square. To the right of the line it is the same.

So there are $9+2=11$ patterns. This is certain now, but it was hard work, and the corridor is twice as long. With length eight one could draw three lines, and boards could lie over the first, the second, the third, or over several of them. Oliver began a list of all these cases and then put the pencil down.

::: {.verse}
**Nine and Two**

| Three ways at first, three ways behind,
|     And three times three is nine.
| But two more floors are hard to find:
|     Their boards lie on the line.
|
| The middle line is just a thought,
|     No board has seen it there.
| So those who count by cutting ought
|     To look at boards with care.
:::

## Only the edge

The teacher lays his floor from the left to the right, because he kneels on the finished part. He knows no middle line. He looks at the place where the floor ends and the hole begins.

So let us ask as he does. At the beginning the hole has a **full edge**: in its first column all three squares are open. How can this column be filled?

It has three squares. Either no board stands across in it, and then all three squares are covered by boards that lie along. Or one board stands across. It covers the two upper squares or the two lower ones, and the third square gets a board that lies along. There is no room for two boards across.

![Figure 4. The three ways to begin at a full edge, and what is left of the hole.](figs/04-en.svg)

After three boards along, two columns are gone and the edge is full again. In the other two cases something new is there. One column is gone, and in the next column a corner square is covered already. We call this a **bitten edge**: in the first column of the hole two neighbouring squares are open, and the third, at the top or at the bottom, is covered.

How does it go on from there? The two open squares can be covered by one board across. Then the column is gone and the edge is full. Or both get boards that lie along. Then look at the next column. Its two squares in these rows are covered, and the third one is alone. Beside it to the left and above it or below it everything is covered, so its board must lie along too. Now two columns are gone, and the edge is bitten again, at the same corner as before.

![Figure 5. The two ways to go on at a bitten edge. The dark board has no choice.](figs/05-en.svg)

| The hole begins with | First boards | What is left |
|---|---|---|
| a full edge | three along | a full edge, two columns less |
| a full edge | two upper squares across, one along | a bitten edge, one column less |
| a full edge | two lower squares across, one along | a bitten edge, one column less |
| a bitten edge | one across | a full edge, one column less |
| a bitten edge | two along, and then a third one | a bitten edge, two columns less |

A third form never comes. However long the corridor is, the teacher always kneels before one of these two edges. And no pattern is counted twice or forgotten, because its first column shows how it began, and there is always exactly one line of the table that fits.

## Eleven, forty-one, and on

Now we only have to add. Let $f_n$ be the number of ways to fill a hole with $n$ columns and a full edge. One reads it "f n", and the small $n$ only says how many columns the hole has. Let $g_n$ be the same number for a bitten edge. Here the bitten column is counted too, so $n$ is at least $1$. The table says

$$f_n=f_{n-2}+2g_{n-1},\qquad g_n=f_{n-1}+g_{n-2}.$$

The number $2$ stands there because the corner can be bitten at the top or at the bottom. The two cases are mirror images, and so they have the same number of ways.

We begin with the smallest holes. A hole with no columns is finished, and there is one way to do nothing, so $f_0=1$. A bitten edge with one column has two open squares, and one board fits, so $g_1=1$. If the number of open squares is odd, there is no way at all. This happens at a full edge for each odd length, and at a bitten edge for each even one. One place in the table stays empty, because there is no bitten edge without a column.

| Columns | Full edge | Bitten edge |
|---:|---|---|
| 0 | $1$ | |
| 1 | $0$ | $1$ |
| 2 | $1+2\cdot1=3$ | $0$ |
| 3 | $0$ | $3+1=4$ |
| 4 | $3+2\cdot4=11$ | $0$ |
| 5 | $0$ | $11+4=15$ |
| 6 | $11+2\cdot15=41$ | $0$ |
| 7 | $0$ | $41+15=56$ |
| 8 | $41+2\cdot56=153$ | $0$ |

Line by line each number comes from those above it. In the line with four columns stands Alice's eleven, and this time nobody had to look for the two patterns over the line. They had come in by themselves, through the bitten edge.

![Figure 6. The same table as a road. Each number is the sum of what the arrows bring, and an arrow with a 2 brings it twice.](figs/06-en.svg)

There are $153$ patterns for the corridor. "And how many mornings do I need?" asked the teacher. Professor Abel counted the months on his knuckles: May, June, July, August, September. That is

$$31+30+31+31+30=153.$$

The last pattern will lie there on the last day of September, and the next morning comes the carpet. The teacher nodded, as if he had ordered it that way. Then he laid number one, with four times three boards along, and the professor walked over it to the cloakroom and got ticket number $1$.

## The road so far

![Figure 7. From a cut in the middle to the two forms of the edge.](figs/07-en.svg)

Colours can show that a floor cannot be covered. They cannot count in how many ways another floor can be. Here it helped to look at the edge of what is done, for it has few forms, and the rest of the work depends on that form alone. With three rows there are two. With more rows there are more, but the method stays. For the usual chessboard of eight rows and eight columns the number of patterns with boards of two squares is $12{,}988{,}816$, and that would be enough mornings for more than $35{,}000$ years.

::: {.verse}
**The Edge**

| You need not watch the whole long floor.
|     Look at the edge, and see
| Three open squares, just as before,
|     Or two squares out of three.
|
| Three and eleven, forty-one,
|     And so the numbers climb.
| The summer and the floors are done
|     Together, just in time.
:::

On the way back the professor stopped at the practice floor by the piano. There two iron posts stand in opposite corners. Both corners have the same colour on the chessboard, and so nobody could ever cover the rest with boards of two squares. Let us suppose that posts can be moved, and that there are four of them, two on black squares and two on white ones. Could one then cover the floor each time? Chalk, cardboard and dominoes are waiting in the laboratory.

## The mathematical secret

> **Counting by the edge.** Fill the floor column by column and sort the unfinished floors by the form of their edge. If the number of ways for the rest depends only on this form and on the length that is left, then each number is a sum of earlier ones. Such a rule is called a **recurrence**.
>
> **Three rows, boards of two squares.** With $f_0=1$ and $g_1=1$ and the two rules $f_n=f_{n-2}+2g_{n-1}$ and $g_n=f_{n-1}+g_{n-2}$ one gets for even lengths the numbers of patterns $3,11,41,153,\dots$ For odd lengths there are none.
>
> **One rule alone.** From the length $4$ on, $f_n=4f_{n-2}-f_{n-4}$.


The last rule comes from the two others. We have $f_n=f_{n-2}+2g_{n-1}$ and $g_{n-1}=f_{n-2}+g_{n-3}$, together $f_n=3f_{n-2}+2g_{n-3}$. But the first rule, used two columns earlier, says that $2g_{n-3}=f_{n-2}-f_{n-4}$. Put this in, and the bitten edge has disappeared. The test is quickly done: $4\cdot11-3=41$ and $4\cdot41-11=153$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Begin with a small length | The three patterns of length two | Having a number for testing each idea |
| A cut counts only what respects it | Two boards over the middle line | Finding what a multiplication forgets |
| Ask the edge, not the whole floor | The teacher on his knees | Needing few cases for any length |
| Full edge, bitten edge | Three open squares or two | Giving every unfinished floor a name |
| Every pattern has one beginning | The first column | Adding without counting twice |

## Think about it

1. The passage to the piano is only two squares wide. How many patterns does it have for the lengths $1$, $2$, $3$, $4$ and $5$?
2. Oliver cuts a corridor of length six after the second and after the fourth column. How many patterns does he get, and how many does he miss?
3. A corridor has four rows. Why is there still only a limited number of forms of the edge, however long the corridor is?

::: {.answers}
**Answers.** 1. At the full edge one board stands across, and then one column is gone, or two boards lie along, and then two columns are gone. So each number is the sum of the two before it: $1,2,3,5,8$. 2. He gets $3\cdot3\cdot3=27$ patterns. There are $41$, so he misses $14$. 3. If we always cover the first column completely before going on, boards reach at most into the next column. There each of the four squares is covered or open, and that gives at most $2\cdot2\cdot2\cdot2=16$ forms.
:::

## History notes

**A question of physics.** How often can a chessboard be covered with pieces of two squares? Physicists asked this too. In the study of matter a piece that takes up two neighbouring places is called a dimer. In 1961 Pieter Kasteleyn, and independently of him Michael Fisher and Neville Temperley, found a formula for all rectangles. It contains a long product of numbers made from cosines. It is hard to see from the formula that a whole number comes out, but it always does. For a board of four rows with six squares each it is $281$.

*Source: Federico Ardila and Richard P. Stanley, "Tilings", 2005, [arXiv math/0501170](https://arxiv.org/abs/math/0501170), the section on counting tilings, with the titles of both papers of 1961.*
