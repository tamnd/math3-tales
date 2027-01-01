---
title: The Evening of the Wedding Plate
form: 2
quote: "It was a wedding present. It is round, it has never been anything else, and I had always thought that this was enough."
by: "The paver's sister, about her plate"
---

The only round plate at the Paving Branch belonged to the paver's sister. She had been given it for her wedding, and she did not lend it. But she was willing to bring it herself and to sit beside it. So on Sunday evening there were seven people around the kitchen table: the paver and his sister, the painter, the stone cutter, Professor Abel, Alice and Oliver. The foreman looked in through the window.

The professor's row began with 1, 2, 4, 8, 16. The painter had already written the next number on his cart. This page tells you what they did, so that you can do it too. The answers stand at the end of the puzzles, and you should have your own number on paper before you go there.

## The laboratory

### First experiment: the plate and the thread

You need a round plate, a sheet of paper, a pencil and a ruler. (In the kitchen they had thread and drawing pins, until the sister saw the drawing pins.) Draw a line around the plate. Put dots on this rim, and join each dot with each other dot by a straight line. Now count the pieces into which the round sheet is cut. If three lines meet in the same point, move one dot a little, so that at most two lines cross at each place.

![Figure 1. Two, three, four and five dots on the rim, with all lines between them.](figs/01-en.svg)

| Dots on the rim | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Lines | 0 | 1 | 3 | 6 | 10 | ? |
| Crossings | 0 | 0 | 0 | 1 | 5 | ? |
| Pieces | 1 | 2 | 4 | 8 | 16 | ? |

First say how many pieces there will be with six dots. Then draw them, on a large sheet and with a sharp pencil, and count twice. Give each piece its number while you count.

And then ask for a reason. Lay the ruler down for one new line and watch what it does. It cuts a piece in two where it begins. What happens each time it crosses a line that is already there? From this you can find a way to calculate the pieces from the row of the lines and the row of the crossings.

### Second experiment: who has to work

You need four coins of different sizes and a sheet of paper with three squares drawn on it. Pile the coins on the first square, the largest at the bottom. Only one coin moves at a time, and never may a larger one lie on a smaller one. The whole pile must go to another square. This is the tower from 6.1 and from the Foundations, Chapter 7, and you know that four discs need 15 moves. This time the question is another one: how are the 15 moves shared out among the four coins?

Guess first, and write down four numbers with the sum 15. The largest coin moves once, that much is certain. Then play, and make a mark for a coin each time it moves.

![Figure 2. The way for three coins. Under each picture stands the coin that has just moved.](figs/02-en.svg)

If you lose the thread, use the paver's rule. The squares have the numbers 1, 2 and 3, and the pile stands on square 1.

1. The moves 1, 3, 5 and so on belong to the smallest coin. It goes from square 1 to 2, from 2 to 3, and from 3 back to 1.
2. The moves 2, 4, 6 and so on belong to the two squares where the smallest coin does not lie. Compare their top coins. The smaller one goes to the other square. If one of the two squares is empty, the top coin of the other goes there.

One has to remember only whose turn it is. Four coins arrive on square 3 in this way, and three coins on square 2. If you want them on the other square, send the smallest coin round the other way.

Here is a second question for those who have finished. Which coin moves in move 12? Try to say it without playing again.

### Third experiment: the painter's four orders

In 6.2 the painter wanted the number of his coloured paths, and the rule was $a_n=a_{n-1}+2a_{n-2}$. All rows that keep this rule are mixtures

$$a_n=b\cdot2^n+c\cdot(-1)^n.$$

Since then the painter has become fond of the rule and has made rows of his own, with other first numbers. He wrote four of them on boards and hung a cloth over all but the first two places. The sister believes that he has made a mistake in one of them. *Hit the first two numbers of each board with the two amounts, lift the cloth, and find the board that does not keep the rule.* Before you begin, guess: if the first two places fit, at how many of the three hidden places will the mixture fit too?

