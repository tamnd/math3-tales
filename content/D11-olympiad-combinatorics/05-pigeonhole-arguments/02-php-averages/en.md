---
title: Neighbours on the Floor
form: 2
quote: "I have nothing against Fifteen. But he is not the kind one borrows sugar from."
by: "Ticket 2, about the tile next door"
---

There is a peg for each quarrel. Jorlisk, who looks after the coats of the Contest Arcade, believes that numbers are like guests: two who are far apart should not be put side by side, or there will be words. So when sixteen wet tickets lay drying on the sixteen tiles before the stove, she went along on her knees with a box of clothes-pegs and laid one peg wherever two neighbours did not suit each other. She needed twenty-three.

The tickets carry the numbers $1$ to $16$, one on each tile. Neighbours are two tiles with a common side. Tiles that meet only at a corner do not count, because at a corner, says Jorlisk, one can look the other way. And two neighbours suit each other if their numbers differ by $1$ or $2$. From $3$ upwards it is a quarrel.

![Figure 1. The tickets as they came out of the bucket. An orange peg lies on each side where two neighbours differ by 3 or more. Only 15 and 16 suit each other.](figs/01-en.svg)

Jorlisk wanted to see the floor without a single peg. Tickets can be moved, she said, which is more than one can say of guests.

Before you read on, tear a sheet of paper into sixteen pieces, number them and lay them in a square. Any order is allowed. How small can you keep the largest difference between neighbours?

## Oliver moves house for everybody

Oliver began with the order in which people read. Then $1$, $2$, $3$ and $4$ get on very well, but under the $1$ lies the $5$, and under the $2$ the $6$. Each number has a neighbour below it that is larger by $4$. That costs twelve pegs.

Next he laid the numbers as a snake crawls, to the right, one tile down, and to the left. Now only nine places needed a peg, but between $1$ and $8$ the difference was $7$. At last he laid them along the slanting lines, and the best he could reach was again a difference of $4$.

