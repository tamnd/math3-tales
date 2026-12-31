---
title: The Court Is Closed for the Summer
form: 2
quote: "Closed until September. In urgent cases please multiply along the branch and add the ends."
by: "Card on the door of the court"
---

The judge had gone to the seaside, with two hammers and in shoes that nobody was allowed to look at. In the yard behind the court the clerk had put up a table for people who could not wait. On it lay the register of the 100 cabs, three cups, a raisin, a coin and a pencil. Beside it stood a sign: "Witnesses may be measured here."

## The laboratory

### 1. A witness of your own

The baker and the lamplighter have been measured. Now you may make up a witness yourself. He stands in the fog, and of the 100 cabs $10$ are yellow. Of ten yellow cabs he calls nine yellow. But how often may he be mistaken about the blue ones?

::: {.play #another-witness}
![](figs/01-en.svg)

**Of ten blue cabs, how many may he call yellow at most, so that his word "yellow" makes a yellow cab at least one half likely?** Say a number first. Then check it, with the sliders on the screen or with a table on paper.

On paper it goes like this. Make a table for your witness with a column for yellow and one for blue. In the first line write how many cabs there are, in the second how often each kind makes him say yellow. Multiply down the columns. The left product divided by the sum of both is the answer. Try it with your number, and then with one more and one less.
:::

Then measure two more. The first never misses a yellow cab, but calls two of ten blue ones yellow. The second misses every second yellow cab, but never calls a blue one yellow. Which of the two would you rather believe when he calls "yellow"?

Change the town too. Now $30$ cabs of $100$ are yellow, and your witness again calls nine of ten yellow ones yellow. How many blue ones of ten may he call yellow now? The numbers stand with the answers, behind the puzzles.

### 2. Three cups and a raisin

You need three cups that one cannot see through, a raisin and a second person. The second person is the host and hides the raisin under a cup while you look away. You point at a cup. The host lifts one of the two others. Then you change, always. Play $30$ rounds and make a stroke for each raisin that you get.

In the first $30$ rounds the host looks where the raisin is, and always lifts an empty cup. If he has a choice, he throws a coin. In the next $30$ rounds somebody else hides the raisin, the host does not know the place either, and throws a coin each time between the two other cups. If the raisin appears, the round does not count. Before you begin, write down how many strokes you expect each time.

When both rows of strokes are finished, compare them with the answers behind the puzzles. Then you may eat the evidence.

### 3. A row that somebody has invented

Take a sheet of paper and write down a row of $50$ throws of a coin, H and T, without throwing. It should look as real as possible. Then throw a real coin $50$ times and write this row under it. Give both to somebody who has not watched. Can he say which one is real?

Here are two such rows. One was invented, and the other was thrown by a computer.

![Figure 1. Two rows of 50 throws, each written in two lines. The second line goes on where the first one stops. Which row is invented?](figs/02-en.svg)

If you find no trick, look at your own invented row and at the one that you have thrown. In which of the two does one side come more often without a break? This answer stands behind the puzzles too.

## Puzzles

The first ones are for the garden chair. For the last ones better sit at the table.

1. In a drawer lie two coins. One is good, the other has a head on both sides. You take one without looking and throw it. It shows a head. With what chance is it the false one? And if it shows a head a second time?
2. Two dice are thrown under a cup. Only the clerk can look, and he always tells the truth. You ask: "Is there a six?" He says yes. With what chance are both sixes? And what if you ask: "Does the red one show a six?", and he says yes?
3. Two dice are thrown. $A$ is "the first number is even". Is $A$ independent of "the sum is $7$"? And of "the sum is $6$"?
4. How often must one throw a die so that at least one six comes with a chance of at least $0.9$?
5. On another evening in the fog the baker and the postwoman both have seen the same cab, and both say "yellow". Of ten yellow cabs the baker calls eight yellow and the postwoman seven. Of ten blue ones he calls two yellow and she one. Of $100$ cabs $10$ are yellow. With what chance was it yellow? What must one assume?
6. Alice and Oliver throw one die in turn, Alice first. Whoever has a six first need not wash up. With what chance is it Alice? Hint: what is the situation if both have failed once?
7. On evening $n$ the hotel lets somebody throw $n$ dice at once. He wins if all of them show a six. Do the wins stop some time? With what chance at most does one still come after the second evening?
8. Bodmur is tired of throwing coins. He knows where the breakfast is and always opens an empty door that the guest has not chosen. But if he has a choice, he now always takes door $3$. You point at door $1$. What is changing worth if he opens door $3$? If he opens door $2$? And over all mornings together?

::: {.answers}
**The witness.** Yellow are $10$ of $100$ cabs, and he calls nine of ten yellow ones yellow.

| Of ten blue ones he calls yellow | 0 | 1 | 2 | 3 | 5 |
|---|---:|---:|---:|---:|---:|
| Yellow cabs called yellow | 9 | 9 | 9 | 9 | 9 |
| Blue cabs called yellow | 0 | 9 | 18 | 27 | 45 |
| Yellow, given his word | 1 | **1/2** | 1/3 | 1/4 | 1/6 |

One single mistake in ten is all that he may make. The witness who never misses a yellow cab, but calls two of ten blue ones yellow, gets only to $\frac{10}{28}\approx0.36$. The one who misses every second yellow cab, but never calls a blue one yellow, can be believed every time that he calls "yellow". In this town there are nine blue cabs for each yellow one. So a mistake about the blue ones weighs nine times as much as the same mistake about the yellow ones.

If $30$ cabs of $100$ are yellow, your witness may be mistaken about three blue ones of ten, because $27$ stands against $21$. With four it is $27$ against $28$, and he falls just below the half.

**The three cups.** The first host leaves the raisin under your cup in $10$ rounds of $30$, and in the other $20$ changing wins. The second host lifts the raisin itself in half of these $20$ rounds. They do not count. So $20$ rounds count, and you win $10$ of them, one half.

![Figure 2. Thirty rounds with each host, shared out as the chances say.](figs/03-en.svg)

| Of 30 rounds, on average | The host knows it | The host does not know it |
|---|---:|---:|
| Raisin appears too early | 0 | 10 |
| Changing wins | 20 | 10 |
| Changing loses | 10 | 10 |

Your strokes will not come out exactly like that. With the host who knows, exactly $20$ wins of $30$ come only about once in seven times, but between $15$ and $25$ wins come with the chance $0.97$. If you have $8$, check whether the host has kept the rules.

**The invented row.** The trick is to look for the longest stretch of equal sides. In the upper row it has the length $3$, in the lower one $5$. The upper one is invented. Whoever invents a row soon feels that now the other side is due. The coin does not remember what has come.

| Somewhere in 50 throws there are | at least 4 equal ones | at least 5 | at least 6 |
|---|---:|---:|---:|
| Chance with a good coin | 0.98 | 0.82 | 0.54 |

A computer has counted, for rows of $1$, $2$, $3$ and up to $50$ throws, how many have no such stretch. The table shows what is left for $50$. So a row without four equal ones in succession is itself the suspicious thing. It is no proof, for it happens to a real coin too, about twice in a hundred rows.

**The puzzles.**

1. The good coin has the weight $\frac12\cdot\frac12=\frac14$, the false one $\frac12\cdot1=\frac12$. So it is $\frac{1/2}{3/4}=\frac23$. After two heads the good one has only $\frac12\cdot\frac14=\frac18$, and it is $\frac{1/2}{5/8}=\frac45$.
2. Of $36$ cases $11$ have at least one six, and one of them has two, so it is $\frac1{11}$. If you ask only about the red die, $6$ cases are left, and it is $\frac16$. It is the family with two children again.
3. Of the sum $7$, yes: both together happen in $3$ of $36$ cases, and $\frac12\cdot\frac16=\frac1{12}$ is the same. Of the sum $6$, no: $(2,4)$ and $(4,2)$ are $2$ of $36$ cases, but $\frac12\cdot\frac5{36}$ would be $\frac{2.5}{36}$.
4. Count the losers. $\left(\frac56\right)^{12}\approx0.112$ is still too much, and $\left(\frac56\right)^{13}\approx0.093$ is enough. So $13$ times.
5. Yellow: $10\cdot0.8\cdot0.7=5.6$. Blue: $90\cdot0.2\cdot0.1=1.8$. So it is $\frac{5.6}{7.4}=\frac{28}{37}\approx0.76$. Two weak witnesses together are worth much more than one. But for the multiplication one must assume that among yellow cabs, and also among blue ones, what the one says does not depend on what the other says. If the postwoman has only repeated what the baker called, her word adds nothing.
6. Let the chance be $x$. Alice succeeds at once with $\frac16$. With $\frac56\cdot\frac56=\frac{25}{36}$ both fail. Then it is her turn again, and from there she has the chance $x$ once more. So her second way of winning has the chance $\frac{25}{36}x$. Together $x=\frac16+\frac{25}{36}x$, and so $x=\frac6{11}$.
7. The chances are $\frac16,\frac1{36},\frac1{216}$ and so on, and each is a sixth of the one before. Call their sum $s$. Without its first number the sum is $\frac s6$, so $s=\frac16+\frac s6$, and $s=\frac15$. It is finite. By the first lemma there are almost surely only finitely many wins. After the second evening the chance of a win is at most $r=\frac1{216}+\frac1{1296}+\cdots$, and in the same way $r=\frac1{216}+\frac r6$ gives $r=\frac1{180}$.
8. Take $300$ mornings. Behind door $1$ and behind door $2$ there are $100$ each, and in both cases he now opens door $3$. So changing is worth only $\frac12$ if door $3$ opens. He opens door $2$ only if the breakfast is behind door $3$, and then changing wins for certain. Together changing wins on $100+100$ of $300$ mornings, so again $\frac23$. The coin was part of the model.
:::

## The notebook of the chapter

| Question | Answer of the chapter | When to be careful |
|---|---|---|
| I have learnt something. What now? | Cross out, and divide the weights by their sum: $\mathbb P(A\mid B)=\frac{\mathbb P(A\cap B)}{\mathbb P(B)}$ | $\mathbb P(A\mid B)$ is not $\mathbb P(B\mid A)$ |
| How do I turn a chance round? | With Bayes: $\frac{\mathbb P(A)\,\mathbb P(S\mid A)}{\mathbb P(S)}$ | Do not forget the chance before the evidence |
| When may I multiply without a condition? | If the events are independent | It is an assumption or a calculation, and a common cause destroys it |
| At least once in $n$ trials? | $1-(1-p)^n$ | Nothing is ever due |
| Does it stop some day? | Finite sum: almost surely yes. Infinite sum and independent: almost surely no | Without independence the infinite sum says nothing |
| Two people, two answers? | Compare the models | How one has learnt a fact belongs to it |

::: {.verse}
**While the Judge Is Away**

| Before you ask him what he saw,
|     Count all the cabs in town.
| If yellow ones are rare, be slow
|     To write his "yellow" down.
|
| Then draw a branch for every case
|     And write its chance along.
| The ends that fit are all you keep,
|     The word may still be wrong.
|
| And when two people disagree,
|     Go over it again:
| What does the host do every time,
|     And what just now and then?
:::

## The next door

In the evening Alice and Oliver went down to the harbour, where the ferry lands. The ferryman had a queue in front of him, and in his hand a roll of tickets. Oliver told him about the coin that falls three times, about its eight rows and what each of them looks like. "Three people want to cross at noon tomorrow," said the ferryman. "Each of them comes or stays at home, like your heads and tails. So how many heads? I need the number of seats."

So Oliver sorted the eight rows by their number of heads. One row has none, three rows have one, three have two, and one has three. Eight stories became four numbers, with the chances $\frac18,\frac38,\frac38,\frac18$.

![Figure 3. Eight rows become four numbers. What the row looked like can no longer be read off.](figs/04-en.svg)

If the ferryman hears "two", he does not know who has stayed at home. The judge asks who and why. The ferryman asks only how many. What is lost, and what gets easier?
