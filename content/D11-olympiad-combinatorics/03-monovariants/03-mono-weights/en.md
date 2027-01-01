---
title: Pegs Want to Go Up
form: 2
quote: "From down here the peppermint looks near. From up there, I am told, it looks near too."
by: "A peg in the seventh row below the line"
---

On the back wall of the marble hall hung a peppermint that nobody had ever eaten. It hung on a thread in front of a board with holes, five rows above a white line, and it had been green once.

Below the line there was a wooden peg in every hole. Above the line all holes were empty. The board ran down through a slot in the floor towards the sea, and it had no end there, or at least nobody had heard of one. Corbren, who finds it hard to say no, had given his word: whoever needed another row of holes with pegs in it would get it, at the bottom or at the sides, and however many he asked for. He brought each new peg between two fingers, like an egg.

Two things are allowed. A peg may **jump** over a peg next to it, to the left, to the right, up or down, into the hole directly behind, if that hole is empty. And the peg that was jumped over must be taken out of the board. Who brings a peg into the hole behind the peppermint may have the peppermint.

![Figure 1. The board. Below the line each hole has a peg, without end. The goal is the hole in row 5.](figs/01-en.svg)

Can it be done? Draw squares on a sheet of paper, draw a line across, and lay coins below it. How many coins do you need to bring one of them into row 1? And into row 2?

## Two, four, eight, twenty

For row 1 two pegs are enough, one below the other. The lower one jumps over the upper one, and there it stands. Row 2 takes four.

![Figure 2. Four pegs bring one peg into row 2. Each jump uses up one peg, so three jumps leave one peg.](figs/02-en.svg)

Row 3 took them half an hour and eight pegs. Alice wrote the numbers 2, 4 and 8 on the wall and felt that she knew the rest. But with sixteen pegs row 4 would not work, and only with twenty did they find a way. You will see it further on.

| To reach row | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Pegs that are needed | 2 | 4 | 8 | 20 | ? |

"Fifty, then," said Oliver. "Or a hundred, to be safe."

Corbren nodded and went for pegs. Oliver called the pegs that set out together an **army**. The army of fifty did not get there. From the army of a hundred, which Corbren had brought between two fingers, a peg came into row 4 with three others near it, and there it stuck. Oliver asked for the tenth row below the line, and for the twentieth. But a peg down there must jump to come up, each jump costs a peg, and the longer the way is, the less is left of those who set out.

On the wall there were now fourteen pictures of armies that had not arrived. They look like a proof, and they prove nothing. Fourteen failures tell us about fourteen attempts, and there are endlessly many others. To say "it cannot be done", one needs a reason that also covers the attempts that nobody has made.

## What a peg is worth

"Why should they all count the same?" asked Alice. "One that is near the top is worth more than one in the cellar."

So she gave up counting pegs and began to weigh them. Each hole gets a weight that depends on its **distance** from the goal. This is the number of steps from hole to hole, sideways and up. The goal itself has the weight $1$. One step away the weight is some number $x$, which is smaller than $1$. Two steps away it is $x\cdot x=x^2$, three steps away it is $x^3$, and so on. The weight of a whole position is the sum of the weights under its pegs.

How large should $x$ be? That depends on what we want, and we want a number that no jump can make larger. The jump to worry about is the one that goes straight towards the goal. Two pegs at the distances $2$ and $1$ disappear, and one peg stands in the goal. Before the jump they weigh $x^2+x$, and after it there is the weight $1$.

| We try | Before, $x+x^2$ | After | The jump makes the weight |
|---|---|---:|---|
| $x=0.5$ | $0.5+0.25=0.75$ | $1$ | larger, so this is useless |
| $x=0.6$ | $0.6+0.36=0.96$ | $1$ | still a little larger |
| $x=0.62$ | $0.62+0.3844=1.0044$ | $1$ | a little smaller |

Between $0.6$ and $0.62$ there is a number with which the two sides agree exactly:

$$x+x^2=1,\qquad x=\frac{\sqrt5-1}2\approx0.618$$

We take this one. Then nothing is lost in the best jump, and nothing is gained.

![Figure 3. The weight of each hole near the goal, for x = 0.618, rounded to three places. Holes at the same distance have the same weight. The lowest row shows the topmost pegs of the full board, just below the white line.](figs/03-en.svg)

