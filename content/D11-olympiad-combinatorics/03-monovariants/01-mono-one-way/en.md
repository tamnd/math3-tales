---
title: Minus Signs Everywhere
form: 2
quote: "I add up to minus thirteen, and then they ask me why I am so loud."
by: "The bell of column 3, when somebody asked"
---

Most bells ring to say that somebody has come. The bells on the wall of the marble hall rang to complain. Two of the six had begun at noon, they did not keep time with each other, and there was no door to open that would have made them stop.

This suited nobody less than Corbren, who keeps the marble run. When he lets a marble go, he takes off his cap and listens until it has come to rest at the bottom, and only then does he put the cap on again. Since noon he had not heard one marble arrive. So he had stood there since noon with his cap in his hand, and his ears were getting cold.

Under the bells hung a board with nine flaps in three rows and three columns. Each flap has a number on the front, and the same number with the other sign on the back: behind $3$ there is $-3$, and behind $-6$ there is $6$. Each row and each column has a bell and a lever of its own. The bell adds up the three numbers of its line. If the sum is negative, it rings. The lever turns over all three flaps of its line at once, but it is locked while its bell is silent. Only a bell that rings sets its lever free.

![Figure 1. The board at noon. The orange bells ring: row 2 adds up to −1, and column 3 to −13. An orange knob marks a lever that is free.](figs/01-en.svg)

Can one always bring the bells to rest, whatever numbers stand on the flaps? And can one go about it so clumsily that they ring for ever?

Before you read on, try it. Write the nine numbers on nine slips of paper, each with the other sign on its back, and turn a whole row or a whole column whenever its sum is negative.

## Oliver runs

Oliver took the nearest lever that was free, the one of row 2. The flaps clattered round. In place of $-1$, $6$, $-6$ there now stood $1$, $-6$, $6$. The sum had been $-1$, and now it was $1$.

![Figure 2. One pull of the lever of row 2. Three flaps turn over, and the sum of the row turns over with them.](figs/02-en.svg)

The bell of row 2 was silent at once, and for as long as it takes to be pleased with oneself Oliver was pleased. Then column 2 began. It had been as quiet as a column can be, with the sum $11$. But it had a flap in row 2, its $6$ was now a $-6$, and $3-6+2$ is $-1$.

So he pulled column 2. Now row 1 and row 3 rang. He pulled row 1, he pulled row 3, and there was column 1, which had not said a word all day. Whoever repairs a row may well spoil a column, because each flap belongs to two lines and cannot turn for one of them alone.

