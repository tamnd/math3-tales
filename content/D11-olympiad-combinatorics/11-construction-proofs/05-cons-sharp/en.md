---
title: A Red Lamp in Each Row
form: 2
quote: "I walked down six steps and had six biscuits. Nobody had told me to keep to the left. It was a feeling."
by: "A visitor of the arcade, with crumbs on his coat"
---

The tin was empty again. It stood at the foot of the stairs, in the morning it had been full of ginger biscuits, and it was the tin of Nolbren.

The workshop lies under these stairs. Tonight Alice, Oliver and Professor Abel stood on top of them for once. There are six steps, and they get wider towards the bottom. Glass lamps are let into them: one in the first step, two in the second, and so on, up to six in the last. Each step has one cap of red glass, which fits on any of its lamps. The others shine white.

Visitors walk down. From each lamp they step to one of the two lamps just below it, to the left or to the right. For each red lamp under their feet they may take a biscuit. They see all the lamps before they start, and they use their eyes. For weeks Nolbren had put the red caps on the lamp at the left end of each step, since that was the shortest way for a man with sore knees. So each visitor walked down the left edge and took six biscuits.

![Figure 1. The stairs as Nolbren had them. From a lamp one goes to one of the two lamps below it. The walk down the left edge meets six red lamps.](figs/01-en.svg)

"I don't mind baking," he said. "But I want to know for how many." A visitor will always find the walk with the most red lamps. How should he put the six caps, so that even this walk has as few of them as possible? And how many will it have?

You can build the stairs with $21$ coins on a table, one in the first row and six in the last, and turn one coin in each row upside down. Then look for the best walk. Write down your smallest number before you read on.

## Left and right by turns

Oliver ran down and moved the caps. First step: the only lamp. Then the right end, the left end, the right end, the left end, the right end. Now nobody could stay on one edge and take them all.

Count with him. Down the left edge there is a red lamp on step $1$, on step $3$ and on step $5$. That makes three. Down the right edge there is one on step $1$, on step $2$, on step $4$ and on step $6$. That makes four, since on the first step left and right are the same lamp, and after that the right edge has one more turn.

![Figure 2. The red caps by turns at the right and the left end. The left edge has three red lamps, the right edge has four.](figs/02-en.svg)

Four is better than six. They went on. Each of them had a turn at the caps, and the two others looked for a greedy walk. After an hour there were nineteen arrangements on Oliver's sheet. In some of them the best walk had three red lamps, in others four or five, and in none of them only two.

"I find none with two," said Oliver, and this time he did not shut his mouth. "I know. That's a sentence about me."

So they turned to the other half. What is sure, whatever anybody does with the caps? The lamp on the first step is red, and everybody stands on it. From there one reaches both lamps of the second step, and one of these is red. So two biscuits are sure. This is a reason for all arrangements, and it is a correct one.

![Figure 3. What is sure after two steps, and what the sheet shows. Between 2 and 3 there is a gap.](figs/03-en.svg)

Now they had a bound that says "at least two", and nineteen examples that say "three". Both are right, and they do not meet. Then there are two possibilities. Either an arrangement with two is still hiding among those that nobody has tried, or the bound is too low because it gives something away.

## What the bound gives away

Follow a visitor who takes her two biscuits on the first two steps. She now stands on the red lamp of the second step. If the next red cap is at the other end, it is lost for her. The bound gives up at this point.

But there were other walks. One of them goes over the white lamp and has only one biscuit so far, and it can go where the first one cannot. The bound has followed one visitor and forgotten all the others.

So Alice took chalk and sat down on the stairs. She did not follow anybody. She wrote a number beside each lamp: the most biscuits that a visitor can have when she arrives there, with the one for this lamp included.

::: {.verse}
**Ask the Lamps**

| Do not run after one who goes,
| She only knows her way.
| Sit down by every lamp that glows
| And hear what it will say:
|
| "Of all who ever came to me
| The richest one had two.
| My neighbour says that hers had three.
| We hand them down to you."
:::

This takes no searching at all. One comes to a lamp only from the lamps just above it, and there are at most two. So take the larger of their two numbers, and add $1$ if the lamp itself is red. On the first step is a $1$. Here are the numbers for Oliver's arrangement.

| Step | Red lamp | Numbers from left to right |
|---:|---|---|
| 1 | place 1 | $1$ |
| 2 | place 2 | $1,2$ |
| 3 | place 1 | $2,2,2$ |
| 4 | place 4 | $2,2,2,3$ |
| 5 | place 1 | $3,2,2,3,3$ |
| 6 | place 6 | $3,3,2,3,3,4$ |

![Figure 4. Beside each lamp the largest number of red lamps on a walk to it. The numbers climb from step to step, and the last step shows a 4.](figs/04-en.svg)

The largest number on the last step tells what the best walk brings, and nobody has to find the walk. But that is not the main gain. Now all visitors stand on the stairs at the same time.

## How a step hands its numbers down

Alice looked at two neighbouring steps and covered the red cap of the lower one with her hand. What must be there at least?

