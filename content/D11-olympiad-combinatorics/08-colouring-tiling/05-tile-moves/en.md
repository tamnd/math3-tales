---
title: The Knight Wants to Go Home
form: 2
quote: "Two steps ahead and one aside. I have taught people who were worse."
by: "The dance teacher, about a wooden horse"
---

In the evening a wet mop went through the hall, and in the morning only four rows of the chalk chessboard were left, with six squares in each.

The little wooden horse stood in the upper left corner. Oliver had made a stable for it out of a matchbox and put it there, because every horse needs a place to which it comes back. In a game of chess such a horse is called a knight, and it has a step of its own. The dance teacher knew it at once. Two squares straight on, one square to the side, and everything that stands between is jumped over. He had once seen forty guests dance like this, on a ship in a storm.

## Twenty-four squares and one stable

The horse wants to visit every square of the chalk board exactly once. It begins on the square of its stable. From the last square it wants to come back to the stable with one more jump. Such a walk, which visits every square once and ends where it began, is called a **closed tour**.

A jump goes two squares along a row and one along a column, or one along a row and two along a column. It must end on the board.

![Figure 1. The chalk board with the stable, and the jumps from a square in the middle of a large board.](figs/01-en.svg)

Draw four rows of six squares and take a button for the horse. Write $1$ on the stable, $2$ on the square after the first jump, and so on. Is there a closed tour? Take your time, since this is a puzzle on which one can sit for an evening.

Alice and Oliver sat on the floor with a piece of chalk each. At first the horse was soon stuck, because all squares that it could reach had their numbers already. The corners were the worst. From a corner there are only two jumps, so one must come in by the one and go out by the other. After this had been noticed it went better, and then Oliver wrote a $24$.

![Figure 2. All 24 squares in 23 jumps. From the last square the horse can reach four squares, and the stable is not among them.](figs/02-en.svg)

Each square has its number, and each jump is right. But the horse stands in row $1$ and column $4$, and the stable is in the same row, three squares away. No jump leads there. They found a second tour through all squares, and a third. Each time the horse had seen everything and could not go home.

::: {.verse}
**The Step of the Horse**

| Two squares ahead and one aside,
|     Or one ahead and two:
| The horse has never learned to glide,
|     It hopped the evening through.
|
| It hopped from black and stood on white,
|     From white it came to black.
| It saw each square, and that was right,
|     But there was no way back.
:::

## Black and white

A piece of wood lies still, and we asked which squares it covers. A horse does not lie still. What can one ask about a jump?

Look at the colours. Two squares straight on lead to a square of the same colour, and one to the side changes the colour. So each jump of a knight goes from black to white or from white to black. On the closed tour the colours must alternate: black, white, black, white, and so on until the stable.

This already decides some boards. Take five rows of five squares. They have $13$ black and $12$ white squares. If the colours alternate all the way round a ring, there are as many black squares as white ones. So on this board there is no closed tour, and nobody needs to search.

But our board has $12$ and $12$. The stable is black, the 24th square is white, and then one more jump leads to black. So far nothing forbids a closed tour.

## Outside and inside

The dance teacher had been watching the horse's feet. He had seen that it never stays at the upper or the lower edge. Whenever it comes to one of these two rows, the next jump takes it back to the middle.

Is this always so? Call the squares of row $1$ and row $4$ *outer* and mark them with a cross. Call the squares of row $2$ and row $3$ *inner* and mark them with a ring. A jump goes one or two rows up or down. From row $1$ it can only lead to row $2$ or $3$, and from row $4$ only to row $3$ or $2$. So it is true: **after a cross there always comes a ring.**

![Figure 3. The board with crosses and rings. From an outer square all jumps lead to inner squares.](figs/03-en.svg)

After a ring either may come. From row $2$ one can jump to row $4$, but also to row $3$. So this rule looks weaker than the one with the colours. But now count. There are $12$ crosses and $12$ rings.

On a closed tour each of the $12$ crosses is followed by a ring. Two different crosses are followed by two different rings, because the horse comes to each ring only once. So $12$ different rings come right after a cross. But there are only $12$ rings on the whole board, and none is left over that could come after another ring.

So before *each* ring there is a cross. On a closed tour the signs must alternate as strictly as the colours: cross, ring, cross, ring.

Here the trouble of the first tour can be seen. Oliver wrote down the colour and the sign of each of his squares, in the order of the tour.

![Figure 4. The tour of Figure 2, square by square, with its colours and its signs. After the 12th square the horse jumps from a ring to a ring.](figs/04-en.svg)

| Part of the tour | Odd numbers | Even numbers |
|---|---|---|
| squares 1 to 12 | black with a cross | white with a ring |
| squares 13 to 24 | black with a ring | white with a cross |

One single time, between the 12th and the 13th square, the horse had stayed inside. From then on the signs were out of step with the colours. At the end it stood on a cross, but the stable is a cross too, and a cross never follows a cross.

## Two lists that do not agree

Could one avoid this slip? Let us suppose that there is a closed tour, and write both lists for it. They begin at the stable, which is black and has a cross.

The colours alternate. So the squares with the numbers $1,3,5,\dots,23$ are black, and these are all $12$ black squares. The signs alternate as well. So the squares with the numbers $1,3,5,\dots,23$ have a cross. Together this means that every black square has a cross.

Now look at the board. The second square of row $2$ is black, and it has a ring. The two lists do not agree, and so such a tour does not exist. The horse cannot come home, whatever it tries.

![Figure 5. Above: what a closed tour would demand. Below: what is on the board. There are six black squares with a ring.](figs/05-en.svg)

| Squares of the board | Cross | Ring |
|---|---:|---:|
| black | 6 | 6 |
| white | 6 | 6 |