![Figure 3. The board at the start and after each of Oliver's five pulls. The blue frame shows the line that he pulls next, and the orange marks are the bells that ring. After the fifth pull there is none.](figs/03-en.svg)

After the fifth pull it was quiet. Corbren lifted one finger, far away a marble clicked, and he put on his cap.

But was that luck? Another board will come tomorrow, and a boy can run only for so long. Oliver wanted to be able to promise the end before he began, so he looked for something that got better with each pull. First he counted the bells that rang, and then the minus signs.

| After pull | Lever | Bells that ring | Minus signs |
|---|---|---:|---:|
| start | | 2 | 4 |
| 1 | row 2 | 2 | 3 |
| 2 | column 2 | 3 | 4 |
| 3 | row 1 | 1 | 3 |
| 4 | row 3 | 1 | 2 |
| 5 | column 1 | 0 | 1 |

The second pull spoils both. It made more bells ring and it made more minus signs. So neither of the two numbers can promise anything. A number that sometimes gets worse can get worse again, and perhaps it can go round in a ring.

::: {.verse}
**The Repairer**

| He hushed a row. A column cried.
|     He ran to hush it too.
| Two rows woke up on either side
|     And wanted something new.
|
| "I mended you!" he told the row.
|     "You did," the row agreed,
| "But that was half an hour ago,
|     And now I am in need."
:::

## One number for the whole board

Alice had stopped looking at the lines. Each of them cared only for itself, and it was no use asking an offended bell how the board was getting on. She wanted one number that belonged to all nine flaps, so she did the plainest thing one can do with nine numbers. She added them up. At noon the **total of the board** was $T=4$.

What does a pull do to $T$? It changes three flaps. The other six do not notice. So $T$ changes just as much as the sum of the pulled line, and about this sum we know two things. It was negative, or the lever would have been locked. And it changes its sign, because each of its three numbers does. A line with the sum $-3$ becomes a line with the sum $3$, and then $T$ has grown by $6$. In general:

$$-s\ \longrightarrow\ s,\qquad T\ \longrightarrow\ T+2s\qquad(s>0)$$

![Figure 4. The fourth pull, row 3. The six flaps that are not touched keep their sum, 15. Before the pull, row 3 takes 3 away from it. After the pull, row 3 adds 3. So the total goes from 12 to 18.](figs/04-en.svg)

It does not matter whether the line is a row or a column, or how many bells wake up somewhere else. Here is the same run again, with the total in the last column.

| Pull | Lever | Sum of the line before | and after | Total $T$ |
|---|---|---:|---:|---:|
| start | | | | 4 |
| 1 | row 2 | −1 | 1 | 6 |
| 2 | column 2 | −1 | 1 | 8 |
| 3 | row 1 | −2 | 2 | 12 |
| 4 | row 3 | −3 | 3 | 18 |
| 5 | column 1 | −6 | 6 | 30 |

The bells say "better" and "worse" in turn. The total says only "better". A number like this, which belongs to the whole position and never goes back, whatever move the rules allow, is called a **monovariant**. In Chapter 2 we looked for numbers that stay the same at each move. A monovariant may change, but only in one direction. It may also stand still at some moves, and we shall meet two in this chapter that do. The total of the board does more than it must: it grows at every pull, and we need this now.

## Why it cannot go on for ever

"It always grows, so it must stop," said Oliver.

That was half of a reason. The number of seconds since noon grows too, and it has no plans to stop. Something must stand in the way, and here it is a ceiling. Whatever one turns, a flap with a $6$ can give the total at most $6$. If all nine flaps showed their positive side, the total would be

$$2+3+1+1+6+6+5+2+6=32$$

and more than $32$ it can never be. Nor can it creep towards this ceiling in smaller and smaller steps. The sums are whole numbers, so $s$ is at least $1$, and each pull lifts $T$ by at least $2$. From $4$ to $32$ there are $28$, so there is room for at most $28:2=14$ pulls. Oliver could have run as foolishly as he liked. After the fourteenth pull at the latest, there would have been no lever left to pull.

![Figure 5. The total after each pull. Each step is at least 2 high, and no step can go through the ceiling at 32.](figs/05-en.svg)

There is a second reason, and it needs no whole numbers. Each flap shows one of two sides, so there are $2^9=512$ ways in which the board can look. If $T$ grows at each pull, no way of looking can come back, because it would bring its old, smaller total with it. So after at most $511$ pulls nothing is left that one has not seen. That is a much worse bound than $14$, but it also holds for a board full of fractions.

And when it stops, what do we know? It stops only if no lever is free. This means that no bell rings, and so no line has a negative sum. We have found out something about tables of numbers that had nothing to do with bells. **In every table of numbers one can choose whole rows and columns and change their signs so that in the end no row and no column has a negative sum.** This holds for any number $m$ of rows and any number $n$ of columns. The pulled line still turns from $-s$ to $s$, and there are still only finitely many ways for the board to look, $2^{mn}$ of them. Nobody has to guess which lines. One pulls until it is quiet, and the rising number promises that it will be quiet.

## What the total does not say

Then Alice put the flaps back as they had been at noon and pulled one single lever, the one of column 3. All the bells stopped. It was the same board that Oliver had reached after five pulls. He looked at that lever for some time, as one looks at a bridge after one has swum.

The total does not know the shortest way. It does not even know where the way ends. Begin with row 2, then pull column 3 and column 2, and the bells are silent too, but on another board.

![Figure 6. Two silent boards that come from the same start. On the right the total is only 10, and row 1 adds up to exactly 0, which offends nobody. The sums of the lines stand at the edges.](figs/06-en.svg)

On the right the total could be larger, for the left board has $30$. But no lever is free, so nobody can move. A monovariant promises that we come to rest. It does not promise that we come to rest at the best place.

And it lives on the rules. Corbren had heard the word "locked" and did not like it. Slowly he went from lever to lever with his oil can, and then each of them moved whenever one liked. Oliver pulled row 1 on the quiet board. Its sum was $6$, so the total fell from $30$ to $18$. He pulled it again, and the total was $30$. He could have gone on like this until supper. As soon as lines with a positive sum may be turned as well, $T$ goes up and down, and it tells us nothing at all.

## The road so far

So this is the sign by which one knows such a problem: a repair in one place can do damage in another. Then it is no use to follow the damage round the board. Look for one number for the whole, check what every allowed move does to it, and then look for the ceiling or the floor.

![Figure 7. What one has to do, and what each step gives.](figs/07-en.svg)

::: {.verse}
**What the Ceiling Said**

| Climb any crooked way you please,
| By twos and fours, or more than these,
| While bells complain to left and right.
| I shall not move by day or night.
| You never fall. I never rise.
| So you must stop. That's no surprise.
:::

Corbren screwed the locks on again. In the quiet one could hear a marble in the longest gutter, then two marbles, and then a click, as if one had pushed the other. Can a thing that gets pushed about ever come to rest, if each one that gives way disturbs the next?

## The mathematical secret

> A **monovariant** of a process is a number that belongs to each position and never goes back. At every move that the rules allow, it changes in one fixed direction or stands still.
>
> **To prove that a process stops**, this is not enough. The number must change at every move, or at least it must not be able to stand still for ever. And there must be a reason why it cannot change without end.
>
> **Table of numbers.** A move changes all signs in a row or a column with a negative sum $-s$. The total $T$ of the table then grows by $2s$, so it never stands still.
>
> **Why it ends.** $T$ is never larger than $A$, the sum of the numbers without their minus signs. If all numbers are whole, each move adds at least $2$, so there are at most $\dfrac{A-T}2$ moves from a table with the total $T$.
>
> **Without whole numbers.** The table can look in only finitely many ways, and none comes back, so it ends too.
>
> **At the end** no row and no column has a negative sum. So each table has such a choice of signs.

The arrow in the story says "becomes". The sum of a number without its minus sign is often called the sum of the absolute values. This sum $A$ does not change when one turns flaps, so it is an invariant, and it holds the ceiling up for the monovariant.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| Monovariant | The total of the board under the six bells | See progress that no single line shows |
| Check the move | Six flaps do not notice | Know that it grows each time, and not only in the examples |
| Ceiling and least step | A stair under a ceiling | Promise the end, and a bound for the number of moves |
| No position comes back | One board, 512 ways to look | Promise the end also for fractions |
| What it does not say | Two silent boards, 30 and 10 | Not to take the end for the best place |

## Think about it

1. Why does the bell of a line with the sum $0$ not ring? What would go wrong with the promise if such a line might also be turned?
2. Another board has the numbers $-1$, $2$ in the first row and $3$, $-5$ in the second. How many pulls can there be at most?
3. Suppose that all numbers are halves, such as $1.5$ or $-0.5$. How small can one step of the total be now?

::: {.answers}
**Answers.** 1. The sum $0$ is not negative, so the bell has no reason to ring. If one turns such a line, the sum is $0$ again and the total does not grow. Then one could turn it again and again, and nobody could promise an end. 2. The total is $-1$, and the ceiling is $1+2+3+5=11$. That is a room of $12$, and so there are at most $6$ pulls. 3. The sum of a line is now a multiple of $0.5$. If it is negative, it is at most $-0.5$, and the total grows by at least $1$. So the same reason works, with another least step.
:::

## History notes

**A pentagon in Warsaw.** On 9 July 1986, in Warsaw, the International Mathematical Olympiad set a problem with the same heart. At each corner of a regular pentagon stands a whole number, and the sum of the five is positive. If three numbers $x$, $y$, $z$ stand side by side and the middle one is negative, they may be replaced by $x+y$, $-y$ and $z+y$. This goes on as long as one of the five is negative. The question was whether it has to end. Here the total does not help, because it stays the same at each move. One has to find a better number, and in our workshop you can watch one fall.

*Source: International Mathematical Olympiad, official paper of 1986, problem 3.*