Take a step with the numbers $1,3,2$. The largest one is the $3$. It can go down to both sides. The $1$ on its left goes down to the left, and the $2$ on its right goes down to the right. So the four lamps of the next step have $1,3,3,2$. All the old numbers are there, and the largest one is there twice.

This works for each step. Choose a lamp with the largest number. Every lamp on its left hands its number to the lower left, every lamp on its right to the lower right, and the lamp itself does both. Then each lamp below gets one number, and no two numbers meet in one lamp. A lamp below may have more than it is given here, because it takes the larger one of two. It never has less. And then Alice took her hand away: the red cap adds $1$ to one of the numbers.

![Figure 5. The step 1, 3, 2 hands its numbers down. The largest number goes to both sides. After that the red lamp adds 1.](figs/05-en.svg)

So add up the numbers of a step. The next sum is at least the old sum, and the largest number once more, and $1$.

Now go down from the top. The first step has the sum $1$, and the largest number is $1$. The second step has at least $1+1+1=3$. Two numbers with the sum $3$ cannot both be $1$, so the largest is at least $2$. Then the third step has at least $3+2+1=6$. In this way one sum leads to the next.

| Step | Sum is at least | Therefore the largest number is at least |
|---:|---:|---|
| 1 | 1 | 1 |
| 2 | $1+1+1=3$ | 2, for two ones make only 2 |
| 3 | $3+2+1=6$ | 2, for three ones make only 3 |
| 4 | $6+2+1=9$ | 3, for four twos make only 8 |
| 5 | $9+3+1=13$ | 3, for five twos make only 10 |
| 6 | $13+3+1=17$ | 3, for six twos make only 12 |

![Figure 6. The least sums of the six steps. From the fourth step on, twos alone are no longer enough.](figs/06-en.svg)

"Three," said Alice. "On each stair, with each arrangement. Already on the fourth step there is a lamp with at least three."

She had not looked at any arrangement to say this. No cap was placed in the whole calculation. That is why it speaks of all of them, and also of the one that Oliver would have tried next.

## Nolbren puts it on the stairs

"Good," said Nolbren. "Three is sure. Then somebody must put three on the stairs."

He went down with the caps and did what a stingy man does. On each step he looked at the numbers that come down from above, and put the red cap on a lamp with the smallest one. If there were several of them, he took the first from the left.

| Step | What comes down | Red cap | Numbers now | Sum |
|---:|---|---|---|---:|
| 1 | | place 1 | $1$ | 1 |
| 2 | $1,1$ | place 1 | $2,1$ | 3 |
| 3 | $2,2,1$ | place 3 | $2,2,2$ | 6 |
| 4 | $2,2,2,2$ | place 1 | $3,2,2,2$ | 9 |
| 5 | $3,3,2,2,2$ | place 3 | $3,3,3,2,2$ | 13 |
| 6 | $3,3,3,3,2,2$ | place 5 | $3,3,3,3,3,2$ | 17 |

No number is larger than $3$. So no walk on these stairs meets a fourth red lamp. And look at the last column. The sums are $1,3,6,9,13,17$, the same as in Alice's table. Nothing was given away any more.

![Figure 7. The stairs as they are today, with the red lamps at the places 1, 1, 3, 1, 3, 5. The largest number is 3.](figs/07-en.svg)

Professor Abel liked to see the reason without numbers too. Cut the stairs into three parts: step $1$, the steps $2$ and $3$, and the steps $4$, $5$ and $6$. Inside a part the red lamp moves two places to the right from one step to the next: $1,3$ in the second part, and $1,3,5$ in the third. A visitor moves at most one place to the right in each step. So if she has met one red lamp of a part, the next ones run away from her. She gets at most one biscuit in each part, and there are three parts.

![Figure 8. Three parts. In each of them the red lamp goes two places per step and the visitor at most one, so she meets at most one of them.](figs/08-en.svg)

So three is the answer, and both halves are on the stairs: at least three with any arrangement, and one arrangement in which nobody gets more.

## What is proved, and what is a list

For six steps, everything is proved. Afterwards a program has also gone through all $720$ arrangements of the caps. In $46$ of them the best walk has three red lamps, in all others more. That agrees with Alice, but we did not need it.

Her calculation does not stop at the sixth step. The seventh sum is at least $17+3+1=21$. This can be seven threes, and with the red cap at place $7$ it is. The eighth sum is at least $21+3+1=25$, and eight threes make only $24$. So with eight steps four are sure, and four are enough, if a new part begins there.

| Steps | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Least sum of the last step | 1 | 3 | 6 | 9 | 13 | 17 | 21 | 25 |
| Biscuits for the best walk | 1 | 2 | 2 | 3 | 3 | 3 | 3 | 4 |

New parts begin at the steps $1$, $2$, $4$ and $8$. Does it go on with $16$ and $32$, so that one more biscuit is due each time the number of steps doubles? This table does not prove it. It is a list of eight sizes, just as Oliver's sheet was a list of nineteen arrangements. A program has continued it up to $200$ steps, and it fits. That it is so for all sizes can be proved, and here we take it on trust.