Neither list is enough alone. The first one asks for $12$ black and $12$ white squares, and the board has them. The second one asks for $12$ crosses and $12$ rings, and the board has them too. Both together ask for $12$ black squares with a cross, and the board has only $6$.

And the number of columns? We have not used it. With four rows of $n$ squares there are $2n$ crosses and $2n$ rings, and the whole argument stays as it is. Row $2$ has a black square as soon as there are two columns, and with only one column the horse cannot jump at all. So no board of four rows has a closed tour, be it as long as the pier.

## One more row

The horse looked at its matchbox. Then Alice took the chalk and drew a fifth row.

With five rows the outer ones are row $1$ and row $5$, and they have $12$ crosses together. The three rows between them have $18$ rings. After a cross there still comes a ring. But now there are more rings than crosses, and nothing forbids the horse to jump from ring to ring now and then. There are $15$ black and $15$ white squares. So neither list forbids a closed tour. That does not yet give us one, and so Alice and Oliver had to search. This time they found a tour.

![Figure 6. A closed tour on five rows of six squares. From 30 the horse jumps to 1.](figs/06-en.svg)

| Board | Black, white | Cross, ring | Closed tour |
|---|---:|---:|---|
| 4 rows of 6 | 12, 12 | 12, 12 | no, the two lists do not agree |
| 5 rows of 5 | 13, 12 | 10, 15 | no, the colours already forbid it |
| 5 rows of 6 | 15, 15 | 12, 18 | yes, Figure 6 |

Check it with your button. The horse needs thirty jumps, and with the last one it is in its stable. Oliver closed the matchbox. From inside one could hear it knock twice and then once.

## The road so far

![Figure 7. From a horse that could not go home to two lists, and to one more row.](figs/07-en.svg)

On the floors a colouring told us what a piece covers. Here it told us what comes after what. One list alone did not help. Two lists of the same walk did, because each of them fixed the whole order, and the two orders were different.

::: {.verse}
**Two Lists**

| The outer row, the inner row,
|     The black square and the white:
| Two lists say how the walk must go,
|     And each alone is right.
|
| But side by side they say: four rows
|     Can never bring it home.
| Draw one row more, and off it goes
|     For thirty jumps to roam.
:::

Behind the hall a corridor leads to the cloakroom. It is three squares wide, and the dance teacher had many short boards left. He wanted to lay them there, with a new pattern every morning and never the same one twice. Up to now we have asked whether a floor can be covered. For how many mornings will it do?

## The mathematical secret

> **One step of the knight** always changes the colour of the chessboard. So a closed tour needs as many black squares as white ones, and a board with an odd number of squares has none.
>
> **Four rows.** Call the first and the last row outer and the two others inner. After an outer square there always comes an inner one. Both kinds have the same number of squares, so on a closed tour outer and inner must alternate.
>
> **Two lists.** On a closed tour both the colours and the signs would alternate, so all black squares would be of one kind. But there are black squares of both kinds. So a board with four rows has **no closed tour**, whatever its length is.

The argument has one step that is used often and seldom noticed: if $12$ crosses are followed by $12$ different rings, and there are only $12$ rings, then none is left over. With $12$ crosses and $18$ rings this step is gone, and the proof with it.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Ask the move, not the square | The jump from black to white | Colours for things that walk |
| A ring has no first and no last | The matchbox as number $1$ and as the end | Counting pairs of neighbours on a tour |
| Equal numbers leave no choice | $12$ crosses, $12$ rings | From "after each cross comes a ring" to "before each ring stands a cross" |
| Two lists of one walk | Black and white, cross and ring | Finding a contradiction that neither list shows |
| One more row | $12$ crosses, $18$ rings | Seeing what the proof needs |

## Think about it

1. Is there a closed tour on a board of seven rows with nine squares each?
2. Could the horse go through all squares of five rows of five, if it need not come home? What colour must the first square have?
3. Why does the proof with the crosses and rings fail for six rows, if row $1$ and row $6$ are the outer ones?

::: {.answers}
**Answers.** 1. No. It has $63$ squares, an odd number, and so there cannot be as many black ones as white ones. 2. The colours allow it only if the first square is black, that is, of the colour of the corners. Then there are $13$ black and $12$ white squares in turn. There is such a walk, but for that one needs an example, and the colours do not give one. 3. After a cross there still comes a ring. But the inner rows are four now, so there are twice as many rings as crosses. A ring may follow a ring, and the signs need not alternate.
:::

## History notes

**A question for an academy.** The walk of the knight over all squares is an old riddle of chess players. Leonhard Euler thought that it deserved more than patience. In a paper for the academy in Berlin, which is dated 1759, he called it a strange question that did not seem to obey any kind of calculation, and then he gave tours of the usual board of eight by eight squares. Today such a walk along the lines of a drawing, which visits each point once and comes back, is called a Hamiltonian cycle.

*Source: Joshua Erde, Bruno Golénia and Sylvain Golénia, "The closed knight tour problem in higher dimensions", 2012, [arXiv 1202.5291](https://arxiv.org/abs/1202.5291), section 1, with the title of Euler's paper.*

**All boards at once.** In 1991 Allen Schwenk answered the question for all rectangles. Let the shorter side have $m$ squares and the longer one $n$. There is always a closed tour, except in three cases: both numbers are odd, or $m$ is $1$, $2$ or $4$, or $m$ is $3$ and $n$ is $4$, $6$ or $8$. So the four rows of our tale are an exception of their own, and five rows of six squares are the smallest board with a tour that is not a strip of three rows.

*Source: Joe DeMaio, "Which Chessboards have a Closed Knight's Tour within the Cube?", Electronic Journal of Combinatorics 14 (2007), article R32, [combinatorics.org](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r32).*