![Figure 2. Three of Oliver's floors: as one reads, as a snake crawls, and along slanting lines. Below each stands its largest difference.](figs/02-en.svg)

| Floor | Largest difference | Pegs |
|---|---|---|
| As it came from the bucket | 13 | 23 |
| As one reads | 4 | 12 |
| As a snake crawls | 7 | 9 |
| Along slanting lines | 4 | 16 |

He could have gone on for some time. For the first tile there are $16$ tickets to choose from, for the second $15$, and so on, and $16\cdot15\cdots2\cdot1$ makes $20{,}922{,}789{,}888{,}000$ floors, almost twenty-one million millions. With one floor in each second this takes more than six hundred thousand years, and the arcade closes at eleven.

So he looked for a reason why a quarrel must come. A floor of four by four tiles has $24$ common sides, let us call them fences: three in each of the four rows, and three in each of the four columns. The fences could be the boxes, he thought, and the differences would be shared out among them. But how much is there to share? He added up all differences. On the floor from the bucket they made $158$, on the floor as one reads $60$. There is no fixed amount. If one does not know how much is handed out, one cannot say how much anybody gets, and here his thought broke off.

## A walk across the tiles

Alice took off her shoes, so that the tickets should not stick to them, and stood on the $1$. She wanted to go to the $16$, and only from neighbour to neighbour.

One can always do that in the same way. First one walks along the row, until one stands in the column of the $16$. Then one walks up or down this column. In a row of four tiles one makes at most three steps, and in a column also at most three. So it takes at most six steps, wherever the two numbers lie.

![Figure 3. Alice's walk on the floor from the bucket: along the row to the last column, then down. Five steps lead from 1 to 16.](figs/03-en.svg)

On the wet floor she walked over $1$, $11$, $6$, $3$, $15$ and $16$. She went up by $10$, down by $5$, down by $3$, up by $12$ and up by $1$:

$$10-5-3+12+1=15.$$

That it comes to $15$ is no accident. Whoever starts at the height $1$ and arrives at the height $16$ has climbed $15$ in all, if what goes down is taken away again. What lies between makes no difference. So here is the fixed amount that Oliver was missing. All the fences together have no fixed total, and the fences on one walk from the $1$ to the $16$ have one.

![Figure 4. The same walk from the side. The heights are the numbers on the tiles. Up and down together always make 15.](figs/04-en.svg)

Now suppose that somebody has found the peaceful floor, with no difference above $2$. Alice walks across it. She starts at $1$. After one step she stands on $3$ at most, after two steps on $5$ at most, then $7$, $9$, $11$, and after six steps on $13$ at most. But she stands on the $16$, for there she stopped. Six steps of at most $2$ give no more than $12$, and she needs $15$. So there is no peaceful floor, and Jorlisk needs at least one peg, whatever anybody lays there. No order was tried for this, and none was left out.

::: {.verse}
**The Mouse from One**

| From One to Sixteen, tile by tile,
|     A mouse can walk in a little while.
| Six steps will do from door to door,
|     However you have laid the floor.
|
| With steps of two she'd reach, at most,
|     Thirteen, and miss her Sunday roast.
| She came to Sixteen. She was fed.
|     "One step was steep," was all she said.
:::

## One step must reach the mean

Alice shares $15$ among six steps. That makes $\frac{15}6=2.5$ for each step, the **mean**, or average. Not every step can lie below the mean, for then the sum would be less than $15$. So at least one step is at least $2.5$, and because differences of whole numbers are whole, it is at least $3$.

This is the pigeonhole principle once more, but this time nobody was shown the boxes. The boxes are the steps of the walk, and into them go the $15$ units that have to be climbed. And if a step goes down? Then only the steps that go up are boxes, and they must hold the $15$ units and all that was lost as well. On the wet floor that was $10+12+1=23$ units in three boxes. If the way is shorter than six steps, there are also fewer boxes. Both make the largest step only larger.

![Figure 5. The walk on the slanting floor: six steps, drawn as six bars. Together they are 15, and the line shows the mean 2.5. At least one bar reaches it, here three do.](figs/05-en.svg)

Why must it be a short walk? On the snake floor one can also go from $1$ to $16$ over all tiles, one number after the other. That is a walk too, and it also climbs $15$. But it has $15$ steps, the mean is $1$, and nobody needs to be told that two different whole numbers differ by at least $1$. The more steps there are, the less each has to carry.

![Figure 6. The long walk on the snake floor: fifteen steps of 1 each. Its mean says nothing about a quarrel.](figs/06-en.svg)

The same walk works on other square floors. With $n$ tiles in a row, the numbers go up to $n\cdot n$. The walk climbs $n\cdot n-1$ and has at most $n-1$ steps in the row and $n-1$ in the column.

| Tiles | To climb | Steps at most | Mean | So some step is at least | Best floor that there is |
|---|---|---|---|---|---|
| 2 by 2 | 3 | 2 | 1.5 | 2 | 2 |
| 3 by 3 | 8 | 4 | 2 | 2 | 3 |
| 4 by 4 | 15 | 6 | 2.5 | 3 | 4 |
| 8 by 8 | 63 | 14 | 4.5 | 5 | 8 |

## What the mean does not see

The last column does not come from the mean. On the floor as one reads, the largest difference is the number of tiles in a row, so $4$ on our floor, and nobody has ever gone below that. In fact nobody can. There is always a difference of at least $4$, and the reason is puzzle 9 of the workshop at the end of this chapter, where it has room. Until then you may take it on trust.

On three by three tiles you can see the gap yourself. The mean is $\frac84=2$ and promises a step of $2$. But lay nine pieces of paper as you like, and each time you will meet a difference of $3$ or more. Trying alone cannot show that it is always so. This too comes from puzzle 9.

![Figure 7. The best floors with two by two and with three by three tiles. The mean promises 2 both times. The first floor keeps to it, the second one has a 3.](figs/07-en.svg)

So the mean gives a true bound and perhaps not the best one. It looks at one walk only and does not know what goes on beside it. It also does not say at which fence the quarrel is. It says "at least one among these six", and Alice has to look.

One recognises such puzzles by two things. They promise that somewhere something is large. And there is a total that stays fixed whatever one does, and that can be shared among few. If no fixed total is in sight, one has to look for it as Alice did, and leave out everything that only adds more parts. With the other half of the sentence one finds something small: at least one part is at most the mean.

## The road so far

![Figure 8. From the large number of floors to one short walk.](figs/08-en.svg)

Jorlisk took the pegs from the floor, and for each she had a piece of a song.

::: {.verse}
**Fifteen Buns**

| Six plates, and fifteen buns to share.
|     The cook puts two on each with care.
| That makes a dozen. Three still wait,
|     And each must climb upon a plate.
:::

One peg she kept in her apron, because one is always needed. Oliver gathered up the dry tickets. Under the $9$ there was a blue stain. It went on under the $4$, the $1$ and the $11$, across the joints, as if it had never heard of tiles. Somebody had spilt paint here, and the stain looked larger than a whole tile. A stain has no numbers, and nobody can count its points. What could one put into boxes here?

## The mathematical secret

> **Mean.** If $k$ numbers have the sum $S$, then at least one of them is at least $\dfrac Sk$, and at least one is at most $\dfrac Sk$.
>
> **The floor.** The numbers $1$ to $16$ lie on four by four tiles, in any order. Then two tiles with a common side differ by at least $3$.
>
> **Why.** A walk of at most $6$ steps leads from $1$ to $16$. Its differences, up minus down, have the sum $15$. So one of them is at least $\frac{15}6=2.5$, and as a whole number at least $3$.
>
> **What it does not say:** where the two tiles are. And $3$ is not the best number that one can prove: that is $4$, here on trust.

How to read the signs: $S$ is the fixed total, $k$ the number of parts, and $\frac Sk$ is the total shared out equally. If all parts were smaller than $\frac Sk$, the sum would be smaller than $k\cdot\frac Sk=S$. If all were larger, the sum would be larger than $S$.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| The mean as a bound | Fifteen buns on six plates | Find something large without searching |
| A fixed total | From 1 to 16 one climbs 15 | Know how much there is to share |
| Few parts | Six steps and not fifteen | Get a strong bound |
| A bound is not the best number | 3 by 3 tiles: promised 2, found 3 | Keep apart what is proved and what is true |

## Think about it

1. Why is it no help to Jorlisk if some steps of the walk go down?
2. What if the floor were one long row of sixteen tiles? What does the mean promise then, and is there a floor without quarrels?
3. What if neighbours could also meet at a corner? How many steps does one need at most from $1$ to $16$, and what does the mean promise?

::: {.answers}
**Answers.** 1. A step down makes the walk lower, and the other steps have to climb that as well. Up minus down stays $15$, so fewer steps have to climb more. 2. From $1$ to $16$ there can be $15$ steps, so the mean promises only $1$. And in fact the order $1$, $2$, $3$ up to $16$ has no quarrel at all. 3. One may now walk slantwise, and then three steps are enough: each step can bring one nearer by a row and by a column. The mean is $\frac{15}3=5$, so some neighbours differ by at least $5$.
:::

## History notes

**Twenty-one girls and twenty-one boys.** In July 2001 the young people at the mathematical olympiad in Washington got a problem about a contest like their own. Twenty-one girls and twenty-one boys take part, each solves at most six problems, and for each girl and each boy there is a problem that both have solved. One has to prove that some problem was solved by at least three girls and at least three boys. A first step is a mean: a girl shares a problem with each of $21$ boys and has only six problems for it, which makes $3.5$ boys for one problem. So each girl has a problem that at least four boys have solved. For the rest one needs a second mean, over the boys, and a table with $21\cdot21$ cells.

*Source: [42nd International Mathematical Olympiad, Washington, 2001](https://www.imo-official.org/assets/documents/problems/2001/2001_eng.pdf), problem 3.*