Nolbren had heard what he needed. He baked three biscuits for each visitor, and on Sunday evening for the first time there was something left in the tin. It was one biscuit. Somebody had walked down without looking at the lamps.

## The road so far

![Figure 9. From the empty tin to three biscuits.](figs/09-en.svg)

::: {.verse}
**Two Sentences**

| "I found no better one," he said,
| And that was surely so.
| It tells how far his search had led.
| The rest we do not know.
|
| "There is no better." Now for this
| A reason has to stand
| For all the ones that he might miss,
| With one good piece at hand.
:::

Five things now stand in the workshop: a board with kings, a list for lamps, a loaf with flags, four boxes and a stair. Which of them can you build again at home, with nothing but cups, beans and a handful of coins?

## The mathematical secret

> **The stairs.** Row $i$ has $i$ lamps, and one of them is red. A walk starts in row $1$ and goes from place $j$ to place $j$ or $j+1$ of the next row.
>
> **The numbers.** Let $f(i,j)$ be the largest number of red lamps on a walk to place $j$ of row $i$. It is the larger one of $f(i-1,j-1)$ and $f(i-1,j)$, plus $1$ if the lamp is red. At the two ends there is only one of them.
>
> **The bound.** Let $S_i$ be the sum and $M_i$ the largest of the numbers in row $i$. Then $S_{i+1}\ge S_i+M_i+1$ and $M_i\ge S_i/i$. From $S_1=M_1=1$ follows $S_i\ge1,3,6,9,13,17$ for $i=1,\dots,6$. So $M_6\ge\frac{17}{6}>2$, that is $M_6\ge3$.
>
> **The example.** With the red lamps at the places $1;\ 1,3;\ 1,3,5$ no walk meets two red lamps of the same group. So no walk has more than $3$.
>
> **Together.** In six rows, $3$ red lamps on a walk are always possible, and $4$ are not always possible. For $n$ rows the number is $k+1$, where $2^k$ is the largest power of two that is not larger than $n$. This last statement is taken on trust here.

How to read the signs: $f(i,j)$ is the number that stands beside the lamp in row $i$ at place $j$. The small $i$ at $S_i$ and $M_i$ says which row is meant. $\ge$ means "at least". $S_i/i$ is the average of the $i$ numbers in row $i$, and the largest number is never below the average. The semicolons separate the three groups.

## Alice's notebook

| Idea | Picture to remember | What it is for |
|---|---|---|
| A gap | Two are sure, three are on the sheet | See that the work is not finished yet |
| What is given away | One visitor followed, all others forgotten | Find the place where a bound can be improved |
| Numbers beside the lamps | The lamp that asks who came by | Know the best walk to each place without trying all walks |
| The sum of a row | The largest number goes down to both sides | Prove that three are sure |
| Red goes two, the walk goes one | The red lamp that runs away | Build the example, and see why it works |

## Think about it

1. The red lamps stand at the places $1,1,1,3,5,6$. Write the numbers beside the lamps. Does a walk get four biscuits?
2. How many biscuits are sure with three steps? Place the caps so that nobody gets more.
3. A friend writes: "I have put red caps on eight steps, and nobody gets more than three." Why do you not have to look at his stairs?

::: {.answers}
**Answers.** 1. The steps have $1$, then $2,1$, then $3,2,1$, then $3,3,3,1$, then $3,3,3,3,2$, and the last one has $3,3,3,3,3,3$. Nobody gets four. 2. Two are sure, since already the first two steps give them. With the caps at the places $1,1,3$ the last step has the numbers $2,2,2$, so nobody gets three. 3. On the eighth step the sum of the numbers is at least $25$. Eight numbers that are at most $3$ make at most $24$. So his stairs have a walk with four, and he has not found it.
:::

## History notes

**Ninjas on a triangle.** Nolbren's stairs come from the International Mathematical Olympiad 2023. There they are called a Japanese triangle: circles in rows, as on our stairs, with one red circle in each row. The walk from the top to the bottom is called a ninja path. The picture beside the problem has six rows, too, and shows a path with two red circles. The question was for any number $n$ of rows: what is the greatest number $k$ of red circles that one can be sure to find on some path, in each such triangle?

*Source: International Mathematical Olympiad 2023, [Problem 5](https://www.imo-official.org/assets/documents/problems/2023/2023_eng.pdf).*

**Red stones against blue stones.** In 2018 there was a problem in which somebody is in the way. Amy and Ben put stones by turns on a board with $20\times20$ places. Amy's red stones must not be one knight's jump apart. Ben's blue stones may go anywhere. She can always place $100$ red stones, and the reason for the first half comes from Tale 11.1: on the $200$ dark squares no two stones are a knight's jump apart, and as Amy begins, she gets at least half of these squares. The other half of the proof belongs to Ben, and it needs a plan that answers each of her moves.

*Source: International Mathematical Olympiad 2018, [Problem 4](https://www.imo-official.org/assets/documents/problems/2018/2018_eng.pdf).*