Further away from the goal this stays as it is, because all weights only shrink together. If one multiplies $x^2+x=1$ by $x$, one gets $x^3+x^2=x$, and so on for each distance. In Figure 3 one can check it: $0.236+0.382=0.618$.

But not each jump goes straight towards the goal. A peg that jumps takes two steps in a straight line, and each step leads one nearer to the goal or one farther away. Either both steps lead nearer, or both lead away, or the first leads nearer and the second away, because the peg passes the column or the row of the goal. First away and then nearer is not possible in a straight line. So there are three kinds of jumps, and no more.

![Figure 4. The three kinds of jumps. The pale pegs vanish, and the dark peg is the one that arrives. The weight never becomes larger.](figs/04-en.svg)

If a peg jumps towards the goal, the weight stays the same. If it jumps away from the goal, two pegs vanish that are both nearer than the new one, so the weight falls. And if it jumps across the column of the goal, it comes down just as far from the goal as it was before, and the weight of the peg in the middle is lost. The same happens when it jumps across the row of the goal. So the weight of the whole position can stay or fall, but **no jump can make it larger**. It is a monovariant.

The total of the bells and the pairs of the marbles changed at every move, and so they could promise an end. The weight is a monovariant of the other sort. In the best jumps it stands still, so it does not tell us that the jumping stops. But that is not our question. We want to know whether the goal can be reached, and for this it is enough that the weight never grows. A peg in the goal weighs $1$. So an army that weighs less than $1$ at the start will never get there, whatever jumps it makes.

::: {.verse}
**The Peg's Arithmetic**

| Two of us went, and one arrived,
|     A single peg of wood.
| It weighs as much as both of us
|     Together, where we stood.
|
| Another jumped the other way
|     To look down at the sea.
| Three quarters of the weight is gone,
|     As far as I can see.
:::

## How much does an endless army weigh?

Oliver's armies were different each time, but all of them were parts of one army, the full board. So Alice weighed that. It has endlessly many pegs. Is an endless sum not endlessly large?

She took a wooden lath and called its length $1$. Because of $1=x^2+x$ she could saw it into a piece of length $x^2$ and a rest of length $x$. Because of $x=x^3+x^2$ she could saw the rest into a piece $x^3$ and a new rest $x^2$. From this rest came a piece $x^4$ and a rest $x^3$, and so on. Each time the rest is only $0.618$ of the rest before, so it becomes as small as one likes, and no part of the lath is left over for ever.

![Figure 5. One lath, sawn again and again. The blue pieces are x², x³, x⁴ and so on, and the grey rest goes to nothing. So all the pieces together have the length 1.](figs/05-en.svg)

$$x^2+x^3+x^4+x^5+\cdots=1$$

Endlessly many pieces, and they all come out of one lath. If one starts later, everything is smaller by the same factor: $x^3+x^4+\cdots=x$, and $x^4+x^5+\cdots=x^2$, and $x^5+x^6+\cdots=x^3$. The sum is always the power **two places before its first one**.

Now to the board. Under the goal stands the middle column. Its top peg is $5$ steps away from the goal, the next one $6$, then $7$. So this column weighs $x^5+x^6+\cdots=x^3$. In the column beside it each peg is one step farther away, so the column weighs $x^4$, and the next one $x^5$, and so on.

![Figure 6. The weight of each column, written above it. All columns on the right weigh x⁴ + x⁵ + ... = x² together, and so do all columns on the left.](figs/06-en.svg)

All columns to the right of the middle weigh $x^4+x^5+x^6+\cdots=x^2$ together. All columns to the left weigh $x^2$ as well. So the whole army weighs

$$x^3+x^2+x^2=(x^3+x^2)+x^2=x+x^2=1$$

Alice put down her pencil. The endless army weighs exactly $1$, and the goal weighs exactly $1$.

"Then it just fits!" cried Oliver.

It just does not. Whoever gets to the goal gets there after some number of jumps, and in so many jumps only finitely many pegs can take part. All the others stand in their holes and watch. So somewhere a peg is left out, in fact endlessly many, and each of them had a weight that is missing from the sum. **Each finite part of the army weighs less than $1$.** No jump makes up for it. A peg in the goal would weigh $1$. So none ever gets there, not with a hundred pegs and not with a million.

## What the weight does not forbid

If the goal is one row lower, each peg is one step nearer to it, and each weight is divided by $x$. In this way one finds the weight of the whole army for the other rows too.

