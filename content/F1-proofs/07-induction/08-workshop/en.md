---
title: An Evening in the Lamp House
form: 2
quote: "Whoever lit lamp nought washes up. Whoever did not light it also washes up."
by: "Kitchen rules in the lamp house"
---

On the last evening the keeper of the lamps had nothing to do. That had not happened to him for thirty years, and he bore it badly. He counted his matches. He polished the match box.

So Alice cleared the kitchen table, Oliver fetched saucers and coins, and Euclid lay down in the middle, where he was in the way of all three experiments. You can do them too. You need five coins of different sizes, three saucers, some paper with squares and a pencil.

## The laboratory

### First experiment: the tower on the saucer

Put three saucers in a row, and pile five coins on the left one, the largest at the bottom. They are to go to the right saucer. You may move one coin at a time, and no coin may lie on a smaller one. It is the work with the lampshades from 7.5, only that nothing breaks.

*Begin with one coin, then take two, then three. Guess each time how many moves the next tower will need, and write what you find into the table.*

| Coins | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---:|---:|---:|---:|---:|
| Fewest moves | $1$ | ? | ? | ? | ? |

![Figure 1. Three coins on their way. Above the start, below it the position after three moves and the end after seven.](figs/01-en.svg)

The numbers are at the end, after the puzzles, like all the answers to the experiments. If you need more moves, you have not made a mistake, only a walk. Fewer is not possible. Before the largest coin can move, the four others must all lie on one saucer, and after its last move they must all come onto it. That is twice the work for four coins, and one move.

Now write down which coin moves, with $1$ for the smallest. For four coins the list is

$$1,2,1,3,1,2,1,4,1,2,1,3,1,2,1.$$

Look at every second place. There you always find the smallest coin. In the middle stands the largest one, and on both sides of it stands the list for three coins. That is note $4$: note $3$, the largest, note $3$. And between two moves of the smallest coin there is never a choice: only one other move is allowed. So one can do the work without any note, if one only knows where the smallest coin goes. *Watch it. It always runs in one direction through the three saucers, and from the last one back to the first. In which direction must it start with five coins, and in which with four?*

### Second experiment: arms that reach further

This one is the keeper's own. He has bent the arms of brass, and now each lamp lights the lamp that is three steps higher. On paper you draw a row of twenty steps, from $0$ to $19$, and you put a coin on each step whose lamp burns.

*With how few matches can you make all the lamps burn? And what happens if you put the matches on other lamps than the first ones?*