::: {.play #painted-boards}
![Figure 3. Board B, with a cloth over the last three places. The amounts are b = 1 and c = 0, and the sum does not fit yet.](figs/03-en.svg)

On paper: the four boards begin with 5, 7 (board A), with 4, 2 (board B), with 3, 3 (board C) and with 1, 3 (board D). The first two places say $2b-c$ and $4b+c$. If you add them, $c$ drops out, and $6b$ is left. So divide the sum of the two numbers by 6, and you have $b$. Then find $c$ from the first place. On board A the sum is $5+7=12$, so $b=2$, and $2\cdot2-c=5$ gives $c=-1$. Calculate the places 3, 4 and 5 of your mixture, and compare them with the whole boards at the end of the puzzles.
:::

## Puzzles

1. Along a garden path stand lamps in a row. No two lamps next to each other may be lit, because the neighbours complain. All of them may be dark. In how many ways can one light 1, 2 or 3 lamps in this manner? Find the rule, and say what comes out for 10 lamps.
2. In another yard the pile is doubled each morning, and then 3 more stones come. On the first day there is 1 stone. Which pile would never change under this rule? Find the formula.
3. Oliver has seen the numbers 1, 3, 7 and is sure that 15 comes next. Find two other simple rules that begin with 1, 3, 7 and go on with other numbers.
4. The number of paths of $n$ metres is $p_n$, and the row is 1, 2, 3, 5, 8, 13, 21, 34. Which of these numbers are even? Say without a long calculation whether the number of paths of a hundred metres is even.
5. The painter now paints short stones in two colours and long stones in three. How many different paths are there of $n$ metres? Find the rule and the formula.
6. The three posts of the tower stand in a line, and a disc may only go to the post next to it. The tower must go from the left post to the right one. How many moves do $n$ discs need? (Figure 4 shows the posts.)
7. A customer's bank book begins with 3 and 0, and the bank has the rule $a_n=6a_{n-1}-9a_{n-2}$. What comes next, and what is the formula?
8. A row begins with 2, 2, and each further number is the *product* of the two before it. Which number stands at place 8? Do not multiply before you have found another name for the numbers.

![Figure 4. The posts of puzzle 6. A disc goes from the middle to both sides, but never straight from the left to the right.](figs/04-en.svg)

::: {.answers}
**Answers.**

1. The numbers are 2, 3, 5. If the last lamp is dark, any allowed row of $n-1$ lamps stands before it. If it is lit, the one before it is dark, and any allowed row of $n-2$ lamps stands before these two. So $a_n=a_{n-1}+a_{n-2}$. It is the row of the paths, one place further on, and for 10 lamps it gives $p_{11}=144$.
2. From $c=2c+3$ comes $c=-3$, a yard that owes three stones. So $a_n=b\cdot2^n-3$, and $2b-3=1$ gives $b=2$. The formula is $a_n=2^{n+1}-3$, which is 1, 5, 13, 29.
3. With $a_n=2a_{n-1}+1$ there comes 15. But $n^2-n+1$ is 1, 3, 7, 13, and $a_n=2a_{n-1}+a_{n-2}$ gives 1, 3, 7, 17. There are many more. Three numbers alone do not fix a rule.
4. The numbers at the places 2, 5 and 8 are even. Odd plus even is odd, even plus odd is odd, and odd plus odd is even. So the pattern odd, even, odd repeats after three places for ever. As $100=3\cdot33+1$, place 100 is like place 1, and the number is odd. In 6.5 it ended with a 1.
5. For the last stone there are two short ones or three long ones, so $a_n=2a_{n-1}+3a_{n-2}$ with $a_1=2$ and $a_2=2\cdot2+3=7$. The equation $r^2=2r+3$ has the roots 3 and $-1$. From $3b-c=2$ and $9b+c=7$ come $b=\frac34$ and $c=\frac14$. So $a_n=\frac14\bigl(3^{n+1}+(-1)^n\bigr)$, which is 2, 7, 20, 61.
6. The largest disc must go to the middle and then to the right. For its first move the middle must be empty, so the smaller tower has to go to the right. For its second move the right post must be empty, so the smaller tower has to go back to the left. At the end it goes to the right again. So $a_n=3a_{n-1}+2$ with $a_1=2$. The row $-1$ never changes, and $a_n=3^n-1$, which is 2, 8, 26, 80. As in 6.1, no way is shorter, because the smaller discs have to make each of these three journeys.
7. Next come $6\cdot0-9\cdot3=-27$ and $6\cdot(-27)-9\cdot0=-162$. The equation $(r-3)^2=0$ has the double root 3, so $a_n=(b+c\,n)\,3^n$. The first two numbers give $b+c=1$ and $b+2c=0$, so $b=2$ and $c=-1$. The formula is $a_n=(2-n)\,3^n$. After the second place the customer is in debt for ever.
8. Write each number as a power of 2. If one multiplies, the exponents are added, so they are 1, 1, 2, 3, 5, 8, 13, 21. At place 8 stands $2^{21}=2\,097\,152$.

*The plate.* With six dots there are 31 pieces and not 32. A new line adds one piece, and one more for each line that it crosses. At the beginning there is one piece, so the number is 1 plus the lines plus the crossings. Six dots have 15 lines. At a crossing two lines meet, and they have four ends, so each crossing belongs to four dots. And of the lines between four dots only two cross, those that join opposite dots. So there are as many crossings as choices of four dots. To choose four of the six is to leave out two, and there are 15 pairs, as many as lines. So it is $1+15+15=31$. (If six dots stand at equal distances, three lines meet in the middle, and one counts only 30.) Nobody had ever had a reason for the doubling. The painter turned the 2 on his cart into a 1.

*The coins.* From the largest to the smallest they move 1, 2, 4 and 8 times. Each time a coin moves, the pile of all smaller ones must first go away as a whole and afterwards come back on it. These are two journeys, and in each of them the largest coin of that pile moves once. So each coin moves twice as often as the next larger one, and $1+2+4+8=15$. The coin of move 12 is the second largest. For the smallest coin makes the moves 1, 3, 5 up to 15. Forget it, and the three others are a tower that makes its own moves in 2, 4, 6, 8, 10, 12, 14. There the smallest one again has each second move from the first on: 2, 6, 10, 14. What remains is 4, 8, 12, and again the first and the third belong to the smaller coin. The largest has 8.

*The boards.* The amounts are $2,-1$ for A, $1,-2$ for B, $1,-1$ for C, and $\frac23,\frac13$ for D. The whole boards are A: 5, 7, 17, 31, 65. B: 4, 2, 10, 14, 34. C: 3, 3, 9, 15, 35. D: 1, 3, 5, 11, 21, the coloured paths from 6.2. On A, B and D the mixture fits at all three hidden places. It must, because two numbers and this rule fix all the others. On C the mixture gives 33 at place 5, and so does the rule, $15+2\cdot9=33$. The painter had written 35.
:::

## The notebook of the chapter

Late in the evening Alice wrote the whole chapter on one page. The sister held the lamp with one hand and the plate with the other.

| Tale | The rule | What one asks | What comes out | Take care |
|---|---|---|---|---|
| The last stone | $p_n=p_{n-1}+p_{n-2}$ | What stands at the end? | A rule for each number from earlier ones | It needs initial values |
| Two colours | $a_n=a_{n-1}+2a_{n-2}$ | Which powers keep the rule? | A mixture of $2^n$ and $(-1)^n$ | One amount for each initial value |
| All paths | $s_n=4s_{n-1}-4s_{n-2}$ | What if there is one root only? | The second row is $n\,2^n$ | Multiply by $n$. A fixed number does not help |
| The foreman | $a_n=2a_{n-1}+1$ | Which row fits the extra? | One such row and all plain rows | The first day comes last |
| The root of 5 | $x^2=x+1$ | Why are they whole numbers? | $F_n=(\varphi^n-\psi^n):\sqrt5$ | For exact counting, cut in the middle |
| The book | $a_{n+1}=a_n^2$ | What else can one count? | A new name that only doubles | It does not always exist |

Under the table she wrote what the plate had taught them. If one has a rule and a reason for it, two numbers can be enough for the whole row. If one has only numbers, then five are not enough.

::: {.verse}
**What the Plate Said**

| The first five numbers doubled well,
|     And we said thirty-two.
| The sixth came by and broke the spell.
|     We counted: one too few.
|
| So ask how each last stone can lie,
|     What each new line will cut.
| One learns a row by asking why.
|     With guesses, doors stay shut.
|
| But if you know what makes it grow
|     From numbers gone before,
| Then two may give you all the row,
|     A hundred terms and more.
:::

The sister washed the plate, although nobody had eaten from it, and took it home.

## The next door

On the way back to the city they came past a laundry. It was dark, and between two houses hung a washing line without any washing. Somebody had left the pegs on it. Oliver had the piece of chalk from the paver in his pocket, and so he wrote a number on each peg: 1, 1, 2, 3, 5, 8. He did not get far, for the line went on around the corner, and it was not clear where it ended.

Professor Abel took hold of the beginning of the line and lifted it a little. All the pegs moved, also those around the corner. He asked whether they had noticed that.

![Figure 5. A washing line with a number on each peg. It goes on around the corner.](figs/05-en.svg)

Alice looked along the line into the dark. Each number comes from those before it. Can one hold the whole endless row in one hand?