| Goal in row | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Weight of the whole army | 6.854 | 4.236 | 2.618 | 1.618 | 1 |

For row 4 there is $1.618$, and that is more than $1$. Does this show that row 4 can be reached? No. It shows only that the weight does not forbid it. Whoever says "it can be done" must do it, and here it is done.

![Figure 7. Twenty pegs bring one peg into row 4. Each picture shows the pegs before its jumps, and the numbers give the order of the jumps. After jump 19 one peg is left, and it stands in the goal.](figs/07-en.svg)

These twenty pegs weigh exactly $1$ together, for the goal in row 4, so not one of the nineteen jumps may lose anything. None does. Whether fewer than twenty could be enough is another question. The answer is no, but this we take on trust here. The history notes say where it stands.

## The road so far

This is the sign of such a problem: something gets used up on the way to a goal. Then give each place a weight, as small as it can be without any move making the whole heavier, and weigh the start.

![Figure 8. The way from the failed attempts to the reason. The boxes say what is checked at each step.](figs/08-en.svg)

Corbren thought about this for some time. Then he climbed on his stool, took the peppermint off its thread and broke it into three parts, since it was no longer waiting for anybody. It tasted of dust and a little of the sea.

Alice put the last peg back into its bucket. On this board each jump had cost something. But suppose that, for each thing you give away, you get a whole handful back. Could that ever come to an end?

## The mathematical secret

> **Weights.** Let $x=\dfrac{\sqrt5-1}2$, so that $x+x^2=1$. A hole at the distance $d$ from the goal has the weight $x^d$.
>
> **Each jump.** Towards the goal: $x^{d+2}+x^{d+1}=x^d$, so the total weight stays the same. Away from the goal, or across its row or column: the total weight falls.
>
> **Endless sum.** $x^n+x^{n+1}+x^{n+2}+\cdots=x^{n-2}$.
>
> **Row 5.** All pegs below the line weigh exactly $1$, so finitely many of them weigh less than $1$. The goal weighs $1$. So no finite number of jumps brings a peg into row 5.
>
> **Rows 1 to 4** can be reached, with 2, 4, 8 and 20 pegs.

The three points after the last plus sign mean that the sum goes on without end. Its value is the length that the pieces fill up, when one adds more and more of them.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Weight for each place | A peg near the top and a peg in the cellar | Turn a position into one number |
| Choice of $x$ | The best jump loses nothing | Get a bound that is as sharp as possible |
| Three kinds of jumps | Nearer, farther, across | Be sure that no jump was forgotten |
| Endless sum | A lath that is sawn again and again | Weigh endlessly many pegs |
| A missing peg | The army on tiptoe, just below 1 | Show that something cannot be done in any way |
| Not forbidden | Twenty pegs and nineteen arrows | Remember that only moves show that it can be done |

## Think about it

1. Why is it not enough to check the jump towards the goal?
2. What goes wrong with the proof if one takes $x=0.5$, and what goes wrong with $x=0.9$?
3. The peppermint hangs in row 5 above the middle of the board. Does it help to hang it in row 5 farther to the right?

::: {.answers}
**Answers.** 1. The promise is "no jump makes the weight larger". If one kind of jump has not been checked, somebody could use exactly this kind to gain weight, and the whole reason would have a hole. 2. With $x=0.5$ the jump towards the goal raises the weight from $0.75$ to $1$, so the weight of the start forbids nothing. With $x=0.9$ no jump raises the weight, but the army is far too heavy: three pegs at the distances $5$, $6$ and $6$ already weigh $0.59+0.53+0.53$, which is more than $1$. Then the weight allows too much. 3. No. The board goes on to both sides without end, so below the new place the army looks just the same.
:::

## History notes

**Conway's soldiers.** The mathematician John Conway, who was born in Liverpool in 1937, thought of this problem in 1961. He found weights like those of our story and proved with them that no army gets farther than four rows, if it jumps only along rows and columns. In 2007 George Bell, Daniel Hirschberg and Pablo Guerrero-García gave the sizes of the smallest armies for the four rows, 2, 4, 8 and 20 pegs, with a book by John Beasley as their source. They ask the same question, how small an army can be, also for armies that may jump along the diagonals, and those get farther.

*Source: G. I. Bell, D. S. Hirschberg and P. Guerrero-García, "The minimum size required of a solitaire army", Integers 7 (2007), G07; MacTutor History of Mathematics, "John Horton Conway".*