::: {.play #lamp-arms}
![Figure 2. Twenty lamps. Each arm reaches three steps, and there were matches at lamps 0, 4 and 8. Three lamps stay dark.](figs/02-en.svg)

On paper: put a cross on each lamp that gets a match, and go up from there in strides of three. Try it with matches at $0$, $4$ and $8$ as in the picture, then at $0$, $3$ and $6$, then at $0$, $1$ and $2$, and then with two matches only.
:::

Read on when you have tried it. The strides of three cut the staircase into three trails: $0,3,6,\dots$, then $1,4,7,\dots$, then $2,5,8,\dots$ No arm leads from one trail to another. So each trail needs a match of its own, and it burns from this match on. That is why one needs three matches for arms of three steps, and in 7.3 four matches for the stamp of four pence.

| Arms reach | Fewest matches | Where they must stand if all lamps are to burn |
|---:|---:|---|
| $1$ | $1$ | at lamp $0$ |
| $2$ | $2$ | at lamps $0$ and $1$ |
| $3$ | $3$ | at lamps $0$, $1$ and $2$ |
| $4$ | $4$ | at lamps $0$, $1$, $2$ and $3$ |

This is good to know if you prove something with a step that looks back. Ask how far it looks back, and test as many cases at the start.

### Third experiment: the floor with one square missing

Draw a floor of eight by eight squares. Put a button on any square, for the lamp post. Then cut $21$ L-tiles out of paper, each made of three squares. They are to cover all the rest, as in 7.2.

Do not begin at the edge. Begin in the middle, with one tile round the point where the four quarters meet. It covers a square in three of the quarters and leaves out the fourth. *Which quarter must it leave out? What goes wrong if you take another one?*

::: {.play #missing-tile}
![Figure 3. The floor with the lamp post. The first tile covers three of the four squares with a question mark.](figs/03-en.svg)

On paper: lay the first tile, first so that it leaves out one quarter, then another. Count each time how many squares are still to be covered in each quarter, and divide by $3$.
:::

When the first tile lies well, you do the same in each quarter of four by four: again one tile round its middle, and it leaves out the part in which a square is already missing. At the end only pieces of two by two are left, each with one square missing, and such a piece is itself an L-tile. That makes $1+4+16=21$ tiles.

Oliver put the button on eleven different squares, and it always came out. Then he said that he had now tested it enough. Alice looked at him until he laughed himself. There are $64$ squares on this floor, but floors there are without end, and it is the arm that takes care of them.

## Puzzles

1. Add cubes: $1$, then $1+8$, then $1+8+27$, then $1+8+27+64$. Which numbers come out? Compare them with $1,3,6,10$. Make a claim and prove it by induction.
2. Oliver proves that $6\cdot n=0$ for every whole number $n$. "For $n=0$ it is right. Suppose it is right for all numbers up to $n$. Write $n+1=a+b$ with two smaller numbers. Then $6(n+1)=6a+6b=0+0=0$." At which number does it break?
3. In another drawer there are stamps of four and of seven pence. One cannot pay $17$ with them. Show that one can pay each amount from $18$ on. How many matches do you need?
4. Take the numbers $1,1,2,3,5,8$ and put squares with these sides together as in Figure 4. What is the sum $1+1+4+9+25+64$? What comes out if you go on?
5. A path is two squares wide and ten squares long. You cover it with dominoes, each on two squares. In how many ways can you do it? Ask how the last piece of the path is covered.
6. Calculate $(x+2)^4$ with row $4$ of the triangle.
7. Multiply three numbers that follow each other, like $4\cdot5\cdot6=120$. Why can the product always be divided by $6$? The answer lies in 7.6.
8. A heap of a million grains of sand is a heap. If one takes one grain away from a heap, a heap is left. So one grain is a heap too, and nothing at all is a heap. What is wrong here?

![Figure 4. Squares with the sides 1, 1, 2, 3, 5 and 8 in one rectangle.](figs/04-en.svg)

::: {.answers}
**Answers.**

1. $1,9,36,100$. These are the squares of $1,3,6,10$, so the claim is $1^3+2^3+\dots+n^3=\bigl(\frac{n(n+1)}2\bigr)^2$. For $n=1$ both sides are $1$. In the step one adds $(k+1)^3$ to $\frac{k^2(k+1)^2}4$. Written with the denominator $4$, the new cube is $\frac{4(k+1)(k+1)^2}4$. Now $(k+1)^2$ stands in both terms, and one takes it out: $\frac{(k+1)^2}4\,(k^2+4(k+1))$. The last bracket is $k^2+4k+4=(k+2)^2$. So it is the claim for $k+1$.
2. At $1$. It cannot be written as a sum of two smaller whole numbers, for from $0$ and $0$ one gets only $0$. The step from $0$ to $1$ is missing, and lamp $1$ is dark. If $6\cdot1$ were $0$, all the rest would be right.
3. One stamp of four more takes one from $n$ to $n+4$. So four matches in a row are needed: $18=4+7+7$, $19=4+4+4+7$, $20=4+4+4+4+4$, $21=7+7+7$.
4. $104=8\cdot13$, for the rectangle is $8$ high and $13$ wide. The next square has the side $13$ and lies along the long side. Then the rectangle is $13$ by $21$. Let $F_1=1$, $F_2=1$, $F_3=2$ and so on be the sides, each the sum of the two before. In general $F_1^2+F_2^2+\dots+F_n^2=F_n\cdot F_{n+1}$, and the step is just this one new square: $F_nF_{n+1}+F_{n+1}^2=F_{n+1}(F_n+F_{n+1})=F_{n+1}F_{n+2}$.
5. At the end either one domino stands across the path, or two lie side by side along it. So the number for $n$ is the number for $n-1$ plus the number for $n-2$, with $1$ way for length $0$ and $1$ for length $1$. This is the keeper on the stairs in 7.5, and there are $89$ ways.
6. $x^4+4x^3\cdot2+6x^2\cdot4+4x\cdot8+16=x^4+8x^3+24x^2+32x+16$. With $x=1$ it is $81=3^4$.
7. To choose three things out of $n+2$ there are $\frac{(n+2)(n+1)n}6$ ways, and a number of ways is a whole number. For $4\cdot5\cdot6$ there are $20$ ways to choose three out of six.
8. This is an induction that goes down. Its first slip is "a million grains are a heap", and its second is "one grain fewer is still a heap". The fault is in the second slip. It is to hold for each number of grains, but the word "heap" does not tell us how many grains a heap must have, and so nobody can check it. Induction needs a claim that is true or false for each number.

**The three experiments.** *The tower* needs $1$, $3$, $7$, $15$ and $31$ moves.

*The smallest coin.* With an odd number of coins it goes to the goal at once, and then on in this direction. With an even number it goes first to the middle saucer.

![Figure 5. The three saucers as a ring, and the way of the smallest coin.](figs/05-en.svg)

The reason lies in the notes. A single coin goes from the left straight to the right, one arrow in the ring on the left. Note $2$ calls note $1$ twice, for the ways from the left to the middle and from the middle to the right. These are two arrows in the other ring, so with two coins the smallest one runs the other way round. Note $3$ calls note $2$ for the same two ways, and the direction changes once more. So it is with each further coin.

*The arms.* Three matches are enough, at $0$, $1$ and $2$. With $0$, $4$ and $8$ the lamps $1$, $2$ and $5$ stay dark, and from $6$ on all burn. With $0$, $3$ and $6$ only every third lamp burns, for ever. Two matches are never enough.

*The first tile* leaves out the quarter in which the post stands. Then one square is missing in each quarter, and $15$ are to be covered, five tiles in each. If the tile leaves out another quarter, that one has all its $16$ squares, and the quarter with the post has only $14$. Neither $16$ nor $14$ can be divided by $3$.
:::

## The notebook of the chapter

It was late, and nobody wanted to be the first to go. Alice wrote the seven tales on one page, and the keeper held a lamp for her, although four others were burning in the kitchen.

| Tale | What it says | Picture to remember | Take care |
|---|---|---|---|
| 7.1 | A first lamp and an arm are enough for all whole numbers | The match and the brass arm | Without the match everything stays dark |
| 7.2 | In the step only what is new is added | One more column, one tile round the middle | The step must hold for each $k$, also for the smallest |
| 7.3 | The step may use all earlier cases | Four stamps, four matches | As many starts as the step looks back |
| 7.4 | A set of whole numbers that is not empty has a smallest one | The lowest lamp that never burns | With fractions there may be no smallest one |
| 7.5 | A rule may call itself, if it goes down to a ground | Note $8$ asks note $7$ | Look down, and far enough |
| 7.6 | Each number of the triangle is the sum of the two above | The cat's last turn | $(a+b)^2$ is not $a^2+b^2$ |
| 7.7 | A clerk checks two slips and not a thousand lamps | The stamp at the window | Read yourself what the claim says |

::: {.verse}
**The Keeper's Good Night**

| For thirty years I climbed the stair
|     And lit them, one by one,
| And always there were more up there
|     When all my work was done.
|
| Now one small match is all I need.
|     Each arm hands on the light,
| And any step to which they lead
|     Will burn by day and night.
:::

## The next door

In the morning they said goodbye. The keeper of the lamps gave away what he did not need any more. Alice got the last match of the box. Oliver got two old oil jugs. One holds three litres and the other five, and neither has a mark on it. Euclid gave nothing, and came along as far as the first bend.

Professor Abel weighed the jugs in his hands and looked up the staircase once more. One can climb by one step at a time, he said, and then one gets everywhere. That was the whole chapter. But what can one reach by steps of three and of five, if one may also go down?

![Figure 6. A stride of three and a stride of five up from step 0, and a stride of three down from step 5.](figs/06-en.svg)

Oliver went up to step $5$, then three down to step $2$. He wanted to go three down once more, and there was no staircase left. He came back and looked thoughtfully into the smaller jug. *Can he get to step $1$? And what does this have to do with two jugs?*
